
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import time

app = Flask(__name__)
CORS(app)

def interpolation(arr, target):
    low, high = 0, len(arr)-1
    comparisons = 0

    while low <= high and arr[low] <= target <= arr[high]:
        comparisons += 1

        if low == high:
            if arr[low] == target:
                return low, comparisons
            return -1, comparisons

        if arr[high] == arr[low]:
            break

        pos = low + int(((target-arr[low])*(high-low))/(arr[high]-arr[low]))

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
    data = request.get_json()
    arr = list(map(int, data["array"].split(",")))
    target = int(data["target"])

    start = time.time()
    index, comparisons = interpolation(arr, target)
    end = time.time()

    return jsonify({
        "index": index,
        "comparisons": comparisons,
        "time": round(end-start, 8)
    })

if __name__ == "__main__":
    app.run(debug=True)
