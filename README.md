# ED U3 · Caso Práctico 4 · Árbol Binario de Participantes

**Repositorio:** https://github.com/HVT-IAN/253685_253451_U3_CP

Programa en Java con interfaz Swing para registrar participantes de un concurso
utilizando un **árbol binario de búsqueda (BST)** cuya clave es la matrícula.

## Integrantes

- Ian Oscani Díaz Vázquez — 253685
- Jahaziel Valencia — 253451

## Caso práctico

El registro incluye matrícula, categoría y edad. Las matrículas no se repiten y
las categorías son Principiante, Intermedio y Avanzado. El organizador debe poder:

1. Agregar participantes, organizándolos por matrícula.
2. Visualizar matrícula y categoría de todos los participantes.
3. Consultar el promedio de edades y la cantidad de participantes por categoría.

## Solución

Se implementó un árbol binario de búsqueda artesanal:

- `Participante` modela la entidad y compara por matrícula.
- `NodoArbol` contiene el dato y los enlaces izquierdo/derecho.
- `ArbolBinario` implementa inserción, búsqueda, recorrido inorden, altura,
  promedio de edades y conteo por categoría.
- `GestorParticipantes` modela el proceso y controla los duplicados.
- `VentanaParticipantes` es la interfaz Swing.
- `Main` inicia la aplicación.

La tabla se llena con el recorrido inorden, por lo que los participantes
aparecen ordenados por matrícula. La inserción y la búsqueda son O(h); el
recorrido, el promedio y el conteo son O(n).

## Requisitos

- JDK 17 o superior (probado con JDK 26).
- Para regenerar el informe y las imágenes: Python 3.10+ con `python-docx`,
  `Pillow`, `Pygments`, `requests` y `pymupdf`.

## Compilación y ejecución

Desde la raíz del proyecto:

```bat
javac -encoding UTF-8 -d out src/*.java test/*.java
java -cp out Main
```

La aplicación abre una ventana con el formulario de alta, la tabla de
participantes y las tarjetas de estadísticas.

## Pruebas automatizadas

```bat
java -cp out PruebasArbol
```

El programa ejecuta 40 verificaciones sobre el árbol, incluyendo inserción
desordenada, recorrido inorden, búsqueda, duplicados, promedio, conteos, árbol
vacío, altura, validaciones e inserción aleatoria de 200 matrículas.

## Capturas de la interfaz

La clase `CapturaGUI` genera las imágenes usadas en el informe:

```bat
java -Dsun.java2d.uiScale=1 -cp out CapturaGUI
```

Requiere una sesión gráfica. Las imágenes se guardan en `assets/`.

## Estructura

```text
ED_U3_CP4_ArbolBinario/
├─ src/                 Clases de la aplicación
├─ test/                Pruebas y utilidad de captura
├─ assets/              Diagramas, código y capturas (imágenes no versionadas)
├─ docs/                Informe en DOCX y PDF
├─ tools/               Scripts de generación de imágenes y del informe
├─ README.md
└─ .gitignore
```

## Informe

- `docs/ED_U3_DocumentacionTecnica_Resuelta.docx`
- `docs/ED_U3_DocumentacionTecnica_Resuelta.pdf`

## Datos de demostración

| Matrícula | Categoría   | Edad |
|-----------|-------------|------|
| 253685    | Avanzado    | 22   |
| 253612    | Principiante| 18   |
| 253740    | Intermedio  | 21   |
| 253598    | Avanzado    | 20   |
| 253701    | Principiante| 19   |
| 253655    | Intermedio  | 23   |
| 253720    | Principiante| 17   |
| 253633    | Avanzado    | 24   |

Promedio esperado: 20.50 años. Conteo: 3 principiantes, 2 intermedios y
3 avanzados.
