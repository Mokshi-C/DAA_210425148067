from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def matrix_chain_order(dims):
    n = len(dims) - 1

    m = [[0]*(n+1) for _ in range(n+1)]
    s = [[0]*(n+1) for _ in range(n+1)]

    for l in range(2, n+1):
        for i in range(1, n-l+2):
            j = i+l-1
            m[i][j] = float('inf')

            for k in range(i, j):
                cost = m[i][k] + m[k+1][j] + dims[i-1]*dims[k]*dims[j]

                if cost < m[i][j]:
                    m[i][j] = cost
                    s[i][j] = k

    return m, s

def print_optimal_parens(s, i, j):
    if i == j:
        return f"A{i}"

    k = s[i][j]

    left = print_optimal_parens(s, i, k)
    right = print_optimal_parens(s, k+1, j)

    return f"({left} × {right})"

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        data = request.get_json()
        if not data or 'dimensions' not in data:
            return jsonify({"error": "Invalid input format. Expected JSON containing 'dimensions'."}), 400
        
        dims_input = data['dimensions']
        if not isinstance(dims_input, list) or len(dims_input) < 2:
            return jsonify({"error": "Please provide a list of at least 2 dimensions."}), 400
        
        dims = []
        for d in dims_input:
            try:
                val = int(d)
                if val <= 0:
                    return jsonify({"error": "Dimensions must be positive integers."}), 400
                dims.append(val)
            except (ValueError, TypeError):
                return jsonify({"error": "Dimensions must be valid integers."}), 400

        m, s = matrix_chain_order(dims)
        n = len(dims) - 1

        table = []
        for i in range(1, n+1):
            row = []
            for j in range(1, n+1):
                if j < i:
                    row.append("-")
                else:
                    row.append(m[i][j])
            table.append(row)

        return jsonify({
            "minimum_cost": m[1][n],
            "parenthesization": print_optimal_parens(s, 1, n),
            "table": table
        })
    except Exception as e:
        return jsonify({"error": f"An error occurred: {str(e)}"}), 500

if __name__ == "__main__":
    app.run(debug=True)