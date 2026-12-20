(() => {
  const panel = document.getElementById('osciloscopio');
  if (!panel) return;

  const frequency = panel.querySelector('#tono-frecuencia');
  const amplitude = panel.querySelector('#tono-amplitud');
  const frequencyOut = panel.querySelector('[data-frequency]');
  const amplitudeOut = panel.querySelector('[data-amplitude]');
  const periodOut = panel.querySelector('[data-period]');
  const signal = panel.querySelector('[data-signal]');
  const audioButton = panel.querySelector('[data-audio]');
  const status = panel.querySelector('[data-audio-status]');
  const decimal = new Intl.NumberFormat('es-CO', { maximumFractionDigits: 2 });
  const Audio = window.AudioContext || window.webkitAudioContext;
  let context;
  let tone;
  let pending = false;
  let generation = 0;

  function gainLevel() {
    return Number(amplitude.value) * 0.0012;
  }

  function refresh() {
    const hz = Number(frequency.value);
    frequencyOut.value = hz + ' Hz';
    amplitudeOut.value = amplitude.value + ' %';
    periodOut.value = decimal.format(1000 / hz) + ' ms';

    const points = [];
    for (let i = 0; i <= 300; i += 1) {
      const fraction = i / 300;
      const x = 46 + fraction * 450;
      const y = 104 - Number(amplitude.value) * 0.68 * Math.sin(2 * Math.PI * hz * 0.01 * fraction);
      points.push((i ? 'L' : 'M') + x.toFixed(1) + ' ' + y.toFixed(1));
    }
    signal.setAttribute('d', points.join(' '));
    if (tone) {
      tone.oscillator.frequency.setTargetAtTime(hz, context.currentTime, 0.015);
      tone.gain.gain.setTargetAtTime(gainLevel(), context.currentTime, 0.015);
    }
  }

  function stop() {
    generation += 1;
    pending = false;
    if (tone) {
      const { oscillator, gain } = tone;
      const now = context.currentTime;
      tone = null;
      gain.gain.cancelScheduledValues(now);
      gain.gain.setTargetAtTime(0, now, 0.01);
      oscillator.stop(now + 0.05);
    }
    audioButton.textContent = 'Encender sonido';
    audioButton.setAttribute('aria-pressed', 'false');
    status.textContent = '';
  }

  audioButton.addEventListener('click', async () => {
    if (tone || pending) {
      stop();
      return;
    }
    const request = ++generation;
    pending = true;
    status.textContent = '';
    audioButton.textContent = 'Cancelar sonido';
    try {
      context ??= new Audio();
      await context.resume();
      if (request !== generation) return;

      const oscillator = context.createOscillator();
      const gain = context.createGain();
      oscillator.type = 'sine';
      oscillator.frequency.value = Number(frequency.value);
      gain.gain.value = 0;
      oscillator.connect(gain);
      gain.connect(context.destination);
      oscillator.onended = () => {
        oscillator.disconnect();
        gain.disconnect();
      };
      oscillator.start();
      gain.gain.setTargetAtTime(gainLevel(), context.currentTime, 0.015);
      tone = { oscillator, gain };
      audioButton.textContent = 'Apagar sonido';
      audioButton.setAttribute('aria-pressed', 'true');
    } catch {
      if (request !== generation) return;
      stop();
      status.textContent = 'El navegador no pudo activar el sonido. La gráfica sigue disponible.';
    } finally {
      if (request === generation) pending = false;
    }
  });

  frequency.addEventListener('input', refresh);
  amplitude.addEventListener('input', refresh);
  for (const button of panel.querySelectorAll('[data-tone]')) {
    button.addEventListener('click', () => {
      frequency.value = button.dataset.tone;
      refresh();
    });
  }
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) stop();
  });
  window.addEventListener('pagehide', stop);
  if (!Audio) {
    audioButton.disabled = true;
    status.textContent = 'Este navegador permite ver la gráfica, pero no reproducir el tono.';
  }
  refresh();
})();
