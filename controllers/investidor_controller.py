from flask import render_template, request, redirect, url_for, flash, session
from models.investidor import Investidor

from werkzeug.security import check_password_hash, generate_password_hash

def cadastro_investidor():
    if request.method == 'GET':
        return render_template("public/novo_investidor.html")

    if request.method == 'POST':    
        dados = {
            "username": request.form.get("username"),
            "email": request.form.get("email"),
            "password": request.form.get("password"),
        }

        investidor = Investidor(dados)
        if investidor.validate():
            password = investidor.data.get('password')
            password_hash = generate_password_hash(password=password)
            investidor.data['password'] = password_hash
            if investidor.save():
                return redirect(url_for("login"))
            else:
                investidor.errors.append("Não foi possível concluir o cadastro no banco de dados.")
        return render_template("public/novo_investidor.html", errors=investidor.errors, dados=dados)


def login():
    if request.method == 'GET':
        return render_template("public/login.html")

    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')  # confira se no HTML é 'password' ou 'senha'
        errors = []

        investidor = Investidor.buscar_por_email(email)

        if investidor and check_password_hash(investidor.data.get('password'), password):
            session['investidor_id'] = investidor.data.get('id')
            session['username'] = investidor.data.get('username')
            flash("Login realizado com sucesso!", "success")
            return redirect(url_for("home"))

        errors.append("E-mail ou senha incorretos.")
        return render_template("public/login.html", errors=errors, email=email)
    

def logout():
    session.pop('username', None)
    session.pop('investidor_id', None)
    return redirect(url_for("login"))