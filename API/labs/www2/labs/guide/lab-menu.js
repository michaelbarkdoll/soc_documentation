// The complete list is visible without scripting. Keep the global menu separate from the lesson steps.
(() => {
  const root = document.querySelector('.labs-nav');
  if (!root) return;
  const button = root.querySelector('button');
  const list = root.querySelector('#lab-links');
  const compact = window.matchMedia('(max-width: 68rem)');
  function display(show) {
    list.hidden = !show;
    button.setAttribute('aria-expanded', String(show));
  }
  function layout() {
    if (compact.matches && list.contains(document.activeElement)) {
      button.hidden = false;
      button.focus();
    }
    const fromButton = button === document.activeElement;
    button.hidden = !compact.matches;
    display(!compact.matches);
    if (fromButton && button.hidden) (list.querySelector('[aria-current]') || list.querySelector('a')).focus();
  }
  button.addEventListener('click', () => display(list.hidden));
  root.addEventListener('keydown', e => {
    if (e.key === 'Escape' && compact.matches && !list.hidden) {
      display(false);
      button.focus();
    }
  });
  list.addEventListener('click', e => {
    if (compact.matches && e.target.closest('a')) display(false);
  });
  compact.addEventListener('change', layout);
  layout();
})();
