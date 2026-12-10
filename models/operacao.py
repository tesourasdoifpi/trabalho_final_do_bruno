from utils.validacao import codigo_valido
from daos.operacao_dao import OperacaoDAO
from .investidor import Investidor

class Operacao:
    TIPO_OPERACAO = {1: "Compra", 2: "Venda"}

    def __init__(self, dados):
        self.dados = dados
        self.errors = []


    def validate(self):

        data = self.dados.get("data")
        ativo = self.dados.get("ativo")
        quantidade = self.dados.get("quantidade")
        valor_unitario = self.dados.get("valor_unitario")
        tipo_operacao = self.dados.get("tipo_operacao")
        username = self.dados.get("username")


        if not data:
            self.errors.append("A operação deve conter uma data")

        if not ativo:
            self.errors.append("A operação precisa de um código de ativo")
        elif not codigo_valido(ativo):
            self.errors.append(
                "O código da operação tem que ser composto por quatro letras"
                " maiúsculas seguidas de um ou dois números"
            )
        
        if quantidade is None:
            self.errors.append("A operação precisa de uma quantidade")
        elif not isinstance(quantidade, int) or quantidade <= 0:
            self.errors.append(
                "A quantidade da operação precisa ser um número inteiro positivo."
            )

        if valor_unitario is None:
            self.errors.append("A operação precisa de um valor unitário")
        elif not isinstance(valor_unitario, (int, float)) or valor_unitario <= 0:
            self.errors.append("O valor unitário precisa ser monetário e positivo.")

        
        if tipo_operacao not in self.TIPO_OPERACAO:
            self.errors.append("Tipo de operação inválida!")


        if not username:
            self.errors.append("A operação precisa de um username")
        elif not Investidor.investidor_exists_by_username(username):
            self.errors.append("O username informado não existe.")

        return len(self.errors) == 0


    def calcular_valores(self):
        quantidade = self.dados.get("quantidade")
        valor_unitario = self.dados.get("valor_unitario")

        if quantidade is not None and valor_unitario is not None:
            try:
                # Garante cálculo seguro e arredondado para 2 casas decimais
                bruto = float(quantidade * valor_unitario)
                self.dados["valor_bruto"] = round(bruto, 2)
            except (TypeError, ValueError):
                self.dados["valor_bruto"] = 0.0

        # Taxas correspondem a 0,03% (0.0003) do valor bruto
        valor_bruto = self.dados.get("valor_bruto", 0.0)
        taxas = round(valor_bruto * 0.0003, 2)
        self.dados["taxas"] = taxas

        tipo_operacao = self.dados.get("tipo_operacao")
        if tipo_operacao == 1:  # Compra: valor_bruto + taxas
            self.dados["valor_liquido"] = round(valor_bruto + taxas, 2)
        elif tipo_operacao == 2:  # Venda: valor_bruto - taxas
            self.dados["valor_liquido"] = round(valor_bruto - taxas, 2)


    def save(self):
        """Salva uma nova operação no banco de dados se os dados forem válidos."""
        if self.validate():
            dao = OperacaoDAO()
            self.calcular_valores()
            return dao.nova_operacao(self.dados)
        return False

    def update(self, operacao_id):
        """Valida, recalcula os valores e atualiza uma operação existente."""
        if self.validate():
            dao = OperacaoDAO()
            self.calcular_valores()
            return dao.atualizar_operacao(operacao_id, self.dados)
        return False