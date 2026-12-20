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

  const renderers = { parabola, circulo: circle, dispersion, ph, herencia: inheritance };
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
