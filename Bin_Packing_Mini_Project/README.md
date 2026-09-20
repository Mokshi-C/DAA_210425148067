# Bin Packing Mini Project

A simple full-stack DAA mini project implementing:

1. First Fit (FF)
2. First Fit Decreasing (FFD)
3. Best Fit Decreasing (BFD)

## Technologies

Frontend:
- HTML
- CSS
- JavaScript

Backend:
- Python
- Flask
- Flask-CORS

No database is required.

## Folder Structure

```text
Bin_Packing_Mini_Project/
│
├── backend/
│   ├── app.py
│   └── requirements.txt
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
└── README.md
```

## How to Run

### Step 1 — Install dependencies

Open Command Prompt / PowerShell in the `backend` folder:

```bash
pip install -r requirements.txt
```

### Step 2 — Start Flask

```bash
python app.py
```

The backend will run at:

```text
http://127.0.0.1:5000
```

### Step 3 — Open frontend

Use VS Code Live Server to open:

```text
frontend/index.html
```

The frontend automatically sends the input to:

```text
POST /api/solve
```

and receives the results as JSON.

## Sample Input

Capacity:

```text
1
```

Items:

```text
0.5, 0.7, 0.3, 0.9, 0.2, 0.6, 0.8, 0.4, 0.1, 0.5
```

The website displays:

- Number of items
- Total item size
- Lower bound
- Number of bins used by FF
- Number of bins used by FFD
- Number of bins used by BFD
- Contents of every bin
- Bin utilization
- Comparison table

## Algorithm Logic

### First Fit

For every item:
1. Check bins from the first bin.
2. Put the item in the first bin with enough remaining capacity.
3. If no bin can contain it, open a new bin.

### First Fit Decreasing

1. Sort items in decreasing order.
2. Apply First Fit.

### Best Fit Decreasing

1. Sort items in decreasing order.
2. Check every existing bin.
3. Among bins where the item fits, choose the bin with the smallest remaining space after insertion.
4. If no bin fits, open a new bin.

### Lower Bound

A basic lower bound is:

```text
ceil(sum of all item sizes / bin capacity)
```

The number of bins produced by each heuristic can be compared with this lower bound.

## Complexity

For n items:

- First Fit: O(n × m), where m is the number of current bins; worst case O(n²).
- First Fit Decreasing: O(n log n) for sorting plus First Fit placement.
- Best Fit Decreasing: O(n log n) for sorting plus O(n × m) placement; worst case O(n²) with this simple implementation.

These are heuristic algorithms, so the number of bins they produce is not guaranteed to equal the optimal number for every input.

## Project Flow

```text
User enters items
       ↓
HTML/CSS/JavaScript frontend
       ↓
POST /api/solve
       ↓
Flask backend
       ↓
FF / FFD / BFD
       ↓
Lower-bound calculation
       ↓
JSON response
       ↓
Results shown in browser
```
