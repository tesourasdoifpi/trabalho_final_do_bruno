from flask import Flask
from databases.sqlitedb import SQLiteDB
from routers.index_routes import index_rotas
from routers.investidor_routes import investidor_rotas
from routers.operacao_routes import operacao_rotas

app = Flask(__name__)
app.secret_key = "9515758e6a98fba85f307a617ca403d98de63d346ffe3801" 

db = SQLiteDB()
db.conectar()
db.executar_script_sql('databases/scripts/criar_tabela.sql')

index_rotas(app)
operacao_rotas(app) 
investidor_rotas(app)