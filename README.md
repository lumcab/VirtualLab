<div align="center">

# VirtualLab 4.0

**Laboratorio Virtual de Ciencias y Matemáticas**

![Estado](https://img.shields.io/badge/Estado-Activo-22c55e?style=for-the-badge) ![Arquitectura](https://img.shields.io/badge/Arquitectura-HTML%20%2B%20CSS%20%2B%20JS-7c3aed?style=for-the-badge) ![Licencia](https://img.shields.io/badge/Licencia-MIT-f59e0b?style=for-the-badge) ![Año](https://img.shields.io/badge/A%C3%B1o-2026-0ea5e9?style=for-the-badge)

Recursos interactivos para apoyar el aprendizaje de **Matemáticas**, **Geometría**, **Estadística**, **Física**, **Biología** y **Química** de sexto a undécimo.

[**Abrir VirtualLab 4.0**](https://virtuallab.lumcab.workers.dev/) · [Ruta de Noveno](noveno/index.html) · [Explorar las materias](#materias-disponibles) · [Ver la arquitectura](#estructura-del-proyecto)

[Cuadernillos de Noveno](noveno/index.html) · [Física de Décimo](fisica/index.html#decimo) · [Física de Undécimo](fisica/index.html#undecimo)

</div>

---

## Descripción

**VirtualLab** es un sitio educativo estático creado por **Luis Miguel Cabrera** para organizar contenidos por área, materia, grado y tema, con una experiencia visual moderna y ligera. La versión local incluye **148 páginas verificadas**, **86 temas en el catálogo** y **35 guías de aplicaciones**.

El proyecto está pensado para:

- presentar teoría de forma clara
- incluir simuladores y herramientas visuales
- acompañar los temas con ejercicios, cuestionarios o proyectos
- funcionar bien en computadores y celulares
- poder editarse fácilmente archivo por archivo

---

## Materias Disponibles

### Matemáticas

- [Matemáticas](matematicas/index.html) · Sistemas de numeración, números y operaciones, proporcionalidad y álgebra.
- [Geometría](geometria/index.html) · Construcciones, ángulos, polígonos y transformaciones.
- [Estadística](estadistica/index.html) · Lectura de datos, tablas, gráficos y probabilidad.

### Ciencias Naturales y Educación Ambiental

- [Física](fisica/index.html) · De observar y medir a estudiar el movimiento, la energía, las ondas y los campos. Las lecciones de décimo y undécimo reúnen **139 ejercicios propuestos** con pistas y soluciones.
- [Biología](biologia/index.html) · Rutas por grado con lecciones y laboratorios interactivos.
- [Química](quimica/index.html) · Rutas por grado con lecciones y laboratorios sobre la materia y sus cambios.
- [Aplicaciones de las ciencias](ciencias/aplicaciones/index.html) · Experimentos, proyectos escolares y orientación para el informe.

---

## Qué Incluye Cada Tema

Según la lección, encontrarás:

- cabecera y contexto del tema
- teoría esencial y ejemplos resueltos
- interacción, simulador o video de apoyo
- aplicación pedagógica o lectura guiada
- cuestionario corto o ejercicios propuestos
- navegación entre temas

---

## Interacciones Destacadas

- [Generador de tono y osciloscopio](fisica/ondas-y-sonido.html#osciloscopio) · Ajusta la frecuencia y la amplitud, compara tonos graves y agudos y pasa al simulador Doppler.
- [Péndulo simple](fisica/movimiento-armonico-simple.html#pendulo) · Cambia la longitud y observa el período en una gráfica de posición sincronizada con el movimiento.
- [Comparador de movimiento](fisica/cinematica.html#sec-sim) · Explora MRU, MRUV y caída libre.
- [Suma gráfica de vectores](fisica/magnitudes-unidades-y-vectores.html) · Compara el dibujo con el cálculo por componentes.
- [Ondas sísmicas](fisica/sismica-y-ondas-sismicas.html#sec-sim) · Compara la llegada de las ondas P y S.
- [Sistemas de numeración](matematicas/sistemas-de-numeracion.html) · Convierte entre los sistemas decimal, romano y binario.

El osciloscopio y el péndulo funcionan también al abrir las lecciones localmente.

---

## Tecnologías

El proyecto usa una base simple y fácil de mantener:

- **HTML5 y CSS3** para la estructura, los estilos, los temas y el diseño adaptable.
- **JavaScript vanilla** para la búsqueda, la navegación, los cuestionarios y los simuladores.
- **SVG y Canvas 2D** para ilustraciones, gráficas y animaciones.
- **Web Audio API** para generar los tonos del osciloscopio.
- **JSON y Python 3** para organizar los datos y generar páginas estáticas.
- **Node.js** para ejecutar las pruebas y comprobar la sintaxis de JavaScript.

Para usar el sitio basta con un navegador. YouTube y PhET requieren conexión.

---

## Estructura del Proyecto

```text
VirtualLab/
├── index.html                 Portada principal
├── areas/matematicas/         Entrada al área de Matemáticas
├── ciencias/                  Entrada y proyectos del área de Ciencias
├── matematicas/               Lecciones de Matemáticas
├── geometria/                 Lecciones de Geometría
├── estadistica/               Lecciones de Estadística
├── fisica/                    Lecciones de Física
├── biologia/                  Lecciones de Biología
├── quimica/                   Lecciones de Química
├── assets/                    Ilustraciones, iconos y recursos visuales
├── css/                       Estilos, temas y componentes
├── js/                        Navegación y simuladores
├── datos/                     Catálogo, rutas y actividades en JSON
├── scripts/
│   ├── plantillas/            Plantillas HTML
│   ├── construir.py          Generador de páginas
│   └── verificar.py          Verificador de enlaces, datos y JavaScript
└── tests/                     Pruebas de Física
```

El código fuente se mantiene en [GitHub](https://github.com/lumcab/VirtualLab). El sitio se sirve desde [Cloudflare Workers](https://virtuallab.lumcab.workers.dev/).

---

## Navegación y Configuración

- [Catálogo de temas](datos/catalogo.json) · Áreas, contenidos y rutas de las lecciones.
- [Rutas por grado](datos/rutas-por-grado.json) · Orden de las lecciones para cada nivel.
- [Ejercicios propuestos de Física](datos/fisica-practica.json) · Enunciados, pistas, soluciones y procedencia.
- [Generador de páginas](scripts/construir.py) · Portada, índices y lecciones que se reconstruyen desde los datos y las plantillas.

---

## Diseño Actual

El sitio conserva una identidad visual por materia y una navegación común. Cuenta con:

- modo claro y oscuro
- tarjetas y portadas con paletas por tema
- ilustraciones científicas y diagramas con ejes, escalas y unidades
- controles que se pueden usar en computador o celular

---

## Uso Local

Abre `index.html` en el navegador o sirve la carpeta con Python:

```bash
python3 -m http.server 8765 --bind 127.0.0.1
```

Luego abre [http://127.0.0.1:8765](http://127.0.0.1:8765).

Para regenerar las páginas y ejecutar las comprobaciones:

```bash
python3 -B scripts/construir.py
python3 -B scripts/verificar.py
node tests/fisica.cjs
```

---

## Convenciones del Proyecto

- Cuidar la jerarquía visual y el orden de las páginas y los documentos existentes al actualizarlos.
- Mantener las rutas del catálogo y verificar los enlaces después de editar.
- Reutilizar los estilos, controles y simuladores compartidos.
- Para trabajar sobre las lecciones existentes, usar los generadores habituales. Reservar `scripts/migrar_recursos.py` para importaciones desde VirtualLab 3.0.

Consulta el [mapa temático](ESTRUCTURA.md), la [guía de continuidad](CONTINUIDAD.md) y el [registro de verificación](VERIFICACION.md).

---

## Autor

**Luis Miguel Cabrera**  
Proyecto educativo 2026

---

## Licencia

Este proyecto se distribuye bajo la licencia [MIT](LICENSE.txt).
