# VirtualLab

Usa el índice de Física como referencia de portada y `fisica/cinematica.html` como referencia visual y de componentes de una lección. Aplica la secuencia obligatoria de este archivo, incluso si una página existente presenta otro orden o le faltan secciones. Antes de extender un cambio de diseño, revisa una página representativa y su recorrido en escritorio y en móvil.

## Índices y áreas

- Las portadas de área siguen el modelo de Ciencias: encabezado con nombre, explicación e imagen, tarjetas de materias y aplicaciones, y un resumen de los ejes curriculares con enlace directo al documento oficial del MEN.
- Los índices de materia muestran nombre, explicación e imagen y cuatro accesos en el encabezado: Grados, Buscar tema, Proyectos y Laboratorios. Los cuadernillos se enlazan en la portada general y junto a los temas del grado que los tiene.
- El directorio general de Laboratorios enlaza a todas las prácticas publicadas dentro de sus lecciones. Para incorporar una práctica nueva, ponle un identificador estable a su sección, añade el atributo `data-vl-laboratory` y usa un encabezado `h2` que describa la actividad. Comprueba el enlace desde el directorio al regenerar el sitio.
- Portada con título, propósito y un acceso principal junto a una ilustración que represente la materia. Después van los grados, el buscador y los enlaces a los temas. Conserva un solo acceso claro a cada descarga.
- Sigue el orden de la portada de Física. Los índices orientan hacia los temas y dan acceso directo a los laboratorios dentro de las lecciones. Coloca los controles, los retos y los formularios de práctica en sus lecciones correspondientes.
- Conserva los colores definidos en `css/rutas.css`: Física morado y naranja, Matemáticas azul y dorado, Geometría turquesa y coral, Estadística oliva dorado y menta, Biología verde y amarillo suave, Química cobre y ámbar. Usa el color principal para orientar y el acento para acciones, variables o datos. Los períodos mantienen la identidad de su materia.
- Da relieve con fondos y sombras moderadas, contrastes legibles y figuras que ayuden a reconocer la materia. Mantén el orden de lectura y el acceso por teclado en ancho reducido.

## Estructura obligatoria de las páginas de tema

Aplica este orden al crear o actualizar una lección de cualquier materia de VirtualLab. La secuencia comienza después de la cabecera general del sitio.

1. **Presentación del tema.** Muestra el nombre del tema, una imagen relacionada, un mensaje breve que explique de qué trata y para qué sirve, y una lista corta de los puntos que se van a estudiar.
2. **Mapa de la lección.** Incluye un índice breve con enlaces a las secciones principales de la misma página.
3. **Pregunta de apertura.** Plantea una situación, observación o pregunta que despierte curiosidad y se pueda retomar durante la lección. Dale al estudiante espacio para predecir o explicar antes de mostrar la respuesta.
4. **Conceptos esenciales.** Presenta lo que el estudiante necesita entender mediante fichas cuidadas, con diagramas, gráficas, comparaciones, ejemplos y recuadros según la idea. Usa títulos claros, color y apoyos visuales que ayuden a leer. Cuando aparezca una fórmula, muéstrala con claridad junto a la idea que explica.
5. **Fórmulas del tema.** Reúne las ecuaciones necesarias en una sección propia. Explica qué significa cada símbolo, qué unidades se usan, cuándo aplica cada relación y cómo se interpreta. Incluye un ejemplo breve cuando ayude a elegir o usar la fórmula. En temas sin ecuaciones, presenta criterios o procedimientos si el contenido los requiere.
6. **Práctica interactiva.** Permite que el estudiante mueva objetos, toque controles o cambie valores y observe resultados diferentes según su acción. Propón una predicción, una prueba y una pregunta sobre lo observado para conectar la práctica con el tema. Incluye dos o más prácticas cuando se hayan solicitado o exploren fenómenos distintos. En **Ondas y Sonido** incluye el osciloscopio y la simulación del efecto Doppler.
7. **Video explicativo.** Usa el video del docente cuando exista. Si falta, busca y verifica uno que explique el tema correctamente y al nivel del grado. Si un video externo aporta una explicación más clara, puedes incluirlo junto al del docente. Muestra la miniatura real, el título y el acceso directo de cada video.
8. **Juego o simulación avanzada.** Después del video, incrusta un recurso interactivo que el estudiante pueda usar dentro de la lección. Puedes usar PhET, GeoGebra u otro proveedor con incrustación compatible. Si un recurso no se puede incrustar, elige otro o crea una actividad propia. Indica qué debe probar u observar y deja el enlace externo como acceso alternativo.
9. **Proyectos e investigación.** Ofrece un proyecto relacionado con el tema, con título claro y acceso al montaje, las etapas de trabajo y lo que debe entregar el equipo. Enlaza una guía existente cuando se ajuste al tema o presenta una propuesta breve dentro de la lección. Añade el acceso al catálogo de proyectos de la materia o del área.
10. **Consejos para recordar.** Resume qué debe saber, qué debería poder hacer al terminar y qué pistas prácticas le ayudarán a recordarlo o aplicarlo.
11. **Errores comunes y mitos.** Dedica un bloque propio a las confusiones frecuentes, cómo detectarlas en preguntas tipo ICFES y cómo corregir el razonamiento. Usa ejemplos de distractores cuando ayuden a entender por qué una opción parece válida.
12. **¿Entendiste el tema?** Reúne la práctica final en una sola sección. Integra el reto breve como un ejercicio más y deja las preguntas adicionales como repaso opcional dentro de esa sección. Incluye problemas y preguntas tipo ICFES con pista y solución paso a paso que se abran por separado. Explica cómo leer el enunciado, elegir una estrategia, justificar la respuesta y descartar alternativas cuando corresponda. La finalidad es enseñar a resolver y orientar el repaso.
13. **Navegación del tema.** Al final de la lección, enlaza al tema anterior y al siguiente cuando existan, y a la página principal de la materia.
14. **Pie general del sitio.** Debajo de la navegación de la lección, conserva el nombre del sitio, el nombre del docente como creador y el colegio que ya figura en VirtualLab. Deja al final el enlace «Volver arriba», que lleva al inicio de la misma página.

## Creación y comprobación de las lecciones

- Parte de las notas de Obsidian, la guía y el objetivo del grado cuando estén disponibles. Conserva su lenguaje visual, incluidos los emojis que identifican ideas clave, condiciones, ejemplos y comprobaciones.
- Adapta las fichas a la materia. Distingue las ideas, las condiciones, los ejemplos y las comprobaciones con títulos, emojis y recuadros. Aclara las diferencias entre magnitudes o conceptos que el estudiante pueda confundir.
- Da a cada ficha el mismo cuidado visual. Usa títulos claros, recuadros al estilo de los apuntes y una figura o representación propia del concepto cuando ayude a entenderlo. Una imagen de portada cumple otra función que una figura explicativa.
- En las simulaciones, indica las unidades de los controles cuando correspondan y ofrece una forma de comprobar la misma idea que se pueda leer sin usar el simulador.
- Cambia la plantilla que genera la página cuando exista. Verifica enlaces, accesibilidad, cálculos y que los cambios de estilo conserven ejercicios y simuladores.
- Antes de dar por terminada una lección, abre la página generada y comprueba en escritorio y móvil que las secciones aparezcan en este orden, que las fórmulas sean legibles y que funcionen los enlaces del mapa, las prácticas, el video, el recurso avanzado, las pistas, las soluciones y ambas zonas de navegación al pie. Si falta un recurso o queda una comprobación pendiente, indícalo para esa lección. Antes de repetir un cambio en varias páginas, verifica una lección representativa completa.
