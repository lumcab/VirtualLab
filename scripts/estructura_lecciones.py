"""Completa bloques comunes usando el contenido y las anclas de cada lección."""

from html import escape, unescape
from html.parser import HTMLParser
from pathlib import Path
import json
import re

from fisica import render_video, video_embed

ROOT = Path(__file__).resolve().parents[1]
REFUERZO = json.loads((ROOT / 'datos/refuerzo-temas.json').read_text())
RECURSOS = json.loads((ROOT / 'datos/recursos-interactivos.json').read_text())
NOVENO_PROJECTS = json.loads((ROOT / 'datos/proyectos-de-noveno.json').read_text())
NOVENO_ROUTES = json.loads((ROOT / 'datos/noveno.json').read_text())
SEXTO_PROJECTS = json.loads((ROOT / 'datos/proyectos-de-sexto.json').read_text())
SUBJECT_ROUTES = json.loads((ROOT / 'datos/rutas-por-grado.json').read_text())
GRADE_PRACTICE = json.loads((ROOT / 'datos/practica-por-grado.json').read_text())
SEXTO_SUBJECTS = {slug: subject for subject in ('matematicas', 'geometria', 'estadistica')
                  for slug in SUBJECT_ROUTES[subject]['sexto']}
LESSON_TITLES = {topic['id']: topic['titulo']
                 for topic in json.loads((ROOT / 'datos/catalogo.json').read_text())['temas']}

SEQUENCE = re.compile(r'<nav\b[^>]*\bclass="[^"]*\b(?:vl-sequence|n9-next)\b[^"]*"[^>]*>.*?</nav>', re.S)
MAP = re.compile(r'<nav\b[^>]*\bclass="[^"]*\b(?:ph-jump|vl-study-jump|n9-jump|science-jump|nl-jump)\b[^"]*"[^>]*>.*?</nav>', re.S)
FOOTER = re.compile(r'<footer\b[^>]*>.*?</footer>', re.S)
QUESTION_RENDER = re.compile(
    r'''(?P<line>(?:document\.getElementById\(['"]qText['"]\)|\$\(['"]qText['"]\)|qText|els\.q)'''
    r'''\.(?:textContent|innerHTML)\s*=\s*(?P<question>\w+(?:\[\w+\])?)\.q\s*;)'''
)
FOOTER_TEXT = (
    '<footer class="vl-footer">\n'
    '      <div><strong>VirtualLab</strong>'
    '<p>Docente Luis Miguel Cabrera · I. E. Paulo VI · Huila, Colombia</p></div>\n'
    '      <a href="#arriba">Volver arriba <span aria-hidden="true">↑</span></a>\n'
    '    </footer>'
)
MAP_LABELS = {
    'mision': 'Pregunta inicial', 'pregunta': 'Pregunta inicial',
    'sec-teoria': 'Conceptos', 'conceptos': 'Conceptos', 'ideas': 'Conceptos',
    'sec-formulas': 'Fórmulas', 'formulas': 'Fórmulas',
    'laboratorio': 'Experimenta', 'sec-sim': 'Experimenta', 'sec-sim-2': 'Otra práctica',
    'laboratorio-diseno': 'Prueba tu diseño',
    'laboratorio-coordenadas': 'Mueve las coordenadas',
    'laboratorio-giro': 'Prueba otros giros',
    'laboratorio-comparacion-decimal': 'Compara más decimales',
    'osciloscopio': 'Osciloscopio', 'mesa-interactiva': 'Mesa interactiva',
    'sec-video': 'Video', 'video': 'Video',
    'recurso-avanzado': 'Recurso avanzado', 'sec-phet': 'PhET', 'sec-juegos': 'Juegos',
    'proyecto-relacionado': 'Proyecto',
    'proyectos-aplicaciones': 'Proyectos',
    'consejos': 'Consejos', 'sec-tips': 'Consejos', 'errores': 'Errores comunes',
    'practica': 'Ponlo a prueba', 'sec-quiz': 'Ponlo a prueba',
    'ejercicios-propuestos': 'Ejercicios propuestos',
    'evaluacion': '¿Entendiste el tema?',
}
QUIZ_TARGETS = (
    'reto', 'practica', 'sec-quiz', 'comprueba', 'ejercicios-propuestos', 'reto-aplicacion',
)


class Sections(HTMLParser):
    """Ubica las secciones sin reescribir sus controles ni el HTML interno."""

    def __init__(self, source):
        super().__init__()
        self.offsets = [0, *(m.end() for m in re.finditer('\n', source))]
        self.stack = []
        self.div_stack = []
        self.div_elements = []
        self.spans = {}
        self.feed(source)
        self.close()

    def position(self):
        line, col = self.getpos()
        return self.offsets[line - 1] + col

    def handle_starttag(self, tag, attrs):
        if tag == 'section':
            self.stack.append((dict(attrs).get('id'), self.position()))
        elif tag == 'div':
            attributes = dict(attrs)
            self.div_stack.append((attributes.get('id'), self.position(), attributes))

    def handle_endtag(self, tag):
        if tag == 'section' and self.stack:
            anchor, start = self.stack.pop()
            if anchor:
                self.spans[anchor] = (start, self.position() + len('</section>'))
        elif tag == 'div' and self.div_stack:
            anchor, start, attributes = self.div_stack.pop()
            end = self.position() + len('</div>')
            if anchor == 'practica':
                self.spans[anchor] = (start, end)
            self.div_elements.append((start, end, attributes))


def resource_block(slug):
    resource = RECURSOS.get(slug)
    if not resource:
        return ''
    label, url, task, player = map(escape, resource)
    if player.startswith('geogebra:'):
        app = player.split(':', 1)[1]
        embedded = (
            f'<div class="vl-simulation-frame" data-geogebra-app="{app}" role="region" aria-label="{label}">'
            '<p role="status">La calculadora se carga al llegar a esta sección.</p></div>'
        )
    else:
        embedded = (
            f'<iframe class="vl-simulation-frame" title="{label}" src="{player}" loading="lazy" '
            'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>'
        )
    return (
        '<section class="vl-topic-support" id="recurso-avanzado">'
        '<h2>Simulación avanzada</h2>'
        f'<p>{task}</p>{embedded}'
        f'<p><a href="{url}" target="_blank" rel="noopener">Abrir {label} en otra pestaña ↗</a></p>'
        '</section>\n'
    )


def _refresh_embedded_resource(source, slug):
    existing = Sections(source).spans.get('recurso-avanzado')
    if existing and slug in RECURSOS:
        start, end = existing
        source = source[:start] + resource_block(slug).rstrip() + source[end:]
    if 'data-geogebra-app=' in source and '../js/recursos-interactivos.js' not in source:
        source = source.replace('</head>',
                                '<script defer src="../js/recursos-interactivos.js"></script>\n</head>', 1)
    return source


VIDEO_ID = re.compile(r'^[A-Za-z0-9_-]{11}$')
VIDEO_ID_PATTERNS = (
    re.compile(r"ytLoadEmbed\(['\"]([A-Za-z0-9_-]{11})['\"]\)"),
    re.compile(r'ytimg\.com/vi/([A-Za-z0-9_-]{11})/'),
    re.compile(r'youtube(?:-nocookie)?\.com/embed/([A-Za-z0-9_-]{11})'),
    re.compile(r'youtu\.be/([A-Za-z0-9_-]{11})'),
    re.compile(r'youtube\.com/watch\?v=([A-Za-z0-9_-]{11})'),
    re.compile(r'data-video-id=["\']([A-Za-z0-9_-]{11})["\']'),
)


SCIENCE_PROJECTS = {
    'transmision-de-la-herencia': {
        'subject': 'biologia',
        'title': 'Un cuadro de Punnett familiar',
        'question': '¿Cómo predecir la proporción de rasgos en una descendencia hipotética a partir de los genotipos de dos progenitores?',
        'materials': 'Fichas de dos colores, papel cuadriculado y marcadores.',
        'steps': [
            'Elige un rasgo con dos alelos, por ejemplo A dominante y a recesivo, y representa cada alelo con una ficha.',
            'Simula los cruces AA × aa, Aa × Aa y Aa × aa. Escribe los gametos y completa el cuadro de Punnett.',
            'Realiza al menos 50 extracciones al azar para simular descendientes y compara las frecuencias con las proporciones esperadas.',
        ],
        'delivery': 'Cuadros de Punnett, tabla de resultados, cálculo de frecuencias y explicación de la variación por azar.',
    },
    'origen-y-evolucion-de-la-vida': {
        'subject': 'biologia',
        'title': 'Línea de tiempo de las evidencias evolutivas',
        'question': '¿Qué evidencias apoyan la idea de ancestro común y cómo se relacionan entre sí?',
        'materials': 'Cartulina, fichas o tarjetas y fuentes escolares confiables.',
        'steps': [
            'Investiga tres tipos de evidencia: fósiles, homologías anatómicas y comparación de secuencias de ADN.',
            'Elabora una línea de tiempo o mapa conceptual que muestre qué aporta cada evidencia y una limitación de cada una.',
            'Explica con un ejemplo cómo varias evidencias juntas fortalecen una explicación científica.',
        ],
        'delivery': 'Línea de tiempo o mapa, tabla de evidencias y limitaciones, y conclusión argumentada con fuentes.',
    },
    'taxonomia-y-clasificacion': {
        'subject': 'biologia',
        'title': 'Clave taxonómica del patio escolar',
        'question': '¿Cómo construir una clave sencilla para identificar organismos observados en el colegio?',
        'materials': 'Libreta, lupa si está disponible, guía de organismos y cinta para marcar.',
        'steps': [
            'Observa al menos seis organismos o señales de ellos sin capturarlos ni dañarlos.',
            'Elige rasgos observables y construye una clave dicotómica de cuatro pasos con preguntas excluyentes.',
            'Clasifica los organismos con ayuda de fuentes y explica qué dato adicional pedirías para mayor precisión.',
        ],
        'delivery': 'Clave dicotómica, fichas de los organismos y explicación de las decisiones de clasificación.',
    },
    'distribucion-de-los-seres-vivos': {
        'subject': 'biologia',
        'title': 'Mapa de distribución de un organismo local',
        'question': '¿Qué factores explican que una especie aparezca en unos lugares del municipio y no en otros?',
        'materials': 'Mapa o croquis del municipio, cuaderno y fuentes locales confiables.',
        'steps': [
            'Elige una planta o animal nativo y registra en un mapa los sitios donde has observado indicios de su presencia.',
            'Relaciona la distribución con agua, temperatura, relieve, suelo y actividades humanas.',
            'Propón una explicación y una acción de conservación; señala qué datos adicionales necesitarías.',
        ],
        'delivery': 'Mapa de registros, tabla de factores ambientales y explicación con límites de la evidencia.',
    },
    'soluciones': {
        'subject': 'quimica',
        'title': 'Preparar y comparar una solución escolar',
        'question': '¿Cómo preparar una solución y comprobar que el soluto sigue presente aunque ya no se vea?',
        'materials': 'Vaso transparente, agua, sal o azúcar, cuchara, balanza o cucharas medidas y etiquetas.',
        'steps': [
            'Prepara dos mezclas con la misma cantidad de agua y distinta cantidad de soluto, siguiendo las indicaciones del docente.',
            'Observa solubilidad, tiempo de disolución y apariencia; explica por qué la mezcla homogénea conserva la masa del soluto.',
            'Compara una mezcla saturada y otra diluida y propone cómo separar el soluto sin dañar los materiales.',
        ],
        'delivery': 'Etiquetas, tabla comparativa de mezclas, explicación de solución saturada y propuesta de separación segura.',
    },
    'concentracion-de-soluciones': {
        'subject': 'quimica',
        'title': 'Comparar concentraciones en etiquetas cotidianas',
        'question': '¿Cómo interpretar el porcentaje o la concentración de productos de uso diario?',
        'materials': 'Etiquetas o envases limpios de productos de aseo o alimentos y calculadora.',
        'steps': [
            'Selecciona tres etiquetas que indiquen concentración o porcentaje y anota la unidad exacta.',
            'Explica qué significa cada expresión y calcula cuánto soluto habría en una cantidad hipotética de solución.',
            'Compara los productos y escribe una recomendación de uso seguro y responsable.',
        ],
        'delivery': 'Tabla de concentraciones, cálculos con unidades y recomendación basada en la etiqueta.',
    },
    'acidos-y-bases': {
        'subject': 'quimica',
        'title': 'Escala de pH de sustancias cotidianas',
        'question': '¿Cómo clasificar sustancias de uso cotidiano como ácidas, básicas o neutras a partir de datos de pH?',
        'materials': 'Papel o tabla de datos de pH de sustancias hipotéticas o de uso seguro en el hogar.',
        'steps': [
            'Reúne datos de pH de sustancias comunes como vinagre, agua, bicarbonato y limpiadores, sin mezclarlos.',
            'Ubica cada valor en una escala de 0 a 14 y clasifica la sustancia como ácida, neutra o básica.',
            'Explica por qué cambiar una unidad de pH representa un cambio de diez veces en la concentración de iones H⁺.',
        ],
        'delivery': 'Escala de pH rotulada, tabla de sustancias, explicación de la escala logarítmica y medidas de seguridad.',
    },
    'introduccion-a-la-quimica-inorganica': {
        'subject': 'quimica',
        'title': 'Catálogo de compuestos inorgánicos del hogar',
        'question': '¿Qué funciones inorgánicas aparecen en productos de uso cotidiano y cómo reconocerlas por su fórmula?',
        'materials': 'Etiquetas de productos, tarjetas y tabla periódica.',
        'steps': [
            'Busca en etiquetas al menos cuatro compuestos inorgánicos e anota fórmulas y usos.',
            'Clasifica cada uno como óxido, hidróxido, ácido o sal y revisa sus cargas o números de oxidación.',
            'Elabora una ficha de seguridad y uso responsable para cada compuesto elegido.',
        ],
        'delivery': 'Catálogo con fórmula, nombre, función inorgánica, uso y precauciones; verificación de cargas.',
    },
}


def _science_project_block(slug):
    project = SCIENCE_PROJECTS.get(slug)
    if not project:
        return ''
    steps = ''.join(f'<li>{escape(step)}</li>' for step in project['steps'])
    subject = project['subject']
    return (
        '<section class="vl-topic-support" id="proyecto-relacionado">'
        '<h2>Proyectos e investigación</h2>'
        f'<h3>{escape(project["title"])}</h3><p>{escape(project["question"])}</p>'
        f'<p><strong>Materiales.</strong> {escape(project["materials"])}</p>'
        f'<ol>{steps}</ol><p><strong>Entrega.</strong> {escape(project["delivery"])}</p>'
        f'<p><a href="../ciencias/aplicaciones/index.html?materia={subject}#temas">'
        'Ver el catálogo de proyectos del área →</a></p></section>\n'
    )


def _add_science_project(source, slug):
    if slug not in SCIENCE_PROJECTS or 'id="proyecto-relacionado"' in source:
        return source
    section = Sections(source).spans
    anchor = next((key for key in ('consejos', 'errores', 'ejercicios-propuestos') if key in section), None)
    if not anchor:
        return source
    start = section[anchor][0]
    return source[:start] + _science_project_block(slug) + source[start:]


def _video_title(fragment, fallback='Video explicativo'):
    """Obtiene un título legible del reproductor anterior sin conservar etiquetas."""
    match = (re.search(r'<iframe\b[^>]*\btitle="([^"]*)"', fragment, re.I | re.S)
             or re.search(r'<img\b[^>]*\balt="([^"]*)"', fragment, re.I | re.S))
    title = match.group(1) if match else ''
    if not title.strip():
        match = re.search(
            r'class="[^"]*yt-title-bar[^"]*"[^>]*>(.*?)</(?:div|span)>',
            fragment, re.I | re.S,
        )
        if match:
            title = re.sub(r'<[^>]+>', ' ', match.group(1))
    title = re.sub(r'\s+', ' ', unescape(title)).strip()
    return title or fallback


def _find_video_id(fragment, preferred=''):
    if VIDEO_ID.fullmatch(preferred or ''):
        return preferred
    for pattern in VIDEO_ID_PATTERNS:
        match = pattern.search(fragment)
        if match:
            return match.group(1)
    return ''


def _normalize_video_embeds(source):
    """Unifica las vistas previas de video sin perder el acceso directo."""
    candidates = []
    for start, end, attrs in Sections(source).div_elements:
        classes = attrs.get('class', '').split()
        if (('ph-video-wrap' in classes and attrs.get('data-video-id'))
                or 'yt-player-wrap' in classes or 'nl-player' in classes):
            candidates.append((start, end, attrs))
    # Conserva solo el contenedor exterior de cada bloque de video.
    outermost = []
    last_end = -1
    for candidate in sorted(candidates, key=lambda item: item[0]):
        if candidate[0] < last_end:
            continue
        outermost.append(candidate)
        last_end = candidate[1]

    for start, end, attrs in sorted(outermost, reverse=True):
        classes = attrs.get('class', '').split()
        fragment = source[start:end]
        if 'data-video-preview' in fragment:
            continue
        if 'ph-video-wrap' in classes:
            video_id = _find_video_id(fragment, attrs.get('data-video-id', ''))
            if not video_id:
                continue
            replacement = video_embed(video_id, _video_title(fragment))
        elif 'yt-player-wrap' in classes:
            video_id = _find_video_id(fragment)
            if not video_id:
                continue
            title = _video_title(fragment)
            replacement = (
                f'{video_embed(video_id, title)}\n'
                '<div class="ph-video-access">\n'
                f'  <a class="ph-btn" href="https://www.youtube.com/watch?v={video_id}" '
                'target="_blank" rel="noopener">Abrir video en YouTube ↗</a>\n'
                '  <p>El reproductor está integrado en la lección. Si no carga, abre el video '
                'en YouTube. Necesitas conexión a internet.</p>\n'
                '</div>'
            )
        else:
            video_id = _find_video_id(fragment, attrs.get('data-video-id', ''))
            if not video_id:
                continue
            title = _video_title(fragment)
            replacement = f'<div class="nl-player">{video_embed(video_id, title)}</div>'
        source = source[:start] + replacement + source[end:]
    return source


def _ensure_video_assets(source):
    if 'ph-video-wrap' in source and 'fisica-lab.css' not in source:
        source = source.replace(
            '</head>',
            '<link rel="stylesheet" href="../css/fisica-lab.css">\n</head>',
            1,
        )
    if 'data-video-preview' in source and '../js/fisica-video.js' not in source:
        source = source.replace(
            '</head>',
            '<script defer src="../js/fisica-video.js"></script>\n</head>',
            1,
        )
    return source


def _add_refuerzo(source, slug):
    sections = Sections(source).spans
    sequence = SEQUENCE.search(source)
    quiz = min((sections[key][0] for key in QUIZ_TARGETS if key in sections),
               default=sequence.start() if sequence else source.index('</main>'))
    # Las prácticas que usan un contenedor DIV deben conservarlo alrededor del formulario.
    practice = re.search(r'<div\b[^>]*\bid="practica"[^>]*>', source)
    if practice:
        quiz = min(quiz, practice.start())

    video = next((sections[key] for key in ('video', 'sec-video') if key in sections), None)
    advanced = resource_block(slug) if not sections.keys() & {
        'recurso-avanzado', 'sec-phet', 'sec-juegos'
    } else ''
    if advanced and not video:
        advanced = ''
    if advanced and video:
        for anchor in ('proyecto-relacionado', 'consejos'):
            if anchor in sections and video[1] < sections[anchor][0]:
                quiz = min(quiz, sections[anchor][0])
    blocks = ''
    if slug in REFUERZO:
        video_id, title, tip, error, *_ = REFUERZO[slug]
        if not video and video_id:
            blocks += render_video(
                {'id': video_id, 'titulo': title, 'descripcion': 'Recurso externo para repasar el tema.'},
                title,
            ) + '\n'
            advanced = resource_block(slug)
        blocks += advanced
        if tip and 'consejos' not in sections:
            blocks += _study_note('consejos', 'Consejos para recordar', tip)
        if error and 'errores' not in sections:
            blocks += _study_note('errores', 'Errores comunes', error)
    else:
        blocks += advanced

    if not blocks:
        return source
    marker = re.search(r'<!-- PHYSICS-(?:PRACTICE|EXERCISES) -->\s*$', source[:quiz])
    if marker:
        quiz = marker.start()
    source = source[:quiz] + blocks + source[quiz:]
    if '../css/fisica-lab.css' not in source and 'ph-video-section' in blocks:
        source = source.replace('</head>',
                                '<link rel="stylesheet" href="../css/fisica-lab.css">\n</head>', 1)
    if 'ph-video-section' in blocks and '../js/fisica-video.js' not in source:
        source = source.replace('</head>',
                                '<script defer src="../js/fisica-video.js"></script>\n</head>', 1)
    return source


def _add_formulas(source, slug):
    notes = REFUERZO.get(slug, [])
    if len(notes) < 5 or 'id="formulas"' in source or 'id="sec-formulas"' in source:
        return source
    sections = Sections(source).spans
    lab = next((sections[key] for key in (
        'mesa-interactiva', 'laboratorio', 'sec-sim', 'laboratorio-fases', 'modelo-semivida', 'sec-conv',
        'laboratorio-diseno',
    ) if key in sections), None)
    if not lab:
        return source
    formula, criteria, *title = map(escape, notes[4])
    heading = title[0] if title else 'Fórmulas del tema'
    block = (
        f'<section class="vl-topic-support" id="formulas"><h2>{heading}</h2>'
        f'<p class="vl-guide-formula">{formula}</p><p>{criteria}</p></section>\n'
    )
    start, _ = lab
    return source[:start] + block + source[start:]


def _study_note(anchor, title, text):
    return (f'<section class="vl-topic-support" id="{anchor}">'
            f'<h2>{title}</h2><p>{escape(text)}</p></section>\n')


PROJECT_TRIALS = {
    'proyecto-calor-y-energia': (
        'Compara dos diseños para una prueba sobre vasos con y sin funda térmica.',
        [('Misma cantidad y temperatura inicial', 'Puedes comparar la diferencia debida a la funda si mantienes también el tipo de vaso y los tiempos de medida.'),
         ('Distintas cantidades de agua', 'La cantidad de agua también influye en cuánto se enfría. Usa el mismo volumen para atribuir mejor la diferencia a la funda.'),
         ('Mide un vaso cada minuto y el otro solo al final', 'Puedes comparar la medida final si coincide el tiempo, pero necesitas los mismos intervalos para comparar cómo cambian las dos curvas.')],
    ),
    'proyecto-ondas-y-campos': (
        'Compara diseños para estudiar cómo distintos materiales atenúan una señal sonora.',
        [('Misma distancia y mismo ajuste de la fuente', 'Si el montaje se mantiene igual y solo cambia el material, la comparación permite contrastar su efecto.'),
         ('Micrófono más lejos del segundo material', 'La distancia se suma al efecto del material. Coloca el micrófono en la misma posición para que la comparación tenga sentido.'),
         ('Una lectura por material', 'Un ruido de fondo podría alterar el resultado. Repite la prueba y compara qué tanto varían las lecturas.')],
    ),
}


def _add_project_lab(source, slug):
    if slug not in PROJECT_TRIALS or 'id="laboratorio-diseno"' in source:
        return source
    sections = Sections(source).spans
    location = next((sections[key][0] for key in ('video', 'sec-video', 'investigacion')
                     if key in sections), None)
    if location is None:
        return source
    prompt, cases = PROJECT_TRIALS[slug]
    choices = ''.join(f'<details name="diseno"><summary>{escape(choice)}</summary>'
                      f'<p>{escape(result)}</p></details>' for choice, result in cases)
    block = (
        '<section class="vl-topic-support" id="laboratorio-diseno" data-vl-laboratory>'
        '<h2>Compara diseños de investigación</h2>'
        f'<p>{escape(prompt)} Predice qué información obtendrías en cada caso.</p>'
        f'<div class="vl-guide-cases">{choices}</div></section>\n'
    )
    return source[:location] + block + source[location:]


def _order_resources(source):
    sections = Sections(source).spans
    video = sections.get('video') or sections.get('sec-video')
    if not video:
        return source
    activity = sections.get('prueba')
    if activity and video[1] <= activity[0]:
        start, end = activity
        marker = re.search(r'<!-- 4\. Investiga -->\s*$', source[:start])
        if marker:
            start = marker.start()
        source = (source[:video[0]] + source[start:end] + '\n'
                  + source[video[0]:start] + source[end:])
        sections = Sections(source).spans
        video = sections.get('video') or sections['sec-video']

    phet = sections.get('sec-phet')
    if phet and phet[1] <= video[0]:
        start, end = phet
        source = source[:start] + source[end:video[1]] + '\n' + source[start:end] + source[video[1]:]
        sections = Sections(source).spans

    project = sections.get('proyecto-relacionado')
    advice = sections.get('consejos') or sections.get('errores')
    advanced = sections.get('recurso-avanzado') or sections.get('sec-phet')
    preceding = advanced or video
    if project and advice and preceding[1] <= advice[0] < project[0]:
        start, end = project
        destination = advice[0]
        source = (source[:destination] + source[start:end] + '\n'
                  + source[destination:start] + source[end:])
    return source


def _order_map(source):
    existing = MAP.search(source)
    if not existing:
        return source
    links = dict(re.findall(r'<a href="#([^"]+)">(.*?)</a>', existing[0], flags=re.S))
    ids = {
        anchor: match.start()
        for match in re.finditer(r'<[a-z][^>]*\bid="([^"]+)"[^>]*>', source)
        if (anchor := match[1]) in links or anchor in MAP_LABELS
    }
    if 'osciloscopio' in ids:
        links['sec-sim'] = 'Doppler'
    links.update({key: label for key, label in MAP_LABELS.items() if key in ids and key not in links})
    if 'evaluacion' in ids:
        for key in ('sec-quiz', 'reto', 'comprueba', 'ejercicios-propuestos', 'reto-aplicacion', 'practica'):
            links.pop(key, None)
    ordered = ''.join(f'<a href="#{key}">{links[key]}</a>'
                      for key in sorted(links.keys() & ids.keys(), key=ids.__getitem__))
    return source[:existing.start()] + existing[0].split('>', 1)[0] + '>' + ordered + '</nav>' + source[existing.end():]


def _split_tips(source):
    tips = Sections(source).spans.get('sec-tips')
    if not tips or 'id="errores"' in source:
        return source
    start, end = tips
    section = source[start:end]
    errors = re.search(r'<div\b[^>]*>\s*❌\s*Errores frecuentes[^<]*</div>', section)
    if not errors:
        return source
    advice = section[:errors.start()].replace('Tips y errores', 'Consejos')
    advice = re.sub(r'(<h2\b[^>]*>).*?(</h2>)', r'\1Consejos para recordar\2',
                    advice, count=1, flags=re.S)
    content = section[errors.end():]
    return (source[:start] + advice.rstrip() + '\n</section>\n'
            '<section class="v2-section v2-wrap anim-scroll ph-common-errors" id="errores">\n'
            '  <h2 class="v2-sec-title">Errores comunes y mitos</h2>\n'
            + content.lstrip('\n') + source[end:])


def _position_physics_projects(source):
    sections = Sections(source).spans
    project = re.search(r'<!-- PHYSICS-PROJECT-LINKS -->.*?<!-- /PHYSICS-PROJECT-LINKS -->\n?',
                        source, flags=re.S)
    if not project:
        return source
    advanced = sections.get('recurso-avanzado') or sections.get('sec-phet')
    if advanced and project.start() < advanced[1]:
        source = (source[:project.start()].rstrip() + '\n' + source[project.end():advanced[1]] + '\n'
                  + project[0] + source[advanced[1]:].lstrip('\n'))
    sections = Sections(source).spans
    projects = sections.get('proyectos-aplicaciones')
    proposal = sections.get('mi-propuesta')
    if projects and proposal:
        start, end = proposal
        destination = projects[1]
        if end <= projects[0]:
            source = (source[:start] + source[end:destination] + '\n' + source[start:end]
                      + source[destination:])
        elif destination < start and source[destination:start].strip():
            source = (source[:destination] + '\n' + source[start:end] + '\n'
                      + source[destination:start] + source[end:])
    return source


def _assessment_ui(markup):
    return f'<!-- PHYSICS-ASSESSMENT-UI -->{markup}<!-- /PHYSICS-ASSESSMENT-UI -->\n'


def _group_assessment(source, *, school_math=False, exercise='', practice_primary=False):
    if 'id="evaluacion"' in source:
        return source
    sections = Sections(source).spans
    blocks = {}
    main_keys = ('reto-aplicacion', 'ejercicios-propuestos')
    quick_keys = ('sec-quiz', 'reto', 'comprueba')
    if practice_primary:
        main_keys += ('practica',)
    elif school_math:
        quick_keys += ('practica',)
    for anchor in (*main_keys, *quick_keys):
        if anchor not in sections:
            continue
        start, end = sections[anchor]
        marker = {'reto-aplicacion': 'PHYSICS-PRACTICE', 'ejercicios-propuestos': 'PHYSICS-EXERCISES'}.get(anchor)
        if marker:
            match = re.search(rf'<!-- {marker} -->.*?<!-- /{marker} -->\n?', source, re.S)
            if match:
                start, end = match.span()
        blocks[anchor] = (start, end, source[start:end].strip())
    if not blocks:
        return source
    for start, end, _ in sorted(blocks.values(), reverse=True):
        source = source[:start].rstrip() + '\n' + source[end:].lstrip('\n')
    sequence = SEQUENCE.search(source)
    position = sequence.start() if sequence else source.index('</main>')
    main = exercise + '\n'.join(blocks[key][2] for key in main_keys if key in blocks)
    quick = '\n'.join(blocks[key][2] for key in quick_keys if key in blocks)
    if main and quick:
        quick = (_assessment_ui('<details class="ph-optional-review"><summary>Preguntas de repaso opcionales</summary>')
                 + quick + '\n' + _assessment_ui('</details>'))
    theme = ' vl-topic-support' if school_math else ''
    opening = _assessment_ui(
        f'<section class="ph-entry ph-assessment{theme}" id="evaluacion" aria-labelledby="evaluacion-titulo">\n'
        '<h2 id="evaluacion-titulo">¿Entendiste el tema?</h2>\n'
        '<p>Intenta cada ejercicio. Abre una pista si la necesitas y luego compara tu razonamiento con la solución.</p>\n'
    )
    return (source[:position].rstrip() + '\n' + opening + main + '\n' + quick + '\n'
            + _assessment_ui('</section>') + source[position:])


def _math_project_card(project, grade=''):
    steps = ''.join(f'<li>{escape(step)}</li>' for step in project['pasos'])
    title = f'{grade} · {project["titulo"]}' if grade else project['titulo']
    return (
        '<details class="vl-noveno-project">'
        f'<summary>{escape(title)}</summary>'
        f'<p>{escape(project["pregunta"])}</p>'
        f'<p><strong>Materiales.</strong> {escape(project["materiales"])}</p>'
        f'<ol>{steps}</ol><p><strong>Entrega.</strong> {escape(project["entrega"])}</p></details>\n'
    )


def _math_project(source, slug, subject):
    projects = [(grade, data[slug]) for grade, data in (
        ('Sexto', SEXTO_PROJECTS), ('Noveno', NOVENO_PROJECTS),
    ) if slug in data]
    block = (
        '<section class="vl-topic-support" id="proyecto-relacionado"><h2>Proyectos e investigación</h2>\n'
        + ''.join(_math_project_card(project, grade if len(projects) > 1 else '') for grade, project in projects)
        + f'<a href="../areas/matematicas/aplicaciones.html#{subject}">Ver el catálogo de proyectos del área →</a>'
        '</section>\n'
    )
    sections = Sections(source).spans
    if 'proyecto-relacionado' in sections:
        start, end = sections['proyecto-relacionado']
        return source[:start] + block.rstrip() + source[end:]
    keys = ('sec-tips', 'consejos', 'errores', 'evaluacion', 'ejercicios-propuestos', 'sec-quiz', 'practica')
    start = min(sections[key][0] for key in keys if key in sections)
    return source[:start] + block + source[start:]


def _math_exercise(project, *, grade='', anchor=''):
    if 'ejercicio' not in project:
        return ''
    question, choices, hint, steps = project['ejercicio']
    options = ''.join(f'<li>{escape(choice)}</li>' for choice in choices)
    solution = ''.join(f'<li>{escape(step)}</li>' for step in steps)
    ident = f' id="{escape(anchor)}"' if anchor else ''
    return (
        f'<article class="vl-noveno-exercise"{ident}>'
        f'<h3>Ejercicio con contexto{(" · " + grade if grade else "")}</h3><p>{escape(question)}</p>'
        f'<ol type="A">{options}</ol>'
        f'<details><summary>Ver una pista</summary><p>{escape(hint)}</p></details>'
        f'<details><summary>Ver la solución paso a paso</summary><ol>{solution}</ol></details></article>\n'
    )


def _add_grade_practice(source, slug):
    practice = GRADE_PRACTICE.get(slug)
    if not practice:
        return source
    marker = r'<!-- PRACTICA-POR-GRADO -->.*?<!-- /PRACTICA-POR-GRADO -->\n'
    source = re.sub(marker, '', source, flags=re.S)
    location = Sections(source).spans['evaluacion'][1] - len('</section>')
    grades = {'septimo': 'Séptimo', 'octavo': 'Octavo', 'noveno': 'Noveno', 'undecimo': 'Undécimo'}
    exercises = ''.join(
        _math_exercise({'ejercicio': question}, grade=grades[grade], anchor=f'practica-{grade}')
        for grade, question in practice.items()
    )
    return (source[:location] + '<!-- PRACTICA-POR-GRADO -->\n' + exercises
            + '<!-- /PRACTICA-POR-GRADO -->\n' + source[location:])


def _noveno_navigation(source, slug):
    paths = {key: Path(entry[0]).name for key, entry in NOVENO_ROUTES['existing'].items()}
    titles = {key: entry[1] for key, entry in NOVENO_ROUTES['existing'].items()}
    for lesson in NOVENO_ROUTES['lessons']:
        paths[lesson['id']] = Path(lesson['path']).name
        titles[lesson['id']] = lesson['title']
    for subject, periods in NOVENO_ROUTES['routes']:
        topics = [key for _, keys in periods for key in keys]
        if slug in topics:
            break
    index = topics.index(slug)
    links = []
    if index:
        before = topics[index - 1]
        links.append(f'<a href="{escape(paths[before])}"><small>← Tema anterior de Noveno</small>{escape(titles[before])}</a>')
    links.append(f'<a href="index.html#noveno"><small>↑ Temas de Noveno</small>{escape(subject["title"])}</a>')
    if index + 1 < len(topics):
        after = topics[index + 1]
        links.append(f'<a href="{escape(paths[after])}"><small>Siguiente tema de Noveno →</small>{escape(titles[after])}</a>')
    route = '<nav class="vl-sequence vl-noveno-route" aria-label="Continuar en Noveno">' + ''.join(links) + '</nav>'
    existing = SEQUENCE.search(source)
    if not existing:
        return source, subject['id']
    if 'vl-noveno-route' in existing[0]:
        return source[:existing.start()] + route + source[existing.end():], subject['id']
    if 'ejercicio' in NOVENO_PROJECTS[slug]:
        route += ('\n<details class="vl-topic-support"><summary>Otras rutas de la materia</summary>'
                  + existing[0] + '</details>')
    return source[:existing.start()] + route + source[existing.end():], subject['id']


def _sexto_navigation(source, slug, subject):
    route = SUBJECT_ROUTES[subject]['sexto']
    position = route.index(slug)
    links = []
    for index, label in ((position - 1, '← Tema anterior de Sexto'),
                         (position + 1, 'Siguiente tema de Sexto →')):
        if 0 <= index < len(route):
            topic = route[index]
            links.append(f'<a href="{escape(topic)}.html"><small>{label}</small>{escape(LESSON_TITLES[topic])}</a>')
        else:
            links.append('')
    index_link = '<a href="index.html#sexto"><small>↑ Temas de Sexto</small>Índice de la materia</a>'
    nav = ('<nav class="vl-sequence vl-sexto-route" aria-label="Continuar en Sexto">'
           + links[0] + index_link + links[1] + '</nav>')
    sequences = list(SEQUENCE.finditer(source))
    current = next((seq for seq in sequences if 'vl-sexto-route' in seq[0]), None)
    if current:
        return source[:current.start()] + nav + source[current.end():]
    original = sequences[0]
    shared = any(slug in topics for grade, topics in SUBJECT_ROUTES[subject].items() if grade != 'sexto')
    if shared:
        return source[:original.end()] + '\n' + nav + source[original.end():]
    return source[:original.start()] + nav + source[original.end():]


def _sexto_opening_and_rules(source, slug):
    source = re.sub(r'(<section class="[a-z]+-mission")(?= aria-labelledby=)',
                    r'\1 id="pregunta"', source, count=1)
    sections = Sections(source).spans
    rule = SEXTO_PROJECTS[slug].get('regla')
    if not rule or sections.keys() & {'formulas', 'sec-formulas'}:
        return source
    value, explanation, title = map(escape, rule)
    block = (f'<section class="vl-topic-support" id="formulas"><h2>{title}</h2>'
             f'<p class="vl-guide-formula">{value}</p><p>{explanation}</p></section>\n')
    start = sections['sec-sim'][0]
    return source[:start] + block + source[start:]


def _sexto_assessment(source, slug):
    exercise = _math_exercise(SEXTO_PROJECTS[slug], grade='Sexto', anchor='ejercicio-sexto')
    if exercise and 'id="evaluacion"' in source and 'id="ejercicio-sexto"' not in source:
        location = Sections(source).spans['evaluacion'][0]
        heading = source.index('</p>', location) + len('</p>')
        return source[:heading] + '\n' + exercise + source[heading:]
    return _group_assessment(source, school_math=True, exercise=exercise,
                             practice_primary=slug == 'contar-comparar-y-operar')


SEXTO_LABS = {
    'plano-cartesiano': (
        'coordenadas', 'Mueve un punto por el plano',
        'Cambia solo x para observar el movimiento horizontal. Luego cambia solo y. Predice cuándo el punto queda sobre un eje.',
        '<div class="vl-sexto-plane" aria-hidden="true"><span class="vl-sexto-axis-x">x</span>'
        '<span class="vl-sexto-axis-y">y</span><i></i></div>',
        [('x', 'Coordenada x', -4, 4, -3), ('y', 'Coordenada y', -4, 4, 2)],
    ),
    'construccion-de-angulos': (
        'giro', 'Construye y compara giros',
        'Deja un lado horizontal y mueve el otro. Intenta construir un ángulo agudo, uno recto y uno obtuso.',
        '<div class="vl-sexto-angle" aria-hidden="true"><i></i><i></i></div>',
        [('grados', 'Abertura en grados', 0, 180, 40)],
    ),
    'numeros-decimales': (
        'comparacion-decimal', 'Compara dos decimales sobre la recta',
        'Empieza con 1,60 y 1,58. Cambia una medida por vez para encontrar cuándo A queda a la izquierda de B.',
        '<div class="vl-sexto-decimals" aria-hidden="true"><span>A</span><span>B</span></div>',
        [('a', 'Valor A en centésimas', 0, 200, 160), ('b', 'Valor B en centésimas', 0, 200, 158)],
    ),
}


def _sexto_lab(source, slug):
    if slug not in SEXTO_LABS:
        return source
    kind, title, task, visual, controls = SEXTO_LABS[slug]
    anchor = f'laboratorio-{kind}'
    sections = Sections(source).spans
    if anchor in sections:
        return source
    inputs = ''.join(
        f'<label for="vl-sexto-{name}">{label} '
        f'<output for="vl-sexto-{name}">{value}</output></label>\n'
        f'<input id="vl-sexto-{name}" name="{name}" type="range" min="{low}" max="{high}" value="{value}">\n'
        for name, label, low, high, value in controls
    )
    block = (
        f'<section class="vl-topic-support vl-sexto-lab" id="{anchor}" data-vl-laboratory data-sexto-model="{kind}">\n'
        f'<h2>{title}</h2><p>{task}</p>\n'
        f'<div class="vl-sexto-layout" hidden>{visual}<div>{inputs}'
        '<p role="status" data-sexto-result></p></div></div>\n'
        '<noscript><p>Activa JavaScript para cambiar los valores de esta práctica.</p></noscript>\n'
        '</section>\n'
    )
    start = sections['sec-video'][0]
    return (source[:start] + block + source[start:]).replace(
        '</head>', '<script defer src="../js/practicas-sexto.js"></script>\n</head>', 1)


def _keep_physics_navigation_inside_main(source):
    sequence = SEQUENCE.search(source)
    end = source.index('</main>')
    if sequence and end < sequence.start():
        return (source[:end] + source[end + len('</main>'):sequence.end()]
                + '\n</main>' + source[sequence.end():])
    return source


def _noveno_main(source):
    if re.search(r'<main\b', source):
        return source
    start = source.index('</header>') + len('</header>')
    footer = FOOTER.search(source)
    return (source[:start] + '\n<main id="contenido">' + source[start:footer.start()]
            + '</main>\n' + source[footer.start():])


def _add_quiz_help(source):
    if 'actualizarAyudaDelEjercicio' in source or not QUESTION_RENDER.search(source):
        return source
    source = source.replace('</head>', '<script src="../js/pistas-lecciones.js"></script>\n</head>', 1)
    return QUESTION_RENDER.sub(
        lambda match: (f'{match["line"]}\n    '
                       f'window.actualizarAyudaDelEjercicio?.({match["question"]});'), source,
    )


def finish_lesson(source, slug):
    """Conserva las lecciones y normaliza el acceso a sus recursos y navegación."""
    source = _add_project_lab(source, slug)
    source = _add_formulas(source, slug)
    source = _order_resources(_add_refuerzo(source, slug))
    source = _refresh_embedded_resource(source, slug)
    source = _normalize_video_embeds(source)
    source = _ensure_video_assets(source)
    source = _add_science_project(source, slug)
    source = _add_quiz_help(source)
    if slug in NOVENO_PROJECTS:
        source, subject = _noveno_navigation(source, slug)
        source = _math_project(_split_tips(source), slug, subject)
        source = _group_assessment(source, school_math=True, exercise=_math_exercise(NOVENO_PROJECTS[slug]))
        source = _noveno_main(source)
    elif 'id="proyectos-aplicaciones"' in source:
        source = _split_tips(source)
        source = _position_physics_projects(source)
        source = _group_assessment(source)
        source = _keep_physics_navigation_inside_main(source)
    if slug in SEXTO_PROJECTS:
        subject = SEXTO_SUBJECTS[slug]
        source = _sexto_opening_and_rules(source, slug)
        source = _sexto_lab(source, slug)
        source = _math_project(_split_tips(source), slug, subject)
        source = _sexto_assessment(source, slug)
        source = _sexto_navigation(source, slug, subject)
        source = _noveno_main(source)
        source = re.sub(r'(<hr class="v2-hr">\n)[ \t]+\n(?=</div>)', r'\1', source)
    source = _order_map(_add_grade_practice(source, slug))
    sequence = SEQUENCE.search(source)
    if sequence and not re.search(r'href="index.html(?:#[^"]*)?"', sequence[0]):
        end = sequence.end() - len('</nav>')
        index_link = '<a href="index.html"><small>↑ Índice de la materia</small>Ver los temas</a>'
        source = source[:end] + index_link + source[end:]
    if 'id="arriba"' not in source:
        source = source.replace('<body', '<body id="arriba"', 1)
    if 'class="vl-skip"' not in source:
        source = re.sub(
            r'(<body\b[^>]*>)',
            r'\1\n    <a class="vl-skip" href="#contenido">Saltar al contenido</a>',
            source, count=1,
        )
    return FOOTER.sub(FOOTER_TEXT, source, count=1)
