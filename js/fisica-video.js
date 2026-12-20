/* El video funciona independientemente de los laboratorios y cuestionarios. */
(() => {
  'use strict';
  document.querySelectorAll('[data-video-id]').forEach(wrap => {
    const button = wrap.querySelector('button');
    const frame = wrap.querySelector('.ph-video-frame');
    const iframe = frame.querySelector('iframe');
    const help = wrap.parentElement.querySelector('[data-video-help]')
      || wrap.closest('section')?.querySelector('[data-video-help]');
    // YouTube necesita identificar la página que aloja el reproductor.
    if (!/^https?:$/.test(window.location.protocol)) {
      wrap.hidden = true;
      if (help) help.textContent = 'Estás viendo un archivo local. Pulsa «Abrir video en YouTube» para ver la clase.';
      return;
    }
    button.hidden = false;
    button.addEventListener('click', () => {
      const id = wrap.dataset.videoId;
      if (!/^[A-Za-z0-9_-]{11}$/.test(id)) return;
      iframe.src = `https://www.youtube-nocookie.com/embed/${id}?autoplay=1&rel=0&playsinline=1`;
      frame.hidden = false;
      frame.classList.add('visible');
      button.hidden = true;
      iframe.focus();
    });
  });
})();
