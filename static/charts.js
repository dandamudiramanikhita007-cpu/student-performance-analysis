
document.addEventListener("DOMContentLoaded", function () {

    const dataElement = document.getElementById("insights-data");

if (!dataElement) {
    return;
}

const data = JSON.parse(dataElement.textContent);

    if (!data || typeof Chart === "undefined") {
        return;
    }

    // 1. Gender-wise Performance
    const genderCanvas = document.getElementById("genderChart");

    if (genderCanvas) {
        new Chart(genderCanvas, {
            type: "bar",
            data: {
                labels: data.genderLabels,
                datasets: [{
                    label: "Average Final Grade",
                    data: data.genderValues,
                    backgroundColor: ["#8067e8", "#38bdf8"],
                    borderRadius: 8
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    y: {
                        beginAtZero: true,
                        max: 20
                    }
                }
            }
        });
    }

    // 2. Study Time vs Performance
    const studyCanvas = document.getElementById("studyChart");

    if (studyCanvas) {
        const studyLabels = {
            1: "Less than 2 hours",
            2: "2–5 hours",
            3: "5–10 hours",
            4: "More than 10 hours"
        };

        new Chart(studyCanvas, {
            type: "bar",
            data: {
                labels: data.studyLabels.map(value => studyLabels[value]),
                datasets: [{
                    label: "Average Final Grade",
                    data: data.studyValues,
                    backgroundColor: "#38bdf8",
                    borderRadius: 8
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    y: {
                        beginAtZero: true,
                        max: 20
                    }
                }
            }
        });
    }

    // 3. Previous Failures Analysis
    const failureCanvas = document.getElementById("failureChart");

    if (failureCanvas) {
        new Chart(failureCanvas, {
            type: "line",
            data: {
                labels: data.failureLabels,
                datasets: [{
                    label: "Average Final Grade",
                    data: data.failureValues,
                    borderColor: "#8067e8",
                    backgroundColor: "rgba(128, 103, 232, 0.15)",
                    fill: true,
                    tension: 0.3
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    y: {
                        beginAtZero: true,
                        max: 20
                    }
                }
            }
        });
    }

    // 4. Pass and Fail Distribution
    const passFailCanvas = document.getElementById("passFailChart");

    if (passFailCanvas) {
        new Chart(passFailCanvas, {
            type: "doughnut",
            data: {
                labels: ["Passed", "Failed"],
                datasets: [{
                    data: [data.passCount, data.failCount],
                    backgroundColor: ["#22c55e", "#fb923c"],
                    borderWidth: 2
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false
            }
        });
    }

});
