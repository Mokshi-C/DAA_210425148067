from flask import Flask, render_template, request, jsonify
from algorithms import kruskal, prim

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/solve", methods=["POST"])
def solve():
    data = request.get_json()

    n = data["vertices"]
    edges = [tuple(edge) for edge in data["edges"]]
    algorithm = data["algorithm"]

    if algorithm == "kruskal":
        mst, cost = kruskal(n, edges)

    else:
        adj = {}

        for w, u, v in edges:
            adj.setdefault(u, []).append((v, w))
            adj.setdefault(v, []).append((u, w))

        mst, cost = prim(n, adj)

    return jsonify({
        "mst": mst,
        "cost": cost
    })


if __name__ == "__main__":
    app.run(debug=True)