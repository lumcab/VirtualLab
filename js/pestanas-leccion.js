/* ── PESTAÑAS DE TEORÍA ── */
(function () {
  const list = document.querySelector('[data-lesson-tabs]');
  if (!list) return;
  const buttons = [...list.querySelectorAll('.v2-tab')];
  list.setAttribute('role', 'tablist');
  list.setAttribute('aria-label', list.dataset.lessonTabs);

  function select(tab) {
    buttons.forEach(button => {
      const active = button === tab;
      const panel = document.getElementById(button.dataset.tab);
      button.classList.toggle('active', active);
      button.setAttribute('aria-selected', String(active));
      button.tabIndex = active ? 0 : -1;
      panel.classList.toggle('active', active);
      panel.hidden = !active;
    });
  }

  buttons.forEach((button, index) => {
    const panel = document.getElementById(button.dataset.tab);
    button.type = 'button';
    button.id = 'tab-' + panel.id;
    button.setAttribute('role', 'tab');
    button.setAttribute('aria-controls', panel.id);
    panel.setAttribute('role', 'tabpanel');
    panel.setAttribute('aria-labelledby', button.id);
    button.addEventListener('click', () => select(button));
    button.addEventListener('keydown', event => {
      let next = index;
      if (event.key === 'ArrowRight') next = (index + 1) % buttons.length;
      else if (event.key === 'ArrowLeft') next = (index + buttons.length - 1) % buttons.length;
      else if (event.key === 'Home') next = 0;
      else if (event.key === 'End') next = buttons.length - 1;
      else return;
      event.preventDefault();
      select(buttons[next]);
      buttons[next].focus();
    });
  });
  select(buttons.find(button => button.classList.contains("active")) || buttons[0]);
})();
