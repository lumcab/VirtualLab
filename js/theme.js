/* VirtualLab: aplica el tema elegido y ofrece el selector de contraste. */
(() => {
  'use strict';
  const root = document.documentElement;
  const key = 'vl-theme';

  function savedTheme() {
    try {
      return localStorage.getItem(key) === 'light' ? 'light' : 'dark';
    } catch {
      return 'dark';
    }
  }

  function setTheme(theme) {
    root.dataset.theme = theme;
    const button = document.getElementById('themeToggle');
    if (!button) return;
    const dark = theme === 'dark';
    button.textContent = dark ? '☀' : '☾';
    button.setAttribute('aria-pressed', String(dark));
    button.title = dark ? 'Cambiar a modo claro' : 'Cambiar a modo oscuro';
    button.setAttribute('aria-label', button.title);
  }

  function initToggle() {
    const target = document.querySelector('.nav-right') || document.querySelector('.vl-header');
    if (target && !document.getElementById('themeToggle')) {
      const button = document.createElement('button');
      button.type = 'button';
      button.id = 'themeToggle';
      button.className = 'v2-btn v2-btn-ghost theme-toggle';
      button.addEventListener('click', () => {
        const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
        try {
          localStorage.setItem(key, next);
        } catch {
          // El selector funciona en la página incluso si el navegador bloquea el almacenamiento.
        }
        setTheme(next);
      });
      target.append(button);
    }
    setTheme(root.dataset.theme);
  }

  setTheme(savedTheme());
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initToggle, { once: true });
  } else {
    initToggle();
  }
})();
