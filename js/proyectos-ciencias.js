/* Bitácora local, comprobación y autoevaluación de proyectos escolares. */
(() => {
  'use strict';

  const decision = document.querySelector('.project-decision');
  if (decision) {
    const output = decision.querySelector('[data-decision-feedback]');
    decision.hidden = false;
    decision.addEventListener('submit', event => {
      event.preventDefault();
      const selected = decision.querySelector('input:checked');
      if (!selected) return;
      const correct = selected.value === decision.dataset.correct;
      output.textContent = selected.dataset.feedback;
      output.dataset.state = correct ? 'correct' : 'retry';
    });
    decision.addEventListener('change', () => {
      output.textContent = '';
      delete output.dataset.state;
    });
  }

  const rubric = document.querySelector('.project-rubric');
  if (rubric) {
    const fields = Array.from(rubric.querySelectorAll('select'));
    const result = rubric.querySelector('[data-rubric-result]');
    rubric.querySelectorAll('[data-rubric-field]').forEach(field => { field.hidden = false; });
    rubric.addEventListener('change', () => {
      const assessed = fields.filter(field => field.value !== '');
      const score = assessed.reduce((total, field) => total + Number(field.value), 0);
      result.textContent = assessed.length === fields.length
        ? 'Tu autoevaluación: ' + score + ' de ' + fields.length * 2 + ' puntos.'
        : 'Has valorado ' + assessed.length + ' de ' + fields.length + ' criterios.';
    });
  }

  const journal = document.querySelector('[data-project-journal]');
  if (!journal) return;
  const id = journal.dataset.projectJournal;
  const storageKey = 'virtuallab-proyecto-' + id;
  const form = journal.querySelector('[data-journal-form]');
  const fields = Array.from(form.querySelectorAll('input, select'));
  const table = journal.querySelector('[data-journal-table]');
  const rows = table.querySelector('tbody');
  const headers = [...table.querySelectorAll('thead th:not(.project-remove-cell)')].map(th => th.textContent);
  const output = journal.querySelector('[data-journal-status]');
  const download = journal.querySelector('[data-download]');
  const actions = journal.querySelector('[data-journal-actions]');
  const limit = 150;
  let canSave = true;
  let records = [];
  try {
    const saved = JSON.parse(localStorage.getItem(storageKey) || '[]');
    if (Array.isArray(saved)) {
      records = saved.filter(row => Array.isArray(row) && row.length === fields.length &&
        row.every(cell => typeof cell === 'string')).slice(0, limit);
    }
  } catch {
    canSave = false;
  }

  function show(message) {
    output.textContent = message + (canSave ? '' :
      ' El almacenamiento local no está disponible. Descarga una copia antes de salir.');
  }

  function save() {
    try {
      localStorage.setItem(storageKey, JSON.stringify(records));
      canSave = true;
    } catch {
      canSave = false;
    }
  }

  function render() {
    rows.replaceChildren();
    records.forEach((record, index) => {
      const row = document.createElement('tr');
      record.forEach(value => {
        const cell = document.createElement('td');
        cell.textContent = value || '—';
        row.append(cell);
      });
      const cell = document.createElement('td');
      cell.className = 'project-remove-cell';
      const remove = document.createElement('button');
      remove.type = 'button';
      remove.dataset.removeRow = String(index);
      remove.className = 'project-button';
      remove.textContent = 'Quitar';
      remove.setAttribute('aria-label', 'Quitar observación ' + (index + 1));
      cell.append(remove);
      row.append(cell);
      rows.append(row);
    });
    table.hidden = records.length === 0;
    download.disabled = records.length === 0;
  }

  const relation = form.dataset.countCheck ? form.dataset.countCheck.split(',').map(Number) : [];
  function validateCounts() {
    if (!relation.length) return;
    const [cases, total, extra] = relation;
    const values = fields.map(field => Number(field.value));
    fields[cases].setCustomValidity(values[cases] > values[total]
      ? 'La cantidad de casos debe ser menor o igual que el total.' : '');
    if (extra !== undefined) {
      fields[extra].setCustomValidity(values[cases] + values[extra] > values[total]
        ? 'La suma de casos sin uso y puntos con goteo debe ser menor o igual que el total.' : '');
    }
  }

  fields.filter(field => field.type === 'text').forEach(field => {
    field.addEventListener('input', () => {
      const missing = field.required && !field.value.trim();
      field.setCustomValidity(missing ? 'Escribe un dato para este campo.' : '');
    });
  });

  form.hidden = false;
  actions.hidden = false;
  form.addEventListener('input', validateCounts);
  form.addEventListener('submit', event => {
    event.preventDefault();
    validateCounts();
    if (!form.reportValidity()) return;
    if (records.length >= limit) {
      show('La bitácora está llena. Descarga una copia y quita filas si quieres seguir registrando.');
      return;
    }
    records.push(fields.map(field => field.value.trim()));
    save();
    form.reset();
    validateCounts();
    render();
    show('Observación añadida. Total: ' + records.length + '.');
    fields[0].focus();
  });

  rows.addEventListener('click', event => {
    const button = event.target.closest('[data-remove-row]');
    if (!button) return;
    const index = Number(button.dataset.removeRow);
    records.splice(index, 1);
    save();
    render();
    show('Observación quitada. Total: ' + records.length + '.');
    (rows.querySelector('[data-remove-row="' + index + '"]') || fields[0]).focus();
  });

  function quote(value) {
    // Impide que el texto pegado se calcule como fórmula al abrirlo en una hoja.
    const safe = /^[=+@-]/.test(value) && !/^-?\d+(?:\.\d+)?$/.test(value) ? "'" + value : value;
    return '"' + safe.replaceAll('"', '""') + '"';
  }

  download.addEventListener('click', () => {
    const content = [headers, ...records].map(row => row.map(quote).join(',')).join('\r\n');
    const url = URL.createObjectURL(new Blob(['\uFEFF', content], {type:'text/csv;charset=utf-8'}));
    const link = document.createElement('a');
    link.href = url;
    link.download = 'bitacora-' + id + '.csv';
    document.body.append(link);
    link.click();
    link.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
    show('La bitácora está lista para descargar.');
  });

  const paper = journal.querySelector('.project-paper');
  let wasOpen = false;
  window.addEventListener('beforeprint', () => {
    wasOpen = paper.open;
    paper.open = true;
  });
  window.addEventListener('afterprint', () => { paper.open = wasOpen; });
  journal.querySelector('[data-print]').addEventListener('click', () => window.print());
  render();
  if (records.length || !canSave) show('Observaciones en la bitácora: ' + records.length + '.');
})();
