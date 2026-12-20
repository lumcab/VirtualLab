(() => {
  const formatter = new Intl.NumberFormat('es-CO', { maximumFractionDigits: 2 });
  const number = value => formatter.format(value === 0 ? 0 : value).replace('-', '−');
  const scale = 100 / 12;
  const vertical = y => 50 - y * scale;

  function equation(slope, intercept) {
    if (slope === 0) return `y = ${number(intercept)}`;
    const term = slope === 1 ? 'x' : slope === -1 ? '−x' : `${number(slope)}x`;
    if (intercept === 0) return `y = ${term}`;
    const sign = intercept < 0 ? '−' : '+';
    return `y = ${term} ${sign} ${number(Math.abs(intercept))}`;
  }

  function positionLine(line, slope, intercept) {
    line.style.setProperty('--top', `${vertical(intercept)}%`);
    line.style.setProperty('--angle', `${Math.atan2(-slope, 1)}rad`);
  }

  function positionPoint(marker, x, y) {
    marker.style.setProperty('--x', `${50 + x * scale}%`);
    marker.style.setProperty('--y', `${vertical(y)}%`);
  }

  function showFunction(lab, slope, intercept) {
    const rise = lab.querySelector('[data-rise]');
    const yAtOne = intercept + slope;
    positionLine(lab.querySelector('.n9-p2-line'), slope, intercept);
    positionPoint(lab.querySelector('[data-origin]'), 0, intercept);
    positionPoint(lab.querySelector('[data-unit]'), 1, yAtOne);
    rise.dataset.negative = String(slope < 0);
    rise.style.setProperty('--left', '50%');
    rise.style.setProperty('--top', `${vertical(Math.max(intercept, yAtOne))}%`);
    rise.style.setProperty('--width', `${scale}%`);
    rise.style.setProperty('--height', `${Math.abs(slope) * scale}%`);
    rise.hidden = slope === 0;
    lab.querySelector('[data-expression]').textContent = equation(slope, intercept);
    lab.querySelector('[data-result]').textContent =
      `La ordenada al origen es ${number(intercept)}. Al pasar de x = 0 a x = 1, y cambia de ${number(intercept)} a ${number(yAtOne)}. Pendiente: ${number(slope)}.`;
    lab.querySelectorAll('[data-table-x]').forEach(cell => {
      cell.textContent = number(slope * Number(cell.dataset.tableX) + intercept);
    });
  }

  function showSystem(lab, slope, intercept) {
    const point = lab.querySelector('[data-crossing]');
    const result = lab.querySelector('[data-result]');
    positionLine(lab.querySelector('.n9-p2-second'), slope, intercept);
    lab.querySelector('[data-expression]').textContent = equation(slope, intercept);
    if (slope === 1) {
      point.hidden = true;
      result.textContent = intercept === 1
        ? 'Coincidentes. Ambas ecuaciones describen la misma recta. Hay infinitas soluciones.'
        : 'Paralelas distintas. Las pendientes son iguales y los interceptos diferentes. No hay solución.';
      return;
    }
    const x = (intercept - 1) / (1 - slope);
    const y = x + 1;
    positionPoint(point, x, y);
    point.hidden = false;
    const relation = [x, y].every(value => Math.abs(value - Number(value.toFixed(2))) < 1e-10)
      ? 'está en' : 'está aproximadamente en';
    result.textContent = `Secantes. La solución única ${relation} (${number(x)}; ${number(y)}).`;
  }

  document.querySelectorAll('[data-p2-graph]').forEach(lab => {
    const slope = lab.querySelector('[name="pendiente"]');
    const intercept = lab.querySelector('[name="intercepto"]');
    const presetButtons = [...lab.querySelectorAll('[data-preset-m]')];
    const render = lab.dataset.p2Graph === 'sistema' ? showSystem : showFunction;
    function update() {
      lab.querySelector('[data-m-label]').textContent = number(Number(slope.value));
      lab.querySelector('[data-b-label]').textContent = number(Number(intercept.value));
      presetButtons.forEach(button => {
        button.setAttribute('aria-pressed', String(
          button.dataset.presetM === slope.value && button.dataset.presetB === intercept.value
        ));
      });
      render(lab, Number(slope.value), Number(intercept.value));
    }
    lab.addEventListener('input', update);
    presetButtons.forEach(button => {
      button.addEventListener('click', () => {
        slope.value = button.dataset.presetM;
        intercept.value = button.dataset.presetB;
        update();
      });
    });
    update();
    lab.hidden = false;
  });
})();
