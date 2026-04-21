from flask import Flask, render_template, request, redirect, url_for
import random

app = Flask(__name__)

# =========================
# DATOS DEL EVENTO
# =========================
evento = {
    "nombre": "TechFest Bolivia 2026",
    "fecha": "15 de Mayo, 2026",
    "lugar": "Centro de Convenciones, Cochabamba",
    "descripcion": "El evento tech más grande del país 🚀"
}

# =========================
# PONENTES
# =========================
ponentes = [
    {"nombre": "Dra. Ana Flores", "rol": "IA", "emoji": "🤖"},
    {"nombre": "Ing. Carlos Mamani", "rol": "Cloud", "emoji": "☁️"},
    {"nombre": "Valeria Quispe", "rol": "Ciberseguridad", "emoji": "🔐"},
    {"nombre": "Miguel Torres", "rol": "Web Dev", "emoji": "💻"},
]

# =========================
# AGENDA
# =========================
agenda = [
    {"hora": "09:00", "actividad": "Inicio"},
    {"hora": "10:00", "actividad": "IA en Bolivia"},
    {"hora": "14:00", "actividad": "Workshop Flask"},
    {"hora": "16:00", "actividad": "Hackathon"},
    {"hora": "19:00", "actividad": "Cierre"},
]

# =========================
# RUTAS
# =========================

@app.route("/")
def index():
    return render_template(
        "index.html",
        evento=evento,
        ponentes=ponentes,
        agenda=agenda
    )


@app.route("/inscripcion", methods=["GET", "POST"])
def inscripcion():
    if request.method == "POST":
        nombre = request.form.get("nombre")
        tipo = request.form.get("tipo_entrada")

        # Código único (mejor que usar random en HTML)
        codigo = f"TF-2026-{random.randint(1000,9999)}"

        return redirect(url_for(
            "confirmacion",
            nombre=nombre,
            tipo=tipo,
            codigo=codigo
        ))

    return render_template("inscripcion.html", evento=evento)


@app.route("/confirmacion")
def confirmacion():
    nombre = request.args.get("nombre", "Participante")
    tipo = request.args.get("tipo", "General")
    codigo = request.args.get("codigo", "TF-0000")

    return render_template(
        "confirmar.html",
        nombre=nombre,
        tipo=tipo,
        codigo=codigo,
        evento=evento
    )


# =========================
# MAIN
# =========================
if __name__ == "__main__":
    app.run(debug=True)