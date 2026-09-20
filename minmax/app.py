from flask import Flask, render_template, request
from minmax import min_max_dc, min_max_naive

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/solve", methods=["POST"])
def solve():
    array_input = request.form.get("array", "").strip()
    if not array_input:
        return render_template("index.html", error="Please enter array elements.")

    try:
        arr = list(map(int, array_input.split()))
        if not arr:
            return render_template("index.html", error="Array cannot be empty.")
    except ValueError:
        return render_template("index.html", error="Please enter valid integers only (separated by spaces).", raw_array=array_input)

    try:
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
            naive=naive,
            raw_array=array_input
        )
    except Exception as e:
        return render_template("index.html", error=f"An unexpected error occurred: {str(e)}", raw_array=array_input)


if __name__ == "__main__":
    app.run(debug=True)