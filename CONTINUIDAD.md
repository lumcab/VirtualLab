# Guía de continuidad de VirtualLab

## Punto de partida

- Proyecto: `~/Lumcab/Proyectos/VirtualLab`. Abre `index.html` como entrada. Consulta [el mapa temático](ESTRUCTURA.md) para ubicar cada tema. El [inventario de Ciencias](Tareas%20por%20desarrollar.md) registra los recursos disponibles y las lecciones y guías pendientes.
- La [Introducción a la Física](fisica/introduccion-a-la-fisica.html) es la referencia aprobada por el docente. Tiene pregunta de entrada, conceptos por bloques, una herramienta para probar ideas, video y práctica. Traslada esa atención al aprendizaje a cada tema.
- El catálogo incluye 82 temas y el sitio tiene 135 páginas con la portada, dos índices de área, seis índices de materia y un catálogo de Aplicaciones con 35 guías. El inventario previo registró 32 guías por ampliar. [Estado de contenidos y videos](Estado%20de%20contenidos%20y%20videos.md) conserva ese inventario y las ausencias de video; esta guía registra el avance desde el 18 de diciembre de 2026.
- La carpeta sincronizada contiene cambios locales previos y 67 copias HTML de conflictos. Antes de editar una ruta, revisa `git status --short` y compara su copia si la tiene. Conserva las versiones mientras se determine la procedencia de las diferencias.

## Orden de trabajo

| Orden | Lote | Estado |
| --- | --- | --- |
| 21 dic 2026 | Física, Química, Matemáticas y Ciencias 6.º–11.º | Se reorganizaron las rutas de Física 6.º–9.º con laboratorios sencillos y sin fórmulas hasta 10.º; se simplificaron Química 7.º–9.º y se completaron genética de 9.º, potencias/raíces/logaritmos, fracciones algebraicas, lógica y conjuntos, coordenadas polares, dispersión en 10.º y molaridad en 10.º. Verificación: 189 páginas, 93 temas, 0 errores; 9 lecciones de Física inicial y 189 laboratorios enlazados. Documento para Consejo Académico en Trabajo/Paulo VI/Consejo Académico. |
| 1 | Base técnica y primera lección de Matemáticas | Verificador corregido. «Contar, comparar y operar» tiene portada animada, laboratorio, conceptos visuales, video y práctica. |
| 2 | Matemáticas · Números y operaciones | Se ampliaron «Enteros y recta numérica» y «Potencias, raíces y números reales». Revisar después las lecciones interactivas de múltiplos, factores, MCM y MCD, fracciones y decimales, en ese orden. |
| 3 | Matemáticas · Proporcionalidad, álgebra, funciones y cálculo | Ampliar las guías y revisar las lecciones interactivas de esas etapas. |
| 4 | Estadística | Revisar cada ruta en el orden del catálogo, de lectura de datos a inferencia. |
| 5 | Geometría | Revisar cada ruta en el orden del catálogo, de figuras a geometría analítica. |
| 6 | Física | Revisadas las 30 páginas. El [registro por tema](VERIFICACION.md#revisión-de-las-30-páginas-de-física-del-19-de-diciembre-de-2026) recoge las comprobaciones. Los guiones para futuras grabaciones propias están en [Videos](VIDEOS.md). |
| 7 | Portada e índices | Menú de dos áreas y navegación por materia. Las rutas de Ciencias tienen un inventario de unidades y recursos. |
| 8 | Biología y Química | Elaborar las lecciones siguiendo [Tareas por desarrollar](Tareas%20por%20desarrollar.md). Empezar por la célula y por la química como ciencia. |
| 9 | Aplicaciones de las ciencias | Diez proyectos transversales y 25 guías de Física, Biología y Química. Las 16 guías nuevas tienen explicación, procedimiento, ejemplo, bitácora y evaluación. Consultar [el índice de proyectos](ciencias/aplicaciones/index.html). |

## Cuándo se puede dar una página por terminada

1. **Aprendizaje.** Una pregunta u objetivo concreto, explicaciones ordenadas, ejemplos con cuentas y unidades verificadas y un cierre que permita aplicar lo visto.
2. **Práctica.** Ejercicios con dificultad progresiva, resultados comprobados y retroalimentación que ayude a corregir el error. Una simulación o herramienta se incluye cuando permite explorar una idea del tema.
3. **Accesibilidad.** Jerarquía de encabezados, etiquetas en los controles, foco visible, uso con teclado y mensajes comprensibles sin depender del color. Si hay video, comprobar subtítulos o alternativa textual y enlace.
4. **Navegador.** Abrir la lección en escritorio y a 390 px, probar una respuesta correcta y otra incorrecta, revisar la consola y comprobar que el recorrido anterior y siguiente funciona. Probar por HTTP si un recurso externo lo necesita.
5. **Registro.** Anotar ruta, fecha, cambios, pruebas y pendientes. Registrar un video pendiente como tal, con referencia a su guion o plan cuando exista.

## Cómo editar y verificar

- Las guías de Matemáticas, Estadística y Geometría salen de `datos/catalogo.json` y `scripts/construir.py`. Para cambios puntuales, genera y compara primero la salida de las rutas afectadas. `python3 scripts/construir.py --area matematicas` incluye la portada, el índice y las guías de Matemáticas.
- En Física, consulta `datos/fisica-lecciones.json`, `datos/fisica-retos.json` y `scripts/fisica.py` para saber si la sección se genera o vive en el HTML. Otras páginas interactivas se conservan directamente como HTML. El importador puede reemplazar lecciones; úsalo solo para una migración acordada.
- Los índices de Biología, Química y Aplicaciones y el inventario de Ciencias se generan desde `datos/ciencias.json`. Actualiza allí el estado y el enlace al incorporar una lección o un recurso.
- Corre `python3 scripts/verificar.py` y `node tests/fisica.cjs`. El verificador usa la portada, los índices y las rutas del catálogo. Estas pruebas complementan la revisión visual y pedagógica.

## Registro

| Fecha | Página o lote | Trabajo y punto de reanudación |
| --- | --- | --- |
| 18 dic 2026 | Base del sitio | Se comprobaron 87 rutas del sitio y 82 temas. Se ajustó el verificador para contar las rutas del catálogo y detectar enlaces hacia copias de sincronización. |
| 18 dic 2026 | [Contar, comparar y operar](matematicas/contar-comparar-y-operar.html) | Lista como lección autónoma. Firefox en escritorio (1280 px) y móvil (390 px) sin desbordamiento. Probadas seis respuestas correctas y seis incorrectas, pistas, envío y desplegable con teclado, navegación al siguiente tema y búsqueda por área. |
| 18 dic 2026 | [Sistemas de Numeración](matematicas/sistemas-de-numeracion.html) | Se corrigieron dos preguntas del cuestionario y se etiquetaron los dos deslizadores. Firefox: cinco respuestas correctas y tres valores por convertidor. Queda revisar la reproducción del video, los minijuegos completos y las pestañas en móvil. |
| 18 dic 2026 | [Contar, comparar y operar](matematicas/contar-comparar-y-operar.html) | Rediseño para sexto: portada animada, laboratorio de presupuesto, tarjetas y [video de las cuatro operaciones](https://www.youtube.com/watch?v=WBqXpj1_96g). La plantilla vive en `scripts/plantillas/contar-comparar-y-operar.html`. El generador conserva preguntas y conceptos del catálogo. Firefox: escritorio, 390 y 320 px, teclado en el deslizador y presupuesto suficiente e insuficiente. Reproducción comprobada por HTTP. |
| 18 dic 2026 | Tema principal del sitio | Se adoptó el oscuro como tema inicial. Firefox comprobó nueve rutas de las cuatro áreas: cabeceras y paneles sin fondos blancos y secciones visibles. Se verificó el selector y la salida a los videos de las dos lecciones de referencia al abrir como archivo local. Mantener el fondo oscuro y verificar el contraste al desarrollar las páginas restantes. |
| 18 dic 2026 | [Enteros y recta numérica](matematicas/enteros-y-recta-numerica.html) | Laboratorio del ascensor, conceptos con ejemplos de temperatura, saldo y buceo, video y siete respuestas comprobables. Pruebas en Firefox a 1280, 390 y 320 px. Reproducción de YouTube verificada por HTTP. |
| 18 dic 2026 | [Potencias, raíces y números reales](matematicas/potencias-raices-y-numeros-reales.html) | Tablero de cuadrados, video, siete respuestas comprobables y leyes de exponentes como ampliación. Pruebas en Firefox a 1280, 390 y 320 px. Reproducción de YouTube verificada por HTTP. |
| 18 dic 2026 | [Múltiplos y Divisores](matematicas/multiplos-y-divisores.html) | Portada animada de 24 fichas, filas seleccionables y casos de 0 y 1 precisados. Firefox: 320/390 px y escritorio, pestañas con teclado, dos simuladores, 20 rondas de juegos y el cuestionario. Video propio reproducido por HTTP. |
| 18 dic 2026 | [Sistemas de Numeración](matematicas/sistemas-de-numeracion.html) | Rediseño oscuro con el valor posicional de 407, reto de 42, navegación y convertidores con entrada exacta. Firefox: 1280, 390 y 320 px, pestañas con teclado, los dos juegos completos y el cuestionario. Video propio reproducido por HTTP. |
| 18 dic 2026 | [Factores Primos](matematicas/factores-primos.html) | Portada oscura con árbol de 60, reto por dos caminos, criba y escalera con entrada exacta. Firefox: 1280, 390 y 320 px, 25 primos comprobados en la criba, ambos juegos completos y cuestionario. Video propio reproducido por HTTP. |
| 18 dic 2026 | [Portada](index.html), [Área de Matemáticas](areas/matematicas/index.html) y [Ciencias](ciencias/index.html) | Portada oscura con búsqueda visible. Menú y pie de dos áreas. Seis materias con índice y Aplicaciones con índice transversal. En los índices de área se pulsa la tarjeta completa. Los temas iniciales de Biología y Química siguen la programación de sexto de Paulo VI y Ciencias describe los tres ejes del MEN. |
| 18 dic 2026 | [MCM y MCD](matematicas/mcm-y-mcd.html) | Portada oscura, línea de tiempo para el MCM y paquetes para el MCD. Firefox comprobó escritorio, móvil, casos fuera de la cuadrícula, reparto, diez rondas y cuestionario. Video propio reproducido por HTTP. |
| 18 dic 2026 | Diez índices y [laboratorio de Biología](biologia/index.html#laboratorio) | Unificación de portada, áreas, materias y Aplicaciones. La portada conserva el laboratorio de Matemáticas y abre Biología por Ciencias. Los índices temáticos comparten portada oscura, regreso al área, búsqueda y etapas. Firefox comprobó los diez índices a 1280, 390 y 320 px y el laboratorio con teclado y pantalla móvil. La propuesta escolar fue revisada con DeepSeek V4.1 Flash Free (low). |

| 19 dic 2026 | Índices de Ciencias | 22 unidades de Biología y 24 de Química por grado, siete temas de Aplicaciones y 30 páginas de Física en el inventario. La lista indica recursos disponibles, tareas pendientes y la confirmación curricular de octavo. Se comprobó la navegación, la búsqueda y el diseño oscuro de los diez índices en Firefox a 1280, 390 y 320 px. El verificador registró 92 páginas y 82 temas sin errores. |

| 19 dic 2026 | [Física](fisica/index.html) | Diseño oscuro y navegación unificados. Correcciones de conceptos y cuestionarios y ajustes de los simuladores de Dinámica y Óptica. Las 30 páginas tienen video o recurso audiovisual de apoyo. La verificación por tema queda en [Verificación](VERIFICACION.md). |

| 19 dic 2026 | [Aplicaciones](ciencias/aplicaciones/index.html) | Guías de residuos, agua, energía, biodiversidad, sombra y gráficas. Las seis tienen fuentes, opciones, pasos, decisiones con retroalimentación, bitácora y evaluación. El contenido se edita en `datos/proyectos-ciencias.json`. |

Para retomar Matemáticas, empieza por [Fracciones](matematicas/fracciones.html). Sigue el diseño oscuro, conserva los recursos útiles y usa la tarjeta completa cuando el bloque tenga un destino. Las lecciones de Biología y Química se incorporarán en sus secciones a partir de la programación de Paulo VI. OpenCode revisó la propuesta de portada y MCM y MCD con DeepSeek V4.1 Flash Free (`low`).


## Imagen de portada de Aplicaciones

[Imagen de la estación de reciclaje](assets/proyectos/ciencias-en-el-colegio.webp), creada con ImageGen integrado. Se pidió una fotografía editorial horizontal de una escuela pública rural colombiana inspirada en Huila, con manos de estudiantes colocando una botella limpia en un recipiente blanco, una bitácora, un grifo y un patio al fondo. La escena es ilustrativa y no representa las instalaciones del colegio.

### Fotografías de apoyo en las guías

Todas las escenas son ilustrativas y fueron generadas con ImageGen integrado.

- [tres-recipientes.webp](assets/proyectos/tres-recipientes.webp) — De izquierda a derecha, caja para un sitio cubierto, balde con tapa removible y canasta con bolsa blanca. Agrega un rótulo que explique qué plásticos recibe el colegio.
  Prompt utilizado: «Photorealistic didactic wide landscape photograph for a Spanish sixth-grade project guide about choosing a reused recycling container. A single straight-on view of three distinctly different working, empty container prototypes on one wooden table in a modest Colombian classroom courtyard: left an open sturdy brown cardboard box with corners reinforced in tape; center one white household bucket with its fully removable lid standing beside it and an open top; right one stable dark plastic basket with a white bag lining it tucked neatly inside the rim. A clean empty plastic bottle in front for scale. Each container has a simple plain white blank label on its front, no letters or text at all. Keep all three prototypes the same prominent size and in the same focal plane. Clear separation and breathing room between them, all visible in frame, no busy background, daylight, lively warm palette and authentic ordinary materials. No person, no logos, no sharp tools, no cut plastic, no invented recycling symbols.».

- [ronda-del-agua.webp](assets/proyectos/ronda-del-agua.webp) — Durante la ronda, apunta el código del punto, la hora y si el goteo continúa con la llave cerrada.
  Prompt utilizado: «Photorealistic wide landscape instructional photograph, modest rural Colombian school courtyard during daytime, fictional site, no logos or writing. View from behind with only the arms of two fictional middle-school teammates in frame, one records a brief observation on an unmarked clipboard at waist level, the other indicates one of two simple ordinary metal taps above a clean shared outdoor sink where one small droplet hangs. Students stay beside the sink and do not manipulate pipes. Natural greens, visible tiled or concrete area, safe dry floor, practical composition and clear tap in focus. No bathrooms, faces, measured numbers, or text.».

- [luz-y-ventilacion.webp](assets/proyectos/luz-y-ventilacion.webp) — Compara la lectura cerca de la ventana y al fondo. Revisa qué equipos necesita el salón cuando está ocupado.
  Prompt utilizado: «Photorealistic wide landscape editorial instructional photograph for sixth graders about choosing when to use classroom lights and fans. Modest vacant Colombian school classroom after class with bright usable soft daylight coming through wide side windows, two ordinary ceiling fans visible, typical wall switch visible at adult height at the edge of the room, light fixtures off, simple desks and a board without writing. Show the contrast between a brighter area by the windows and a modestly dimmer area toward the back, both visible. Daylight, authentic everyday furniture, bright recognizable details, no faces or people, no exposed wiring, no labels or logos, no text.».


## Catálogo de proyectos por materia

El catálogo y las fichas salen de [datos/proyectos-ciencias.json](datos/proyectos-ciencias.json). Indica la materia y el tema para una guía por asignatura, o deja la materia vacía para las aplicaciones de sexto a noveno. El campo de origen enlaza a las lecciones de Física y alimenta sus accesos de vuelta al catálogo. La página común incluye el [método científico](ciencias/aplicaciones/index.html#actividad) y [la guía del trabajo escrito](ciencias/aplicaciones/index.html#trabajo-escrito).

Modelos visuales generados con ImageGen integrado. Las escenas son ilustrativas.

- [montaje-termo.webp](assets/proyectos/montaje-termo.webp) — Prototipo de comparación con vasos del mismo tamaño. La funda cubre solo uno de ellos.
  Prompt: «Photorealistic editorial instructional photo for a Colombian school science project web guide, wide horizontal. The finished comparative insulated-container test on a simple plywood classroom worktable: two identical sturdy transparent reusable cups with matching lids, filled halfway with room-temperature or warm water, left cup wrapped on the outside with a felt sleeve held by tape, right identical cup bare, side by side on separate plain coasters. A safe classroom digital probe thermometer lies in front of the pair, along with a small paper timer, uncluttered quiet school background, warmly lit daytime, hands or faces absent. Make both containers and sleeve fully visible and visually identical except for the wrap. No hot steam, no fire, no text or numerals on paper, no logos, no electricity or wires apart from thermometer.».

- [montaje-aire.webp](assets/proyectos/montaje-aire.webp) — Botellas en baños abiertos. El globo puede cambiar de tamaño al variar la temperatura del aire.
  Prompt: «Photorealistic horizontal classroom science prototype photograph. Two identical small rigid plastic bottles stand upright in two shallow open trays on a school tabletop. Each bottle mouth is fitted with a blue balloon from the same package. On left the balloon is gently puffed into a small visible rounded shape above the bottleneck, not large. On right it hangs limp. Both shallow trays filled partway with water around the lower bottle bodies. Clean controlled side-by-side comparison, no flames, no signs of steam, no children, no labels, no visible numbers or marks on paper, no logos. Modest Colombian classroom in soft background, finished reproducible prototype.».

- [montaje-laberinto.webp](assets/proyectos/montaje-laberinto.webp) — La ficha se mueve por encima del cartón mientras el imán se desplaza por debajo.
  Prompt: «Photorealistic horizontal editorial instructional image of a finished homemade magnetic maze for middle-school science. A stiff piece of recycled light brown corrugated cardboard with a simple thick black curved looping route drawn on top and two raised edges, one small paper slider with a steel paper clip taped safely underneath on top of the cardboard. Show a hand under one visible raised edge moving one large dark ceramic ferrite magnet below the cardstock, visibly aligned with the slider above. Simple classroom table, natural daylight, prototype is stable and reproducible, no small loose or powerful magnets, no words, numbers or logos, no exposed sharp tools.».

## Aplicaciones del 19 de diciembre de 2026

Se incorporaron cuatro proyectos por materia de sexto a noveno y cuatro transversales. Para reconstruir el catálogo y las guías, ejecuta `python3 scripts/construir.py --aplicaciones`. El verificador comprobó 127 páginas y 35 guías sin errores de estructura, enlaces ni sintaxis JavaScript. La revisión visual en navegador queda pendiente.

## Lecciones de Ciencias · 19 de diciembre de 2026

1. [Los seres vivos están formados por células](biologia/los-seres-vivos-estan-formados-por-celulas.html). Índice de Biología enlazado. Incluye origen de la vida, teoría celular, comparación de tipos, laboratorio de modelos, aumento de microscopio, video con enlace alternativo y cinco preguntas. Vista de escritorio y 390 px probada en el navegador. Comprobados el cambio de modelo, el cálculo de 600×, la retroalimentación del cuestionario y el regreso a la ruta.
2. [La química como ciencia](quimica/la-quimica-como-ciencia.html). Índice de Química enlazado. Incluye explicación, línea de tiempo, comparación de cambios, herramientas del laboratorio, video, práctica y una prueba para diseñar. El navegador comprobó el selector de instrumentos, las cinco respuestas, el enlace desde el índice, el ancho de 390 px y la apertura del marco del reproductor.
3. Los seis índices de materia usan el mismo orden de sexto a undécimo. `datos/rutas-por-grado.json` ordena por grado las guías de Física, Matemáticas, Geometría y Estadística según la programación de Paulo VI y sus usos como apoyo. Biología y Química conservan su inventario curricular. La búsqueda de Física se probó por tema y grado, con salto al grado y enlace de Décimo a Cinemática.
4. Continuar con [Características de los seres vivos](biologia/index.html#caracteristicas-seres-vivos) y después [Propiedades de la materia](quimica/index.html#propiedades-materia), terminando cada tema antes de pasar al siguiente.

Portadas de estas lecciones, generadas con ImageGen integrado:

- [Microscopio](assets/ciencias/microscopio.webp). Prompt: fotografía editorial de laboratorio escolar, microscopio con portaobjetos y hoja verde, luz lateral jade y apoyo cálido, formato apaisado y sin texto.
- [Laboratorio de Química](assets/ciencias/laboratorio-quimica.webp). Prompt: fotografía editorial apaisada de probeta, vaso con hielo y cápsula sobre mesa oscura de laboratorio, iluminación violeta y reflejos cálidos, sin personas, llama ni texto.



## Biología y Química de sexto · unidades 2 a 4

Se completaron las cuatro unidades de [Biología](biologia/index.html#sexto) y [Química](quimica/index.html#sexto). Las seis lecciones nuevas tienen una pregunta de entrada, teoría, ejercicio resuelto, diagrama explorable, video de apoyo, cinco preguntas con explicación y una actividad vinculada al catálogo. La ruta enlaza directamente de una lección a la siguiente.

El navegador comprobó las seis a 1280 y 390 px, las 30 preguntas con una opción errónea probada por cuestionario y un cambio de panel por lección con teclado. El verificador recorrió 135 páginas sin errores. Las comprobaciones de los videos de este lote cubren el acceso al enlace o al reproductor, con la reproducción completa pendiente.

Portadas generadas con la herramienta integrada de ImageGen. Las escenas son representaciones ilustrativas.

- [sexto-vida.webp](assets/ciencias/sexto-vida.webp) — A photographic school science editorial hero, landscape 3:2: tiny green bean seedling with a visibly emerging root in a clear glass vessel, a mature bean leaflet and damp soil at base, morning light in a Colombian school garden. Focus center-right; rich forest teal, soft amber highlights, dark natural backdrop, polished realistic close up, no text or people.
- [sexto-propiedades.webp](assets/ciencias/sexto-propiedades.webp) — A photographic educational editorial hero, landscape 3:2: on a dark school lab workbench, an unbranded digital balance holding a solid metal cube and a clear graduated cylinder with water beside a small cork block. Center-right focus, violet-blue window light and warm amber rims, realistic glass and objects, no legible text or digits, no people.
- [sexto-clasificacion.webp](assets/ciencias/sexto-clasificacion.webp) — A photographic educational editorial hero, landscape 3:2: top-down view of a tropical school garden observation station with fern frond, different broad leaves, a small mushroom in place on a piece of bark, and a simple magnifier on a dark wooden tray. Center-right focus, deep teal green and warm botanical tones, editorial natural light, realistic, no labels, people, logos or text.
- [sexto-estados.webp](assets/ciencias/sexto-estados.webp) — A photographic educational editorial hero, landscape 3:2: a clear glass with large geometric ice cubes and liquid water, real condensation droplets on its outside, beside a small shallow puddle on black slate. Dramatic violet and cool blue sidelight with warm highlights, center-right focus, uncluttered scientific editorial scene, no text, no logo, no people.
- [sexto-nutricion.webp](assets/ciencias/sexto-nutricion.webp) — A photographic educational editorial hero, landscape 3:2: side-by-side fresh bean plant leaves in a small pot and an unbranded Colombian school snack of guava, maize arepa and water on a dark table. Coherent still life in daylight with deep teal shadows and warm natural highlights, focus center-right, realism, no labels, lettering or people.
- [sexto-mezclas.webp](assets/ciencias/sexto-mezclas.webp) — A photographic educational editorial hero, landscape 3:2: three identical clear low glass beakers on dark school workbench, one with clear water, one with distinct golden cooking-oil layer over water, one with settled clean sand in water. Center-right focus, premium editorial photo, violet shadows and warm amber reflections, no labels, people, or readable graduations.


### Laboratorios interactivos de sexto

Las ocho lecciones de Biología y Química pasan de la portada al laboratorio. El estudiante manipula variables y comprueba predicciones en difusión, densidad y calentamiento. En las otras cinco lecciones toma decisiones por pasos para identificar muestras, clasificar organismos, seguir nutrientes, distinguir observación de explicación o separar mezclas. Las ilustraciones de los retos cambian con la decisión tomada. Densidad y calentamiento conservan hasta cuatro resultados en la sesión para compararlos.

Los escenarios se pueden mantener en [laboratorios-ciencias.json](datos/laboratorios-ciencias.json). Las páginas usan [el controlador de los laboratorios](js/laboratorios-ciencias.js) y se reconstruyen con `python3 -B scripts/construir.py --materia biologia` y `python3 -B scripts/construir.py --materia quimica`.

Verificados en navegador los ocho laboratorios, los estados correctos y erróneos, el cambio de caso, el equilibrio de difusión con 12 partículas, las tres posiciones de flotación, las mesetas a 0 °C y 100 °C, los registros de ensayo y el montaje de arena y sal. Revisado el ancho de 390 px. La verificación general sigue en 135 páginas sin errores.

Las ocho lecciones de Biología y Química de sexto usan YouTube como fuente de video. Los tres videos de EducaMadrid se sustituyeron por recursos de YouTube y se retiró el enlace adicional a esa mediateca en Estados y cambios. El reproductor se crea al pulsar y el enlace directo queda disponible al abrir la lección como archivo local.

## Física · portadas ilustradas y ejercicios propuestos

El [índice de Física](fisica/index.html) y las 30 lecciones tienen portadas ilustradas. Se incorporaron 139 ejercicios propuestos en 24 lecciones a partir de las evaluaciones de décimo y undécimo de la bóveda. Cubren los cuatro períodos de ambos grados e incluyen comprobación, pistas, soluciones desplegables y 12 figuras vectoriales. La procedencia de cada ejercicio queda en [fisica-practica.json](datos/fisica-practica.json).

Se revisaron portadas en Firefox a 1280 y 390 px y se comprobaron respuestas y desplegables en Cinemática y Electrodinámica. Pasaron las pruebas de Física y el verificador general recorrió 135 páginas con cero errores. El trabajo queda local.

## Matemáticas de noveno · Primer período

La malla de Paulo VI organiza el período en dos bloques de ocho clases. [Números reales y racionalización](matematicas/numeros-reales-y-racionalizacion.html) cubre los conjuntos numéricos, las operaciones con racionales, la aproximación de raíces en la recta y la racionalización simple y por conjugado. [Números imaginarios y complejos](matematicas/numeros-imaginarios-y-complejos.html) cubre la unidad imaginaria, el plano complejo, el módulo, el conjugado y las cuatro operaciones.

Cada lección ofrece ejemplos explicados, un laboratorio, cuatro ejercicios con retroalimentación y un cierre con solución desplegable. Ambas se enlazan desde [Matemáticas de Noveno](matematicas/index.html#noveno) y se encuentran mediante el buscador de la portada. Los HTML de las lecciones se editan directamente y comparten estilos y JavaScript.

Se aplicó la estructura de Cinemática con pregunta inicial, teoría por pestañas, fórmulas, laboratorio, práctica y reto en contexto. Una demostración por pasos muestra el paso de cuartos y tercios a doceavos. La otra muestra el ciclo de cuatro giros al multiplicar por i. Ambas conservan la explicación cuando el navegador reduce el movimiento.

El banco tiene 48 problemas comprobables, con pista y procedimiento. [Reales, R01 a R24](matematicas/numeros-reales-y-racionalizacion.html#ejercicios-propuestos) cubre clasificación y orden, operaciones, racionalización y aplicaciones. [Complejos, C01 a C24](matematicas/numeros-imaginarios-y-complejos.html#ejercicios-propuestos) cubre plano y potencias, suma y resta, producto y cociente, y aplicaciones. Los códigos permiten seleccionar ejercicios y preparar variantes para las evaluaciones.

Se comprobaron en Firefox a 1280, 390 y 320 px. Se probaron las 48 preguntas con respuestas correctas e incorrectas, incluidas fracciones equivalentes y decimales con coma. También se comprobaron las pestañas con teclado, los pasos de ambas demostraciones, el movimiento reducido y los temas claro y oscuro. Se recalcularon de forma independiente las respuestas escritas y los resultados de las preguntas de selección. El verificador general registró 137 páginas y cero errores. Los cambios quedan en local.

## Noveno · Ruta completa

La [ruta de Noveno](noveno/index.html) reúne los cuatro períodos de Matemáticas y Geometría, los temas de Estadística y los recorridos de Física, Biología y Química. Se puede abrir desde cada índice de materia. La planeación de Paulo VI guía los períodos de Matemáticas y Geometría. Estadística y Ciencias siguen los temas asignados a Noveno en el catálogo del sitio.

- **Matemáticas.** Se ampliaron las [funciones lineales y afines](matematicas/funcion-lineal-y-pendiente.html) y los [sistemas de ecuaciones](matematicas/sistemas-de-ecuaciones.html) con laboratorios gráficos y 24 problemas por lección. Se completaron funciones y gráficas, cuadráticas, polinomios y composición, exponenciales y logaritmos, sucesiones y series.
- **Geometría y Estadística.** Se completaron congruencia y Pitágoras, circunferencia, sólidos y cuerpos redondos, trigonometría, cuartiles, dispersión, conteo y correlación. La ruta integra las lecciones interactivas existentes de semejanza y probabilidad.
- **Ciencias.** Se enlazaron cuatro lecciones de Biología y cuatro de Química que aparecían como pendientes. La ruta conserva las seis lecciones de Física y se comprobó que cada una abre con su laboratorio o simulador disponible.

Los bancos suman 232 problemas con códigos, pistas, comprobación y solución razonada, incluidos los 48 del primer período. Los simuladores permiten modificar pendientes e interceptos, comparar intersecciones, mover una parábola, variar el radio de un círculo, cambiar un dato extremo, leer un medidor virtual de pH y explorar un cuadro de Punnett. Las lecciones nuevas también incluyen casos de predicción con retroalimentación.

En Firefox se recorrieron las 35 páginas de la ruta, se probaron respuestas correctas e incorrectas y se comprobó el ajuste de las páginas nuevas o ampliadas a 320 px. El verificador encontró 148 páginas, 86 temas y cero errores. Se usó DeepSeek V4.1 Flash de OpenCode Go para revisar el orden didáctico y recalcular ejemplos hipotéticos. Todo queda en el proyecto local para la revisión de Lumcab.

La ruta y las lecciones generadas se mantienen en [datos/noveno.json](datos/noveno.json). Usa `python3 -B scripts/construir.py --noveno` para regenerar sus salidas e índices. Las páginas de Matemáticas del primer período y las de función lineal y sistemas del segundo conservan sus HTML de edición directa.

## Cuadernillos para descargar

Los índices ofrecen los 14 cuadernillos estudiantiles en PDF bajo la combinación correspondiente de grado y materia. La [ruta de Noveno](noveno/index.html) enlaza a Matemáticas por período y a las guías anuales de Geometría y Estadística. Los enlaces de [Décimo](fisica/index.html#decimo) y [Undécimo](fisica/index.html#undecimo) están en la materia Física.

El catálogo de descargas se mantiene en [datos/cuadernillos.json](datos/cuadernillos.json). La carpeta pública `assets/cuadernillos/` contiene exclusivamente esos PDF. Se copiaron del material preparado para estudiantes, se verificaron los enlaces y conservaron las referencias públicas. El solucionario permanece en la bóveda del docente, fuera del sitio.

La comparación entre cuadernillos, textos de referencia y malla de Paulo VI llevó a ampliar [Cinemática](fisica/cinematica.html) con proyectiles, movimiento circular y una explicación de los signos de velocidad y aceleración. [Estadística de Noveno](estadistica/index.html#noveno) incorpora Tablas y Gráficos y amplía los ejemplos de frecuencias agrupadas, histogramas y tablas de doble entrada. Quedó comprobada la navegación por grado, el diseño a 320 px, la descarga en Firefox y el contenido de los 14 PDF servidos por HTTP. El trabajo queda local.
