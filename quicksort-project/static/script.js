const runBtn = document.getElementById('runBtn');
const nInput = document.getElementById('nInput');
const status = document.getElementById('status');
const body = document.getElementById('resultsBody');

runBtn.addEventListener('click', async () => {
  const n = parseInt(nInput.value, 10) || 2000;
  runBtn.disabled = true;
  status.textContent = 'Running sorts on the server...';
  body.innerHTML = '';

  try {
    const res = await fetch('/api/run', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ n })
    });
    if (!res.ok) throw new Error('Server error');
    const data = await res.json();

    data.forEach(row => {
      const tr = document.createElement('tr');
      tr.innerHTML = `
        <td>${row.case}</td>
        <td>${row.dqs_comparisons}</td>
        <td>${row.dqs_time_ms}</td>
        <td>${row.rqs_comparisons}</td>
        <td>${row.rqs_time_ms}</td>
      `;
      body.appendChild(tr);
    });
    status.textContent = `Done — N = ${n}`;
  } catch (err) {
    status.textContent = 'Error running test: ' + err.message;
  } finally {
    runBtn.disabled = false;
  }
});

// Auto-run once on load
runBtn.click();
