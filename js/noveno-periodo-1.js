(() => {
  const decimal = new Intl.NumberFormat('es-CO', { maximumFractionDigits: 4 });
  const signed = value => decimal.format(value).replace('-', '−');

  function placeOnScale(marker, value) {
    const position = ((value - 1) / 0.5) * 100;
    marker.style.setProperty('--at', `${position}%`);
  }

  function setNumberLine(lab) {
    const radicand = lab.querySelector('select');
    const range = lab.querySelector('input[type="range"]');
    const estimate = lab.querySelector('[data-estimate]');
    const exact = lab.querySelector('[data-exact]');
    const target = lab.querySelector('[data-target]');
    const result = lab.querySelector('[data-scale-result]');

    function update() {
      const square = Number(radicand.value);
      const guess = Number(range.value);
      const root = Math.sqrt(square);
      const rounded = signed(root);
      let comparison = 'Tu estimación queda por debajo de la raíz.';
      if (guess > root) comparison = 'Tu estimación queda por encima de la raíz.';
      const exactMatch = Math.abs(guess - root) < 1e-10;
      if (exactMatch) comparison = 'Tu estimación coincide con la raíz.';
      estimate.textContent = signed(guess);
      exact.querySelector('strong').textContent = `√${signed(square)}`;
      placeOnScale(exact, root);
      placeOnScale(target, guess);
      const relation = Number(root.toFixed(4)) === root ? '=' : '≈';
      result.textContent = `${signed(guess)}² = ${signed(guess ** 2)}. ${comparison} √${signed(square)} ${relation} ${rounded}.`;
    }

    lab.addEventListener('input', update);
    update();
    lab.hidden = false;
  }

  function asComplex(real, imaginary) {
    if (imaginary === 0) return signed(real);
    const magnitude = Math.abs(imaginary);
    const term = magnitude === 1 ? 'i' : `${signed(magnitude)}i`;
    if (real === 0) return imaginary < 0 ? `−${term}` : term;
    const operator = imaginary < 0 ? '−' : '+';
    return `${signed(real)} ${operator} ${term}`;
  }

  function placeOnPlane(marker, real, imaginary) {
    marker.style.setProperty('--x', `${50 + real * 100 / 12}%`);
    marker.style.setProperty('--y', `${50 - imaginary * 100 / 12}%`);
  }

  function setComplexPlane(lab) {
    const real = lab.querySelector('[name="real"]');
    const imaginary = lab.querySelector('[name="imaginaria"]');
    const plane = lab.querySelector('.n9-plane');
    const point = lab.querySelector('[data-point]');
    const conjugate = lab.querySelector('[data-conjugate]');
    const vector = lab.querySelector('.n9-vector');

    function update() {
      const a = Number(real.value);
      const b = Number(imaginary.value);
      const modulus = Math.hypot(a, b);
      lab.querySelector('[data-real-value]').textContent = signed(a);
      lab.querySelector('[data-imaginary-value]').textContent = signed(b);
      lab.querySelector('[data-coordinate]').textContent = `z = ${asComplex(a, b)} corresponde al punto (${signed(a)}; ${signed(b)}).`;
      const relation = Number.isInteger(modulus) ? '=' : '≈';
      lab.querySelector('[data-properties]').textContent =
        `Conjugado: ${asComplex(a, -b)}. Módulo: √(${signed(a ** 2)} + ${signed(b ** 2)}) ${relation} ${signed(modulus)}.`;
      placeOnPlane(point, a, b);
      placeOnPlane(conjugate, a, -b);
      plane.dataset.real = String(b === 0);
      vector.style.setProperty('--angle', `${Math.atan2(-b, a)}rad`);
      vector.style.setProperty('--length', `${modulus * 100 / 12}%`);
    }

    lab.addEventListener('input', update);
    update();
    lab.hidden = false;
  }

  function setDemonstration(demo) {
    const steps = [...demo.querySelectorAll('[data-demo-step]')];
    const controls = demo.querySelector('.n9-demo-controls');
    const previous = controls.querySelector('[data-back]');
    const next = controls.querySelector('[data-next]');
    const counter = controls.querySelector('output');
    let step = 0;

    function showStep() {
      demo.dataset.step = String(step);
      steps.forEach((paragraph, index) => {
        paragraph.hidden = index !== step;
      });
      previous.setAttribute('aria-disabled', String(step === 0));
      next.textContent = step === steps.length - 1 ? 'Reiniciar' : 'Siguiente paso';
      counter.textContent = `Paso ${step + 1} de ${steps.length}`;
    }

    previous.addEventListener('click', () => {
      if (step > 0) step--;
      showStep();
    });
    next.addEventListener('click', () => {
      step = (step + 1) % steps.length;
      showStep();
    });
    showStep();
    controls.hidden = false;
  }

  function readValue(raw) {
    const cleaned = raw.trim().replace(/−/g, '-').replace(',', '.');
    const fraction = cleaned.match(/^([+-]?\d+)\s*\/\s*([+-]?\d+)$/);
    if (fraction) {
      const numerator = Number(fraction[1]);
      const denominator = Number(fraction[2]);
      if (!Number.isSafeInteger(numerator) || !Number.isSafeInteger(denominator) || denominator === 0) return NaN;
      return numerator / denominator;
    }
    if (/^[+-]?(?:\d+(?:\.\d+)?|\.\d+)$/.test(cleaned)) return Number(cleaned);
    return NaN;
  }

  function checkWrittenAnswer(form) {
    const fields = [...form.querySelectorAll('input[data-expected]')];
    const values = fields.map(field => readValue(field.value));
    const badIndex = values.findIndex(value => !Number.isFinite(value));
    const correct = badIndex === -1 && fields.every((field, index) => (
      values[index] === readValue(field.dataset.expected)
    ));
    const feedback = form.querySelector('.vl-feedback');
    feedback.dataset.state = correct ? 'correct' : 'retry';
    if (badIndex !== -1) {
      feedback.textContent = 'Escribe un entero, un decimal con coma o una fracción como −3/4. El denominador debe ser distinto de cero.';
      fields[badIndex].focus();
    } else {
      feedback.textContent = correct
        ? '¡Correcto! Abre la solución para comparar el procedimiento.'
        : 'Revisa tu cálculo e inténtalo de nuevo. Usa la pista si te hace falta un paso.';
    }
  }

  document.querySelectorAll('[data-number-line]').forEach(setNumberLine);
  document.querySelectorAll('[data-complex-plane]').forEach(setComplexPlane);
  document.querySelectorAll('[data-n9-demo]').forEach(setDemonstration);
  document.querySelectorAll('[data-written-answer]').forEach(form => {
    form.addEventListener('submit', event => {
      event.preventDefault();
      checkWrittenAnswer(form);
    });
  });
  document.querySelectorAll('[data-choice]').forEach(form => {
    form.addEventListener('submit', event => {
      event.preventDefault();
      const selected = form.querySelector('input:checked');
      if (!selected) return;
      const correct = selected.hasAttribute('data-correct');
      const feedback = form.querySelector('.vl-feedback');
      feedback.dataset.state = correct ? 'correct' : 'retry';
      feedback.textContent = `${correct ? '¡Correcto!' : 'Intenta de nuevo.'} ${selected.dataset.reason}`;
    });
  });
})();
