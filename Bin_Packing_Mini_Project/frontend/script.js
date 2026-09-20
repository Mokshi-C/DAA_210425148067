const API_URL = "http://127.0.0.1:5000";

const sampleItems = [
    0.5, 0.7, 0.3, 0.9, 0.2,
    0.6, 0.8, 0.4, 0.1, 0.5
];

const capacityInput = document.getElementById("capacity");
const itemsInput = document.getElementById("items");
const solveButton = document.getElementById("solveButton");
const sampleButton = document.getElementById("sampleButton");
const errorBox = document.getElementById("error");
const statusBox = document.getElementById("serverStatus");

function showError(message) {
    errorBox.textContent = message;
    errorBox.classList.remove("hidden");
}

function clearError() {
    errorBox.textContent = "";
    errorBox.classList.add("hidden");
}

function parseItems() {
    return itemsInput.value
        .split(",")
        .map(value => value.trim())
        .filter(value => value !== "")
        .map(Number);
}

function formatNumber(value) {
    return Number(value).toFixed(2).replace(/\.00$/, "");
}

function renderBins(containerId, bins) {
    const container = document.getElementById(containerId);
    container.innerHTML = "";

    bins.forEach(bin => {
        const wrapper = document.createElement("div");
        wrapper.className = "bin";

        const top = document.createElement("div");
        top.className = "bin-top";
        top.innerHTML = `
            <strong>Bin ${bin.number}</strong>
            <span>${formatNumber(bin.used)} / ${formatNumber(currentCapacity)}</span>
        `;

        const items = document.createElement("div");
        items.className = "bin-items";
        items.textContent = `[${bin.items.map(formatNumber).join(", ")}]`;

        const bar = document.createElement("div");
        bar.className = "bar";

        const fill = document.createElement("div");
        fill.className = "fill";
        fill.style.width = `${Math.min(bin.percentage, 100)}%`;

        bar.appendChild(fill);
        wrapper.appendChild(top);
        wrapper.appendChild(items);
        wrapper.appendChild(bar);
        container.appendChild(wrapper);
    });
}

let currentCapacity = 1;

function renderResults(data) {
    currentCapacity = data.capacity;

    document.getElementById("itemCount").textContent = data.items.length;
    document.getElementById("totalSize").textContent = formatNumber(data.sum);
    document.getElementById("lowerBound").textContent = data.lower_bound;
    document.getElementById("capacityResult").textContent = formatNumber(data.capacity);

    document.getElementById("ffCount").textContent = data.algorithms.FF.count;
    document.getElementById("ffdCount").textContent = data.algorithms.FFD.count;
    document.getElementById("bfdCount").textContent = data.algorithms.BFD.count;

    renderBins("ffBins", data.algorithms.FF.bins);
    renderBins("ffdBins", data.algorithms.FFD.bins);
    renderBins("bfdBins", data.algorithms.BFD.bins);

    const body = document.getElementById("comparisonBody");
    body.innerHTML = "";

    const algorithms = [
        ["First Fit", data.algorithms.FF.count],
        ["First Fit Decreasing", data.algorithms.FFD.count],
        ["Best Fit Decreasing", data.algorithms.BFD.count]
    ];

    algorithms.forEach(([name, count]) => {
        const row = document.createElement("tr");
        row.innerHTML = `
            <td>${name}</td>
            <td>${count}</td>
            <td>${data.lower_bound}</td>
            <td>${count - data.lower_bound}</td>
        `;
        body.appendChild(row);
    });

    document.getElementById("summary").classList.remove("hidden");
    document.getElementById("results").classList.remove("hidden");
    document.getElementById("comparison").classList.remove("hidden");
}

async function solve() {
    clearError();

    const capacity = Number(capacityInput.value);
    const items = parseItems();

    if (!Number.isFinite(capacity) || capacity <= 0) {
        showError("Enter a valid bin capacity.");
        return;
    }

    if (items.length === 0 || items.some(x => !Number.isFinite(x))) {
        showError("Enter valid comma-separated item sizes.");
        return;
    }

    if (items.some(x => x <= 0)) {
        showError("Item sizes must be greater than 0.");
        return;
    }

    if (items.some(x => x > capacity)) {
        showError("Every item must be less than or equal to the bin capacity.");
        return;
    }

    solveButton.disabled = true;
    solveButton.textContent = "Running...";

    try {
        const response = await fetch(`${API_URL}/api/solve`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                items,
                capacity
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Could not process the input.");
        }

        renderResults(data);
    } catch (error) {
        showError(
            `${error.message} Make sure the Flask backend is running on port 5000.`
        );
    } finally {
        solveButton.disabled = false;
        solveButton.textContent = "Run Algorithms";
    }
}

async function checkServer() {
    try {
        const response = await fetch(`${API_URL}/api/health`);

        if (!response.ok) {
            throw new Error();
        }

        statusBox.textContent = "Server connected";
        statusBox.classList.add("online");
    } catch {
        statusBox.textContent = "Server not running";
        statusBox.classList.remove("online");
    }
}

sampleButton.addEventListener("click", () => {
    capacityInput.value = "1";
    itemsInput.value = sampleItems.join(", ");
    clearError();
});

solveButton.addEventListener("click", solve);

checkServer();
setInterval(checkServer, 5000);
