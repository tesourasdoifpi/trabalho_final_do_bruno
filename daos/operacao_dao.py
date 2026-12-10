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

    def buscar_por_id(self, operacao_id: int, username: str) -> dict | None:
        """Item 7: Recupera todos os dados de uma operação específica do usuário logado."""
        self.db.conectar()
        try:
            cursor = self.db.conn.cursor()
            query = """
                SELECT id, data, ativo, quantidade, valor_unitario,
                       tipo_operacao, valor_bruto, taxas, valor_liquido, username
                FROM operacao
                WHERE id = ? AND username = ?
            """
            cursor.execute(query, (int(operacao_id), username))
            row = cursor.fetchone()
            return self._mapear_linha(row) if row else None
        finally:
            self.db.desconectar()

    def listar_e_pesquisar(
        self,
        username: str,
        operacao_id: str = "",
        ativo: str = "",
        data_inicio: str = "",
        data_fim: str = "",
    ) -> list[dict]:
        """
        Itens 6 e 10: Lista todas as operações do usuário ou filtra por:
        - id (aceita tanto '1' quanto '0000000001')
        - código do ativo
        - intervalo de datas (data_inicio e/ou data_fim)
        """
        self.db.conectar()
        try:
            cursor = self.db.conn.cursor()
            query = """
                SELECT id, data, ativo, quantidade, valor_unitario,
                       tipo_operacao, valor_bruto, taxas, valor_liquido, username
                FROM operacao
                WHERE username = ?
            """
            params = [username]

            if operacao_id:
                try:
                    id_numerico = int(operacao_id.strip())
                    query += " AND id = ?"
                    params.append(id_numerico)
                except ValueError:
                    # Se o usuário digitou algo não numérico no filtro de ID, retorna lista vazia
                    return []

            if ativo:
                query += " AND UPPER(ativo) LIKE ?"
                params.append(f"%{ativo.strip().upper()}%")

            if data_inicio:
                query += " AND data >= ?"
                params.append(data_inicio.strip())

            if data_fim:
                query += " AND data <= ?"
                params.append(data_fim.strip())

            query += " ORDER BY data DESC, id DESC"
            cursor.execute(query, tuple(params))
            rows = cursor.fetchall()
            return [self._mapear_linha(row) for row in rows]
        finally:
            self.db.desconectar()

    def atualizar_operacao(self, operacao_id: int, dados: dict) -> bool:
        """Item 8: Atualiza os dados de uma operação existente do usuário logado."""
        self.db.conectar()
        try:
            sql = """
                UPDATE operacao
                SET data = ?,
                    ativo = ?,
                    quantidade = ?,
                    valor_unitario = ?,
                    tipo_operacao = ?,
                    valor_bruto = ?,
                    taxas = ?,
                    valor_liquido = ?
                WHERE id = ? AND username = ?
            """
            params = (
                dados.get("data"),
                dados.get("ativo"),
                dados.get("quantidade"),
                dados.get("valor_unitario"),
                dados.get("tipo_operacao"),
                dados.get("valor_bruto"),
                dados.get("taxas"),
                dados.get("valor_liquido"),
                int(operacao_id),
                dados.get("username"),
            )
            return self.db.executar(query=sql, params=params) == 1
        finally:
            self.db.desconectar()

    def excluir_operacao(self, operacao_id: int, username: str) -> bool:
        """Item 9: Exclui uma operação do usuário logado."""
        self.db.conectar()
        try:
            sql = "DELETE FROM operacao WHERE id = ? AND username = ?"
            return self.db.executar(query=sql, params=(int(operacao_id), username)) == 1
        finally:
            self.db.desconectar()

    @staticmethod
    def _mapear_linha(row) -> dict:
        tipo_codigo = row[5]
        return {
            "id": f"{row[0]:010d}",   # Identificador formatado com 10 dígitos
            "id_num": row[0],
            "data": row[1],
            "ativo": row[2],
            "quantidade": row[3],
            "valor_unitario": row[4],
            "tipo_operacao": tipo_codigo,
            "tipo_descricao": "Compra" if tipo_codigo == 1 else "Venda",
            "valor_bruto": row[6],
            "taxas": row[7],
            "valor_liquido": row[8],
            "username": row[9],
        }
