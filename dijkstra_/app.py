from flask import Flask, render_template, request
from dijkstra import dijkstra, reconstruct_path

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/solve", methods=["POST"])
def solve():

    n = int(request.form["vertices"])
    source = int(request.form["source"])

    edge_text = request.form["edges"]

    graph = {i: [] for i in range(n)}

    for line in edge_text.strip().split("\n"):
        u, v, w = map(int, line.split())
        graph[u].append((v, w))

    dist, prev = dijkstra(graph, source)

    result = []

    for v in range(n):
        path = reconstruct_path(prev, source, v)

        result.append({
            "vertex": v,
            "distance": dist[v] if dist[v] != float('inf') else "INF",
            "path": " -> ".join(map(str, path)) if path else "No Path"
        })

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)