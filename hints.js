// Hints: anything with data-hint (a term marked <span class="term">, a point in
// a chart) shows its text in one shared bubble, on hover, on keyboard focus
// and on a tap.
// The bubble is placed under the term and kept inside the window.
(() => {
  const terms = document.querySelectorAll('[data-hint]');
  if (!terms.length) return;

  const tip = document.createElement('div');
  tip.className = 'hint';
  tip.id = 'hint';
  tip.setAttribute('role', 'tooltip');
  tip.hidden = true;
  document.body.append(tip);

  let shown = null;

  const hide = () => {
    if (!shown) return;
    shown.removeAttribute('aria-describedby');
    shown = null;
    tip.hidden = true;
  };

  const show = (term) => {
    hide();
    shown = term;
    term.setAttribute('aria-describedby', 'hint');
    tip.textContent = term.dataset.hint;
    // Measured at the left edge, where nothing squeezes its width.
    tip.style.left = '0';
    tip.style.top = '0';
    tip.hidden = false;

    const margin = 12;
    // A term broken over two lines: the bubble goes under its first part.
    const box = term.getClientRects()[0] ?? term.getBoundingClientRect();
    const width = tip.offsetWidth;
    const height = tip.offsetHeight;
    const maxLeft = document.documentElement.clientWidth - width - margin;
    const left = Math.max(margin, Math.min(box.left + box.width / 2 - width / 2, maxLeft));
    const below = box.bottom + 6;
    const above = box.top - 6 - height;
    const top = below + height > window.innerHeight - margin && above > margin ? above : below;
    tip.style.left = `${left + window.scrollX}px`;
    tip.style.top = `${top + window.scrollY}px`;
  };

  for (const term of terms) {
    // Terms in the text are reachable by keyboard; a chart's points are not
    // (its numbers are in the table under it).
    if (term.classList.contains('term')) term.tabIndex = 0;
    term.addEventListener('mouseenter', () => show(term));
    term.addEventListener('mouseleave', hide);
    term.addEventListener('focus', () => show(term));
    term.addEventListener('blur', hide);
  }
  addEventListener('keydown', (event) => { if (event.key === 'Escape') hide(); });
})();
