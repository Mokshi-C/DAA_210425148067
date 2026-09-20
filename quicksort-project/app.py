import random
import time
import sys
from flask import Flask, render_template, jsonify, request

sys.setrecursionlimit(20000)

app = Flask(__name__)

comparisons = 0


def partition(arr, low, high):
    global comparisons
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        comparisons += 1
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def deterministic_quicksort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        deterministic_quicksort(arr, low, pi - 1)
        deterministic_quicksort(arr, pi + 1, high)


def randomized_quicksort(arr, low, high):
    if low < high:
        rand_idx = random.randint(low, high)
        arr[rand_idx], arr[high] = arr[high], arr[rand_idx]
        pi = partition(arr, low, high)
        randomized_quicksort(arr, low, pi - 1)
        randomized_quicksort(arr, pi + 1, high)


def run_test(sort_fn, arr):
    global comparisons
    a = arr[:]
    comparisons = 0
    start = time.perf_counter()
    sort_fn(a, 0, len(a) - 1)
    elapsed = (time.perf_counter() - start) * 1000
    return comparisons, elapsed


def build_cases(n):
    cases = {
        'Random': [random.randint(1, 100000) for _ in range(n)],
        'Sorted': list(range(n)),
        'Reverse': list(range(n, 0, -1)),
    }
    ns = list(range(n))
    for _ in range(max(1, n // 20)):
        i, j = random.randint(0, n - 1), random.randint(0, n - 1)
        ns[i], ns[j] = ns[j], ns[i]
    cases['Nearly Sorted'] = ns
    return cases


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/run', methods=['POST'])
def api_run():
    n = int(request.json.get('n', 2000)) if request.is_json else 2000
    n = max(10, min(n, 20000))
    results = []
    for case, arr in build_cases(n).items():
        d_comps, d_time = run_test(deterministic_quicksort, arr)
        r_comps, r_time = run_test(randomized_quicksort, arr)
        results.append({
            'case': case,
            'n': n,
            'dqs_comparisons': d_comps,
            'dqs_time_ms': round(d_time, 3),
            'rqs_comparisons': r_comps,
            'rqs_time_ms': round(r_time, 3),
        })
    return jsonify(results)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
