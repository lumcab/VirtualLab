/* Comprobación de los «Ejercicios propuestos» de Física.
   Acepta coma o punto decimal, signo menos Unicode y notación científica.
   No modifica los retos cortos que usan js/fisica-retos.js. */
(() => {
  'use strict';

  function normalizarNumero(texto) {
    const sup = '⁰¹²³⁴⁵⁶⁷⁸⁹';
    let s = String(texto ?? '').trim()
      .replace(/[\u2212\u2013]/g, '-')
      .replace(/\u207b/g, '-')
      .replace(/\u207a/g, '+')
      .replace(/[\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079]/g, d => String(sup.indexOf(d)))
      .replace(/\s+/g, '');
    if (!s) return NaN;
    // Acepta 3,2×10^-4, 3,2×10⁻⁴, 3.2x10^4 o 3,2·10^4 y lo convierte a 3.2e-4.
    s = s.replace(/[×xX·*]10\^?([+-]?\d+)/, 'e$1');
    if (s.includes(',') && s.includes('.')) return NaN;
    s = s.replace(',', '.');
    if (!/^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$/.test(s)) return NaN;
    const n = Number(s);
    return Number.isFinite(n) ? n : NaN;
  }

  function evaluarNumero(texto, esperado, tolerancia) {
    const valor = normalizarNumero(texto);
    if (!Number.isFinite(valor)) {
      return { estado: 'formato', valor: NaN };
    }
    const tol = Number(tolerancia);
    const limite = Number.isFinite(tol) && tol > 0 ? tol : 0;
    const objetivo = Number(esperado);
    const escala = Math.max(Math.abs(valor), Math.abs(objetivo), limite);
    const margen = limite + Number.EPSILON * escala * 4;
    const correcto = Number.isFinite(objetivo) && Math.abs(valor - objetivo) <= margen;
    return { estado: correcto ? 'correct' : 'retry', valor };
  }

  function evaluarOpcion(seleccionada, esperada) {
    if (seleccionada === null || seleccionada === undefined || seleccionada === '') {
      return 'vacio';
    }
    return String(seleccionada) === String(esperada) ? 'correct' : 'retry';
  }

  const MENSAJES = {
    vacio: 'Elige una opción antes de comprobar tu respuesta.',
    opcionCorrecta: '¡Correcto! Tu elección coincide con la respuesta esperada. Puedes abrir la solución para revisar el porqué.',
    opcionIncorrecta: 'Aún no. Revisa la pista y compara cada opción con el enunciado; puedes intentarlo de nuevo.',
    formato: 'Escribe un número válido, sin unidades ni separadores de miles. Puedes usar coma o punto decimal y notación científica (por ejemplo, 3,5e-4).',
    numericaCorrecta: '¡Correcto! Tu resultado está dentro de la tolerancia esperada. Abre la solución paso a paso para comparar tu procedimiento.',
    numericaIncorrecta: 'Aún no es correcto. Revisa las unidades y las operaciones; abre una pista o la solución si lo necesitas y vuelve a intentarlo.'
  };

  const api = { normalizarNumero, evaluarNumero, evaluarOpcion, inicializar };
  if (typeof window !== 'undefined') window.FisicaPractica = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  if (typeof document === 'undefined') return;

  function articuloDe(form) {
    return form.closest('[data-ph-ejercicio]') || form.closest('.ph-ejercicio');
  }

  function salida(form) {
    return form.querySelector('[data-ph-feedback]');
  }

  function mostrar(form, estado, mensaje) {
    const box = salida(form);
    if (!box) return;
    box.hidden = false;
    box.dataset.state = estado;
    box.textContent = mensaje;
    const card = articuloDe(form);
    if (card) card.dataset.estado = estado === 'correct' ? 'correcto' : 'reintentar';
  }

  function limpiar(form) {
    const box = salida(form);
    if (box) {
      box.hidden = true;
      box.textContent = '';
      delete box.dataset.state;
    }
    const card = articuloDe(form);
    if (card) delete card.dataset.estado;
    form.querySelectorAll('.ph-ej-opcion').forEach(label => {
      label.classList.remove('ph-ej-opcion--correcta', 'ph-ej-opcion--error');
    });
    const input = form.querySelector('input[name="valor"]');
    if (input) input.removeAttribute('aria-invalid');
  }

  function inicializar(root) {
    const ambito = root && typeof root.querySelectorAll === 'function' ? root : document;
    ambito.querySelectorAll('.ph-ejercicio').forEach(card => {
      if (card.dataset.phListo === '1') return;
      const form = card.querySelector('form.ph-ej-form');
      if (!form) return;
      card.dataset.phListo = '1';
      const tipo = card.dataset.tipo;

      if (tipo === 'opcion') {
        form.addEventListener('submit', event => {
          event.preventDefault();
          const elegida = form.querySelector('input[type="radio"]:checked');
          const estado = evaluarOpcion(elegida ? elegida.value : null, card.dataset.respuesta);
          form.querySelectorAll('.ph-ej-opcion').forEach(label => {
            label.classList.remove('ph-ej-opcion--correcta', 'ph-ej-opcion--error');
          });
          if (estado === 'vacio') {
            mostrar(form, 'retry', MENSAJES.vacio);
            return;
          }
          const etiqueta = elegida.closest('.ph-ej-opcion');
          if (estado === 'correct') {
            if (etiqueta) etiqueta.classList.add('ph-ej-opcion--correcta');
            mostrar(form, 'correct', MENSAJES.opcionCorrecta);
          } else {
            if (etiqueta) etiqueta.classList.add('ph-ej-opcion--error');
            mostrar(form, 'retry', MENSAJES.opcionIncorrecta);
          }
        });
        form.addEventListener('change', () => limpiar(form));
      } else {
        const input = form.querySelector('input[name="valor"]');
        if (!input) return;
        form.addEventListener('submit', event => {
          event.preventDefault();
          const resultado = evaluarNumero(input.value, card.dataset.respuesta, card.dataset.tolerancia);
          if (resultado.estado === 'formato') {
            input.setAttribute('aria-invalid', 'true');
            mostrar(form, 'retry', MENSAJES.formato);
            input.focus();
            return;
          }
          if (resultado.estado === 'correct') {
            input.removeAttribute('aria-invalid');
            mostrar(form, 'correct', MENSAJES.numericaCorrecta);
          } else {
            input.removeAttribute('aria-invalid');
            mostrar(form, 'retry', MENSAJES.numericaIncorrecta);
          }
        });
        input.addEventListener('input', () => {
          const box = salida(form);
          if (box && !box.hidden) limpiar(form);
        });
      }
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => inicializar(document));
  } else {
    inicializar(document);
  }
})();
