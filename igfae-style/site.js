// Shared behaviour for every page of the IGFAE-style site.
// Each block checks that its elements exist, so pages only get what they use.

// ---------- Theme toggle (light / dark) ----------
(function () {
  const KEY = 'igfae_theme';                                              // localStorage key for the chosen theme
  const root = document.documentElement;                                  // <html>, carries data-theme
  const btn = document.querySelector('.theme-btn');                       // toggle button in the top bar
  if (!btn) return;                                                       // page without a toggle: nothing to do
  const media = window.matchMedia('(prefers-color-scheme: dark)');        // the system preference
  const current = () => root.dataset.theme || (media.matches ? 'dark' : 'light'); // explicit choice wins over system
  function render() {
    const dark = current() === 'dark';                                    // is the page dark right now?
    const label = dark ? (btn.dataset.light || 'Light') : (btn.dataset.dark || 'Dark'); // localised labels from the button
    btn.querySelector('.theme-label').textContent = label;                // label names the mode you switch to
    btn.setAttribute('aria-pressed', dark);                               // expose state to assistive tech
  }
  btn.addEventListener('click', () => {
    const next = current() === 'dark' ? 'light' : 'dark';                 // flip the effective theme
    root.dataset.theme = next;                                            // apply it immediately
    try { localStorage.setItem(KEY, next); } catch (e) {}                 // remember it (may fail in private mode)
    render();                                                             // update the button label
  });
  media.addEventListener('change', render);                               // follow system changes when no choice is stored
  render();                                                               // initial label
})();

// ---------- Mobile menu ----------
(function () {
  const menuBtn = document.querySelector('.menu-btn');                    // "Menu" pill, visible on small screens
  const nav = document.getElementById('mainnav');                         // the main navigation list
  if (!menuBtn || !nav) return;
  menuBtn.addEventListener('click', () => {
    const open = nav.classList.toggle('is-open');                         // show/hide the nav panel
    menuBtn.setAttribute('aria-expanded', open);                          // keep a11y state in sync
  });
  nav.querySelectorAll('a').forEach(a => a.addEventListener('click', () => nav.classList.remove('is-open'))); // close after navigating
})();

// ---------- Hero slider (home page only) ----------
(function () {
  const slides = document.querySelectorAll('.slide');                     // all hero slides
  const dots = document.querySelectorAll('.dots button');                 // one dot per slide
  if (slides.length < 2) return;
  let current = 0;                                                        // index of the visible slide
  function show(i) {
    slides[current].classList.remove('is-active');                        // hide old slide
    dots[current].classList.remove('is-active');                          // un-highlight old dot
    current = (i + slides.length) % slides.length;                        // wrap index around
    slides[current].classList.add('is-active');                           // show new slide
    dots[current].classList.add('is-active');                             // highlight new dot
  }
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches; // respect reduced-motion users
  let timer = reduce ? null : setInterval(() => show(current + 1), 7000); // auto-advance every 7 s
  dots.forEach((d, i) => d.addEventListener('click', () => {              // manual navigation restarts the timer
    clearInterval(timer); show(i);
    if (!reduce) timer = setInterval(() => show(current + 1), 7000);
  }));
})();

// ---------- Lightbox for the photo grid (home page only) ----------
(function () {
  const lb = document.getElementById('lightbox');                         // overlay element
  if (!lb) return;
  const img = document.getElementById('lightbox-img');                    // large image inside the overlay
  const cap = document.getElementById('lightbox-caption');                // caption under it
  document.querySelectorAll('.gallery figure').forEach(f => f.addEventListener('click', () => {
    img.src = f.querySelector('img').src;                                 // copy the clicked photo
    cap.textContent = f.querySelector('figcaption').textContent;          // copy its caption
    lb.classList.add('is-open');                                          // open the overlay
  }));
  lb.addEventListener('click', e => { if (e.target !== img) lb.classList.remove('is-open'); }); // click outside closes
  document.addEventListener('keydown', e => { if (e.key === 'Escape') lb.classList.remove('is-open'); }); // Esc closes
})();

// ---------- Jump bar: highlight the section in view (papers + CV) ----------
(function () {
  const links = document.querySelectorAll('.jump a[href^="#"]');          // in-page section pills
  if (!links.length || !('IntersectionObserver' in window)) return;
  const byId = new Map([...links].map(a => [a.getAttribute('href').slice(1), a])); // section id -> pill
  const obs = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (!e.isIntersecting) return;                                      // only react to sections entering view
      links.forEach(a => a.classList.remove('is-active'));                // clear old highlight
      const a = byId.get(e.target.id);
      if (a) { a.classList.add('is-active'); a.scrollIntoView({ block: 'nearest', inline: 'nearest' }); } // highlight + keep pill visible
    });
  }, { rootMargin: '-30% 0px -60% 0px' });                                // a section counts as "in view" near the top third
  byId.forEach((_, id) => { const s = document.getElementById(id); if (s) obs.observe(s); });
})();
