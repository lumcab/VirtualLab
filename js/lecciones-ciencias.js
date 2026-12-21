(() => {
  'use strict';

  const lens = document.querySelector('[data-magnification]');
  if (lens) {
    const ocular = lens.elements.ocular;
    const objective = lens.elements.objetivo;
    const reading = lens.querySelector('output');
    const update = () => {
      reading.value = ocular.value + ' × ' + objective.value + ' = ' +
        Number(ocular.value) * Number(objective.value) + '×';
    };
    lens.addEventListener('change', update);
    update();
    lens.hidden = false;
  }

  const tools = document.querySelector('[data-lab-tools]');
  if (tools) {
    const task = tools.elements.tarea;
    const reading = tools.querySelector('output');
    const method = tools.querySelector('[data-tool-method]');
    const instruments = {
      volumen: ['Probeta graduada', 'Lee a la altura de los ojos la parte inferior de la curva del agua.'],
      masa: ['Balanza', 'Si usas un recipiente, descuenta su masa o pon la balanza en cero con el recipiente vacío.'],
      mezcla: ['Vaso de precipitados', 'Usa el vaso para contener y remover la mezcla. Sus marcas son aproximadas.'],
    };
    const update = () => {
      const [instrument, instruction] = instruments[task.value];
      reading.value = instrument;
      method.textContent = instruction;
    };
    tools.addEventListener('change', update);
    update();
    tools.hidden = false;
  }

  for (const explorer of document.querySelectorAll('[data-science-explorer]')) {
    const controls = explorer.querySelector('.science-explorer-tabs');
    const buttons = [...controls.querySelectorAll('button')];
    const panels = [...explorer.querySelectorAll('.science-case')];
    const show = index => {
      buttons.forEach((button, position) => {
        const active = index === position;
        button.setAttribute('aria-pressed', String(active));
        panels[position].hidden = !active;
      });
    };
    controls.addEventListener('click', event => {
      const button = event.target.closest('[data-science-case]');
      if (button) show(Number(button.dataset.scienceCase));
    });
    show(0);
    controls.hidden = false;
  }

  for (const quiz of document.querySelectorAll('[data-science-quiz]')) {
    const submit = quiz.querySelector('button[type="submit"]');
    const reset = quiz.querySelector('button[type="reset"]');
    const score = quiz.querySelector('[data-score]');
    const questions = [...quiz.querySelectorAll('fieldset')];
    const solutions = quiz.parentElement.querySelector('[data-solutions]');
    quiz.addEventListener('submit', event => {
      event.preventDefault();
      let correct = 0;
      for (const question of questions) {
        const choice = question.querySelector('input:checked');
        if (!choice) continue;
        const feedback = question.querySelector('[data-feedback]');
        const passed = choice.value === question.dataset.answer;
        correct += Number(passed);
        feedback.textContent = (passed ? 'Correcto. ' : 'Revisa esta idea. ') + choice.dataset.explanation;
        feedback.dataset.state = passed ? 'correct' : 'retry';
      }
      score.textContent = correct + ' de ' + questions.length + ' respuestas correctas.';
      reset.hidden = false;
    });
    quiz.addEventListener('change', event => {
      const feedback = event.target.closest('fieldset')?.querySelector('[data-feedback]');
      if (feedback) feedback.textContent = '';
      score.textContent = '';
    });
    quiz.addEventListener('reset', () => {
      for (const item of quiz.querySelectorAll('[data-feedback]')) item.textContent = '';
      score.textContent = 'Puedes intentarlo de nuevo.';
      reset.hidden = true;
    });
    if (solutions) solutions.hidden = true;
    submit.hidden = false;
  }
})();
