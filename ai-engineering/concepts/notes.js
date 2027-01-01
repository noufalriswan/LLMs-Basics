/* Brightpath Academy · scroll-reveal, diagram drawing, sticky-bar shadow */
{
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.documentElement.classList.add('js');

  // 1. Navbar gets a shadow once you scroll
  const bar = document.querySelector('.topbar');
  const onScroll = () => bar && bar.classList.toggle('scrolled', scrollY > 6);
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // 2. Mark blocks to reveal, with a small stagger between siblings
  const SEL = '.sh, figure, .why, .out, table, .chain li, .tl li, .map li, .card, details, .key, .stack-bar, .legend-rows, .chips, .bars, .tline, .panes, .stats, ol.jr li, .next a, .ctl, p.now';
  const blocks = [...document.querySelectorAll(SEL)].filter(el => !el.closest('.hero'));
  const count = new Map();
  blocks.forEach(el => {
    const p = el.parentElement, i = count.get(p) || 0;
    count.set(p, i + 1);
    el.classList.add('rv');
    el.style.setProperty('--d', (Math.min(i, 6) * 0.07) + 's');
  });

  // 3. Prepare diagram lines so they "draw" themselves
  function prepDraw(fig) {
    const svg = fig.querySelector('svg');
    if (!svg) return [];
    const lines = [...svg.querySelectorAll('line, polyline, path')].filter(el =>
      !el.closest('defs') && !el.classList.contains('flow') && !el.closest('.flow') &&
      getComputedStyle(el).strokeDasharray === 'none' && getComputedStyle(el).stroke !== 'none');
    lines.forEach(el => {
      let len = 0;
      try { len = el.getTotalLength(); } catch (e) { len = 0; }
      if (!len) return;
      el.dataset.len = len;
      el.style.strokeDasharray = len;
      el.style.strokeDashoffset = len;
    });
    [...svg.querySelectorAll('rect, circle')].forEach((r, i) => r.style.setProperty('--pd', (Math.min(i, 14) * 0.05) + 's'));
    return lines.filter(el => el.dataset.len);
  }
  function draw(lines) {
    lines.forEach((el, i) => {
      el.style.transition = `stroke-dashoffset 1s cubic-bezier(.4,.1,.2,1) ${0.2 + Math.min(i, 20) * 0.04}s`;
      requestAnimationFrame(() => { el.style.strokeDashoffset = 0; });
      el.addEventListener('transitionend', () => {
        el.style.strokeDasharray = ''; el.style.strokeDashoffset = ''; el.style.transition = '';
      }, { once: true });
    });
  }

  const show = el => {
    el.classList.add('in');
    if (el.matches('figure') && el._lines) draw(el._lines);
  };

  if (reduce || !('IntersectionObserver' in window)) {
    blocks.forEach(el => el.classList.add('in'));
  } else {
    blocks.forEach(el => { if (el.matches('figure')) el._lines = prepDraw(el); });
    const io = new IntersectionObserver(entries => {
      entries.forEach(e => { if (e.isIntersecting) { show(e.target); io.unobserve(e.target); } });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    blocks.forEach(el => io.observe(el));
  }

  // 4. Footer "Back to top" button
  document.querySelectorAll('.totop').forEach(b => b.addEventListener('click', () => {
    scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
    const first = document.querySelector('.topbar .brand'); if (first) first.focus({ preventScroll: true });
  }));
}
