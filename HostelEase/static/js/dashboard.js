document.addEventListener("DOMContentLoaded", () => {
    const links = document.querySelectorAll(".sidebar-nav .nav-link");
    links.forEach((link) => {
        if (link.href === window.location.href || window.location.pathname === new URL(link.href).pathname) {
            link.classList.add("active");
        }
    });

    setTimeout(() => {
        document.querySelectorAll(".toast-stack .alert").forEach((alert) => alert.remove());
    }, 4200);
});
