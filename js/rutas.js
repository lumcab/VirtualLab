/* Interfaz de rutas: búsqueda de temas y comprobación de respuestas.
   Se carga en todas las páginas generadas (portada, áreas, guías y lecciones). */
(() => {
  'use strict';

  // Las rutas generadas comparten el selector de las lecciones heredadas.
  if (!document.documentElement.dataset.theme && document.currentScript) {
    const script = document.createElement('script');
    script.src = new URL('theme.js', document.currentScript.src).href;
    document.head.append(script);
  }

  // ── Búsqueda por texto (portada e índices de área) ──
  const search = document.getElementById('buscar');
  const normalize = text => text.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  if (search) {
    const topics = [...document.querySelectorAll('[data-search]')];
    const home = document.querySelector('.vl-home-results');
    function filter() {
      const words = normalize(search.value).trim().split(/\s+/).filter(Boolean);
      let count = 0;
      topics.forEach(topic => {
        const visible = words.every(word => normalize(topic.dataset.search).includes(word));
        topic.hidden = !visible;
        if (visible) count++;
      });
      if (home) home.hidden = words.length === 0;
      document.querySelectorAll('.vl-block').forEach(block => {
        block.hidden = ![...block.querySelectorAll('[data-search]')].some(topic => !topic.hidden);
      });
      document.getElementById('resultados').textContent = home && !words.length ? 'Busca un tema o elige una materia para comenzar.' : `${count} ${count === 1 ? 'tema encontrado' : 'temas encontrados'}`;
      document.getElementById('sin-resultados').hidden = count !== 0;
    }
    search.addEventListener('input', filter);
    document.querySelectorAll('.index-stages a[href^="#"]').forEach(link => {
      link.addEventListener('click', () => {
        if (!search.value) return;
        search.value = '';
        filter();
      });
    });
    filter();
  }

  // ── Soluciones desplegables ──
  document.querySelectorAll('.vl-lesson summary').forEach(summary => {
    summary.addEventListener('keydown', event => {
      if (event.target !== summary || (event.key !== 'Enter' && event.key !== ' ')) return;
      event.preventDefault();
      if (!event.repeat) summary.click();
    });
  });

  // ── Comprobación de respuestas en guías y prácticas ──
  document.querySelectorAll('form[data-answer]').forEach(form => {
    form.addEventListener('submit', event => {
      event.preventDefault();
      const raw = form.elements.respuesta.value.trim().replace(/−/g, '-').replace(',', '.');
      const feedback = form.querySelector('.vl-feedback');
      if (!/^[+-]?(?:\d+(?:\.\d*)?|\.\d+)$/.test(raw) || !Number.isFinite(Number(raw))) {
        feedback.textContent = 'Escribe un número válido, sin unidades ni separadores de miles. Puedes usar coma decimal.';
        feedback.dataset.state = 'retry';
        return;
      }
      const correct = Math.abs(Number(raw) - Number(form.dataset.answer)) < 0.000001;
      feedback.dataset.state = correct ? 'correct' : 'retry';
      feedback.textContent = correct
        ? `¡Correcto! ${form.dataset.explanation}`
        : form.dataset.hint || 'Revisa el ejemplo e inténtalo de nuevo. También puedes abrir la solución razonada.';
    });
  });
})();
