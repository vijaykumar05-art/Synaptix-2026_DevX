// ===============================
// Talent Align - Frontend Logic
// ===============================

// Smooth fade-in effect
document.addEventListener("DOMContentLoaded", function () {
    document.body.style.opacity = 0;
    setTimeout(() => {
        document.body.style.transition = "opacity 0.6s ease-in-out";
        document.body.style.opacity = 1;
    }, 100);
});


// ===============================
// Internship Weight Validation
// ===============================

function validateWeights() {
    let python = parseInt(document.getElementById("Python")?.value || 0);
    let ml = parseInt(document.getElementById("ML")?.value || 0);
    let sql = parseInt(document.getElementById("SQL")?.value || 0);
    let comm = parseInt(document.getElementById("Communication")?.value || 0);

    let total = python + ml + sql + comm;

    let totalDisplay = document.getElementById("totalWeight");

    if (totalDisplay) {
        totalDisplay.innerHTML = "Total Weight: " + total + "%";

        if (total !== 100) {
            totalDisplay.style.color = "red";
        } else {
            totalDisplay.style.color = "green";
        }
    }
}


// ===============================
// Auto Attach Event Listeners
// ===============================

window.onload = function () {
    let inputs = document.querySelectorAll("input[type='number']");
    inputs.forEach(input => {
        input.addEventListener("input", validateWeights);
    });
};