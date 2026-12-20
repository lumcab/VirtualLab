# Matemáticas y Geometría · Octavo

**Fuente:** `Area Matemáticas/PROGRAMACIÓN GENERAL DE MATEMÁTICAS Y GEOMETRÍA 2026.docx`, grado octavo.  
**Estructura:** cuatro períodos con una unidad de Matemáticas y una de Geometría en cada uno. Los contenidos de Estadística que figuran en las unidades se integran en ellas.  
**Uso:** material para las páginas finales con el modelo de `fisica/cinematica.html`. Los datos de ejemplo son hipotéticos.

## Período 1 · Matemáticas — Unidad 1: Sistemas numéricos y expresiones algebraicas

**Anclas y reutilización:** [Potencias, raíces y números reales](../../matematicas/potencias-raices-y-numeros-reales.html), [Lenguaje algebraico y polinomios](../../matematicas/lenguaje-algebraico-y-polinomios.html) (guía inicial); ancla `#lenguaje-algebraico-y-polinomios`.  
**Estándar:** utilizo números reales en sus diferentes representaciones y en diversos contextos.  
**Pregunta de entrada:** ¿cómo se escribe con símbolos «el doble de un número más cinco» y por qué el álgebra permite resolver muchos casos con una sola expresión?

**Contenidos de la programación:** números naturales, enteros, racionales, irracionales y reales; expresiones algebraicas; clasificación (monomios, binomios, trinomios y polinomios); valor numérico; lenguaje del álgebra; valor absoluto y relativo de un polinomio; suma y resta de polinomios.

**Desarrollo**
- **Conjuntos numéricos.** \(\mathbb{N}\subset\mathbb{Z}\subset\mathbb{Q}\subset\mathbb{R}\). Un racional se escribe como cociente de enteros (0,75; \(-\frac{2}{3}\); 5) y su decimal es exacto o periódico. Un irracional no puede escribirse así: \(\sqrt{2}\), \(\pi\), \(0{,}101001000\ldots\). Los reales reúnen racionales e irracionales y llenan la recta. *Práctica:* clasifica \(\sqrt{9}\), \(\sqrt{7}\) y \(0{,}\overline{3}\). **Respuesta:** racional (3), irracional y racional.
- **Lenguaje algebraico.** La variable representa un número que puede cambiar y el coeficiente lo multiplica. «El triple de un número menos 4» → \(3x-4\); «el cuadrado de la suma de dos números» → \((a+b)^2\), distinto de \(a^2+b^2\). *Práctica:* escribe «la mitad del producto de dos números consecutivos». **Respuesta:** \(\frac{n(n+1)}{2}\).
- **Expresiones algebraicas.** Monomio: un término con coeficiente, variable y exponente natural (\(-5x^3y^2\)); binomio: dos términos; trinomio: tres; polinomio: uno o más términos. El grado de un término es la suma de exponentes de sus variables y el del polinomio es el mayor grado de sus términos; el coeficiente principal acompaña al término de mayor grado. *Ejemplo:* \(4x^3-2x^2+7x-1\) es un polinomio de grado 3, coeficiente principal 4, término independiente −1.
- **Valor numérico, suma y resta.** Se evalúa sustituyendo cada variable por un número. *Ejemplo:* \(2x^2-3x+1\) en \(x=-2\): \(2(4)-3(-2)+1=8+6+1=15\). Para sumar se reducen términos semejantes: \((3x^2-2x+5)+(x^2+4x-1)=4x^2+2x+4\). Para restar se cambia el signo del segundo: \((5x^2-3x)-(2x^2+x)=5x^2-3x-2x^2-x=3x^2-4x\). *Práctica:* resta \( (4a-7)-(a-2)\). **Respuesta:** \(3a-5\).

**Cierre y evaluación:** traduce cinco frases al lenguaje algebraico, clasifica polinomios, calcula valores numéricos y resuelve una suma y una resta. Criterios: distingue conjuntos numéricos, usa correctamente paréntesis y signos, reduce términos semejantes.

**Medios sugeridos para ChatGPT**
- Línea de conjuntos numéricos con ejemplos clasificados al arrastrar.
- Constructor de expresiones algebraicas que muestra el valor numérico con sliders.
- Fichas clasificadoras de monomio/binomio/trinomio/polinomio con grado y coeficiente principal.
- Video guion: «Del lenguaje cotidiano al lenguaje algebraico» (4 min).

**Conexión con el plan:** pensamiento numérico y variacional; se relaciona con el análisis de composiciones artísticas huilenses (patrones y simetrías descritos con expresiones).

## Período 1 · Geometría — Unidad 1: Geometría euclidiana

**Anclas y reutilización:** [Conceptos y clasificación de ángulos](../../geometria/conceptos-y-clasificacion-de-angulos.html), [Polígonos](../../geometria/poligonos.html), [Congruencia y teorema de Pitágoras](../../geometria/congruencia-y-teorema-de-pitagoras.html) (guía inicial).  
**Estándar:** selecciono y uso técnicas e instrumentos para medir longitudes, áreas de superficies, volúmenes y ángulos con niveles de precisión apropiados.  
**Pregunta de entrada:** un albañil quiere comprobar si una esquina está a 90° midiendo 3 m, 4 m y 5 m. ¿Por qué esos números le dan confianza?

**Contenidos de la programación:** ángulos y su clasificación; triángulos y su clasificación; puntos notables de un triángulo; aplicación del teorema de Pitágoras; resolución de problemas con teoremas básicos.

**Desarrollo**
- **Ángulos y triángulos.** Ángulos: agudo, recto, obtuso, llano; complementarios suman 90°, suplementarios 180° y opuestos por el vértice son iguales. Los triángulos se clasifican por lados (equilátero, isósceles, escaleno) y por ángulos (acutángulo, rectángulo, obtusángulo). La suma de ángulos interiores es 180° y cada ángulo exterior es igual a la suma de los dos interiores no adyacentes. Un lado es menor que la suma de los otros dos. *Práctica:* ¿pueden ser lados de un triángulo 2, 3 y 6? **Respuesta:** no, 2+3<6.
- **Puntos notables.** El **baricentro** (o centroide) es el corte de las medianas (segmentos del vértice al punto medio del lado opuesto); el **ortocentro**, de las alturas; el **circuncentro**, de las mediatrices (equidista de los vértices); el **incentro**, de las bisectrices (equidista de los lados y centro de la circunferencia inscrita). En un triángulo equilátero los cuatro coinciden. *Ejemplo:* el baricentro divide cada mediana en relación 2:1 desde el vértice.
- **Teorema de Pitágoras.** En todo triángulo rectángulo, \(a^2+b^2=c^2\), donde \(c\) es la hipotenusa (lado opuesto al ángulo recto). *Ejemplo:* catetos 6 y 8 → \(c=\sqrt{36+64}=10\). Si \(c=13\) y \(a=5\) → \(b=\sqrt{169-25}=12\). *Práctica:* hipotenusa 10, cateto 6. **Respuesta:** 8.
- **Problemas con teoremas básicos.** El recíproco permite comprobar ángulos rectos: si \(3^2+4^2=5^2\), el triángulo es rectángulo. *Aplicación:* una escalera de 5 m apoyada a 3 m de la pared alcanza \(\sqrt{25-9}=4\) m de altura. *Práctica:* una cuerda de 13 m y otra de 5 m forman un triángulo con el poste; si son catetos, ¿cuánto mide el tercer lado? **Respuesta:** \(\sqrt{13^2+5^2}=\sqrt{194}\approx13{,}9\) m.

**Cierre y evaluación:** construye un triángulo con medidas dadas, ubica sus puntos notables con regla y compás y resuelve un problema de escalera o cancha. Criterios: clasificación, ubicación correcta, uso del teorema y unidades.

**Medios sugeridos para ChatGPT**
- Lienzo interactivo de triángulo con baricentro, ortocentro, circuncentro e incentro; cambiar vértices.
- Comprobador visual del teorema de Pitágoras con cuadrados sobre los lados.
- Escalera contra una pared con control de distancia y altura.
- Video guion: «3-4-5 sin ser magia: el teorema de Pitágoras en la construcción».

**Conexión con el plan:** pensamiento espacial y métrico; análisis de composiciones artísticas y patrimonio cultural; precisión en mediciones.

## Período 2 · Matemáticas — Unidad 2: Polinomios, productos notables y división

**Anclas y reutilización:** [Productos notables y factorización](../../matematicas/productos-notables-y-factorizacion.html) (guía inicial), [Lenguaje algebraico y polinomios](../../matematicas/lenguaje-algebraico-y-polinomios.html) (guía inicial).  
**Estándar:** resuelvo problemas y simplifico cálculos usando propiedades y relaciones de los números reales y de las relaciones y operaciones entre ellos.  
**Pregunta de entrada:** ¿por qué \((x+3)^2\) no es \(x^2+9\)? ¿Qué término falta y por qué aparece?

**Contenidos de la programación:** multiplicación de polinomios; productos notables; división de polinomios; cocientes notables; figuras congruentes (título de la unidad).

**Desarrollo**
- **Multiplicación de polinomios.** Se aplica la propiedad distributiva y se reducen términos semejantes. \((2x+3)(x-4)=2x^2-8x+3x-12=2x^2-5x-12\). *Práctica:* \((x-2)(x+5)\). **Respuesta:** \(x^2+3x-10\).
- **Productos notables.** \((a+b)^2=a^2+2ab+b^2\); \((a-b)^2=a^2-2ab+b^2\); \((a+b)(a-b)=a^2-b^2\); \((x+a)(x+b)=x^2+(a+b)x+ab\). *Ejemplo:* \((2x+3)^2=4x^2+12x+9\); \((5x-2y)(5x+2y)=25x^2-4y^2\). *Práctica:* \((x+7)(x-7)\). **Respuesta:** \(x^2-49\).
- **División de polinomios.** Para dividir entre un monomio se divide cada término: \((12x^3-8x^2+4x)\div4x=3x^2-2x+1\). En la división larga se repite: dividir el primer término, multiplicar, restar y bajar el siguiente. *Ejemplo:* \((x^2+5x+6)\div(x+2)=x+3\) porque \((x+2)(x+3)=x^2+5x+6\). *Práctica:* \((x^2-x-12)\div(x-4)\). **Respuesta:** \(x+3\).
- **Cocientes notables.** Diferencia de cuadrados: \((a^2-b^2)/(a-b)=a+b\). Cubos: \((a^3-b^3)/(a-b)=a^2+ab+b^2\); \((a^3+b^3)/(a+b)=a^2-ab+b^2\). *Ejemplo:* \((x^3-8)/(x-2)=x^2+2x+4\) (con \(x\neq2\)). *Práctica:* \((x^3+27)/(x+3)\). **Respuesta:** \(x^2-3x+9\).
- **Figuras congruentes.** Dos figuras son congruentes si tienen igual forma y tamaño; se puede pasar de una a otra con movimientos rígidos (traslación, rotación o reflexión). En triángulos se justifica con LLL, LAL o ALA. *Ejemplo:* dos triángulos con lados 3, 4, 5 son congruentes (LLL) aunque estén girados.

**Cierre y evaluación:** resuelve una selección de multiplicaciones, productos notables, divisiones y cocientes notables justificando cada paso; identifica figuras congruentes en un diseño. Criterios: aplica propiedades, respeta signos, verifica multiplicando.

**Medios sugeridos para ChatGPT**
- Visualizador del producto de binomios con área de rectángulos (modelo geométrico).
- Divisor polinómico paso a paso que resalta dividir-multiplicar-restar-bajar.
- Comparador de figuras para decidir congruencia con movimientos rígidos.
- Video guion: «El cuadrado de un binomio en baldosas».

**Conexión con el plan:** pensamiento variacional y espacial; reconocimiento de derechos y deberes; rigor en el razonamiento.

## Período 2 · Geometría — Unidad 2: Razonamiento deductivo

**Anclas y reutilización:** [Congruencia y teorema de Pitágoras](../../geometria/congruencia-y-teorema-de-pitagoras.html) (guía inicial), [Polígonos](../../geometria/poligonos.html).  
**Estándar:** justifico la pertinencia de utilizar unidades de medida estandarizadas en situaciones tomadas de distintas ciencias.  
**Pregunta de entrada:** «Todos los números primos son impares». ¿Basta repetir la frase para que sea verdadera? ¿Cómo se refuta una afirmación general?

**Contenidos de la programación:** razonamiento deductivo; generalidades falsas y contraejemplos; método directo de demostración; teorema de Pitágoras.

**Desarrollo**
- **Deducción y conjetura.** Una conjetura nace de observar casos; una demostración deduce la conclusión a partir de premisas aceptadas. Un solo contraejemplo refuta una afirmación universal. *Ejemplo:* «todo número primo es impar» es falsa: 2 es primo y es par. *Práctica:* halla un contraejemplo a «si un número termina en 3, es primo». **Respuesta:** 33 = 3×11 (también 63, etc.).
- **Método directo.** Se parte de la hipótesis, se usan definiciones y propiedades ya válidas y se llega a la tesis. *Ejemplo:* la suma de dos números pares es par. Si \(a=2m\) y \(b=2n\), entonces \(a+b=2m+2n=2(m+n)\), que tiene factor 2, luego es par. *Práctica:* demuestra que la suma de dos impares es par usando \(2m+1\) y \(2n+1\). **Respuesta:** \((2m+1)+(2n+1)=2(m+n+1)\), par.
- **Teorema y recíproco de Pitágoras.** En un triángulo rectángulo de catetos \(a,b\) e hipotenusa \(c\), \(a^2+b^2=c^2\). El recíproco dice que si en un triángulo se cumple esa igualdad, entonces es rectángulo. *Ejemplo:* 9, 12 y 15: \(81+144=225=15^2\), luego es rectángulo. *Práctica:* ¿es rectángulo un triángulo de lados 7, 24 y 25? **Respuesta:** sí, \(49+576=625=25^2\).
- **Validez y unidades.** Un resultado pierde validez si se mezclan unidades (por ejemplo, medir un cateto en cm y otro en m). Antes de demostrar o calcular, convierte al mismo sistema y declara la precisión. *Práctica:* un triángulo rectángulo tiene catetos de 30 cm y 0,4 m. **Respuesta:** hipotenusa \(\sqrt{0{,}09+0{,}16}=0{,}5\) m = 50 cm.

**Cierre y evaluación:** escribe una conjetura sobre paridad o divisibilidad, intenta demostrarla por método directo y halla un contraejemplo si es falsa; resuelve un problema con Pitágoras verificando unidades. Criterios: distingue ejemplo de demostración, explicita hipótesis y tesis, usa unidades coherentes.

**Medios sugeridos para ChatGPT**
- Tabla de conjeturas: «¿verdadera o falsa?» con buscador de contraejemplos.
- Pizarrón de demostración paso a paso (par + par, impar + impar).
- Animación del teorema de Pitágoras y su recíproco con triángulos generados.
- Reto: «Encuentra el error en esta demostración».

**Conexión con el plan:** pensamiento lógico y espacial; reconocimiento de derechos y deberes; honestidad intelectual.

## Período 3 · Matemáticas — Unidad 3: Factorización, ecuaciones lineales y semejanza

**Anclas y reutilización:** [Productos notables y factorización](../../matematicas/productos-notables-y-factorizacion.html) (guía inicial), [Ecuaciones e inecuaciones](../../matematicas/ecuaciones-e-inecuaciones.html), [Tablas y Gráficos](../../estadistica/tablas-y-graficos.html) (polígonos de frecuencias).  
**Estándar:** resuelvo problemas y simplifico cálculos usando propiedades y relaciones de los números reales y de las relaciones y operaciones entre ellos.  
**Pregunta de entrada:** un vendedor mezcla bolsas de 6 y 9 dulces. ¿De qué maneras puede factorizar la expresión \(6x+9y\) para mostrar el factor común?

**Contenidos de la programación:** factorización; factor común monomio y polinomio; cuadrado de la suma de dos términos; ecuaciones de primer grado con signos de agrupación; aplicación de ecuaciones lineales; diferencia de cuadrados; trinomio cuadrado perfecto; polígonos de frecuencias; interpretación de tablas y gráficos; semejanza de triángulos (título).

**Desarrollo**
- **Factor común.** Se extrae el MCD de los coeficientes y la menor potencia de cada variable común. *Ejemplo:* \(6x^3-9x^2=3x^2(2x-3)\); por agrupación: \(ax+ay+bx+by=a(x+y)+b(x+y)=(x+y)(a+b)\). *Práctica:* factoriza \(4x^2-8x\). **Respuesta:** \(4x(x-2)\).
- **Diferencia de cuadrados y trinomio cuadrado perfecto.** \(a^2-b^2=(a-b)(a+b)\); \(a^2+2ab+b^2=(a+b)^2\); \(a^2-2ab+b^2=(a-b)^2\). *Ejemplo:* \(x^2-16=(x-4)(x+4)\); \(x^2+6x+9=(x+3)^2\). *Práctica:* factoriza \(9x^2-25\). **Respuesta:** \((3x-5)(3x+5)\).
- **Ecuaciones de primer grado con signos de agrupación.** Primero se eliminan paréntesis, luego se agrupan variables a un lado y constantes al otro. *Ejemplo:* \(2(x-3)+4=3x+1\to2x-6+4=3x+1\to2x-2=3x+1\to-3=x\). Comprobación: \(2(-3-3)+4=-8\) y \(3(-3)+1=-8\). *Práctica:* \(5(x+1)-2=3x+9\). **Respuesta:** \(x=3\). Aplicación: si el perímetro de un rectángulo es 34 cm y el largo es 3 cm más que el ancho, \(2(x+x+3)=34\to x=7\) cm y largo 10 cm.
- **Polígonos de frecuencias.** Con datos agrupados se unen los puntos medios (marcas de clase) de las barras del histograma; sirve para comparar la forma de dos distribuciones. *Ejemplo hipotético:* tiempos de traslado al colegio en intervalos de 5 min; el polígono muestra el intervalo donde se concentran los estudiantes. Interpreta siempre ejes, unidades y total.

**Cierre y evaluación:** factoriza seis expresiones variadas, resuelve tres ecuaciones con paréntesis y un problema de aplicación, y grafica un polígono de frecuencias con datos del curso. Criterios: factorización completa, verificación de la solución y lectura correcta de ejes.

**Medios sugeridos para ChatGPT**
- Tarjetas de factorización que muestran la multiplicación inversa al completar el par.
- Balanza algebraica para ecuaciones con paréntesis.
- Constructor de histograma y polígono de frecuencias con tabla editable.
- Video guion: «Factorizar es repartir en grupos iguales».

**Conexión con el plan:** pensamiento variacional y estadístico; reconocimiento de especies nativas (distribución por intervalos de áreas o alturas); resolución de problemas del entorno.

## Período 3 · Geometría — Unidad 3: Congruencia y semejanza de triángulos

**Anclas y reutilización:** [Congruencia y teorema de Pitágoras](../../geometria/congruencia-y-teorema-de-pitagoras.html) (guía inicial), [Semejanza y Escala](../../geometria/semejanza-y-escala.html), [Polígonos](../../geometria/poligonos.html).  
**Estándar:** resuelvo problemas y simplifico cálculos usando propiedades y relaciones de los números reales y de las relaciones y operaciones entre ellos.  
**Pregunta de entrada:** una fotografía de una torre y su sombra miden 6 cm y 4 cm en el papel; la sombra real de la torre mide 12 m. ¿Cómo saber la altura real sin subir a medirla?

**Contenidos de la programación:** congruencia; criterios LLL, LAL y ALA; semejanza de triángulos; criterios LLL, LAL y ALA; perímetro y área de triángulos.

**Desarrollo**
- **Congruencia.** Dos triángulos son congruentes si tienen lados y ángulos correspondientes iguales. Criterios: **LLL** (tres lados), **LAL** (dos lados y el ángulo entre ellos) y **ALA** (dos ángulos y el lado entre ellos). Con menos datos no se garantiza. *Ejemplo:* si AB=DE, BC=EF y CA=FD, entonces \(\triangle ABC\cong\triangle DEF\) por LLL. *Práctica:* ¿basta conocer dos lados y un ángulo no comprendido? **Respuesta:** no; falta el ángulo entre los lados.
- **Semejanza.** Dos triángulos son semejantes si sus ángulos correspondientes son iguales y sus lados correspondientes proporcionales. Criterios: **AA** (dos ángulos iguales), **LAL** (dos lados proporcionales y ángulo comprendido igual) y **LLL** (los tres lados correspondientes proporcionales). La programación escribe«ALA» entre los criterios de semejanza; rigurosamente ALA implica AA y se usa como AA. *Ejemplo:* razón de semejanza 2:3; si un lado mide 6 cm, el correspondiente mide \(6\times3/2=9\) cm. *Práctica:* lados 4 y 6 cm en un triángulo semejante al anterior de razón 2:3. **Respuesta:** 6 y 9 cm (si están en el triángulo mayor).
- **Perímetro y área.** En triángulos semejantes con razón \(k\), el perímetro se multiplica por \(k\) y el área por \(k^2\); los triángulos congruentes tienen \(k=1\). *Ejemplo:* \(A=\frac{b h}{2}\): base 8 cm y altura 5 cm → 20 cm². Si el triángulo semejante tiene razón 3, su área es \(9\times20=180\) cm². *Práctica:* triángulo base 6 m y altura 4 m. **Respuesta:** 12 m².
- **Aplicación con sombras.** Si dos triángulos rectángulos formados por un objeto y su sombra comparten el ángulo del sol, son semejantes (AA). \(\frac{\text{altura torre}}{\text{sombra torre}}=\frac{\text{altura referente}}{\text{sombra referente}}\). *Ejemplo:* poste de 2 m con sombra de 1,5 m; torre con sombra de 12 m → altura \(=2\times12/1{,}5=16\) m. *Práctica:* regla de 1 m con sombra de 0,8 m; edificio con sombra de 20 m. **Respuesta:** 25 m.

**Cierre y evaluación:** mide la altura de un árbol o poste del colegio por sombras o por espejo usando semejanza, con dibujo del esquema y cálculos. Criterios: criterio de semejanza declarado, proporción correcta, unidades y estimación del margen de error.

**Medios sugeridos para ChatGPT**
- Comparador de triángulos con lados y ángulos editables que evalúa LLL, LAL, ALA, AA.
- Simulador de sombras: fuente de luz, poste y torre con alturas variables.
- Visor de razón de semejanza con perímetro y área que cambian por \(k\) y \(k^2\).
- Video guion: «Medir un árbol con su sombra».

**Conexión con el plan:** pensamiento espacial y métrico; reconocimiento de especies nativas (alturas y distancias en el entorno); trabajo cooperativo.

## Período 4 · Matemáticas — Unidad 4: Fracciones algebraicas

**Anclas y reutilización:** [Productos notables y factorización](../../matematicas/productos-notables-y-factorizacion.html) (guía inicial), [Ecuaciones e inecuaciones](../../matematicas/ecuaciones-e-inecuaciones.html).  
**Estándar:** resuelvo problemas y simplifico cálculos usando propiedades y relaciones de los números reales y de las relaciones y operaciones entre ellos.  
**Pregunta de entrada:** ¿cómo se simplifica una expresión con letras en el denominador sin «cancelar» términos que no están multiplicando?

**Contenidos de la programación:** factorización de trinomios de la forma \(x^2+bx+c\) y \(ax^2+bx+c\); completación de cuadrados; suma y diferencia de cubos; fracciones algebraicas; suma y resta de fracciones algebraicas.

**Desarrollo**
- **Trinomio \(x^2+bx+c\).** Se buscan dos números que multiplicados den \(c\) y sumados den \(b\). \(x^2+5x+6=(x+2)(x+3)\), porque 2×3=6 y 2+3=5. *Práctica:* \(x^2-7x+12\). **Respuesta:** \((x-3)(x-4)\).
- **Trinomio \(ax^2+bx+c\).** Se multiplica \(a\cdot c\), se buscan dos números que den ese producto y sumen \(b\), se descompone el término central y se agrupa. *Ejemplo:* \(2x^2+7x+3\): \(ac=6\); 6 y 1 suman 7 → \(2x^2+6x+x+3=2x(x+3)+1(x+3)=(2x+1)(x+3)\). *Práctica:* \(3x^2-10x+8\) (\(ac=24\), −6 y −4). **Respuesta:** \((3x-4)(x-2)\).
- **Completación de cuadrados y cubos.** \(x^2+bx=\left(x+\frac{b}{2}\right)^2-\left(\frac{b}{2}\right)^2\). *Ejemplo:* \(x^2+6x+5=(x+3)^2-9+5=(x+3)^2-4\). Suma/diferencia de cubos: \(a^3\pm b^3=(a\pm b)(a^2\mp ab+b^2)\). *Ejemplo:* \(x^3+8=(x+2)(x^2-2x+4)\). *Práctica:* factoriza \(27x^3-1\). **Respuesta:** \((3x-1)(9x^2+3x+1)\).
- **Fracciones algebraicas.** Se simplifica factorizando numerador y denominador y cancelando factores comunes, nunca sumandos. \(\frac{x^2-9}{x^2+6x+9}=\frac{(x-3)(x+3)}{(x+3)^2}=\frac{x-3}{x+3}\) con \(x\neq-3\). Para sumar se busca común denominador: \(\frac{1}{x}+\frac{1}{y}=\frac{y+x}{xy}\); \(\frac{x}{x+1}-\frac{1}{x+1}=\frac{x-1}{x+1}\). *Práctica:* simplifica \(\frac{x^2-4}{x^2+4x+4}\). **Respuesta:** \(\frac{x-2}{x+2}\), \(x\neq-2\).

**Cierre y evaluación:** simplifica y opera fracciones algebraicas, indicando las restricciones de los denominadores; resuelve un problema de ritmos o promedios que use suma de fracciones. Criterios: factorización correcta, restricciones, operaciones de suma/resta y comprobación.

**Medios sugeridos para ChatGPT**
- Factorizador visual de trinomios con rectángulos algebraicos.
- Pasarela de simplificación de fracciones algebraicas que resalta factores comunes.
- Completación de cuadrados con representación geométrica del cuadrado y el rectángulo.
- Reto: «¿Dónde está el error?» al cancelar sumandos.

**Conexión con el plan:** pensamiento variacional y numérico; normas del manual de convivencia (respeto y responsabilidad en el trabajo); precisión en el lenguaje.

## Período 4 · Geometría — Unidad 4: Conversión de medidas

**Anclas y reutilización:** [Cuerpos, volúmenes y unidades](../../geometria/cuerpos-volumenes-y-unidades.html) (guía inicial), [Perímetros y áreas](../../geometria/perimetros-y-areas.html) (guía inicial).  
**Estándar:** selecciono y uso técnicas e instrumentos para medir longitudes, áreas de superficies, volúmenes y ángulos con niveles de precisión apropiados.  
**Pregunta de entrada:** una receta en inglés pide 2 tazas y una caneca dice «5 galones». ¿Cuánto es eso en litros y cómo evitar confundirse?

**Contenidos de la programación:** conversión de unidades; Sistema Internacional de Unidades; sistema inglés de unidades; relación entre unidades de capacidad y volumen (litros, dm³, etc.); estimación de medidas de volumen.

**Desarrollo**
- **Sistema Internacional (SI).** Unidades base: metro (longitud), kilogramo (masa), segundo (tiempo); derivadas: m², m³, m/s, entre otras. Prefijos: kilo (×1000), centi (×0,01), mili (×0,001). *Ejemplo:* 3,2 km = 3200 m; 2500 mg = 2,5 g. *Práctica:* 4,5 m a cm. **Respuesta:** 450 cm.
- **Longitud y masa del sistema inglés.** 1 pulgada = 2,54 cm; 1 pie = 30,48 cm = 0,3048 m; 1 yarda = 0,9144 m; 1 milla = 1,60934 km. Masa: 1 libra = 453,592 g ≈ 0,454 kg; 1 onza = 28,35 g. *Ejemplo:* una altura de 5 ft 6 in = \(5\times30{,}48+6\times2{,}54=167{,}64\) cm. *Práctica:* 3 millas a km. **Respuesta:** ≈4,83 km.
- **Capacidad y volumen.** 1 L = 1 dm³ = 1000 cm³ = 1000 mL; 1 m³ = 1000 L; 1 galón estadounidense ≈ 3,785 L. *Ejemplo:* un tanque de 250 L = 250 dm³ = 0,25 m³. *Práctica:* 2,5 m³ a L. **Respuesta:** 2500 L.
- **Área, volumen y precisión.** Las conversiones de área elevan el factor al cuadrado y las de volumen al cubo: 1 m² = 10 000 cm²; 1 m³ = 1 000 000 cm³. *Ejemplo:* 2 m² = 20 000 cm². *Práctica:* 1,5 m³ a cm³. **Respuesta:** 1 500 000 cm³.
- **Estimación y error.** Antes de calcular, estima: una botella de 500 mL es un vistazo de orden de magnitud. Al medir con instrumentos escolares, indica la unidad y la precisión (±5%). Un resultado sin unidad no tiene sentido físico.

**Cierre y evaluación:** resuelve un problema con receta y caneca en unidades mixtas; estima y luego convierte tres medidas del salón. Criterios: factor correcto, dimensión (longitud/área/volumen), unidades y estimación razonable.

**Medios sugeridos para ChatGPT**
- Conversor interactivo de unidades con explicación del factor y del exponente.
- Escalera de prefijos del SI y tabla de equivalencias del sistema inglés.
- Comparador visual de 1 L, 1 dm³, 1 m³ y 1 galón.
- Video guion: «Galones, tazas y litros en la cocina y el tanque».

**Conexión con el plan:** pensamiento métrico; uso responsable del agua y cuidado del entorno; normas de convivencia y rigor en la información.
