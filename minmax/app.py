from flask import Flask, render_template, request
from minmax import min_max_dc, min_max_naive

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/solve", methods=["POST"])
def solve():

    arr = list(map(int, request.form["array"].split()))

    import minmax
    minmax.comparison_count = 0

    mn, mx = min_max_dc(arr, 0, len(arr)-1)
    dc = minmax.comparison_count

    _, _, naive = min_max_naive(arr)

    return render_template(
        "index.html",
        arr=arr,
        minimum=mn,
        maximum=mx,
        dc=dc,
        naive=naive
    )


if __name__ == "__main__":
    app.run(debug=True)