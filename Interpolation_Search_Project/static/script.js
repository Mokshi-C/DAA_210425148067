
async function searchElement() {
    const array = document.getElementById("array").value;
    const target = document.getElementById("target").value;

    const response = await fetch("/search", {
        method: "POST",
        headers: {"Content-Type":"application/json"},
        body: JSON.stringify({array: array, target: target})
    });

    const data = await response.json();

    document.getElementById("result").innerHTML = `
    <h3>Result</h3>
    <p><b>Index:</b> ${data.index}</p>
    <p><b>Comparisons:</b> ${data.comparisons}</p>
    <p><b>Execution Time:</b> ${data.time} seconds</p>`;
}
