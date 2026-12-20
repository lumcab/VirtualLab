/* Herramientas locales para las páginas de Física del cuarto periodo. */
(() => {
  'use strict';
  const byId = id => document.getElementById(id);
  const normalize = value => value.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const search = byId('projectSearch');
  if (search) {
    const topic = byId('projectTopic');
    const cards = [...document.querySelectorAll('.p4-project')];
    const text = new Map(cards.map(card => [card, normalize(card.textContent)]));
    function filter() {
      const words = normalize(search.value).trim().split(/\s+/).filter(Boolean);
      let count = 0;
      cards.forEach(card => {
        const show = (!topic.value || card.dataset.topic === topic.value) && words.every(word => text.get(card).includes(word));
        card.hidden = !show;
        if (show) count++;
      });
      byId('projectCount').textContent = `${count} de ${cards.length} ideas disponibles`;
      byId('projectEmpty').hidden = count !== 0;
    }
    search.addEventListener('input', filter);
    topic.addEventListener('change', filter);
    filter();
  }
  const form = byId('projectPlan');
  if (form) {
    const key = 'vl-p4-propuesta:' + location.pathname;
    const status = byId('planStatus');
    const inputs = [...form.querySelectorAll('input, textarea')];
    try {
      const saved = JSON.parse(localStorage.getItem(key) || 'null');
      if (saved && typeof saved === 'object') {
        inputs.forEach(input => { if (typeof saved[input.name] === 'string') input.value = saved[input.name].slice(0, input.maxLength); });
        status.textContent = 'Borrador recuperado de este navegador. Descarga una copia para llevarla a clase.';
      }
    } catch { status.textContent = 'El guardado local no está disponible. Puedes escribir y descargar tu propuesta.'; }
    function save() {
      try {
        localStorage.setItem(key, JSON.stringify(Object.fromEntries(inputs.map(input => [input.name, input.value]))));
        status.textContent = 'Borrador guardado en este navegador; todavía no se ha enviado al docente.';
      } catch { status.textContent = 'No se pudo guardar en el navegador. Descarga una copia antes de cerrar.'; }
    }
    form.addEventListener('input', save);
    form.addEventListener('submit', event => event.preventDefault());
    document.querySelectorAll('[data-choose]').forEach(button => button.addEventListener('click', () => {
      const title = byId('plan-idea');
      const question = byId('plan-pregunta');
      if ((title.value.trim() || question.value.trim()) && title.value !== button.dataset.choose) {
        if (!window.confirm('¿Cambiar el nombre y la pregunta del borrador por esta idea? Los demás campos se conservarán.')) return;
      }
      title.value = button.dataset.choose;
      question.value = button.dataset.question;
      save();
      byId('mi-propuesta').scrollIntoView({behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'});
      title.focus({preventScroll:true});
    }));
    function proposalText() {
      const topic = location.pathname.includes('calor-y-energia') ? 'Calor y energía' : 'Ondas y campos';
      const text = `VIRTUALAB · FÍSICA · ${topic}\nPROPUESTA DE PROYECTO\n\n` + inputs.map(input => {
        const label = input.parentElement.firstChild.textContent.trim();
        return `${label}\n${input.value.trim() || '(Por completar)'}\n`;
      }).join('\n');
      return text;
    }
    byId('previewPlan').addEventListener('click', () => {
      byId('planText').value = proposalText();
      byId('planPreview').hidden = false;
      byId('planText').focus();
    });
    byId('downloadPlan').addEventListener('click', () => {
      const topic = location.pathname.includes('calor-y-energia') ? 'Calor y energía' : 'Ondas y campos';
      const text = proposalText();
      const url = URL.createObjectURL(new Blob(['\uFEFF', text], {type:'text/plain;charset=utf-8'}));
      const a = document.createElement('a');
      a.href = url; a.download = `Propuesta_Fisica_${topic}.txt`;
      document.body.appendChild(a); a.click(); a.remove();
      setTimeout(() => URL.revokeObjectURL(url), 1000);
      status.textContent = 'Se ha solicitado la descarga. Guarda tu archivo y compártelo con el docente por el medio acordado.';
    });
    byId('clearPlan').addEventListener('click', () => {
      if (!window.confirm('¿Borrar este borrador del navegador? Descarga una copia si quieres conservarlo.')) return;
      form.reset();
      byId('planText').value = '';
      byId('planPreview').hidden = true;
      try { localStorage.removeItem(key); } catch { /* La edición y descarga siguen disponibles. */ }
      status.textContent = 'Borrador borrado. Puedes empezar otra propuesta.';
    });
  }
  const mass = byId('phaseMass');
  if (mass) {
    const energy = byId('phaseEnergy');
    const c = 4186, latent = 334000;
    function phase() {
      const m = Number(mass.value) / 1000;
      const max = m * (latent + c * 100) / 1000;
      energy.max = max.toFixed(2);
      if (Number(energy.value) > max) energy.value = energy.max;
      const q = Number(energy.value) * 1000;
      byId('phaseMassLabel').textContent = `${mass.value} g`;
      byId('phaseEnergyLabel').textContent = `${Number(energy.value).toFixed(2)} kJ`;
      const fusion = m * latent;
      let result;
      if (q < fusion) {
        const fraction = q / fusion;
        result = `Temperatura: 0 °C. Agua líquida: ${(fraction*m*1000).toFixed(1)} g; hielo restante: ${((1-fraction)*m*1000).toFixed(1)} g. La energía se emplea en la fusión.`;
      } else {
        const temperature = Math.min(100, Math.max(0, (q-fusion)/(m*c)));
        result = `Todo el hielo se ha fundido. Temperatura del agua: ${temperature.toFixed(1)} °C. Energía de fusión: ${(fusion/1000).toFixed(2)} kJ; energía para calentar el agua: ${((q-fusion)/1000).toFixed(2)} kJ.`;
      }
      byId('phaseResult').textContent = result;
    }
    mass.addEventListener('input', phase); energy.addEventListener('input', phase); phase();
  }
  const initial = byId('decayInitial');
  if (initial) {
    const half = byId('decayHalf');
    function decay() {
      const n = Number(initial.value), k = Number(half.value), fraction = 2 ** -k;
      byId('decayInitialLabel').textContent = n;
      byId('decayHalfLabel').textContent = k;
      byId('decayResult').textContent = `Cantidad esperada restante: ${(n*fraction).toFixed(2)}; fracción inicial: ${(100*fraction).toFixed(2)} %. Las cantidades fraccionarias son promedios esperados, no partes de un núcleo.`;
      const path = [];
      for(let i=0;i<=120;i++) {
        const x = i/20;
        path.push(`${i ? 'L':'M'}${60+x*80},${245-210*2**-x}`);
      }
      byId('decayPath').setAttribute('d',path.join(' '));
      byId('decayPoint').setAttribute('cx',60+k*80);
      byId('decayPoint').setAttribute('cy',245-210*fraction);
      const ticks = byId('decayTicks'); ticks.replaceChildren();
      function label(x,y,text) {
        const node=document.createElementNS('http://www.w3.org/2000/svg','text');
        node.setAttribute('x',x);node.setAttribute('y',y);node.textContent=text;ticks.appendChild(node);
      }
      for(let i=0;i<=6;i++) label(56+i*80,267,i);
      label(13,40,n);label(13,145,n/2);label(35,245,'0');
      byId('decayChartDesc').textContent = `Curva esperada desde ${n} hasta ${(n/64).toFixed(2)} núcleos en seis semividas; el punto seleccionado indica ${(n*fraction).toFixed(2)} tras ${k} semividas.`;
    }
    initial.addEventListener('input',decay); half.addEventListener('input',decay); decay();
  }
})();
