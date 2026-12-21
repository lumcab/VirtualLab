(() => {
  const stages = document.querySelectorAll('[data-geogebra-app]');
  if (!stages.length) return;

  let library;
  let nextApplet = 0;
  function loadLibrary() {
    if (!library) {
      library = new Promise((resolve, reject) => {
        const script = document.createElement('script');
        script.src = 'https://www.geogebra.org/apps/deployggb.js';
        script.onload = resolve;
        script.onerror = reject;
        document.head.append(script);
      });
    }
    return library;
  }

  async function mount(stage) {
    const status = stage.querySelector('[role="status"]');
    status.textContent = 'Cargando GeoGebra…';
    try {
      await loadLibrary();
      const host = document.createElement('div');
      host.id = `visualizador-geogebra-${++nextApplet}`;
      stage.append(host);
      const applet = new window.GGBApplet({
        appName: stage.dataset.geogebraApp,
        language: 'es',
        width: stage.clientWidth,
        height: stage.clientHeight,
        showToolBar: true,
        showAlgebraInput: true,
        showMenuBar: false,
        appletOnLoad(api) {
          status.remove();
          if ('ResizeObserver' in window && typeof api.setSize === 'function') {
            new ResizeObserver(() => api.setSize(stage.clientWidth, stage.clientHeight)).observe(stage);
          }
        }
      }, true);
      applet.inject(host.id);
    } catch {
      status.textContent = 'No se pudo cargar GeoGebra. Usa el acceso alternativo debajo del simulador.';
    }
  }

  if (!('IntersectionObserver' in window)) {
    stages.forEach(mount);
    return;
  }
  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (!entry.isIntersecting) return;
      observer.unobserve(entry.target);
      mount(entry.target);
    });
  }, { rootMargin: '320px' });
  stages.forEach(stage => observer.observe(stage));
})();
