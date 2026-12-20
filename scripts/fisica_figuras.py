"""Figuras SVG nítidas para la práctica de Física.

Cada figura se redibuja a partir de los datos del enunciado, con unidades y
relaciones exactas. Se usan en lugar de las imágenes ilustrativas de las
evaluaciones cuando el gráfico aporta información para resolver. Ninguna
figura resuelve el ejercicio: solo representa el montaje o los datos.

Las flechas se dibujan con polígonos calculados, sin <marker>, para que no
existan IDs SVG duplicados.
"""
import html
import math

_e = html.escape


def _arrow(x1, y1, x2, y2, color="#146b70", width=4, dash="", head=11):
    """Linea con punta de flecha poligonal (sin IDs)."""
    dx, dy = x2 - x1, y2 - y1
    length = math.hypot(dx, dy) or 1
    ux, uy = dx / length, dy / length
    # La linea termina en la base de la punta.
    bx, by = x2 - ux * head * 0.85, y2 - uy * head * 0.85
    px, py = -uy, ux
    h = head * 0.42
    p1 = (x2, y2)
    p2 = (bx + px * h, by + py * h)
    p3 = (bx - px * h, by - py * h)
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ''
    return (
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{color}" '
        f'stroke-width="{width}" stroke-linecap="round"{dash_attr}/>'
        f'<polygon points="{p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} '
        f'{p3[0]:.1f},{p3[1]:.1f}" fill="{color}"/>'
    )


def _text(x, y, value, *, anchor="start", size=15, color="#223e46", weight="600"):
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
        f'font-family="Arial, Helvetica, sans-serif" font-weight="{weight}" '
        f'fill="{color}">{_e(value)}</text>'
    )


def _svg(label, body, *, viewbox="0 0 720 360"):
    return (
        f'<svg class="ph-figura" viewBox="{viewbox}" role="img" '
        f'aria-label="{_e(label)}" xmlns="http://www.w3.org/2000/svg">'
        '<rect class="ph-figura-bg" x="0" y="0" width="100%" height="100%" rx="14"/>'
        f'{body}</svg>'
    )


def figura(nombre):
    """Devuelve la figura SVG asociada al nombre indicado."""
    fn = FIGURAS.get(nombre)
    return fn() if fn else ''


def _vector120():
    ox, oy = 360, 290
    s = 0.62  # 300 N -> 186 px
    ang = math.radians(120)
    ex = ox + 300 * s * math.cos(ang)
    ey = oy - 300 * s * math.sin(ang)
    body = (
        f'<line x1="80" y1="{oy}" x2="670" y2="{oy}" stroke="#9fb8b6" stroke-width="2"/>'
        f'<line x1="{ox}" y1="330" x2="{ox}" y2="45" stroke="#9fb8b6" stroke-width="2"/>'
        + _arrow(ox, oy, 650, oy, "#36506f", 2)
        + _arrow(ox, oy, ox, 60, "#36506f", 2)
        + _text(664, oy + 6, "x", size=18, color="#36506f")
        + _text(ox + 10, 54, "y", size=18, color="#36506f")
        + f'<line x1="{ex:.1f}" y1="{ey:.1f}" x2="{ex:.1f}" y2="{oy}" stroke="#69549c" stroke-width="2" stroke-dasharray="6 5"/>'
        + f'<line x1="{ex:.1f}" y1="{ey:.1f}" x2="{ox}" y2="{ey:.1f}" stroke="#69549c" stroke-width="2" stroke-dasharray="6 5"/>'
        + _arrow(ox, oy, ex, ey, "#b13a48", 5, head=13)
        + f'<path d="M{ox + 52} {oy} A52 52 0 0 0 {ox + 52 * math.cos(ang):.1f} {oy - 52 * math.sin(ang):.1f}" fill="none" stroke="#b0662d" stroke-width="3"/>'
        + _text(ox + 62, oy - 46, "120°", color="#b0662d", size=17)
        + _text(ox + 70, oy + 24, "0°", size=13, color="#536d74", weight="400")
        + _text(ex - 8, ey - 18, "F = 300 N", color="#b13a48", size=17, anchor="end")
        + _text(ex, oy + 28, "Fₓ = −150 N", size=14, color="#69549c", anchor="middle")
        + _text(ox + 12, ey + 6, "F_y = 260 N", size=14, color="#69549c")
        + _text(ox - 8, oy + 26, "O", size=14, color="#36506f")
        + _text(90, 42, "Vector desde el origen: 120° sobre el eje horizontal positivo", size=14, color="#536d74", weight="400")
    )
    return _svg("Vector fuerza de 300 N a 120 grados respecto al eje horizontal positivo, con componentes", body)


def _vectores_tatacoa():
    ox, oy = 120, 290
    s = 5.0  # 5 px/m en ambos ejes
    d1x, d1y = ox + 20 * s, oy - 30 * s
    d2x, d2y = d1x + 40 * s, d1y + 10 * s
    body = (
        ''.join(f'<line x1="{ox + i * 50}" y1="40" x2="{ox + i * 50}" y2="340" stroke="#e4eceb" stroke-width="1"/>' for i in range(12))
        + ''.join(f'<line x1="70" y1="{oy - i * 50}" x2="670" y2="{oy - i * 50}" stroke="#e4eceb" stroke-width="1"/>' for i in range(7))
        + _arrow(ox, oy, 680, oy, "#36506f", 2)
        + _arrow(ox, oy, ox, 35, "#36506f", 2)
        + _text(684, oy + 6, "x (m)", size=14, color="#36506f")
        + _text(ox + 10, 38, "y (m)", size=14, color="#36506f")
        + f'<line x1="{ox}" y1="{d1y:.1f}" x2="{d1x:.1f}" y2="{d1y:.1f}" stroke="#146b70" stroke-width="1.5" stroke-dasharray="4 4"/>'
        + f'<line x1="{d1x:.1f}" y1="{oy}" x2="{d1x:.1f}" y2="{d1y:.1f}" stroke="#146b70" stroke-width="1.5" stroke-dasharray="4 4"/>'
        + _arrow(ox, oy, d1x, d1y, "#146b70", 4, head=12)
        + _arrow(d1x, d1y, d2x, d2y, "#b0662d", 4, head=12)
        + _text(d1x - 10, d1y - 12, "d₁ = (20, 30) m", color="#146b70", size=14, anchor="end")
        + _text(d2x + 8, d2y + 24, "d₂ = (40, −10) m", color="#b0662d", size=14)
        + _text(ox - 8, oy + 22, "O", size=14, color="#36506f")
        + _text(360, 345, "Cuadrícula: 1 cuadro = 10 m en ambos ejes", size=13, color="#536d74", anchor="middle", weight="400")
    )
    return _svg("Suma gráfica de d1=(20,30) m y d2=(40,-10) m a escala igual en ambos ejes", body)


def _andamio():
    body = (
        '<line x1="120" y1="42" x2="600" y2="42" stroke="#536d74" stroke-width="6"/>'
        + '<line x1="225" y1="42" x2="225" y2="170" stroke="#146b70" stroke-width="4"/>'
        + '<line x1="495" y1="42" x2="495" y2="170" stroke="#146b70" stroke-width="4"/>'
        + '<rect x="170" y="170" width="380" height="36" rx="6" fill="#d9e6e4" stroke="#36506f" stroke-width="3"/>'
        + _text(225, 112, "T₁", size=16, color="#146b70", anchor="middle")
        + _text(495, 112, "T₂", size=16, color="#146b70", anchor="middle")
        + _arrow(360, 206, 360, 286, "#b13a48", 4, head=12)
        + _text(372, 248, "P = m·g", size=15, color="#b13a48")
        + _text(360, 320, "Andamio uniforme de 150 kg · cuerdas verticales simétricas", size=14, color="#536d74", anchor="middle", weight="400")
    )
    return _svg("Andamio uniforme sostenido por dos cuerdas verticales simétricas; se indican T1, T2 y el peso", body)


def _atwood():
    body = (
        '<circle cx="360" cy="70" r="40" fill="#eef5f4" stroke="#36506f" stroke-width="4"/>'
        + '<circle cx="360" cy="70" r="7" fill="#36506f"/>'
        + '<line x1="318" y1="70" x2="318" y2="145" stroke="#69549c" stroke-width="3"/>'
        + '<line x1="402" y1="70" x2="402" y2="175" stroke="#b0662d" stroke-width="3"/>'
        + '<rect x="276" y="145" width="84" height="66" rx="8" fill="#a995cc" stroke="#69549c" stroke-width="3"/>'
        + '<rect x="360" y="175" width="84" height="76" rx="8" fill="#e0b689" stroke="#b0662d" stroke-width="3"/>'
        + _text(318, 128, "m₁ = 3 kg", anchor="middle", size=15, color="#69549c")
        + _text(402, 158, "m₂ = 7 kg", anchor="middle", size=15, color="#b0662d")
        + _arrow(240, 205, 240, 155, "#146b70", 3)
        + _text(224, 186, "a", size=15, color="#146b70", anchor="middle")
        + _arrow(480, 225, 480, 275, "#146b70", 3)
        + _text(496, 256, "a", size=15, color="#146b70", anchor="middle")
        + _text(360, 330, "Polea sin fricción y cuerda ligera · g = 9,8 m/s²", size=14, color="#536d74", anchor="middle", weight="400")
    )
    return _svg("Máquina de Atwood con m1 de 3 kg y m2 de 7 kg", body)


def _prensa():
    body = (
        '<rect x="180" y="240" width="440" height="45" rx="8" fill="#dcebea" stroke="#36506f" stroke-width="3"/>'
        + '<rect x="225" y="155" width="44" height="90" fill="#bfe2e7" stroke="#146b70" stroke-width="3"/>'
        + '<rect x="390" y="130" width="150" height="115" fill="#bfe2e7" stroke="#146b70" stroke-width="3"/>'
        + '<rect x="220" y="145" width="54" height="16" rx="3" fill="#9dc3c0" stroke="#146b70" stroke-width="2"/>'
        + '<rect x="384" y="118" width="162" height="18" rx="3" fill="#9dc3c0" stroke="#146b70" stroke-width="2"/>'
        + _text(195, 128, "A₁ = 0,01 m²", anchor="end", size=14, color="#146b70")
        + _text(465, 100, "A₂ = 0,5 m²", anchor="middle", size=14, color="#146b70")
        + _arrow(247, 55, 247, 142, "#b0662d", 4, head=12)
        + _text(247, 42, "F₁ = ?", anchor="middle", size=16, color="#b0662d")
        + _arrow(465, 60, 465, 114, "#69549c", 4, head=12)
        + _text(465, 45, "F₂ = 5000 N", anchor="middle", size=16, color="#69549c")
        + _text(400, 268, "Fluido incompresible en equilibrio", anchor="middle", size=14, color="#36506f", weight="400")
        + '<line x1="600" y1="80" x2="600" y2="285" stroke="#536d74" stroke-width="2"/>'
        + '<line x1="592" y1="80" x2="608" y2="80" stroke="#536d74" stroke-width="2"/>'
        + '<line x1="592" y1="285" x2="608" y2="285" stroke="#536d74" stroke-width="2"/>'
        + _text(614, 190, "h = 2,5 m", size=14, color="#536d74")
        + _text(360, 340, "Prensa hidráulica de la compuerta · mismo fluido, misma presión", anchor="middle", size=14, color="#536d74", weight="400")
    )
    return _svg("Prensa hidráulica con émbolo pequeño A1=0,01 m2, émbolo grande A2=0,5 m2 y columna de agua h=2,5 m", body)


def _boyle():
    x0, y0 = 110, 280
    sx, sy = 60, 0.8  # 1 L -> 60 px; 1 kPa -> 0.8 px
    x3, y200 = x0 + 3 * sx, y0 - 200 * sy
    x6 = x0 + 6 * sx
    yq = 170  # marca de interrogante sin escala (no representa el valor de P2)
    body = (
        f'<line x1="{x0}" y1="{y0}" x2="670" y2="{y0}" stroke="#36506f" stroke-width="2"/>'
        + f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="40" stroke="#36506f" stroke-width="2"/>'
        + _text(665, 304, "V (L)", size=15, color="#36506f", anchor="end")
        + _text(x0 - 12, 55, "P (kPa)", size=15, color="#36506f", anchor="end")
        + f'<line x1="{x0}" y1="{y200:.1f}" x2="{x3:.1f}" y2="{y200:.1f}" stroke="#b0662d" stroke-width="1.5" stroke-dasharray="5 4"/>'
        + f'<line x1="{x3:.1f}" y1="{y0}" x2="{x3:.1f}" y2="{y200:.1f}" stroke="#b0662d" stroke-width="1.5" stroke-dasharray="5 4"/>'
        + f'<circle cx="{x3:.1f}" cy="{y200:.1f}" r="7" fill="#b0662d"/>'
        + _text(x3 - 12, y200 - 14, "Estado 1: (3 L, 200 kPa)", size=15, color="#b0662d", anchor="start")
        + _text(x0 - 10, y200 + 5, "200", size=13, color="#536d74", anchor="end", weight="400")
        + _text(x3, y0 + 20, "3", size=13, color="#536d74", anchor="middle", weight="400")
        + f'<line x1="{x6:.1f}" y1="{y0}" x2="{x6:.1f}" y2="{yq}" stroke="#69549c" stroke-width="1.5" stroke-dasharray="5 4"/>'
        + f'<circle cx="{x6:.1f}" cy="{yq}" r="11" fill="#fff" stroke="#69549c" stroke-width="3"/>'
        + _text(x6, yq + 5, "?", size=16, color="#69549c", anchor="middle")
        + _text(x6 - 12, yq - 20, "Estado 2: V₂ = 6 L, P₂ = ?", size=15, color="#69549c", anchor="start")
        + _text(x6, y0 + 20, "6", size=13, color="#536d74", anchor="middle", weight="400")
        + _arrow(x3 + 22, y200 + 14, x6 - 34, yq + 10, "#69549c", 3, dash="7 5", head=11)
        + _text(360, 345, "Proceso isotérmico de un gas ideal · esquema sin escala", size=13, color="#536d74", anchor="middle", weight="400")
    )
    return _svg("Gráfica presión-volumen: estado inicial (3 L, 200 kPa) y estado final con volumen 6 L y presión desconocida", body)


def _calorimetro():
    body = (
        '<path d="M170 120V290H550V120" fill="#eef6f5" stroke="#36506f" stroke-width="4"/>'
        + '<rect x="174" y="190" width="372" height="96" fill="#bfe2e7"/>'
        + '<line x1="176" y1="190" x2="544" y2="190" stroke="#146b70" stroke-width="2"/>'
        + '<rect x="240" y="62" width="88" height="44" rx="10" fill="#e9b18a" stroke="#b0662d" stroke-width="3"/>'
        + '<rect x="392" y="62" width="88" height="44" rx="10" fill="#a8c6e6" stroke="#36506f" stroke-width="3"/>'
        + _text(284, 89, "200 g · 80 °C", anchor="middle", size=13, color="#5b3218")
        + _text(436, 89, "100 g · 20 °C", anchor="middle", size=13, color="#223e46")
        + _arrow(284, 112, 284, 180, "#b0662d", 4, head=11)
        + _arrow(436, 112, 436, 180, "#36506f", 4, head=11)
        + _text(360, 236, "Mezcla: T_eq = ?", anchor="middle", size=16, color="#146b70")
        + _text(360, 262, "Q cedido = Q absorbido", anchor="middle", size=15, color="#69549c")
        + _text(360, 330, "Agua: c = 1,0 cal/(g·°C) · calorímetro ideal", anchor="middle", size=13, color="#536d74", weight="400")
    )
    return _svg("Calorímetro con 200 gramos de agua a 80 grados y 100 gramos de agua a 20 grados", body)


def _calorimetro_aluminio():
    body = (
        '<path d="M170 135V290H550V135" fill="#eef6f5" stroke="#36506f" stroke-width="4"/>'
        + '<rect x="174" y="205" width="372" height="81" fill="#bfe2e7"/>'
        + '<line x1="176" y1="205" x2="544" y2="205" stroke="#146b70" stroke-width="2"/>'
        + '<rect x="250" y="68" width="100" height="50" rx="8" fill="#c9d3d6" stroke="#4d6268" stroke-width="3"/>'
        + _text(300, 99, "Al: 100 g · 100 °C", anchor="middle", size=13, color="#223e46")
        + _arrow(300, 122, 300, 196, "#b0662d", 4, head=11)
        + _text(360, 245, "Agua: 220 g · 20 °C", anchor="middle", size=15, color="#146b70")
        + _text(360, 272, "T_eq = ?", anchor="middle", size=16, color="#69549c")
        + _text(360, 335, "c_Al = 0,22 cal/(g·°C) · c_agua = 1,0 cal/(g·°C)", anchor="middle", size=13, color="#536d74", weight="400")
    )
    return _svg("Calorímetro con un bloque de aluminio de 100 gramos a 100 grados y 220 gramos de agua a 20 grados", body)


def _mas_grafica():
    x0, yc = 90, 160
    sx, sy = 520, 180  # 1 s -> 520 px; 1 m -> 180 px (amplitud 0,5 m -> 90 px)
    pts = []
    for i in range(401):
        t = i * 0.0025
        x = 0.5 * math.cos(4 * math.pi * t)
        px = x0 + t * sx
        py = yc - x * sy
        pts.append(f"{px:.1f},{py:.1f}")
    xt = lambda t: x0 + t * sx
    body = (
        ''.join(f'<line x1="{xt(t):.1f}" y1="62" x2="{xt(t):.1f}" y2="258" stroke="#e7eeed" stroke-width="1"/>' for t in (0, 0.25, 0.5, 0.75, 1.0))
        + '<line x1="70" y1="160" x2="660" y2="160" stroke="#9fb8b6" stroke-width="2"/>'
        + '<line x1="90" y1="45" x2="90" y2="275" stroke="#9fb8b6" stroke-width="2"/>'
        + f'<polyline points="{" ".join(pts)}" fill="none" stroke="#69549c" stroke-width="4"/>'
        + _text(660, 148, "t (s)", size=14, color="#36506f", anchor="end")
        + _text(48, 52, "x (m)", size=14, color="#36506f")
        + _text(78, 75, "0,5", size=13, color="#536d74", anchor="end", weight="400")
        + _text(78, 165, "0", size=13, color="#536d74", anchor="end", weight="400")
        + _text(78, 255, "−0,5", size=13, color="#536d74", anchor="end", weight="400")
        + ''.join(
            f'<line x1="{xt(t):.1f}" y1="160" x2="{xt(t):.1f}" y2="166" stroke="#536d74" stroke-width="2"/>'
            + _text(xt(t), 184, label, size=12, color="#536d74", anchor="middle", weight="400")
            for t, label in ((0, "0"), (0.25, "0,25"), (0.5, "0,5"), (0.75, "0,75"), (1.0, "1,0"))
        )
        + '<circle cx="90" cy="70" r="5" fill="#b0662d"/>'
        + '<circle cx="350" cy="70" r="5" fill="#b0662d"/>'
        + _text(100, 62, "A = 0,5 m", size=13, color="#b0662d")
        + f'<line x1="90" y1="285" x2="350" y2="285" stroke="#146b70" stroke-width="2"/>'
        + '<line x1="90" y1="279" x2="90" y2="291" stroke="#146b70" stroke-width="2"/>'
        + '<line x1="350" y1="279" x2="350" y2="291" stroke="#146b70" stroke-width="2"/>'
        + '<line x1="90" y1="160" x2="90" y2="285" stroke="#146b70" stroke-width="1.5" stroke-dasharray="4 4"/>'
        + '<line x1="350" y1="160" x2="350" y2="285" stroke="#146b70" stroke-width="1.5" stroke-dasharray="4 4"/>'
        + _text(220, 307, "T = 0,5 s", size=16, color="#146b70", anchor="middle")
        + _text(380, 42, "x(t) = 0,5·cos(4π·t)  (unidades del SI)", size=16, color="#69549c")
        + _text(360, 342, "Un ciclo completo dura T; la amplitud es A = 0,5 m", size=13, color="#536d74", anchor="middle", weight="400")
    )
    return _svg("Gráfica de x(t)=0,5 cos(4πt): amplitud 0,5 m y período 0,5 s marcados sobre los ejes", body)


def _espejo_concavo():
    # Escala uniforme: 1 cm = 6 px. V en (560, 180), C a 20 cm (120 px) a la izquierda.
    vx, axis_y, scale = 560, 180, 6
    cx = vx - 20 * scale
    f_x = vx - 10 * scale
    obj_x = vx - 15 * scale
    obj_top = axis_y - 6 * scale
    r = 20 * scale
    # Arco de circunferencia centrado en C que pasa por V; lado reflectante a la izquierda.
    ang = math.radians(30)
    top_x = cx + r * math.cos(ang)
    top_y = axis_y - r * math.sin(ang)
    bottom_y = axis_y + r * math.sin(ang)
    body = (
        f'<path d="M{top_x:.1f} {top_y:.1f} A{r:.0f} {r:.0f} 0 0 1 {top_x:.1f} {bottom_y:.1f}" fill="none" stroke="#36506f" stroke-width="6"/>'
        + f'<line x1="70" y1="{axis_y}" x2="690" y2="{axis_y}" stroke="#9fb8b6" stroke-width="2" stroke-dasharray="6 5"/>'
        + _text(684, axis_y - 12, "eje óptico", size=13, color="#536d74", anchor="end", weight="400")
        + f'<circle cx="{vx}" cy="{axis_y}" r="4" fill="#36506f"/>'
        + _text(vx + 12, axis_y + 22, "V", size=14, color="#36506f")
        + f'<circle cx="{f_x}" cy="{axis_y}" r="5" fill="#b0662d"/>'
        + _text(f_x, axis_y + 24, "F (f = 10 cm)", size=13, color="#b0662d", anchor="middle")
        + f'<circle cx="{cx}" cy="{axis_y}" r="5" fill="#69549c"/>'
        + _text(cx, axis_y + 24, "C (R = 20 cm)", size=13, color="#69549c", anchor="end")
        + f'<line x1="{obj_x}" y1="{axis_y}" x2="{obj_x}" y2="{obj_top}" stroke="#69549c" stroke-width="5"/>'
        + _arrow(obj_x, axis_y, obj_x, obj_top, "#69549c", 5, head=11)
        + _text(obj_x, obj_top - 14, "objeto: h₀ = 6 cm", size=14, color="#69549c", anchor="middle")
        + f'<line x1="{obj_x}" y1="292" x2="{vx}" y2="292" stroke="#69549c" stroke-width="2"/>'
        + f'<line x1="{obj_x}" y1="286" x2="{obj_x}" y2="298" stroke="#69549c" stroke-width="2"/>'
        + f'<line x1="{vx}" y1="286" x2="{vx}" y2="298" stroke="#69549c" stroke-width="2"/>'
        + _text((obj_x + vx) / 2, 282, "d₀ = 15 cm", size=14, color="#69549c", anchor="middle")
        + _text(360, 335, "Espejo cóncavo · escala 1 cm = 6 px", size=13, color="#536d74", anchor="middle", weight="400")
    )
    return _svg("Espejo cóncavo con vértice V sobre la curva, foco F y centro C del lado reflectante, objeto de 6 cm a 15 cm", body)


def _circuito_mixto():
    zig_h = lambda x1, x2, y: (
        f'<path d="M{x1} {y} ' + ' '.join(
            f'L{x1 + (x2 - x1) * (i + 0.5) / 7:.1f} {y + (14 if i % 2 == 0 else -14)}'
            for i in range(7)
        ) + f' L{x2} {y}" fill="none" stroke="#69549c" stroke-width="4" stroke-linejoin="round"/>'
    )
    body = (
        # Lazo principal y rama de la batería (intercalada, sin cortocircuitos)
        '<path d="M100 80H170M270 80H340V100" fill="none" stroke="#36506f" stroke-width="4"/>'
        '<path d="M100 80V168M100 208V320H620V150H560" fill="none" stroke="#36506f" stroke-width="4"/>'
        # Batería real: placas larga y corta con signos
        '<line x1="76" y1="168" x2="124" y2="168" stroke="#b0662d" stroke-width="5"/>'
        '<line x1="86" y1="188" x2="114" y2="188" stroke="#b0662d" stroke-width="5"/>'
        '<line x1="100" y1="168" x2="100" y2="188" stroke="#fff" stroke-width="0" />'
        '<line x1="100" y1="168" x2="100" y2="168" stroke="#36506f" stroke-width="4"/>'
        '<line x1="100" y1="188" x2="100" y2="188" stroke="#36506f" stroke-width="4"/>'
        '<line x1="100" y1="188" x2="100" y2="208" stroke="#36506f" stroke-width="4"/>'
        '<line x1="100" y1="188" x2="100" y2="208" stroke="#fff" stroke-width="0"/>'
        + _text(136, 172, "+", size=20, color="#b0662d")
        + _text(128, 196, "−", size=22, color="#36506f")
        + _text(62, 192, "V = 18 V", size=15, color="#b0662d", anchor="end")
        # R1 en serie
        + zig_h(170, 270, 80)
        + _text(220, 56, "R₁ = 4 Ω", size=15, color="#69549c", anchor="middle")
        # Bloque paralelo R2 || R3
        + '<line x1="340" y1="100" x2="340" y2="200" stroke="#36506f" stroke-width="4"/>'
        + '<line x1="560" y1="100" x2="560" y2="200" stroke="#36506f" stroke-width="4"/>'
        + '<line x1="340" y1="100" x2="400" y2="100" stroke="#36506f" stroke-width="4"/>'
        + zig_h(400, 500, 100)
        + '<line x1="500" y1="100" x2="560" y2="100" stroke="#36506f" stroke-width="4"/>'
        + '<line x1="340" y1="200" x2="400" y2="200" stroke="#36506f" stroke-width="4"/>'
        + zig_h(400, 500, 200)
        + '<line x1="500" y1="200" x2="560" y2="200" stroke="#36506f" stroke-width="4"/>'
        + '<line x1="560" y1="150" x2="620" y2="150" stroke="#36506f" stroke-width="4"/>'
        + _text(450, 78, "R₂ = 6 Ω", size=15, color="#69549c", anchor="middle")
        + _text(450, 236, "R₃ = 3 Ω", size=15, color="#69549c", anchor="middle")
        + ''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="#36506f"/>' for x, y in ((340, 100), (340, 200), (560, 100), (560, 200)))
        + _text(360, 355, "R₁ en serie con el paralelo R₂ ∥ R₃ · batería V = 18 V", size=13, color="#536d74", anchor="middle", weight="400")
    )
    return _svg("Circuito mixto: batería de 18 V en serie con R1 de 4 ohmios y el paralelo de R2 de 6 ohmios y R3 de 3 ohmios", body)


def _espira_iman():
    body = (
        '<ellipse cx="360" cy="260" rx="155" ry="46" fill="none" stroke="#b0662d" stroke-width="7"/>'
        + '<ellipse cx="360" cy="260" rx="155" ry="46" fill="none" stroke="#e7b58a" stroke-width="2" stroke-dasharray="8 7"/>'
        + '<rect x="322" y="42" width="76" height="42" rx="6" fill="#e4eceb" stroke="#36506f" stroke-width="3"/>'
        + _text(360, 71, "S", anchor="middle", size=22, color="#36506f")
        + '<rect x="322" y="84" width="76" height="52" rx="6" fill="#b13a48" stroke="#7e2430" stroke-width="3"/>'
        + _text(360, 119, "N", anchor="middle", size=24, color="#fff")
        + _arrow(450, 92, 450, 176, "#b13a48", 4, head=12)
        + _text(466, 146, "v", size=16, color="#b13a48")
        + _text(360, 190, "El polo N desciende hacia la espira", size=14, color="#b13a48", anchor="middle")
        + _text(360, 336, "Espira circular de cobre vista en perspectiva · sin flecha de corriente", size=13, color="#536d74", anchor="middle", weight="400")
    )
    return _svg("Imán de barra con el polo norte abajo descendiendo hacia una espira circular horizontal, sin indicar la corriente inducida", body)


def _plano_inclinado():
    body = (
        '<path d="M100 300L640 300L640 120Z" fill="#e3eeec" stroke="#36506f" stroke-width="4"/>'
        + '<path d="M160 300 A62 62 0 0 0 157 281" fill="none" stroke="#b0662d" stroke-width="3"/>'
        + _text(180, 292, "θ", size=17, color="#b0662d")
        + '<g transform="rotate(-18.4 330 212)"><rect x="295" y="187" width="70" height="50" rx="7" fill="#a995cc" stroke="#69549c" stroke-width="3"/></g>'
        + _arrow(330, 230, 330, 298, "#b13a48", 4)
        + _text(342, 292, "P = m·g", size=14, color="#b13a48")
        + _arrow(322, 190, 300, 145, "#146b70", 4)
        + _text(286, 136, "N", size=14, color="#146b70", anchor="end")
        + _text(640, 338, "Plano inclinado sin fricción", anchor="end", size=13, color="#536d74", weight="400")
    )
    return _svg("Bloque sobre plano inclinado con ángulo theta, peso vertical y normal perpendicular al plano", body)


FIGURAS = {
    "vector120": _vector120,
    "vectores-tatacoa": _vectores_tatacoa,
    "andamio": _andamio,
    "atwood": _atwood,
    "prensa": _prensa,
    "boyle": _boyle,
    "calorimetro": _calorimetro,
    "calorimetro-aluminio": _calorimetro_aluminio,
    "mas-grafica": _mas_grafica,
    "espejo-concavo": _espejo_concavo,
    "circuito-mixto": _circuito_mixto,
    "espira-iman": _espira_iman,
    "plano-inclinado": _plano_inclinado,
}
