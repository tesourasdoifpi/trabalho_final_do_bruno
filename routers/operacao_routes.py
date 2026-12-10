from controllers.operacao_controller import cadastrar_operacao


def operacao_rotas(app):
    app.add_url_rule(
        "/operacoes/nova",
        endpoint="cadastrar_operacao",
        view_func=cadastrar_operacao,
        methods=["GET", "POST"],
    )