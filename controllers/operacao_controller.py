from flask import flash, redirect, render_template, request, session, url_for
from models.operacao import Operacao


def _usuario_autenticado():
    return session.get("username")


def _extrair_dados_formulario(form, username_logado):
    data = form.get("data").strip()
    ativo = form.get("ativo").upper()
    qtd_raw = form.get("quantidade").strip()
    valor_raw = form.get("valor_unitario").strip().replace(",", ".")
    tipo_raw = form.get("tipo_operacao").strip()

    try:
        quantidade = int(qtd_raw) if qtd_raw != "" else None
    except ValueError:
        quantidade = qtd_raw  # Mantém inválido para o validate() gerar a mensagem de erro

    try:
        valor_unitario = float(valor_raw) if valor_raw != "" else None
    except ValueError:
        valor_unitario = valor_raw

    try:
        tipo_operacao = int(tipo_raw) if tipo_raw != "" else None
    except ValueError:
        tipo_operacao = None

    return {
        "data": data,
        "ativo": ativo,
        "quantidade": quantidade,
        "valor_unitario": valor_unitario,
        "tipo_operacao": tipo_operacao,
        "username": username_logado,
    }


def cadastrar_operacao():
    # Bloqueia acesso se não houver investidor autenticado na sessão
    username_logado = _usuario_autenticado()
    if not username_logado:
        flash("Faça login para cadastrar ou visualizar suas operações.", "warning")
        return redirect(url_for("login"))

    if request.method == "GET":
        return render_template("operacoes/nova_operacao.html")

    if request.method == "POST":
        dados = _extrair_dados_formulario(request.form, username_logado)
        operacao = Operacao(dados)

        # operacao.save() já executa self.validate() internamente
        if operacao.save():
            tipo_desc = Operacao.TIPO_OPERACAO[dados["tipo_operacao"]]
            flash(
                f"Operação de {tipo_desc} ({dados['ativo']}) cadastrada com sucesso!",
                "success",
            )
            return redirect(url_for("cadastrar_operacao"))

        # Se falhar na validação ou gravação, exibe os erros apropriados
        if not operacao.errors:
            operacao.errors.append("Não foi possível salvar a operação no banco de dados.")

        return render_template(
            "operacoes/nova_operacao.html",
            errors=operacao.errors,
            dados=request.form,
        )