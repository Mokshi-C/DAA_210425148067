from flask import Flask, request, jsonify
from flask_cors import CORS
from math import ceil

app = Flask(__name__)
CORS(app)


def first_fit(items, capacity=1.0):
    bins = []
    bin_contents = []

    for item in items:
        placed = False

        for i, space in enumerate(bins):
            if space + 1e-9 >= item:
                bins[i] -= item
                bin_contents[i].append(item)
                placed = True
                break

        if not placed:
            bins.append(capacity - item)
            bin_contents.append([item])

    return bin_contents


def first_fit_decreasing(items, capacity=1.0):
    return first_fit(sorted(items, reverse=True), capacity)


def best_fit_decreasing(items, capacity=1.0):
    sorted_items = sorted(items, reverse=True)
    bins = []
    bin_contents = []

    for item in sorted_items:
        best_idx = -1
        best_space = float("inf")

        for i, space in enumerate(bins):
            remaining = space - item

            if remaining >= -1e-9 and remaining < best_space:
                best_space = remaining
                best_idx = i

        if best_idx >= 0:
            bins[best_idx] -= item
            bin_contents[best_idx].append(item)
        else:
            bins.append(capacity - item)
            bin_contents.append([item])

    return bin_contents


def clean_bins(bin_contents, capacity):
    result = []

    for index, contents in enumerate(bin_contents, start=1):
        used = sum(contents)
        remaining = max(0, capacity - used)

        result.append({
            "number": index,
            "items": [round(x, 4) for x in contents],
            "used": round(used, 4),
            "remaining": round(remaining, 4),
            "percentage": round((used / capacity) * 100, 2)
        })

    return result


def solve(items, capacity):
    total = sum(items)
    lower_bound = ceil(total / capacity - 1e-10)

    ff = first_fit(items, capacity)
    ffd = first_fit_decreasing(items, capacity)
    bfd = best_fit_decreasing(items, capacity)

    return {
        "items": items,
        "capacity": capacity,
        "sum": round(total, 4),
        "lower_bound": lower_bound,
        "algorithms": {
            "FF": {
                "name": "First Fit",
                "bins": clean_bins(ff, capacity),
                "count": len(ff)
            },
            "FFD": {
                "name": "First Fit Decreasing",
                "bins": clean_bins(ffd, capacity),
                "count": len(ffd)
            },
            "BFD": {
                "name": "Best Fit Decreasing",
                "bins": clean_bins(bfd, capacity),
                "count": len(bfd)
            }
        }
    }


@app.get("/api/health")
def health():
    return jsonify({"status": "ok"})


@app.post("/api/solve")
def solve_api():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "No input data received."}), 400

    items = data.get("items")
    capacity = data.get("capacity", 1.0)

    if not isinstance(items, list) or not items:
        return jsonify({"error": "Enter at least one item."}), 400

    try:
        capacity = float(capacity)
        items = [float(x) for x in items]
    except (TypeError, ValueError):
        return jsonify({"error": "Items and capacity must be numeric."}), 400

    if capacity <= 0:
        return jsonify({"error": "Capacity must be greater than 0."}), 400

    if any(x <= 0 for x in items):
        return jsonify({"error": "Item sizes must be greater than 0."}), 400

    if any(x > capacity for x in items):
        return jsonify({
            "error": "Every item must be less than or equal to the bin capacity."
        }), 400

    if len(items) > 500:
        return jsonify({"error": "Maximum 500 items allowed."}), 400

    return jsonify(solve(items, capacity))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
