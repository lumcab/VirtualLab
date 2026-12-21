"""Verifica las páginas del sitio, su catálogo y la sintaxis JavaScript."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import json
import subprocess

from proyectos_ciencias import project_data
from cuadernillos import comprobar_cuadernillos
from directorio_laboratorios import SUBJECTS, published_laboratories

ROOT = Path(__file__).resolve().parents[1]
AREAS = {'matematicas', 'estadistica', 'geometria', 'fisica'}


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.refs = []
        self.ids = Counter()
        self.aria_refs = []
        self.issues = []
        self.h1_count = 0
        self.scripts = []
        self.script = None
        self.feed(path.read_text(encoding='utf-8'))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'h1':
            self.h1_count += 1
        if tag == 'img' and 'alt' not in attrs:
            self.issues.append(f'imagen sin alt en la línea {self.getpos()[0]}')
        if tag == 'iframe' and not (attrs.get('title') or '').strip():
            self.issues.append(f'iframe sin título en la línea {self.getpos()[0]}')
        for attr in ('aria-controls', 'aria-describedby', 'aria-labelledby'):
            self.aria_refs.extend((attr, ref) for ref in (attrs.get(attr) or '').split())
        if 'id' in attrs:
            self.ids[attrs['id']] += 1
        self.refs.extend(attrs[key] for key in ('href', 'src', 'poster') if attrs.get(key))
        script_type = attrs.get('type', '')
        if tag == 'script' and 'src' not in attrs and script_type in ('', 'text/javascript', 'module'):
            self.script = ('module' if script_type == 'module' else 'commonjs', [])

    def handle_data(self, data):
        if self.script is not None:
            self.script[1].append(data)

    def handle_endtag(self, tag):
        if tag == 'script' and self.script is not None:
            mode, source = self.script
            self.scripts.append((mode, ''.join(source)))
            self.script = None


def check_javascript(label, errors, *, path=None, mode=None, source=None):
    command = ['node', '--check']
    command.extend([str(path)] if path else [f'--input-type={mode}'])
    result = subprocess.run(command, input=source, capture_output=True, text=True)
    if result.returncode:
        errors.append(f'{label}: {result.stderr.strip()}')


def main():
    errors = comprobar_cuadernillos()
    catalog = json.loads((ROOT / 'datos/catalogo.json').read_text(encoding='utf-8'))
    topics = catalog['temas']
    routes = [topic['ruta'] for topic in topics]

    if set(catalog['areas']) != AREAS:
        errors.append('Las áreas del catálogo no coinciden con las del sitio.')
    for route, count in Counter(routes).items():
        if count > 1:
            errors.append(f'Ruta duplicada: {route}')
    for topic in topics:
        if 'origen' in topic:
            continue
        for field in ('objetivo', 'teoria', 'ejemplo', 'pregunta', 'explicacion'):
            if not topic.get(field):
                errors.append(f'{topic["ruta"]}: falta el campo {field}')

    science = json.loads((ROOT / 'datos/ciencias.json').read_text(encoding='utf-8'))
    science_lessons = {
        topic['resource']['href']
        for subject in ('biologia', 'quimica')
        for group in science[subject]['groups']
        for topic in group['topics']
        if topic.get('resource', {}).get('type') == 'leccion'
    }
    projects = {f'ciencias/aplicaciones/{slug}.html' for slug in project_data()}
    expected = {
        'index.html', 'areas/matematicas/index.html', 'areas/matematicas/aplicaciones.html',
        'ciencias/index.html', 'ciencias/aplicaciones/index.html',
        'biologia/index.html', 'quimica/index.html', 'noveno/index.html', 'laboratorios/index.html',
        *(f'{area}/index.html' for area in AREAS), *routes, *projects, *science_lessons,
    }
    pages = {}
    for route in sorted(expected):
        path = ROOT / route
        if path.is_file():
            pages[path.resolve()] = Page(path)
        else:
            errors.append(f'Falta {route}')

    for path, page in pages.items():
        label = path.relative_to(ROOT)
        errors.extend(f'{label}: {issue}' for issue in page.issues)
        if page.h1_count != 1:
            errors.append(f'{label}: debe tener un único encabezado h1.')
        for attr, ref in page.aria_refs:
            if ref not in page.ids:
                errors.append(f'{label}: {attr} apunta a un id inexistente {ref}.')
        for name, count in page.ids.items():
            if count > 1:
                errors.append(f'{label}: id duplicado {name}')
        for ref in page.refs:
            url = urlsplit(ref)
            if url.scheme or url.netloc:
                continue
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            if not target.exists():
                errors.append(f'{label}: destino inexistente {ref}')
            elif '.sync-conflict-' in target.name:
                errors.append(f'{label}: enlace a una copia de sincronización {ref}')
            elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
                errors.append(f'{label}: ancla inexistente {ref}')
        for index, (mode, source) in enumerate(page.scripts, 1):
            check_javascript(f'{label} (script {index})', errors, mode=mode, source=source)

    directory = pages.get(ROOT / 'laboratorios/index.html')
    if directory:
        lab_links = Counter(directory.refs)
        for subject in SUBJECTS:
            if not directory.ids[subject]:
                errors.append(f'El directorio no tiene sección para {subject}.')
            for href, _, _ in published_laboratories(ROOT, subject):
                if lab_links[href] != 1:
                    errors.append(f'El directorio debe enlazar una vez a {href}.')

    for path in sorted((ROOT / 'js').glob('*.js')):
        if '.sync-conflict-' not in path.name:
            check_javascript(path.relative_to(ROOT), errors, path=path)

    print(f'{len(pages)} páginas del sitio; {len(topics)} temas; {len(projects)} guías aplicadas; {len(errors)} errores.')
    for error in errors:
        print(error)
    return bool(errors)


if __name__ == '__main__':
    raise SystemExit(main())
