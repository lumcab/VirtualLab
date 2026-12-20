# Matemáticas y Geometría · Noveno

**Fuente:** `Area Matemáticas/PROGRAMACIÓN GENERAL DE MATEMÁTICAS Y GEOMETRÍA 2026.docx`, grado noveno.  
**Estructura:** cuatro períodos con una unidad de Matemáticas y una de Geometría en cada uno; la Estadística y el análisis de correlación se integran en las unidades de Matemáticas.  
**Uso:** material para las páginas finales con el modelo de `fisica/cinematica.html`. Los datos de ejemplo son hipotéticos.

## Período 1 · Matemáticas — Unidad 1: Números reales y números complejos

**Anclas y reutilización:** [Potencias, raíces y números reales](../../matematicas/potencias-raices-y-numeros-reales.html), [Funciones racionales y restricciones](../../matematicas/funciones-racionales-y-restricciones.html) (guía inicial).  
**Estándar:** resuelvo problemas y simplifico cálculos usando propiedades y relaciones de los números reales y de las relaciones y operaciones entre ellos.  
**Pregunta de entrada:** si la ecuación \(x^2=-9\) no tiene solución entre los reales, ¿qué tipo de número haría falta para resolverla y dónde se ubicaría en el plano?

**Contenidos de la programación:** números reales; números racionales y sus operaciones (suma, resta, multiplicación y división); números irracionales; racionalización; números imaginarios; sistema de números complejos; representación gráfica; norma de un número complejo; operaciones con complejos (suma, resta, multiplicación y división).

**Desarrollo**
- **Reales: racionales e irracionales.** \(\mathbb{Q}\) reúne enteros, fracciones y decimales exactos o periódicos; los irracionales como \(\sqrt{2}\), \(\pi\) o \(e\) tienen decimal no periódico. \(\mathbb{R}=\mathbb{Q}\cup\mathbb{I}\). Entre dos reales siempre hay otro real. *Práctica:* clasifica \(-3/4\), \(\sqrt{5}\) y \(0{,}75\). **Respuesta:** racional, irracional, racional.
- **Racionalización.** Se elimina la raíz del denominador multiplicando por una fracción igual a 1. \(\frac{1}{\sqrt{2}}=\frac{\sqrt{2}}{2}\); \(\frac{2}{\sqrt{3}-1}=\frac{2(\sqrt{3}+1)}{(\sqrt{3}-1)(\sqrt{3}+1)}=\frac{2(\sqrt{3}+1)}{2}=\sqrt{3}+1\). *Práctica:* racionaliza \(\frac{6}{\sqrt{3}}\). **Respuesta:** \(2\sqrt{3}\).
- **Imaginarios y complejos.** \(i=\sqrt{-1}\) con \(i^2=-1\). Un complejo es \(z=a+bi\), con parte real \(a\) y parte imaginaria \(b\); si \(b=0\) es real y si \(a=0\) es imaginario puro. Se representa como el punto \((a,b)\) en el plano complejo; su norma o módulo es \(|z|=\sqrt{a^2+b^2}\). *Ejemplo:* \(|3+4i|=5\); \(|-2i|=2\).
- **Operaciones con complejos.** Suma/resta: se combinan partes reales e imaginarias. Producto: se distribuye y se usa \(i^2=-1\). División: se multiplica numerador y denominador por el conjugado \(a-bi\). *Ejemplo:* \((3+2i)(1-4i)=3-12i+2i-8(-1)=11-10i\). \(\frac{3+2i}{1-i}=\frac{(3+2i)(1+i)}{1^2+1^2}=\frac{1+5i}{2}=0{,}5+2{,}5i\). *Práctica:* \((2+3i)+(-5+i)\). **Respuesta:** \(-3+4i\).

**Cierre y evaluación:** resuelve \(x^2+16=0\) en complejos, computa suma, producto, cociente y módulo de dos complejos y grafica el resultado. Criterios: identifica partes, procedimiento, conjugado y representación.

**Medios sugeridos para ChatGPT**
- Plano complejo interactivo con un punto \(a+bi\) arrastrable que muestra módulo y conjugado.
- Calculadora paso a paso de operaciones con complejos.
- Animación de la multiplicación por \(i\) como giro de 90°.
- Video guion: «Cuando el cuadrado da negativo: números complejos».

**Conexión con el plan:** pensamiento numérico y variacional; cuidado del medio ambiente (modelación de fenómenos con números reales); rigor y comunicación.

## Período 1 · Geometría — Unidad 1: Congruencia y semejanza de triángulos

**Anclas y reutilización:** [Semejanza y Escala](../../geometria/semejanza-y-escala.html), [Congruencia y teorema de Pitágoras](../../geometria/congruencia-y-teorema-de-pitagoras.html) (guía inicial).  
**Estándar:** conjeturo y verifico propiedades de congruencias y semejanzas entre figuras bidimensionales y entre objetos tridimensionales en la solución de problemas.  
**Pregunta de entrada:** ¿cómo se puede estimar la altura de un edificio o el ancho de un río sin cruzar a medirlo directamente?

**Contenidos de la programación:** razón y proporción; razón entre dos segmentos; segmentos proporcionales; semejanza de triángulos; criterios de semejanza.

**Desarrollo**
- **Razón entre segmentos.** Es el cociente de sus longitudes en la misma unidad: si \(AB=6\) cm y \(CD=9\) cm, \(\frac{AB}{CD}=\frac{2}{3}\). Una proporción iguala dos razones: \(\frac{AB}{CD}=\frac{EF}{GH}\). *Práctica:* ¿cuál es la razón 15 cm a 5 dm? **Respuesta:** \(15/50=3/10\).
- **Segmentos proporcionales y teorema de Thales.** Si tres o más paralelas cortan dos transversales, los segmentos determinados son proporcionales. Si en un triángulo una recta paralela a un lado corta los otros dos, \(\frac{AD}{DB}=\frac{AE}{EC}\). *Ejemplo:* AD=3, DB=4, AE=x, EC=6 → \(3/4=x/6\to x=4{,}5\). *Práctica:* AD=2, DB=5, AE=3 → EC. **Respuesta:** 7,5.
- **Semejanza de triángulos.** Si dos triángulos tienen ángulos correspondientes iguales, sus lados homólogos son proporcionales. Criterios: **AA** (dos ángulos), **LAL** (dos lados proporcionales y ángulo comprendido igual) y **LLL** (tres lados proporcionales). *Ejemplo:* lados 3, 4, 5 y 6, 8, 10: \(3/6=4/8=5/10=1/2\), semejantes por LLL con razón \(k=1/2\). *Práctica:* dos triángulos con lados 2, 3, 4 y 5, 7, 9; ¿son semejantes? **Respuesta:** no, \(2/5\ne3/7\).
- **Congruencia y aplicaciones.** Congruentes son semejantes con \(k=1\): LLL, LAL o ALA. En semejantes, la razón de perímetros es \(k\), la de áreas \(k^2\) y la de volúmenes \(k^3\) (para cuerpos). *Ejemplo:* el ancho de un río: un árbol en la orilla opuesta formando un triángulo con dos puntos de la propia orilla y una estaca que reproduzca el triángulo a escala. *Práctica:* si \(k=3\) y el perímetro menor es 10 cm, ¿perímetro mayor? **Respuesta:** 30 cm.

**Cierre y evaluación:** aplica Thales o semejanza para medir un objeto inaccesible del colegio, con esquema, proporción y conclusión. Criterios: criterio justificado, correspondencia de lados, unidades y análisis del error.

**Medios sugeridos para ChatGPT**
- Simulador de Thales con tres paralelas y dos transversales arrastrables.
- Escena «ancho del río» con triángulos semejantes y valores ajustables.
- Comprobador de criterios de semejanza (AA, LAL, LLL) con lados y ángulos.
- Video guion: «Medir sin cruzar el río».

**Conexión con el plan:** pensamiento espacial y métrico; cuidado del entorno y del agua (medición de caudales o márgenes); comunicación asertiva.

## Período 2 · Matemáticas — Unidad 2: Funciones y sistemas de ecuaciones lineales

**Anclas y reutilización:** [Funciones y gráficas](../../matematicas/funciones-y-graficas.html) (guía inicial), [Función lineal y pendiente](../../matematicas/funcion-lineal-y-pendiente.html) (guía inicial), [Sistemas de ecuaciones](../../matematicas/sistemas-de-ecuaciones.html) (guía inicial).  
**Estándar:** resuelvo problemas y simplifico cálculos usando propiedades y relaciones de los números reales y de las relaciones y operaciones entre ellos.  
**Pregunta de entrada:** dos planes de datos móviles cobran distinto fijo y distinto valor por gigabyte. ¿Cómo decidir cuál conviene según el consumo y a partir de cuántos GB son iguales?

**Contenidos de la programación:** concepto de función; función lineal y función afín; pendiente; ecuación punto-pendiente; sistemas de ecuaciones lineales (S.E.L); métodos de solución: gráfico, igualación, sustitución, reducción/eliminación y Cramer (determinantes).

**Desarrollo**
- **Función, lineal y afín.** Una función relaciona cada entrada con una única salida. La función lineal es \(f(x)=mx\) (pasa por el origen); la afín es \(f(x)=mx+b\) (corta el eje y en \(b\)). En ambas la gráfica es una recta y \(m\) es la pendiente. *Ejemplo:* \(f(x)=2x+3\): \(m=2\) y \(b=3\); \(f(0)=3\). *Práctica:* en \(f(x)=-4x+1\), ¿pendiente e intercepto? **Respuesta:** \(m=-4\), \(b=1\).
- **Pendiente y punto-pendiente.** \(m=\frac{y_2-y_1}{x_2-x_1}\) mide la variación de \(y\) por cada unidad de \(x\). La ecuación punto-pendiente es \(y-y_1=m(x-x_1)\). *Ejemplo:* puntos (1,2) y (3,8): \(m=(8-2)/(3-1)=3\); \(y-2=3(x-1)\to y=3x-1\). *Práctica:* recta por (2,5) y (4,9). **Respuesta:** \(m=2\); \(y-5=2(x-2)\), \(y=2x+1\).
- **Sistemas de ecuaciones lineales.** Dos rectas pueden cortarse (una solución), ser paralelas (ninguna) o coincidir (infinitas). Métodos: **sustitución** (despejar una incógnita), **igualación** (despejar la misma), **reducción** (sumar múltiplos para eliminar) y **Cramer** con determinantes. *Ejemplo:* \(2x+y=7\), \(x-y=2\). Sumando: \(3x=9\to x=3\); \(y=1\). Por Cramer: \(\Delta=2(-1)-1(1)=-3\); \(\Delta_x=7(-1)-1(2)=-9\to x=3\); \(\Delta_y=2(2)-7(1)=-3\to y=1\). *Práctica:* \(x+2y=8\), \(3x-y=3\). **Respuesta:** \(x=2,\ y=3\).
- **Aplicación y sistemas de datos.** Con planes \(C_1=10\,000+2\,000g\) y \(C_2=20\,000+1\,000g\): \(10\,000+2\,000g=20\,000+1\,000g\to g=10\) GB; a ese consumo cuestan $30.000. Para \(g>10\) conviene el segundo. Los métodos gráficos muestran la intersección, pero pueden ser imprecisos; conviene comprobar algebraicamente.

**Cierre y evaluación:** modela dos situaciones de tarifas o recorridos con funciones afines, grafícalas, resuelve el sistema por dos métodos y explica la decisión. Criterios: modelo correcto, cálculo de pendiente, verificación y argumentación.

**Medios sugeridos para ChatGPT**
- Graficador de funciones lineales y afines con controles \(m\) y \(b\); muestra pendiente como triángulo.
- Calculadora de SEL con los cinco métodos y explicación del método elegido.
- Comparador de planes con slider de gigabyte y punto de intersección.
- Video guion: «La recta que decide entre dos planes».

**Conexión con el plan:** pensamiento variacional y numérico; uso crítico de la tecnología; cuidado del medio ambiente (consumo responsable de recursos).

## Período 2 · Geometría — Unidad 2: Círculos y circunferencias

**Anclas y reutilización:** [Circunferencia y círculo](../../geometria/circunferencia-y-circulo.html) (guía inicial), [Polígonos](../../geometria/poligonos.html).  
**Estándar:** conjeturo y verifico propiedades de congruencias y semejanzas entre figuras bidimensionales y entre objetos tridimensionales en la solución de problemas.  
**Pregunta de entrada:** una rueda avanza una vuelta completa. ¿Qué relación hay entre la distancia que recorre, su radio y el número \(\pi\)?

**Contenidos de la programación:** circunferencia; propiedades de la circunferencia; círculo; propiedades de los círculos; área y perímetro.

**Desarrollo**
- **Elementos.** La circunferencia es la curva cerrada de puntos que equidistan de un centro; el círculo es la región interior. Radio \(r\), diámetro \(d=2r\), cuerda (segmento entre dos puntos), arco (parte de la circunferencia), recta secante (corta en dos puntos) y tangente (toca en uno). *Práctica:* si \(d=14\) cm, ¿radio? **Respuesta:** 7 cm.
- **Propiedades.** La recta tangente es perpendicular al radio en el punto de contacto. Un ángulo central mide igual que su arco; un ángulo inscrito mide la mitad del arco que abarca. Cuerdas iguales delimitan arcos iguales. *Ejemplo:* un ángulo inscrito que abarca un arco de 80° mide 40°; el central correspondiente mide 80°. *Práctica:* ángulo central de un arco de 150°. **Respuesta:** 150°.
- **Perímetro y área.** \(C=2\pi r=\pi d\); \(A=\pi r^2\). *Ejemplo:* \(r=7\) cm: \(C=14\pi\approx43{,}98\) cm; \(A=49\pi\approx153{,}94\) cm². *Práctica:* \(r=10\) m. **Respuesta:** \(C=20\pi\approx62{,}8\) m; \(A=100\pi\approx314{,}16\) m².
- **Sectores y aplicaciones.** Un sector de ángulo \(\theta\) (en grados) tiene área \(\frac{\theta}{360}\pi r^2\) y arco \(2\pi r\frac{\theta}{360}\). *Ejemplo:* r=6 cm, \(\theta=90°\): área \(=\frac{1}{4}\pi(36)=9\pi\approx28{,}27\) cm². *Práctica:* r=5 m, \(\theta=180°\). **Respuesta:** área \(=12{,}5\pi\approx39{,}27\) m² (semicírculo).
- **Diseño y estimación.** La relación \(\pi=C/d\) permite estimar \(\pi\) midiendo con cinta el contorno y el diámetro de objetos redondos (lata, tapa, caneca). Anota unidades y calcula el cociente; el valor debe acercarse a 3,14.

**Cierre y evaluación:** mide un objeto circular del colegio, calcula \(C\) y \(A\), estima \(\pi\) y diseña un sector de cartulina. Criterios: fórmulas, unidades, medición cuidadosa y comparación con el valor de \(\pi\).

**Medios sugeridos para ChatGPT**
- Círculo interactivo con radio y ángulo central; arco, área y sector en vivo.
- Experimentador virtual «estima \(\pi\)» con objetos de distinto diámetro.
- Animación de ángulo inscrito y central abarcando el mismo arco.
- Video guion: «\(\pi\) no es magia: medir el contorno de una tapa».

**Conexión con el plan:** pensamiento espacial y métrico; reconocimiento del folclor huilense (círculos y diseños en artesanías, instrumentos y arquitectura).

## Período 3 · Matemáticas — Unidad 3: Funciones cuadrática, polinómica, exponencial y logarítmica

**Anclas y reutilización:** [Ecuaciones y funciones cuadráticas](../../matematicas/ecuaciones-y-funciones-cuadraticas.html) (guía inicial), [Funciones exponenciales y logaritmos](../../matematicas/funciones-exponenciales-y-logaritmos.html) (guía inicial), [Correlación e interpretación crítica](../../estadistica/correlacion-e-interpretacion-critica.html) (guía inicial).  
**Estándar:** identifico y utilizo la potenciación, la radicación y la logaritmación para representar situaciones matemáticas y no matemáticas y para resolver problemas.  
**Pregunta de entrada:** el tendido eléctrico de un puente cuelga formando una curva; un cultivo de bacterias se duplica cada hora. ¿Qué modelo matemático describe cada caso?

**Contenidos de la programación:** función cuadrática; función cúbica; función de grado \(n\); función exponencial; función logarítmica; ecuaciones logarítmicas y exponenciales; composición de funciones; regresión exponencial/logarítmica; coeficiente de correlación.

**Desarrollo**
- **Función cuadrática.** \(f(x)=ax^2+bx+c\) (\(a\neq0\)) grafica una parábola. Si \(a>0\) abre hacia arriba; si \(a<0\), hacia abajo. El vértice está en \(x=-\frac{b}{2a}\); los ceros resuelven \(ax^2+bx+c=0\). *Ejemplo:* \(f(x)=x^2-4x+3\): ceros \(x=1\) y \(x=3\); eje \(x=2\); vértice \((2,-1)\). *Práctica:* vértice de \(x^2+6x+5\). **Respuesta:** \((-3,-4)\).
- **Funciones polinómicas de grado \(n\).** \(f(x)=a_nx^n+\cdots+a_1x+a_0\) tiene a lo sumo \(n\) ceros reales; el grado y el signo del coeficiente principal orientan los extremos de la gráfica. \(x^3-4x\) (cúbica) cambia de \(-\\infty\) a \(+\infty\) y corta el eje x en \(x=-2,0,2\). *Práctica:* ¿cuántos ceros reales puede tener como máximo un polinomio de grado 4? **Respuesta:** 4.
- **Exponencial y logarítmica.** \(f(x)=a^x\) (\(a>0,a\neq1\)) crece si \(a>1\) y decrece si \(0<a<1\). El logaritmo \(\log_a x=y\) equivale a \(a^y=x\). *Ejemplo:* \(2^x=16\to2^x=2^4\to x=4\); \(\log_3 81=4\); \(\log(x-1)=2\to x-1=10^2\to x=101\) (verificar dominio \(x>1\)). *Práctica:* resolver \(3^x=27\). **Respuesta:** \(x=3\).
- **Composición y modelos.** \((f\circ g)(x)=f(g(x))\): primero actúa \(g\), luego \(f\). Si \(f(x)=2x+1\) y \(g(x)=x^2\), \((f\circ g)(x)=2x^2+1\). La regresión permite ajustar una curva a datos experimentales; el coeficiente de correlación \(r\) (entre −1 y 1) indica dirección y fuerza de una relación lineal, no causalidad. *Ejemplo hipotético:* \(r=0{,}92\) indica correlación lineal positiva fuerte; \(r=-0{,}10\), casi nula.

**Cierre y evaluación:** modela un lanzamiento parabólico y un crecimiento exponencial sencillo, resuelve una ecuación exponencial y logarítmica e interpreta un \(r\) dado en un contexto. Criterios: modelo, dominio, verificación y lectura crítica.

**Medios sugeridos para ChatGPT**
- Graficador de \(ax^2+bx+c\), \(a^x\) y \(\log_a x\) con sliders de parámetros.
- Resolvedor visual de ecuaciones exponenciales y logarítmicas paso a paso.
- Diagrama de composición de funciones como dos máquinas en serie.
- Dispersión con recta de regresión y \(r\) calculado, con mensaje «correlación no implica causalidad».
- Video guion: «Del puente colgante al cultivo: modelos que crecen y se curvan».

**Conexión con el plan:** pensamiento variacional y aleatorio; movilidad segura y rutas de evacuación (trayectorias y señalización); uso responsable de pantallas.

## Período 3 · Geometría — Unidad 3: Sólidos y cuerpos redondos

**Anclas y reutilización:** [Cuerpos, volúmenes y unidades](../../geometria/cuerpos-volumenes-y-unidades.html) (guía inicial), [Circunferencia y círculo](../../geometria/circunferencia-y-circulo.html) (guía inicial).  
**Estándar:** selecciono y uso técnicas e instrumentos para medir longitudes, áreas de superficies, volúmenes y ángulos con niveles de precisión apropiados.  
**Pregunta de entrada:** un vaso de papel tiene forma de cono y una lata, de cilindro. Si tienen la misma base y la misma altura, ¿por qué el cono necesita tres veces más llenado para igualar a la lata?

**Contenidos de la programación:** sólidos; áreas laterales de sólidos; volumen de sólidos; cuerpos redondos; áreas laterales de cuerpos redondos; volumen de cuerpos redondos.

**Desarrollo**
- **Prismas y pirámides.** En prisma recto: \(V=B\cdot h\) y área lateral \(=P_b\cdot h\). En pirámide: \(V=\frac{B\cdot h}{3}\) y área lateral suma de triángulos. *Ejemplo:* prisma de base triangular (área 12 cm²) y altura 8 cm: \(V=96\) cm³; pirámide con la misma base y altura: \(V=32\) cm³. *Práctica:* pirámide de base cuadrada de 6 cm de lado y altura 9 cm. **Respuesta:** 108 cm³.
- **Cilindro y cono.** Cilindro: \(V=\pi r^2h\), área lateral \(=2\pi rh\). Cono: \(V=\frac{\pi r^2h}{3}\), área lateral \(=\pi r g\) con \(g=\sqrt{r^2+h^2}\). *Ejemplo:* cilindro r=3 cm y h=10 cm: \(V=90\pi\approx282{,}7\) cm³; cono con igual base y altura: \(30\pi\approx94{,}2\) cm³. *Práctica:* cono r=6 cm, h=8 cm. **Respuesta:** \(g=10\) cm, \(V=96\pi\approx301{,}6\) cm³.
- **Esfera.** \(V=\frac{4}{3}\pi r^3\); \(A=4\pi r^2\). *Ejemplo:* r=3 cm: \(V=36\pi\approx113{,}1\) cm³ y \(A=36\pi\approx113{,}1\) cm². *Práctica:* diámetro 10 cm. **Respuesta:** \(r=5\), \(V=\frac{500\pi}{3}\approx523{,}6\) cm³.
- **Relación entre cuerpos y composiciones.** El volumen del cono es la tercera parte del cilindro con igual base y altura; el de la esfera es dos tercios del cilindro que la circunscribe (\(r\) y \(h=2r\)). Un sólido compuesto (cilindro con semiesfera) se calcula sumando o restando volúmenes. *Práctica:* tanque cilíndrico r=1 m, h=2 m con semiesfera arriba. **Respuesta:** \(V=2\pi+\frac{2}{3}\pi=\frac{8}{3}\pi\approx8{,}38\) m³ ≈ 8380 L.
- **Estimación y escala.** Al magnificar una figura \(k\) veces, longitudes ×\(k\), áreas ×\(k^2\), volúmenes ×\(k^3\). *Ejemplo:* una maqueta a escala 1:20 de un tanque tiene \(V_m=0{,}5\) L; el real tiene \(0{,}5\times20^3=4000\) L.

**Cierre y evaluación:** construye o mide un sólido compuesto del entorno (botella, matera, tanque) y calcula superficie y volumen con estimación; explica el efecto de la escala. Criterios: fórmulas, unidades, descomposición del sólido y coherencia de la estimación.

**Medios sugeridos para ChatGPT**
- Laboratorio 3D con prisma, pirámide, cilindro, cono y esfera; sliders y comparación de volúmenes «3 conos = 1 cilindro».
- Constructor de sólidos compuestos por suma/resta de volúmenes.
- Conversor de unidades cúbicas y capacidad.
- Video guion: «Por qué el cono es un tercio del cilindro».

**Conexión con el plan:** pensamiento espacial y métrico; uso responsable del agua y de los recursos; aprecio por el folclor huilense (formas en instrumentos y artesanías).

## Período 4 · Matemáticas — Unidad 4: Sucesiones y series

**Anclas y reutilización:** [Sucesiones y patrones](../../matematicas/sucesiones-y-patrones.html) (guía inicial), [Funciones exponenciales y logaritmos](../../matematicas/funciones-exponenciales-y-logaritmos.html) (guía inicial).  
**Estándar:** describir las características de una función cuadrática, sus elementos y gráfica para aplicarlas en la solución de diferentes situaciones (la unidad desarrolla sucesiones y series según los contenidos oficiales).  
**Pregunta de entrada:** se coloca una ficha de dominó, luego dos, luego cuatro y así sucesivamente. ¿Cuántas fichas habrá en el piso 10 y cuántas en total?

**Contenidos de la programación:** definición de sucesión; sucesiones monótonas (creciente/decreciente); sucesiones acotadas; operaciones con sucesiones; término \(n\)-ésimo; suma de una sucesión; series; clases de series; suma de una serie.

**Desarrollo**
- **Sucesión y término general.** Una sucesión es una función del conjunto de los naturales positivos (o de los enteros no negativos) en los reales: \(a_1,a_2,a_3,\ldots\). El término general \(a_n\) permite calcular cualquier posición. *Ejemplo:* 3, 7, 11, 15, … es aritmética con diferencia \(d=4\): \(a_n=3+(n-1)4=4n-1\); \(a_{10}=39\). *Práctica:* término general de 5, 8, 11, 14, … **Respuesta:** \(a_n=3n+2\).
- **Monotonía y acotamiento.** Creciente si \(a_{n+1}\ge a_n\) para todo \(n\); decreciente si \(a_{n+1}\le a_n\). Está acotada superiormente si existe \(M\) con \(a_n\le M\); inferiormente si existe \(m\) con \(a_n\ge m\). *Ejemplo:* \(a_n=1/n\) es decreciente, con cota inferior 0 y cota superior 1; \(a_n=n\) es creciente y no está acotada superiormente. *Práctica:* ¿\(a_n=2n-5\) es creciente o decreciente? **Respuesta:** creciente (\(d=2>0\)).
- **Sucesión aritmética y su serie.** \(a_n=a_1+(n-1)d\); la suma de los primeros \(n\) términos es \(S_n=\frac{n(a_1+a_n)}{2}\). *Ejemplo:* 3+7+11+… hasta 10 términos: \(S_{10}=\frac{10(3+39)}{2}=210\). *Práctica:* suma de los primeros 20 múltiplos de 3 (3,6,…,60). **Respuesta:** \(20(63)/2=630\).
- **Sucesión geométrica y series.** \(a_n=a_1r^{n-1}\); la suma finita es \(S_n=a_1\frac{1-r^n}{1-r}\) (\(r\neq1\)); si \(|r|<1\), la serie infinita converge a \(S=\frac{a_1}{1-r}\). *Ejemplo:* 2, 6, 18, 54,… tiene \(r=3\), \(a_n=2\cdot3^{n-1}\); la suma de los primeros 4 es \(80\). \(\frac{1}{2}+\frac{1}{4}+\frac{1}{8}+\cdots=\frac{1/2}{1-1/2}=1\). *Práctica:* suma infinita de \(\frac{1}{3}+\frac{1}{9}+\frac{1}{27}+\cdots\). **Respuesta:** \(1/2\).

**Cierre y evaluación:** modela el crecimiento de una población hipotética o de una cadena de mensajes con una sucesión, calcula el término 10 y la suma de los primeros 10; distingue sucesión de serie. Criterios: identifica tipo, fórmula, cálculo y comunicación clara.

**Medios sugeridos para ChatGPT**
- Visualizador de sucesiones: tabla, puntos en el plano y término \(n\) al mover \(n\).
- Simulador de suma acumulada para serie geométrica con \(|r|<1\) que muestra convergencia.
- Reto visual de patrones (fichas, cuadrados, triángulos) para hallar el término general.
- Video guion: «Sumar infinitos que dan un número» (con advertencia de que solo converge si \(|r|<1\)).

**Conexión con el plan:** pensamiento variacional y numérico; uso responsable de la tecnología (cadena de mensajes, tiempo de pantalla) y comunicación.

## Período 4 · Geometría — Unidad 4: Teorema de Pitágoras y razones trigonométricas

**Anclas y reutilización:** [Razones trigonométricas](../../geometria/razones-trigonometricas.html) (guía inicial), [Congruencia y teorema de Pitágoras](../../geometria/congruencia-y-teorema-de-pitagoras.html) (guía inicial), [Radianes y funciones trigonométricas](../../geometria/radianes-y-funciones-trigonometricas.html) (guía inicial).  
**Estándar:** describir las características de una función cuadrática, sus elementos y gráfica para aplicarlas en la solución de diferentes situaciones (la unidad aplica el teorema de Pitágoras y razones trigonométricas según los contenidos oficiales).  
**Pregunta de entrada:** una cuerda sujeta un poste al suelo formando un ángulo de 40° con el piso. Si el poste mide 5 m, ¿cuánto mide la cuerda? ¿Cuántos metros del piso hay hasta la base?

**Contenidos de la programación:** teorema de Pitágoras; razones trigonométricas: seno, coseno, tangente; razones inversas.

**Desarrollo**
- **Teorema de Pitágoras.** En un triángulo rectángulo, \(a^2+b^2=c^2\). Permite hallar un lado con los otros dos. *Ejemplo:* catetos 9 y 12: \(c=\sqrt{81+144}=15\). *Práctica:* hipotenusa 13, cateto 5. **Respuesta:** 12.
- **Razones trigonométricas.** En un triángulo rectángulo respecto a un ángulo agudo \(\theta\): \(\operatorname{sen}\theta=\frac{\text{opuesto}}{\text{hipotenusa}}\), \(\cos\theta=\frac{\text{adyacente}}{\text{hipotenusa}}\), \(\tan\theta=\frac{\text{opuesto}}{\text{adyacente}}\). *Ejemplo:* lados 3 (opuesto), 4 (adyacente), 5 (hipotenusa): \(\operatorname{sen}\theta=3/5=0{,}6\), \(\cos\theta=4/5=0{,}8\), \(\tan\theta=3/4=0{,}75\). *Práctica:* si \(\operatorname{sen}\theta=5/13\), ¿hipotenusa y cateto adyacente? **Respuesta:** hipotenusa 13; adyacente \(\sqrt{169-25}=12\).
- **Razones inversas y ángulos.** \(\csc\theta=1/\operatorname{sen}\theta\), \(\sec\theta=1/\cos\theta\), \(\cot\theta=1/\tan\theta\). Con calculadora en grados se obtiene el ángulo: \(\operatorname{sen}\theta=0{,}5\to\theta=30°\); \(\tan\theta=1\to\theta=45°\). *Práctica:* \(\cos\theta=0{,}5\), ángulo agudo. **Respuesta:** 60°.
- **Resolver un triángulo rectángulo.** Con un lado y un ángulo agudo, o con dos lados, se hallan los demás. *Ejemplo de la entrada:* poste opuesto a 40°, hipotenusa \(c=5/\operatorname{sen}40°\approx7{,}78\) m; distancia \(=5/\tan40°\approx5{,}96\) m. *Práctica:* sombra de 8 m con ángulo de elevación 35°: altura \(=8\tan35°\approx5{,}60\) m. *Nota:* no confundir grados con radianes en la calculadora.

**Cierre y evaluación:** mide la altura de un árbol o edificio con cinta y un clinómetro casero (o ángulo estimado), representa el triángulo, aplica la razón trigonométrica adecuada y compara con semejanza. Criterios: identifica opuesto/adyacente/hipotenusa, razón correcta, unidades y análisis del error.

**Medios sugeridos para ChatGPT**
- Triángulo rectángulo interactivo con ángulo y lados; razones sen, cos, tan en vivo y comprobación de Pitágoras.
- Clinómetro virtual: deslizar ángulo y distancia para calcular altura.
- Círculo unitario básico para ver 30°, 45° y 60°.
- Video guion: «Cómo medir la altura de un árbol con un tubo de papel y trigonometría».

**Conexión con el plan:** pensamiento espacial y métrico; uso responsable de pantallas (pausas activas y tiempo de exposición) y movilidad segura.
