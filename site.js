// 根深のサイトの動き（目次の開け閉め・最初の画面の写真の入れ替え・画面に入ったら浮かぶ・質問の開け閉め）
document.addEventListener("DOMContentLoaded", () => {
  const toggle = document.getElementById("menuToggle");
  const overlay = document.getElementById("menuOverlay");
  const flip = () => {
    const open = document.body.classList.toggle("menu-open");
    toggle.setAttribute("aria-expanded", open);
  };
  toggle.addEventListener("click", flip);
  overlay.addEventListener("click", flip);
  document.querySelectorAll(".menu-panel a").forEach((a) => a.addEventListener("click", () => document.body.classList.remove("menu-open")));
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") document.body.classList.remove("menu-open"); });

  const hero = document.getElementById("store-hero");
  const onScroll = () => document.body.classList.toggle("scrolled-past-hero", hero.getBoundingClientRect().bottom < 80);
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  const still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const slides = document.querySelectorAll(".hero-slide");
  if (slides.length) slides[0].classList.add("active");
  if (slides.length > 1 && !still) {
    let now = 0;
    setInterval(() => {
      slides[now].classList.remove("active");
      now = (now + 1) % slides.length;
      slides[now].classList.add("active");
    }, 6000);
  }

  if ("IntersectionObserver" in window && !still) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry, i) => {
        if (!entry.isIntersecting) return;
        setTimeout(() => entry.target.classList.add("visible"), i * 120);
        io.unobserve(entry.target);
      });
    }, { threshold: 0.15 });
    document.querySelectorAll(".reveal").forEach((el) => io.observe(el));
  } else {
    document.querySelectorAll(".reveal").forEach((el) => el.classList.add("visible"));
  }

  document.querySelectorAll(".faq-q").forEach((q) => q.addEventListener("click", () => {
    const item = q.parentElement;
    const open = item.dataset.open !== "true";
    item.dataset.open = open;
    q.setAttribute("aria-expanded", open);
  }));
});
