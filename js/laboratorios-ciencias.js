(() => {
  'use strict';

  const lab = document.querySelector('[data-live-lab]');
  if (!lab) return;
  const config = JSON.parse(lab.querySelector('[data-lab-config]').textContent);
  const consolePanel = lab.querySelector('[data-lab-console]');
  const controls = lab.querySelector('[data-lab-controls]');
  const scene = lab.querySelector('[data-lab-scene]');
  const result = lab.querySelector('[data-lab-result]');
  const format = new Intl.NumberFormat('es-CO', {maximumFractionDigits: 2});
  const el = (tag, className, text) => {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text) node.textContent = text;
    return node;
  };
  const button = (text, onClick, secondary = false) => {
    const node = el('button', 'lab-button' + (secondary ? ' lab-button-secondary' : ''), text);
    node.type = 'button';
    node.addEventListener('click', onClick);
    return node;
  };
  function feedback(text, outcome = '') {
    result.textContent = text;
    result.dataset.outcome = outcome;
  }
  function select(label, entries, update) {
    const wrapper = el('label', 'lab-label', label);
    const input = el('select');
    for (const [value, title] of entries) {
      const option = el('option', '', title);
      option.value = value;
      input.append(option);
    }
    input.addEventListener('change', update);
    wrapper.append(input);
    controls.append(wrapper);
    return input;
  }
  function slider(label, {min, max, value, unit = ''}, update) {
    const wrapper = el('label', 'lab-label lab-slider');
    const title = el('span', 'lab-control-title', label);
    const reading = el('output', 'lab-value');
    const input = el('input');
    input.type = 'range';
    input.min = min;
    input.max = max;
    input.value = value;
    input.setAttribute('aria-label', label);
    const read = () => {
      reading.value = format.format(Number(input.value)) + unit;
      input.setAttribute('aria-valuetext', reading.value);
    };
    input.addEventListener('input', () => { read(); update(); });
    title.append(reading);
    wrapper.append(title, input);
    controls.append(wrapper);
    read();
    return input;
  }
  function predictions(label, labels) {
    const fieldset = el('fieldset', 'lab-predictions');
    fieldset.append(el('legend', '', label));
    const choices = labels.map((label, index) => {
      const wrapper = el('label', 'lab-choice');
      const input = el('input');
      input.type = 'radio';
      input.name = 'lab-prediction';
      input.value = index;
      wrapper.append(input, el('span', '', label));
      fieldset.append(wrapper);
      return input;
    });
    controls.append(fieldset);
    return {
      value: () => choices.findIndex(choice => choice.checked),
      reset: () => { for (const choice of choices) { choice.checked = false; choice.disabled = false; } },
      lock: () => { for (const choice of choices) choice.disabled = true; },
      focus: () => choices[0].focus(),
    };
  }
  function compare(prediction, answer, detail) {
    const correct = prediction === answer;
    feedback((correct ? 'Predicción acertada. ' : 'El resultado fue distinto. ') + detail,
      correct ? 'correct' : 'retry');
  }
  function modelNote(text) { return el('p', 'lab-model-note', text); }

  function trialLog() {
    const log = el('details', 'lab-record');
    log.hidden = true;
    const summary = el('summary', '', 'Comparar ensayos (0)');
    const list = el('ul');
    const records = new Map();
    log.append(summary, list);
    scene.append(log);
    return (key, reading) => {
      if (records.has(key)) records.delete(key);
      records.set(key, reading);
      if (records.size > 4) records.delete(records.keys().next().value);
      list.replaceChildren(...Array.from(records.values(), item => el('li', '', item)));
      summary.textContent = 'Comparar ensayos (' + records.size + ')';
      log.hidden = false;
    };
  }

  function diffusion() {
    const chambers = el('div', 'lab-chambers');
    const sides = ['Izquierda', 'Derecha'].map(label => {
      const box = el('div', 'lab-chamber');
      const count = el('strong', 'lab-counter');
      const particles = el('div', 'lab-dots');
      particles.setAttribute('aria-hidden', 'true');
      box.append(el('span', '', label), count, particles);
      chambers.append(box);
      return {count, particles};
    });
    const ledger = el('p', 'lab-ledger');
    scene.append(chambers, ledger, modelNote('Modelo de dos cámaras del mismo volumen. Seguimos el movimiento neto de 12 partículas.'));
    let left;
    let steps;
    const input = slider('Partículas iniciales a la izquierda', {min: 0, max: 12, value: 9}, reset);
    const guess = predictions('Predice el primer movimiento neto', ['Hacia la izquierda', 'Hacia la derecha', 'Sin movimiento neto']);
    const run = button('Avanzar un paso', step);
    controls.append(run, button('Volver al inicio', reset, true));

    function draw() {
      [left, 12 - left].forEach((value, index) => {
        sides[index].count.textContent = value + ' partículas';
        sides[index].particles.replaceChildren(...Array.from({length: value}, () => el('i')));
      });
      ledger.textContent = 'Paso ' + steps + ' · Total: ' + left + ' + ' + (12 - left) + ' = 12 partículas';
    }
    function reset() {
      left = Number(input.value);
      steps = 0;
      guess.reset();
      run.disabled = false;
      feedback('');
      draw();
    }
    function step() {
      if (!steps && guess.value() < 0) {
        guess.focus();
        feedback('Elige una predicción antes de avanzar.');
        return;
      }
      const direction = left < 6 ? 0 : left > 6 ? 1 : 2;
      const before = left;
      left += direction === 0 ? 1 : direction === 1 ? -1 : 0;
      steps++;
      draw();
      const detail = direction === 2 ? 'Hay equilibrio: pasan partículas en ambos sentidos sin flujo neto.'
        : 'El movimiento neto va de la cámara con más partículas a la que tiene menos.';
      if (steps === 1) {
        compare(guess.value(), direction, detail);
        guess.lock();
      } else feedback((before === left ? 'El recuento se mantiene. ' : '') + detail);
      if (left === 6 && direction !== 2) feedback(result.textContent + ' Ahora hay 6 a cada lado. Avanza para comprobar el equilibrio.', result.dataset.outcome);
      if (direction === 2) run.disabled = true;
    }
    reset();
  }

  function density() {
    const tank = el('div', 'lab-tank');
    const object = el('div', 'lab-object', '?');
    const water = el('div', 'lab-water');
    const baseline = el('span', 'lab-waterline', 'Nivel del agua');
    tank.append(water, object, baseline);
    tank.setAttribute('aria-hidden', 'true');
    const equation = el('p', 'lab-ledger');
    scene.append(tank, equation, modelNote('Modelo ideal de un bloque macizo en agua de densidad 1 g/cm³. La posición ilustra el resultado.'));
    const record = trialLog();
    const size = () => Math.round(25 + 13 * Math.cbrt(Number(volume.value)));
    const mass = slider('Masa del bloque', {min: 10, max: 100, value: 30, unit: ' g'}, reset);
    const volume = slider('Volumen del bloque', {min: 10, max: 100, value: 50, unit: ' cm³'}, reset);
    const guess = predictions('¿Qué pasará al sumergirlo?', ['Flota', 'Queda suspendido', 'Se hunde']);
    controls.append(button('Poner el bloque en el agua', reveal), button('Preparar otra prueba', reset, true));

    function reset() {
      guess.reset();
      tank.dataset.position = 'ready';
      tank.style.setProperty('--lab-block-size', size() + 'px');
      object.textContent = '?';
      equation.textContent = 'ρ = masa ÷ volumen';
      feedback('');
    }
    function reveal() {
      if (guess.value() < 0) {
        guess.focus();
        feedback('Predice qué pasará antes de poner el bloque en el agua.');
        return;
      }
      const m = Number(mass.value);
      const v = Number(volume.value);
      const answer = m < v ? 0 : m === v ? 1 : 2;
      const density = m / v;
      tank.dataset.position = ['float', 'neutral', 'sink'][answer];
      tank.style.setProperty('--lab-above-water', size() * (1 - Math.min(1, density)) + 'px');
      object.textContent = ['Flota', 'Equilibrio', 'Se hunde'][answer];
      equation.textContent = m + ' g ÷ ' + v + ' cm³ = ' + format.format(density) + ' g/cm³';
      record(m + '/' + v, equation.textContent + ' · ' + object.textContent);
      compare(guess.value(), answer, [
        'La densidad del bloque es menor que la del agua y puede flotar.',
        'En este modelo, su densidad es igual a la del agua y queda suspendido.',
        'La densidad del bloque es mayor que la del agua y se hunde.',
      ][answer]);
    }
    reset();
  }

  const heat = [
    [-20,'Sólido','Las partículas vibran alrededor de posiciones cercanas.'],
    [0,'Inicio de la fusión','Aparecen las primeras porciones líquidas.'],
    [0,'Sólido y líquido','La energía funde más hielo mientras la temperatura se mantiene.'],
    [0,'Fin de la fusión','En este punto ya se fundió todo el hielo.'],
    [50,'Líquido','El agua líquida aumenta de temperatura.'],
    [100,'Inicio de la ebullición','Empiezan a formarse burbujas de vapor en el líquido.'],
    [100,'Líquido y gas','La energía transforma más agua líquida en vapor.'],
    [100,'Fin de la ebullición','En este modelo ya se vaporizó toda el agua líquida.'],
    [120,'Gas','Si sigue recibiendo energía, el vapor puede calentarse más.'],
  ];
  function heating() {
    const graph = el('canvas', 'lab-heat-graph');
    graph.width = 580;
    graph.height = 270;
    graph.setAttribute('aria-hidden', 'true');
    const readout = el('p', 'lab-ledger');
    scene.append(graph, readout, modelNote('Modelo idealizado de agua pura a 1 atm. El eje horizontal muestra pasos del modelo, con intervalos ilustrativos.'));
    const record = trialLog();
    const input = slider('Energía añadida · paso', {min: 0, max: 8, value: 0}, reset);
    const guess = predictions('Predice la temperatura del punto elegido', ['Menor que 0 °C', '0 °C', 'Entre 0 y 100 °C', '100 °C', 'Mayor que 100 °C']);
    controls.append(button('Revelar el punto', reveal), button('Volver a empezar', () => {
      input.value = 0;
      input.dispatchEvent(new Event('input'));
    }, true));

    function chart(index, revealed) {
      const ctx = graph.getContext('2d');
      if (!ctx) return;
      const x = i => 70 + i * 57;
      const y = value => 222 - (value + 20) * 1.37;
      ctx.clearRect(0, 0, graph.width, graph.height);
      ctx.font = '17px system-ui';
      ctx.textAlign = 'right';
      for (const temp of [-20, 0, 50, 100, 120]) {
        ctx.strokeStyle = '#53627c';
        ctx.beginPath(); ctx.moveTo(x(0), y(temp)); ctx.lineTo(x(8), y(temp)); ctx.stroke();
        ctx.fillStyle = '#e4eafa';
        ctx.fillText(temp + '°', x(0) - 8, y(temp) + 5);
      }
      ctx.textAlign = 'center';
      for (let i = 0; i < heat.length; i++) ctx.fillText(String(i), x(i), 244);
      ctx.fillText('Energía añadida · pasos', 296, 266);
      ctx.setLineDash([5, 5]);
      ctx.strokeStyle = '#a6b5cc';
      ctx.beginPath(); ctx.moveTo(x(index), y(120)); ctx.lineTo(x(index), y(-20)); ctx.stroke();
      ctx.setLineDash([]);
      if (!revealed) return;
      ctx.strokeStyle = '#e4c1ff';
      ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(x(0), y(heat[0][0]));
      for (let i = 1; i <= index; i++) ctx.lineTo(x(i), y(heat[i][0]));
      ctx.stroke();
      ctx.fillStyle = '#e4c1ff';
      ctx.beginPath(); ctx.arc(x(index), y(heat[index][0]), 6, 0, Math.PI * 2); ctx.fill();
      ctx.lineWidth = 1;
    }
    function reset() {
      guess.reset();
      chart(Number(input.value), false);
      readout.textContent = 'Paso ' + input.value + ' · temperatura por comprobar';
      feedback('');
    }
    function reveal() {
      if (guess.value() < 0) {
        guess.focus();
        feedback('Selecciona una predicción para revelar el punto.');
        return;
      }
      const index = Number(input.value);
      const [temperature, phase, observation] = heat[index];
      const answer = temperature < 0 ? 0 : temperature === 0 ? 1 : temperature < 100 ? 2 : temperature === 100 ? 3 : 4;
      chart(index, true);
      readout.textContent = 'Paso ' + index + ' · ' + temperature + ' °C · ' + phase;
      record(index, readout.textContent);
      compare(guess.value(), answer, observation);
    }
    reset();
  }

  function guided() {
    let run = 0;
    let index = 0;
    const selector = select(config.selector, config.cases.map(({name}, n) => [n, name]), reset);
    const question = el('fieldset', 'lab-predictions');
    const legend = el('legend');
    const choices = el('div', 'lab-guided-options');
    question.append(legend, choices);
    const counter = el('p', 'lab-progress');
    controls.append(counter, question, button('Reiniciar caso', reset, true));
    const art = el('figure', 'lab-specimen');
    const stamp = el('span', 'lab-symbol');
    stamp.setAttribute('aria-hidden', 'true');
    const title = el('figcaption');
    const clue = el('p', 'lab-clue');
    const specimen = el('div', 'lab-specimen-model');
    specimen.setAttribute('aria-hidden', 'true');
    specimen.append(...Array.from({length: 4}, () => el('i')));
    const trail = el('ol', 'lab-trail');
    art.append(stamp, title, specimen, clue);
    scene.append(art, trail);

    function draw() {
      const {steps, ending, visuals} = config.cases[run];
      const step = steps[index];
      specimen.dataset.visual = visuals[index];
      counter.textContent = step ? 'Decisión ' + (index + 1) + ' de ' + steps.length : 'Caso completado';
      question.hidden = !step;
      if (!step) {
        stamp.textContent = '✓';
        clue.textContent = ending;
        counter.tabIndex = -1;
        counter.focus();
        return;
      }
      legend.textContent = step.prompt;
      choices.replaceChildren(...step.choices.map(([label, explanation], choice) =>
        button(label, () => decide(step, choice, label, explanation), true)
      ));
    }
    function decide(step, choice, label, explanation) {
      if (choice !== step.correct) {
        feedback(explanation, 'retry');
        return;
      }
      trail.append(el('li', '', step.record || label));
      index++;
      feedback(explanation, 'correct');
      draw();
      choices.querySelector('button')?.focus();
    }
    function reset() {
      run = Number(selector.value);
      index = 0;
      const entry = config.cases[run];
      stamp.textContent = entry.symbol;
      title.textContent = entry.name;
      clue.textContent = entry.clue;
      trail.replaceChildren();
      feedback('');
      draw();
    }
    reset();
  }

  const activities = {diffusion, density, heating, guided};
  activities[config.kind]();
  consolePanel.hidden = false;
})();
