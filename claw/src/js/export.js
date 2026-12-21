/* ============================================
   🦞 CLAW INTELLIGENCE — EXPORT MODULE
   Export filtered data as CSV or JSON
   ============================================ */

export function setupExport(getFilteredData) {
    const csvBtn = document.getElementById('exportCsv');
    const jsonBtn = document.getElementById('exportJson');

    if (csvBtn) {
        csvBtn.addEventListener('click', () => {
            const data = getFilteredData();
            downloadCSV(data);
        });
    }

    if (jsonBtn) {
        jsonBtn.addEventListener('click', () => {
            const data = getFilteredData();
            downloadJSON(data);
        });
    }
}

function downloadCSV(data) {
    const fields = ['name', 'repo', 'language', 'stars', 'forks', 'open_issues', 'license', 'category', 'last_updated', 'archived', 'description'];
    const header = fields.join(',');
    const rows = data.map(d =>
        fields.map(f => {
            let val = d[f] != null ? String(d[f]) : '';
            if (val.includes(',') || val.includes('"') || val.includes('\n')) {
                val = '"' + val.replace(/"/g, '""') + '"';
            }
            return val;
        }).join(',')
    );

    const csv = [header, ...rows].join('\n');
    download(csv, 'claw_intelligence_export.csv', 'text/csv');
}

function downloadJSON(data) {
    const json = JSON.stringify(data, null, 2);
    download(json, 'claw_intelligence_export.json', 'application/json');
}

function download(content, filename, mime) {
    const blob = new Blob([content], { type: mime });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
}
