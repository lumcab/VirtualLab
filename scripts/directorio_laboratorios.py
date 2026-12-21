"""Encuentra prácticas publicadas por su ancla o por data-vl-laboratory."""
from html.parser import HTMLParser
import re


SUBJECTS = {
    'matematicas': 'Matemáticas',
    'geometria': 'Geometría',
    'estadistica': 'Estadística',
    'biologia': 'Biología',
    'quimica': 'Química',
    'fisica': 'Física',
}

LAB_ANCHOR = re.compile(
    r'laboratorio(?:-[a-z]+)?|sec-sim(?:-\d+)?|simulador(?:-[a-z-]+)?|'
    r'sec-conv|mesa-interactiva|osciloscopio|pendulo|modelo-semivida|sec-phet'
)


class LessonLaboratories(HTMLParser):
    """Lee los títulos de la lección y las actividades con enlace directo."""

    def __init__(self, source):
        super().__init__()
        self.title = ''
        self.labs = []
        self.anchor = None
        self.heading = None
        self.parts = []
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'section':
            anchor = attrs.get('id', '')
            if anchor and attrs.get('data-vl-laboratory'):
                self.labs.append((anchor, attrs['data-vl-laboratory']))
                self.anchor = None
            else:
                self.anchor = anchor if anchor and (
                    'data-vl-laboratory' in attrs or LAB_ANCHOR.fullmatch(anchor)
                ) else None
        if tag == 'h1' or (tag == 'h2' and self.anchor):
            self.heading = tag
            self.parts = []

    def handle_data(self, data):
        if self.heading:
            self.parts.append(data)

    def handle_endtag(self, tag):
        if tag != self.heading:
            return
        title = ' '.join(''.join(self.parts).split())
        if tag == 'h1':
            self.title = title
        elif self.anchor and title:
            self.labs.append((self.anchor, title))
            self.anchor = None
        self.heading = None


def published_laboratories(root, subject):
    for path in sorted((root / subject).glob('*.html')):
        if path.name == 'index.html':
            continue
        lesson = LessonLaboratories(path.read_text(encoding='utf-8'))
        for anchor, title in lesson.labs:
            yield f'../{subject}/{path.name}#{anchor}', title, lesson.title
