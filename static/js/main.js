/**
 * Interações mínimas do site (sem dependências):
 *  1. Abre/fecha o menu no mobile.
 *  2. Permite arrastar os carrosséis com o mouse no desktop.
 */
document.addEventListener("DOMContentLoaded", () => {
  // 1. Menu mobile
  const toggle = document.querySelector("[data-menu-toggle]");
  const menu = document.querySelector("[data-menu]");
  if (toggle && menu) {
    toggle.addEventListener("click", () => {
      const open = menu.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", String(open));
    });
  }

  // 2. Arrastar carrossel (o scroll por toque já é nativo via CSS scroll-snap)
  document.querySelectorAll(".carousel").forEach((track) => {
    let startX = 0, startScroll = 0, dragging = false;
    track.addEventListener("mousedown", (e) => {
      dragging = true; startX = e.pageX; startScroll = track.scrollLeft;
      track.style.scrollSnapType = "none";
    });
    window.addEventListener("mouseup", () => {
      if (!dragging) return;
      dragging = false; track.style.scrollSnapType = "";
    });
    track.addEventListener("mousemove", (e) => {
      if (!dragging) return;
      e.preventDefault();
      track.scrollLeft = startScroll - (e.pageX - startX);
    });
  });

  if ("IntersectionObserver" in window) {
    const revealObserver = new IntersectionObserver((entries, observer) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("is-visible");
        observer.unobserve(entry.target);
      });
    }, { threshold: 0.1, rootMargin: "0px 0px -32px 0px" });

    document.querySelectorAll("main > section").forEach((section) => {
      section.classList.add("scroll-reveal");
      revealObserver.observe(section);
    });
  }
});
