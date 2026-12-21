(() => {
  const preview = document.querySelector('[data-matter-preview]');
  if (!preview) return;

  const scenes = [...preview.querySelectorAll('.preview-scene')];
  const controls = preview.querySelector('.welcome-preview-controls');
  const button = controls.querySelector('button');
  const status = preview.querySelector('.preview-status');
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const sceneLength = 4000;
  let current = 0;
  let playing = !reducedMotion.matches;
  let inView = !('IntersectionObserver' in window);
  let remaining = sceneLength;
  let startedAt = 0;
  let timer = null;

  function nextScene() {
    timer = null;
    scenes[current].hidden = true;
    scenes[current].classList.remove('preview-playing');
    current = (current + 1) % scenes.length;
    scenes[current].hidden = false;
    status.textContent = scenes[current].querySelector('figcaption').textContent;
    remaining = sceneLength;
    syncPlayback();
  }

  function syncPlayback() {
    const running = playing && inView && !document.hidden;
    preview.toggleAttribute('data-preview-running', running);
    button.textContent = playing ? 'Pausar' : 'Reproducir';

    if (running && timer === null) {
      scenes[current].classList.add('preview-playing');
      startedAt = performance.now();
      timer = window.setTimeout(nextScene, remaining);
    } else if (!running && timer !== null) {
      window.clearTimeout(timer);
      timer = null;
      remaining = Math.max(0, remaining - (performance.now() - startedAt));
    }
  }

  controls.hidden = false;
  status.textContent = scenes[0].querySelector('figcaption').textContent;
  button.addEventListener('click', () => {
    playing = !playing;
    syncPlayback();
  });
  document.addEventListener('visibilitychange', syncPlayback);
  reducedMotion.addEventListener('change', event => {
    if (event.matches) playing = false;
    syncPlayback();
  });

  if (!inView) {
    const observer = new IntersectionObserver(([entry]) => {
      inView = entry.isIntersecting;
      syncPlayback();
    }, { threshold: 0.3 });
    observer.observe(preview);
  }
  syncPlayback();
})();
