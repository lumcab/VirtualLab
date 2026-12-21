/* El video funciona independientemente de los laboratorios y cuestionarios. */
(() => {
  'use strict';
  document.querySelectorAll('[data-video-id]').forEach(wrap => {
    const hasPreviewLink = 'videoPreview' in wrap.dataset;
    const trigger = wrap.querySelector(hasPreviewLink ? 'a.ph-video-preview' : 'button');
    if (!trigger) return;
    const frame = wrap.querySelector('.ph-video-frame');
    const iframe = frame.querySelector('iframe');
    const help = wrap.parentElement.querySelector('[data-video-help]')
      || wrap.closest('section')?.querySelector('[data-video-help]');
    // YouTube necesita identificar la página que aloja el reproductor.
    if (!/^https?:$/.test(window.location.protocol)) {
      if (!hasPreviewLink) wrap.hidden = true;
      if (help) help.textContent = 'Estás viendo un archivo local. Pulsa «Abrir video en YouTube» para ver la clase.';
      return;
    }
    trigger.hidden = false;
    trigger.addEventListener('click', event => {
      if (hasPreviewLink && (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey)) return;
      const id = wrap.dataset.videoId;
      if (!/^[A-Za-z0-9_-]{11}$/.test(id)) return;
      if (hasPreviewLink) event.preventDefault();
      iframe.src = `https://www.youtube-nocookie.com/embed/${id}?autoplay=1&rel=0&playsinline=1`;
      frame.hidden = false;
      frame.classList.add('visible');
      trigger.hidden = true;
      iframe.focus();
    });
  });
})();
