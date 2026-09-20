from flask import Flask, render_template, request, jsonify
from algorithms import kruskal, prim

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/solve", methods=["POST"])
def solve():
    try:
        data = request.get_json()
        if not data or "vertices" not in data or "edges" not in data or "algorithm" not in data:
            return jsonify({"error": "Invalid input data format."}), 400

        n = int(data["vertices"])
        if n <= 0:
            return jsonify({"error": "Number of vertices must be a positive integer."}), 400

        raw_edges = data["edges"]
        edges = []
        for edge in raw_edges:
            if not isinstance(edge, list) or len(edge) != 3:
                return jsonify({"error": f"Invalid edge format: {edge}. Each edge must be [weight, u, v]"}), 400
            
            try:
                w = int(edge[0])
                u = int(edge[1])
                v = int(edge[2])
            except (ValueError, TypeError):
                return jsonify({"error": f"Edge vertices and weights must be integers: {edge}"}), 400

            if u < 0 or u >= n or v < 0 or v >= n:
                return jsonify({"error": f"Edge vertices must be in range 0 to {n-1}: ({u}, {v})"}), 400
            edges.append((w, u, v))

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
    except Exception as e:
        return jsonify({"error": f"An error occurred: {str(e)}"}), 500


if __name__ == "__main__":
    app.run(debug=True)