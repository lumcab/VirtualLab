(() => {
  const decimal = new Intl.NumberFormat('es-CO', {
    minimumFractionDigits: 2, maximumFractionDigits: 2
  });

  function coordenadas(lab, {x, y}) {
    lab.style.setProperty('--sexto-x', `${50 + x * 10}%`);
    lab.style.setProperty('--sexto-y', `${50 - y * 10}%`);
    const location = x === 0 && y === 0 ? 'origen'
      : x === 0 ? 'eje y'
      : y === 0 ? 'eje x'
      : x > 0 ? (y > 0 ? 'cuadrante I' : 'cuadrante IV')
      : (y > 0 ? 'cuadrante II' : 'cuadrante III');
    return `Punto (${x}; ${y}) · ${location}.`;
  }

  function giro(lab, {grados}) {
    lab.style.setProperty('--sexto-angle', `${-grados}deg`);
    const type = grados === 0 ? 'nulo' : grados < 90 ? 'agudo' : grados === 90 ? 'recto'
      : grados < 180 ? 'obtuso' : 'llano';
    return `${grados}° · Ángulo ${type}.`;
  }

  function compareDecimals(lab, {a, b}) {
    lab.style.setProperty('--sexto-a', `${5 + a * .45}%`);
    lab.style.setProperty('--sexto-b', `${5 + b * .45}%`);
    const sign = a === b ? '=' : a > b ? '>' : '<';
    return `${decimal.format(a / 100)} ${sign} ${decimal.format(b / 100)}. Diferencia: ${decimal.format(Math.abs(a - b) / 100)}.`;
  }

  const models = {coordenadas, giro, 'comparacion-decimal': compareDecimals};
  for (const lab of document.querySelectorAll('[data-sexto-model]')) {
    const inputs = [...lab.querySelectorAll('input[type="range"]')];
    const outputs = [...lab.querySelectorAll('output')];
    const result = lab.querySelector('[data-sexto-result]');
    function showResult() {
      const values = Object.fromEntries(inputs.map(input => [input.name, Number(input.value)]));
      for (const output of outputs) {
        const input = inputs.find(field => field.id === output.getAttribute('for'));
        output.value = input.value;
      }
      result.textContent = models[lab.dataset.sextoModel](lab, values);
    }
    lab.addEventListener('input', showResult);
    showResult();
    lab.querySelector('.vl-sexto-layout').hidden = false;
  }
})();
