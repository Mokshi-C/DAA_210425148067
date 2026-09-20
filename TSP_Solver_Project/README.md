# RouteOpt — TSP Solver

A full-stack Travelling Salesman Problem project using:

- HTML
- CSS
- JavaScript
- Python
- Flask
- Branch and Bound with Matrix Reduction
- Brute Force verification

## Project Structure

```text
TSP_Solver_Project/
├── backend/
│   ├── app.py
│   ├── tsp.py
│   └── requirements.txt
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
└── README.md
```

## 1. Install Python dependencies

Open a terminal inside the `backend` folder:

```bash
pip install -r requirements.txt
```

## 2. Start the backend

```bash
python app.py
```

The Flask API runs at:

```text
http://127.0.0.1:5000
```

Health check:

```text
http://127.0.0.1:5000/api/health
```

## 3. Start the frontend

Open `frontend/index.html` in a browser.

For the most reliable local setup, use VS Code Live Server:

1. Open the project in VS Code.
2. Install the Live Server extension if needed.
3. Right-click `frontend/index.html`.
4. Select "Open with Live Server".

The frontend communicates with:

```text
http://127.0.0.1:5000/api/solve
```

## 4. Test the sample

The included 5-city sample is:

```text
       A    B    C    D    E
A      0   10    8    9    7
B     10    0   10    5    6
C      8   10    0    8    9
D      9    5    8    0    6
E      7    6    9    6    0
```

Expected optimal tour:

```text
A → C → B → D → E → A
```

Expected minimum cost:

```text
31
```

## Algorithm

The backend uses Branch and Bound.

### Matrix Reduction

Each state matrix is reduced row-wise and column-wise. The reduction amount contributes to the lower bound.

### Branching

From the current city, the algorithm creates states for each unvisited city.

### Bounding

A state is discarded when its lower bound cannot improve the best known tour.

### Priority Queue

Python's `heapq` explores the state with the smallest lower bound first.

### Verification

For matrices up to 9 cities, the backend can optionally run brute force after Branch and Bound and compare the answer.

## API

### POST `/api/solve`

Request:

```json
{
  "matrix": [
    [0, 10, 8, 9, 7],
    [10, 0, 10, 5, 6],
    [8, 10, 0, 8, 9],
    [9, 5, 8, 0, 6],
    [7, 6, 9, 6, 0]
  ],
  "verify": true
}
```

Response:

```json
{
  "path": [0, 2, 1, 3, 4, 0],
  "cost": 31,
  "execution_ms": 0.0,
  "verification": {
    "path": [0, 2, 1, 3, 4, 0],
    "cost": 31,
    "matches": true,
    "execution_ms": 0.0
  }
}
```

## Academic Presentation

You can explain the project as:

**Input → Cost Matrix → Matrix Reduction → State-Space Tree → Branching → Lower Bound → Pruning → Optimal Tour**

Time complexity of TSP remains exponential in the worst case, but Branch and Bound can avoid exploring many states through pruning.

## Important

Do not run the frontend by double-clicking the HTML if your browser blocks requests. VS Code Live Server is recommended.

Do not expose this Flask server publicly without adding proper security and validation.
