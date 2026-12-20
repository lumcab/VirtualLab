/* Modelos ideales compartidos por los laboratorios. Unidades indicadas en cada función. */
(function (root) {
  'use strict';
  const M = {
    rampa(angulo, longitud) { const a = 9.8 * Math.sin(angulo * Math.PI / 180); return {a, tiempo: Math.sqrt(2 * longitud / a)}; },
    regla(inicio, longitud) { return {inicio, final: inicio + longitud, longitud, mm: longitud * 10}; },
    densidad(masa, volumen) { const rho = masa / volumen; return {rho, fraccion: Math.min(rho,1), estado: Math.abs(rho - 1) < 1e-9 ? 'Suspendido' : rho < 1 ? 'Flota' : 'Se hunde'}; },
    movimiento(ida, vuelta, rapidez) { const distancia = ida + vuelta, tiempo = distancia / rapidez; return {distancia, desplazamiento: ida - vuelta, tiempo, rapidez, velocidad: tiempo ? (ida - vuelta) / tiempo : 0}; },
    fuerzas(derecha, izquierda, masa, inicial, tiempo) { const neta = derecha - izquierda, a = neta / masa; return {neta, a, velocidad: inicial + a * tiempo, posicion: inicial * tiempo + 0.5 * a * tiempo * tiempo}; },
    rozamientoHorizontal(fuerza, masa, coeficiente, velocidad, gravedad = 9.8) {
      const limite = coeficiente * masa * gravedad;
      const rozamiento = velocidad === 0
        ? -Math.sign(fuerza) * Math.min(Math.abs(fuerza), limite)
        : -Math.sign(velocidad) * limite;
      const neta = fuerza + rozamiento;
      return { rozamiento, neta, aceleracion: neta / masa };
    },
    circuito(voltaje, resistencia, cerrado) { return {corriente: cerrado ? voltaje / resistencia : 0, potencia: cerrado ? voltaje * voltaje / resistencia : 0}; }
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = M;
  else root.FisicaModelos = M;
})(typeof window !== 'undefined' ? window : this);
