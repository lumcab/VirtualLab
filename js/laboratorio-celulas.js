(() => {
  'use strict';
  const lab = document.querySelector('.bio-lab');
  if (!lab) return;

  const structures = {
    membrana: ['Membrana', 'Rodea la célula y regula el paso de sustancias. Está en los dos modelos.'],
    nucleo: ['Núcleo', 'Contiene la mayor parte del material genético en los dos modelos.'],
    pared: ['Pared celular', 'Es una capa rígida por fuera de la membrana. Ayuda a mantener la forma de la célula vegetal.'],
    cloroplastos: ['Cloroplastos', 'En este modelo de una hoja captan luz para la fotosíntesis. Algunas células vegetales, como las de muchas raíces, no tienen cloroplastos.'],
  };
  const labTitles = {
    vegetal: 'Modelo de una célula vegetal de una hoja.',
    animal: 'Modelo de una célula animal, sin pared celular ni cloroplastos.',
  };
  const parts = [...lab.querySelectorAll('[data-cell-part]')];
  const caption = lab.querySelector('#bio-caption');
  const title = lab.querySelector('#bio-part-title');
  const description = lab.querySelector('#bio-part-text');
  const feedback = lab.querySelector('#bio-answer');

  function highlight(part) {
    lab.dataset.part = part;
    [title.textContent, description.textContent] = structures[part];
    for (const button of parts) button.setAttribute('aria-pressed', String(button.dataset.cellPart === part));
  }

  function selectModel(model) {
    lab.dataset.model = model;
    const plant = model === 'vegetal';
    for (const button of parts) button.hidden = !plant && button.hasAttribute('data-plant-only');
    if (!plant && ['pared', 'cloroplastos'].includes(lab.dataset.part)) highlight('membrana');
    caption.textContent = labTitles[model] + ' Las estructuras y sus tamaños son esquemáticos.';
  }

  for (const option of lab.querySelectorAll('[name="bio-model"]')) {
    option.addEventListener('change', () => selectModel(option.value));
  }
  for (const button of parts) button.addEventListener('click', () => highlight(button.dataset.cellPart));
  for (const button of lab.querySelectorAll('[data-cell-answer]')) {
    button.addEventListener('click', () => {
      const correct = button.dataset.cellAnswer === 'membrana';
      feedback.dataset.state = correct ? 'correct' : 'retry';
      feedback.textContent = correct
        ? 'Correcto. Ambos modelos tienen membrana.'
        : 'Revisa ambos modelos. La pared celular aparece en el modelo vegetal.';
    });
  }

  selectModel(lab.querySelector('[name="bio-model"]:checked').value);
  lab.querySelector('.bio-lab-workbench').hidden = false;
})();
