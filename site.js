// Underline the current chapter in the top bar.
const links = [...document.querySelectorAll(".top nav a")];
const chapters = [...document.querySelectorAll(".chapter")];
if (chapters.length) {
  const mark = () => {
    const y = innerHeight * 0.35;
    const now = chapters.find((c) => { const r = c.getBoundingClientRect(); return r.top <= y && r.bottom > y; });
    document.body.classList.toggle("past", !!now || scrollY > innerHeight);
    links.forEach((a) => now && a.classList.contains(now.id) ? a.setAttribute("aria-current", "true") : a.removeAttribute("aria-current"));
  };
  addEventListener("scroll", mark, { passive: true });
  mark();
} else {
  links.forEach((a) => document.body.classList.contains(a.className) && a.setAttribute("aria-current", "true"));
}

// Board table and scale drawing highlight each other.
document.querySelectorAll("[data-n]").forEach((el) => {
  const set = (on) => document.querySelectorAll(`.scale [data-n="${el.dataset.n}"]`).forEach((b) => b.classList.toggle("on", on));
  el.addEventListener("mouseenter", () => set(true));
  el.addEventListener("mouseleave", () => set(false));
});
