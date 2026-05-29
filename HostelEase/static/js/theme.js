document.addEventListener("DOMContentLoaded", () => {
    const themeToggle = document.getElementById("themeToggle");
    const savedTheme = localStorage.getItem("hostelease-theme") || "dark";
    document.documentElement.dataset.theme = savedTheme;

    if (themeToggle) {
        themeToggle.addEventListener("click", () => {
            const next = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
            document.documentElement.dataset.theme = next;
            localStorage.setItem("hostelease-theme", next);
        });
    }
});
