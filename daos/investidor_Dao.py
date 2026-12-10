from databases.sqlitedb import SQLiteDB


class InvestidoDao:
    def __init__(self):
        self.db = SQLiteDB()

    def create_investidor(self, investidor):
        """
        Cria um novo investidor no banco de dados.
        """
        self.db.conectar()
        try:
            sql = "INSERT INTO investidor (username, email, password) VALUES (?, ?, ?)"
            dados = (
                investidor.data['username'],
                investidor.data['email'],
                investidor.data['password'],
            )
            return self.db.executar(query=sql, params=dados)
        finally:
            self.db.desconectar()

    def investidor_exists(self, email):
        """
        Verifica se o investidor já existe no banco de dados com base no email.
        """
        self.db.conectar()
        try:
            query = "SELECT 1 FROM investidor WHERE email = ?"
            cursor = self.db.conn.cursor()
            cursor.execute(query, (email,))
            result = cursor.fetchone()
            return result is not None
        finally:
            self.db.desconectar()


    def investidor_exists_by_username(self, username):
        """
        Verifica se o investidor já existe no banco de dados com base no username.
        """
        self.db.conectar()
        query = "SELECT * FROM investidor WHERE username = ?"
        params = (username,)
        result = self.db.executar(query, params)
        self.db.desconectar()
        return len(result) > 0 if result else False

    def buscar_por_email(self, email):
        self.db.conectar()
        try:
            query = "SELECT id, username, email, password FROM investidor WHERE email = ?"
            cursor = self.db.conn.cursor()
            cursor.execute(query, (email,))
            row = cursor.fetchone()
            if row:
                return {
                    "id": row[0],
                    "username": row[1],
                    "email": row[2],
                    "password": row[3],
                }
            return None
        finally:
            self.db.desconectar()    