"""Portadas ilustradas de las lecciones de Física.

Cada familia de temas tiene una lámina científica propia (sin órbitas
decorativas ni degradados repetidos). Las ilustraciones son SVG en línea,
sin ids ni marcadores, para que se puedan insertar en cualquier página sin
duplicar identificadores y se vean nítidas en celular.
"""
import html

_e = html.escape

# Etiqueta visible de la familia y resumen corto para las tarjetas del índice.
FAMILIAS = {
    'cotidiana': 'Física cotidiana',
    'medicion': 'Medición',
    'vectores': 'Vectores',
    'movimiento': 'Movimiento y gráficas',
    'fuerzas': 'Fuerzas y equilibrio',
    'energia': 'Trabajo y energía',
    'orbita': 'Impulso y gravitación',
    'fluidos': 'Fluidos y presión',
    'calor': 'Calor y termodinámica',
    'oscilaciones': 'Oscilaciones',
    'ondas': 'Ondas y sonido',
    'luz': 'Luz y óptica',
    'electricidad': 'Electricidad y circuitos',
    'magnetismo': 'Magnetismo e inducción',
    'moderna': 'Física moderna',
    'proyecto': 'Proyecto de investigación',
    'fenomenos': 'Ondas, luz y circuitos',
}

_POR_TEMA = {
    'la-fisica-en-la-vida-cotidiana': 'cotidiana',
    'medir-longitud-masa-y-tiempo': 'medicion',
    'materia-volumen-y-densidad': 'medicion',
    'introduccion-a-la-fisica': 'medicion',
    'magnitudes-unidades-y-vectores': 'vectores',
    'describir-el-movimiento': 'movimiento',
    'cinematica': 'movimiento',
    'fuerzas-y-energia-primeros-pasos': 'energia',
    'dinamica-y-equilibrio': 'fuerzas',
    'trabajo-y-energia': 'energia',
    'impulso-y-gravitacion': 'orbita',
    'hidrostatica': 'fluidos',
    'hidrodinamica': 'fluidos',
    'ecuacion-de-bernoulli': 'fluidos',
    'temperatura-y-calor': 'calor',
    'calorimetria-y-cambios-de-fase': 'calor',
    'termodinamica': 'calor',
    'proyecto-calor-y-energia': 'proyecto',
    'luz-sonido-y-circuitos-primeros-pasos': 'fenomenos',
    'fluidos-en-la-vida-diaria': 'cotidiana',
    'calor-y-cambios-de-estado': 'calor',
    'laboratorio-de-movimiento-y-fuerzas': 'movimiento',
    'movimiento-armonico-simple': 'oscilaciones',
    'ondas-y-sonido': 'ondas',
    'sismica-y-ondas-sismicas': 'ondas',
    'naturaleza-de-la-luz': 'luz',
    'refraccion-e-instrumentos-opticos': 'luz',
    'electrostatica': 'electricidad',
    'electrodinamica': 'electricidad',
    'magnetismo': 'magnetismo',
    'electromagnetismo': 'magnetismo',
    'materia-y-fisica-moderna': 'moderna',
    'proyecto-ondas-y-campos': 'proyecto',
}

_PALETA = {
    'cotidiana': '#ffc15e',
    'medicion': '#67d5ff',
    'vectores': '#ff9f7a',
    'movimiento': '#ffb84d',
    'fuerzas': '#ff8c7f',
    'energia': '#ffce6b',
    'orbita': '#86b4ff',
    'fluidos': '#6ec3ff',
    'calor': '#ff9a6c',
    'oscilaciones': '#c3a6ff',
    'ondas': '#6fe6cb',
    'luz': '#d99bff',
    'electricidad': '#ffd166',
    'magnetismo': '#ff8fb0',
    'moderna': '#8fe3c4',
    'proyecto': '#7de8c2',
    'fenomenos': '#6fe6e0',
}

# Resumen corto para las tarjetas del índice cuando el catálogo no trae objetivo.
RESUMENES = {
    'la-fisica-en-la-vida-cotidiana': 'Reconoce fenómenos físicos en situaciones cotidianas y formula preguntas observables.',
    'medir-longitud-masa-y-tiempo': 'Expresa medidas de longitud, masa y tiempo con número y unidad.',
    'materia-volumen-y-densidad': 'Compara materiales a partir de la masa y el volumen.',
    'describir-el-movimiento': 'Distingue posición, distancia, desplazamiento y rapidez.',
    'fuerzas-y-energia-primeros-pasos': 'Identifica interacciones y transformaciones de energía.',
    'luz-sonido-y-circuitos-primeros-pasos': 'Explora electricidad estática, circuitos sencillos, luz y sonido sin fórmulas.',
    'fluidos-en-la-vida-diaria': 'Observa presión, flotación, viscosidad y tensión superficial en líquidos y gases.',
    'calor-y-cambios-de-estado': 'Distingue temperatura y calor, y reconoce transferencia y cambios de estado.',
    'laboratorio-de-movimiento-y-fuerzas': 'Observa movimiento, fuerzas y energía como preparación para Física de 10.º.',
    'introduccion-a-la-fisica': 'Distingue medición, modelo y error con ejemplos del entorno.',
    'magnitudes-unidades-y-vectores': 'Convierte unidades al SI y opera con vectores y componentes.',
    'cinematica': 'Relaciona posición, velocidad y aceleración con gráficas y ecuaciones.',
    'dinamica-y-equilibrio': 'Aplica las leyes de Newton y analiza equilibrio y rozamiento.',
    'trabajo-y-energia': 'Calcula trabajo, potencia y conservación de la energía mecánica.',
    'impulso-y-gravitacion': 'Estudia cantidad de movimiento, colisiones y gravitación.',
    'hidrostatica': 'Explica presión, profundidad, principio de Pascal y empuje.',
    'hidrodinamica': 'Relaciona caudal, área y rapidez en fluidos ideales.',
    'ecuacion-de-bernoulli': 'Aplica conservación de energía en fluidos en movimiento.',
    'temperatura-y-calor': 'Diferencia temperatura, calor y formas de transferencia.',
    'calorimetria-y-cambios-de-fase': 'Resuelve balances térmicos y cambios de estado con calor latente.',
    'termodinamica': 'Interpreta procesos con trabajo, calor y energía interna.',
    'proyecto-calor-y-energia': 'Diseña una investigación sobre aislamiento y transferencia de calor.',
    'movimiento-armonico-simple': 'Modela oscilaciones con período, amplitud y energía.',
    'ondas-y-sonido': 'Relaciona frecuencia, longitud de onda y rapidez del sonido.',
    'sismica-y-ondas-sismicas': 'Usa ondas P y S para interpretar sismos y el interior terrestre.',
    'naturaleza-de-la-luz': 'Explica reflexión, propagación y formación de imágenes.',
    'refraccion-e-instrumentos-opticos': 'Analiza refracción, lentes y dispositivos ópticos.',
    'electrostatica': 'Calcula fuerzas y campos con cargas eléctricas.',
    'electrodinamica': 'Resuelve circuitos con corriente, voltaje, resistencia y potencia.',
    'magnetismo': 'Interpreta campos y fuerzas magnéticas.',
    'electromagnetismo': 'Relaciona cambios de flujo magnético e inducción.',
    'materia-y-fisica-moderna': 'Compara modelos atómicos y explica la semivida.',
    'proyecto-ondas-y-campos': 'Planea una investigación sobre ondas, luz o campos.',
}


def familia_de(slug):
    return _POR_TEMA.get(slug, 'cotidiana')


def resumen_de(slug):
    return RESUMENES.get(slug, '')


def _t(x, y, valor, size=13, fill='#dbe7f7', anchor='start', weight='600', spacing='0'):
    extra = f' letter-spacing="{spacing}"' if spacing else ''
    return (
        f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{extra}>{_e(valor)}</text>'
    )


def _arrow(x1, y1, x2, y2, color='#7fe3d4', width=3, head=11, dash=''):
    dx, dy = x2 - x1, y2 - y1
    largo = (dx * dx + dy * dy) ** 0.5 or 1
    ux, uy = dx / largo, dy / largo
    bx, by = x2 - ux * head * 0.85, y2 - uy * head * 0.85
    px, py = -uy, ux
    h = head * 0.42
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ''
    return (
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{color}" '
        f'stroke-width="{width}" stroke-linecap="round"{dash_attr}/>'
        f'<polygon points="{x2:.1f},{y2:.1f} {bx + px * h:.1f},{by + py * h:.1f} '
        f'{bx - px * h:.1f},{by - py * h:.1f}" fill="{color}"/>'
    )


def _placa(cuerpo, aria, fondo='#0b1526'):
    rejilla = ''.join(
        f'<line x1="{x}" y1="16" x2="{x}" y2="344" stroke="#9ec8ff" stroke-opacity=".055" stroke-width="1"/>'
        for x in range(40, 470, 40)
    ) + ''.join(
        f'<line x1="16" y1="{y}" x2="464" y2="{y}" stroke="#9ec8ff" stroke-opacity=".055" stroke-width="1"/>'
        for y in range(40, 360, 40)
    )
    return (
        f'<svg class="ph-cover-svg" viewBox="0 0 480 360" role="img" aria-label="{_e(aria)}" '
        'xmlns="http://www.w3.org/2000/svg">'
        f'<rect x="1" y="1" width="478" height="358" rx="22" fill="{fondo}"/>'
        f'{rejilla}'
        f'<rect x="1" y="1" width="478" height="358" rx="22" fill="none" stroke="#9ec8ff" stroke-opacity=".28" stroke-width="1.5"/>'
        f'{cuerpo}</svg>'
    )


def _cotidiana():
    c = '#ffc15e'; m = '#6ee7c8'; s = '#74c8ff'; p = '#ff9b8f'
    cuerpo = (
        # panel 1: pelota en rampa
        f'<rect x="34" y="58" width="196" height="124" rx="14" fill="#101e34" stroke="{c}" stroke-opacity=".45"/>'
        + f'<path d="M52 160 L196 104" stroke="{s}" stroke-width="4" stroke-linecap="round"/>'
        + f'<circle cx="186" cy="94" r="12" fill="{c}"/>'
        + _arrow(138, 132, 172, 108, m, 3, 9)
        + _t(48, 80, 'MOVIMIENTO', 10, c, weight='800', spacing='1.4')
        + _t(48, 172, 'rampa, rueda, caída', 11, '#a9bfd8')
        # panel 2: bombilla
        + f'<rect x="250" y="58" width="196" height="124" rx="14" fill="#101e34" stroke="{c}" stroke-opacity=".45"/>'
        + f'<circle cx="348" cy="116" r="24" fill="#ffd166" fill-opacity=".18" stroke="#ffd166" stroke-width="3"/>'
        + f'<path d="M340 140 H356 M341 148 H355" stroke="#ffd166" stroke-width="3" stroke-linecap="round"/>'
        + f'<path d="M340 122 L348 112 L356 122" fill="none" stroke="#ffd166" stroke-width="3"/>'
        + ''.join(
            f'<line x1="{348 + 32 * dx:.0f}" y1="{116 + 32 * dy:.0f}" x2="{348 + 42 * dx:.0f}" y2="{116 + 42 * dy:.0f}" stroke="#ffd166" stroke-width="2.5" stroke-linecap="round"/>'
            for dx, dy in ((-1, 0), (1, 0), (-.7, -.7), (.7, -.7), (-.7, .7), (.7, .7))
        )
        + _t(264, 80, 'LUZ', 10, c, weight='800', spacing='1.4')
        + _t(264, 172, 'bombilla, sombras, sol', 11, '#a9bfd8')
        # panel 3: ondas de sonido
        + f'<rect x="34" y="198" width="196" height="124" rx="14" fill="#101e34" stroke="{c}" stroke-opacity=".45"/>'
        + f'<path d="M64 246 L48 260 L48 276 L64 290 Z" fill="{s}" fill-opacity=".35" stroke="{s}" stroke-width="3"/>'
        + ''.join(
            f'<path d="M{80 + i * 22} {232 + i * 5} Q{94 + i * 22} 268 {80 + i * 22} {304 - i * 5}" fill="none" stroke="{m}" stroke-opacity="{.95 - i * .18}" stroke-width="3"/>'
            for i in range(3)
        )
        + _t(48, 220, 'SONIDO', 10, c, weight='800', spacing='1.4')
        + _t(164, 288, 'onda y vibración', 11, '#a9bfd8')
        # panel 4: circuito sencillo
        + f'<rect x="250" y="198" width="196" height="124" rx="14" fill="#101e34" stroke="{c}" stroke-opacity=".45"/>'
        + f'<path d="M288 250 H404 V296 H288 Z" fill="none" stroke="{s}" stroke-width="3" stroke-linejoin="round"/>'
        + f'<line x1="330" y1="296" x2="330" y2="284" stroke="{s}" stroke-width="3"/><line x1="346" y1="296" x2="346" y2="278" stroke="{c}" stroke-width="3"/>'
        + f'<circle cx="404" cy="274" r="13" fill="#ffd166" fill-opacity=".2" stroke="#ffd166" stroke-width="3"/>'
        + _t(264, 220, 'ELECTRICIDAD', 10, c, weight='800', spacing='1.4')
        + _t(288, 312, 'pilas, cables, interruptores', 11, '#a9bfd8')
    )
    return _placa(cuerpo, 'Cuatro escenas cotidianas: una pelota en una rampa, una bombilla, un altavoz y un circuito sencillo')


def _medicion():
    c = '#67d5ff'; a = '#ffd166'; m = '#7fe3c4'
    marcas = ''.join(
        f'<line x1="{52 + i * 16}" y1="286" x2="{52 + i * 16}" y2="{270 if i % 5 else 258}" stroke="#213956" stroke-width="2"/>'
        for i in range(24)
    )
    nums = ''.join(_t(52 + i * 80, 306, str(i), 11, '#213956', 'middle', '700') for i in range(6))
    cuerpo = (
        f'<rect x="44" y="258" width="392" height="42" rx="8" fill="#e8f4ff" stroke="{c}" stroke-width="2"/>'
        + marcas + nums
        + _t(44, 246, 'cm', 11, '#9fb8d4', 'start', '700')
        # bloque medido
        + f'<rect x="132" y="182" width="82" height="76" rx="8" fill="{c}" fill-opacity=".22" stroke="{c}" stroke-width="3"/>'
        + _t(173, 228, '2,0', 24, '#eaf6ff', 'middle', '800')
        + f'<line x1="132" y1="168" x2="214" y2="168" stroke="{a}" stroke-width="2.5"/>'
        + f'<line x1="132" y1="160" x2="132" y2="176" stroke="{a}" stroke-width="2.5"/><line x1="214" y1="160" x2="214" y2="176" stroke="{a}" stroke-width="2.5"/>'
        + _t(173, 154, 'longitud', 11, a, 'middle')
        # cronómetro
        + f'<circle cx="366" cy="146" r="42" fill="#101e34" stroke="{a}" stroke-width="4"/>'
        + f'<path d="M366 146 L366 118 M366 146 L388 158" stroke="{a}" stroke-width="4" stroke-linecap="round"/>'
        + f'<circle cx="366" cy="146" r="4" fill="{a}"/>'
        + f'<line x1="352" y1="98" x2="380" y2="98" stroke="{a}" stroke-width="5" stroke-linecap="round"/>'
        + _t(366, 214, 'tiempo', 11, '#9fb8d4', 'middle')
        # balanza / masa
        + f'<path d="M72 96 H168 M120 96 V116 M96 116 H144" stroke="{m}" stroke-width="3" stroke-linecap="round"/>'
        + f'<path d="M96 116 Q120 140 144 116 Z" fill="{m}" fill-opacity=".28" stroke="{m}" stroke-width="2.5"/>'
        + _t(120, 152, 'masa', 11, '#9fb8d4', 'middle')
        + _t(240, 62, 'medir es comparar con un patrón', 15, '#dbe7f7', 'middle', '700')
    )
    return _placa(cuerpo, 'Regla graduada en centímetros, bloque de 2,0 cm, cronómetro y balanza para recordar masa')


def _vectores():
    c = '#ff9f7a'; m = '#7de8c2'; a = '#ffd166'; s = '#79c8ff'
    ox, oy = 108, 292
    ex, ey = 344, 104
    cuerpo = (
        # cuadrícula
        ''.join(f'<line x1="{60 + i * 38}" y1="54" x2="{60 + i * 38}" y2="312" stroke="{s}" stroke-opacity=".08"/>' for i in range(11))
        + ''.join(f'<line x1="60" y1="{54 + i * 38}" x2="452" y2="{54 + i * 38}" stroke="{s}" stroke-opacity=".08"/>' for i in range(8))
        + _arrow(ox, oy, 446, oy, '#9fb8d4', 2, 10)
        + _arrow(ox, oy, ox, 56, '#9fb8d4', 2, 10)
        + _t(450, oy + 4, 'x', 14, '#9fb8d4', 'end', '700')
        + _t(ox - 6, 62, 'y', 14, '#9fb8d4', 'end', '700')
        + f'<line x1="{ox}" y1="{ey}" x2="{ex}" y2="{ey}" stroke="{m}" stroke-width="2.5" stroke-dasharray="7 6"/>'
        + f'<line x1="{ex}" y1="{oy}" x2="{ex}" y2="{ey}" stroke="{s}" stroke-width="2.5" stroke-dasharray="7 6"/>'
        + _arrow(ox, oy, ex, ey, c, 5, 15)
        + f'<path d="M152 292 A44 44 0 0 0 143 267" fill="none" stroke="{a}" stroke-width="3"/>'
        + _t(160, 274, 'θ', 16, a, 'middle', '800')
        + _t(224, 232, 'F', 17, c, 'middle', '800')
        + _t((ox + ex) / 2, oy + 28, 'Fx = F·cos θ', 13, m, 'middle', '700')
        + _t(ox - 14, (oy + ey) / 2, 'Fy', 13, s, 'middle', '700')
        + _t(ox, oy + 26, 'O', 12, '#9fb8d4', 'middle')
        + _t(444, 328, 'componentes rectangulares', 11, '#9fb8d4', 'end')
    )
    return _placa(cuerpo, 'Plano cartesiano con un vector F, su ángulo y sus componentes Fx y Fy')


def _movimiento():
    c = '#ffb84d'; m = '#72e3c5'; s = '#79c8ff'; p = '#ff8fb1'
    # curva x(t) creciente
    pts = []
    for i in range(21):
        t = i / 20
        x = 88 + 350 * t
        y = 292 - 200 * (0.35 * t + 0.65 * t * t)
        pts.append(f'{x:.1f},{y:.1f}')
    cuerpo = (
        ''.join(f'<line x1="{88 + i * 70}" y1="74" x2="{88 + i * 70}" y2="300" stroke="{s}" stroke-opacity=".08"/>' for i in range(6))
        + ''.join(f'<line x1="70" y1="{92 + i * 44}" x2="452" y2="{92 + i * 44}" stroke="{s}" stroke-opacity=".08"/>' for i in range(5))
        + _arrow(70, 300, 458, 300, '#9fb8d4', 2, 10)
        + _arrow(88, 304, 88, 66, '#9fb8d4', 2, 10)
        + _t(456, 322, 't (s)', 12, '#9fb8d4', 'end')
        + _t(96, 70, 'x (m)', 12, '#9fb8d4')
        + f'<polyline points="{" ".join(pts)}" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round"/>'
        # partícula en movimiento sobre una pista superior
        + f'<line x1="96" y1="86" x2="432" y2="86" stroke="{m}" stroke-opacity=".35" stroke-width="2" stroke-dasharray="6 7"/>'
        + ''.join(f'<circle cx="{120 + i * 74}" cy="86" r="{7 - i * 1}" fill="{m}" fill-opacity="{.95 - i * .14}"/>' for i in range(5))
        + _arrow(268, 86, 308, 86, m, 3, 9)
        + _t(288, 112, 'v', 12, m, 'middle', '800')
        # triángulo de pendiente entre t=0,55 y t=0,85
        + f'<line x1="258" y1="222" x2="308" y2="222" stroke="{s}" stroke-width="3"/>'
        + f'<line x1="308" y1="222" x2="308" y2="192" stroke="{p}" stroke-width="3"/>'
        + _t(280, 242, 'Δt', 12, s, 'middle')
        + _t(320, 206, 'Δx', 12, p)
        + f'<line x1="258" y1="222" x2="258" y2="154" stroke="{s}" stroke-width="1.5" stroke-dasharray="4 5" opacity=".5"/>'
        + f'<line x1="308" y1="222" x2="308" y2="126" stroke="{p}" stroke-width="1.5" stroke-dasharray="4 5" opacity=".5"/>'
        + _t(300, 338, 'la pendiente de x–t es la velocidad', 11, '#9fb8d4', 'middle')
    )
    return _placa(cuerpo, 'Gráfica de posición contra tiempo con una curva creciente, partícula y triángulo de pendiente')


def _fuerzas():
    a = '#ff8c7f'; s = '#70c9ff'; y = '#ffd166'; m = '#72e3c5'
    cuerpo = (
        f'<line x1="42" y1="262" x2="438" y2="262" stroke="#9fb8d4" stroke-width="3" stroke-linecap="round"/>'
        + ''.join(f'<line x1="{60 + i * 28}" y1="262" x2="{44 + i * 28}" y2="274" stroke="#9fb8d4" stroke-opacity=".35" stroke-width="2"/>' for i in range(10))
        + f'<rect x="172" y="190" width="112" height="72" rx="10" fill="{s}" fill-opacity=".22" stroke="{s}" stroke-width="3"/>'
        + _t(228, 234, 'm', 24, '#eaf6ff', 'middle', '800')
        + _arrow(228, 190, 228, 100, m, 4, 14)
        + _t(242, 112, 'N', 15, m, 'start', '800')
        + _arrow(228, 262, 228, 332, a, 4, 14)
        + _t(242, 324, 'P = m·g', 13, a, 'start', '700')
        + _arrow(284, 226, 402, 226, y, 4, 14)
        + _t(344, 212, 'F aplicada', 13, y, 'middle', '700')
        + _arrow(172, 226, 78, 226, '#b79bff', 4, 14)
        + _t(124, 212, 'f rozamiento', 12, '#b79bff', 'middle', '700')
        + _t(34, 56, 'ΣF = m·a', 17, '#eaf6ff', 'start', '800')
        + _t(444, 348, 'diagrama de cuerpo libre', 11, '#9fb8d4', 'end')
    )
    return _placa(cuerpo, 'Bloque sobre una superficie con cuatro fuerzas: normal, peso, fuerza aplicada y rozamiento')


def _energia():
    c = '#ffce6b'; m = '#7de8c2'; a = '#ff9a6c'; s = '#7cc8ff'
    cuerpo = (
        f'<path d="M52 292 L52 292 L188 116 L314 292 Z" fill="{s}" fill-opacity=".12" stroke="{s}" stroke-width="3" stroke-linejoin="round"/>'
        + f'<line x1="52" y1="292" x2="430" y2="292" stroke="#9fb8d4" stroke-width="2.5"/>'
        + f'<line x1="188" y1="116" x2="188" y2="292" stroke="{c}" stroke-width="2" stroke-dasharray="6 5"/>'
        + _arrow(174, 292, 174, 208, c, 2, 9)
        + _t(160, 216, 'h', 14, c, 'end', '800')
        + f'<circle cx="188" cy="108" r="14" fill="{c}" stroke="#8a5a10" stroke-width="2"/>'
        + f'<path d="M208 120 Q262 190 296 272" fill="none" stroke="{m}" stroke-width="2.5" stroke-dasharray="6 6"/>'
        + f'<circle cx="304" cy="284" r="12" fill="{m}" stroke="#176b58" stroke-width="2"/>'
        + _arrow(322, 284, 372, 284, m, 3, 10)
        + _t(348, 304, 'v', 13, m, 'middle', '800')
        # barras de energía
        + f'<rect x="356" y="92" width="22" height="128" rx="5" fill="{c}" fill-opacity=".85"/>'
        + f'<rect x="390" y="168" width="22" height="52" rx="5" fill="{m}" fill-opacity=".85"/>'
        + f'<rect x="424" y="198" width="22" height="22" rx="5" fill="{a}" fill-opacity=".85"/>'
        + _t(367, 82, 'Ep', 11, c, 'middle', '700')
        + _t(401, 158, 'Ec', 11, m, 'middle', '700')
        + _t(435, 188, 'calor', 10, a, 'middle', '700')
        + _t(372, 252, 'la energía se transforma', 11, '#9fb8d4', 'middle')
    )
    return _placa(cuerpo, 'Rampa con una esfera arriba, trayectoria y barras de energía potencial, cinética y disipada')


def _orbita():
    c = '#86b4ff'; m = '#7de8c2'; a = '#ffce6b'; p = '#ff8c7f'
    cuerpo = (
        f'<circle cx="168" cy="190" r="44" fill="{c}" fill-opacity=".28" stroke="{c}" stroke-width="3"/>'
        + f'<path d="M132 170 Q168 150 204 170 M132 204 Q168 224 204 204" fill="none" stroke="{c}" stroke-opacity=".55" stroke-width="2.5"/>'
        + f'<circle cx="168" cy="190" r="14" fill="{m}" fill-opacity=".5" stroke="{m}" stroke-width="2"/>'
        + f'<ellipse cx="250" cy="190" rx="178" ry="104" fill="none" stroke="{a}" stroke-opacity=".7" stroke-width="2.5" stroke-dasharray="8 7"/>'
        + f'<circle cx="380" cy="122" r="11" fill="#eaf6ff" stroke="{m}" stroke-width="3"/>'
        + _arrow(390, 116, 438, 94, m, 3, 11)
        + _t(438, 84, 'v', 13, m, 'middle', '800')
        + _arrow(371, 131, 316, 160, p, 3, 11)
        + _t(330, 178, 'Fg', 13, p, 'middle', '800')
        + _t(250, 48, 'F = G · m₁m₂ / r²', 15, '#eaf6ff', 'middle', '800')
        + _t(250, 338, 'también cuenta el momento: p = m·v', 11, '#9fb8d4', 'middle')
    )
    return _placa(cuerpo, 'Satélite en órbita alrededor de un planeta con flechas de velocidad tangencial y fuerza gravitatoria')


def _fluidos():
    c = '#6ec3ff'; m = '#6ee7d0'; a = '#ffcf75'; s = '#9fb8d4'
    cuerpo = (
        # tanque con líquido y presiones
        f'<path d="M58 86 H196 V310 H58 Z" fill="#101e34" stroke="{c}" stroke-width="4" stroke-linejoin="round"/>'
        + f'<rect x="61" y="142" width="132" height="165" fill="{c}" fill-opacity=".26"/>'
        + f'<line x1="60" y1="142" x2="194" y2="142" stroke="{m}" stroke-width="3"/>'
        + ''.join(
            _arrow(196, y, 196 + 28 + (y - 142) * .32, y, m, 3, 10)
            for y in (178, 222, 266)
        )
        + _t(130, 338, 'p = p₀ + ρgh', 13, '#eaf6ff', 'middle', '700')
        # tubo de Venturi
        + f'<path d="M248 132 H294 C320 132 334 158 354 158 H458 V224 H354 C334 224 320 250 294 250 H248 Z" fill="{c}" fill-opacity=".12" stroke="{c}" stroke-width="3.5" stroke-linejoin="round"/>'
        + ''.join(
            f'<path d="M256 {y} H452" stroke="{a}" stroke-opacity=".8" stroke-width="2" stroke-dasharray="12 8"/>'
            for y in (172, 190, 208)
        )
        + _arrow(300, 268, 352, 268, m, 3, 11)
        + _arrow(394, 268, 456, 268, m, 3, 11)
        + _t(278, 112, 'A₁', 13, '#eaf6ff', 'middle', '700')
        + _t(366, 232, 'A₂ menor', 11, a, 'middle', '700')
        + _t(410, 296, 'v₂ mayor · p₂ menor', 11, a, 'middle')
        + _t(250, 62, 'A₁v₁ = A₂v₂', 16, '#eaf6ff', 'middle', '800')
    )
    return _placa(cuerpo, 'Tanque con flechas de presión que crecen con la profundidad y tubo de Venturi con líneas de flujo')


def _calor():
    c = '#ff9a6c'; a = '#ffce6b'; s = '#7cc8ff'; m = '#7de8c2'
    marcas = ''.join(f'<line x1="66" y1="{y}" x2="{78 if i % 2 else 84}" y2="{y}" stroke="{s}" stroke-width="2"/>' for i, y in enumerate(range(96, 286, 19)))
    cuerpo = (
        # termómetro
        f'<rect x="40" y="70" width="26" height="218" rx="13" fill="#101e34" stroke="{s}" stroke-width="3"/>'
        + marcas
        + f'<rect x="47" y="142" width="12" height="152" rx="6" fill="{c}"/>'
        + f'<circle cx="53" cy="298" r="20" fill="{c}" stroke="#7a2d18" stroke-width="2"/>'
        + _t(28, 96, '°C', 11, s, 'end', '700')
        # curva de calentamiento
        + _arrow(168, 302, 456, 302, s, 2, 10)
        + _arrow(180, 304, 180, 78, s, 2, 10)
        + _t(450, 324, 'Q', 13, s, 'end', '700')
        + _t(188, 88, 'T', 13, s, '700')
        + f'<polyline points="184,282 234,212 296,212 372,132 442,98" fill="none" stroke="{a}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>'
        + f'<line x1="234" y1="212" x2="296" y2="212" stroke="{c}" stroke-width="8" stroke-linecap="round"/>'
        + _t(265, 240, 'meseta: cambio de fase', 11, c, 'middle', '700')
        + _t(272, 176, 'calor sensible', 11, a, 'middle', '700')
        + ''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="{m}" fill-opacity=".75"/>' for x, y in ((206, 122), (232, 96), (252, 132), (334, 84), (356, 108)))
        + _t(300, 60, 'temperatura y energía térmica', 13, '#eaf6ff', 'middle', '700')
    )
    return _placa(cuerpo, 'Termómetro con columna alta y curva de calentamiento con una meseta de cambio de fase')


def _oscilaciones():
    c = '#c3a6ff'; m = '#7de8c2'; a = '#ffd166'
    # resorte
    eslabones = []
    x, y = 116, 92
    eslabones.append(f'M{x} {y}')
    for i in range(7):
        y += 14
        x = 88 if i % 2 == 0 else 144
        eslabones.append(f'L{x} {y}')
    y += 14
    eslabones.append(f'L116 {y}')
    resorte = ' '.join(eslabones)
    pts = []
    import math
    for i in range(81):
        t = i / 80
        px = 214 + 236 * t
        py = 196 - 62 * math.sin(4 * math.pi * t)
        pts.append(f'{px:.1f},{py:.1f}')
    cuerpo = (
        f'<rect x="74" y="76" width="84" height="10" rx="4" fill="{m}" fill-opacity=".5" stroke="{m}" stroke-width="2"/>'
        + f'<path d="{resorte}" fill="none" stroke="{c}" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>'
        + f'<rect x="82" y="{y}" width="68" height="52" rx="9" fill="{c}" fill-opacity=".28" stroke="{c}" stroke-width="3"/>'
        + _t(116, y + 34, 'm', 18, '#eaf6ff', 'middle', '800')
        + f'<line x1="56" y1="{y + 26}" x2="176" y2="{y + 26}" stroke="{a}" stroke-opacity=".65" stroke-width="2" stroke-dasharray="6 5"/>'
        + _arrow(190, y, 190, y + 52, a, 2, 9)
        + _t(202, y + 34, 'A', 13, a, 'start', '700')
        # curva x(t)
        + _arrow(206, 292, 458, 292, '#9fb8d4', 2, 10)
        + _arrow(214, 286, 214, 84, '#9fb8d4', 2, 10)
        + f'<line x1="214" y1="196" x2="452" y2="196" stroke="#9fb8d4" stroke-opacity=".4" stroke-width="2" stroke-dasharray="5 5"/>'
        + f'<polyline points="{" ".join(pts)}" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round"/>'
        + _t(444, 314, 't', 12, '#9fb8d4', 'end')
        + _t(224, 94, 'x(t)', 12, '#9fb8d4', '700')
        + _arrow(268, 250, 327, 250, m, 2, 8)
        + _arrow(327, 250, 268, 250, m, 2, 8)
        + _t(298, 270, 'T', 13, m, 'middle', '800')
        + _t(340, 348, 'x = A cos(ωt + φ)', 12, '#eaf6ff', 'middle', '700')
    )
    return _placa(cuerpo, 'Masa suspendida de un resorte y curva senoidal de oscilación con período y amplitud')


def _ondas():
    c = '#6fe6cb'; s = '#72c6ff'; v = '#b79bff'; a = '#ffcf6e'
    import math
    pts = []
    for i in range(101):
        x = 42 + 398 * i / 100
        y = 170 - 54 * math.sin(2 * math.pi * 2.5 * i / 100)
        pts.append(f'{x:.1f},{y:.1f}')
    barras = ''.join(
        f'<rect x="{42 + i * 10}" y="276" width="{6 if i % 4 in (0, 3) else 4}" height="34" rx="2" fill="{s}" fill-opacity="{.85 if i % 4 in (0, 3) else .35}"/>'
        for i in range(40)
    )
    cuerpo = (
        f'<line x1="32" y1="170" x2="458" y2="170" stroke="#9fb8d4" stroke-opacity=".4" stroke-width="2" stroke-dasharray="5 6"/>'
        + f'<polyline points="{" ".join(pts)}" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round"/>'
        + _arrow(84, 58, 140, 58, c, 3, 11)
        + _t(150, 62, 'v', 13, c, 'start', '800')
        # longitud de onda entre crestas x≈63 y x≈143
        + f'<line x1="62" y1="98" x2="142" y2="98" stroke="{a}" stroke-width="3"/>'
        + f'<line x1="62" y1="90" x2="62" y2="106" stroke="{a}" stroke-width="3"/><line x1="142" y1="90" x2="142" y2="106" stroke="{a}" stroke-width="3"/>'
        + _t(102, 86, 'λ', 14, a, 'middle', '800')
        + f'<line x1="62" y1="116" x2="62" y2="170" stroke="{a}" stroke-width="1.5" stroke-dasharray="4 4" opacity=".6"/>'
        + _arrow(220, 170, 220, 226, v, 2.5, 9)
        + _t(232, 214, 'A', 13, v, 'start', '700')
        + f'<rect x="42" y="276" width="398" height="34" rx="8" fill="none" stroke="{s}" stroke-opacity=".35"/>'
        + barras
        + _t(240, 338, 'onda transversal y compresiones del sonido', 11, '#9fb8d4', 'middle')
    )
    return _placa(cuerpo, 'Onda transversal con longitud de onda y amplitud señaladas, y banda de compresiones y rarefacciones')


def _luz():
    colores = ['#ff6b6b', '#ffa94d', '#ffe066', '#69db7c', '#4dd4ff', '#b197fc']
    rayos = ''.join(
        f'<line x1="296" y1="196" x2="454" y2="{120 + i * 24}" stroke="{col}" stroke-width="4" stroke-linecap="round"/>'
        for i, col in enumerate(colores)
    )
    cuerpo = (
        f'<line x1="34" y1="188" x2="198" y2="188" stroke="#f2f8ff" stroke-width="5" stroke-linecap="round"/>'
        + _t(34, 170, 'luz blanca', 11, '#9fb8d4')
        + f'<path d="M246 92 L324 262 L168 262 Z" fill="#e8f4ff" fill-opacity=".14" stroke="#e8f4ff" stroke-opacity=".85" stroke-width="4" stroke-linejoin="round"/>'
        + f'<line x1="198" y1="188" x2="250" y2="188" stroke="#f2f8ff" stroke-width="4"/>'
        + f'<line x1="250" y1="188" x2="290" y2="196" stroke="#f2f8ff" stroke-width="4"/>'
        + rayos
        + f'<line x1="246" y1="92" x2="246" y2="262" stroke="#b197fc" stroke-opacity=".4" stroke-width="1.5" stroke-dasharray="4 4"/>'
        + _t(252, 74, 'prisma', 12, '#e8f4ff', 'middle', '700')
        + _t(420, 286, 'espectro visible', 11, '#9fb8d4', 'middle')
        + _t(196, 300, 'refracción', 11, '#9fb8d4', 'middle')
    )
    return _placa(cuerpo, 'Haz de luz blanca que entra en un prisma y sale separado en los colores del espectro visible')


def _electricidad():
    a = '#ffd166'; s = '#6ecbff'; c = '#ff8a7a'; m = '#7de8c2'
    zig = []
    for i in range(7):
        x = 186 + i * 14
        y = 94 if i % 2 == 0 else 116
        zig.append(f'L{x} {y}')
    resistencia = 'M186 105 ' + ' '.join(zig) + ' L284 105'
    cuerpo = (
        f'<path d="M74 105 H186 M284 105 H368 V148 M368 196 V255 H250 M150 255 H74 V105" fill="none" stroke="{s}" stroke-width="4" stroke-linejoin="round"/>'
        + f'<path d="{resistencia}" fill="none" stroke="{a}" stroke-width="4" stroke-linejoin="round"/>'
        + _t(235, 80, 'R', 14, a, 'middle', '800')
        # bombilla
        + f'<circle cx="368" cy="172" r="26" fill="{a}" fill-opacity=".18" stroke="{a}" stroke-width="3.5"/>'
        + f'<path d="M352 172 L364 188 L386 160" fill="none" stroke="{a}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
        # batería
        + f'<line x1="150" y1="255" x2="150" y2="283" stroke="{s}" stroke-width="3"/>'
        + f'<line x1="126" y1="240" x2="174" y2="240" stroke="{a}" stroke-width="4"/>'
        + f'<line x1="138" y1="268" x2="162" y2="268" stroke="{a}" stroke-width="4"/>'
        + f'<line x1="150" y1="268" x2="150" y2="255" stroke="{s}" stroke-width="0"/>'
        + f'<line x1="150" y1="240" x2="150" y2="268" stroke="{s}" stroke-width="0"/>'
        + _t(150, 310, 'V', 14, a, 'middle', '800')
        + _t(176, 236, '+', 16, a, 'start', '800')
        + _t(116, 260, '−', 16, s, 'end', '800')
        # corrientes y cargas
        + _arrow(74, 230, 74, 150, m, 3, 11)
        + _t(58, 196, 'I', 15, m, 'end', '800')
        + _arrow(272, 105, 330, 105, m, 3, 11)
        + ''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="{s}" fill-opacity=".8"/>' for x, y in ((96, 176), (106, 142), (316, 238), (352, 238)))
        + _t(240, 340, 'circuito: cargas en movimiento', 11, '#9fb8d4', 'middle')
    )
    return _placa(cuerpo, 'Circuito rectangular con batería, resistencia, bombilla encendida y flechas de corriente')


def _magnetismo():
    n = '#ff7b7b'; s = '#6fbcff'; v = '#c2a5ff'
    cuerpo = (
        # líneas de campo
        f'<path d="M294 150 C 318 62, 404 62, 430 132" fill="none" stroke="{v}" stroke-opacity=".75" stroke-width="3"/>'
        + f'<path d="M294 214 C 318 302, 404 302, 430 232" fill="none" stroke="{v}" stroke-opacity=".75" stroke-width="3"/>'
        + f'<ellipse cx="320" cy="182" rx="150" ry="118" fill="none" stroke="{v}" stroke-opacity=".38" stroke-width="2.5" stroke-dasharray="7 6" transform="rotate(-10 320 182)"/>'
        + f'<rect x="178" y="148" width="118" height="68" rx="10" fill="{n}"/>'
        + f'<rect x="296" y="148" width="118" height="68" rx="10" fill="{s}"/>'
        + _t(237, 194, 'N', 26, '#361010', 'middle', '800')
        + _t(355, 194, 'S', 26, '#081b33', 'middle', '800')
        + _t(237, 238, 'polo norte', 11, '#ffc4c4', 'middle')
        + _t(355, 238, 'polo sur', 11, '#b9dcff', 'middle')
        + _arrow(312, 88, 384, 82, v, 2.5, 9)
        + _t(392, 80, 'B', 13, v, 'start', '800')
        # brújula
        + f'<circle cx="112" cy="280" r="24" fill="#101e34" stroke="{v}" stroke-width="3"/>'
        + f'<path d="M104 296 L122 264 L112 280 Z" fill="{n}"/>'
        + f'<path d="M104 296 L122 264" stroke="{v}" stroke-width="2.5"/>'
        + _t(112, 326, 'brújula', 11, '#9fb8d4', 'middle')
        + _t(64, 60, 'líneas de campo', 12, '#9fb8d4')
    )
    return _placa(cuerpo, 'Imán de barra con polos norte y sur, líneas de campo curvas y una brújula')


def _moderna():
    c = '#c0a2ff'; m = '#7de8c2'; a = '#ffcf6e'; p = '#ff8b8b'
    cuerpo = (
        f'<circle cx="150" cy="182" r="17" fill="{p}" fill-opacity=".55" stroke="{p}" stroke-width="2"/>'
        + f'<circle cx="143" cy="177" r="5" fill="#ffe0e0"/><circle cx="157" cy="184" r="5" fill="#ffd0d0"/><circle cx="148" cy="190" r="4" fill="#ffb8b8"/>'
        + f'<ellipse cx="150" cy="182" rx="78" ry="30" fill="none" stroke="{c}" stroke-width="2.5" transform="rotate(0 150 182)"/>'
        + f'<ellipse cx="150" cy="182" rx="78" ry="30" fill="none" stroke="{m}" stroke-width="2.5" transform="rotate(60 150 182)"/>'
        + f'<ellipse cx="150" cy="182" rx="78" ry="30" fill="none" stroke="{a}" stroke-opacity=".8" stroke-width="2.5" transform="rotate(-60 150 182)"/>'
        + f'<circle cx="228" cy="182" r="7" fill="{c}"/><circle cx="111" cy="114" r="7" fill="{m}"/><circle cx="189" cy="250" r="7" fill="{a}"/>'
        + _t(150, 108, 'modelo atómico', 11, '#9fb8d4', 'middle')
        # curva de decaimiento
        + _arrow(282, 300, 458, 300, '#9fb8d4', 2, 9)
        + _arrow(292, 300, 292, 88, '#9fb8d4', 2, 9)
        + f'<path d="M292 108 C 344 108 338 194 350 194 C 366 194 358 248 376 248 C 400 248 420 280 450 294" fill="none" stroke="{m}" stroke-width="4" stroke-linecap="round"/>'
        + f'<line x1="350" y1="194" x2="350" y2="300" stroke="{a}" stroke-opacity=".6" stroke-width="2" stroke-dasharray="4 4"/>'
        + f'<line x1="376" y1="248" x2="376" y2="300" stroke="{a}" stroke-opacity=".6" stroke-width="2" stroke-dasharray="4 4"/>'
        + _t(350, 320, 'T½', 11, a, 'middle', '700')
        + _t(376, 320, '2T½', 11, a, 'middle', '700')
        + _t(456, 320, 't', 11, '#9fb8d4', 'end')
        + _t(284, 86, 'semivida', 11, '#9fb8d4')
        + _t(372, 60, 'N = N₀ / 2ⁿ', 13, '#eaf6ff', 'middle', '700')
    )
    return _placa(cuerpo, 'Átomo con núcleo y electrones en órbitas, junto a una curva de decaimiento con marcas de semivida')


def _proyecto():
    a = '#ffcf6e'; m = '#7de8c2'; s = '#7cc8ff'; c = '#ff9b8f'
    cuerpo = (
        f'<rect x="54" y="60" width="196" height="262" rx="14" fill="#101e34" stroke="{s}" stroke-opacity=".5" stroke-width="2"/>'
        + f'<rect x="94" y="48" width="116" height="26" rx="9" fill="{m}" fill-opacity=".35" stroke="{m}" stroke-width="2"/>'
        + ''.join(
            f'<circle cx="{88}" cy="{118 + i * 56}" r="9" fill="none" stroke="{col}" stroke-width="3"/>'
            + f'<path d="M82 {118 + i * 56} L87 {123 + i * 56} L95 {112 + i * 56}" fill="none" stroke="{col}" stroke-width="3" stroke-linecap="round"/>'
            + f'<line x1="108" y1="{110 + i * 56}" x2="222" y2="{110 + i * 56}" stroke="#9fb8d4" stroke-opacity=".55" stroke-width="2.5"/>'
            + f'<line x1="108" y1="{126 + i * 56}" x2="{190 - i * 16}" y2="{126 + i * 56}" stroke="#9fb8d4" stroke-opacity=".3" stroke-width="2"/>'
            + _t(110, 104 + i * 56, titulo, 11, col, 'start', '700')
            for i, (titulo, col) in enumerate((('PREGUNTA', a), ('PRUEBA', m), ('DATOS', c)))
        )
        # gráfica y lupa
        + f'<rect x="286" y="86" width="160" height="150" rx="14" fill="#101e34" stroke="{m}" stroke-opacity=".45" stroke-width="2"/>'
        + f'<path d="M306 210 V182 M336 210 V156 M366 210 V168 M396 210 V128 M426 210 V144" stroke="{m}" stroke-width="9" stroke-linecap="round"/>'
        + f'<line x1="300" y1="222" x2="438" y2="222" stroke="#9fb8d4" stroke-width="2"/>'
        + f'<circle cx="398" cy="270" r="30" fill="#0b1526" fill-opacity=".65" stroke="{a}" stroke-width="4"/>'
        + f'<path d="M420 292 L450 322" stroke="{a}" stroke-width="7" stroke-linecap="round"/>'
        + _t(360, 268, 'comparar', 12, '#eaf6ff', 'middle', '700')
        + _t(366, 70, 'una variable cada vez', 11, '#9fb8d4', 'middle')
    )
    return _placa(cuerpo, 'Cuaderno de investigación con pregunta, prueba y datos, gráfica de barras y lupa de observación')


def _fenomenos():
    c = '#6fe6e0'; a = '#ffcf6e'; p = '#b79bff'
    cuerpo = (
        # onda
        f'<rect x="34" y="78" width="124" height="190" rx="16" fill="#101e34" stroke="{c}" stroke-opacity=".45" stroke-width="2"/>'
        + f'<path d="M48 173 Q66 136 84 173 T120 173 T156 173" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round"/>'
        + _arrow(52, 126, 104, 126, c, 2.5, 9)
        + _t(96, 242, 'onda', 12, c, 'middle', '700')
        # luz
        + f'<rect x="178" y="78" width="124" height="190" rx="16" fill="#101e34" stroke="{p}" stroke-opacity=".45" stroke-width="2"/>'
        + f'<path d="M192 178 H246" stroke="#f2f8ff" stroke-width="4" stroke-linecap="round"/>'
        + f'<path d="M226 118 L272 178 L226 238 Z" fill="{p}" fill-opacity=".2" stroke="{p}" stroke-width="3" stroke-linejoin="round"/>'
        + ''.join(f'<line x1="258" y1="178" x2="290" y2="{152 + i * 13}" stroke="{col}" stroke-width="3" stroke-linecap="round"/>' for i, col in enumerate(('#ff6b6b', '#ffa94d', '#ffe066', '#69db7c', '#4dd4ff')))
        + _t(240, 242, 'luz', 12, p, 'middle', '700')
        # circuito
        + f'<rect x="322" y="78" width="124" height="190" rx="16" fill="#101e34" stroke="{a}" stroke-opacity=".45" stroke-width="2"/>'
        + f'<path d="M344 140 H424 V210 H344 Z" fill="none" stroke="{a}" stroke-width="3.5" stroke-linejoin="round"/>'
        + f'<line x1="372" y1="210" x2="372" y2="196" stroke="{a}" stroke-width="3"/><line x1="388" y1="210" x2="388" y2="188" stroke="{a}" stroke-width="3"/>'
        + f'<circle cx="384" cy="140" r="15" fill="#ffd166" fill-opacity=".2" stroke="{a}" stroke-width="3"/>'
        + f'<path d="M378 140 L383 146 L391 132" fill="none" stroke="{a}" stroke-width="3" stroke-linecap="round"/>'
        + _arrow(344, 196, 344, 158, c, 2.5, 9)
        + _t(384, 242, 'circuito', 12, a, 'middle', '700')
        + _t(240, 318, 'tres fenómenos para observar y comparar', 11, '#9fb8d4', 'middle')
    )
    return _placa(cuerpo, 'Tres paneles: una onda, un prisma que separa la luz y un circuito con bombilla')


_DIBUJOS = {
    'cotidiana': _cotidiana,
    'medicion': _medicion,
    'vectores': _vectores,
    'movimiento': _movimiento,
    'fuerzas': _fuerzas,
    'energia': _energia,
    'orbita': _orbita,
    'fluidos': _fluidos,
    'calor': _calor,
    'oscilaciones': _oscilaciones,
    'ondas': _ondas,
    'luz': _luz,
    'electricidad': _electricidad,
    'magnetismo': _magnetismo,
    'moderna': _moderna,
    'proyecto': _proyecto,
    'fenomenos': _fenomenos,
}


def portada_visual(slug):
    """Devuelve la lámina con la descripción accesible del dibujo."""
    familia = familia_de(slug)
    svg = _DIBUJOS[familia]()
    return f'<div class="ph-hero-visual" data-ph-family="{familia}">{svg}</div>'
