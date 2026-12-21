/* Ayudas desplegables para los cuestionarios de las lecciones originales. */
(() => {
  function details(label, content) {
    const panel = document.createElement('details');
    const summary = document.createElement('summary');
    summary.textContent = label;
    panel.append(summary, content);
    return panel;
  }

  function plainText(text) {
    return text.replace(/<[^>]*>/g, '');
  }

  window.actualizarAyudaDelEjercicio = question => {
    const options = question.opts;
    const index = question.ans ?? options?.findIndex(option => option.isCorrect);
    const answer = options?.[index];
    const answerText = typeof answer === 'string' ? answer : answer?.text;
    const reason = question.exp ?? question.fbGood ?? question.fbOk ?? question.fb;
    const container = document.getElementById('qOpts');
    if (typeof answerText !== 'string' || typeof reason !== 'string' || !container) return;

    let help = container.parentElement.querySelector('.vl-quiz-help');
    if (!help) {
      help = document.createElement('div');
      help.className = 'vl-quiz-help';
      container.after(help);
    }

    const hint = document.createElement('p');
    hint.textContent = 'Identifica qué te piden y qué datos necesitas. Si hay cantidades, compara también sus unidades.';
    const steps = document.createElement('ol');
    const explanation = document.createElement('li');
    explanation.textContent = plainText(reason);
    const choice = document.createElement('li');
    choice.textContent = 'Respuesta: ' + plainText(answerText);
    steps.append(explanation, choice);
    help.replaceChildren(
      details('Ver una pista', hint),
      details('Ver la solución paso a paso', steps),
    );
  };
})();
