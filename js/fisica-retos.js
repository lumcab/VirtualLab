/* Retos de aplicación: números con coma o punto decimal, sin separadores de miles. */
(() => {
  'use strict';
  document.querySelectorAll('form[data-ph-answer]').forEach(form => {
    form.addEventListener('submit',event => {
      event.preventDefault();
      const raw = form.elements.valor.value.trim().replace(',', '.');
      const output = form.querySelector('[data-ph-feedback]');
      output.hidden = false;
      if (!/^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[+-]?\d+)?$/i.test(raw) || !Number.isFinite(Number(raw))) {
        output.textContent = 'Escribe solo el número, sin unidades ni separadores de miles. Puedes usar coma o punto decimal.';
        output.dataset.state = 'retry';
        return;
      }
      const correct = Math.abs(Number(raw)-Number(form.dataset.phAnswer)) <= Number(form.dataset.phTolerance);
      output.dataset.state = correct ? 'correct' : 'retry';
      output.textContent = correct ? '¡Lo resolviste! Abre el procedimiento y compara tu razonamiento, las unidades y los supuestos.' : 'Todavía no coincide. Revisa las unidades y el dato que buscas. Puedes consultar la pista e intentarlo otra vez.';
    });
  });
})();
