from daos.investidor_Dao import InvestidoDao
from email_validator import EmailNotValidError, validate_email


class Investidor:
    def __init__(self, data):
        self.data = data 
        self.errors = []

    def validate(self):
        """
        Valida os campos 'username', 'email' e 'senha' do dicionário data.
        Retorna True se não houver erros, ou False caso contrário.
        """

        username = self.data.get('username')
        email = self.data.get('email')
        password = self.data.get('password')
        

        # 1. Validação de Username
        if not isinstance(username, str) or username is None:
            self.errors.append('Username não pode ser nulo.')
        elif username == '':
            self.errors.append('Username não pode ser vazio.')
        else:
            if any(c.isspace() for c in username):
                self.errors.append('Username não pode conter espaços.')
            if not (4 <= len(username) <= 30):
                self.errors.append('Username deve ter mais de 3 e menos de 31 caracteres.')


        if not isinstance(email, str) or email is None:
            self.errors.append('Email não pode ser nulo.')
        elif email == '':
            self.errors.append('Email não pode ser vazio.')
        else:
            if any(c.isspace() for c in email):
                self.errors.append('Email não pode conter espaços.')
            try:
                validate_email(email)
            except EmailNotValidError:
                self.errors.append('Formato de email inválido.')

        # Só consulta o banco se o formato e o tamanho do e-mail forem válidos
        investidor_dao = InvestidoDao()
        if investidor_dao.investidor_exists(email):
            self.errors.append('Email já cadastrado.')

        # 3. Validação de Senha
        if password is None:
            self.errors.append('Password não pode ser nulo.')
        else:
            if password == '':
                self.errors.append('Password não pode ser vazio.')
            else:
                if any(c.isspace() for c in password):
                    self.errors.append('Password não pode conter espaços.')
                if len(password) < 4:
                    self.errors.append('Password deve ter pelo menos 4 caracteres.')
                if len(password) >= 30:
                    self.errors.append('Password deve ter menos de 30 caracteres.')        

        """
        Função verifica se o objeto a ser instanciado possui todos os campos obrigatórios e se eles são válidos. 
        Caso algum campo não seja válido, retornará False e uma mensagem de erro é adicionada à lista de erros.
        Caso todos os campos sejam válidos, retornará True.
        """
        print(self.errors)
        return len(self.errors) == 0

    def save(self):
        """
        Salva o investidor no banco de dados.
        """
        resultado = InvestidoDao().create_investidor(self)
        return resultado == 1

    def buscar_por_email(email):
        dados = InvestidoDao().buscar_por_email(email)
        if dados:
            return Investidor(dados)
        return None


    def investidor_exists(email):
        """
        Verifica se o investidor já existe no banco de dados com base no email.
        """
        investidor_dao = InvestidoDao()
        return investidor_dao.investidor_exists(email)


    def investidor_exists_by_username(username):
        """
        Verifica se o investidor já existe no banco de dados com base no username.
        """
        investidor_dao = InvestidoDao()
        return investidor_dao.investidor_exists_by_username(username)