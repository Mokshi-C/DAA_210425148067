
async function searchElement() {
    const arrayInput = document.getElementById("array").value.trim();
    const targetInput = document.getElementById("target").value.trim();
    const resultDiv = document.getElementById("result");

    if (!arrayInput || !targetInput) {
        resultDiv.innerHTML = `<p class="error-msg" style="color: #ff5555; font-weight: bold;">Please fill in both fields.</p>`;
        return;
    }

    resultDiv.innerHTML = `<p>Searching...</p>`;

    try {
        const response = await fetch("/search", {
            method: "POST",
            headers: {"Content-Type":"application/json"},
            body: JSON.stringify({array: arrayInput, target: targetInput})
        });

        const data = await response.json();

        if (!response.ok) {
            resultDiv.innerHTML = `<p class="error-msg" style="color: #ff5555; font-weight: bold;">Error: ${data.error || 'Failed to perform search'}</p>`;
            return;
        }

        if (data.index === -1) {
            resultDiv.innerHTML = `
            <h3>Result</h3>
            <p style="color: #ffaa00; font-weight: bold;">Element not found in the array.</p>
            <p><b>Comparisons:</b> ${data.comparisons}</p>
            <p><b>Execution Time:</b> ${data.time} ms</p>`;
        } else {
            resultDiv.innerHTML = `
            <h3>Result</h3>
            <p style="color: #00aa00; font-weight: bold;">Element found at index: ${data.index}</p>
            <p><b>Comparisons:</b> ${data.comparisons}</p>
            <p><b>Execution Time:</b> ${data.time} ms</p>`;
        }
    } catch (error) {
        resultDiv.innerHTML = `<p class="error-msg" style="color: #ff5555; font-weight: bold;">Error connecting to the server. Please make sure the backend server is running.</p>`;
    }
}
