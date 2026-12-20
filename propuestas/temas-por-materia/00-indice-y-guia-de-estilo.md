# Temas desarrollados de Matemáticas, Biología y Química (sexto a noveno)

**Preparado:** 19 de diciembre de 2026  
**Carpeta:** `~/Lumcab/Proyectos/VirtualLab/propuestas/temas-por-materia/`  
**Alcance:** material de contenido en Markdown para revisión docente y para que ChatGPT construya después las páginas finales de VirtualLab con el estilo de `fisica/cinematica.html`. **No se modificó ningún archivo del sitio.**

## 1. Qué contiene esta entrega

| Archivo | Materia y grado | Unidades oficiales desarrolladas |
| --- | --- | ---: |
| `01-matematicas-sexto.md` | Matemáticas y Geometría · Sexto | 8 (4 de Matemáticas y 4 de Geometría; Estadística integrada) |
| `02-matematicas-septimo.md` | Matemáticas y Geometría · Séptimo | 8 (4 y 4; Estadística integrada) |
| `03-matematicas-octavo.md` | Matemáticas y Geometría · Octavo | 8 (4 y 4; Estadística integrada) |
| `04-matematicas-noveno.md` | Matemáticas y Geometría · Noveno | 8 (4 y 4; Estadística integrada) |
| `05-biologia-sexto.md` | Biología · Sexto | 4 |
| `06-biologia-septimo.md` | Biología · Séptimo | 4 |
| `07-biologia-octavo.md` | Biología · Octavo | 4 |
| `08-biologia-noveno.md` | Biología · Noveno | 4 |
| `09-quimica-sexto.md` | Química · Sexto | 4 |
| `10-quimica-septimo.md` | Química · Séptimo | 4 |
| `11-quimica-octavo.md` | Química · Octavo | 4 |
| `12-quimica-noveno.md` | Química · Noveno | 4 |
| `AVANCE.md` | Verificación de cobertura, enlaces y cumplimiento | — |

En total: **64 unidades** (32 de Matemáticas/Geometría, 16 de Biología y 16 de Química). Cada unidad se desarrolla con explicación, ejemplo resuelto, práctica con respuesta, actividad de indagación o laboratorio cuando aplica, medio sugerido para ChatGPT y conexión con la programación.

## 2. Fuentes usadas

1. **Matemáticas:** `~/Lumcab/Trabajo/Paulo VI/Area Matemáticas/PROGRAMACIÓN GENERAL DE MATEMÁTICAS Y GEOMETRÍA 2026.docx`. Se tomaron las unidades de los grados sexto a noveno, con sus períodos, estándares, desempeños, evidencias y contenidos. Los contenidos de Estadística que aparecen dentro de las unidades de Matemáticas se desarrollan como parte de la misma unidad.
2. **Biología y Química:** `~/Lumcab/Trabajo/Paulo VI/Area Ciencias Naturales/Programación Ciencias Naturales 1° - 11° 2026.docx`, sección «Programación por grados en Biología» y «Programación por grados en Química» (grados sexto a noveno). Se respetaron los contenidos, desempeños y estándares tal como figuran en el documento.
3. **VirtualLab:** `ESTRUCTURA.md`, los índices de `matematicas/`, `geometria/`, `estadistica/`, `biologia/` y `quimica/`, y `Tareas por desarrollar.md`. Las páginas existentes se enlazan cuando cubren total o parcialmente un contenido; no se duplica su texto.
4. **Modelo visual:** `fisica/cinematica.html` y `css/visual-refresh.css`. La especificación de página final de la sección 4 resume ese modelo para que ChatGPT lo aplique sin inventar componentes.

**Criterio editorial:** cuando el documento oficial trae una errata menor (por ejemplo, títulos repetidos en la programación de Matemáticas o «transmicion»), se conserva el contenido oficial y se escribe con ortografía correcta en el desarrollo. Toda cifra de ejemplo es hipotética y se indica cuando es inventada para practicar. No se inventan citas, videos, estadísticas reales ni resultados de laboratorio.

## 3. Cómo leer cada unidad

Cada unidad tiene esta estructura:

- **Encabezado:** período, unidad oficial, anclas de VirtualLab, página reutilizable y estándar.
- **Pregunta de entrada:** situación cercana que abre el tema, al estilo de la pregunta inicial de Cinemática.
- **Contenidos de la programación:** lista textual de lo que pide el documento oficial.
- **Desarrollo:** subtemas explicados con lenguaje claro, ejemplos resueltos y práctica con respuesta.
- **Cierre y evaluación:** síntesis, actividad o reto y criterios para comprobar el aprendizaje.
- **Medios sugeridos para ChatGPT:** tipo de diagrama, gráfico, modelo interactivo, simulación o video; se indica qué debe mostrar, qué datos usar y qué evitar. Los videos quedan como **guion o búsqueda sugerida**, sin ID de YouTube inventado.
- **Conexión con el plan:** relación con el estándar, el desempeño, la transversalidad y los proyectos del área.

Para Matemáticas se agrupan por período: primero la unidad de Matemáticas y luego la de Geometría. Las anclas `#...` de los temas de Matemáticas, Geometría y Estadística se verificaron en los índices del sitio; las páginas existentes se citan con su ruta relativa a `VirtualLab/`.

## 4. Modelo de página final que construirá ChatGPT

La página final debe parecerse a `fisica/cinematica.html`: una lección interactiva, con el lenguaje visual del sitio (no una plantilla nueva). Orden recomendado:

1. **Cabecera del sitio:** `<html lang="es" data-subject="…">`, `<title>Tema | Materia · VirtualLab</title>`, `meta description`, favicon, `css/tema-v2.css`, `js/theme.js`, `css/visual-refresh.css`, `css/rutas.css`, y la hoja y scripts de laboratorio que ya use la materia. Reutilizar `vl-header`, `vl-skip`, `vl-footer` y `vl-route-return`. No definir una paleta nueva: `visual-refresh.css` ya controla los colores por `data-subject` (`matematicas6`, `geometria6`, `fisica10`, `fisica11`); para Biología y Química, si se crean nuevos valores, deben ser variables CSS y conservar los mismos contrastes claro/oscuro.
2. **Hero (`v2-hero`):** badge con materia, ruta y número de tema; `<h1>`; subtítulo de una frase; etiquetas de los conceptos clave; botón «Experimentar ↓»; decoración orbital. Sin párrafos largos en el hero.
3. **Navegación de la lección (`ph-jump`):** Pregunta inicial, Comprende, Consulta las fórmulas (o «Herramientas» / «Claves»), Experimenta, Mira la clase, Ponlo en práctica.
4. **Pregunta inicial (`ph-entry`):** una situación cotidiana, una pregunta, un breve «Antes de seguir», un `<details>` con la explicación y la misión del estudiante. Debe conectar con la pregunta de entrada de la unidad.
5. **Teoría (`sec-teoria`):** pestañas `v2-tab` (3 o 4), paneles `v2-tab-panel`, `key-box` con la idea clave y botón «Copiar para mis apuntes». Los subtemas del desarrollo se reparten en esas pestañas.
6. **Fórmulas o claves (`sec-formulas`):** tarjetas `formula-card` con nombre, expresión, variables y unidades. En Biología y Química puede ser «Claves y datos» (ecuaciones químicas, escalas, relaciones). No usar fórmulas vacías ni unidades incorrectas.
7. **Experimenta (`sec-sim`):** simulador propio o laboratorio incrustado. Debe tener al menos un control (> input range o botones), una lectura en vivo y una respuesta visual (canvas, gráfica o modelo). Si no hay simulador, usar un laboratorio local o una actividad de datos con tabla editable.
8. **Clase en video (`sec-video`):** tarjeta con miniatura y clic para reproducir; el ID debe provenir de un video real del docente o de una fuente verificada. Mientras no exista, usar `data-video-id=""` y mostrar un guion de grabación y una búsqueda sugerida; **no inventar IDs**.
9. **Laboratorio PhET o recurso externo (`sec-phet`):** solo si la URL está verificada. Si no se usa PhET, reemplazar por una actividad guiada local. Debe incluir una «Actividad sugerida» con instrucciones.
10. **Tips y errores (`sec-tips`):** 4 tarjetas de consejos y una tabla de errores frecuentes con corrección, redactada a partir de los errores que aparecen en la práctica.
11. **Quiz (`sec-quiz`):** 5 preguntas de opción múltiple con retroalimentación por opción, barra de progreso y puntaje final. Las preguntas deben salir del desarrollo y no copiar literalmente el quiz de Cinemática.
12. **Ponlo en práctica (`reto-aplicacion`):** un problema con respuesta comprobable (`data-ph-answer`), pista y procedimiento razonado. Debe tener respuesta numérica o texto corto inequívoco.
13. **Cierre:** navegación `vl-sequence` con tema anterior y siguiente; pie `vl-footer`; barra de progreso de lectura.
14. **Scripts:** reutilizar `js/fisica-retos.js`, `js/fisica-video.js` o los scripts equivalentes que ya existan para respuestas, video y barra de progreso. No copiar el script completo de Cinemática si ya está empaquetado; si se requiere lógica nueva, separarla en un archivo de la materia y documentar sus IDs.

### Reglas de medios

- **Diagramas:** etiquetas en español, sin texto decorativo ilegible, con leyenda y fuente. En Biología, indicar si el dibujo es esquemático y evitar proporciones falsas. En Química, respetar valencias, cargas y colores de átomos de forma consistente.
- **Gráficos:** título, ejes rotulados con unidad, escala visible, datos de ejemplo marcados como «datos hipotéticos para practicar» si no son reales. Nunca presentar una gráfica inventada como medición.
- **Simuladores:** una sola idea por control; valores dentro de rangos escolares; sin resultados aleatorios que confundan; mostrar fórmula o lectura en vivo; funcionar con teclado y en pantallas de 360 px.
- **Videos:** priorizar grabaciones propias del docente (como en Cinemática). Si se cita un video externo, verificar disponibilidad y derechos antes de incrustarlo; si no, dejar guion de grabación de 3–5 minutos.
- **PhET/IFrames:** verificar cada URL el día de la integración y ofrecer alternativa local. No incrustar recursos que pidan registro.
- **Accesibilidad:** contraste suficiente, `aria-label` en controles, foco visible, texto alternativo, `<iframe title>`, no depender solo del color.

## 5. Estado del sitio y cambios necesarios (no ejecutados)

- Las páginas existentes de Matemáticas sirven de base: las lecciones completas (por ejemplo `matematicas/fracciones.html`, `matematicas/sistemas-de-numeracion.html`, `geometria/poligonos.html`) pueden recibir el enlace desde el nuevo tema sin reescribirse. Las «Guías iniciales» de 3–4 KB (por ejemplo `matematicas/funciones-y-graficas.html`, `geometria/perimetros-y-areas.html`) son las candidatas naturales a convertirse en lección interactiva con el contenido de esta carpeta.
- **Biología y Química:** sus índices tienen las unidades como «Por desarrollar». Al publicar, actualizar `datos/ciencias.json`, los índices, `Tareas por desarrollar.md` y los contadores de páginas/temas; **no** cambiar los HTML del sitio en esta entrega.
- **Biología de octavo:** la programación oficial registra cuatro unidades (reproducción, transmisión de la información genética, sistema nervioso y diversidad de los ecosistemas). El índice actual solo muestra dos anclas (`#reproduccion` y `#sistema-nervioso`). En `07-biologia-octavo.md` se desarrollan las cuatro; para las dos faltantes se proponen los anclas `#transmision-informacion-genetica` y `#diversidad-ecosistemas`, pendientes de crear en el índice.
- **Química de sexto:** las unidades 2, 3 y 4 enlazan a apoyos de Física o a la actividad del agua y la sal; el contenido propio de Química de esta carpeta completa lo que falta sin duplicar esas páginas.
- **Matemáticas:** la programación oficial trae en varios períodos un título repetido o una unidad de Geometría con el nombre de la anterior. En los archivos se conserva el número de unidad y el período, y se usa un título descriptivo según los contenidos; la tabla de `AVANCE.md` deja constancia del original.

## 6. Cómo debe usarlo ChatGPT al construir las páginas

1. Leer este archivo y el archivo de la combinación grado-materia que corresponda.
2. Convertir cada unidad en una página (o en una sección de la ruta temática) con el orden de la sección 4.
3. Tomar los textos de «Desarrollo» como fuente principal; resumir solo lo necesario para el hero y las pestañas, sin inventar contenidos nuevos.
4. Crear los medios descritos en «Medios sugeridos» y verificar enlaces antes de publicar.
5. Mantener los enlaces a los temas existentes de VirtualLab y actualizar los índices y datos del sitio solo cuando el docente lo autorice.
6. Al terminar, ejecutar las verificaciones del proyecto (enlaces internos, anclas, `scripts/verificar.py`, prueba en móvil y modo claro/oscuro) y registrar el resultado en `VERIFICACION.md`.

## 7. Criterios de calidad para la revisión docente

- La explicación se entiende sin leer la programación al lado.
- Cada ejemplo resuelto muestra el procedimiento, no solo el resultado.
- Cada práctica tiene respuesta o retroalimentación verificable.
- Las actividades de laboratorio incluyen seguridad, materiales y qué hacer si falta un recurso.
- Los medios sugeridos se pueden construir con herramientas escolares y no prometen resultados que el contenido no respalda.
- El lenguaje es claro, respetuoso e inclusivo; evita juicios sobre personas, familias o cuerpos.
- No hay datos, citas, videos ni enlaces inventados.
