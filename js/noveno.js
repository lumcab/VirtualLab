(() => {
  document.querySelectorAll('[data-n9-case-lab]').forEach(lab => {
    const controls = lab.querySelector('[data-case-controls]');
    const chooser = controls.querySelector('select');
    const panels = [...lab.querySelectorAll('[data-case-panel]')];

    function update() {
      panels.forEach(panel => {
        panel.hidden = panel.dataset.casePanel !== chooser.value;
        if (panel.hidden) panel.querySelector('details').open = false;
      });
    }

    chooser.addEventListener('change', update);
    update();
    controls.hidden = false;
  });
})();

(() => {
  const number = new Intl.NumberFormat('es-CO', { maximumFractionDigits: 2 });
  const controls = panel => Object.fromEntries(
    [...panel.querySelectorAll('input, select')].map(field => [field.name, field.value])
  );
  const integer = (value) => Number(value);

  function showFlow(panel, value) {
    panel.querySelector('.n9-flow-stage').textContent = value;
  }

  function showBars(panel, data, reference) {
    panel.querySelectorAll('.n9-bars-stage span').forEach((bar, index) => {
      bar.style.setProperty('--bar', data[index] / reference * 22);
      bar.textContent = number.format(data[index]);
    });
  }

  function inputOutput(panel, {x, regla}) {
    const entry = Number(x);
    const result = regla === 'cuadrada' ? entry ** 2 : 2 * entry + 1;
    showFlow(panel, `${entry} → ${result}`);
    return `Con entrada ${entry}, la regla elegida produce la salida ${result}.`;
  }

  function composition(panel, {x}) {
    const entry = Number(x);
    const first = entry ** 2 + 2;
    const second = (entry + 2) ** 2;
    showFlow(panel, `${first}  ←  ${entry}  →  ${second}`);
    return `g(f(${entry})) = ${first}. f(g(${entry})) = ${second}.`;
  }

  function exponential(panel, {factor}) {
    const base = 2 ** Number(factor);
    const data = Array.from({length: 4}, (_, index) => base ** index);
    showBars(panel, data, Math.max(...data));
    return `Factor: ${number.format(base)}. Valores desde el paso 0: ${data.map(value => number.format(value)).join(' · ')}.`;
  }

  function sequence(panel, {a, d}) {
    const data = Array.from({length: 4}, (_, index) => Number(a) + index * Number(d));
    showBars(panel, data, 19);
    return `Primeros cuatro términos: ${data.join(' · ')}. Diferencia común: ${d}.`;
  }

  function series(panel, {n}) {
    const total = 2 * (1 - 0.5 ** Number(n));
    panel.style.setProperty('--n9-share', `${50 * total}%`);
    return `Suma de ${n} términos: ${total}. Faltan ${2 - total} para alcanzar 2.`;
  }

  function volume(panel, {h}) {
    panel.style.setProperty('--n9-shape-height', `${16 * Number(h)}px`);
    return `Base: 12 cm². Altura: ${h} cm. Volumen: ${12 * Number(h)} cm³.`;
  }

  function trigonometry(panel, {angulo}) {
    const tangent = Math.tan(Number(angulo) * Math.PI / 180);
    panel.style.setProperty('--n9-shape-height', `${100 * tangent}px`);
    return `Ángulo: ${angulo}°. Tangente: ${number.format(tangent)}. Cateto opuesto: ${number.format(4 * tangent)} m.`;
  }

  function counting(panel, {n, k}) {
    const size = Number(k);
    let assignments = 1;
    let orders = 1;
    for (let i = 0; i < size; i++) {
      assignments *= Number(n) - i;
      orders *= i + 1;
    }
    showFlow(panel, `${assignments} con cargos · ${assignments / orders} sin cargos`);
    return `Cada equipo sin cargos admite ${orders} distribuciones de cargos.`;
  }

  function parabola(panel, values) {
    const [a, h, k] = [values.a, values.h, values.k].map(integer);
    const canvas = panel.querySelector('canvas');
    const context = canvas.getContext('2d');
    const colors = getComputedStyle(panel);
    const originX = canvas.width / 2;
    const originY = canvas.height / 2;
    const step = 20;
    const yAt = x => a * (x - h) ** 2 + k;
    if (context) {
      context.fillStyle = colors.getPropertyValue('--n9-stage');
      context.fillRect(0, 0, canvas.width, canvas.height);
      context.beginPath();
      for (let x = originX % step; x < canvas.width; x += step) {
        context.moveTo(x, 0);
        context.lineTo(x, canvas.height);
      }
      for (let y = originY % step; y < canvas.height; y += step) {
        context.moveTo(0, y);
        context.lineTo(canvas.width, y);
      }
      context.strokeStyle = colors.getPropertyValue('--n9-grid-line');
      context.lineWidth = 1;
      context.stroke();
      context.beginPath();
      context.moveTo(originX, 0);
      context.lineTo(originX, canvas.height);
      context.moveTo(0, originY);
      context.lineTo(canvas.width, originY);
      context.strokeStyle = colors.getPropertyValue('--n9-axis');
      context.stroke();
      context.fillStyle = colors.getPropertyValue('--n9-text');
      context.font = '12px sans-serif';
      context.fillText('x', canvas.width - 16, originY - 6);
      context.fillText('y', originX + 6, 13);
      context.beginPath();
      for (let px = 0; px <= canvas.width; px++) {
        const x = (px - originX) / step;
        const py = originY - yAt(x) * step;
        if (px === 0) context.moveTo(px, py);
        else context.lineTo(px, py);
      }
      const accent = colors.getPropertyValue('--n9-accent');
      context.strokeStyle = accent;
      context.lineWidth = 3;
      context.stroke();
      context.beginPath();
      context.arc(originX + h * step, originY - k * step, 4.5, 0, 2 * Math.PI);
      context.fillStyle = accent;
      context.fill();
    }
    const opening = a > 0 ? 'hacia arriba' : 'hacia abajo';
    return `Vértice (${h}; ${k}). Eje de simetría x = ${h}. La parábola abre ${opening}.`;
  }

  function circle(panel, values) {
    const radius = integer(values.radio);
    panel.querySelector('.n9-disk').style.setProperty('--diameter', `${24 * radius}px`);
    const length = 2 * radius;
    const area = radius ** 2;
    return `Perímetro: ${length}π cm ≈ ${number.format(length * Math.PI)} cm. Área: ${area}π cm² ≈ ${number.format(area * Math.PI)} cm².`;
  }

  function dispersion(panel, values) {
    const end = integer(values.extremo);
    const data = [2, 4, 6, end];
    panel.querySelectorAll('.n9-bars-stage span').forEach((bar, index) => {
      bar.style.setProperty('--bar', data[index]);
      bar.textContent = data[index];
    });
    const mean = data.reduce((total, value) => total + value, 0) / data.length;
    return `Media: ${number.format(mean)}. Mediana: 5. Rango: ${end - 2}. La mediana queda entre 4 y 6.`;
  }

  function ph(panel, values) {
    const reading = integer(values.ph);
    const state = reading < 7 ? 'ácida' : reading > 7 ? 'básica' : 'neutra';
    panel.style.setProperty('--ph-mark', `${reading / 14 * 100}%`);
    return `pH ${reading}: muestra ${state} a 25 °C. En la escala, la actividad de H⁺ se expresa como 10 elevado a ${-reading}.`;
  }

  function inheritance(panel, values) {
    const table = panel.querySelector('.n9-punnett');
    const [parent1, parent2] = [values.padre1.split(''), values.padre2.split('')];
    const head = table.createTHead();
    head.replaceChildren();
    const heading = head.insertRow();
    ['Alelo', ...parent2].forEach(allele => {
      const label = document.createElement('th');
      label.scope = 'col';
      label.textContent = allele;
      heading.append(label);
    });
    const body = table.tBodies[0] || table.createTBody();
    body.replaceChildren();
    let recessive = 0;
    parent1.forEach(first => {
      const row = body.insertRow();
      const label = document.createElement('th');
      label.scope = 'row';
      label.textContent = first;
      row.append(label);
      parent2.forEach(second => {
        const genotype = [first, second].sort().join('');
        const cell = row.insertCell();
        cell.textContent = genotype;
        if (genotype === 'aa') {
          cell.dataset.recessive = '';
          recessive++;
        }
      });
    });
    return `Casillas aa: ${recessive} de 4. Probabilidad esperada del fenotipo recesivo en este modelo: ${recessive * 25} %.`;
  }

  const renderers = {
    entradas: inputOutput, composicion: composition, exponencial: exponential, sucesion: sequence,
    serie: series, volumen: volume, trigonometria: trigonometry, conteo: counting,
    parabola, circulo: circle, dispersion, ph, herencia: inheritance
  };
  document.querySelectorAll('[data-noveno-visual]').forEach(lab => {
    const render = renderers[lab.dataset.novenoVisual];
    const result = lab.querySelector('[data-visual-result]');
    function update() {
      lab.querySelectorAll('output').forEach(output => {
        output.textContent = document.getElementById(output.getAttribute('for')).value;
      });
      result.textContent = render(lab, controls(lab));
    }
    lab.addEventListener('input', update);
    lab.hidden = false;
    update();
    if (lab.dataset.novenoVisual === 'parabola') {
      new MutationObserver(update).observe(document.documentElement, {
        attributes: true, attributeFilter: ['data-theme'],
      });
    }
  });
})();
