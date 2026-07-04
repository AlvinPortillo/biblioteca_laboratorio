from flask import Flask, jsonify, request

app = Flask(__name__)

libros = {
    101: {
        "id":101,
        "titulo": "Clean Code",
        "autor": "Robert C. Martin",
        "disponible": True
    },
    102: {
        "id":102,
        "titulo": "Python Crash Course",
        "autor": "Eric Matthes",
        "disponible": True
    },
    103: {
        "id":103,
        "titulo": "Design Patterns with Python",
        "autor": "GoF",
        "disponible": False
    }
}

@app.get("/")
def inicio():
    return jsonify(
        {
            "mensaje": "API Rest de biblioteca universitaria",
            "version": "1.0",
            "endpoints": [
                "GET /libros",
                "GET /libros/<id>",
                "POST /libros",
                "PUT /libros/<id>",
                "DELETE /libros/<id>"
            ]
        }
    )

if __name__ == "__main__":
    app.run(debug=True)