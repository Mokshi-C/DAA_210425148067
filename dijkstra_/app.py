from flask import Flask, render_template, request
from dijkstra import dijkstra, reconstruct_path

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/solve", methods=["POST"])
def solve():
    try:
        vertices_str = request.form.get("vertices", "").strip()
        source_str = request.form.get("source", "").strip()
        edge_text = request.form.get("edges", "").strip()

        if not vertices_str or not source_str or not edge_text:
            return render_template("index.html", error="All fields are required.")

        n = int(vertices_str)
        source = int(source_str)

        if n <= 0:
            return render_template("index.html", error="Number of vertices must be a positive integer.")
        if source < 0 or source >= n:
            return render_template("index.html", error=f"Source vertex must be in range 0 to {n-1}.")

        graph = {i: [] for i in range(n)}

        for line in edge_text.split("\n"):
            line_str = line.strip()
            if not line_str:
                continue
            parts = line_str.split()
            if len(parts) != 3:
                return render_template("index.html", error=f"Each edge line must have exactly 3 values: u v weight. Problem line: '{line_str}'")
            
            try:
                u, v, w = map(int, parts)
            except ValueError:
                return render_template("index.html", error=f"Vertices and weight must be integers. Problem line: '{line_str}'")

            if u < 0 or u >= n or v < 0 or v >= n:
                return render_template("index.html", error=f"Edge vertices must be within range 0 to {n-1}. Problem line: '{line_str}'")
            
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

        return render_template("index.html", result=result, vertices=n, source=source, edges=edge_text)
    except ValueError as e:
        return render_template("index.html", error=f"Invalid value: {str(e)}")
    except Exception as e:
        return render_template("index.html", error=f"An unexpected error occurred: {str(e)}")

if __name__ == "__main__":
    app.run(debug=True)