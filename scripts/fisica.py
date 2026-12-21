"""Renderiza las lecciones de entrada de Física y acompaña los recursos existentes.

Complementa a scripts/construir.py: las lecciones interactivas de Física se
generan aquí, y las páginas heredadas de VirtualLab-3.0 reciben una entrada
contextualizada, un reto de aplicación y la navegación entre secciones.

No usa dependencias externas.
"""
from pathlib import Path
import json
import re
import html

from fisica_figuras import figura
from fisica_portadas import portada_visual

ROOT = Path(__file__).resolve().parents[1]
PROJECT_PROPOSALS = json.loads((ROOT / 'datos/proyectos-de-fisica.json').read_text(encoding='utf-8'))
_e = html.escape
_PRACTICA_CACHE = None


def _practica_temas():
    global _PRACTICA_CACHE
    if _PRACTICA_CACHE is None:
        path = ROOT / 'datos/fisica-practica.json'
        _PRACTICA_CACHE = json.loads(path.read_text(encoding='utf-8')).get('temas', {}) if path.is_file() else {}
    return _PRACTICA_CACHE


def _ind(text, spaces):
    """Desplaza un bloque de texto varias líneas hacia la derecha."""
    pad = ' ' * spaces
    return '\n'.join((pad + line) if line else line for line in text.split('\n'))


# Ilustraciones SVG de cada laboratorio (una por tipo de simulador).
def art(kind):
    drawings = {
        'rampa': '<path d="M30 110Q55 30 80 110T130 110T180 110T230 110T280 110" fill="none" stroke="#7661a1" stroke-width="4"/><path d="M50 222L270 160" stroke="#417b74" stroke-width="5"/><g transform="rotate(-16 165 180)"><rect x="125" y="143" width="68" height="35" rx="8" fill="#e4af63"/><circle cx="138" cy="182" r="10" fill="#2d555c"/><circle cx="180" cy="182" r="10" fill="#2d555c"/></g>',
        'regla': '<rect x="40" y="150" width="240" height="55" rx="8" fill="#f3d6a4"/><path d="M60 150v27m20-27v15m20-15v15m20-15v15m20-15v27m20-27v15m20-15v15m20-15v15m20-15v27m20-27v15m20-15v15" stroke="#896235" stroke-width="2"/><circle cx="205" cy="85" r="40" fill="#e9f1ed" stroke="#447b74" stroke-width="3"/><path d="M205 58v27l20 14" stroke="#447b74" stroke-width="4" fill="none"/><path d="M60 90h75l12 12-12 12H60Z" fill="#8a6ab0"/>',
        'densidad': '<path d="M65 55v160h190V55" fill="#edf7f6" stroke="#59958e" stroke-width="5"/><path d="M68 120h184v92H68Z" fill="#b9dfe5"/><rect x="130" y="90" width="60" height="60" rx="7" fill="#8b6ab3"/><path d="M68 120h184" stroke="#4b9297" stroke-width="3"/><circle cx="105" cy="178" r="9" fill="#e5f3f3"/><circle cx="215" cy="155" r="6" fill="#e5f3f3"/>',
        'movimiento': '<path d="M55 190H260V90H90" fill="none" stroke="#a8c9bf" stroke-width="7" stroke-dasharray="9 8"/><circle cx="55" cy="190" r="13" fill="#ddaa62"/><circle cx="90" cy="90" r="13" fill="#8b6ab3"/><path d="M80 140h150m-12-9 12 9-12 9" stroke="#447b74" stroke-width="3" fill="none"/><text x="43" y="225" font-family="Arial" font-size="14" fill="#447b74">INICIO</text><text x="70" y="65" font-family="Arial" font-size="14" fill="#69549c">FINAL</text>',
        'fuerzas': '<path d="M40 215h240" stroke="#b4ccc2" stroke-width="4"/><rect x="115" y="140" width="90" height="50" rx="10" fill="#8b6ab3"/><circle cx="132" cy="200" r="13" fill="#294c53"/><circle cx="187" cy="200" r="13" fill="#294c53"/><path d="M215 145h65l-13-10m13 10-13 10" stroke="#397d74" stroke-width="5" fill="none"/><path d="M105 145H50l13-10m-13 10 13 10" stroke="#c38b42" stroke-width="5" fill="none"/><text x="110" y="78" fill="#69549c" font-size="27" font-family="Georgia">F = m·a</text>',
        'ondas': '<path d="M35 85Q55 30 75 85T115 85T155 85T195 85T235 85T275 85" fill="none" stroke="#8b6ab3" stroke-width="4"/><path d="M65 140v70h190v-70H65" stroke="#397d74" stroke-width="4" fill="none"/><circle cx="160" cy="140" r="27" fill="#f3d6a4" stroke="#b38a46" stroke-width="3"/><path d="M147 127l26 26m0-26-26 26" stroke="#b38a46" stroke-width="3"/><path d="M49 173h32m-26 12h20" stroke="#8b6ab3" stroke-width="5"/>',
    }
    graphic = drawings[kind]
    return (
        '<svg class="ph-art" viewBox="0 0 320 280" role="img" '
        'aria-label="Ilustración del laboratorio de esta lección">'
        '<rect class="ph-art-surface" x="12" y="10" width="296" height="260" rx="28" fill="#fff"/>'
        + graphic +
        '<text x="38" y="252" font-family="Arial" font-size="12" fill="#526f70">'
        'OBSERVA · PRUEBA · DESCUBRE</text></svg>'
    )


def video_embed(video_id, title):
    """Muestra la miniatura real y deja el enlace directo disponible como alternativa."""
    if not re.fullmatch(r'[A-Za-z0-9_-]{11}', str(video_id)):
        raise ValueError('El video debe indicar un ID de YouTube válido de 11 caracteres.')
    title = _e(title)
    return (
        f'<div class="ph-video-wrap" data-video-id="{video_id}" data-video-preview>\n'
        f'  <a class="ph-video-card ph-video-preview" href="https://www.youtube.com/watch?v={video_id}" '
        f'aria-label="Ver el video: {title}" target="_blank" rel="noopener">\n'
        f'    <img class="ph-video-thumb" src="https://i.ytimg.com/vi/{video_id}/hqdefault.jpg" '
        'alt="" width="480" height="360" loading="lazy">\n'
        '    <span class="ph-video-overlay" aria-hidden="true"><span class="ph-video-play">▶</span></span>\n'
        f'    <span class="ph-video-bar"><strong>{title}</strong></span>\n'
        '  </a>\n'
        '  <div class="ph-video-frame" hidden>\n'
        f'    <iframe title="{title}" referrerpolicy="strict-origin-when-cross-origin" '
        'allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>\n'
        '  </div>\n'
        '</div>'
    )


def render_video(video, topic_title, *, anchor="video"):
    """Sección de video con reproductor integrado y enlace externo separado."""
    vid = video.get('id') if isinstance(video, dict) else None
    if not vid:
        return (
            f'<section class="ph-section ph-video-section" id="{_e(anchor)}">\n'
            '  <div class="ph-video-note">\n'
            '    <span aria-hidden="true">▷</span>\n'
            '    <div>\n'
            '      <strong>Una clase para acompañarte</strong>\n'
            '      <p>Este tema tendrá un video del docente. Mientras llega, '
            'puedes explorar el laboratorio y resolver todos los retos de esta página.</p>\n'
            '    </div>\n'
            '  </div>\n'
            '</section>'
        )

    raw_title = video.get('titulo', f'Clase: {topic_title}')
    vtitle = _e(raw_title)
    vdesc = _e(video.get('descripcion', 'Acompaña la explicación con esta clase en video del docente.'))
    credit = _e(video.get('credito', ''))
    credit_html = f'<p class="ph-video-credit"><strong>{credit}</strong></p>\n' if credit else ''
    vclosing = _e(video.get('pregunta', ''))
    closing_html = (
        '<div class="ph-video-closing">\n'
        '  <p><strong>Después del video:</strong> '
        f'{vclosing}</p>\n'
        '</div>'
    ) if vclosing else ''

    return (
        f'<section class="ph-section ph-video-section" id="{_e(anchor)}">\n'
        '  <p class="ph-kicker">CLASE EN VIDEO</p>\n'
        f'  <h2>{vtitle}</h2>\n'
        f'  <p class="ph-lead">{vdesc}</p>\n'
        f'{_ind(credit_html, 2) if credit_html else ""}'
        f'{_ind(video_embed(str(vid), raw_title), 2)}\n'
        '  <div class="ph-video-access">\n'
        f'    <a class="ph-btn" href="https://www.youtube.com/watch?v={vid}" '
        'target="_blank" rel="noopener">Abrir video en YouTube ↗</a>\n'
        '    <p data-video-help>El reproductor está integrado en la lección. '
        'Si no carga, abre el video en YouTube. Necesitas conexión a internet.</p>\n'
        '  </div>\n'
        f'{_ind(closing_html, 2) if closing_html else ""}'
        '</section>'
    )


def _project_links(topic):
    from proyectos_ciencias import project_data

    related = [
        (slug, item['title']) for slug, item in project_data().items()
        if any(origin.partition('#')[0] == topic['ruta'] for origin in item.get('origen', ()))
    ]
    links = '\n'.join(
        f'    <li><a href="../ciencias/aplicaciones/{_e(slug)}.html">{_e(title)} <span aria-hidden="true">→</span></a></li>'
        for slug, title in related
    )
    content = f'  <ul>\n{links}\n  </ul>\n' if links else _project_proposal(topic['id'])
    if not content:
        return ''
    return (
        '<!-- PHYSICS-PROJECT-LINKS -->\n'
        '<section class="ph-entry ph-project-links" id="proyectos-aplicaciones">\n'
        '  <h2>Proyectos e investigación</h2>\n'
        '  <p>Consulta el montaje, el paso a paso y lo que debe entregar tu equipo.</p>\n'
        f'{content}'
        '  <a href="../ciencias/aplicaciones/index.html?materia=fisica#temas">Ver el catálogo de proyectos de Física →</a>\n'
        '</section>\n'
        '<!-- /PHYSICS-PROJECT-LINKS -->\n'
    )


def _project_proposal(slug):
    project = PROJECT_PROPOSALS.get(slug)
    if not project:
        return ''
    steps = ''.join(f'<li>{_e(step)}</li>' for step in project['pasos'])
    return (
        '  <details class="ph-project-proposal">\n'
        f'    <summary>{_e(project["titulo"])}</summary>\n'
        f'    <p>{_e(project["pregunta"])}</p>\n'
        f'    <p><strong>Montaje.</strong> {_e(project["montaje"])}</p>\n'
        f'    <ol>{steps}</ol>\n'
        f'    <p><strong>Entrega.</strong> {_e(project["entrega"])}</p>\n'
        '  </details>\n'
    )


def render(topic, lesson, page, trail):
    """Lección interactiva completa de Física."""
    # Bloques conceptuales ("Las ideas que vas a conectar")
    blocks = '\n'.join(
        _ind(
            f'<article class="ph-concept">\n'
            f'  <span class="ph-number">{i + 1:02d}</span>\n'
            f'  <h3>{_e(title)}</h3>\n'
            f'  <p>{_e(text)}</p>\n'
            '</article>',
            0,
        )
        for i, (title, text) in enumerate(lesson['concepts'])
    )

    # Simuladores: el tema de ondas usa tres laboratorios.
    labs = '\n'.join(
        (f'<section id="laboratorio-{lab}" data-vl-laboratory="{LAB_LABELS[lab]}">'
         f'<div class="ph-lab" data-lab="{lab}"></div></section>')
        if lesson['sim'] == 'ondas' else f'<div class="ph-lab" data-lab="{lab}"></div>'
        for lab in (['onda', 'luz', 'circuito'] if lesson['sim'] == 'ondas' else [lesson['sim']])
    )

    # Ejemplos resueltos
    example_blocks = []
    for title, pasos in lesson['examples']:
        lis = '\n'.join(f'    <li>{_e(step)}</li>' for step in pasos)
        example_blocks.append(
            '<article class="ph-example">\n'
            f'  <h3>{_e(title)}</h3>\n'
            '  <ol>\n'
            f'{lis}\n'
            '  </ol>\n'
            '</article>'
        )
    examples = '\n'.join(example_blocks)

    # Experimento fuera de la pantalla
    name, materials, pasos, reflection = lesson['experiment']
    pasos_html = '\n'.join(f'        <li>{_e(s)}</li>' for s in pasos)

    has_video = isinstance(lesson.get('video'), dict) and bool(lesson['video'].get('id'))
    video_tag = '<span>Clase en video</span>' if has_video else ''
    tags = video_tag + ''.join(f'<span>{_e(title)}</span>' for title, _ in lesson['concepts'][:3])
    video_section = render_video(lesson.get('video'), topic['titulo'])
    project_section = _project_links(topic)
    practice_section = real_practice(topic)
    practice_action = _practice_action(practice_section)
    exercises_link = (
        '\n  <a href="#ejercicios-propuestos">Ejercicios propuestos</a>' if practice_section else ''
    )

    jump = (
        '<nav class="ph-jump" aria-label="Explora esta lección">\n'
        '  <a href="#mision">Pregunta inicial</a>\n'
        '  <a href="#ideas">Comprende</a>\n'
        '  <a href="#ejemplos">Ejemplo guiado</a>\n'
        '  <a href="#laboratorio">Experimenta</a>\n'
        '  <a href="#prueba">Investiga</a>\n'
        '  <a href="#reto">Ponte a prueba</a>'
        f'{exercises_link}\n'
        '  <a href="#video">Mira la clase</a>\n'
        '</nav>'
    )

    # Cuestionario embebido como JSON seguro (escapa '<' para no cerrar el script).
    quiz_json = json.dumps(lesson['questions'], ensure_ascii=False).replace('<', '\\u003c')

    body = (
        '<article class="ph-lesson">\n'
        '  <a class="vl-back" href="index.html">← Ruta de Física</a>\n'
        '\n'
        '  <!-- Portada de la lección -->\n'
        '  <header class="ph-hero">\n'
        '    <div>\n'
        '      <p class="ph-kicker">FÍSICA</p>\n'
        f'      <h1>{_e(topic["titulo"])}</h1>\n'
        f'      <p>{_e(lesson["mission"])}</p>\n'
        '      <div class="ph-hero-actions">'
        '<a class="ph-start-button" href="#ideas">Empezar la lección ↓</a>'
        '<a href="#laboratorio">Ir al laboratorio ↓</a>'
        f'{practice_action}</div>\n'
        f'      <div class="ph-tags">{tags}</div>\n'
        '    </div>\n'
        f'    {portada_visual(topic["id"])}\n'
        '  </header>\n'
        f'{_ind(jump, 2)}\n'
        '\n'
        '  <section class="ph-entry" id="mision">\n'
        '    <p class="study-label">🔎 Pregunta inicial</p>\n'
        f'    <h2>{_e(lesson["hook"])}</h2>\n'
        f'    <p>{_e(lesson["challenge"][0])}</p>\n'
        '  </section>\n'
        '  <!-- 1. Comprende -->\n'
        '  <section class="ph-section" id="ideas">\n'
        '    <p class="study-label">📖 Teoría</p>\n'
        '    <h2>Las ideas que vas a conectar</h2>\n'
        '    <p class="ph-lead">Lee, busca una situación parecida en tu vida '
        'y luego compruébala en el laboratorio.</p>\n'
        '    <div class="ph-concepts">\n'
        f'{_ind(blocks, 6)}\n'
        '    </div>\n'
        '  </section>\n'
        '\n'
        '  <!-- 2. Resuelve -->\n'
        '  <section class="ph-section" id="ejemplos">\n'
        '    <p class="study-label">💡 Ejemplo guiado</p>\n'
        '    <h2>De la idea a la explicación</h2>\n'
        '    <div class="ph-examples">\n'
        f'{_ind(examples, 6)}\n'
        '    </div>\n'
        '  </section>\n'
        '\n'
        f'{_formula_block(topic["id"])}'
        '  <!-- 3. Experimenta -->\n'
        '  <section class="ph-section" id="laboratorio">\n'
        '    <p class="study-label">🧪 Experimenta</p>\n'
        '    <h2>¿Qué pasa si lo cambias?</h2>\n'
        '    <p class="ph-lead">Haz una predicción antes de mover los controles. '
        'Cambia una sola cosa y observa qué ocurre.</p>\n'
        f'{_ind(labs, 4)}\n'
        '    <noscript><p>Activa JavaScript para usar los laboratorios y el cuestionario. '
        'Puedes leer las explicaciones, ejemplos y experimentos sin él.</p></noscript>\n'
        '    <div class="ph-challenge">\n'
        '      <div>\n'
        '        <strong>Primero, imagina</strong>\n'
        f'        <p>{_e(lesson["challenge"][0])}</p>\n'
        '      </div>\n'
        '      <div>\n'
        '        <strong>Ahora, investiga</strong>\n'
        f'        <p>{_e(lesson["challenge"][1])}</p>\n'
        '      </div>\n'
        '    </div>\n'
        '  </section>\n'
        '\n'
        f'{_ind(video_section, 2)}\n'
        '  <!-- 4. Investiga -->\n'
        '  <section class="ph-section" id="prueba">\n'
        '    <p class="ph-kicker">FUERA DE LA PANTALLA</p>\n'
        f'    <h2>{_e(name)}</h2>\n'
        '    <div class="ph-experiment">\n'
        f'      <p>{_e(materials)}</p>\n'
        '      <ol>\n'
        f'{pasos_html}\n'
        '      </ol>\n'
        f'      <p class="ph-help">{_e(reflection)}</p>\n'
        '      <strong>Para conversar: ¿qué observaste, qué explicación propones '
        'y qué probarías después?</strong>\n'
        '    </div>\n'
        '  </section>\n'
        '\n'
        f'{_ind(project_section, 2) if project_section else ""}\n'
        '  <section class="vl-topic-support" id="consejos">\n'
        '    <h2>Consejos para recordar</h2>\n'
        f'    <p>{_e(lesson["concepts"][-1][1])}</p>\n'
        '  </section>\n'
        '  <section class="ph-section ph-myth" id="errores">\n'
        '    <h2>Errores comunes</h2>\n'
        f'    <p>«{_e(lesson["misconception"][0])}»</p>\n'
        f'    <p>{_e(lesson["misconception"][1])}</p>\n'
        '  </section>\n'
        '  <!-- 5. Ponte a prueba -->\n'
        '  <section class="ph-section" id="reto">\n'
        '    <p class="study-label">🧠 Comprueba lo aprendido</p>\n'
        '    <h2>Tu reto de cinco preguntas</h2>\n'
        '    <p class="ph-lead">Cada respuesta tiene una explicación. '
        'Puedes repetir el reto las veces que quieras.</p>\n'
        '    <div class="ph-quiz" data-physics-quiz="ph-questions"></div>\n'
        f'    <script type="application/json" id="ph-questions">{quiz_json}</script>\n'
        '  </section>\n'
        '\n'
        f'{_ind(practice_section, 2) if practice_section else ""}\n'
        '  <p class="ph-sources">Referencia para ampliar: '
        '<a href="https://openstax.org/details/books/physics" target="_blank" rel="noopener">'
        'Physics, OpenStax</a>. Explicaciones y actividades elaboradas para VirtualLab; '
        'cada laboratorio indica sus simplificaciones.</p>\n'
        f'{_ind(trail(topic), 2)}\n'
        '</article>'
    )

    doc = page(topic['titulo'], body, '../', 'fisica')
    # Cargar hoja de estilos y scripts propios del aula de Física.
    doc = doc.replace(
        '  </head>',
        '    <link rel="stylesheet" href="../css/fisica-lab.css?v=20261219">\n'
        '    <script defer src="../js/fisica-modelos.js"></script>\n'
        '    <script defer src="../js/fisica-lab.js?v=20261028"></script>\n'
        '    <script defer src="../js/fisica-practica.js"></script>\n'
        '  </head>',
        1,
    )
    if has_video:
        doc = doc.replace(
            '  </head>',
            '    <script defer src="../js/fisica-video.js"></script>\n'
            '  </head>',
            1,
        )
    return doc


LAB_LABELS = {'onda': 'Una señal que vibra', 'luz': 'El espejo de los ángulos',
              'circuito': 'Cierra el camino'}

EARLY_FORMULAS = {
    'la-fisica-en-la-vida-cotidiana': ('Observa → pregunta → prueba justa → registra → explica',
                                     'Una prueba justa cambia una sola variable y mantiene iguales las demás condiciones. En 6.º no se usan fórmulas: se observa y se registra con unidad.',
                                     'Criterios del método'),
    'medir-longitud-masa-y-tiempo': ('Mide, lee la escala y escribe número + unidad',
                                    'Cuando el objeto no empieza en cero, cuenta la distancia entre la marca inicial y la final. Compara siempre en la misma unidad.',
                                    'Criterios para medir'),
    'materia-volumen-y-densidad': ('Compara masa y volumen para explicar si flota o se hunde',
                                  'A igual volumen, el objeto con más masa es más denso. Un objeto flota si es menos denso que el agua. En 8.º basta comparar y observar; la fórmula se estudia en 10.º.',
                                  'Criterios para comparar'),
    'describir-el-movimiento': ('Distancia = todo el camino · Desplazamiento = inicio → final',
                                'La rapidez se compara usando la misma distancia o el mismo tiempo. En 7.º y 9.º se describe el movimiento con palabras, dibujos y tablas; las ecuaciones llegan en 10.º.',
                                'Criterios para describir'),
    'fuerzas-y-energia-primeros-pasos': ('Fuerzas equilibradas → no cambia el movimiento · Fuerzas desequilibradas → cambia',
                                         'La energía se transforma de una forma a otra: potencial, cinética, sonido o calor. En 7.º las fuerzas se explican con palabras y experiencias; las leyes de Newton se formalizan en 10.º.',
                                         'Criterios para observar'),
    'luz-sonido-y-circuitos-primeros-pasos': ('Cargas iguales se repelen · Cargas distintas se atraen · Circuito cerrado → circula corriente',
                                               'Frota el globo, observa la atracción o repulsión y prueba el circuito abierto y cerrado. Sin fórmulas: la explicación es cualitativa.',
                                               'Criterios de observación'),
    'fluidos-en-la-vida-diaria': ('Más profundidad → más presión · Menos denso que el agua → flota',
                                  'Observa la fuerza del agua por agujeros a distintas alturas y prueba objetos que flotan o se hunden. Las ecuaciones de fluidos se estudian en 10.º.',
                                  'Criterios para observar fluidos'),
    'calor-y-cambios-de-estado': ('Calor = energía transferida del cuerpo caliente al frío · Estado cambia al recibir o ceder calor',
                                  'La temperatura se mide con termómetro; el calor se transmite por conducción, convección o radiación. La calorimetría con fórmulas se estudia en 10.º.',
                                  'Criterios para observar el calor'),
    'laboratorio-de-movimiento-y-fuerzas': ('Fuerza resultante cero → movimiento sin cambio · Fuerza resultante distinta de cero → cambio de movimiento',
                                            'Describe primero lo que observas: posición, tiempo, dirección y cambios. En 10.º aprenderás a calcular velocidad, aceleración y fuerzas con ecuaciones.',
                                            'Criterios de laboratorio'),
}

def _formula_block(slug):
    if slug not in EARLY_FORMULAS:
        return ''
    values = EARLY_FORMULAS[slug]
    heading = values[2] if len(values) > 2 else 'Fórmulas del tema'
    formula, detail = map(_e, values[:2])
    return (f'<section class="vl-topic-support" id="formulas"><h2>{_e(heading)}</h2>'
            f'<p class="vl-guide-formula">{formula}</p><p>{detail}</p></section>\n')


# Preguntas breves contextualizadas para entrar a las lecciones conservadas.
ENTRADAS = {
    'introduccion-a-la-fisica': ('¿Cómo decidir si una afirmación sobre el mundo tiene evidencia?', 'Distingue medición, explicación y modelo; usa unidades y reconoce la incertidumbre.', 'Dos personas cronometran el mismo recorrido y obtienen 5,1 s y 5,3 s. ¿Una tiene que estar mintiendo?', 'No. Pueden influir el tiempo de reacción, la resolución del instrumento y el procedimiento. Repite, compara y comunica cómo mediste.', 'Usa el conversor y explica qué cambia al cambiar de unidad.'),
    'magnitudes-unidades-y-vectores': ('Tu mapa dice «camina 200 metros». ¿Alcanza para llegar?', 'Diferencia escalares y vectores y combina desplazamientos con dirección.', 'Caminas 3 m al este y 4 m al norte. ¿Tu desplazamiento mide 7 m?', 'No. La distancia recorrida es 7 m; el desplazamiento es la diagonal: √(3² + 4²) = 5 m, con dirección hacia el noreste.', 'Compara en el simulador vectores paralelos, opuestos y perpendiculares.'),
    'cinematica': ('Dos ciclistas llegan juntos. ¿Se movieron igual todo el camino?', 'Conecta posición, velocidad y aceleración con sus gráficas.', 'Un ciclista recorre 60 m en 10 s. ¿Sabes su rapidez en cada instante?', 'Solo conoces la rapidez promedio: 6 m/s. Pudo acelerar, frenar o detenerse. Para describir cada instante necesitas más información.', 'Cambia velocidad y aceleración por separado; explica qué ocurre con la pendiente de x-t.'),
    'dinamica-y-equilibrio': ('¿Hace falta empujar siempre para que algo siga moviéndose?', 'Dibuja fuerzas, calcula su resultante y explica cambios de velocidad.', 'Un libro está quieto sobre una mesa. ¿No actúa ninguna fuerza?', 'Actúan, entre otras, el peso hacia abajo y la fuerza normal de la mesa hacia arriba. Si se equilibran, la aceleración vertical es cero. No forman un par de acción y reacción: ambas actúan sobre el libro.', 'Distingue fuerza neta cero de ausencia de fuerzas y compáralo con el movimiento.'),
    'trabajo-y-energia': ('Subes una mochila por una escalera. ¿Dónde queda el esfuerzo?', 'Relaciona trabajo, energía y potencia con cambios medibles.', 'Dos personas elevan la misma mochila a igual altura, pero una tarda menos. ¿Realizan distinto trabajo contra la gravedad?', 'En condiciones equivalentes realizan el mismo trabajo mgh. Quien tarda menos desarrolla mayor potencia media: trabajo dividido entre tiempo.', 'Cambia altura y masa; separa energía transferida de rapidez de transferencia.'),
    'impulso-y-gravitacion': ('¿Por qué doblamos las rodillas al caer de un pequeño salto?', 'Relaciona cambio de momento, tiempo de interacción y fuerzas gravitatorias.', 'Si el cambio de momento es el mismo, ¿qué ocurre con la fuerza neta media al aumentar el tiempo de frenado?', 'Disminuye su magnitud: F media = Δp/Δt. Por eso alargar la detención puede reducir fuerzas máximas, aunque el movimiento real tenga fuerzas variables.', 'Compara interacciones de distinta duración y distingue fuerza de impulso.'),
    'hidrostatica': ('¿Por qué notas más presión al sumergirte más profundo?', 'Explica presión y empuje a partir de la profundidad y el fluido.', 'Dos puntos a igual profundidad en agua quieta están en recipientes de formas distintas. ¿La presión depende de la forma?', 'Si la presión en la superficie y la densidad son iguales, la presión a esa profundidad es igual: p = p₀ + ρgh. La forma del recipiente no aparece en esta relación.', 'Conserva densidad y modifica profundidad; luego haz la comparación al revés.'),
    'hidrodinamica': ('¿Qué cambia cuando el agua pasa por una parte más estrecha de una tubería?', 'Relaciona caudal, área y rapidez en un flujo ideal.', 'En flujo estacionario e incompresible, el área se reduce a la mitad. ¿Qué sucede con la rapidez?', 'Se duplica si el caudal se conserva: A₁v₁ = A₂v₂. Esto no dice que el caudal de una manguera real siempre permanezca igual al taparla.', 'Distingue caudal de rapidez y describe las condiciones de la ecuación de continuidad.'),
    'ecuacion-de-bernoulli': ('¿Puede cambiar la presión del agua mientras acelera?', 'Relaciona presión, altura y rapidez sin olvidar los límites del modelo.', 'En una tubería horizontal ideal, ¿qué pasa con la presión donde el flujo es más rápido?', 'A lo largo de una línea de corriente, con flujo estacionario, incompresible y sin pérdidas viscosas, mayor rapidez implica menor presión estática. Una bomba o las pérdidas reales requieren otro balance.', 'Compara dos puntos a la misma altura antes de introducir cambios de altura.'),
    'temperatura-y-calor': ('Un metal y una madera están en el mismo salón. ¿Por qué el metal se siente más frío?', 'Distingue temperatura, energía interna y transferencia de calor.', 'Si ambos objetos están a igual temperatura, ¿tu sensación demuestra que el metal tiene menos temperatura?', 'No. El metal puede conducir energía desde tu mano más rápidamente. La sensación depende de la transferencia de calor, no solo de la temperatura del objeto.', 'Observa conducción, convección y radiación en ejemplos distintos.'),
    'calorimetria-y-cambios-de-fase': ('El hielo recibe energía mientras se derrite. ¿Su temperatura siempre aumenta?', 'Distingue calor sensible y energía necesaria para cambiar de fase.', 'Durante la fusión de hielo puro a presión constante, ¿por qué puede mantenerse la temperatura?', 'La energía transferida se usa en el cambio de fase. Mientras coexisten las fases en equilibrio, no aumenta la temperatura como en un calentamiento sin cambio de estado.', 'Identifica tramos inclinados y mesetas en la curva de calentamiento.'),
    'termodinamica': ('Al inflar una llanta, la bomba puede calentarse. ¿De dónde viene esa energía?', 'Sigue transferencias de calor y trabajo en un sistema.', '¿Puede aumentar la energía interna de un gas sin que reciba calor?', 'Sí. Al realizar trabajo sobre el gas, su energía interna puede aumentar. Con la convención ΔU = Q − W, W es el trabajo hecho por el gas; comprueba siempre la convención de signos.', 'Define primero el sistema y explica qué cruza su frontera.'),
    'proyecto-calor-y-energia': ('¿Qué material conserva mejor la temperatura de una bebida?', 'Diseña una pregunta medible y una comparación con condiciones controladas.', 'Comparas vasos con cantidades distintas de agua y materiales distintos. ¿Puedes atribuir toda diferencia al material?', 'No. La cantidad de agua también influye. Conserva volumen, temperatura inicial y condiciones del entorno; registra tiempos y repite.', 'Elige una idea y transforma tu curiosidad en una pregunta que puedas investigar.'),
    'movimiento-armonico-simple': ('Un columpio va y viene. ¿En qué parte se mueve más rápido?', 'Conecta desplazamiento, fuerza restauradora y energía en una oscilación.', 'En un oscilador armónico ideal, ¿la rapidez máxima ocurre en los extremos?', 'No. En los extremos se detiene momentáneamente; al pasar por el equilibrio alcanza rapidez máxima. La aceleración, en cambio, es cero en el equilibrio.', 'Compara posición, velocidad y aceleración en el mismo instante.'),
    'ondas-y-sonido': ('Una ola cruza un lago. ¿Transporta toda el agua hasta la otra orilla?', 'Distingue propagación de la perturbación y oscilación del medio.', 'Si la rapidez de onda se mantiene y duplicas la frecuencia, ¿qué pasa con la longitud de onda?', 'Se reduce a la mitad porque v = fλ. La fuente fija la frecuencia y el medio influye en la rapidez; evita cambiar ambas cosas al comparar.', 'Modifica frecuencia y amplitud por separado y explica qué representa cada control.'),
    'sismica-y-ondas-sismicas': ('Un sismo produce señales que llegan en momentos distintos. ¿Por qué?', 'Compara ondas P y S y relaciona sus llegadas con un modelo de propagación.', '¿Por qué una onda S no atraviesa un líquido ideal como onda de corte?', 'Un líquido no mantiene rigidez frente a deformaciones de corte estáticas. Las ondas P comprimen y pueden propagarse en sólidos y fluidos. La diferencia permite investigar el interior terrestre.', 'Compara tiempos de llegada sin confundir magnitud del sismo con intensidad local.'),
    'naturaleza-de-la-luz': ('¿Cómo puedes ver una hoja que no produce luz propia?', 'Explica reflexión y formación de imágenes con un modelo de rayos.', '¿Tus ojos envían luz a la hoja para verla?', 'No. La luz de una fuente se refleja y dispersa en la hoja; una parte entra en los ojos. Un modelo de rayos ayuda a representar su dirección.', 'Traza el recorrido fuente–objeto–ojo y distingue reflexión regular y difusa.'),
    'refraccion-e-instrumentos-opticos': ('Una cuchara en agua parece doblada. ¿Qué cambió realmente?', 'Relaciona medios, índices de refracción y trayectorias de rayos.', 'Cuando la luz cruza de aire a agua, ¿cambia su frecuencia?', 'La frecuencia se mantiene al cruzar una frontera estacionaria; cambian la rapidez y la longitud de onda. Si la incidencia es oblicua, normalmente también cambia la dirección.', 'Explora primero un rayo y después interpreta una lente.'),
    'electrostatica': ('Un globo frotado atrae papelitos. ¿Los papelitos tenían que estar cargados?', 'Distingue carga, fuerza eléctrica y polarización.', '¿Un objeto cargado puede atraer uno neutro?', 'Sí. Puede redistribuir las cargas del objeto neutro, produciendo polarización. Neutro significa carga neta cero, no ausencia de cargas.', 'Compara atracción y repulsión y observa cómo cambia la fuerza con la distancia.'),
    'electrodinamica': ('¿Qué significa que un cargador entregue cierto voltaje?', 'Distingue diferencia de potencial, corriente, resistencia y potencia.', 'En un resistor óhmico ideal, duplicas V sin cambiar R. ¿Se duplica I?', 'Sí: I = V/R. La potencia V·I se cuadruplica. En componentes reales, el calentamiento puede cambiar la resistencia y limitar esa aproximación.', 'Conserva una variable mientras modificas la otra y observa las unidades.'),
    'magnetismo': ('¿Por qué una brújula cambia de orientación junto a un imán?', 'Interpreta campos y fuerzas magnéticas sin confundir sus representaciones.', '¿Las líneas de campo son hilos físicos que salen del imán?', 'No. Son una representación: la tangente indica dirección y su densidad gráfica puede sugerir intensidad. Una brújula se orienta por el campo local.', 'Compara orientación del campo con dirección de la fuerza sobre una carga en movimiento.'),
    'electromagnetismo': ('¿Cómo puede el movimiento de un imán producir una señal eléctrica?', 'Relaciona cambios de flujo magnético e inducción.', 'Un imán permanece inmóvil respecto a una bobina, con flujo constante. ¿Genera por sí solo una fem inducida constante?', 'No. La inducción depende del cambio de flujo magnético. Al mover el imán o cambiar la orientación o el campo, puede aparecer una fem inducida.', 'Prueba el efecto de invertir el movimiento y compara la polaridad de la señal.'),
    'materia-y-fisica-moderna': ('¿Una mitad de vida significa que todos los átomos tienen un reloj idéntico?', 'Distingue predicción estadística y comportamiento de un núcleo individual.', 'Después de una semivida, ¿puedes saber exactamente cuál núcleo habrá decaído?', 'No. La semivida describe el comportamiento estadístico de un conjunto grande. No predice el instante de desintegración de cada núcleo.', 'Compara la tendencia de muchas partículas con las fluctuaciones de una muestra pequeña.'),
    'proyecto-ondas-y-campos': ('¿Qué superficie atenúa mejor una señal sonora?', 'Planea una investigación con una variable clara y medidas comparables.', 'Si cambias simultáneamente material, distancia y volumen de la fuente, ¿qué factor explica el resultado?', 'No puedes aislarlo con esa prueba. Conserva distancia y ajustes de la fuente, compara un material cada vez y repite. No uses sonidos intensos.', 'Elige una idea, registra condiciones y justifica cómo interpretarás tus datos.'),
}


def numeric_challenge(topic):
    """Reto de aplicación numérica para las lecciones heredadas."""
    retos = json.loads((ROOT / 'datos/fisica-retos.json').read_text())
    r = retos.get(topic['id'])
    if not r:
        return ''

    pasos = '\n'.join(f'      <li>{_e(step)}</li>' for step in r['pasos'])
    return (
        '<!-- PHYSICS-PRACTICE -->\n'
        '<section class="ph-practice" id="reto-aplicacion">\n'
        f'  <h3>{_e(r["titulo"])}</h3>\n'
        f'  <p>{_e(r["pregunta"])}</p>\n'
        f'  <form data-ph-answer="{r["respuesta"]}" data-ph-tolerance="{r["tolerancia"]}">\n'
        f'    <label for="ph-respuesta">Tu respuesta en {_e(r["unidad"])}</label>\n'
        '    <div class="ph-number-field">\n'
        '      <input id="ph-respuesta" name="valor" type="text" inputmode="decimal" '
        'required autocomplete="off" aria-describedby="ph-formato">\n'
        '      <button type="submit" class="ph-btn">Comprobar mi respuesta</button>\n'
        '    </div>\n'
        '    <p id="ph-formato" class="ph-input-help">Escribe el número sin separadores de miles. '
        'Puedes usar coma o punto decimal.</p>\n'
        '    <p class="ph-response" data-ph-feedback role="status" aria-live="polite" hidden></p>\n'
        '  </form>\n'
        '  <details>\n'
        '    <summary>Necesito una pista</summary>\n'
        f'    <p>{_e(r["pista"])}</p>\n'
        '  </details>\n'
        '  <details>\n'
        '    <summary>Ver el procedimiento razonado</summary>\n'
        '    <ol>\n'
        f'{pasos}\n'
        '    </ol>\n'
        '  </details>\n'
        '</section>\n'
        '<!-- /PHYSICS-PRACTICE -->\n'
    )


_SUPER = str.maketrans('0123456789-+', '⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺')


def _numero_visible(valor):
    texto = str(valor).strip()
    if 'e' in texto.lower():
        mantisa, exponente = re.split('[eE]', texto)
        if '.' in mantisa:
            mantisa = mantisa.rstrip('0').rstrip('.')
        mantisa = mantisa.replace('.', ',')
        return f'{mantisa} × 10{str(int(exponente)).translate(_SUPER)}'
    if texto.endswith('.0'):
        texto = texto[:-2]
    return texto.replace('.', ',')


def _exercise_html(index, ejercicio):
    eid = ejercicio['id']
    tipo = ejercicio['tipo']
    base = f'ph-ej-{eid}'
    figura_nombre = ejercicio.get('figura')
    svg = figura(figura_nombre) if figura_nombre else ''
    figure_html = (
        f'      <figure class="ph-ej-figura">{svg}</figure>\n' if svg else ''
    )
    if tipo == 'opcion':
        opciones = []
        for i, texto in enumerate(ejercicio['opciones']):
            letra = chr(ord('A') + i)
            opciones.append(
                '          <label class="ph-ej-opcion">'
                f'<input type="radio" name="{base}-op" value="{i}">'
                f'<span class="ph-ej-letra">{letra}</span>'
                f'<span class="ph-ej-texto">{_e(texto)}</span></label>'
            )
        respuesta = str(ejercicio['respuesta'])
        controles = (
            f'        <fieldset class="ph-ej-opciones">\n'
            f'          <legend>Elige una opción</legend>\n'
            + '\n'.join(opciones) + '\n'
            f'        </fieldset>\n'
            f'        <div class="ph-ej-acciones">\n'
            f'          <button type="submit" class="ph-btn">Comprobar respuesta</button>\n'
            f'        </div>\n'
            f'        <p class="ph-response" data-ph-feedback role="status" aria-live="polite" hidden></p>\n'
        )
        extra = ''
        pista = ejercicio.get('pista') or (
            'Repasa la idea central del tema y descarta las opciones que confunden '
            'magnitudes, unidades o condiciones del proceso.'
        )
        correcta = ejercicio['opciones'][ejercicio['respuesta']]
        solucion = (
            f'        <p class="ph-sol-answer"><strong>Opción correcta:</strong> '
            f'{chr(ord("A") + ejercicio["respuesta"])}) {_e(correcta)}</p>\n'
            f'        <p>{_e(ejercicio["explicacion"])}</p>\n'
        )
    else:
        unidad = ejercicio.get('unidad', '')
        label = f'Tu respuesta en {unidad}' if unidad else 'Tu respuesta'
        respuesta = str(ejercicio['respuesta'])
        tolerancia = str(ejercicio.get('tolerancia', 0))
        controles = (
            f'        <label class="ph-ej-label" for="{base}-respuesta">{_e(label)}</label>\n'
            f'        <div class="ph-number-field">\n'
            f'          <input id="{base}-respuesta" name="valor" type="text" inputmode="decimal" '
            f'required autocomplete="off" aria-describedby="{base}-ayuda">\n'
            f'          <button type="submit" class="ph-btn">Comprobar mi respuesta</button>\n'
            f'        </div>\n'
            f'        <p id="{base}-ayuda" class="ph-input-help">Escribe solo el número, '
            f'sin unidad ni separadores de miles. Usa coma o punto decimal; también puedes '
            f'emplear notación científica (por ejemplo, 3,5e-4).</p>\n'
            f'        <p class="ph-response" data-ph-feedback role="status" aria-live="polite" hidden></p>\n'
        )
        extra = f' data-unidad="{_e(unidad)}"'
        pista = ejercicio.get('pista', 'Revisa los datos del enunciado y las unidades antes de sustituir.')
        respuesta_txt = _numero_visible(ejercicio['respuesta'])
        if unidad:
            respuesta_txt += f' {unidad}'
        pasos = ejercicio.get('pasos') or []
        pasos_html = ''
        if pasos:
            pasos_html = (
                '        <ol class="ph-ej-pasos">\n'
                + '\n'.join(f'          <li>{_e(p)}</li>' for p in pasos)
                + '\n        </ol>\n'
            )
        solucion = (
            f'        <p class="ph-sol-answer"><strong>Respuesta:</strong> {_e(respuesta_txt)}</p>\n'
            f'        <p>{_e(ejercicio["explicacion"])}</p>\n'
            f'{pasos_html}'
        )

    data_attrs = (
        f'data-ph-ejercicio data-tipo="{_e(tipo)}" data-respuesta="{_e(respuesta)}"'
        f'{extra}'
        + (f' data-tolerancia="{_e(tolerancia)}"' if tipo == 'numerica' else '')
    )
    return (
        f'    <article class="ph-ejercicio" id="{base}" {data_attrs}>\n'
        f'      <p class="ph-ej-num">Ejercicio {index}</p>\n'
        f'      <p class="ph-ej-enunciado">{_e(ejercicio["enunciado"])}</p>\n'
        f'{figure_html}'
        f'      <form class="ph-ej-form" novalidate>\n'
        f'{controles}'
        f'      </form>\n'
        f'      <details class="ph-ej-pista">\n'
        f'        <summary>Ver una pista</summary>\n'
        f'        <p>{_e(pista)}</p>\n'
        f'      </details>\n'
        f'      <details class="ph-ej-solucion">\n'
        f'        <summary>Ver la solución paso a paso</summary>\n'
        f'{solucion}'
        f'      </details>\n'
        f'    </article>'
    )


def real_practice(topic):
    """Sección «Ejercicios propuestos» con el banco de práctica del tema."""
    ejercicios = _practica_temas().get(topic['id'])
    if not ejercicios:
        return ''
    items = '\n\n'.join(_exercise_html(i, ej) for i, ej in enumerate(ejercicios, 1))
    return (
        '<!-- PHYSICS-EXERCISES -->\n'
        '<section class="ph-practice ph-practice-list" id="ejercicios-propuestos" '
        'aria-labelledby="ejercicios-propuestos-titulo">\n'
        '  <h3 id="ejercicios-propuestos-titulo">Ejercicios propuestos</h3>\n'
        '  <div class="ph-ejercicios">\n'
        f'{items}\n'
        '  </div>\n'
        '</section>\n'
        '<!-- /PHYSICS-EXERCISES -->\n'
    )


def _practice_action(practice):
    if not practice:
        return ''
    return '<a class="ph-hero-practice" href="#evaluacion">¿Entendiste el tema? ↓</a>'


HERO_POINTS = {
    'calorimetria-y-cambios-de-fase': ('Calor sensible', 'Calor latente', 'Curvas de calentamiento'),
    'materia-y-fisica-moderna': ('Modelos de la materia', 'Semivida', 'Evidencia y predicciones'),
    'proyecto-calor-y-energia': ('Transferencia de calor', 'Diseño de una prueba', 'Análisis de datos'),
    'proyecto-ondas-y-campos': ('Ondas y campos', 'Control de variables', 'Medición y conclusiones'),
}


def unwrap_assessment(source):
    return re.sub(r'<!-- PHYSICS-ASSESSMENT-UI -->.*?<!-- /PHYSICS-ASSESSMENT-UI -->\n?',
                  '', source, flags=re.S)


def _legacy_cover(source, slug, practice):
    source = re.sub(r'<!-- PHYSICS-COVER -->.*?<!-- /PHYSICS-COVER -->\n?', '', source, flags=re.S)
    source = re.sub(r'<!-- PHYSICS-HERO-POINTS -->.*?<!-- /PHYSICS-HERO-POINTS -->\n?', '',
                    source, flags=re.S)
    source = re.sub(r'<a class="ph-hero-practice"[^>]*>[^<]*</a>', '', source)
    pattern = r'(<(section|header)\b[^>]*\bclass="((?:v2|p4)-hero(?: [^"]*)?)"[^>]*>)(.*?)(</\2>)'

    def insert(match):
        start, _, classes, content, end = match.groups()
        content = re.sub(
            r'(<nav class="ph-hero-actions"[^>]*>.*?)(</nav>)',
            lambda nav: nav[1] + _practice_action(practice) + nav[2],
            content, count=1, flags=re.S,
        )
        if classes.startswith('p4-hero') and '<div class="ph-hero-copy">' not in content:
            content = '<div class="ph-hero-copy">' + content + '</div>'
        if slug in HERO_POINTS:
            points = ''.join(f'<li>{_e(point)}</li>' for point in HERO_POINTS[slug])
            summary = ('<!-- PHYSICS-HERO-POINTS -->'
                       f'<ul class="ph-hero-points">{points}</ul>'
                       '<!-- /PHYSICS-HERO-POINTS -->')
            content = re.sub(r'(<h1\b[^>]*>.*?</h1>\s*<p\b[^>]*>.*?</p>)',
                             lambda intro: intro[1] + summary, content, count=1, flags=re.S)
        drawing = '<!-- PHYSICS-COVER -->' + portada_visual(slug) + '<!-- /PHYSICS-COVER -->\n'
        return start + content + drawing + end

    return re.sub(pattern, insert, source, count=1, flags=re.S)


def enhance_existing(topic, *, source=None):
    """Acompaña una lección heredada de VirtualLab-3.0 sin tocar su contenido."""
    p = ROOT / topic['ruta']
    s = p.read_text(encoding='utf-8') if source is None else source
    s = unwrap_assessment(s)
    key = topic['id']
    if key not in ENTRADAS:
        return s

    hook, goal, q, answer, task = ENTRADAS[key]
    projects = _project_links(topic)
    s = re.sub(r'<!-- PHYSICS-PROJECT-LINKS -->.*?<!-- /PHYSICS-PROJECT-LINKS -->\n?', '', s, flags=re.S)
    s = re.sub(r'<section class="ph-entry ph-project-links" id="proyectos-aplicaciones">.*?</section>\n?',
               '', s, flags=re.S)

    # Retirar versiones anteriores de los bloques insertados (idempotente).
    s = re.sub(r'<!-- PHYSICS-ENTRY -->.*?<!-- /PHYSICS-ENTRY -->\n?', '', s, flags=re.S)
    s = re.sub(r'<!-- PHYSICS-PRACTICE -->.*?<!-- /PHYSICS-PRACTICE -->\n?', '', s, flags=re.S)
    s = re.sub(r'<!-- PHYSICS-EXERCISES -->.*?<!-- /PHYSICS-EXERCISES -->\n?', '', s, flags=re.S)
    practice = numeric_challenge(topic)
    exercises = real_practice(topic)

    # Localizar las secciones de la página heredada.
    anchors = re.findall(r'<section[^>]+id="([^"]+)"', s)
    theory = next((x for x in ['sec-teoria', 'modelos', 'calorimetria', 'ideas'] if x in anchors),
                  anchors[0] if anchors else '')
    lab = next((x for x in ['sec-sim', 'sec-conv', 'laboratorio-fases', 'modelo-semivida', 'laboratorio-diseno', 'investigacion']
                if x in anchors), '')
    quiz = next((x for x in ['sec-quiz', 'comprueba', 'mi-propuesta'] if x in anchors), '')

    project = theory == 'ideas' and 'mi-propuesta' in anchors
    links = [
        ('mision', 'Pregunta inicial'),
        (theory, 'Explora las ideas' if project else 'Comprende'),
        ('sec-formulas' if 'sec-formulas' in anchors else '', 'Consulta las fórmulas'),
        ('osciloscopio' if 'osciloscopio' in anchors else '', 'Osciloscopio'),
        (lab, 'Doppler' if 'osciloscopio' in anchors else 'Diseña una prueba' if project else 'Experimenta'),
        ('pendulo' if 'pendulo' in anchors else '', 'Péndulo'),
        ('sec-video' if 'sec-video' in anchors else '', 'Mira la clase'),
        (quiz, 'Prepara tu propuesta' if project else 'Ponlo en práctica'),
    ]
    if projects:
        links.append(('proyectos-aplicaciones', 'Proyectos'))
    if not project:
        links.append(('reto-aplicacion', 'Reto en contexto'))
    if exercises:
        links.append(('ejercicios-propuestos', 'Ejercicios propuestos'))

    jump = (
        '<nav class="ph-jump" aria-label="Explora esta lección">'
        + ''.join(f'<a href="#{anchor}">{label}</a>' for anchor, label in links if anchor)
        + '</nav>'
    )

    entry = (
        '<!-- PHYSICS-ENTRY -->\n'
        f'{jump}\n'
        '<section class="ph-entry" id="mision">\n'
        '  <p class="ph-kicker">UNA PREGUNTA PARA EMPEZAR</p>\n'
        f'  <h2>{_e(hook)}</h2>\n'
        f'  <p>{_e(goal)}</p>\n'
        f'  <p><strong>Antes de seguir:</strong> {_e(q)}</p>\n'
        '  <details>\n'
        '    <summary>Piensa tu respuesta y abre la explicación</summary>\n'
        f'    <p>{_e(answer)}</p>\n'
        '  </details>\n'
        f'  <p class="ph-go">Tu misión: {_e(task)}</p>\n'
        '</section>\n'
        '<!-- /PHYSICS-ENTRY -->\n'
    )

    # Insertar la entrada justo antes del primer bloque de contenido.
    pattern = r'<section\b[^>]*\bid="' + re.escape(theory) + r'"'
    match = re.search(pattern, s)
    if match:
        s = s[:match.start()] + entry + s[match.start():]

    if practice or exercises:
        s = s.replace('<nav class="vl-sequence"', practice + exercises + '<nav class="vl-sequence"', 1)
        if practice and '../js/fisica-retos.js' not in s:
            s = s.replace('</head>', '<script defer src="../js/fisica-retos.js"></script></head>')
        if exercises and '../js/fisica-practica.js' not in s:
            s = s.replace('</head>', '<script defer src="../js/fisica-practica.js"></script></head>')

    if '../css/fisica-lab.css' not in s:
        s = s.replace(
            '</head>',
            '<link rel="stylesheet" href="../css/fisica-lab.css?v=20261219">\n</head>',
        )
    if 'ph-legacy' not in s:
        s = s.replace('class="vl-migrated"', 'class="vl-migrated ph-legacy"')
    if projects:
        destination = re.search(
            r'<section\b[^>]*\bid="(?:sec-tips|consejos|errores|sec-quiz|comprueba|mi-propuesta|reto-aplicacion)"',
            s,
        )
        start = destination.start() if destination else s.index('</main>')
        s = s[:start] + projects + s[start:]
        catalog_url = '../ciencias/aplicaciones/index.html?materia=fisica#temas'
        s = re.sub(
            r'href="proyecto-(?:calor-y-energia|ondas-y-campos)\.html"(?=[^>]*>(?:🛠️ )?(?:Proyectos e investigación|Investigar un proyecto))',
            f'href="{catalog_url}"', s
        )
    return _legacy_cover(s, key, exercises)


def build_physics(topics, page, trail, write):
    """Genera las lecciones de Física y acompaña las heredadas."""
    lessons = json.loads((ROOT / 'datos/fisica-lecciones.json').read_text())
    for t in topics:
        if t['area'] != 'fisica':
            continue
        if t['id'] in lessons:
            write(ROOT / t['ruta'], render(t, lessons[t['id']], page, trail))
        elif 'origen' in t:
            path = ROOT / t['ruta']
            original = path.read_text(encoding='utf-8')
            write(path, enhance_existing(t, source=original))
