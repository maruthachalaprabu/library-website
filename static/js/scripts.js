document.addEventListener("DOMContentLoaded", function() {
    console.log("Library Management System JS loaded ✅");

    const deleteLinks = document.querySelectorAll("a[data-confirm='delete']");
    deleteLinks.forEach(link => {
        link.addEventListener("click", function(e) {
            if (!confirm("Are you sure you want to delete this item?")) {
                e.preventDefault();
            }
        });
    });

    const menuToggle = document.querySelector("#menu-toggle");
    const navMenu = document.querySelector("nav");
    if (menuToggle) {
        menuToggle.addEventListener("click", function() {
            navMenu.classList.toggle("open");
        });
    }
});
