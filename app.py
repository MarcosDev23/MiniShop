from flask import Flask, render_template, request, redirect, url_for, session
from models.database import ( 
    get_all_products,
    get_product_by_id,
    create_product,
    update_product,
    delete_product
)
import os
from werkzeug.utils import secure_filename
from functools import wraps

# Login required
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get("logged_in"):
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated_function

app = Flask(__name__)


app.secret_key = "minishop-secret-key"

ADMIN_USER = "admin"
ADMIN_PASS = "1234"

# Upload imagens
UPLOAD_FOLDER = "static/images"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def index():
    produtos = get_all_products()
    return render_template('index.html', produtos=produtos)

@app.route("/carrinho")
def carrinho():
    return render_template("cart.html")

# ------- Area administrativa -------

@app.route("/admin")
@login_required
def admin_list():
    produtos = get_all_products()
    return render_template("admin/list.html", produtos=produtos)


@app.route("/admin/novo", methods=["GET", "POST"])
@login_required
def admin_create():
    if request.method == "POST":
        imagem_file = request.files["imagem"]

        filename = None
        if imagem_file and imagem_file.filename != "":
            filename = secure_filename(imagem_file.filename)
            imagem_file.save(
                os.path.join(app.config["UPLOAD_FOLDER"], filename)
            )

        create_product(
            request.form["nome"],
            request.form["preco"],
            filename
        )
        return redirect(url_for("admin_list"))

    return render_template("admin/form.html", produto=None)



@app.route("/admin/editar/<int:id>", methods=["GET", "POST"])
@login_required
def admin_edit(id):
    produto = get_product_by_id(id)

    if request.method == "POST":
        filename = produto["imagem"]

        imagem_file = request.files["imagem"]
        if imagem_file and imagem_file.filename != "":
            filename = secure_filename(imagem_file.filename)
            imagem_file.save(
                os.path.join(app.config["UPLOAD_FOLDER"], filename)
            )

        update_product(
            id,
            request.form["nome"],
            request.form["preco"],
            filename
        )
        return redirect(url_for("admin_list"))

    return render_template("admin/form.html", produto=produto)


@app.route("/admin/excluir/<int:id>")
@login_required
def admin_delete(id):
    delete_product(id)
    return redirect(url_for("admin_list"))

# login
@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == ADMIN_USER and password == ADMIN_PASS:
            session["logged_in"] = True
            return redirect(url_for("admin_list"))
        else:
            error = "Usuário ou senha inválidos"

    return render_template("login.html", error=error)

# logout
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


# Login required
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get("logged_in"):
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated_function



if __name__ == '__main__':
    app.run(debug=True)