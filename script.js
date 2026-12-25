
const menuButton = document.querySelector(".menu-toggle");
const nav = document.querySelector(".nav-links");

if (menuButton && nav) {
  menuButton.addEventListener("click", () => {
    const isOpen = nav.classList.toggle("open");

    menuButton.setAttribute("aria-expanded", String(isOpen));
    menuButton.textContent = isOpen ? "✕" : "☰";
  });

  nav.querySelectorAll("a").forEach(link => {
    link.addEventListener("click", () => {
      nav.classList.remove("open");
      menuButton.setAttribute("aria-expanded", "false");
      menuButton.textContent = "☰";
    });
  });
}

document.querySelectorAll(".year").forEach(element => {
  element.textContent = new Date().getFullYear();
});

const themeButton = document.querySelector(".theme-toggle");

if (themeButton) {
  themeButton.addEventListener("click", () => {
    document.body.classList.toggle("light");

    themeButton.textContent =
      document.body.classList.contains("light")
        ? "Dark theme"
        : "Change theme";
  });
}
document.querySelectorAll(".site-footer").forEach(footer => {
    const credit = document.createElement("p");
    credit.className = "footer-credit";
    credit.textContent = "Made with 🖤";
    footer.appendChild(credit);
});