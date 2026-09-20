const API_URL = "http://127.0.0.1:5000";

const sampleMatrix = [
    [0, 10, 8, 9, 7],
    [10, 0, 10, 5, 6],
    [8, 10, 0, 8, 9],
    [9, 5, 8, 0, 6],
    [7, 6, 9, 6, 0]
];

const cityNames = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";

const cityCount = document.getElementById("cityCount");
const matrixTable = document.getElementById("matrixTable");
const generateBtn = document.getElementById("generateBtn");
const sampleBtn = document.getElementById("sampleBtn");
const solveBtn = document.getElementById("solveBtn");
const verify = document.getElementById("verify");
const results = document.getElementById("results");
const loading = document.getElementById("loading");
const errorBox = document.getElementById("errorBox");
const serverStatus = document.getElementById("serverStatus");

function cityName(index) {
    return cityNames[index];
}

function createMatrix(size, values = null) {
    matrixTable.innerHTML = "";

    const thead = document.createElement("thead");
    const headerRow = document.createElement("tr");

    const empty = document.createElement("th");
    empty.textContent = "";
    headerRow.appendChild(empty);

    for (let j = 0; j < size; j++) {
        const th = document.createElement("th");
        th.textContent = cityName(j);
        headerRow.appendChild(th);
    }

    thead.appendChild(headerRow);
    matrixTable.appendChild(thead);

    const tbody = document.createElement("tbody");

    for (let i = 0; i < size; i++) {
        const row = document.createElement("tr");

        const label = document.createElement("td");
        label.className = "city-label";
        label.textContent = cityName(i);
        row.appendChild(label);

        for (let j = 0; j < size; j++) {
            const cell = document.createElement("td");

            if (i === j) {
                const diag = document.createElement("span");
                diag.className = "diagonal";
                diag.textContent = "0";
                cell.appendChild(diag);
            } else {
                const input = document.createElement("input");
                input.type = "number";
                input.min = "0";
                input.step = "1";
                input.className = "matrix-input";
                input.dataset.row = i;
                input.dataset.col = j;

                if (values && values[i] && values[i][j] !== undefined) {
                    input.value = values[i][j];
                } else {
                    input.value = 1;
                }

                cell.appendChild(input);
            }

            row.appendChild(cell);
        }

        tbody.appendChild(row);
    }

    matrixTable.appendChild(tbody);
}

function getMatrix() {
    const size = Number(cityCount.value);
    const matrix = Array.from({ length: size }, () => Array(size).fill(0));

    document.querySelectorAll(".matrix-input").forEach(input => {
        const i = Number(input.dataset.row);
        const j = Number(input.dataset.col);
        matrix[i][j] = Number(input.value);
    });

    return matrix;
}

function showError(message) {
    errorBox.textContent = message;
    errorBox.classList.remove("hidden");
}

function clearError() {
    errorBox.textContent = "";
    errorBox.classList.add("hidden");
}

function showLoading(value) {
    loading.classList.toggle("hidden", !value);
    solveBtn.disabled = value;
}

function renderRoute(path) {
    const route = document.getElementById("route");
    route.innerHTML = "";

    path.forEach((cityIndex, index) => {
        const node = document.createElement("span");
        node.className = "route-node";
        node.textContent = cityName(cityIndex);
        route.appendChild(node);

        if (index < path.length - 1) {
            const arrow = document.createElement("span");
            arrow.className = "arrow";
            arrow.textContent = "→";
            route.appendChild(arrow);
        }
    });

    document.getElementById("routeLength").textContent =
        `${path.length - 1} edges`;
}

function renderPathDetails(path, matrix) {
    const container = document.getElementById("pathDetails");
    container.innerHTML = "";

    let total = 0;

    for (let i = 0; i < path.length - 1; i++) {
        const from = path[i];
        const to = path[i + 1];
        const edgeCost = matrix[from][to];
        total += edgeCost;

        const row = document.createElement("div");
        row.className = "path-row";
        row.innerHTML = `
            <span>${cityName(from)} → ${cityName(to)}</span>
            <strong>${edgeCost}</strong>
        `;

        container.appendChild(row);
    }

    document.getElementById("verificationCost").textContent = `Total: ${total}`;
}

async function checkServer() {
    try {
        const response = await fetch(`${API_URL}/api/health`);
        if (!response.ok) throw new Error();

        serverStatus.classList.add("online");
        serverStatus.innerHTML =
            '<span class="status-dot"></span> Backend connected';
    } catch {
        serverStatus.classList.remove("online");
        serverStatus.innerHTML =
            '<span class="status-dot"></span> Start Flask backend';
    }
}

async function solveTSP() {
    clearError();

    const matrix = getMatrix();

    for (let i = 0; i < matrix.length; i++) {
        for (let j = 0; j < matrix.length; j++) {
            if (i !== j && (!Number.isFinite(matrix[i][j]) || matrix[i][j] < 0)) {
                showError(`Invalid cost at ${cityName(i)} → ${cityName(j)}.`);
                return;
            }
        }
    }

    showLoading(true);
    results.classList.add("hidden");

    try {
        const response = await fetch(`${API_URL}/api/solve`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                matrix,
                verify: verify.checked
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to solve TSP.");
        }

        document.getElementById("totalCost").textContent = data.cost;
        document.getElementById("executionTime").textContent =
            `${data.execution_ms} ms`;
        document.getElementById("citiesVisited").textContent =
            matrix.length;

        renderRoute(data.path);
        renderPathDetails(data.path, matrix);

        const badge = document.getElementById("verifiedBadge");

        if (data.verification) {
            document.getElementById("verificationCard").classList.remove("hidden");

            if (data.verification.matches) {
                badge.textContent = "✓ Brute-force verified";
            } else {
                badge.textContent = "Verification mismatch";
            }
        } else {
            document.getElementById("verificationCard").classList.add("hidden");
            badge.textContent = "✓ Computed";
        }

        results.classList.remove("hidden");
        results.scrollIntoView({ behavior: "smooth", block: "start" });

    } catch (error) {
        showError(
            `${error.message} Make sure the Flask backend is running on port 5000.`
        );
    } finally {
        showLoading(false);
    }
}

generateBtn.addEventListener("click", () => {
    createMatrix(Number(cityCount.value));
    results.classList.add("hidden");
    clearError();
});

sampleBtn.addEventListener("click", () => {
    cityCount.value = 5;
    createMatrix(5, sampleMatrix);
    clearError();
});

solveBtn.addEventListener("click", solveTSP);

createMatrix(5, sampleMatrix);
checkServer();
setInterval(checkServer, 5000);
