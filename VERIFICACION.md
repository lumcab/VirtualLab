# Verificación — 15 de octubre de 2026

- `python3 scripts/verificar.py`: 87 páginas, 82 temas, cero errores de destinos/anclas locales y de sintaxis JavaScript (incluidos los scripts integrados en las lecciones).
- Navegador: portada, navegación a Matemáticas, apertura de guía básica y paso a la siguiente lección.
- Búsqueda global: `energia` encuentra tres temas con «energía»; una búsqueda sin coincidencias muestra el mensaje correspondiente.
- Práctica de operaciones: `44` recibe invitación a revisar; `20,0` se reconoce como respuesta correcta y muestra la explicación.
- Simulador conservado: el deslizador de Sistemas de Numeración cambia de 42 a 43 y actualiza el resultado binario a 101011.
- Presentación: portada en escritorio; portada y lección de numeración a 390 × 844. La lección no mostró desbordamiento horizontal en la comprobación de dimensiones.
- Cambio claro/oscuro de la lección conservada: comprobado en ambos sentidos. Sin errores de consola en esa comprobación.
- La vista temporal HTTP se detuvo al finalizar. `index.html` funciona como entrada local; las instrucciones para iniciar la vista previa están en README.

Límites: no se revisaron todos los ejercicios ni todos los simuladores heredados, ni la disponibilidad de cada video o recurso remoto. Las guías nuevas son material introductorio para ampliar. No se desplegó ni se subió esta versión a GitHub.

## Física

Comprobaciones realizadas el 24 de octubre de 2026:

- Seis lecciones de entrada ampliadas: vida cotidiana, medición, densidad, movimiento, fuerzas y energía, y luz/sonido/circuitos. Ocho laboratorios locales y 30 preguntas con explicación.
- 24 páginas conservadas con pregunta contextualizada, explicación desplegable y acceso a sus actividades. Se mantienen simuladores, cuestionarios y videos previos.
- Verificador general: 87 páginas y 82 temas sin errores de enlaces, anclas ni sintaxis JavaScript.
- `node tests/fisica.cjs`: relaciones físicas y casos de comparación correctos, incluidas unidades, fuerzas equilibradas, ida/vuelta, densidades menor/igual/mayor que agua y circuito abierto.
- Navegador: controles y pausa de rampa; cambio de densidad entre flotación y hundimiento; movimiento con desplazamiento negativo; fuerzas netas positiva y negativa; circuito abierto con corriente y potencia cero; igualdad de ángulos de incidencia/reflexión; ejecución de animaciones de luz y onda.
- Cuestionario: recorrido de cinco preguntas con un error, resultado 4/5, explicaciones y reinicio a pregunta 1. No registra calificaciones personales.
- Revisión móvil a 390 × 844: distribución de controles y resultados; página de densidad sin desbordamiento horizontal. Se restableció el tamaño del navegador después de la prueba.
- Cinemática: pregunta de entrada, explicación desplegable y enlaces de navegación verificados.
- Regeneración de Física sin duplicar bloques; las páginas de Matemáticas, Geometría y Estadística conservan su contenido previo. La portada solo refleja el tipo de recurso de las seis lecciones ampliadas.

Las animaciones son modelos educativos con simplificaciones explícitas. Se controlan mediante botones y respetan movimiento reducido; esa rama se comprobó en el código, no mediante un cambio de la preferencia del sistema. No se hizo una auditoría completa de todos los simuladores, videos ni afirmaciones de las lecciones heredadas. Videos solicitados al docente: consultar `VIDEOS.md`.

## Revisión de Física del 28 de octubre de 2026

- Se conservaron la organización, los contenidos y el video incorporados previamente. Se revisaron las seis lecciones de entrada y se recalcularon los resultados de los 22 retos numéricos con sus unidades y condiciones.
- Primera lección: se matizó la explicación del promedio. Reduce el efecto de variaciones aleatorias, pero no elimina errores sistemáticos; los tiempos ilustrativos se distinguen de los resultados del simulador.
- Video `wcHoWdWvceY`: reproducción real comprobada por HTTP en el navegador, antes y después del ajuste. La portada ahora es un botón accesible con teclado; el enlace a YouTube sigue visible durante la reproducción. Se separó su script del código de los laboratorios, se añadió una política explícita de referencia y se retiraron parámetros obsoletos. Para `file:` se muestra el acceso directo a YouTube, sin intentar un reproductor que necesita identificar su página de origen. Referencia técnica: https://developers.google.com/youtube/terms/required-minimum-functionality#embedded-player-api-client-identity
- Se detectó caché de recursos antiguos durante la revisión: las referencias a los estilos y laboratorios de Física llevan una versión de recurso para cargar los cambios.
- Onda introductoria: la fase temporal de la animación depende ahora de la frecuencia; se aclara que el gráfico tiene un eje temporal y reproduce 1 s del modelo en 6 s de pantalla.
- Navegador: los ocho laboratorios inicializan sus valores y las seis lecciones cargan el cuestionario. Primera lección: cuestionario completo 5/5; cuaderno con dos inclinaciones distintas, límite de seis registros y vaciado. Electrostática: rechazo de `6` y aceptación de `0,006` N. Sin errores de consola en esas comprobaciones.
- Video en móvil de 390 × 844: portada, botón y enlace alternativo visibles, sin desbordamiento horizontal. Tamaño del navegador restablecido al finalizar. Evidencia: `capturas/fisica-video.jpg`.
- `node tests/fisica.cjs`: modelos básicos, 30 preguntas, 22 respuestas recalculadas y rutas HTTP/HTTPS/archivo local del controlador de video. La rama de archivo local se probó con un entorno simulado; la reproducción HTTP se comprobó en navegador.
- `python3 scripts/verificar.py`: 87 páginas, 82 temas y cero errores de referencias locales o sintaxis JavaScript. El HTML de la primera lección coincide con la salida de su generador.

Alcance: no constituye una revisión exhaustiva de cada simulador heredado ni de todos los videos externos. No se modificó VirtualLab-3.0 ni se publicó el sitio.


## Revisión de las 30 páginas de Física del 19 de diciembre de 2026

- Firefox comprobó las 30 portadas a 1280, 390 y 320 px y la navegación entre las etapas y los temas. Se inspeccionaron las capturas móviles de todas las portadas.
- Se completaron y reiniciaron 26 cuestionarios de cinco preguntas. Se comprobaron los 22 retos numéricos con rechazo de una entrada inválida y aceptación de la respuesta calculada.
- Se recorrieron los extremos de 69 deslizadores, se abrieron 83 pestañas de teoría y se verificó que los 22 lienzos dibujaran su contenido. Se probó generar el texto del borrador en los dos proyectos.
- Las 30 páginas ofrecen acceso directo a sus videos en YouTube con archivo local. Se verificó la apertura del reproductor por HTTP en tres páginas de las distintas plantillas. YouTube y PhET siguen alojados en sus servicios. La reproducción completa de cada video y cada actividad externamente alojada quedan fuera de la prueba local.
- Se ejecutaron el verificador del sitio (92 páginas, 82 temas y cero errores) y las pruebas de Física, y se comprobó que las 30 páginas se regeneren sin alterar contenido.

| Tema | Contenido y actividad revisados |
| --- | --- |
| [La física en la vida cotidiana](fisica/la-fisica-en-la-vida-cotidiana.html) | Observación, prueba justa, rampa y cálculo del promedio. |
| [Medir: longitud, masa y tiempo](fisica/medir-longitud-masa-y-tiempo.html) | Lectura desde una marca distinta de cero, conversiones y paralaje. |
| [Materia, volumen y densidad](fisica/materia-volumen-y-densidad.html) | Desplazamiento de agua, cálculo de densidad y flotación. |
| [Introducción a la Física](fisica/introduccion-a-la-fisica.html) | Convertidor, notación científica, error relativo y átomo animado en celular. |
| [Magnitudes, Unidades y Vectores](fisica/magnitudes-unidades-y-vectores.html) | Suma por componentes, cuadrante correcto y resultante nula sin dirección. |
| [Describir el movimiento](fisica/describir-el-movimiento.html) | Ida y vuelta, desplazamiento con signo y rapidez promedio. |
| [Fuerzas y energía: primeros pasos](fisica/fuerzas-y-energia-primeros-pasos.html) | Fuerzas equilibradas y relación entre fuerza, masa y aceleración. |
| [Cinemática](fisica/cinematica.html) | Gráficas, condiciones de caída libre y relación entre signo y rapidez. |
| [Dinámica y Equilibrio](fisica/dinamica-y-equilibrio.html) | Rozamiento estático y cinético con diagrama y lectura coherentes. Comprobados 0 N y 10,6 N. |
| [Trabajo y Energía](fisica/trabajo-y-energia.html) | Trabajo del rozamiento, potencia media e instantánea y caída desde el reposo. |
| [Impulso y Gravitación](fisica/impulso-y-gravitacion.html) | Impulso neto, cantidad de movimiento en choques y ley del inverso del cuadrado. |
| [Hidrostática](fisica/hidrostatica.html) | Presión perpendicular, empuje según volumen sumergido y flotación. |
| [Hidrodinámica](fisica/hidrodinamica.html) | Caudal, área y rapidez, con las condiciones para comparar boquillas. |
| [Ecuación de Bernoulli](fisica/ecuacion-de-bernoulli.html) | Balance en flujo ideal, Torricelli y explicación de la sustentación. |
| [Temperatura y Calor](fisica/temperatura-y-calor.html) | Equilibrio térmico, escalas de temperatura y precisión sobre el cero absoluto. |
| [Calorimetría y cambios de fase](fisica/calorimetria-y-cambios-de-fase.html) | Balance de energía, fusión a temperatura constante y extremos del simulador. |
| [Termodinámica](fisica/termodinamica.html) | Primera ley, convención de signos, trabajo a presión constante y límite de Carnot. |
| [Proyecto: calor y energía](fisica/proyecto-calor-y-energia.html) | Selección de propuesta, variables, criterios y vista previa del borrador. |
| [Luz, sonido y circuitos: primeros pasos](fisica/luz-sonido-y-circuitos-primeros-pasos.html) | Frecuencia, reflexión respecto a la normal y corriente en circuito abierto. |
| [Movimiento Armónico Simple](fisica/movimiento-armonico-simple.html) | Masa, resorte, período, energía y amortiguamiento. |
| [Ondas y Sonido](fisica/ondas-y-sonido.html) | Velocidad del sonido en aire, nivel de intensidad y efecto Doppler. |
| [Sísmica y Ondas Sísmicas](fisica/sismica-y-ondas-sismicas.html) | Llegada de ondas P y S, magnitud local, magnitud de momento e intensidad. |
| [Naturaleza de la Luz](fisica/naturaleza-de-la-luz.html) | Reflexión, refracción y reflexión total. Redibujado al cambiar de ancho y control por teclado. |
| [Refracción e Instrumentos Ópticos](fisica/refraccion-e-instrumentos-opticos.html) | Signos en lentes, imagen real o virtual, distancia focal y dioptrías. |
| [Electrostática](fisica/electrostatica.html) | Ley de Coulomb, campo y energía del capacitor. Clave corregida a 0,9 N. |
| [Electrodinámica](fisica/electrodinamica.html) | Corriente media, conexiones, potencia y consumo en kWh. |
| [Magnetismo](fisica/magnetismo.html) | Fuerza, flujo, sentido del campo y radio con velocidad perpendicular y magnitud de la carga. |
| [Electromagnetismo](fisica/electromagnetismo.html) | Cambio de flujo, ley de Lenz y relaciones del transformador ideal. |
| [Materia y física moderna](fisica/materia-y-fisica-moderna.html) | Modelos atómicos, límite estadístico y comprobación de la semivida. |
| [Proyecto: ondas y campos](fisica/proyecto-ondas-y-campos.html) | Selección de propuesta, comparación controlada y vista previa del borrador. |

Referencias para las correcciones de contenido. [OpenStax, potencia](https://openstax.org/books/f%C3%ADsica-universitaria-volumen-1/pages/7-4-potencia), [OpenStax, Bernoulli](https://openstax.org/books/f%C3%ADsica-universitaria-volumen-1/pages/14-6-ecuacion-de-bernoulli), [NASA, sustentación](https://www.nasa.gov/aeronautics/aeronautics-stem/bga/bernoulli-and-newton/), [USGS, magnitud e intensidad sísmica](https://www.usgs.gov/programs/earthquake-hazards/earthquake-magnitude-energy-release-and-shaking-intensity) y [OpenStax, partículas en un campo magnético](https://openstax.org/books/f%C3%ADsica-universitaria-volumen-2/pages/11-3-movimiento-de-una-particula-cargada-en-un-campo-magnetico).

OpenCode aportó una revisión independiente de criterios con Muse Ember 1.1 Free en max.

## Aplicaciones de las ciencias, 19 de diciembre de 2026

- Se verificaron el índice y las seis guías propias en Firefox a 1280, 390 y 320 px. Las ocho tarjetas del índice abren proyectos disponibles y la búsqueda muestra resultados por tema.
- Se probó en las seis guías una decisión incorrecta y una acertada, la autoevaluación, añadir y retirar observaciones, conservar la bitácora al volver a abrir la página y generar el CSV. Las hojas de residuos, agua y gráficas rechazaron recuentos por encima del total de referencia.
- El verificador registró 98 páginas, 82 temas del catálogo y seis guías de Aplicaciones, con cero errores de referencias locales o sintaxis.

## Catálogo de proyectos de Ciencias, 19 de diciembre de 2026

- En Firefox se comprobaron las 19 fichas y el catálogo a 1280, 390 y 320 px, incluidos los videos desplegados a 320 px y las fotografías de los montajes.
- Se probaron los filtros combinados de Física y Mecánica de fluidos, la búsqueda por texto y los estados de Biología y Química. Las seis aplicaciones de sexto a noveno permanecen visibles sin asignación de materia.
- Se comprobaron los enlaces de ida y vuelta entre las lecciones de Física y el catálogo, la evaluación interactiva y el anexo de evidencias en las 19 fichas.
- El verificador registró 111 páginas, 82 temas del catálogo y 19 guías aplicadas, con cero errores. Las pruebas de Física y la comprobación de regeneración de las fichas también pasaron.

## Revisión integral del 21 de diciembre de 2026

- El verificador pasó en 190 páginas, 94 temas del catálogo y 35 guías aplicadas. Comprobó enlaces, anclas, sintaxis JavaScript, encabezados principales, nombres de los medios, referencias ARIA y enlaces del directorio de laboratorios.
- Se comprobó en el HTML de las 142 lecciones la presencia de pregunta inicial, mapa en el orden de lectura, video, recurso avanzado, proyecto y navegación al pie. La salida del generador se comparó en memoria con los archivos generados en el repositorio y no presentó diferencias.
- Los 201 ejercicios de opción múltiple del generador de Ciencias tienen respuesta marcada y una pista específica. Veintinueve lecciones que enlazaban solo al catálogo ahora cuentan con una propuesta o una guía concreta.
- Se verificó el enlace de 161 miniaturas al video correspondiente. Las pruebas de Física cubren la apertura del reproductor tras el clic en HTTPS, el enlace alternativo con archivo local, nueve lecciones, 45 preguntas y 22 retos numéricos.
- En Química de 8.º, Enlaces químicos, Líquidos y sólidos y Los gases y sus propiedades parten de situaciones cotidianas, predicciones y explicaciones. En 9.º se añadió una lectura introductoria de ppm y se simplificó la introducción a compuestos inorgánicos. Ecosistemas de 7.º compara fotosíntesis y respiración y explica el papel de los microorganismos en el ciclo del nitrógeno.
- Matemáticas de 7.º tiene una lección propia de potencias y raíces de racionales. Fracciones, Ecuaciones y Tablas y gráficos incluyen siete prácticas con accesos por grado desde los índices.

La revisión visual en escritorio y móvil queda pendiente. El navegador integrado bloqueó el acceso a los archivos locales. La comprobación de enlaces externos se limitó a su presencia, al destino configurado y a las pruebas locales del reproductor. La reproducción dentro de la página y la disponibilidad de cada video y simulación requieren una comprobación en navegador.
