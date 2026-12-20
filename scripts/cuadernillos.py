"""Enlaces y verificación de los cuadernillos para estudiantes."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIRECTORIO = ROOT / 'assets/cuadernillos'
CUADERNOS = json.loads((ROOT / 'datos/cuadernillos.json').read_text(encoding='utf-8'))


def cuadernillos(grado, materia):
    return [book for book in CUADERNOS if (book['grado'], book['materia']) == (grado, materia)]


def enlace(book, prefix='../'):
    titulo = escape(book['titulo'])
    href = escape(prefix + book['archivo'], quote=True)
    periodo = book['periodo']
    if periodo is not None:
        titulo = f'Período {periodo} · {titulo}'
    return (
        f'<a class="vl-cuadernillo-enlace" href="{href}" download>'
        f'<span>{titulo}<small>Descargar PDF</small></span>'
        '<span class="vl-cuadernillo-flecha" aria-hidden="true">↓</span></a>'
    )


def bloque_cuadernillos(grado, materia, prefix='../'):
    books = cuadernillos(grado, materia)
    if not books:
        return ''
    anchor = f'cuadernillos-{grado}-{materia}'
    links = '\n'.join(f'    <li>{enlace(book, prefix)}</li>' for book in books)
    return (
        f'<section class="vl-cuadernillos" id="{anchor}" aria-labelledby="{anchor}-titulo">\n'
        f'  <h3 id="{anchor}-titulo">Cuadernillos para imprimir</h3>\n'
        '  <ul>\n'
        f'{links}\n'
        '  </ul>\n'
        '</section>\n'
    )


def comprobar_cuadernillos():
    """Comprueba que la carpeta de descargas coincida con el catálogo estudiantil."""
    errors = []
    expected = set()
    keys = set()
    for book in CUADERNOS:
        path = ROOT / book['archivo']
        key = book['grado'], book['materia'], book['periodo']
        if key in keys or path in expected:
            errors.append(f'Cuadernillo duplicado: {book["archivo"]}')
        keys.add(key)
        expected.add(path)
        if path.parent != DIRECTORIO or path.is_symlink():
            errors.append(f'Ruta no válida para una descarga: {book["archivo"]}')
        elif not path.is_file():
            errors.append(f'Falta el cuadernillo: {book["archivo"]}')
        else:
            with path.open('rb') as pdf:
                if pdf.read(5) != b'%PDF-':
                    errors.append(f'Archivo PDF no válido: {book["archivo"]}')
    for path in sorted(set(DIRECTORIO.iterdir()) - expected) if DIRECTORIO.is_dir() else ():
        errors.append(f'Archivo fuera del catálogo estudiantil: {path.relative_to(ROOT)}')
    return errors
