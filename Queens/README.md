# N-Queens Backtracking Visualizer

A responsive HTML/CSS/JavaScript visualization of the N-Queens backtracking algorithm.

## Features

- Animated queen placement and removal
- Live conflict detection
- Backtracking visualization
- N = 4 to 10
- Adjustable animation speed
- Live solution, backtrack, step and placement telemetry
- Solution browser with mini-board previews
- Responsive glassmorphism/neon-inspired UI
- No backend required

## Run

Simply open `index.html` in a browser.

For the smoothest experience in VS Code, use the Live Server extension and open `index.html`.

## Algorithm

The JavaScript implementation follows the same logic as the Python version:

1. Try each column in the current row.
2. Check the same-column constraint.
3. Check the diagonal constraint:
   `abs(previousColumn - currentColumn) == abs(previousRow - currentRow)`
4. Place the queen if safe.
5. Recursively solve the next row.
6. Undo the placement and backtrack if necessary.
7. Store a board when all rows are filled.

Known solution counts:
- N=4 → 2
- N=6 → 4
- N=8 → 92


## Flask Backend

The project now includes `app.py`.

### 1. Install Flask

```bash
pip install flask
```

or:

```bash
pip install -r requirements.txt
```

### 2. Start the backend

```bash
python app.py
```

### 3. Open the website

Go to:

`http://127.0.0.1:5000`

### API examples

Solve N-Queens:

`GET /api/solve/8`

Get a specific solution:

`GET /api/solution/8/0`

Health check:

`GET /api/health`

The backend uses the same Python backtracking algorithm from the original program.
