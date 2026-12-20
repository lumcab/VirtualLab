(() => {
  'use strict';

  const lab = document.querySelector('.nl-console');
  if (!lab) return;

  const quantity = lab.querySelector('#nl-quantity');
  const count = lab.querySelector('#nl-count');
  const books = lab.querySelector('.nl-books');
  const result = lab.querySelector('#nl-result');
  const budget = Number(lab.dataset.budget);
  const price = Number(lab.dataset.price);
  const formatter = new Intl.NumberFormat('es-CO', { useGrouping: 'always' });
  const pesos = value => '$' + formatter.format(value);

  function showQuantity() {
    count.value = quantity.value;
    books.replaceChildren();
    for (let i = 0; i < quantity.valueAsNumber; i += 1) {
      const book = document.createElement('span');
      book.className = 'nl-book';
      books.append(book);
    }
    result.textContent = '';
    delete result.dataset.budgetState;
  }

  quantity.addEventListener('input', showQuantity);
  lab.querySelector('#nl-check').addEventListener('click', () => {
    const total = quantity.valueAsNumber * price;
    const difference = budget - total;
    const balance = difference < 0
      ? 'Te faltan ' + pesos(-difference) + '.'
      : 'Te sobran ' + pesos(difference) + '.';
    result.dataset.budgetState = difference < 0 ? 'short' : 'enough';
    result.textContent = quantity.value + ' × ' + pesos(price) + ' = ' + pesos(total) + '. ' + balance;
  });

  showQuantity();
  lab.hidden = false;
})();
