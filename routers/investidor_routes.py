from controllers.investidor_controller import cadastro_investidor, login, logout

def investidor_rotas(app):
    app.add_url_rule("/cadastro", endpoint="cadastro_investidor", view_func=cadastro_investidor, methods=['GET', 'POST'])
    app.add_url_rule("/login", endpoint="login", view_func=login, methods=['GET', 'POST'])
    app.add_url_rule("/logout", endpoint="logout", view_func=logout, methods=['GET'])