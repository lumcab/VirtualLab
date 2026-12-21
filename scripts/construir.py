"""Genera la portada, los índices de área y las guías desde datos/catalogo.json.

La salida es HTML indentado y comentado, pensado para poder leerse y editarse
sin herramientas externas. No usa dependencias: solo la biblioteca estándar.

Uso:
    python3 scripts/construir.py              # genera todo
    python3 scripts/construir.py --area fisica  # genera solo Física
"""
from pathlib import Path
import json
from datetime import date
import html

from fisica import render_video
from fisica_portadas import resumen_de as resumen_de_fisica
from noveno import build_noveno
from cuadernillos import bloque_cuadernillos
from proyectos_ciencias import project_data, project_groups, render_catalog, render_project

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / 'datos/catalogo.json').read_text())
AREAS = DATA['areas']
TEMAS = DATA['temas']

_e = html.escape


def _ind(text, spaces):
    """Desplaza un bloque de texto varias líneas hacia la derecha."""
    pad = ' ' * spaces
    return '\n'.join((pad + line) if line else line for line in text.split('\n'))


# ─────────────────────────────────────────────────────────────────────────────
# Piezas compartidas del "cascarón" de cada página
# ─────────────────────────────────────────────────────────────────────────────

def nav(prefix='', area=None):
    """Encabezado común con enlaces a las dos áreas."""
    groups = (
        ('areas/matematicas/index.html', 'Matemáticas', {'matematicas', 'estadistica', 'geometria'}),
        ('ciencias/index.html', 'Ciencias', {'fisica'}),
    )
    links = []
    for route, title, subjects in groups:
        current = ' aria-current="page"' if area in subjects else ''
        links.append(f'    <a href="{prefix}{route}"{current}>{title}</a>')
    links_html = '\n'.join(links)
    return (
        '<header class="vl-header">\n'
        f'  <a class="vl-logo" href="{prefix}index.html">'
        '<span aria-hidden="true">✳</span> VirtualLab</a>\n'
        '  <nav aria-label="Áreas de aprendizaje">\n'
        f'{links_html}\n'
        '  </nav>\n'
        '</header>'
    )


def footer(prefix=''):
    """Pie de página común."""
    link = f'<a href="{prefix}index.html">Volver al inicio <span aria-hidden="true">↖</span></a>' if prefix else (
        '<a href="#arriba">Volver arriba <span aria-hidden="true">↑</span></a>'
    )
    return (
        '<footer class="vl-footer">\n'
        '  <div>\n'
        '    <strong>VirtualLab</strong>\n'
        '    <p>Docente Luis Miguel Cabrera · I. E. Paulo VI · Colombia, Huila</p>\n'
        '  </div>\n'
        f'  {link}\n'
        '</footer>'
    )


def page(title, body, prefix='', area=None, *, styles=(), scripts=(), nav_area=None):
    """Arma el documento HTML completo alrededor de un cuerpo dado."""
    extra_styles = ''.join(
        f'    <link rel="stylesheet" href="{prefix}css/{_e(style)}.css">\n'
        for style in styles
    )
    extra_scripts = ''.join(
        f'    <script defer src="{prefix}js/{_e(script)}.js"></script>\n'
        for script in scripts
    )
    top_anchor = ' id="arriba"' if not prefix else ''
    return (
        '<!doctype html>\n'
        '<html lang="es">\n'
        '  <head>\n'
        '    <meta charset="utf-8">\n'
        '    <meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '    <meta name="description" content="Aprende matemáticas, estadística, geometría y física '
        'por temas, desde los fundamentos hasta la profundización.">\n'
        f'    <title>{_e(title)} · VirtualLab</title>\n'
        f'    <link rel="icon" href="{prefix}assets/icons/favicon.ico">\n'
        f'    <link rel="stylesheet" href="{prefix}css/rutas.css">\n'
        f'{extra_styles}'
        f'    <script defer src="{prefix}js/rutas.js"></script>\n'
        f'{extra_scripts}'
        '  </head>\n'
        f'  <body{top_anchor} class="vl-page{(" " + area) if area else ""}">\n'
        '    <a class="vl-skip" href="#contenido">Saltar al contenido</a>\n'
        '\n'
        f'{_ind(nav(prefix, nav_area or area), 4)}\n'
        '    <main id="contenido">\n'
        f'{_ind(body, 6)}\n'
        '    </main>\n'
        f'{_ind(footer(prefix), 4)}\n'
        '  </body>\n'
        '</html>\n'
    )


# ─────────────────────────────────────────────────────────────────────────────
# Piezas de navegación y contenido reutilizables
# ─────────────────────────────────────────────────────────────────────────────

def trail(row):
    """Navegación "tema anterior / siguiente" dentro de una misma área."""
    siblings = [t for t in TEMAS if t['area'] == row['area']]
    i = siblings.index(row)
    before = siblings[i - 1] if i else None
    after = siblings[i + 1] if i + 1 < len(siblings) else None

    prev = (f'<a href="{before["id"]}.html"><small>← Tema anterior</small>{_e(before["titulo"])}</a>'
            if before else '<a href="index.html">← Ver la ruta completa</a>')
    next_ = (f'<a href="{after["id"]}.html"><small>Siguiente tema →</small>{_e(after["titulo"])}</a>'
             if after else '<a href="index.html">Volver a la ruta completa →</a>')

    return (
        '<nav class="vl-sequence" aria-label="Continuar aprendiendo">\n'
        f'  {prev}\n'
        f'  {next_}\n'
        '</nav>'
    )


def card(row, prefix='', number=None, *, extra=''):
    """Tarjeta de un tema dentro de una lista de resultados o de una etapa."""
    a = AREAS[row['area']]
    busqueda = _e(' '.join((a['nombre'], a['bloques'][row['bloque']], row['titulo'], extra)).strip())
    num = number or a['icono']
    return (
        f'<a class="vl-topic {row["area"]}" href="{prefix}{row["ruta"]}" data-search="{busqueda}">\n'
        f'  <span class="vl-topic-num">{num}</span>\n'
        f'  <span><small>{_e(row["tipo"])}</small><strong>{_e(row["titulo"])}</strong></span>\n'
        '  <span class="vl-arrow" aria-hidden="true">↗</span>\n'
        '</a>'
    )


def search(placeholder="Prueba con fracciones, energía o funciones…"):
    """Caja de búsqueda por texto, filtrada en el navegador por js/rutas.js."""
    return (
        '<div class="vl-search">\n'
        '  <label for="buscar">Busca un tema</label>\n'
        '  <input type="search" id="buscar" '
        f'placeholder="{_e(placeholder)}" autocomplete="off">\n'
        '  <p id="resultados" role="status" aria-live="polite"></p>\n'
        '</div>'
    )


def extra_examples(row):
    """Ejemplos resueltos adicionales de una guía."""
    parts = []
    for example in row.get('ejemplos', []):
        parts.append(
            '<section class="vl-example">\n'
            f'  <p class="vl-eyebrow">OTRO EJEMPLO RESUELTO</p>\n'
            f'  <h2>{_e(example["titulo"])}</h2>\n'
            f'  <p>{_e(example["texto"])}</p>\n'
            '</section>'
        )
    return '\n'.join(parts)


def exercises(row):
    """Bloque de ejercicios graduados con comprobación de respuesta."""
    items = row.get('ejercicios', [])
    if not items:
        return ''

    parts = [
        '<section class="vl-practice">\n'
        '  <p class="vl-eyebrow">PRÁCTICA GRADUADA</p>\n'
        '  <h2>Ejercicios para avanzar</h2>\n'
        '  <p>Resuelve cada ejercicio y comprueba tu respuesta. '
        'Intenta resolverlo antes de abrir la solución razonada.</p>'
    ]
    for i, item in enumerate(items, 1):
        field = f'{row["id"]}-ejercicio-{i}'
        nivel = item.get('nivel', f'Ejercicio {i}')
        parts.append(
            '<div class="vl-example">\n'
            f'  <h3>{_e(nivel)}</h3>\n'
            f'  <form data-answer="{_e(str(item["respuesta"]))}" '
            f'data-explanation="{_e(item["explicacion"])}"'
            + (f' data-hint="{_e(item["pista"])}"' if item.get('pista') else '')
            + '>\n'
            f'    <label for="{field}">{_e(item["pregunta"])}</label>\n'
            '    <div class="vl-answer">\n'
            f'      <input id="{field}" name="respuesta" inputmode="decimal" '
            'autocomplete="off" required placeholder="Escribe un número">\n'
            '      <button class="vl-button" type="submit">Comprobar</button>\n'
            '    </div>\n'
            '    <p class="vl-feedback" role="status" aria-live="polite"></p>\n'
            '  </form>\n'
            '  <details>\n'
            '    <summary>Ver la solución razonada</summary>\n'
            f'    <p>{_e(item["explicacion"])}</p>\n'
            '  </details>\n'
            '</div>'
        )
    parts.append('</section>')
    return '\n'.join(parts)


def topic_notes(row):
    """Notas de error frecuente y actividad contextualizada de una guía."""
    parts = []
    if row.get('error_frecuente'):
        parts.append(
            '<section class="vl-note">\n'
            f'  <h2>Error frecuente</h2>\n'
            f'  <p>{_e(row["error_frecuente"])}</p>\n'
            '</section>'
        )
    if row.get('actividad'):
        parts.append(
            '<section class="vl-note">\n'
            '  <h2>Actividad contextualizada</h2>\n'
            f'  <p>{_e(row["actividad"])}</p>\n'
            + (
                '  <details>\n'
                '    <summary>Ver la solución razonada</summary>\n'
                f'    <p>{_e(row["actividad_solucion"])}</p>\n'
                '  </details>\n'
                if row.get('actividad_solucion') else ''
            )
            + '</section>'
        )
    return '\n'.join(parts)


def write(path, content):
    """Escribe un archivo solo si su contenido cambió (idempotente)."""
    path = ROOT / path if not path.is_absolute() else path
    if not path.exists() or path.read_text() != content:
        path.write_text(content)


# ─────────────────────────────────────────────────────────────────────────────
# Generación de páginas
# ─────────────────────────────────────────────────────────────────────────────

def _calendar_fields():
    data = json.loads((ROOT / 'datos/calendario-academico.json').read_text(encoding='utf-8'))
    months = ('enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto',
              'septiembre', 'octubre', 'noviembre', 'diciembre')

    def calendar_time(value):
        return f'<time datetime="{value.isoformat()}">{value.day} de {months[value.month - 1]}</time>'

    cards = []
    for number, (start_value, end_value) in enumerate(data['periods'], 1):
        start, end = date.fromisoformat(start_value), date.fromisoformat(end_value)
        cards.append(
            f'<li class="welcome-period" data-period-start="{start.isoformat()}" data-period-end="{end.isoformat()}">\n'
            f'  <h3>Período {number}</h3>\n'
            f'  <p>Del {calendar_time(start)} al {calendar_time(end)}</p>\n'
            '  <span class="welcome-period-status" data-period-status hidden></span>\n'
            '</li>'
        )
    regional = data['regional']
    regional_year = regional['year']
    regional_calendar = ''
    if regional_year >= data['year']:
        ranges = '\n'.join(
            f'      <li>Del {calendar_time(date.fromisoformat(start))} al {calendar_time(date.fromisoformat(end))}</li>'
            for start, end in regional['blocks']
        )
        pending = (
            f'    <p>Las fechas de los cuatro períodos del Paulo VI para {regional_year} están pendientes de confirmación.</p>\n'
            if regional_year > data['year'] else ''
        )
        regional_calendar = (
            '  <details class="welcome-calendar-regional">\n'
            f'    <summary>Calendario departamental del Huila · {regional_year}</summary>\n'
            f'{pending}'
            f'    <p>La <a href="{_e(regional["source"])}">Resolución 6103 de 2026</a> fija estos bloques de trabajo con estudiantes.</p>\n'
            f'    <ul>\n{ranges}\n    </ul>\n'
            '  </details>'
        )
    return {
        'calendar_year': data['year'],
        'calendar_periods': _ind('\n'.join(cards), 6),
        'regional_calendar': _ind(regional_calendar, 2),
    }


def _home_body(template=None):
    """Portada con búsqueda, accesos a laboratorios y rutas del catálogo."""
    if template is None:
        template = (ROOT / 'scripts/plantillas/portada.html').read_text(encoding='utf-8')

    groups = (
        ('matematicas', 'Matemáticas', 'Números, formas y datos.', (
            ('Matemáticas', 'matematicas/index.html'),
            ('Geometría', 'geometria/index.html'),
            ('Estadística', 'estadistica/index.html'),
        )),
        ('fisica', 'Ciencias', 'El mundo natural y sus aplicaciones.', (
            ('Biología', 'biologia/index.html'),
            ('Química', 'quimica/index.html'),
            ('Física', 'fisica/index.html'),
            ('Aplicaciones', 'ciencias/aplicaciones/index.html'),
        )),
    )
    areas = []
    for tone, name, description, subjects in groups:
        label = 'area-ciencias' if tone == 'fisica' else 'area-matematicas'
        area_url = 'ciencias/index.html' if tone == 'fisica' else 'areas/matematicas/index.html'
        entries = '\n'.join(
            f'    <li><a href="{url}">{_e(subject)} <span aria-hidden="true">→</span></a></li>'
            for subject, url in subjects
        )
        areas.append(
            f'<section class="start-area-group {tone}" id="{label}">\n'
            f'  <a class="start-area-overview" href="{area_url}">\n'
            f'    <h3>{_e(name)}</h3>\n'
            f'    <p>{_e(description)}</p>\n'
            '  </a>\n'
            '  <ul class="start-subjects">\n'
            f'{entries}\n'
            '  </ul>\n'
            '</section>'
        )
    return template.format(
        search=_ind(search('Fracciones, energía, funciones…'), 6),
        topics='\n'.join(
            _ind(card(topic, extra='Ciencias Naturales' if topic['area'] == 'fisica' else ''), 4)
            for topic in TEMAS
        ),
        areas='\n'.join(_ind(card_html, 6) for card_html in areas),
        **_calendar_fields(),
    )


def _home_page(template=None):
    return page('Aprende desde los fundamentos', _home_body(template),
                styles=('portada', 'indices', 'entrada'), scripts=('calendario-academico',))


def _laboratories_page():
    template = (ROOT / 'scripts/plantillas/laboratorios.html').read_text(encoding='utf-8')
    return page('Laboratorios', template.rstrip(), '../', styles=('portada', 'indices', 'entrada'))


def build_entry_pages():
    write(ROOT / 'index.html', _home_page())
    directory = ROOT / 'laboratorios'
    directory.mkdir(exist_ok=True)
    write(directory / 'index.html', _laboratories_page())


SCIENCE_ROUTES = {
    'biologia': 'biologia/index.html',
    'quimica': 'quimica/index.html',
    'aplicaciones': 'ciencias/aplicaciones/index.html',
}

SCIENCE_RESOURCE = {
    'laboratorio': ('Laboratorio disponible', False),
    'actividad': ('Actividad disponible', False),
    'relacionado': ('Apoyo de Física', False),
    'proyecto': ('Proyecto disponible', True),
    'leccion': ('Lección disponible', True),
}


def _science_data():
    science = json.loads((ROOT / 'datos/ciencias.json').read_text(encoding='utf-8'))
    science['aplicaciones']['groups'] = project_groups()
    return science


def _science_page(template=None, data=None):
    if template is None:
        template = (ROOT / 'scripts/plantillas/ciencias.html').read_text(encoding='utf-8')
    if data is None:
        data = _science_data()
    counts = {
        f'{subject}_count': f'{sum(len(group["topics"]) for group in info["groups"])} '
                            f'{("proyectos" if subject == "aplicaciones" else "unidades de sexto a once")}'
        for subject, info in data.items()
    }
    counts['fisica_count'] = f'{sum(topic["area"] == "fisica" for topic in TEMAS)} páginas disponibles'
    return page('Ciencias Naturales y Educación Ambiental', template.format(**counts).rstrip(),
                '../', 'fisica', styles=('portada', 'indices'))

def _math_area_page(template=None):
    if template is None:
        template = (ROOT / 'scripts/plantillas/area-matematicas.html').read_text(encoding='utf-8')
    return page('Área de Matemáticas', template.rstrip(), '../../', 'matematicas',
                styles=('portada', 'indices'))


def _science_topic_status(topic, subject):
    resource = topic.get('resource')
    if not resource:
        return 'Por desarrollar', False
    label, complete = SCIENCE_RESOURCE[resource['type']]
    if not complete:
        pending = 'guía pendiente' if subject == 'aplicaciones' else 'lección pendiente'
        label = f'{label} · {pending}'
    return label, complete


def _science_topic_card(topic, group, subject, prefix):
    resource = topic.get('resource')
    label = topic.get('status') or _science_topic_status(topic, subject)[0]
    tag = 'a' if resource else 'article'
    attrs = f' data-accent="{_e(topic["accent"])}"' if 'accent' in topic else ''
    action = ''
    if resource:
        target = resource['href']
        local_fragment = f'{subject}/index.html#'
        href = '#' + target[len(local_fragment):] if target.startswith(local_fragment) else prefix + target
        attrs += f' href="{_e(href)}"'
        action = f'  <span class="science-topic-action">{_e(resource["label"])} <span aria-hidden="true">→</span></span>\n'
    search_terms = ' '.join((group['title'], topic['title'], topic['description'], label,
                             resource['label'] if resource else 'pendiente'))
    return (
        f'<{tag} class="vl-topic science-topic {subject}" id="{_e(topic["id"])}"{attrs}'
        f' data-search="{_e(search_terms)}">\n'
        f'  <small class="science-topic-status">{_e(label)}</small>\n'
        f'  <h3>{_e(topic["title"])}</h3>\n'
        f'  <p>{_e(topic["description"])}</p>\n'
        f'{action}'
        f'</{tag}>'
    )


def _science_subject_page(subject, template=None, data=None):
    if data is None:
        data = _science_data()
    info = data[subject]
    return _matter_index_page(subject, info, template)


_SUBJECT_COVERS = {
    'matematicas': ('Cuaderno cuadriculado con una curva dorada y grupos de cubos azules.',
                    'De los números a las funciones.'),
    'geometria': ('Triángulo inscrito en una circunferencia, con un compás y un sólido de caras triangulares.',
                  'Dibuja, mide y compara las formas.'),
    'estadistica': ('Columnas de distintas alturas y grupos de fichas sobre una cuadrícula.',
                    'Organiza, compara e interpreta datos.'),
    'biologia': ('Una hoja con nervaduras y una muestra vegetal iluminada sobre una lámina.',
                 'Observa la vida desde la célula hasta el ecosistema.'),
    'quimica': ('Cristal mineral y recipientes transparentes con agua y hielo.',
                'Explora cómo se compone y se transforma la materia.'),
}


def _subject_cover(subject, prefix):
    alt, caption = _SUBJECT_COVERS[subject]
    return (
        '<figure class="subject-cover">\n'
        f'  <img src="{prefix}assets/portada-{subject}.webp" width="1200" height="960" '
        f'fetchpriority="high" alt="{_e(alt)}">\n'
        f'  <figcaption>{_e(caption)}</figcaption>\n'
        '</figure>'
    )


def _matter_index_page(subject, info, template=None, *, styles=('portada', 'indices')):
    if subject == 'aplicaciones':
        return render_catalog(info, page, template)
    if template is None:
        plantilla = 'indice-fisica.html' if subject == 'fisica' else 'materia-ciencias.html'
        template = (ROOT / 'scripts/plantillas' / plantilla).read_text(encoding='utf-8')
    biology = subject == 'biologia'
    prefix = '../'
    stages = []
    blocks = []
    has_downloads = False
    for group in info['groups']:
        stage = _e(group['id'])
        title = _e(group['title'])
        note = f'  <p class="science-group-note">{_e(group["note"])}</p>\n' if 'note' in group else ''
        if stage == 'noveno':
            note += '  <p class="science-group-note"><a href="../noveno/index.html">Ver la ruta completa de Noveno →</a></p>\n'
        downloads = bloque_cuadernillos(group['id'], subject, prefix)
        has_downloads |= bool(downloads)
        stages.append(f'<li><a href="#{stage}">{title} <span aria-hidden="true">↓</span></a></li>')
        aliases = ''.join(f'<span id="{_e(alias)}" class="index-route-anchor" aria-hidden="true"></span>'
                          for alias in group.get('aliases', ()))
        cards = '\n'.join(
            _ind(_science_topic_card(topic, group, subject, prefix), 4)
            for topic in group['topics']
        )
        blocks.append(
            f'<section class="vl-block" id="{stage}" aria-labelledby="{stage}-titulo">\n'
            f'  {aliases}<div class="vl-block-title"><h2 id="{stage}-titulo">{title}</h2></div>\n'
            f'{note}'
            f'{_ind(downloads, 2)}'
            f'  <div class="vl-topic-list">\n{cards}\n  </div>\n'
            '</section>'
        )
    parent_math = subject in ('matematicas', 'geometria', 'estadistica')
    fields = dict(
        title=_e(info['title']), intro=_e(info['intro']),
        cover=_ind(_subject_cover(subject, prefix), 4) if subject in _SUBJECT_COVERS else '',
        area_url=prefix + ('areas/matematicas/index.html' if parent_math else 'ciencias/index.html'),
        area_name='Área de Matemáticas' if parent_math else 'Área de Ciencias',
        units_heading=_e(info['units_heading']),
        stages=_ind('\n'.join(stages), 8), blocks=_ind('\n'.join(blocks), 4),
        search=_ind(search(info.get('search_hint', {
            'biologia': 'Prueba con célula, ecosistemas o noveno…',
            'quimica': 'Prueba con materia, enlaces o bioquímica…',
        }.get(subject, 'Prueba con un tema o un grado…'))), 4),
        laboratory='',
        opening='', stage_title='Elige tu grado',
        action_target='#index-stages-title', action_label='Elegir mi grado',
        experiment_nav=(
            '        <a id="laboratorio" href="los-seres-vivos-estan-formados-por-celulas.html#laboratorio">Ver el laboratorio de la célula</a>\n' if biology else
            '        <a href="estados-cambios.html#mesa-interactiva">Ver el laboratorio de cambios de estado</a>\n' if subject == 'quimica' else ''
        ),
        route_style=' vl-subject' if has_downloads else '',
        download_nav='',
    )
    if has_downloads:
        styles = (*styles, 'cuadernillos', 'entrada')
        if subject == 'fisica':
            fields['download_nav'] = (
                '        <a href="#cuadernillos-decimo-fisica">Cuadernillos de Décimo</a>\n'
                '        <a href="#cuadernillos-undecimo-fisica">Cuadernillos de Undécimo</a>\n'
            )
        else:
            fields['download_nav'] = (
                f'        <a href="#cuadernillos-noveno-{_e(subject)}">Cuadernillos de Noveno</a>\n'
            )
    return page(info['title'], template.format(**fields).rstrip(), prefix, subject,
                styles=styles,
                nav_area='matematicas' if parent_math else 'fisica')


def _science_quiz(questions):
    fields = []
    solutions = []
    for number, question in enumerate(questions, 1):
        correct = question['correct']
        options = '\n'.join(
            f'<label><input type="radio" name="pregunta-{number}" value="{index}" required '
            f'data-explanation="{_e(explanation)}"><span>{_e(label)}</span></label>'
            for index, (label, explanation) in enumerate(question['options'])
        )
        fields.append(
            f'<fieldset data-answer="{correct}"><legend>{number}. {_e(question["prompt"])}</legend>'
            f'{options}<p data-feedback role="status"></p></fieldset>'
        )
        label, explanation = question['options'][correct]
        solutions.append(f'<li><strong>{_e(label)}</strong> {_e(explanation)}</li>')
    return (
        '<div><form class="science-quiz" data-science-quiz hidden>'
        + '\n'.join(fields)
        + '<div class="science-quiz-actions"><button class="science-primary" type="submit">Comprobar respuestas</button>'
        '<button class="science-primary" type="reset" hidden>Volver a intentar</button></div>'
        '<p data-score role="status"></p></form><details data-solutions><summary>Respuestas y explicación</summary>'
        '<ol>' + ''.join(solutions) + '</ol></details></div>'
    )


def _science_video(video, title):
    if 'url' not in video:
        return render_video(video, title)
    return (
        '<section class="science-lesson-section science-resource" id="video" aria-labelledby="video-titulo">'
        f'<div><h2 id="video-titulo">{_e(video["titulo"])}</h2>'
        f'<p>{_e(video["credito"])}. {_e(video["descripcion"])}</p>'
        f'<p><strong>Después de verlo:</strong> {_e(video["pregunta"])}</p></div>'
        f'<a class="science-primary" href="{_e(video["url"])}">Ver el video <span aria-hidden="true">↗</span></a></section>'
    )


def _science_case_visual(lab, index):
    if 'density' in lab:
        value = lab['density'][index]
        label = str(value).replace('.', ',')
        maximum = 8
        return (
            '<figure class="science-density"><figcaption>'
            f'<strong>Muestra: {label} g/cm³</strong><span>Agua: ≈ 1 g/cm³</span></figcaption>'
            '<div class="science-density-scale">'
            f'<meter aria-label="Densidad de la muestra" min="0" max="{maximum}" value="{value}">{label}</meter>'
            '<span class="science-density-water" aria-hidden="true"></span></div>'
            '<div class="science-density-limits" aria-hidden="true"><span>0</span><span>8 g/cm³</span></div></figure>'
        )
    if 'particles' in lab:
        model = ' <span class="science-particle-arrow" aria-hidden="true">→</span> '.join(
            f'<div><div class="science-particles" data-phase="{_e(phase)}" aria-hidden="true">'
            + '<i></i>' * 12
            + f'</div><strong>{_e(label)}</strong></div>'
            for phase, label in lab['particles'][index]
        )
        return (
            '<figure class="science-particle-model"><figcaption>Modelo de partículas · Antes y después</figcaption>'
            f'<div class="science-particle-comparison">{model}</div></figure>'
        )
    return ''


def _science_unit_content(unit):
    lab = unit['lab']
    controls = []
    panels = []
    for index, case in enumerate(lab['cases']):
        label, steps, result = case
        controls.append(
            f'<button type="button" aria-pressed="false" aria-controls="caso-{index}" '
            f'data-science-case="{index}">{_e(label)}</button>'
        )
        stages = '\n'.join(
            f'<li><strong>{_e(stage)}</strong><span>{_e(detail)}</span></li>' for stage, detail in steps
        )
        panels.append(
            f'<section class="science-case" id="caso-{index}" aria-labelledby="caso-{index}-titulo">'
            f'<h3 id="caso-{index}-titulo">{_e(label)}</h3>'
            f'<ol class="science-diagram">{stages}</ol>{_science_case_visual(lab, index)}<p>{_e(result)}</p></section>'
        )
    concept_cards = list(enumerate(unit['concepts'], 1))
    icons = ('💡', '🔍', '📌', '🧩')
    concept_tabs = '\n'.join(
        f'<button type="button" class="v2-tab{" active" if index == 1 else ""}" data-tab="concepto-{index}">'
        f'{icons[(index - 1) % len(icons)]} {_e(title)}</button>'
        for index, (title, _) in concept_cards
    )
    concepts = '\n'.join(
        f'<section class="science-theory-card" id="concepto-{index}">'
        f'<h3>{icons[(index - 1) % len(icons)]} {_e(title)}</h3><p>{_e(text)}</p></section>'
        for index, (title, text) in concept_cards
    )
    references = ' · '.join(f'<a href="{_e(url)}">{_e(title)}</a>' for title, url in unit['references'])
    return dict(
        **{key: _e(unit[key]) for key in (
            'question', 'prediction', 'answer', 'goal', 'concept_title', 'example_title', 'example',
            'key_idea', 'challenge_title', 'challenge', 'criteria', 'project_href', 'project_title',
        )},
        concept_tabs=concept_tabs, concepts=concepts, references=references, lab_title=_e(lab['title']),
        lab_intro=_e(lab['intro']), lab_transfer=_e(lab['transfer']),
        controls='\n'.join(controls), cases='\n'.join(panels),
    )


def _science_experiment(template, lab):
    return template.format(
        kind=_e(lab['kind']), title=_e(lab['title']), intro=_e(lab['intro']),
        fallback=_e(lab['fallback']),
        config=json.dumps(lab, ensure_ascii=False).replace('<', r'\u003c'),
    )


def build_science_lessons(science=None, subjects=('biologia', 'quimica'), *, write_backlog=True):
    if science is None:
        science = _science_data()
    templates = ROOT / 'scripts/plantillas'
    layout = (templates / 'leccion-ciencias.html').read_text()
    bench = (templates / 'experimento-ciencias.html').read_text()
    experiments = json.loads((ROOT / 'datos/laboratorios-ciencias.json').read_text())
    for subject in subjects:
        info = science[subject]
        write(ROOT / subject / 'index.html', _science_subject_page(subject, data=science))
        for group in info['groups']:
            topics = group['topics']
            for index, topic in enumerate(topics):
                if 'lesson' not in topic:
                    continue
                lesson = topic['lesson']
                next_topic = topics[index + 1] if index + 1 < len(topics) else None
                if next_topic and 'lesson' in next_topic:
                    next_href = Path(next_topic['resource']['href']).name
                else:
                    next_href = 'index.html#' + (next_topic['id'] if next_topic else group['id'])
                next_title = next_topic['title'] if next_topic else 'Ver la ruta de ' + group['title']
                scripts = ['fisica-video', 'lecciones-ciencias', 'pestanas-leccion']
                styles = ['portada', 'indices', 'fisica-lab', 'lecciones-ciencias']
                experiment = ''
                experiment_data = experiments.get(subject, {}).get(topic['id'])
                if experiment_data:
                    experiment = _science_experiment(bench, experiment_data)
                    styles.append('laboratorios-ciencias')
                    scripts.append('laboratorios-ciencias')
                laboratory = ''
                if lesson['template'] == 'leccion-celula':
                    laboratory = (templates / 'laboratorio-celulas.html').read_text()
                    scripts.append('laboratorio-celulas')
                unit_fields = _science_unit_content(lesson['unit']) if 'unit' in lesson else {}
                content = (templates / (lesson['template'] + '.html')).read_text().format(
                    laboratory=laboratory, experiment=experiment,
                    video=_science_video(lesson['video'], topic['title']),
                    quiz=_science_quiz(lesson['quiz']), **unit_fields,
                )
                image = lesson['cover']
                cover = f'<figure><img src="../{_e(image["path"])}" alt="{_e(image["alt"])}" fetchpriority="high"></figure>'
                if laboratory:
                    experiment_target = 'laboratorio'
                    activities = [('laboratorio', 'Explora la célula')]
                    if experiment:
                        activities.append(('mesa-interactiva', 'Mesa interactiva'))
                else:
                    experiment_target = 'mesa-interactiva' if experiment else 'laboratorio'
                    activities = [(experiment_target, 'Experimenta')]
                steps = [
                    ('pregunta', 'Pregunta inicial'), ('conceptos', 'Comprende'), ('ejemplo', 'Ejemplo guiado'),
                    *activities,
                ]
                if lesson['video'].get('id'):
                    steps.append(('video', 'Mira la clase'))
                steps.append(('practica', 'Ponlo en práctica'))
                sections = ''.join(f'<a href="#{anchor}">{label}</a>' for anchor, label in steps)
                body = layout.format(
                    subject=_e(subject), topic_id=_e(topic['id']), subject_name=_e(info['title']),
                    grade=_e(group['title']), period=_e(lesson['period']), title=_e(topic['title']),
                    intro=_e(lesson['intro']), cover=cover, content=content, sections=sections,
                    experiment_href='#' + experiment_target,
                    next_href=_e(next_href), next_title=_e(next_title),
                )
                write(ROOT / topic['resource']['href'], page(
                    topic['title'], body.rstrip(), '../', nav_area='fisica',
                    styles=styles, scripts=scripts,
                ))
    if write_backlog:
        write(ROOT / 'Tareas por desarrollar.md', _science_backlog(science))


def _science_backlog(data=None):
    """Genera el inventario de páginas y recursos de Ciencias."""
    if data is None:
        data = _science_data()
    lines = [
        '# Tareas por desarrollar',
        '',
        'Inventario de Ciencias de VirtualLab. Las unidades de Biología y Química se basan en la programación '
        'de Ciencias Naturales de Paulo VI (2026, pp. 43–66 y 67–90). El índice de Física reúne recursos organizados por grado.',
        '',
        '| Ruta | Temas en el índice | Páginas o proyectos disponibles | Lecciones o guías pendientes |',
        '| --- | ---: | ---: | ---: |',
    ]
    for subject, path in SCIENCE_ROUTES.items():
        info = data[subject]
        topics = [topic for group in info['groups'] for topic in group['topics']]
        available = sum(_science_topic_status(topic, subject)[1] for topic in topics)
        lines.append(f'| [{info["title"]}]({path}) | {len(topics)} | {available} | {len(topics) - available} |')
    physics = [topic for topic in TEMAS if topic['area'] == 'fisica']
    lines.extend([
        f'| [Física](fisica/index.html) | {len(physics)} | {len(physics)} | 0 |',
        '',
        'Un laboratorio, una actividad o un apoyo de Física puede estar disponible mientras se prepara la '
        'lección o guía propia. Aplicaciones reúne proyectos transversales de sexto a noveno y guías de Física, Biología y Química.',
        '',
        '## Orden para continuar',
        '',
        '- [x] Desarrollar [Los seres vivos están formados por células](biologia/index.html#celula) e integrar el laboratorio.',
        '- [x] Desarrollar [La química como ciencia](quimica/index.html#quimica-como-ciencia).',
        '- [x] Completar los cuatro períodos de Biología y Química de sexto.',
        '- [ ] Confirmar con el área los períodos tercero y cuarto de [Biología de octavo](biologia/index.html#octavo).',
        '- [x] Incorporar [aplicaciones transversales de sexto a noveno](ciencias/aplicaciones/index.html#sexto-a-noveno) con fuentes, paso a paso, bitácora y evaluación.',
        '- [x] Trasladar [proyectos de Física al catálogo](ciencias/aplicaciones/index.html?materia=fisica#temas) y documentar el [método científico y el trabajo escrito](ciencias/aplicaciones/index.html#actividad).',
        '- [x] Incorporar los proyectos de Biología y Química y ampliar Ambiente escolar y Medición y evidencia.',
        '- [x] Revisar las 30 páginas de Física y registrar las pruebas en [Verificación](VERIFICACION.md). Las futuras grabaciones propias se siguen en [Videos](VIDEOS.md).',
        '',
        'Al incorporar una lección, actualiza el recurso en [datos/ciencias.json](datos/ciencias.json) y vuelve a '
        'generar los índices y este inventario con el constructor. Los avances de otras materias están en '
        '[Continuidad](CONTINUIDAD.md) y [Estado de contenidos y videos](Estado%20de%20contenidos%20y%20videos.md).',
    ])
    for subject, path in SCIENCE_ROUTES.items():
        info = data[subject]
        lines.extend(('', f'## {info["title"]}'))
        for group in info['groups']:
            name = f'{group["label"]} · {group["title"]}' if group.get("label") else group["title"]
            lines.extend(('', f'### {name}', ''))
            if 'note' in group:
                lines.extend((group['note'], ''))
            for topic in group['topics']:
                label, complete = _science_topic_status(topic, subject)
                mark = 'x' if complete else ' '
                resource = topic.get('resource')
                support = f' · [{resource["label"]}]({resource["href"]})' if resource else ''
                lines.append(f'- [{mark}] [{topic["title"]}]({path}#{topic["id"]}) — {label}{support}')
    lines.extend(('', '## Física', '', 'Páginas revisadas y disponibles en el sitio. Consulta [el registro por tema](VERIFICACION.md) y [los videos](VIDEOS.md).'))
    for index, stage in enumerate(AREAS['fisica']['bloques']):
        lines.extend(('', f'### {stage}', ''))
        lines.extend(f'- [{topic["titulo"]}]({topic["ruta"]})' for topic in physics if topic['bloque'] == index)
    return '\n'.join(lines) + '\n'

def _catalog_grade_groups(area):
    grade_routes = json.loads((ROOT / 'datos/rutas-por-grado.json').read_text(encoding='utf-8'))[area]
    topics = {topic['id']: topic for topic in TEMAS if topic['area'] == area}
    grades = ('Sexto', 'Séptimo', 'Octavo', 'Noveno', 'Décimo', 'Undécimo')
    aliases = set()
    groups = []
    for (grade_id, slugs), grade in zip(grade_routes.items(), grades, strict=True):
        group = dict(id=grade_id, title=grade, topics=[], aliases=[])
        for slug in slugs:
            topic = topics[slug]
            stage = f'etapa-{topic["bloque"] + 1}'
            if stage not in aliases:
                aliases.add(stage)
                group['aliases'].append(stage)
            group['topics'].append(dict(
                id=f'{grade_id}-{slug}', title=topic['titulo'],
                description=topic.get('objetivo') or (resumen_de_fisica(slug) if area == 'fisica' else ''),
                status=topic['tipo'],
                resource=dict(type='leccion', href=topic['ruta'], label='Abrir el tema'),
            ))
        groups.append(group)
    if {slug for slugs in grade_routes.values() for slug in slugs} != topics.keys():
        raise ValueError(f'La ruta por grado de {area} debe incluir todos los temas del catálogo.')
    return groups


def _area_page(area, template=None):
    info = AREAS[area]
    groups = _catalog_grade_groups(area)
    descriptions = {
        'matematicas': 'Prueba con sexto, fracciones o funciones…',
        'geometria': 'Prueba con ángulos, volumen o décimo…',
        'estadistica': 'Prueba con datos, probabilidad o noveno…',
        'fisica': 'Prueba con séptimo, movimiento o electricidad…',
    }
    physics_styles = ('portada', 'indices', 'fisica-indice') if area == 'fisica' else ('portada', 'indices')
    return _matter_index_page(area, dict(
        title=info['nombre'], intro=info['descripcion'], tone=area,
        units_heading='Temas por grado', groups=groups, search_hint=descriptions[area],
        first_href='#' + groups[0]['id'],
    ), template, styles=physics_styles)


def _quick_practice(t, *, anchored=False):
    """Primera pregunta de la lección con comprobación y solución razonada."""
    anchor = ' id="practica"' if anchored else ''
    label = '    <p class="study-label">🧠 Comprueba lo aprendido</p>\n' if anchored else ''
    return (
      '  <!-- Práctica con comprobación -->\n'
      f'  <section class="vl-practice"{anchor}>\n'
      f'{label}'
      '    <h2>Ahora prueba tú</h2>\n'
      f'    <form data-answer="{t["respuesta"]}" data-explanation="{_e(t["explicacion"])}">\n'
      f'      <label for="respuesta">{_e(t["pregunta"])}</label>\n'
      '      <div class="vl-answer">\n'
      '        <input id="respuesta" name="respuesta" inputmode="decimal" '
      'autocomplete="off" required placeholder="Escribe un número">\n'
      '        <button class="vl-button" type="submit">Comprobar</button>\n'
      '      </div>\n'
      '      <p class="vl-feedback" role="status" aria-live="polite"></p>\n'
      '    </form>\n'
      '    <details>\n'
      '      <summary>Ver la solución razonada</summary>\n'
      f'      <p>{_e(t["explicacion"])}</p>\n'
      '    </details>\n'
      '  </section>\n'
    )


def _guide_body(t):
    """Cuerpo de una guía inicial: explicación, ejemplo, práctica y notas."""
    a = AREAS[t['area']]
    items = [x for x in TEMAS if x['area'] == t['area']]
    idx = items.index(t)

    prereq = (f'Antes de empezar, repasa <a href="{items[idx - 1]["id"]}.html">'
              f'{_e(items[idx - 1]["titulo"])}</a>.'
              if idx else 'Puedes empezar aquí. No necesitas haber completado otra lección.')

    # Bloques opcionales (solo se incluyen si el catálogo los define).
    extra = _ind(extra_examples(t), 2)
    practica = _ind(exercises(t), 2)
    notas = _ind(topic_notes(t), 2)
    apertura = t.get('apertura')
    pregunta_inicial = (
        '  <section class="vl-note" id="pregunta">\n'
        '    <p class="study-label">🔎 Pregunta inicial</p>\n'
        f'    <h2>{_e(apertura["titulo"])}</h2>\n'
        f'    <p>{_e(apertura["texto"])}</p>\n'
        '  </section>\n\n'
        if apertura else ''
    )
    conceptos = ''.join(
        '    <div class="vl-study-note vl-study-concept" data-kind="idea">\n'
        f'      <h3>{_e(concepto["titulo"])}</h3>\n'
        f'      <p>{_e(concepto["texto"])}</p>\n'
        '    </div>\n'
        for concepto in t.get('conceptos', [])
    )
    jumps = [('pregunta', 'Pregunta inicial')] if apertura else []
    jumps.extend((('conceptos', 'Teoría'), ('ejemplo', 'Ejemplo guiado'), ('practica', 'Práctica')))
    navigation = ''.join(f'<a href="#{target}">{label}</a>' for target, label in jumps)
    cierre = t.get('cierre') or (
        'Esta guía es una primera aproximación al tema. '
        'Intenta explicar el ejemplo con tus palabras y resolver una variante antes de continuar.'
    )

    return (
        '<article class="vl-lesson vl-study-guide">\n'
        f'  <a class="vl-back" href="index.html">← Ruta de {a["nombre"]}</a>\n'
        '  <header class="vl-guide-hero">\n'
        f'    <p class="vl-eyebrow">{a["bloques"][t["bloque"]]} / {_e(t["tipo"].upper())}</p>\n'
        f'    <h1>{_e(t["titulo"])}</h1>\n'
        f'    <p class="vl-intro">{_e(t["objetivo"])}</p>\n'
        '  </header>\n'
        f'  <nav class="vl-study-jump" aria-label="Secciones de la lección">{navigation}</nav>\n'
        f'  <p class="vl-prerequisite">{prereq}</p>\n'
        '\n'
        f'{pregunta_inicial}'
        '  <!-- Explicación principal -->\n'
        '  <section id="conceptos">\n'
        '    <p class="study-label">📖 Teoría</p>\n'
        f'    <h2>{"Conceptos esenciales" if conceptos else "La idea principal"}</h2>\n'
        f'    <p>{_e(t["teoria"])}</p>\n'
        f'{conceptos}'
        '  </section>\n'
        '\n'
        '  <!-- Ejemplo resuelto -->\n'
        '  <section class="vl-example" id="ejemplo">\n'
        '    <p class="study-label">💡 Ejemplo guiado</p>\n'
        '    <h2>Un ejemplo para entenderlo</h2>\n'
        f'    <p>{_e(t["ejemplo"])}</p>\n'
        '  </section>\n'
        + (f'\n{extra}\n' if extra else '')
        + '\n'
        f'{_quick_practice(t, anchored=True)}'
        + (f'\n{practica}\n' if practica else '')
        + (f'\n{notas}\n' if notas else '')
        + f'  <aside class="vl-help">{_e(cierre)}</aside>\n'
        f'{_ind(trail(t), 2)}\n'
        '</article>'
    )


def _number_lesson_body(t, template):
    """Construye una lección visual de números con contenido del catálogo."""
    marks = ('<  >  =', '+  −  ×  ÷', '26 = 6 × 4 + 2', '( ) → × ÷ → + −')
    if t['plantilla'] != 'operaciones':
        marks = [concept['marca'] for concept in t['conceptos']]
    cards = '\n'.join(
        '<div class="nl-concept">\n'
        f'  <span class="nl-concept-mark" aria-hidden="true">{_e(mark)}</span>\n'
        f'  <h3>{_e(concept["titulo"])}</h3>\n'
        f'  <p>{_e(concept["texto"])}</p>\n'
        '</div>'
        for mark, concept in zip(marks, t['conceptos'], strict=True)
    )
    examples = '\n'.join(
        '<details>\n'
        f'  <summary>{_e(example["titulo"])}</summary>\n'
        f'  <p>{_e(example["texto"])}</p>\n'
        '</details>'
        for example in t['ejemplos']
    )
    extras = {}
    if t['plantilla'] != 'operaciones':
        from laboratorios_numeros import LABORATORIOS

        laboratory = LABORATORIOS[t['plantilla']]
        video = t['video']
        extras = {
            'hero': _ind(laboratory['hero'], 4),
            'controls': _ind(laboratory['controls'], 4),
            'video_art': ''.join(f'<span>{_e(symbol)}</span>' for symbol in laboratory['art']),
            'video_heading': _e(video['encabezado']),
            'video_prompt': _e(video['pregunta']),
            'video_list': _ind('\n'.join(f'<li>{_e(point)}</li>' for point in video['repaso']), 10),
        }
    return template.format(
        title=_e(t['titulo']), objective=_e(t['objetivo']),
        opening_title=_e(t['apertura']['titulo']), opening_text=_e(t['apertura']['texto']),
        example=_e(t['ejemplo']), theory=_e(t['teoria']),
        concept_cards=_ind(cards, 6), examples=_ind(examples, 6),
        video_id=_e(t['video']['id']), video_title=_e(t['video']['titulo']),
        quick_practice=_ind(_quick_practice(t).rstrip(), 4),
        graded_practice=_ind(exercises(t), 4), notes=_ind(topic_notes(t), 2),
        end=_e(t['cierre']), trail=_ind(trail(t), 2), **extras,
    )


def _number_lesson_page(t, template=None):
    operations = t['plantilla'] == 'operaciones'
    asset = 'contar-comparar-y-operar' if operations else 'laboratorios-numeros'
    if template is None:
        filename = 'contar-comparar-y-operar.html' if operations else 'leccion-visual-numeros.html'
        template = (ROOT / 'scripts/plantillas' / filename).read_text(encoding='utf-8')
    styles = ('contar-comparar-y-operar',) if operations else ('contar-comparar-y-operar', asset)
    return page(
        t['titulo'], _number_lesson_body(t, template), '../', t['area'],
        styles=styles, scripts=(asset, 'fisica-video'),
    )


def _topic_page(t):
    if t.get('plantilla') in {'operaciones', 'enteros', 'potencias'}:
        return _number_lesson_page(t)
    return page(t['titulo'], _guide_body(t), '../', t['area'])


def build_applications(science=None):
    if science is None:
        science = _science_data()
    write(ROOT / 'ciencias/index.html', _science_page(data=science))
    directory = ROOT / 'ciencias/aplicaciones'
    directory.mkdir(parents=True, exist_ok=True)
    write(directory / 'index.html', _science_subject_page('aplicaciones', data=science))
    projects = project_data()
    keys = [topic['id'] for group in science['aplicaciones']['groups'] for topic in group['topics']]
    for slug, following in zip(keys, keys[1:] + keys[:1]):
        write(directory / f'{slug}.html', render_project(slug, projects, following, page))
    write(ROOT / 'Tareas por desarrollar.md', _science_backlog(science))


def build(only=None):
    """Genera la portada, los índices de área y las guías del catálogo."""
    build_entry_pages()
    (ROOT / 'ciencias').mkdir(exist_ok=True)
    science = _science_data()
    (ROOT / 'areas/matematicas').mkdir(parents=True, exist_ok=True)
    write(ROOT / 'areas/matematicas/index.html', _math_area_page())
    build_science_lessons(science)
    build_applications(science)
    build_noveno(write, page, only)

    # Índices de área
    for a in AREAS:
        if only and a != only:
            continue
        (ROOT / a).mkdir(exist_ok=True)
        write(ROOT / a / 'index.html', _area_page(a))

    # Guías iniciales (los temas sin 'origen' ni plantilla de Física)
    for t in TEMAS:
        if 'origen' in t or t.get('plantilla') == 'fisica' or (only and t['area'] != only):
            continue
        write(ROOT / t['ruta'], _topic_page(t))

    # Lecciones de Física (plantillas interactivas y acompañamiento)
    if not only or only == 'fisica':
        from fisica import build_physics
        build_physics(TEMAS, page, trail)


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument('--area', choices=list(AREAS))
    scope.add_argument('--aplicaciones', action='store_true')
    scope.add_argument('--materia', choices=('biologia', 'quimica'))
    scope.add_argument('--indices', action='store_true')
    scope.add_argument('--noveno', action='store_true')
    args = parser.parse_args()
    if args.aplicaciones:
        build_applications()
    elif args.materia:
        build_science_lessons(subjects=(args.materia,))
        build_noveno(write, page, args.materia)
    elif args.noveno:
        build_noveno(write, page)
        build_entry_pages()
        for area in AREAS:
            write(ROOT / area / 'index.html', _area_page(area))
        science = _science_data()
        for subject in ('biologia', 'quimica'):
            write(ROOT / subject / 'index.html', _science_subject_page(subject, data=science))
        write(ROOT / 'Tareas por desarrollar.md', _science_backlog(science))
    elif args.indices:
        build_entry_pages()
        for area in AREAS:
            write(ROOT / area / 'index.html', _area_page(area))
        for subject in ('biologia', 'quimica'):
            write(ROOT / subject / 'index.html', _science_subject_page(subject))
    else:
        build(args.area)
    print('Páginas generadas desde el catálogo.')
