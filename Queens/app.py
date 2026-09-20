from flask import Flask, jsonify, request, send_from_directory
from pathlib import Path

app = Flask(__name__, static_folder=".", static_url_path="")

# -----------------------------
# N-Queens Backtracking
# -----------------------------

def is_safe(board, row, col):
    """
    Check whether a queen can be placed at (row, col).
    board[row] stores the column of the queen in that row.
    """
    for prev_row in range(row):
        placed = board[prev_row]

        # Same column
        if placed == col:
            return False

        # Same diagonal
        if abs(placed - col) == abs(prev_row - row):
            return False

    return True


def solve_n_queens(n):
    """
    Solve N-Queens and return all solutions and the number
    of queen placements that were undone during backtracking.
    """
    board = [-1] * n
    solutions = []
    backtrack_count = [0]

    def backtrack(row):
        if row == n:
            solutions.append(board[:])
            return

        for col in range(n):
            if is_safe(board, row, col):
                board[row] = col

                backtrack(row + 1)

                # Undo / backtrack
                board[row] = -1
                backtrack_count[0] += 1

    backtrack(0)
    return solutions, backtrack_count[0]


# -----------------------------
# Frontend
# -----------------------------

@app.route("/")
def home():
    return send_from_directory(Path(__file__).parent, "index.html")


# -----------------------------
# API
# -----------------------------

@app.get("/api/health")
def health():
    return jsonify({
        "status": "ok",
        "message": "N-Queens backend is running"
    })


@app.get("/api/solve/<int:n>")
def solve(n):
    """
    Example:
        GET /api/solve/8

    Returns all solutions for N-Queens.
    """
    if n < 4 or n > 12:
        return jsonify({
            "error": "Board size must be between 4 and 12."
        }), 400

    solutions, backtracks = solve_n_queens(n)

    return jsonify({
        "n": n,
        "solution_count": len(solutions),
        "backtracks": backtracks,
        "solutions": solutions
    })


@app.post("/api/solve")
def solve_post():
    """
    Example JSON:
        {
            "n": 8
        }
    """
    data = request.get_json(silent=True) or {}

    try:
        n = int(data.get("n", 8))
    except (TypeError, ValueError):
        return jsonify({
            "error": "n must be an integer."
        }), 400

    if n < 4 or n > 12:
        return jsonify({
            "error": "Board size must be between 4 and 12."
        }), 400

    solutions, backtracks = solve_n_queens(n)

    return jsonify({
        "n": n,
        "solution_count": len(solutions),
        "backtracks": backtracks,
        "solutions": solutions
    })


@app.get("/api/solution/<int:n>/<int:index>")
def get_solution(n, index):
    """
    Get one specific solution instead of sending every solution.
    Example:
        GET /api/solution/8/0
    """
    if n < 4 or n > 12:
        return jsonify({
            "error": "Board size must be between 4 and 12."
        }), 400

    solutions, backtracks = solve_n_queens(n)

    if index < 0 or index >= len(solutions):
        return jsonify({
            "error": "Solution index out of range.",
            "solution_count": len(solutions)
        }), 404

    return jsonify({
        "n": n,
        "solution_index": index,
        "solution": solutions[index],
        "solution_count": len(solutions),
        "backtracks": backtracks
    })


if __name__ == "__main__":
    print("=" * 50)
    print("N-QUEENS BACKTRACKING SERVER")
    print("=" * 50)
    print("Open: http://127.0.0.1:5000")
    print("API:  http://127.0.0.1:5000/api/solve/8")
    print("=" * 50)

    app.run(debug=True, host="127.0.0.1", port=5000)
