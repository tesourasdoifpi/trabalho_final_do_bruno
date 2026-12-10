from flask import flash, redirect, render_template, request, session, url_for
from models.operacao import Operacao


def cadastrar_operacao():
    # Bloqueia acesso se não houver investidor autenticado na sessão
    username_logado = session.get("username")
    if not username_logado:
        flash("Faça login para cadastrar ou visualizar suas operações.", "warning")
        return redirect(url_for("login"))

    if request.method == "GET":
        return render_template("operacoes/nova_operacao.html")

    if request.method == "POST":
        data = request.form.get("data", "").strip()
        ativo = request.form.get("ativo", "").strip().upper()
        qtd_raw = request.form.get("quantidade", "").strip()
        valor_raw = request.form.get("valor_unitario", "").strip().replace(",", ".")
        tipo_raw = request.form.get("tipo_operacao", "").strip()

        # Conversão segura dos tipos numéricos esperados por Operacao.validate()
        try:
            quantidade = int(qtd_raw) if qtd_raw != "" else None
        except ValueError:
            quantidade = qtd_raw  # Mantém inválido para o validate() acusar erro

        try:
            valor_unitario = float(valor_raw) if valor_raw != "" else None
        except ValueError:
            valor_unitario = valor_raw

        try:
            tipo_operacao = int(tipo_raw) if tipo_raw != "" else None
        except ValueError:
            tipo_operacao = None

        dados = {
            "data": data,
            "ativo": ativo,
            "quantidade": quantidade,
            "valor_unitario": valor_unitario,
            "tipo_operacao": tipo_operacao,
            "username": username_logado,  # Sempre obtido da session
        }

        operacao = Operacao(dados)

        if operacao.save():
            flash(
                f"Operação de {Operacao.TIPO_OPERACAO[tipo_operacao]} ({ativo}) cadastrada com sucesso!",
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