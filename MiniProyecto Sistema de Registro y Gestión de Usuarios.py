import re
import sqlite3
from datetime import datetime

from flask import Flask, flash, g, redirect, render_template_string, request, url_for
from werkzeug.security import generate_password_hash

app = Flask(__name__)
app.secret_key = "cambia-esta-clave"
DB = "usuarios.db"

PAGINA = """
<!doctype html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Gestión de Usuarios</title>
<style>
 body{font-family:system-ui,sans-serif;background:#f2f4f8;margin:0}
 nav{background:#1f3a5f;padding:14px 24px}
 nav a{color:#fff;text-decoration:none;margin-right:20px;font-weight:600}
 main{max-width:720px;margin:30px auto;background:#fff;padding:28px;border-radius:10px}
 label{display:block;margin-top:14px;font-weight:600}
 input{width:100%;padding:10px;margin-top:6px;border:1px solid #bbb;border-radius:6px;box-sizing:border-box}
 button{margin-top:20px;padding:10px 22px;background:#2e7d32;color:#fff;border:0;border-radius:6px;cursor:pointer}
 table{width:100%;border-collapse:collapse}
 th,td{padding:10px;border-bottom:1px solid #ddd;text-align:left}
 .msg{padding:10px;border-radius:6px;margin-bottom:10px}
 .ok{background:#e0f2e1;color:#1b5e20}.error{background:#fde0dd;color:#b71c1c}
</style></head><body>
<nav><a href="{{ url_for('registro') }}">Registro</a><a href="{{ url_for('usuarios') }}">Usuarios registrados</a></nav>
<main>
{% for cat, m in get_flashed_messages(with_categories=true) %}<div class="msg {{ cat }}">{{ m }}</div>{% endfor %}
{% if lista is none %}
<h2>Registro de usuario</h2>
<form method="post">
 <label>Nombre completo<input name="nombre" required value="{{ nombre }}"></label>
 <label>Correo electrónico<input name="correo" type="email" required value="{{ correo }}"></label>
 <label>Contraseña (mín. 6 caracteres)<input name="password" type="password" required minlength="6"></label>
 <button type="submit">Registrar</button>
</form>
{% else %}
<h2>Usuarios registrados ({{ lista|length }})</h2>
{% if lista %}
<table><tr><th>ID</th><th>Nombre</th><th>Correo</th><th>Fecha de registro</th></tr>
{% for u in lista %}<tr><td>{{ u.id }}</td><td>{{ u.nombre }}</td><td>{{ u.correo }}</td><td>{{ u.fecha_registro }}</td></tr>{% endfor %}
</table>
{% else %}<p>Aún no hay usuarios registrados.</p>{% endif %}
{% endif %}
</main></body></html>
"""


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DB)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(_):
    db = g.pop("db", None)
    if db:
        db.close()


def init_db():
    with sqlite3.connect(DB) as con:
        con.execute(
            """CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                correo TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL,
                fecha_registro TEXT NOT NULL)"""
        )


@app.route("/", methods=["GET", "POST"])
def registro():
    nombre = correo = ""
    if request.method == "POST":
        nombre = request.form["nombre"].strip()
        correo = request.form["correo"].strip().lower()
        password = request.form["password"]
        if len(nombre) < 3:
            flash("El nombre debe tener al menos 3 caracteres.", "error")
        elif not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", correo):
            flash("El correo electrónico no es válido.", "error")
        elif len(password) < 6:
            flash("La contraseña debe tener al menos 6 caracteres.", "error")
        else:
            try:
                db = get_db()
                db.execute(
                    "INSERT INTO usuarios (nombre, correo, password, fecha_registro) VALUES (?,?,?,?)",
                    (nombre, correo, generate_password_hash(password),
                     datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
                )
                db.commit()
                flash("Usuario registrado correctamente.", "ok")
                return redirect(url_for("usuarios"))
            except sqlite3.IntegrityError:
                flash("Ese correo ya está registrado.", "error")
    return render_template_string(PAGINA, lista=None, nombre=nombre, correo=correo)


@app.route("/usuarios")
def usuarios():
    filas = get_db().execute(
        "SELECT id, nombre, correo, fecha_registro FROM usuarios ORDER BY id DESC"
    ).fetchall()
    return render_template_string(PAGINA, lista=filas)


if __name__ == "__main__":
    init_db()
    app.run()
