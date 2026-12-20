/* Filtros combinables de Aplicaciones de las ciencias. */
(() => {
  const form = document.querySelector('.project-filters');
  if (!form) return;
  const subject = form.elements.materia;
  const topic = form.elements.tema;
  const query = form.elements.buscar;
  const topics = [...topic.options].filter(option => option.value);
  const status = document.querySelector('[data-project-results]');
  const empty = document.querySelector('[data-project-empty]');
  const fold = text => text.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const groups = [...document.querySelectorAll('[data-project-group]')].map(element => ({
    element,
    cards: [...element.querySelectorAll('[data-project-card]')].map(card => ({
      element: card,
      searchable: fold(card.dataset.projectCard),
    })),
  }));

  function narrowTopics() {
    topics.forEach(option => {
      option.hidden = Boolean(subject.value && !option.dataset.subjects.split(' ').includes(subject.value));
      option.disabled = option.hidden;
    });
    if (topic.selectedOptions[0]?.hidden) topic.value = '';
  }

  function update() {
    const words = fold(query.value).trim().split(/\s+/).filter(Boolean);
    let total = 0;
    for (const { element, cards } of groups) {
      const matchesGroup = (!subject.value || subject.value === element.dataset.subject) &&
        (!topic.value || topic.value === element.dataset.topic);
      let count = 0;
      for (const card of cards) {
        const match = matchesGroup && words.every(word => card.searchable.includes(word));
        card.element.hidden = !match;
        if (match) count++;
      }
      element.hidden = count === 0;
      total += count;
    }
    status.textContent = total === 1 ? '1 proyecto disponible' : total + ' proyectos disponibles';
    const available = !subject.value || groups.some(group => group.element.dataset.subject === subject.value);
    empty.hidden = total !== 0;
    empty.textContent = available ? 'Prueba otra búsqueda o cambia los filtros para ver más proyectos.'
      : 'Las guías de ' + subject.selectedOptions[0].textContent.split(' · ')[0] + ' están en preparación.';
  }

  form.addEventListener('submit', event => event.preventDefault());
  subject.addEventListener('change', () => { narrowTopics(); update(); });
  topic.addEventListener('change', update);
  query.addEventListener('input', update);

  const params = new URLSearchParams(location.search);
  for (const field of [subject, topic]) {
    const value = params.get(field.name);
    if ([...field.options].some(option => option.value === value)) field.value = value;
  }
  form.hidden = false;
  status.hidden = false;
  narrowTopics();
  update();
})();
