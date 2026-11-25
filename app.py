
from flask import Flask, render_template, request, abort

app = Flask(__name__)

# Catalogo inicial de PequeCine
contenidos = [
    {
        "id": 1,
        "titulo": "Peppa Pig",
        "tipo": "Serie",
        "categoria": "Aventuras",
        "edad": "Todos",
        "emoji": "🐷",
        "color": "#F8B4C5",
        "descripcion": "Acompaña a Peppa y su familia en divertidas aventuras llenas de juegos, risas y aprendizaje.",
        "video_url": None
    },
    {
        "id": 2,
        "titulo": "Jorge el Curioso",
        "tipo": "Serie",
        "categoria": "Educativo",
        "edad": "Todos",
        "emoji": "🐵",
        "color": "#F5C76B",
        "descripcion": "Jorge es un pequeño mono curioso que descubre el mundo y aprende cosas nuevas cada día.",
        "video_url": None
    },
    {
        "id": 3,
        "titulo": "Pocoyo",
        "tipo": "Serie",
        "categoria": "Educativo",
        "edad": "Todos",
        "emoji": "👦",
        "color": "#85C8F5",
        "descripcion": "Pocoyo y sus amigos viven aventuras que enseñan sobre amistad, creatividad y diversión.",
        "video_url": None
    },
    {
        "id": 4,
        "titulo": "Masha y el Oso",
        "tipo": "Serie",
        "categoria": "Aventuras",
        "edad": "Todos",
        "emoji": "🐻",
        "color": "#A9D99B",
        "descripcion": "Masha y su amigo el Oso viven situaciones divertidas en medio de la naturaleza.",
        "video_url": None
    },
    {
        "id": 5,
        "titulo": "Bluey",
        "tipo": "Serie",
        "categoria": "Familia",
        "edad": "Todos",
        "emoji": "🐶",
        "color": "#8BCDF0",
        "descripcion": "Bluey es una cachorrita que transforma cada momento cotidiano en una aventura.",
        "video_url": None
    },
    {
        "id": 6,
        "titulo": "Peliculas de aventuras",
        "tipo": "Película",
        "categoria": "Aventuras",
        "edad": "Todos",
        "emoji": "🌈",
        "color": "#BBA4EA",
        "descripcion": "Una colección de historias infantiles llenas de imaginación y amistad.",
        "video_url": None
    }
]


@app.route("/")
def inicio():
    busqueda = request.args.get("q", "").strip().lower()
    categoria = request.args.get("categoria", "")

    lista = contenidos

    if busqueda:
        lista = [
            c for c in lista
            if busqueda in c["titulo"].lower()
        ]

    if categoria:
        lista = [
            c for c in lista
            if c["categoria"] == categoria
        ]

    categorias = sorted(set(c["categoria"] for c in contenidos))

    return render_template(
        "index.html",
        contenidos=lista,
        categorias=categorias,
        busqueda=busqueda,
        categoria=categoria
    )


@app.route("/detalle/<int:id>")
def detalle(id):
    contenido = next(
        (c for c in contenidos if c["id"] == id),
        None
    )

    if contenido is None:
        abort(404)

    return render_template(
        "detalle.html",
        contenido=contenido
    )


@app.route("/ver/<int:id>")
def reproductor(id):
    contenido = next(
        (c for c in contenidos if c["id"] == id),
        None
    )

    if contenido is None:
        abort(404)

    return render_template(
        "reproductor.html",
        contenido=contenido
    )


@app.route("/favoritos")
def favoritos():
    return render_template(
        "favoritos.html",
        contenidos=contenidos
    )


if __name__ == "__main__":
    app.run(debug=True)
