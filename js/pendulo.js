(() => {
  const panel = document.getElementById('pendulo');
  if (!panel) return;

  const length = panel.querySelector('#pendulo-longitud');
  const angle = panel.querySelector('#pendulo-angulo');
  const lengthOut = panel.querySelector('[data-length]');
  const angleOut = panel.querySelector('[data-angle]');
  const periodOut = panel.querySelector('[data-pendulum-period]');
  const timeLabels = panel.querySelectorAll('[data-time-step]');
  const rod = panel.querySelector('[data-rod]');
  const bob = panel.querySelector('[data-bob]');
  const curve = panel.querySelector('[data-pendulum-curve]');
  const point = panel.querySelector('[data-pendulum-point]');
  const play = panel.querySelector('[data-pendulum-play]');
  const decimal = new Intl.NumberFormat('es-CO', { maximumFractionDigits: 2 });
  let period, lengthM, angleRad;
  let elapsed = 0;
  let startedAt = null;
  let frame = 0;

  function displacement(fraction) {
    const theta = angleRad * Math.cos(fraction * 4 * Math.PI);
    return { theta, x: lengthM * Math.sin(theta) };
  }

  function graphY(x) {
    return 104 - x * 85;
  }

  function render() {
    const fraction = (elapsed / (2 * period)) % 1;
    const { theta, x } = displacement(fraction);
    const string = 55 + 30 * lengthM;
    const bobX = 120 + string * Math.sin(theta);
    const bobY = 25 + string * Math.cos(theta);
    rod.setAttribute('x2', bobX);
    rod.setAttribute('y2', bobY);
    bob.setAttribute('cx', bobX);
    bob.setAttribute('cy', bobY);
    point.setAttribute('cx', 46 + 450 * fraction);
    point.setAttribute('cy', graphY(x));
  }

  function tick(now) {
    elapsed = (now - startedAt) / 1000;
    render();
    frame = requestAnimationFrame(tick);
  }

  function pause() {
    if (startedAt !== null) {
      cancelAnimationFrame(frame);
      startedAt = null;
    }
    play.textContent = elapsed ? 'Continuar' : 'Soltar péndulo';
  }

  function reset() {
    elapsed = 0;
    pause();
    render();
  }

  function updateModel() {
    lengthM = Number(length.value);
    angleRad = Number(angle.value) * Math.PI / 180;
    period = 2 * Math.PI * Math.sqrt(lengthM / 9.81);
    lengthOut.value = decimal.format(lengthM) + ' m';
    angleOut.value = angle.value + '°';
    periodOut.value = decimal.format(period) + ' s';
    timeLabels.forEach((label, i) => {
      label.textContent = decimal.format(period * (i + 1) / 2);
    });

    const points = [];
    for (let i = 0; i <= 160; i += 1) {
      const fraction = i / 160;
      const x = 46 + 450 * fraction;
      const y = graphY(displacement(fraction).x);
      points.push((i ? 'L' : 'M') + x.toFixed(1) + ' ' + y.toFixed(1));
    }
    curve.setAttribute('d', points.join(' '));
    reset();
  }

  play.addEventListener('click', () => {
    if (startedAt !== null) {
      pause();
    } else {
      startedAt = performance.now() - elapsed * 1000;
      frame = requestAnimationFrame(tick);
      play.textContent = 'Pausar';
    }
  });
  panel.querySelector('[data-pendulum-reset]').addEventListener('click', reset);
  length.addEventListener('input', updateModel);
  angle.addEventListener('input', updateModel);
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) pause();
  });
  window.addEventListener('pagehide', pause);
  updateModel();
})();
