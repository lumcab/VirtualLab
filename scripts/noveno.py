"""Renderiza el itinerario de Noveno y sus lecciones a partir del temario local."""

import html
import json
from pathlib import Path
from cuadernillos import bloque_cuadernillos, cuadernillos, enlace

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'datos/noveno.json'
FLOW = '<div class="n9-flow-stage" aria-hidden="true"></div>'
BARS = '<div class="n9-bars-stage" aria-hidden="true"><span></span><span></span><span></span><span></span></div>'
EXTRA_VISUALS = {
    'funciones-y-graficas': 'entradas',
    'modelos-polinomicos-y-composicion': 'composicion',
    'funciones-exponenciales-y-logaritmos': 'exponencial',
    'sucesiones-y-patrones': 'sucesion',
    'sumas-y-series': 'serie',
    'cuerpos-volumenes-y-unidades': 'volumen',
    'razones-trigonometricas': 'trigonometria',
    'conteo-y-combinatoria': 'conteo',
}

VISUAL_LABS = {
    'entradas': (
        'Cambia la entrada y observa la salida',
        'Predice cuál salida será mayor con x = −3. Luego prueba x = 3 y compara las dos reglas.',
        FLOW, [('x', 'Entrada x', -4, 4, -3)],
        '<label for="visual-regla">Regla</label><select id="visual-regla" name="regla">'
        '<option value="lineal">f(x) = 2x + 1</option><option value="cuadrada">f(x) = x²</option></select>',
    ),
    'composicion': (
        'Invierte el orden de dos funciones',
        'Usa f(x) = x² y g(x) = x + 2. Predice qué ocurre cuando aplicas primero g y luego f.',
        FLOW, [('x', 'Entrada x', -4, 4, 2)], '',
    ),
    'exponencial': (
        'Recorre el crecimiento y el decrecimiento',
        'Compara lo que sucede cuando cada paso duplica el valor anterior con lo que sucede cuando lo reduce a la mitad.',
        BARS, [],
        '<label for="visual-factor">Factor por paso</label><select id="visual-factor" name="factor">'
        '<option value="1">Duplicar</option><option value="-1">Dividir entre 2</option></select>',
    ),
    'sucesion': (
        'Construye cuatro términos',
        'Fija el primer término y cambia solo la diferencia. Predice qué permanece igual y qué se separa.',
        BARS, [('a', 'Primer término', 1, 4, 2), ('d', 'Diferencia', 1, 5, 2)], '',
    ),
    'serie': (
        'Acumula sumas parciales',
        'El primer término vale 1 y cada término siguiente vale la mitad del anterior. Añade términos y observa la distancia al límite.',
        '<div class="n9-series-stage" aria-hidden="true"><i></i></div>',
        [('n', 'Número de términos', 1, 8, 2)], '',
    ),
    'volumen': (
        'Aumenta la altura del prisma',
        'Conserva la base de 4 cm por 3 cm. Predice si la capacidad se duplica al duplicar solo la altura.',
        '<div class="n9-volume-stage" aria-hidden="true"><i></i></div>',
        [('h', 'Altura en cm', 1, 8, 3)], '',
    ),
    'trigonometria': (
        'Cambia el ángulo de elevación',
        'Conserva el cateto adyacente en 4 m. Predice qué sucede con el cateto opuesto a medida que crece el ángulo.',
        '<div class="n9-triangle-stage" aria-hidden="true"><i></i></div>',
        [('angulo', 'Ángulo en grados', 15, 60, 30)], '',
    ),
    'conteo': (
        'Compara equipos con cargos y sin cargos',
        'Elige la cantidad de candidatos y de integrantes. Predice por qué asignar cargos produce más resultados para el mismo tamaño de equipo.',
        FLOW, [('n', 'Candidatos', 3, 8, 6), ('k', 'Integrantes', 1, 3, 3)], '',
    ),
    'parabola': (
        'Mueve el vértice',
        'Predice qué le pasa al vértice y a la abertura al variar un solo parámetro.',
        '<canvas width="360" height="260" aria-hidden="true"></canvas>',
        [('h', 'Desplazamiento h', -3, 3, 0), ('k', 'Desplazamiento k', -3, 3, 0)],
        '<label for="visual-a">Coeficiente a</label><select id="visual-a" name="a">'
        '<option value="1">1</option><option value="2">2</option>'
        '<option value="-1">−1</option><option value="-2">−2</option></select>',
    ),
    'circulo': (
        'Aumenta el radio',
        'Compara el borde y la superficie. ¿Qué pasa con ambos cuando se duplica el radio?',
        '<div class="n9-disk-stage" aria-hidden="true"><div class="n9-disk"><span>r</span></div></div>',
        [('radio', 'Radio en cm', 1, 6, 2)],
        '',
    ),
    'dispersion': (
        'Mueve el dato extremo',
        'Los tres primeros datos son 2, 4 y 6. Aumenta el cuarto dato y compara la media, la mediana y el rango.',
        '<div class="n9-bars-stage" aria-hidden="true"><span>2</span><span>4</span><span>6</span><span>8</span></div>',
        [('extremo', 'Cuarto dato', 6, 20, 8)],
        '',
    ),
    'ph': (
        'Lee el medidor virtual',
        'Mueve el cursor y clasifica una muestra acuosa a 25 °C. El color es una ayuda visual del modelo.',
        '<div class="n9-ph-scale" aria-hidden="true"><span class="n9-ph-tick"></span></div>',
        [('ph', 'pH de la muestra', 0, 14, 7)],
        '',
    ),
    'herencia': (
        'Construye un cuadro de Punnett',
        'Cambia los dos genotipos. Predice qué proporción de las casillas tendrá aa antes de leer el resultado.',
        '<table class="n9-punnett" aria-label="Cuadro de Punnett"></table>',
        [],
        '<label for="visual-padre1">Genotipo 1</label><select id="visual-padre1" name="padre1">'
        '<option>AA</option><option selected>Aa</option><option>aa</option></select>'
        '<label for="visual-padre2">Genotipo 2</label><select id="visual-padre2" name="padre2">'
        '<option>AA</option><option selected>Aa</option><option>aa</option></select>',
    ),
}


def _escape(value):
    return html.escape(str(value))


def _indent(value, count):
    return '\n'.join((' ' * count + line) if line else '' for line in value.splitlines())


def _practice_card(code, practice):
    prompt, answers, hint, solution = practice
    anchor = code.lower()
    if isinstance(answers, list):
        ordered = answers[(int(code[1:]) - 1) % 3:] + answers[:(int(code[1:]) - 1) % 3]
        options = []
        for index, option in enumerate(ordered):
            correct = option == answers[0]
            mark = ' data-correct' if correct else ''
            required = ' required' if index == 0 else ''
            reason = 'Compara tu razonamiento con la solución.' if correct else hint
            options.append(
                f'<label><input type="radio" name="opcion"{required}{mark} data-reason="{_escape(reason)}"> '
                f'{_escape(option)}</label>'
            )
        fields = '\n'.join(options)
        check = 'data-choice'
    else:
        fields = (
            '<label>Tu respuesta'
            f'<input type="text" autocomplete="off" required data-expected="{_escape(answers)}"></label>'
        )
        check = 'data-written-answer'
    return f"""<article class="n9-bank-item" id="{anchor}">
  <form class="n9-question" {check} aria-labelledby="{anchor}-titulo">
    <span class="n9-bank-code">{code}</span>
    <h3 id="{anchor}-titulo">{_escape(prompt)}</h3>
{_indent(fields, 4)}
    <button type="submit">Comprobar</button>
    <p class="vl-feedback" role="status"></p>
    <details><summary>Pista</summary><p>{_escape(hint)}</p></details>
    <details><summary>Solución razonada</summary><p>{_escape(solution)}</p></details>
  </form>
</article>"""


def _case_lab(lesson):
    options = '\n'.join(
        f'    <option value="{index}">{_escape(title)}</option>'
        for index, (title, _, _) in enumerate(lesson['cases'])
    )
    panels = '\n'.join(
        f'  <section data-case-panel="{index}">\n'
        f'    <h3>{_escape(title)}</h3>\n'
        f'    <p>{_escape(prediction)}</p>\n'
        f'    <details><summary>Comprobar mi predicción</summary><p>{_escape(outcome)}</p></details>\n'
        '  </section>'
        for index, (title, prediction, outcome) in enumerate(lesson['cases'])
    )
    return f"""<section class="n9-section n9-lab" id="laboratorio">
  <div class="n9-lab-copy">
    <p class="n9-kicker">Laboratorio de casos</p>
    <h2>{_escape(lesson['lab'])}</h2>
    <p>Elige un caso, formula tu predicción y abre el resultado. Cambia el caso y explica qué variable cambió.</p>
  </div>
  <div class="n9-panel" data-n9-case-lab>
    <div class="n9-control" data-case-controls hidden>
      <label for="caso">Caso de estudio</label>
      <select id="caso">
{options}
      </select>
    </div>
{_indent(panels, 2)}
  </div>
</section>"""


def _visual_lab(kind):
    title, prompt, graphic, ranges, choices = VISUAL_LABS[kind]
    sliders = '\n'.join(
        f'<div class="n9-control"><label for="visual-{key}">{_escape(label)} '
        f'<output for="visual-{key}"></output></label><input id="visual-{key}" name="{key}" '
        f'type="range" min="{low}" max="{high}" value="{value}"></div>'
        for key, label, low, high, value in ranges
    )
    return f"""<section class="n9-section n9-lab" id="simulador-{kind}" data-vl-laboratory data-noveno-visual="{kind}" hidden>
  <div class="n9-lab-copy"><p class="n9-kicker">Simulador</p><h2>{_escape(title)}</h2><p>{_escape(prompt)}</p></div>
  <div class="n9-panel n9-visual-panel">
    {graphic}
{_indent(sliders, 4)}
    <div class="n9-visual-choices">{choices}</div>
    <p class="n9-live" data-visual-result role="status"></p>
  </div>
</section>"""


def _lesson(lesson, meta, links, page):
    area, order, previous, following = meta
    card = lesson['card']
    panels = '\n'.join(
        f'<section class="n9-card n9-theory-card" id="idea-{index}"><h3>{_escape(title)}</h3><p>{_escape(text)}</p></section>'
        for index, (title, text) in enumerate(lesson['concepts'], 1)
    )
    buttons = '\n'.join(
        f'<button type="button" class="v2-tab{" active" if index == 1 else ""}" '
        f'data-tab="idea-{index}">{_escape(title)}</button>'
        for index, (title, _) in enumerate(lesson['concepts'], 1)
    )
    cards = '\n'.join(
        _practice_card(f'{lesson["code"]}{index:02}', practice)
        for index, practice in enumerate(lesson['practice'], 1)
    )
    back_href, back_title = links[previous]
    next_href, next_title = links[following]
    title = _escape(lesson['title'])
    prompt, answer = map(_escape, lesson['opening'])
    example, explanation = map(_escape, lesson['example'])
    visual_type = lesson.get('interactive') or EXTRA_VISUALS.get(lesson['id'])
    visual = _visual_lab(visual_type) if visual_type else ''
    related = ''
    if 'related' in lesson:
        target, label = map(_escape, lesson['related'])
        related = f'<p><a href="../{target}">Continuar con {label} →</a></p>'
    subject = _escape(lesson['path'].split('/')[0])
    body = f"""<article class="n9 n9-year-lesson" data-n9-subject="{subject}">
  <nav class="n9-breadcrumb" aria-label="Ubicación"><a href="../noveno/index.html">Noveno</a><span>{_escape(area)}</span></nav>
  <header class="n9-hero">
    <div>
      <p class="n9-kicker">Noveno · {_escape(order)}</p>
      <h1>{title}</h1>
      <p class="n9-deck">{_escape(lesson['goal'])}</p>
      <ul class="vl-topic-points">{''.join(f'<li>{_escape(name)}</li>' for name, _ in lesson['concepts'][:3])}</ul>
      <nav class="n9-hero-actions" aria-label="Empezar el tema">
        <a class="n9-cta" href="#mision">Empezar la lección ↓</a>
        <a href="#laboratorio">Ir al laboratorio ↓</a>
      </nav>
    </div>
    <figure class="n9-hero-figure n9-year-figure">
      <p class="n9-kicker">{_escape(card[0])}</p>
      <strong class="n9-hero-formula">{_escape(card[1])}</strong>
      <figcaption>{_escape(card[2])}</figcaption>
    </figure>
  </header>
  <nav class="n9-jump" aria-label="Secciones de la lección">
    <a href="#mision">Pregunta inicial</a><a href="#conceptos">Comprende</a><a href="#ejemplo">Ejemplo guiado</a>
    <a href="#laboratorio">Experimenta</a>{('<a href="#simulador-' + visual_type + '">Simulador</a>') if visual_type else ''}
    <a href="#ejercicios-propuestos">Ejercicios propuestos</a>
  </nav>
  <section class="n9-section n9-card n9-entry" id="mision">
    <p class="study-label">🔎 Pregunta inicial</p>
    <h2>{prompt}</h2><details><summary>Piensa antes de abrir la explicación</summary><p>{answer}</p></details>
  </section>
  <section class="n9-section" id="conceptos">
    <p class="study-label">📖 Teoría</p>
    <h2>Conceptos esenciales</h2>
    <div class="n9-tabs" data-lesson-tabs="Conceptos esenciales">
{_indent(buttons, 6)}
    </div>
    <div class="n9-tab-panels">
{_indent(panels, 6)}
    </div>
  </section>
  <section class="n9-section n9-card" id="ejemplo">
    <p class="study-label">💡 Ejemplo guiado</p><h2>{example}</h2><p>{explanation}</p>
    {related}
  </section>
{_indent(_case_lab(lesson), 2)}
{_indent(visual, 2)}
  <section class="n9-section" id="ejercicios-propuestos">
    <p class="study-label">🧠 Comprueba lo aprendido</p>
    <h2>Ejercicios propuestos</h2>
    <p>Resuelve en tu cuaderno y luego comprueba. Cada tarjeta tiene pista y solución razonada.</p>
    <div class="n9-grid">
{_indent(cards, 6)}
    </div>
  </section>
  <nav class="n9-section n9-next" aria-label="Continuar la ruta">
    <a href="{_escape(back_href)}">← {_escape(back_title)}</a>
    <a href="{_escape(next_href)}">{_escape(next_title)} →</a>
  </nav>
</article>"""
    nav_area = 'fisica' if area in ('Biología', 'Química') else 'matematicas'
    return page(lesson['title'], body, '../', nav_area=nav_area, styles=('noveno-periodo-1', 'noveno'),
                scripts=('pestanas-leccion', 'noveno-periodo-1', 'noveno'))


def _route_groups(routes, links):
    groups = []
    for subject, units in routes:
        subject_id = subject['id']
        books = cuadernillos('noveno', subject_id)
        periodical = {book['periodo']: book for book in books if book['periodo'] is not None}
        annual = bloque_cuadernillos('noveno', subject_id) if books and not periodical else ''
        cards = []
        for period, (label, ids) in enumerate(units, 1):
            items = '\n'.join(
                f'    <li><a href="{_escape(links[key][0])}">{_escape(links[key][1])}</a></li>'
                for key in ids
            )
            download = f'  {enlace(periodical[period])}\n' if period in periodical else ''
            cards.append(
                f'<section class="n9-card"><h3>{_escape(label)}</h3>\n'
                f'  <ul>\n{items}\n  </ul>\n{download}</section>'
            )
        panels = '\n'.join(cards)
        groups.append(
            f'<section class="n9-section" id="{subject_id}"><h2>{_escape(subject["title"])}</h2>\n'
            f'{_indent(annual, 2)}'
            f'  <div class="n9-grid">\n{_indent(panels, 4)}\n  </div>\n</section>'
        )
    return '\n'.join(groups)


def build_noveno(write, page, only=None, *, update_index=True):
    data = json.loads(DATA.read_text(encoding='utf-8'))
    lessons = {lesson['id']: lesson for lesson in data['lessons']}
    if len(lessons) != len(data['lessons']) or len({item['code'] for item in lessons.values()}) != len(lessons):
        raise ValueError('Hay temas o códigos de ejercicios repetidos en Noveno.')
    links = dict(data['existing'])
    links['noveno'] = ['../noveno/index.html', 'Ruta de Noveno']
    for key, lesson in lessons.items():
        links[key] = ['../' + lesson['path'], lesson['title']]
    for subject, units in data['routes']:
        ordered = [(key, label) for label, ids in units for key in ids]
        for index, (key, order) in enumerate(ordered):
            if key not in lessons or (only and only != subject['id']):
                if not update_index and key in data['existing'] and only == subject['id']:
                    href, _ = data['existing'][key]
                    path = ROOT / href.removeprefix('../')
                    write(path, path.read_text(encoding='utf-8'))
                continue
            previous = ordered[index - 1][0] if index else 'noveno'
            next_key = ordered[index + 1][0] if index + 1 < len(ordered) else 'noveno'
            meta = subject['title'], order, previous, next_key
            lesson = lessons[key]
            write(ROOT / lesson['path'], _lesson(lesson, meta, links, page))
    if not update_index:
        return
    jumps = '\n'.join(
        f'  <a href="#{subject["id"]}">{_escape(subject["title"])}</a>'
        for subject, _ in data['routes']
    )
    groups = _route_groups(data['routes'], links)
    body = f"""<article class="n9 n9-year">
  <header class="noveno-hero">
    <div>
      <p class="n9-kicker">Grado noveno</p>
      <h1>Matemáticas y Ciencias de Noveno</h1>
      <p class="n9-deck">Elige una materia para ver sus temas, laboratorios y ejercicios.</p>
    </div>
    <nav class="noveno-downloads" id="cuadernillos" aria-labelledby="noveno-downloads-title">
      <h2 id="noveno-downloads-title">Cuadernillos para imprimir</h2>
      <a href="#matematicas">Matemáticas por período <span aria-hidden="true">↓</span></a>
      <a href="#cuadernillos-noveno-geometria">Geometría <span aria-hidden="true">↓</span></a>
      <a href="#cuadernillos-noveno-estadistica">Estadística <span aria-hidden="true">↓</span></a>
    </nav>
  </header>
  <nav class="n9-jump" aria-label="Materias de Noveno">
{_indent(jumps, 2)}
  </nav>
{_indent(groups, 2)}
</article>"""
    (ROOT / 'noveno').mkdir(exist_ok=True)
    write(ROOT / 'noveno/index.html', page('Noveno', body, '../', styles=('noveno-periodo-1', 'noveno', 'cuadernillos', 'entrada')))
