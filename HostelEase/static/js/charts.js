function drawDoughnut(canvasId, labels, values) {
    const canvas = document.getElementById(canvasId);
    if (!canvas || typeof Chart === "undefined") return;
    new Chart(canvas, {
        type: "doughnut",
        data: {
            labels,
            datasets: [{
                data: values,
                backgroundColor: ["#6C63FF", "#3B82F6", "#8B5CF6", "#22C55E", "#F59E0B"],
                borderWidth: 0
            }]
        },
        options: {
            cutout: "68%",
            plugins: {
                legend: {
                    position: "bottom",
                    labels: { color: getComputedStyle(document.documentElement).getPropertyValue("--muted") }
                }
            }
        }
    });
}

function drawBar(canvasId, labels, values) {
    const canvas = document.getElementById(canvasId);
    if (!canvas || typeof Chart === "undefined") return;
    new Chart(canvas, {
        type: "bar",
        data: {
            labels,
            datasets: [{
                data: values,
                backgroundColor: ["#6C63FF", "#8B5CF6", "#3B82F6", "#22C55E"],
                borderRadius: 10
            }]
        },
        options: {
            scales: {
                x: { ticks: { color: "#94A3B8" }, grid: { display: false } },
                y: { ticks: { color: "#94A3B8" }, grid: { color: "rgba(148,163,184,0.12)" } }
            },
            plugins: { legend: { display: false } }
        }
    });
}
