from flask import Flask, request, jsonify
from flask_cors import CORS
from math import inf

from tsp import solve_tsp

app = Flask(__name__)
CORS(app)


def validate_matrix(matrix):
    if not isinstance(matrix, list):
        return False, "Cost matrix must be a list."

    n = len(matrix)

    if n < 2:
        return False, "At least 2 cities are required."

    if n > 10:
        return False, "For this demo, maximum 10 cities are allowed."

    for row in matrix:
        if not isinstance(row, list) or len(row) != n:
            return False, "Cost matrix must be square."

        for value in row:
            if value is None:
                return False, "All matrix cells must contain a value."

            if not isinstance(value, (int, float)):
                return False, "All costs must be numbers."

            if value < 0:
                return False, "Negative costs are not allowed."

    for i in range(n):
        if matrix[i][i] != 0:
            return False, "Diagonal values must be 0."

    return True, ""


@app.get("/api/health")
def health():
    return jsonify({
        "status": "ok",
        "message": "TSP backend is running"
    })


@app.post("/api/solve")
def solve():
    data = request.get_json(silent=True)

    if not data or "matrix" not in data:
        return jsonify({"error": "Request must contain a matrix."}), 400

    matrix = data["matrix"]
    valid, message = validate_matrix(matrix)

    if not valid:
        return jsonify({"error": message}), 400

    cost = []
    for i, row in enumerate(matrix):
        converted = []
        for j, value in enumerate(row):
            if i == j:
                converted.append(inf)
            else:
                converted.append(float(value))
        cost.append(converted)

    verify = data.get("verify", True)

    try:
        result = solve_tsp(cost, verify=verify)
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500

    if result["path"] is None:
        return jsonify({
            "error": "No Hamiltonian cycle exists for this matrix."
        }), 400

    return jsonify(result)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
