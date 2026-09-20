const state = {
  n: 8,
  board: [],
  solutions: [],
  solutionIndex: 0,
  backtracks: 0,
  steps: 0,
  placed: 0,
  running: false,
  paused: false,
  stop: false,
  speed: 4,
  visited: 0,
  totalEstimate: 0
};

const boardEl = document.getElementById("board");
const sizeValue = document.getElementById("sizeValue");
const sizeValue2 = document.getElementById("sizeValue2");
const solveBtn = document.getElementById("solveBtn");
const pauseBtn = document.getElementById("pauseBtn");
const resetBtn = document.getElementById("resetBtn");
const actionText = document.getElementById("actionText");
const iteration = document.getElementById("iteration");
const statusText = document.getElementById("statusText");
const solutionCount = document.getElementById("solutionCount");
const solutionHint = document.getElementById("solutionHint");
const backtrackCount = document.getElementById("backtrackCount");
const stepCount = document.getElementById("stepCount");
const placedCount = document.getElementById("placedCount");
const progressBar = document.getElementById("progressBar");
const progressPercent = document.getElementById("progressPercent");
const speed = document.getElementById("speed");
const speedLabel = document.getElementById("speedLabel");
const solutionPreview = document.getElementById("solutionPreview");
const solutionIndex = document.getElementById("solutionIndex");
const prevSolution = document.getElementById("prevSolution");
const nextSolution = document.getElementById("nextSolution");

function initBoard(n = state.n) {
  state.n = n;
  state.board = Array(n).fill(-1);
  state.solutions = [];
  state.solutionIndex = 0;
  state.backtracks = 0;
  state.steps = 0;
  state.placed = 0;
  state.visited = 0;
  state.totalEstimate = Math.pow(n, n);
  sizeValue.textContent = n;
  sizeValue2.textContent = n;
  placedCount.textContent = `0 / ${n}`;
  renderBoard();
  updateStats();
  renderSolution();
}

function renderBoard(highlights = {}) {
  boardEl.style.gridTemplateColumns = `repeat(${state.n}, 1fr)`;
  boardEl.innerHTML = "";

  for (let row = 0; row < state.n; row++) {
    for (let col = 0; col < state.n; col++) {
      const cell = document.createElement("div");
      cell.className = `cell ${(row + col) % 2 ? "dark" : "light"}`;
      cell.dataset.row = row;
      cell.dataset.col = col;

      if (state.board[row] === col) cell.classList.add("queen");
      if (highlights.checking?.row === row && highlights.checking?.col === col) cell.classList.add("checking");
      if (highlights.safe?.row === row && highlights.safe?.col === col) cell.classList.add("safe");
      if (highlights.conflict?.row === row && highlights.conflict?.col === col) cell.classList.add("conflict");

      boardEl.appendChild(cell);
    }
  }
}

function isSafe(board, row, col) {
  for (let prevRow = 0; prevRow < row; prevRow++) {
    const placed = board[prevRow];
    if (placed === col) return false;
    if (Math.abs(placed - col) === Math.abs(prevRow - row)) return false;
  }
  return true;
}

function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}

function delayForSpeed() {
  // Slider: 1 = slow, 5 = very fast.
  return [360, 190, 95, 38, 12][state.speed - 1];
}

async function waitIfPaused() {
  while (state.paused && !state.stop) await sleep(80);
}

function updateStats() {
  solutionCount.textContent = state.solutions.length;
  backtrackCount.textContent = state.backtracks.toLocaleString();
  stepCount.textContent = state.steps.toLocaleString();
  placedCount.textContent = `${state.placed} / ${state.n}`;
  iteration.textContent = `STEP ${String(state.steps).padStart(4, "0")}`;

  const pct = state.running
    ? Math.min(99, Math.round((state.visited / Math.max(state.totalEstimate, 1)) * 100))
    : (state.solutions.length ? 100 : 0);

  progressBar.style.width = `${pct}%`;
  progressPercent.textContent = `${pct}%`;

  if (!state.solutions.length) solutionHint.textContent = state.running ? "Searching..." : "Search not started";
  else solutionHint.textContent = `${state.solutions.length} arrangement${state.solutions.length === 1 ? "" : "s"} discovered`;
}

async function visualizeCell(type, row, col, message) {
  state.steps++;
  state.visited++;
  actionText.textContent = message;
  renderBoard({ [type]: { row, col } });
  updateStats();
  await waitIfPaused();
  await sleep(delayForSpeed());
}

async function backtrack(row) {
  if (state.stop) return;
  await waitIfPaused();

  if (row === state.n) {
    state.solutions.push(state.board.slice());
    state.placed = row;
    state.steps++;
    actionText.textContent = `Solution #${state.solutions.length} found — no conflicts.`;
    renderBoard();
    updateStats();
    renderSolution();
    await sleep(Math.max(80, delayForSpeed() * 2));
    return;
  }

  for (let col = 0; col < state.n; col++) {
    if (state.stop) return;
    await waitIfPaused();

    const safe = isSafe(state.board, row, col);
    state.visited++;

    if (!safe) {
      state.steps++;
      actionText.textContent = `Conflict at row ${row + 1}, column ${col + 1} — reject.`;
      renderBoard({ conflict: { row, col } });
      updateStats();
      await sleep(Math.max(7, delayForSpeed() * 0.55));
      continue;
    }

    state.steps++;
    actionText.textContent = `Safe position: row ${row + 1}, column ${col + 1} — place queen.`;
    renderBoard({ safe: { row, col } });
    updateStats();
    await sleep(delayForSpeed());

    state.board[row] = col;
    state.placed = Math.max(state.placed, row + 1);
    renderBoard();
    updateStats();
    await sleep(delayForSpeed());

    await backtrack(row + 1);
    if (state.stop) return;

    state.board[row] = -1;
    state.placed = state.board.filter(x => x !== -1).length;
    state.backtracks++;
    state.steps++;
    actionText.textContent = `Backtrack: undo row ${row + 1}, try another column.`;
    renderBoard();
    updateStats();
    await sleep(delayForSpeed());
  }
}

async function runSolver() {
  if (state.running) return;

  state.running = true;
  state.paused = false;
  state.stop = false;
  state.board = Array(state.n).fill(-1);
  state.solutions = [];
  state.solutionIndex = 0;
  state.backtracks = 0;
  state.steps = 0;
  state.placed = 0;
  state.visited = 0;
  state.totalEstimate = Math.pow(state.n, state.n);

  solveBtn.disabled = true;
  pauseBtn.disabled = false;
  statusText.textContent = "BACKTRACKING ACTIVE";
  pauseBtn.textContent = "PAUSE";
  actionText.textContent = "Starting recursive search...";
  renderBoard();
  updateStats();
  renderSolution();

  await backtrack(0);

  if (!state.stop) {
    state.running = false;
    state.placed = 0;
    renderBoard();
    statusText.textContent = "SEARCH COMPLETE";
    actionText.textContent = `Search complete — ${state.solutions.length} solution${state.solutions.length === 1 ? "" : "s"} found.`;
    progressBar.style.width = "100%";
    progressPercent.textContent = "100%";
  } else {
    state.running = false;
    statusText.textContent = "STOPPED";
    actionText.textContent = "Search stopped. Reset or run again.";
  }

  solveBtn.disabled = false;
  pauseBtn.disabled = true;
  updateStats();
  renderSolution();
}

function renderSolution() {
  if (!state.solutions.length) {
    solutionPreview.className = "solution-preview empty";
    solutionPreview.innerHTML = "<span>Run the solver to reveal valid arrangements.</span>";
    solutionIndex.textContent = "0 / 0";
    prevSolution.disabled = true;
    nextSolution.disabled = true;
    return;
  }

  const sol = state.solutions[state.solutionIndex];
  solutionPreview.className = "solution-preview has-solution";

  const mini = document.createElement("div");
  mini.className = "mini-board";
  mini.style.gridTemplateColumns = `repeat(${state.n}, 1fr)`;

  for (let r = 0; r < state.n; r++) {
    for (let c = 0; c < state.n; c++) {
      const cell = document.createElement("div");
      cell.className = `mini-cell ${(r + c) % 2 ? "dark" : "light"}`;
      if (sol[r] === c) cell.textContent = "♛";
      mini.appendChild(cell);
    }
  }

  const meta = document.createElement("div");
  meta.className = "solution-meta";
  meta.innerHTML = `
    <strong>Solution ${state.solutionIndex + 1}</strong>
    <p>Every queen occupies a unique column and no two queens share a diagonal.</p>
    <code>[${sol.join(", ")}]</code>
  `;

  solutionPreview.innerHTML = "";
  solutionPreview.append(mini, meta);

  solutionIndex.textContent = `${state.solutionIndex + 1} / ${state.solutions.length}`;
  prevSolution.disabled = state.solutionIndex === 0;
  nextSolution.disabled = state.solutionIndex === state.solutions.length - 1;
}

document.getElementById("minusBtn").addEventListener("click", () => {
  if (state.running) return;
  initBoard(Math.max(4, state.n - 1));
});

document.getElementById("plusBtn").addEventListener("click", () => {
  if (state.running) return;
  initBoard(Math.min(10, state.n + 1));
});

speed.addEventListener("input", e => {
  state.speed = Number(e.target.value);
  speedLabel.textContent = ["Slow", "Steady", "Medium", "Fast", "Turbo"][state.speed - 1];
});

solveBtn.addEventListener("click", runSolver);

pauseBtn.addEventListener("click", () => {
  state.paused = !state.paused;
  pauseBtn.textContent = state.paused ? "RESUME" : "PAUSE";
  statusText.textContent = state.paused ? "SEARCH PAUSED" : "BACKTRACKING ACTIVE";
});

resetBtn.addEventListener("click", () => {
  state.stop = true;
  state.running = false;
  state.paused = false;
  pauseBtn.disabled = true;
  solveBtn.disabled = false;
  statusText.textContent = "READY TO EXPLORE";
  initBoard(state.n);
  actionText.textContent = "Board reset. Choose a size and start the algorithm.";
});

prevSolution.addEventListener("click", () => {
  if (state.solutionIndex > 0) {
    state.solutionIndex--;
    renderSolution();
  }
});

nextSolution.addEventListener("click", () => {
  if (state.solutionIndex < state.solutions.length - 1) {
    state.solutionIndex++;
    renderSolution();
  }
});

initBoard(8);
