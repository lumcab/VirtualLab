(() => {
  'use strict';

  const calendar = document.getElementById('calendario');
  const cards = [...calendar.querySelectorAll('[data-period-start]')];
  const dateFormat = new Intl.DateTimeFormat('sv-SE', {
    timeZone: 'America/Bogota',
    year: 'numeric',
    month: '2-digit',
    day: '2-digit'
  });
  const labels = {
    current: 'En curso',
    closing: 'En cierre',
    complete: 'Finalizado',
    next: 'Próximo',
    scheduled: 'Programado'
  };

  function updateCalendar() {
    const today = dateFormat.format(new Date());
    const current = cards.findLast(card => card.dataset.periodStart <= today && today <= card.dataset.periodEnd);
    const next = cards.find(card => today < card.dataset.periodStart);

    for (const card of cards) {
      let state = 'scheduled';
      if (today > card.dataset.periodEnd) {
        state = 'complete';
      } else if (card === current) {
        state = 'current';
      } else if (today >= card.dataset.periodStart) {
        // En el cronograma institucional puede empezar otro período durante el cierre del anterior.
        state = 'closing';
      } else if (card === next) {
        state = 'next';
      }

      card.dataset.periodState = state;
      const status = card.querySelector('[data-period-status]');
      status.textContent = labels[state];
      status.hidden = false;
    }
  }

  updateCalendar();
  window.addEventListener('pageshow', updateCalendar);
  window.setInterval(updateCalendar, 60000);
})();
