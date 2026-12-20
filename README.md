# VirtualLab 4.0

VirtualLab es un sitio educativo de sexto a undécimo con lecciones, simuladores y proyectos para clase. La versión 4.0 organiza el contenido por áreas y combina rutas por grado con actividades que se pueden abrir directamente en el navegador.

[Abrir VirtualLab en su servidor oficial](https://virtuallab.lumcab.workers.dev/)

## Estado

La portada organiza dos áreas. [Matemáticas](areas/matematicas/index.html) reúne Matemáticas, Geometría y Estadística. [Ciencias Naturales y Educación Ambiental](ciencias/index.html) reúne [Biología](biologia/index.html), [Química](quimica/index.html) y [Física](fisica/index.html). Los índices de Biología y Química reúnen las unidades documentadas de sexto a once. [Aplicaciones](ciencias/aplicaciones/index.html) reúne 35 guías entre aplicaciones escolares de sexto a noveno y proyectos de Física, Biología y Química. Incluye cómo aplicar el método científico y presentar el informe. Consulta [Tareas por desarrollar](Tareas%20por%20desarrollar.md) para ver qué recursos están disponibles y qué páginas faltan.

- 82 temas en el catálogo, repartidos entre 24 de Matemáticas, 11 de Estadística, 17 de Geometría y 30 de Física. El sitio incluye 135 páginas verificadas.
- 44 recursos incorporados de VirtualLab 3.0 con actividades, videos y simuladores.
- 29 guías iniciales con objetivo, explicación, ejemplo, ejercicio con comprobación y solución razonada. «Contar, comparar y operar», «Enteros y recta numérica» y «Potencias, raíces y números reales» tienen laboratorios interactivos, práctica con pistas y videos de apoyo.
- Las 30 páginas de Física tienen portadas ilustradas, navegación por secciones y acceso a un video. Hay 139 ejercicios propuestos en las lecciones de décimo y once. [Ondas y Sonido](fisica/ondas-y-sonido.html#osciloscopio) incluye un generador de tono con osciloscopio, y [Movimiento Armónico Simple](fisica/movimiento-armonico-simple.html#pendulo) incluye un péndulo con gráfica sincronizada. Ambos simuladores funcionan al abrir la página localmente.
- Portada, búsqueda global y por área, secuencia anterior/siguiente y diseño adaptable a celulares.

## Arquitectura

| Ubicación | Función |
| --- | --- |
| `index.html`, `areas/` y `ciencias/` | Portada, navegación principal y catálogo de aplicaciones. |
| `matematicas/`, `estadistica/`, `geometria/`, `fisica/`, `biologia/` y `quimica/` | Índices y lecciones de cada materia. |
| `datos/` | Catálogo, rutas por grado, ejercicios propuestos y datos de laboratorios y proyectos en JSON. |
| `css/`, `js/` y `assets/` | Estilos, búsqueda, navegación, simuladores, ilustraciones y otros recursos visuales. |
| `scripts/` y `scripts/plantillas/` | Generación y mantenimiento de las páginas estáticas con Python. |
| `tests/` y `scripts/verificar.py` | Pruebas de Física y verificación de páginas, enlaces locales, datos y JavaScript. |

## Tecnologías

- **HTML, CSS y JavaScript** para las páginas, el diseño adaptable, la navegación y los controles interactivos.
- **SVG y Canvas 2D** para ilustraciones, gráficas y animaciones. El osciloscopio usa **Web Audio API** para generar tonos.
- **JSON y Python 3** para organizar los contenidos y regenerar las páginas a partir de los datos y las plantillas. **Node.js** se usa en las pruebas y en la comprobación de JavaScript.
- **GitHub** aloja el código fuente y **Cloudflare Workers** es el servidor oficial del sitio. YouTube y PhET aportan recursos externos que requieren conexión.

## Abrir y editar

La portada es `index.html`. Se puede abrir directamente; para previsualización mediante HTTP, desde esta carpeta:

```bash
python3 -m http.server 8765 --bind 127.0.0.1
```

Abre [la vista local](http://127.0.0.1:8765). Para usar el sitio basta con un navegador.

- `datos/fisica-lecciones.json`: explicaciones, ejemplos, experimentos y cuestionarios de las seis lecciones de entrada de Física.
- `scripts/fisica.py`: renderiza esas lecciones y añade acompañamiento a las lecciones conservadas, de forma idempotente.
- `css/fisica-lab.css`, `js/fisica-modelos.js` y `js/fisica-lab.js`: presentación, modelos y controles de los laboratorios.
- `js/osciloscopio.js` y `js/pendulo.js`: controles del generador de tonos y de la gráfica de posición del péndulo.
- `VIDEOS.md`: temas y demostraciones propuestos para los videos del docente.
- `datos/catalogo.json`: orden de temas, etapas y contenido de las guías.
- `scripts/construir.py`: genera portada, índices de áreas y guías. Ejecutarlo tras editar el catálogo.
- `scripts/migrar_recursos.py`: importación inicial desde la carpeta hermana VirtualLab-3.0. **No ejecutarlo para cambios rutinarios**, porque reemplaza las lecciones interactivas importadas y perdería cambios posteriores realizados en esas copias.
- `matematicas/`, `estadistica/`, `geometria/`, `fisica/`: páginas por tema.
- `css/rutas.css` y `js/rutas.js`: interfaz nueva, búsqueda y prácticas.
- `css/tema-v2.css`, `css/visual-refresh.css`, `css/periodo4.css`, `js/theme.js` y `js/periodo4.js`: recursos compartidos conservados para las lecciones existentes. Los nombres históricos de estos archivos no son categorías de navegación.

```bash
python3 scripts/construir.py
python3 scripts/verificar.py
node tests/fisica.cjs
```

El verificador requiere Python 3 y Node.js. Comprueba destinos y anclas locales, sintaxis JavaScript y coherencia del catálogo. La regeneración de guías no modifica las lecciones interactivas existentes.

## Alcance pedagógico y siguientes ampliaciones

La estructura es una propuesta docente progresiva. Se consultaron los [Estándares Básicos de Competencias del MEN](https://www.mineducacion.gov.co/1621/article-116042.html) y los [estándares de Matemáticas](https://www.mineducacion.gov.co/1780/articles-116042_archivo_pdf2.pdf) como referencia de organización. Esto no constituye una validación completa de alineación con DBA o con la malla institucional.

La Física de sexto a once sigue la indicación del docente. La secuencia comienza con observación, medición y materia, incorpora movimiento y fuerzas básicos, y enlaza con la física previamente desarrollada.

La [verificación por tema de Física](VERIFICACION.md#revisión-de-las-30-páginas-de-física-del-19-de-diciembre-de-2026) registra el contenido, los cuestionarios y las actividades comprobadas. Los temas de Biología, Química y Aplicaciones pendientes de desarrollar están en [Tareas por desarrollar](Tareas%20por%20desarrollar.md).

Consulta [el mapa temático](ESTRUCTURA.md), [la verificación](VERIFICACION.md) y [la guía de continuidad](CONTINUIDAD.md).

Para regenerar las lecciones de Física y actualizar las páginas compartidas, ejecuta `python3 scripts/construir.py --area fisica`. El osciloscopio y el péndulo están en el HTML de sus respectivas lecciones.
