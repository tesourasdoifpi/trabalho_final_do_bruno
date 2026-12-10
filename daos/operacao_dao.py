from databases.sqlitedb import SQLiteDB

class OperacaoDAO:
    def __init__(self):
        self.db = SQLiteDB()

    def nova_operacao(self, operacao):
        """
        Salva uma nova operação no banco de dados.
        """
        self.db.conectar()
        sql = """
            INSERT INTO operacao (
                data,
                ativo,
                quantidade,
                valor_unitario,
                tipo_operacao,
                valor_bruto,
                taxas,
                valor_liquido,
                username
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        data = operacao['data']
        ativo = operacao['ativo']
        quantidade = operacao['quantidade']
        valor_unitario = operacao['valor_unitario']
        tipo_operacao = operacao['tipo_operacao']
        valor_bruto = operacao['valor_bruto']
        taxas = operacao['taxas']
        valor_liquido = operacao['valor_liquido']
        username = operacao['username']
        params = (data, ativo, quantidade, valor_unitario, tipo_operacao, valor_bruto, taxas, valor_liquido, username)

        resultado = self.db.executar(sql, params)
        self.db.desconectar()
        return resultado
    

    def listar_por_username(self, username: str) -> list[dict]:
        """
        Recupera todas as operações cadastradas pelo investidor autenticado,
        ordenadas da mais recente para a mais antiga.
        """
        self.db.conectar()
        try:
            cursor = self.db.conn.cursor()
            query = """
                SELECT id, data, ativo, quantidade, valor_unitario,
                       tipo_operacao, valor_bruto, taxas, valor_liquido, username
                FROM operacao
                WHERE username = ?
                ORDER BY data DESC, id DESC
            """
            cursor.execute(query, (username,))
            rows = cursor.fetchall()
            return [self._mapear_linha(row) for row in rows]
        finally:
            self.db.desconectar()


