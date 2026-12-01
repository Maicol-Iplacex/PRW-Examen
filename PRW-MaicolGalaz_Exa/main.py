from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    nombre = None
    total_sin_desc = None
    descuento = None
    total_pagar = None

    if request.method == "POST":
        nombre = request.form["nombre"]
        edad = int(request.form["edad"])
        tarros = int(request.form["cantidad"])

        total_sin_desc = tarros * 9000

        if edad >= 18 and edad <= 30:
            porcentaje = 0.15
        elif edad > 30:
            porcentaje = 0.25
        else:
            porcentaje = 0

        descuento = total_sin_desc * porcentaje
        total_pagar = total_sin_desc - descuento

    return render_template(
        "ejercicio1.html",
        nombre=nombre,
        total_sin_desc=total_sin_desc,
        descuento=descuento,
        total_pagar=total_pagar,
    )


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None

    if request.method == "POST":
        usuario = request.form["nombre"]
        clave = request.form["pass"]

        if usuario == "juan" and clave == "admin":
            mensaje = "Bienvenido administrador juan"
        elif usuario == "pepe" and clave == "user":
            mensaje = "Bienvenido usuario pepe"
        else:
            mensaje = "Usuario o contraseña incorrectos"

    return render_template("ejercicio2.html", mensaje=mensaje)


if __name__ == "__main__":
    app.run(debug=True)