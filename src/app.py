
from flask import Flask, jsonify, render_template

app = Flask(__name__)

# Productos registrados en el inventario
products = [
    {
        "id": 1,
        "name": "Arroz",
        "stock": 25
    },
    {
        "id": 2,
        "name": "Aceite",
        "stock": 10
    },
    {
        "id": 3,
        "name": "Azucar",
        "stock": 15
    },
    {
        "id": 4,
        "name": "Leche",
        "stock": 20
    }
]


# Pagina principal
@app.route("/")
def home():
    return render_template(
        "index.html",
        products=products,
        total_products=len(products),
        total_units=sum(product["stock"] for product in products),
    )


# Endpoint para comprobar el estado del sistema
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "message": "Sistema de inventario activo"
    })


# Endpoint para consultar los productos
@app.route("/products", methods=["GET"])
def get_products():
    return jsonify(products)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
