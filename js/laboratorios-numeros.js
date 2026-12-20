
(() => {
  'use strict';

  const lab = document.querySelector('[data-number-lab]');
  if (!lab) return;
  const sliders = [...lab.querySelectorAll('input[type="range"]')];
  const result = lab.querySelector('.nl-result');
  const button = lab.querySelector('.nv-check');
  const signed = value => value < 0 ? '−' + Math.abs(value) : value > 0 ? '+' + value : '0';
  const isLine = lab.dataset.numberLab === 'line';
  const line = lab.querySelector('.nv-number-line');
  const square = lab.querySelector('.nv-lab-square');

  function drawLine(start, end) {
    const marks = [];
    for (let value = -8; value <= 8; value += 1) {
      const tick = document.createElement('div');
      const label = document.createElement('span');
      tick.className = 'nv-tick';
      if (value === 0) tick.dataset.zero = '';
      if (value % 2 !== 0) tick.dataset.odd = '';
      if (value === start) {
        tick.dataset.start = '';
        label.dataset.marker = 'I';
      }
      if (value === end) {
        tick.dataset.end = '';
        label.dataset.marker = value === start ? 'I/F' : 'F';
      }
      label.textContent = signed(value);
      tick.append(label);
      marks.push(tick);
    }
    line.replaceChildren(...marks);
  }

  function drawSquare(side) {
    square.style.setProperty('--nv-side', String(side));
    square.replaceChildren(...Array.from({ length: side * side }, () => document.createElement('i')));
  }

  function update() {
    for (const slider of sliders) {
      const output = lab.querySelector('output[for="' + slider.id + '"]');
      output.value = isLine ? signed(slider.valueAsNumber) : slider.value;
    }
    result.textContent = '';
    if (isLine) drawLine(sliders[0].valueAsNumber);
    else drawSquare(sliders[0].valueAsNumber);
  }

  for (const slider of sliders) slider.addEventListener('input', update);
  button.addEventListener('click', () => {
    const start = sliders[0].valueAsNumber;
    if (isLine) {
      const change = sliders[1].valueAsNumber;
      const end = start + change;
      drawLine(start, end);
      const description = change === 0 ? 'El ascensor se queda en el mismo piso.'
        : (change > 0 ? 'Subes ' : 'Bajas ') + Math.abs(change) + (Math.abs(change) === 1 ? ' piso.' : ' pisos.');
      result.textContent = signed(start) + ' + (' + signed(change) + ') = ' + signed(end) + '. ' + description;
    } else {
      const total = start * start;
      const unit = start === 1 ? ' ficha' : ' fichas';
      result.textContent = start + ' × ' + start + ' = ' + total + unit + '. √' + total + ' = ' + start + unit + ' por lado.';
    }
  });
  update();
  lab.hidden = false;
})();
