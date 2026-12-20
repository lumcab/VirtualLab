"""Portadas y controles de los laboratorios de números."""

LABORATORIOS = {
    "enteros": {
        "art": [
            "−",
            "0",
            "+",
            "→"
        ],
        "hero": "<div class=\"nl-hero-art nv-hero-line\" role=\"img\" aria-label=\"El ascensor sube cuatro pisos desde menos tres hasta uno.\">\n  <div class=\"nv-hero-axis\" aria-hidden=\"true\"><span>−3</span><span>0</span><span>+1</span><i></i></div>\n  <div class=\"nl-equation\" aria-hidden=\"true\"><strong>−3 + 4</strong> <span>=</span> <strong>1</strong></div>\n</div>",
        "controls": "<div class=\"nl-console nv-console\" data-number-lab=\"line\" hidden>\n  <div class=\"nl-control\">\n    <label for=\"nl-start\">Piso inicial</label>\n    <output for=\"nl-start\">−3</output>\n  </div>\n  <input id=\"nl-start\" type=\"range\" min=\"-4\" max=\"4\" value=\"-3\">\n  <div class=\"nl-control\">\n    <label for=\"nl-change\">Cambio en pisos</label>\n    <output for=\"nl-change\">+4</output>\n  </div>\n  <input id=\"nl-change\" type=\"range\" min=\"-4\" max=\"4\" value=\"4\" aria-describedby=\"nl-prediction\">\n  <p id=\"nl-prediction\">Un cambio positivo sube. Uno negativo baja. Predice el piso final.</p>\n  <div class=\"nv-number-line\" aria-hidden=\"true\"></div>\n  <p class=\"nv-legend\">I: inicio. F: final.</p>\n  <button class=\"vl-button nv-check\" type=\"button\">Ver el piso final</button>\n  <div class=\"nl-result\" role=\"status\" aria-atomic=\"true\"></div>\n</div>"
    },
    "potencias": {
        "art": [
            "²",
            "×",
            "√",
            "="
        ],
        "hero": "<div class=\"nl-hero-art nv-hero-grid\" role=\"img\" aria-label=\"Tres filas de tres fichas forman un cuadrado de nueve fichas.\">\n  <div class=\"nv-square nv-hero-square\" aria-hidden=\"true\">\n    <i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i>\n  </div>\n  <div class=\"nl-equation\" aria-hidden=\"true\"><strong>3²</strong> <span>=</span> <strong>9</strong></div>\n</div>",
        "controls": "<div class=\"nl-console nv-console\" data-number-lab=\"square\" hidden>\n  <div class=\"nl-control\">\n    <label for=\"nl-side\">Fichas por lado</label>\n    <output for=\"nl-side\">4</output>\n  </div>\n  <input id=\"nl-side\" type=\"range\" min=\"1\" max=\"8\" value=\"4\" aria-describedby=\"nl-prediction\">\n  <div class=\"nl-scale\" aria-hidden=\"true\"><span>1</span><span>8</span></div>\n  <p id=\"nl-prediction\">Predice cuántas fichas hay en todo el cuadrado. Después, comprueba la potencia y su raíz.</p>\n  <div class=\"nv-square nv-lab-square\" aria-hidden=\"true\"></div>\n  <button class=\"vl-button nv-check\" type=\"button\">Contar las fichas</button>\n  <div class=\"nl-result\" role=\"status\" aria-atomic=\"true\"></div>\n</div>"
    }
}
