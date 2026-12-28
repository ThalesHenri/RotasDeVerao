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

  document.querySelectorAll("[data-hero-carousel]").forEach((hero) => {
    const images = [...hero.querySelectorAll(".hero__image")];
    const dotsContainer = hero.querySelector("[data-hero-dots]");
    const prev = hero.querySelector("[data-hero-prev]");
    const next = hero.querySelector("[data-hero-next]");
    if (!images.length) return;

    let current = 0;
    let timer;
    const dots = images.map((_, index) => {
      const dot = document.createElement("button");
      dot.type = "button";
      dot.className = "hero__dot";
      dot.setAttribute("aria-label", `Mostrar imagem ${index + 1}`);
      dot.addEventListener("click", () => show(index));
      dotsContainer?.appendChild(dot);
      return dot;
    });

    const show = (index) => {
      current = (index + images.length) % images.length;
      images.forEach((image, imageIndex) => image.classList.toggle("is-active", imageIndex === current));
      dots.forEach((dot, dotIndex) => dot.classList.toggle("is-active", dotIndex === current));
    };

    const stop = () => window.clearInterval(timer);
    const start = () => {
      stop();
      if (window.matchMedia("(prefers-reduced-motion: reduce)").matches || images.length < 2) return;
      timer = window.setInterval(() => show(current + 1), 6000);
    };

    prev?.addEventListener("click", () => { show(current - 1); start(); });
    next?.addEventListener("click", () => { show(current + 1); start(); });
    hero.addEventListener("mouseenter", stop);
    hero.addEventListener("mouseleave", start);
    show(0);
    start();
  });

  document.querySelectorAll("[data-tour-gallery]").forEach((gallery) => {
    const track = gallery.querySelector("[data-gallery-track]");
    const controls = gallery.querySelector("[data-gallery-controls]");
    const slides = track?.querySelectorAll(".tour-gallery__slide");
    if (!track || !controls || !slides) return;
    controls.hidden = slides.length < 2;

    controls.addEventListener("click", (event) => {
      const direction = event.target.closest("[data-gallery-next]") ? 1
        : event.target.closest("[data-gallery-prev]") ? -1
        : 0;
      if (!direction) return;
      const target = Math.max(0, Math.min(track.scrollWidth - track.clientWidth, track.scrollLeft + direction * track.clientWidth));
      track.scrollTo({
        left: target,
        behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth",
      });
    });

    const lightbox = gallery.querySelector("[data-gallery-lightbox]");
    const lightboxImage = lightbox?.querySelector("[data-lightbox-image]");
    const lightboxCaption = lightbox?.querySelector("[data-lightbox-caption]");
    const lightboxCounter = lightbox?.querySelector("[data-lightbox-counter]");
    const openButtons = [...gallery.querySelectorAll("[data-gallery-open]")];
    let lightboxIndex = 0;

    const showLightbox = (index) => {
      if (!lightbox || !lightboxImage || !openButtons.length) return;
      lightboxIndex = (index + openButtons.length) % openButtons.length;
      const sourceButton = openButtons[lightboxIndex];
      const sourceImage = sourceButton.querySelector("img");
      lightboxImage.src = sourceImage?.src || "";
      lightboxImage.alt = sourceImage?.alt || "Foto do passeio";
      if (lightboxCaption) lightboxCaption.textContent = sourceImage?.alt || "";
      if (lightboxCounter) lightboxCounter.textContent = `${lightboxIndex + 1} / ${openButtons.length}`;
    };

    openButtons.forEach((button, index) => {
      button.addEventListener("click", () => {
        if (!lightbox) return;
        showLightbox(index);
        if (typeof lightbox.showModal === "function") lightbox.showModal();
      });
    });

    lightbox?.querySelector("[data-lightbox-close]")?.addEventListener("click", () => lightbox.close());
    lightbox?.querySelector("[data-lightbox-prev]")?.addEventListener("click", () => showLightbox(lightboxIndex - 1));
    lightbox?.querySelector("[data-lightbox-next]")?.addEventListener("click", () => showLightbox(lightboxIndex + 1));
    lightbox?.addEventListener("click", (event) => {
      if (event.target === lightbox) lightbox.close();
    });
    lightbox?.addEventListener("keydown", (event) => {
      if (event.key === "ArrowLeft") showLightbox(lightboxIndex - 1);
      if (event.key === "ArrowRight") showLightbox(lightboxIndex + 1);
    });

    track.addEventListener("keydown", (event) => {
      if (event.key !== "ArrowLeft" && event.key !== "ArrowRight") return;
      event.preventDefault();
      const direction = event.key === "ArrowRight" ? 1 : -1;
      track.scrollBy({ left: direction * track.clientWidth, behavior: "smooth" });
    });
  });

  const tideLoader = document.querySelector("[data-tide-loader]");
  if (tideLoader) {
    const loaderText = tideLoader.querySelector("[data-tide-loader-text]");
    let checks = 0;

    const checkTideStatus = async () => {
      checks += 1;
      try {
        const response = await fetch("status/", { headers: { "Accept": "application/json" } });
        if (!response.ok) throw new Error("Status unavailable");
        const data = await response.json();

        const progress = tideLoader.querySelector("[data-tide-progress]");
        const progressFill = tideLoader.querySelector("[data-tide-progress-fill]");
        const progressLabel = tideLoader.querySelector("[data-tide-progress-label]");
        if (progress) progress.setAttribute("aria-valuenow", String(data.percent || 0));
        if (progressFill) progressFill.style.width = `${data.percent || 0}%`;
        if (progressLabel) progressLabel.textContent = `${data.processed || 0} de ${data.total || 14} dias · ${data.percent || 0}%`;

        if (data.status === "synced") {
          tideLoader.hidden = true;
          window.location.reload();
          return;
        }

        if (data.status === "error") {
          tideLoader.hidden = false;
          if (loaderText) loaderText.textContent = "Não foi possível atualizar agora. Tentaremos novamente.";
        }

        if (checks < 30) window.setTimeout(checkTideStatus, 2000);
        else tideLoader.hidden = false;
      } catch (_) {
        if (checks < 30) window.setTimeout(checkTideStatus, 2000);
      }
    };

    if (!tideLoader.hidden) checkTideStatus();
  }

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
