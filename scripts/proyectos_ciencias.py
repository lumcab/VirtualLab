"""Genera las guías de Aplicaciones de las ciencias desde datos del proyecto."""
import html
import json
from pathlib import Path

from fisica import render_video

ROOT = Path(__file__).resolve().parents[1]
_e = html.escape


def project_data():
    return json.loads((ROOT / 'datos/proyectos-ciencias.json').read_text(encoding='utf-8'))


def _list(entries):
    return '<ul>' + ''.join(f'<li>{_e(entry)}</li>' for entry in entries) + '</ul>'


def _sources(entries):
    items = []
    for title, description, *links in entries:
        content = f'<strong>{_e(title)}</strong><span>{_e(description)}</span>'
        if links:
            url = links[0]
            attrs = ' target="_blank" rel="noopener"' if url.startswith('https://') else ''
            href = url if attrs else '../../' + url
            arrow = '↗' if attrs else '→'
            content = f'<a href="{_e(href)}"{attrs}>{content}<span class="project-source-arrow" aria-hidden="true">{arrow}</span></a>'
        items.append(f'<li>{content}</li>')
    return '<ul class="project-sources">\n' + '\n'.join(items) + '\n</ul>'


def _field(index, field):
    title, kind, *opts = field
    key = f'observacion-{index}'
    optional = 'optional' in opts
    required = '' if optional else ' required'
    if optional:
        title += ' (opcional)'
    if kind == 'select':
        choices = ''.join(f'<option>{_e(choice)}</option>' for choice in opts[0])
        control = f'<select id="{key}" name="{key}"{required}><option value="">Selecciona</option>{choices}</select>'
    elif kind == 'number':
        low, high = opts[:2]
        step = '0.1' if optional or 'decimal' in opts else '1'
        control = (f'<input id="{key}" name="{key}" type="number" min="{low}" max="{high}" '
                   f'step="{step}"{required}>')
    else:
        control = f'<input id="{key}" name="{key}" type="text" maxlength="120"{required} autocomplete="off">'
    return f'<label for="{key}">{_e(title)}{control}</label>'


def render_project(slug, data, following, page, template=None):
    if template is None:
        template = (ROOT / 'scripts/plantillas/proyecto-aplicado.html').read_text(encoding='utf-8')
    item = data[slug]
    media = ''
    if 'video' in item:
        video_id, video_title, author, prompt = item['video']
        player = render_video(dict(id=video_id, titulo=video_title, credito=author, descripcion=prompt),
                              item['title'], anchor='video-proyecto')
        media = f'<details class="project-video"><summary>Ver el video de apoyo</summary>{player}</details>'
    subject = item['materia']
    classification = ' · '.join(filter(None, (
        PROJECT_SUBJECTS.get(subject, 'Aplicación escolar'),
        PROJECT_TOPICS[item['tema']] if subject or 'grade' in item else '',
        item.get('grade', '' if subject else 'Sexto a noveno'),
    )))
    investigation = ''
    if 'investigation' in item:
        plan = item['investigation']
        investigation = (
            '<section class="project-section" id="investigacion" aria-labelledby="investigacion-titulo">'
            '<h2 id="investigacion-titulo">Qué vas a investigar</h2>'
            '<div class="project-investigation">'
            f'<article class="project-panel project-theory"><h3>{_e(plan["question"])}</h3>'
            f'<p>{_e(plan["theory"])}</p></article>'
            f'<article class="project-panel"><h3>Hipótesis de ejemplo</h3><p>{_e(plan["hypothesis"])}</p></article>'
            f'<article class="project-panel"><h3>Cómo hacer una prueba justa</h3><p>{_e(plan["variables"])}</p></article>'
            '</div></section>'
        )
    choices = '\n'.join(
        f'<article class="project-panel"><h4>{_e(title)}</h4><p><strong>{_e(material)}</strong></p>'
        f'<p>{_e(method)}</p></article>'
        for title, material, method in item['choices']
    )
    steps = '\n'.join(
        f'<li><article><h3>{_e(title)}</h3><p>{_e(instruction)}</p></article></li>'
        for title, instruction in item['steps']
    )
    options = '\n'.join(
        f'<label class="project-option"><input type="radio" name="decision" value="{index}" '
        f'data-feedback="{_e(feedback)}" required><span>{_e(option)}</span></label>'
        for index, (option, feedback) in enumerate(item['options'])
    )
    example = item['example']
    bars = '\n'.join(
        f'<div><dt>{_e(label)}</dt><dd><meter min="0" max="{example["max"]}" value="{value}" '
        f'aria-label="{_e(label)}">{value}</meter><strong>{value}</strong></dd></div>'
        for label, value in zip(example['labels'], example['values'])
    )
    rubric = '\n'.join(
        f'<div><h4>{_e(title)}</h4><p>{_e(description)}</p>'
        f'<label data-rubric-field hidden>Puntuación para {_e(title.lower())}'
        f'<select name="criterio-{i}"><option value="">Elige una opción</option>'
        '<option value="0">0 · Falta</option><option value="1">1 · En proceso</option>'
        '<option value="2">2 · Logrado</option></select></label></div>'
        for i, (title, description) in enumerate(item['rubric'])
    )
    labels = [field[0] for field in item['fields']]
    figure = ''
    if 'figure' in item:
        filename, alt, caption = item['figure']
        figure = (
            f'<figure class="project-method-photo"><img src="../../assets/proyectos/{_e(filename)}.webp" '
            f'alt="{_e(alt)}" loading="lazy"><figcaption>{_e(caption)}</figcaption></figure>'
        )
    expected = ''
    if 'expected' in item:
        model = item['expected']
        parts = ''.join(f'<li>{_e(part)}</li>' for part in model['parts'])
        expected = (
            '<section class="project-section" id="montaje" aria-labelledby="montaje-titulo">'
            '<h2 id="montaje-titulo">Cómo debería quedar</h2>'
            '<div class="project-panel"><figure class="project-expected">'
            f'<figcaption>Partes del montaje o del modelo</figcaption><ol class="project-model-parts">{parts}</ol>'
            f'</figure><p>{_e(model["arrangement"])}</p><h3>Qué esperar de la prueba</h3>'
            f'<p>{_e(model["result"])}</p>{figure}</div></section>'
        )
        figure = ''
    body = template.format(
        slug=_e(slug), title=_e(item['title']), accent=_e(item['accent']), intro=_e(item['intro']),
        classification=_e(classification), investigation=investigation,
        investigation_link='<a href="#investigacion">Qué vas a investigar</a>' if investigation else '',
        duration=_e(item['duration']), product=_e(item['product']), care=_e(item['care']),
        supplies=_list(item['supplies']), sources=_sources(item['sources']),
        choices_block=f'<div class="project-choices">{choices}</div>' if choices else '',
        video=media, figure=figure, choice_title='<h3 class="project-subheading">Opciones para tu equipo</h3>' if choices else '', expected=expected, expected_link='<a href="#montaje">Cómo debería quedar</a>' if expected else '', steps=steps, correct=item['correct'], question=_e(item['question']), options=options,
        solution=_e(item['options'][item['correct']][1]), unit=_e(example['unit']), bars=bars,
        reading=_e(example['reading']), extra=f'<p>{_e(item["extra"])}</p>' if 'extra' in item else '',
        relation=','.join(str(i) for i in item.get('relation', [])),
        fields='\n'.join(_field(i, field) for i, field in enumerate(item['fields'])),
        headers=''.join(f'<th scope="col">{_e(label)}</th>' for label in labels),
        paper=_list(labels), evidence=_list(item['evidence']), rubric=rubric,
        next_url=_e(following + '.html'), next_title=_e(data[following]['title']),
    )
    return page(item['title'], body.rstrip(), '../../', nav_area='fisica',
                styles=('portada', 'indices', 'fisica-lab', 'proyectos-ciencias'),
                scripts=('fisica-video', 'proyectos-ciencias'))


PROJECT_SUBJECTS = {
    'fisica': 'Física',
    'biologia': 'Biología',
    'quimica': 'Química',
}
PROJECT_TOPICS = {
    'transferencia-calor': 'Transferencia de calor',
    'calorimetria': 'Calorimetría y cambios de fase',
    'termodinamica': 'Termodinámica y gases',
    'mecanica-de-fluidos': 'Mecánica de fluidos',
    'mecanica': 'Mecánica y movimiento',
    'electricidad': 'Electricidad y electromagnetismo',
    'magnetismo': 'Magnetismo',
    'optica': 'Óptica y luz',
    'ondas': 'Ondas y sonido',
    'fisica-moderna': 'Física moderna',
    'plantas': 'Germinación y crecimiento',
    'cuerpo': 'El cuerpo y sus respuestas',
    'evolucion': 'Evolución',
    'mezclas': 'Mezclas y disoluciones',
    'materia': 'Propiedades y cambios de la materia',
    'acidos': 'Ácidos, bases e indicadores',
    'ambiente': 'Ambiente escolar',
    'medicion': 'Medición y evidencia',
}


def project_groups(data=None):
    """Agrupa las guías por materia y tema respetando el orden del catálogo."""
    if data is None:
        data = project_data()
    buckets = {}
    for slug, item in data.items():
        subject, topic = item['materia'], item['tema']
        label = PROJECT_SUBJECTS.get(subject, '')
        key = f'{subject}-{topic}' if subject else topic
        group = buckets.setdefault(key, dict(
            id=key, title=PROJECT_TOPICS[topic], subject=subject, topic=topic, label=label, topics=[]
        ))
        group['topics'].append({
            'id':slug, 'title':item['title'], 'description':item['summary'], 'accent':item['accent'],
            'duration':item['duration'], 'grade':item.get('grade', ''),
            'resource':dict(type='proyecto', href=f'ciencias/aplicaciones/{slug}.html', label='Abrir la guía'),
        })
    return sorted(buckets.values(), key=lambda g: (
        list(PROJECT_SUBJECTS).index(g['subject']) if g['subject'] else -1, list(PROJECT_TOPICS).index(g['topic'])
    ))


def render_catalog(info, page, template=None):
    if template is None:
        template = (ROOT / 'scripts/plantillas/aplicaciones.html').read_text(encoding='utf-8')
    groups = info['groups']
    lower = []
    blocks = []
    for group in groups:
        group_id = _e(group['id'])
        subject = _e(group['subject'])
        topic = _e(group['topic'])
        label = _e(group['label'])
        group_name = _e(group['title'])
        cards = []
        for card in group['topics']:
            slug = _e(card['id'])
            terms = ' '.join((group['label'], group['title'], card['grade'], card['title'], slug, card['description']))
            metadata = ' · '.join(filter(None, (card['grade'], card['duration'])))
            cards.append(
                f'<a class="vl-topic science-topic estadistica" id="{slug}" href="{slug}.html" '
                f'data-accent="{_e(card["accent"])}" data-project-card="{_e(terms)}">\n'
                f'  <small class="science-topic-status">{_e(metadata)}</small>\n'
                f'  <h3>{_e(card["title"])}</h3><p>{_e(card["description"])}</p>\n'
                '  <span class="science-topic-action">Abrir la guía <span aria-hidden="true">→</span></span>\n'
                '</a>'
            )
        pieces = '\n'.join(cards)
        caption = f'<p>{label}</p>' if label else ''
        destination = blocks if subject else lower
        kind = ' data-project-group' if subject else ''
        destination.append(
            f'<section class="vl-block project-theme" id="{group_id}"{kind} '
            f'data-subject="{subject}" data-topic="{topic}" aria-labelledby="{group_id}-label">\n'
            f'  <div class="project-theme-title">{caption}<h3 id="{group_id}-label">{group_name}</h3></div>\n'
            f'  <div class="vl-topic-list">\n{pieces}\n  </div>\n</section>'
        )
    counts = {key:sum(len(g['topics']) for g in groups if g['subject'] == key) for key in PROJECT_SUBJECTS}
    subjects = '\n'.join(
        f'<option value="{key}">{_e(title)}{" · en preparación" if not counts[key] else ""}</option>'
        for key, title in PROJECT_SUBJECTS.items()
    )
    themes = []
    for key, title in PROJECT_TOPICS.items():
        owners = ' '.join(g['subject'] for g in groups if g['subject'] and g['topic'] == key)
        if owners:
            themes.append(f'<option value="{key}" data-subjects="{_e(owners)}">{_e(title)}</option>')
    shortcuts = '\n'.join(
        f'<a class="project-button" href="?materia={key}#temas">{_e(title)} <span>{counts[key]}</span></a>'
        for key, title in PROJECT_SUBJECTS.items() if counts[key]
    )
    body = template.format(
        title=_e(info['title']), shortcuts=shortcuts, intro=_e(info['intro']), units_heading=_e(info['units_heading']),
        subjects=subjects, themes='\n'.join(themes), blocks='\n'.join(blocks), lower='\n'.join(lower),
    )
    return page(info['title'], body.rstrip(), '../../', nav_area='fisica',
                styles=('portada','indices','proyectos-ciencias'), scripts=('catalogo-proyectos',))
