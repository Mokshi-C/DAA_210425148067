from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import time

app = Flask(__name__)
CORS(app)

def interpolation(arr, target):
    low, high = 0, len(arr) - 1
    comparisons = 0

    while low <= high and arr[low] <= target <= arr[high]:
        comparisons += 1

        if low == high:
            if arr[low] == target:
                return low, comparisons
            return -1, comparisons

        if arr[high] == arr[low]:
            if arr[low] == target:
                return low, comparisons
            break

        pos = low + int(((target - arr[low]) * (high - low)) / (arr[high] - arr[low]))

        if arr[pos] == target:
            return pos, comparisons
        elif arr[pos] < target:
            low = pos + 1
        else:
            high = pos - 1

    return -1, comparisons

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/search", methods=["POST"])
def search():
    try:
        data = request.get_json()
        if not data or "array" not in data or "target" not in data:
            return jsonify({"error": "Invalid input. Please provide both array and target."}), 400
        
        array_str = data["array"].strip()
        target_str = str(data["target"]).strip()

        if not array_str or not target_str:
            return jsonify({"error": "Array and Target cannot be empty."}), 400

        arr = [int(x.strip()) for x in array_str.split(",") if x.strip()]
        target = int(target_str)

        if not arr:
            return jsonify({"error": "Array cannot be empty."}), 400

        if arr != sorted(arr):
            return jsonify({"error": "Interpolation search requires a sorted array."}), 400

        start = time.perf_counter()
        index, comparisons = interpolation(arr, target)
        end = time.perf_counter()

        execution_time_ms = (end - start) * 1000

        return jsonify({
            "index": index,
            "comparisons": comparisons,
            "time": round(execution_time_ms, 6)
        })
    except ValueError:
        return jsonify({"error": "Please enter valid integers only."}), 400
    except Exception as e:
        return jsonify({"error": f"An unexpected error occurred: {str(e)}"}), 500


if __name__ == "__main__":
    app.run(debug=True)