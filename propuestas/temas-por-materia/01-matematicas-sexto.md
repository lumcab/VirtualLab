# Matemáticas y Geometría · Sexto

**Fuente:** `Area Matemáticas/PROGRAMACIÓN GENERAL DE MATEMÁTICAS Y GEOMETRÍA 2026.docx`, grado sexto.  
**Estructura:** cuatro períodos; en cada uno hay una unidad de Matemáticas y una de Geometría. La Estadística de la programación se integra en las unidades de Matemáticas.  
**Uso:** cada unidad está lista para convertirse en una lección con el modelo de `fisica/cinematica.html` (ver `00-indice-y-guia-de-estilo.md`). Los datos de ejemplos son hipotéticos.

## Período 1 · Matemáticas — Unidad 1: Los números naturales y su teoría

**Ancla y reutilización:** [Sistemas de Numeración](../../matematicas/sistemas-de-numeracion.html), [Contar, comparar y operar](../../matematicas/contar-comparar-y-operar.html), [Múltiplos y Divisores](../../matematicas/multiplos-y-divisores.html), [Factores Primos](../../matematicas/factores-primos.html), [Introducción a la Estadística](../../estadistica/introduccion-a-la-estadistica.html).  
**Estándar:** formulo y resuelvo problemas en situaciones aditivas y multiplicativas en diferentes contextos y dominios numéricos.  
**Pregunta de entrada:** en una cadena de mensajes se reenvía una noticia que dice «4 de cada 5 estudiantes prefieren leer en pantalla». ¿Cómo saber si esa afirmación es confiable y qué significa exactamente «4 de cada 5»?

**Contenidos de la programación:** sistemas de numeración; conjunto de los números naturales; múltiplos y divisores; números primos y compuestos; ecuaciones e inecuaciones; estadística: conceptos generales, población, muestra, variables y su clasificación, caracterización de variables cualitativas.

**Desarrollo**
- **Sistemas de numeración.** Un sistema de numeración usa signos y reglas para representar cantidades. Compara el sistema decimal posicional (base 10: cada posición vale diez veces la anterior) con sistemas no posicionales como el romano. El número 3 405 significa \(3\times1000+4\times100+0\times10+5\). *Práctica:* escribe 728 en notación desarrollada. **Respuesta:** \(700+20+8\).
- **Números naturales.** El conjunto \(\mathbb{N}=\{0,1,2,3,\ldots\}\) sirve para contar y ordenar. En la recta numérica, la suma avanza y la resta retrocede. Distingue contar («¿cuántos hay?») de ordenar («¿cuál va primero?»).
- **Múltiplos, divisores, primos y compuestos.** Un múltiplo de 6 se obtiene al multiplicar 6 por un natural; un divisor de 18 lo divide exactamente. 7 es primo porque solo tiene dos divisores (1 y 7); 12 es compuesto porque tiene más de dos. *Ejemplo:* los divisores de 24 son 1, 2, 3, 4, 6, 8, 12 y 24. *Práctica:* ¿es 91 primo? **Respuesta:** no; \(91=7\times13\).
- **Ecuaciones e inecuaciones sencillas.** Una ecuación afirma una igualdad con una incógnita; una inecuación usa <, >, ≤ o ≥. Para \(x+7=15\), resto 7 en ambos lados: \(x=8\). Para \(2x<10\), divido entre 2: \(x<5\). *Práctica:* resuelve \(3x-4=11\). **Respuesta:** \(x=5\).
- **Estadística inicial.** Población es todo el conjunto que se estudia; muestra es la parte que se observa. Una variable cualitativa expresa categorías (color favorito, transporte usado); una cuantitativa expresa números. *Ejemplo:* si entrevisto a 30 de los 240 estudiantes del colegio, los 240 son la población y los 30, la muestra.

**Cierre y evaluación:** elabora una encuesta de una variable cualitativa con 4 categorías, define población y muestra, y organiza 20 respuestas en una tabla de frecuencias. Criterios: distingue población de muestra, justifica la muestra, calcula frecuencias absolutas y reconoce si una afirmación como «4 de cada 5» necesita más información.

**Medios sugeridos para ChatGPT**
- Diagrama interactivo de valor posicional (unidades, decenas, centenas, unidades de mil) con un número editable.
- Recta numérica para comparar naturales y ubicar soluciones de inecuaciones sencillas.
- Video corto propio: «¿Qué es una muestra y por qué no preguntamos a todo el mundo?». Guion de 3 min: caso de recreo, encuesta a 30 estudiantes, diferencia entre población y muestra. No usar un ID de YouTube inventado.
- Tabla de frecuencias editable para que el estudiante cambie los datos.

**Conexión con el plan:** pensamiento numérico y estadístico; se relaciona con la caracterización de variables cualitativas del período y con el proyecto de convivencia escolar (encuestas).

## Período 1 · Geometría — Unidad 1: Tópicos de la geometría euclidiana

**Anclas y reutilización:** [Conceptos básicos de geometría](../../geometria/conceptos-basicos-de-geometria.html), [Construcción de rectas](../../geometria/construccion-de-rectas.html); anclas `#conceptos-basicos-de-geometria` y `#construccion-de-rectas` del índice de Geometría.  
**Estándar:** utilizo técnicas y herramientas para la construcción de figuras planas y cuerpos con medidas dadas.  
**Pregunta de entrada:** ¿por qué una pared puede estar «a plomo», un muro «perpendicular» al piso y dos rieles «paralelos» si nunca se cruzan?

**Contenidos de la programación:** conceptos básicos de la geometría: punto, recta, plano; construcción de rectas paralelas, perpendiculares y secantes.

**Desarrollo**
- **Punto, recta y plano.** Son ideas primitivas que se modelan con el punto (sin dimensión), la recta (una dimensión, se prolonga sin fin) y el plano (dos dimensiones). Se nombran con mayúsculas los puntos (\(\overline{AB}\) es el segmento; \(AB\) o \(\overleftrightarrow{AB}\) la recta cuando se indica). Un segmento tiene extremos; una semirrecta, un origen.
- **Posiciones relativas de dos rectas.** Dos rectas del plano pueden ser **secantes** (se cruzan en un punto), **paralelas** (no se intersecan nunca) o **coincidentes** (son la misma). Si dos rectas secantes forman cuatro ángulos rectos, son **perpendiculares**. *Ejemplo:* las baldosas de un salón suelen marcar rectas paralelas en un sentido y perpendiculares en el otro.
- **Construcción con regla no graduada y compás.** Para trazar una perpendicular a una recta por un punto: con el compás, marca dos puntos a igual distancia del punto dado sobre la recta y traza arcos que se corten; une ese corte con el punto. Para una paralela, construye dos perpendiculares a la misma recta o copia el ángulo recto. *Práctica:* traza con instrumentos una recta perpendicular a \(r\) que pase por un punto \(P\) fuera de \(r\). **Respuesta:** se obtiene la perpendicular por construcción de arcos; debe comprobarse con escuadra.

**Cierre y evaluación:** construye en una hoja el plano de tu puesto con dos rectas paralelas y dos perpendiculares, marca los puntos y escribe tres relaciones de posición. Criterio: usa correctamente los instrumentos, nombra los elementos y justifica perpendicularidad o paralelismo.

**Medios sugeridos para ChatGPT**
- Lienzo geométrico interactivo con botones «paralela», «perpendicular», «secante» y puntos arrastrables.
- Diagrama de los tipos de rectas con ejemplos del colegio (rejas, baldosas, cancha).
- Video breve: demostración de construcción de perpendicular con compás; si no hay grabación, animación paso a paso con narración escrita.

**Conexión con el plan:** pensamiento espacial y métrico; base para ángulos (período 2), polígonos (período 3) y transformaciones (período 4).

## Período 2 · Matemáticas — Unidad 2: Otras operaciones con números naturales

**Anclas y reutilización:** [Múltiplos y Divisores](../../matematicas/multiplos-y-divisores.html), [Factores Primos](../../matematicas/factores-primos.html), [MCM y MCD](../../matematicas/mcm-y-mcd.html), [Tablas y Gráficos](../../estadistica/tablas-y-graficos.html).  
**Estándar:** formulo y resuelvo problemas en situaciones aditivas y multiplicativas en diferentes contextos y dominios numéricos.  
**Pregunta de entrada:** dos buses salen al mismo tiempo de la terminal: uno cada 12 minutos y otro cada 18. ¿Cuándo vuelven a salir juntos?

**Contenidos de la programación:** múltiplos y divisores; criterios de divisibilidad; descomposición en factores primos; mínimo común múltiplo y máximo común divisor; potenciación y sus propiedades; radicación y logaritmación de números naturales; estadística: dos variables cualitativas, tablas de contingencia, frecuencias relativas, tablas marginales y gráficos de barras para dos variables cualitativas.

**Desarrollo**
- **Divisibilidad y descomposición.** Criterios: por 2 termina en cifra par; por 3, la suma de cifras es múltiplo de 3; por 5 termina en 0 o 5; por 9, la suma de cifras es múltiplo de 9. *Ejemplo:* \(360=2^3\cdot3^2\cdot5\). *Práctica:* descompón 84. **Respuesta:** \(84=2^2\cdot3\cdot7\).
- **MCM y MCD.** El MCD es el mayor divisor común; el MCM, el menor múltiplo común. Con 12 y 18: \(12=2^2\cdot3\), \(18=2\cdot3^2\); MCD \(=2\cdot3=6\) y MCM \(=2^2\cdot3^2=36\). El primer reencuentro de los buses es a los **36 minutos**. *Práctica:* MCM y MCD de 8 y 20. **Respuesta:** MCD 4; MCM 40.
- **Potenciación, radicación y logaritmación.** \(a^n\) es el producto de \(n\) factores iguales a \(a\): \(2^5=32\). La raíz \( \sqrt[n]{x}=a \) pregunta qué número elevado a \(n\) da \(x\): \(\sqrt[3]{27}=3\). La logaritmación \(\log_b x=n\) pregunta a qué exponente hay que elevar \(b\) para obtener \(x\): \(\log_2 32=5\). Propiedades: \(a^m\cdot a^n=a^{m+n}\), \((a^m)^n=a^{mn}\), \(a^0=1\) (\(a\neq0\)).
- **Dos variables cualitativas.** Con dos preguntas (grado y transporte usado) se construye una tabla de contingencia de doble entrada; las frecuencias relativas dividen cada celda entre el total y las tablas marginales suman filas o columnas. *Ejemplo hipotético:* 40 estudiantes; 24 usan bus y 16 caminan; de los 24 que usan bus, 15 son de sexto. El gráfico de barras agrupadas compara las dos variables.

**Cierre y evaluación:** problema de la terminal: con salidas cada 15 y 25 minutos, halla el reencuentro (75 min) y explica la diferencia entre MCD y MCM. Completa una tabla de contingencia de 20 datos con frecuencias relativas y gráfico de barras.

**Medios sugeridos para ChatGPT**
- Simulador de buses con dos frecuencias ajustables y línea de tiempo que marca los reencuentros.
- Descomposición visual en árbol de factores primos.
- Constructor de tabla de contingencia y gráfico de barras agrupadas; datos de ejemplo hipotéticos.
- Video guion: «MCM y MCD en la terminal de buses» (3–4 min).

**Conexión con el plan:** pensamiento numérico y estadístico; educación ambiental mediante el reciclaje (agrupación de residuos por frecuencias y comparación de dos variables).

## Período 2 · Geometría — Unidad 2: Clasificación y construcción de los ángulos

**Anclas y reutilización:** [Conceptos y clasificación de ángulos](../../geometria/conceptos-y-clasificacion-de-angulos.html), [Construcción de ángulos](../../geometria/construccion-de-angulos.html); anclas `#conceptos-y-clasificacion-de-angulos` y `#construccion-de-angulos`.  
**Estándar:** utilizo técnicas y herramientas para la construcción de figuras planas y cuerpos con medidas dadas.  
**Pregunta de entrada:** ¿por qué las manecillas de un reloj a las 3:00 forman un ángulo recto y a las 6:00 forman un ángulo llano?

**Contenidos de la programación:** conceptos básicos del ángulo; clasificación según su medida y según su posición; construcción de ángulos con regla y transportador.

**Desarrollo**
- **Qué es un ángulo.** Es la abertura entre dos rayos que comparten un origen (vértice). Se mide en grados sexagesimales (°); un giro completo tiene 360°. *Ejemplo:* el ángulo marcado por las agujas a las 3:00 mide 90°.
- **Según su medida.** Agudo (< 90°), recto (90°), obtuso (90° < α < 180°), llano (180°) y completo (360°). *Práctica:* clasifica 45°, 120° y 180°. **Respuesta:** agudo, obtuso y llano.
- **Según su posición.** Dos ángulos son **adyacentes** si comparten vértice y un lado sin superponerse; **complementarios** si suman 90°; **suplementarios** si suman 180°; **opuestos por el vértice** si comparten vértice y sus lados son rayos opuestos (son iguales). *Ejemplo:* si un ángulo mide 35°, su complemento mide 55° y su suplemento 145°.
- **Construcción.** Con transportador: coloca el centro en el vértice, alinea el lado con 0° y marca la medida; con regla y compás: copia un ángulo dibujando un arco desde el vértice y otro arco con el mismo radio. *Práctica:* construye un ángulo de 125° y su suplemento. **Respuesta:** 125° + 55° = 180°; la construcción debe verificar ambas medidas.

**Cierre y evaluación:** diseña un «abanico de ángulos» de cartulina con 30°, 45°, 90° y 150°, clasifícalos y mide con transportador. Criterios: medida exacta (±2°), clasificación correcta y uso seguro de instrumentos.

**Medios sugeridos para ChatGPT**
- Transportador virtual con rayo giratorio que muestre la medida y el tipo de ángulo.
- Animación de ángulos opuestos por el vértice y suplementarios.
- Diagrama de ángulos en el entorno escolar (rampa, reloj, esquina, silla).
- Video corto: construcción de un ángulo con transportador y bisectriz.

**Conexión con el plan:** pensamiento espacial; se vincula con el cuidado del entorno (orientación y señalización) y con polígonos del período siguiente.

## Período 3 · Matemáticas — Unidad 3: Fracciones y decimales

**Anclas y reutilización:** [Fracciones](../../matematicas/fracciones.html), [Números Decimales](../../matematicas/numeros-decimales.html), [Estadística y Aleatoriedad](../../estadistica/estadistica-y-aleatoriedad.html).  
**Estándar:** utilizo números en sus diferentes presentaciones (fracciones, decimales, razones, porcentajes) para resolver problemas.  
**Pregunta de entrada:** si una receta pide 3/4 de taza de harina y solo tienes una taza de 1/3, ¿cómo mides la cantidad exacta sin adivinar?

**Contenidos de la programación:** las fracciones; operaciones entre fracciones (suma, resta, multiplicación, división); transformar fracción a decimal y decimal a fracción; estadística: experimento aleatorio y determinista, espacio muestral, evento, suceso y problemas de aplicación.

**Desarrollo**
- **Fracciones y equivalencia.** Una fracción \(a/b\) representa \(a\) partes de \(b\) partes iguales. Propias (< 1), impropias (> 1) y mixtas. \(\frac{2}{4}=\frac{1}{2}\) porque se simplifica dividiendo numerador y denominador entre 2; también se amplifica multiplicando ambos por el mismo número. *Práctica:* simplifica \(\frac{18}{24}\). **Respuesta:** \(\frac{3}{4}\).
- **Operaciones.** Suma/resta con igual denominador: se operan numeradores; con distinto denominador se busca el MCM: \(\frac{1}{3}+\frac{1}{4}=\frac{4}{12}+\frac{3}{12}=\frac{7}{12}\). Multiplicación: numerador por numerador y denominador por denominador. División: se multiplica por la fracción invertida: \(\frac{2}{5}\div\frac{3}{4}=\frac{2}{5}\cdot\frac{4}{3}=\frac{8}{15}\). *Práctica:* \(\frac{5}{6}-\frac{1}{3}\). **Respuesta:** \(\frac{1}{2}\).
- **Fracción y decimal.** \(\frac{3}{4}=0{,}75\); \(0{,}6=\frac{6}{10}=\frac{3}{5}\). Los decimales exactos terminan; otros son periódicos (por ejemplo \(1/3=0{,}\overline{3}\)). *Práctica:* escribe \(7/8\) como decimal. **Respuesta:** 0,875.
- **Experimentos aleatorios.** En un experimento aleatorio no se puede predecir el resultado (lanzar un dado); en uno determinista, sí (calentar agua a 100 °C a nivel del mar, si se cumplen condiciones). El espacio muestral del dado es {1,2,3,4,5,6}; sacar par es un evento con sucesos {2,4,6}. *Práctica:* espacio muestral de lanzar una moneda. **Respuesta:** {cara, sello}.

**Cierre y evaluación:** adapta una receta para 6 personas si la original es para 4; explica cada operación con fracciones, escribe los resultados en decimal y registra en una tabla 20 lanzamientos de moneda comparando frecuencias. Criterios: operaciones correctas, conversión y registro ordenado.

**Medios sugeridos para ChatGPT**
- Simulador visual de fracciones con barras y círculos que se dividen; suma y resta paso a paso.
- Lanzador virtual de moneda/dado con contador de frecuencias.
- Diagrama de la recta numérica para ubicar fracciones y decimales.
- Video guion: «De la fracción al decimal y viceversa» con ejemplos de receta.

**Conexión con el plan:** pensamiento numérico y aleatorio; hábitos saludables (porciones y recetas) y uso responsable del tiempo libre.

## Período 3 · Geometría — Unidad 3: Polígonos y plano cartesiano

*Nota: el documento oficial repite en este período el título «Clasificación y construcción de los ángulos»; los contenidos y el desempeño corresponden a polígonos y plano cartesiano.*

**Anclas y reutilización:** [Polígonos](../../geometria/poligonos.html), [Plano Cartesiano](../../geometria/plano-cartesiano.html); anclas `#poligonos` y `#plano-cartesiano`.  
**Estándar:** resuelvo y formulo problemas que involucren factores escalares (diseño de maquetas, mapas).  
**Pregunta de entrada:** ¿qué tienen en común una señal de pare hexagonal y una baldosa cuadrada, y cómo las ubicarías en un mapa del colegio?

**Contenidos de la programación:** polígonos; clasificación de los polígonos (regulares e irregulares); construcción de triángulos; construcción de cuadriláteros.

**Desarrollo**
- **Polígonos.** Figura plana cerrada formada por segmentos de recta que no se cruzan. Elementos: lados, vértices, ángulos interiores. Se nombran por el número de lados: triángulo (3), cuadrilátero (4), pentágono (5), hexágono (6), etc. **Regular** si todos sus lados y ángulos son iguales (pentágono regular); **irregular** si no. También pueden ser convexos o cóncavos.
- **Triángulos.** Por lados: equilátero (3 iguales), isósceles (2 iguales), escaleno (3 distintas). Por ángulos: acutángulo, rectángulo, obtusángulo. La suma de ángulos interiores es 180°. *Ejemplo:* un triángulo con ángulos de 50° y 60° tiene el tercero de 70° (acutángulo).
- **Cuadriláteros.** Paralelogramos (paralelos dos a dos: cuadrado, rectángulo, rombo, romboide), trapecios (un par de lados paralelos) y trapezoides. La suma de ángulos interiores es 360°. *Práctica:* clasifica un cuadrilátero con 4 lados iguales y un ángulo recto. **Respuesta:** cuadrado (rombo con ángulo recto).
- **Construcción y plano cartesiano.** Construye un triángulo con regla y compás dadas las medidas de sus lados (intersección de arcos) y un rectángulo con escuadra o transportador. En el plano cartesiano, un punto se ubica con (x, y): el primer número indica el desplazamiento horizontal y el segundo, el vertical. *Ejemplo:* A(2, 3) está 2 unidades a la derecha y 3 hacia arriba del origen.

**Cierre y evaluación:** diseña en el plano cartesiano el croquis del salón (puerta, ventanas y puestos) usando coordenadas; construye un pentágono regular y un triángulo con medidas dadas. Criterio: coordenadas correctas, clasificación justificada y construcción con instrumentos.

**Medios sugeridos para ChatGPT**
- Geoplano o lienzo cartesiano interactivo para ubicar puntos y construir polígonos.
- Clasificador visual de polígonos (regular/irregular, convexo/cóncavo; triángulos y cuadriláteros).
- Animación de construcción de triángulo por lados con regla y compás.
- Reto: «Ubica los puestos del salón en coordenadas».

**Conexión con el plan:** pensamiento espacial y métrico; educación para la movilidad segura (croquis de rutas y puntos críticos del entorno).

## Período 4 · Matemáticas — Unidad 4: Números decimales, razones y proporciones

**Anclas y reutilización:** [Números Decimales](../../matematicas/numeros-decimales.html), [Razones y Porcentajes](../../matematicas/razones-y-porcentajes.html), [Probabilidad y Conjuntos](../../estadistica/probabilidad-y-conjuntos.html).  
**Estándar:** argumento los procedimientos, conceptos y propiedades empleados en la solución de problemas haciendo uso de los números decimales y de la proporcionalidad.  
**Pregunta de entrada:** en una tienda, un artículo de $45.000 tiene 20 % de descuento. ¿Cuánto se paga y por qué no basta con restar 20 al precio?

**Contenidos de la programación:** números decimales; orden; adición, sustracción, multiplicación y división; solución de problemas; razones y proporciones; porcentajes; estadística: concepto de probabilidad, probabilidad clásica, operaciones entre conjuntos, probabilidad conjuntiva y tabla de frecuencias para datos agrupados.

**Desarrollo**
- **Decimales.** Se comparan por la parte entera y luego décimas, centésimas, etc. Suma y resta alinean comas; multiplicación cuenta decimales del resultado; división se convierte en entera moviendo la coma. *Ejemplo:* \(2{,}5\times1{,}2=3{,}00=3\). *Práctica:* \(7{,}2\div0{,}3\). **Respuesta:** 24.
- **Razón y proporción.** Una razón compara dos cantidades (\(3:4\) o \(3/4\)); una proporción iguala dos razones (\(a/b=c/d\)). En una proporción el producto de extremos es igual al de medios: \(3\times12=4\times9\). *Ejemplo:* si 4 cuadernos cuestan $12.000, 6 cuestan \(12.000\times6/4=\$18.000\).
- **Porcentajes.** Un porcentaje es una razón con denominador 100: \(20\%=20/100=0{,}2\). El descuento es \(0{,}2\times45.000=\$9.000\); se paga \(45.000-9.000=\$36.000\). *Práctica:* ¿cuánto es 15 % de 60.000? **Respuesta:** $9.000.
- **Probabilidad y tablas agrupadas.** La probabilidad clásica es \(P(A)=\frac{\text{casos favorables}}{\text{casos posibles}}\). Dos eventos son conjuntos: \(A\cap B\) es «ocurren ambos» y \(P(A\cap B)\) es la probabilidad conjuntiva; \(A\cup B\) es «ocurre al menos uno». *Ejemplo:* al lanzar un dado, \(P(\text{par})=3/6=1/2\); \(P(\text{par y mayor que 3})=P(\{4,6\})=2/6=1/3\). Para datos agrupados, cada intervalo tiene su frecuencia y las probabilidades se calculan con frecuencias relativas.

**Cierre y evaluación:** presupuesto familiar hipotético: compra con descuento, IVA explicado como porcentaje, registro de 30 datos de gastos en intervalos y cálculo de frecuencias. Criterios: operaciones decimales correctas, proporción bien planteada, interpretación del porcentaje y probabilidad.

**Medios sugeridos para ChatGPT**
- Simulador de compras con slider de descuento y precio; lectura del valor final y desglose.
- Recta numérica de decimales y comparador.
- Diagrama de Venn interactivo para eventos y probabilidad.
- Tabla de frecuencias para datos agrupados con histograma.
- Video guion: «Porcentajes en el mercado» (3 min).

**Conexión con el plan:** pensamiento numérico, métrico y aleatorio; educación financiera básica y resolución de conflictos (acuerdos en el aula al repartir recursos).

## Período 4 · Geometría — Unidad 4: Transformaciones lineales

**Anclas y reutilización:** [Transformaciones geométricas](../../geometria/transformaciones-geometricas.html), [Plano Cartesiano](../../geometria/plano-cartesiano.html); anclas `#transformaciones-geometricas` y `#plano-cartesiano`.  
**Estándar:** resuelvo y formulo problemas que involucren factores escalares (diseño de maquetas, mapas).  
**Pregunta de entrada:** al diseñar una camiseta o un mosaico, ¿cómo se puede repetir una figura girándola o reflejándola sin deformarla?

**Contenidos de la programación:** plano cartesiano; transformaciones lineales; traslación; reflexión; rotación; homotecias.

**Desarrollo**
- **Traslación.** Cada punto de la figura se mueve la misma distancia en la misma dirección: \((x,y)\to(x+a,y+b)\). Conserva forma, tamaño y orientación; es una transformación isométrica. *Ejemplo:* trasladar \((-1,0)\) con vector (3, -2) da (2, -2).
- **Reflexión.** Cada punto se refleja respecto de una recta (eje). Respecto al eje x: \((x,y)\to(x,-y)\); respecto al eje y: \((x,y)\to(-x,y)\). Conserva tamaño y forma, pero invierte la orientación. *Ejemplo:* A(3, 2) reflejado en el eje x da A'(3, -2).
- **Rotación.** Gira la figura alrededor de un punto un ángulo dado (90°, 180°…). En sentido antihorario respecto al origen: 90° lleva \((x,y)\to(-y,x)\); 180° lleva \((x,y)\to(-x,-y)\). Conserva las medidas. *Práctica:* rota (2, 0) 90° antihorario respecto al origen. **Respuesta:** (0, 2).
- **Homotecia.** Amplía o reduce la figura respecto a un centro con una razón \(k\): \((x,y)\to(kx, ky)\) si el centro es el origen. Si \(k>1\) amplía; si \(0<k<1\) reduce; conserva la forma y los ángulos, no el tamaño. *Ejemplo:* con \(k=2\), el triángulo de vértices (1,0), (0,1), (1,1) duplica sus coordenadas y su área se multiplica por 4.

**Cierre y evaluación:** crea un patrón de dos figuras y aplica traslación, reflexión, rotación de 90° y homotecia \(k=0{,}5\); registra coordenadas iniciales y finales en una tabla. Criterios: coordenadas correctas, identificación de qué propiedades se conservan y explicación de la diferencia entre isometría y homotecia.

**Medios sugeridos para ChatGPT**
- Lienzo cartesiano interactivo con controles para trasladar (vector), reflejar (eje), rotar (ángulo) y aplicar homotecia (razón).
- Galería de patrones de tejidos, balcones y mosaicos del Huila; cada uno con la transformación identificada.
- Reto de diseño: formar un friso con una figura y tres transformaciones.

**Conexión con el plan:** pensamiento espacial y métrico; aprecio por el patrimonio cultural y las composiciones artísticas regionales; resolución de conflictos mediante acuerdos de diseño.
