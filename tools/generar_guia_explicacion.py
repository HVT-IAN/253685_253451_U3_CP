"""Genera la guía de explicación del código (DOCX) para la presentación."""
from __future__ import annotations

from pathlib import Path

import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

BASE = Path(__file__).resolve().parent.parent
ASSETS = BASE / "assets"
DOCS = BASE / "docs"
SALIDA = DOCS / "Guia_Explicacion_Codigo.docx"

AZUL = RGBColor(0x1F, 0x38, 0x64)
AZUL_HEX = "1F3864"
AZUL_CLARO = "DCE7F5"
GRIS = RGBColor(0x59, 0x59, 0x59)
GRIS_HEX = "595959"
VERDE = RGBColor(0x19, 0x87, 0x54)
ROJO = RGBColor(0xBE, 0x2D, 0x2D)
NEGRO = RGBColor(0x21, 0x25, 0x29)

FUENTE = "Arial"
MONO = "Consolas"


# --------------------------------------------------------------------------
# Utilidades de formato
# --------------------------------------------------------------------------
def configurar_documento(documento) -> None:
    seccion = documento.sections[0]
    seccion.page_width = Cm(21.0)
    seccion.page_height = Cm(29.7)
    seccion.top_margin = Cm(2.1)
    seccion.bottom_margin = Cm(2.0)
    seccion.left_margin = Cm(2.2)
    seccion.right_margin = Cm(2.2)

    estilo = documento.styles["Normal"]
    estilo.font.name = FUENTE
    estilo.font.size = Pt(10.5)
    estilo.font.color.rgb = NEGRO
    formato = estilo.paragraph_format
    formato.space_after = Pt(6)
    formato.line_spacing = 1.15


def agregar_pie(documento) -> None:
    pie = documento.sections[0].footer
    p = pie.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Guía de explicación del código  ·  Caso Práctico 4  ·  página ")
    run.font.name = FUENTE
    run.font.size = Pt(8)
    run.font.color.rgb = GRIS

    campo = OxmlElement("w:fldSimple")
    campo.set(qn("w:instr"), "PAGE")
    r = OxmlElement("w:r")
    r_pr = OxmlElement("w:rPr")
    fuentes = OxmlElement("w:rFonts")
    fuentes.set(qn("w:ascii"), FUENTE)
    fuentes.set(qn("w:hAnsi"), FUENTE)
    r_pr.append(fuentes)
    chico = OxmlElement("w:sz")
    chico.set(qn("w:val"), "16")
    r_pr.append(chico)
    r.append(r_pr)
    texto = OxmlElement("w:t")
    texto.text = "1"
    r.append(texto)
    campo.append(r)
    p._p.append(campo)


def titulo(documento, texto: str, nivel: int = 1):
    tamanios = {1: 15, 2: 12.5, 3: 11}
    p = documento.add_paragraph()
    p.paragraph_format.space_before = Pt(0 if nivel == 1 else 12)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(texto)
    run.font.name = FUENTE
    run.font.size = Pt(tamanios[nivel])
    run.bold = True
    run.font.color.rgb = AZUL if nivel < 3 else NEGRO
    return p


def parrafo(documento, texto: str, *, size: float = 10.5, bold: bool = False,
            italic: bool = False, color: RGBColor | None = None,
            align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before: float = 0,
            space_after: float = 6, keep_with_next: bool = False):
    p = documento.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.keep_with_next = keep_with_next
    run = p.add_run(texto)
    run.font.name = FUENTE
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color is not None:
        run.font.color.rgb = color
    return p


def vineta(documento, texto: str, *, size: float = 10.5, negrita_hasta=None):
    """Viñeta con la parte inicial opcional en negritas."""
    p = documento.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.left_indent = Cm(0.7)
    p.paragraph_format.line_spacing = 1.12
    if negrita_hasta:
        fuerte = p.add_run(negrita_hasta)
        fuerte.font.name = FUENTE
        fuerte.font.size = Pt(size)
        fuerte.bold = True
        resto = p.add_run(texto)
        resto.font.name = FUENTE
        resto.font.size = Pt(size)
    else:
        run = p.add_run(texto)
        run.font.name = FUENTE
        run.font.size = Pt(size)
    return p


def numerada(documento, numero: int, texto: str, *, size: float = 10.5):
    p = documento.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.9)
    p.paragraph_format.first_line_indent = Cm(-0.9)
    p.paragraph_format.space_after = Pt(3)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    run = p.add_run(f"{numero}.  ")
    run.font.name = FUENTE
    run.font.size = Pt(size)
    run.bold = True
    run.font.color.rgb = AZUL
    cuerpo = p.add_run(texto)
    cuerpo.font.name = FUENTE
    cuerpo.font.size = Pt(size)
    return p


def sombrear(elemento, color_hex: str) -> None:
    padre = elemento.get_or_add_tcPr() if elemento.tag.endswith("tc") else elemento
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color_hex)
    padre.append(shd)


def bordes_tabla(tabla, color: str = "C9D2DC", tamano: str = "4") -> None:
    tbl_pr = tabla._tbl.tblPr
    bordes = OxmlElement("w:tblBorders")
    for lado in ("top", "left", "bottom", "right", "insideH", "insideV"):
        borde = OxmlElement(f"w:{lado}")
        borde.set(qn("w:val"), "single")
        borde.set(qn("w:sz"), tamano)
        borde.set(qn("w:space"), "0")
        borde.set(qn("w:color"), color)
        bordes.append(borde)
    tbl_pr.append(bordes)


def separador(documento, puntos: float = 8) -> None:
    """Párrafo vacío de altura mínima para separar tablas y recuadros."""
    p = documento.add_paragraph()
    formato = p.paragraph_format
    formato.space_before = Pt(0)
    formato.space_after = Pt(puntos)
    formato.line_spacing = Pt(1)


def tabla(documento, encabezados, filas, anchos, *, size: float = 9,
          header_bg: str = AZUL_HEX, primera_columna_bold: bool = False,
          mantener_junto: bool = True):
    t = documento.add_table(rows=1, cols=len(encabezados))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    bordes_tabla(t)

    fila = t.rows[0]
    fila._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
    for indice, texto in enumerate(encabezados):
        celda = fila.cells[indice]
        celda.width = Cm(anchos[indice])
        sombrear(celda._tc, header_bg)
        p = celda.paragraphs[0]
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.space_before = Pt(2)
        run = p.add_run(texto)
        run.font.name = FUENTE
        run.font.size = Pt(size)
        run.bold = True
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for datos in filas:
        fila = t.add_row()
        fila._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        for indice, texto in enumerate(datos):
            celda = fila.cells[indice]
            celda.width = Cm(anchos[indice])
            p = celda.paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.space_before = Pt(2)
            run = p.add_run(texto)
            run.font.name = FUENTE
            run.font.size = Pt(size)
            run.bold = primera_columna_bold and indice == 0

    if mantener_junto:
        for fila in t.rows[:-1]:
            for celda in fila.cells:
                for p in celda.paragraphs:
                    p.paragraph_format.keep_with_next = True

    separador(documento, 8)
    return t


def bloque_codigo(documento, lineas, *, size: float = 8.2, etiqueta: str = "Java"):
    """Recuadro gris con código monoespaciado."""
    t = documento.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    bordes_tabla(t, color="D5DCE4", tamano="6")

    celda = t.rows[0].cells[0]
    celda.width = Cm(16.4)
    sombrear(celda._tc, "F5F7F9")
    t.rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))

    p = celda.paragraphs[0]
    p.paragraph_format.space_before = Pt(5)
    p.paragraph_format.space_after = Pt(4)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    marca = p.add_run(f"{etiqueta}\n")
    marca.font.name = FUENTE
    marca.font.size = Pt(6.5)
    marca.bold = True
    marca.font.color.rgb = RGBColor(0x8A, 0x94, 0xA6)

    codigo = p.add_run("\n".join(lineas))
    codigo.font.name = MONO
    codigo.font.size = Pt(size)
    codigo.font.color.rgb = RGBColor(0x1B, 0x1F, 0x24)

    separador(documento, 8)
    return t


def caja(documento, etiqueta: str, texto: str, *, color_hex: str = "1F3864",
         fondo: str = "EEF3FA"):
    """Nota destacada con barra de color a la izquierda."""
    from docx.shared import Cm as _Cm

    t = documento.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    celda = t.rows[0].cells[0]
    celda.width = _Cm(16.4)
    sombrear(celda._tc, fondo)

    tc_pr = celda._tc.get_or_add_tcPr()
    bordes = OxmlElement("w:tcBorders")
    izquierdo = OxmlElement("w:left")
    izquierdo.set(qn("w:val"), "single")
    izquierdo.set(qn("w:sz"), "24")
    izquierdo.set(qn("w:space"), "0")
    izquierdo.set(qn("w:color"), color_hex)
    bordes.append(izquierdo)
    for lado in ("top", "bottom", "right"):
        borde = OxmlElement(f"w:{lado}")
        borde.set(qn("w:val"), "nil")
        bordes.append(borde)
    tc_pr.append(bordes)

    p = celda.paragraphs[0]
    p.paragraph_format.space_before = Pt(5)
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.left_indent = _Cm(0.2)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    run = p.add_run(f"{etiqueta}  ")
    run.font.name = FUENTE
    run.font.size = Pt(9.5)
    run.bold = True
    run.font.color.rgb = RGBColor.from_string(color_hex)
    cuerpo = p.add_run(texto)
    cuerpo.font.name = FUENTE
    cuerpo.font.size = Pt(9.5)

    separador(documento, 8)
    return t


def imagen(documento, ruta: Path, ancho_cm: float, descripcion: str) -> None:
    p = documento.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(4)
    p.add_run().add_picture(str(ruta), width=Cm(ancho_cm))

    pie = documento.add_paragraph()
    pie.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pie.paragraph_format.space_after = Pt(10)
    run = pie.add_run(descripcion)
    run.font.name = FUENTE
    run.font.size = Pt(8.5)
    run.italic = True
    run.font.color.rgb = GRIS


def salto_pagina(documento) -> None:
    documento.add_page_break()


# --------------------------------------------------------------------------
# Dibujo del árbol con los datos de demostración
# --------------------------------------------------------------------------
def dibujar_arbol() -> Path:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    raiz = {
        "clave": "253685",
        "izq": {
            "clave": "253612",
            "izq": {"clave": "253598", "izq": None, "der": None},
            "der": {
                "clave": "253655",
                "izq": {"clave": "253633", "izq": None, "der": None},
                "der": None,
            },
        },
        "der": {
            "clave": "253740",
            "izq": {
                "clave": "253701",
                "izq": None,
                "der": {"clave": "253720", "izq": None, "der": None},
            },
            "der": None,
        },
    }

    posiciones = {}
    contador = 0

    def ubicar(nodo, profundidad):
        nonlocal contador
        if nodo is None:
            return
        ubicar(nodo["izq"], profundidad + 1)
        posiciones[nodo["clave"]] = (contador, -profundidad)
        contador += 1
        ubicar(nodo["der"], profundidad + 1)

    ubicar(raiz, 0)
    ancho = contador

    fig, eje = plt.subplots(figsize=(8.6, 4.2), dpi=220)
    eje.axis("off")

    def dibujar(nodo):
        if nodo is None:
            return
        x, y = posiciones[nodo["clave"]]
        for hijo in (nodo["izq"], nodo["der"]):
            if hijo is None:
                continue
            hx, hy = posiciones[hijo["clave"]]
            eje.plot([x, hx], [y, hy], color="#9AA7B4", linewidth=1.4, zorder=1)
        eje.scatter([x], [y], s=1250, color="#1F3864", zorder=2,
                    edgecolors="white", linewidths=2)
        eje.text(x, y, nodo["clave"], color="white", fontsize=8.4,
                 ha="center", va="center", zorder=3, family="DejaVu Sans")
        dibujar(nodo["izq"])
        dibujar(nodo["der"])

    dibujar(raiz)

    minimo = min(p[1] for p in posiciones.values())
    maximo = max(p[1] for p in posiciones.values())
    eje.set_xlim(-0.9, ancho - 0.1)
    eje.set_ylim(minimo - 0.9, maximo + 0.75)
    fig.tight_layout(pad=0.4)

    salida = ASSETS / "arbol_demo_explicacion.png"
    fig.savefig(salida, facecolor="white")
    plt.close(fig)
    return salida


# --------------------------------------------------------------------------
# Secciones del documento
# --------------------------------------------------------------------------
def portada(documento) -> None:
    documento.add_paragraph().paragraph_format.space_after = Pt(40)

    p = documento.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("GUÍA DE EXPLICACIÓN DEL CÓDIGO")
    run.font.name = FUENTE
    run.font.size = Pt(11)
    run.bold = True
    run.font.color.rgb = RGBColor(0x6B, 0x7A, 0x8C)
    p.paragraph_format.space_after = Pt(2)

    p = documento.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Caso Práctico 4")
    run.font.name = FUENTE
    run.font.size = Pt(32)
    run.bold = True
    run.font.color.rgb = AZUL
    p.paragraph_format.space_after = Pt(2)

    p = documento.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Árbol binario de participantes en Java")
    run.font.name = FUENTE
    run.font.size = Pt(16)
    run.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
    p.paragraph_format.space_after = Pt(18)

    t = documento.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    celda = t.rows[0].cells[0]
    celda.width = Cm(12.5)
    sombrear(celda._tc, "F2F5F9")
    p = celda.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run("Material de apoyo para la presentación\n")
    run.font.name = FUENTE
    run.font.size = Pt(10.5)
    run.font.color.rgb = GRIS
    run2 = p.add_run("Qué explicar, en qué orden y qué responder")
    run2.font.name = FUENTE
    run2.font.size = Pt(12.5)
    run2.bold = True
    run2.font.color.rgb = AZUL
    p2 = celda.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(12)
    run3 = p2.add_run("Duración estimada: 5 a 6 minutos")
    run3.font.name = FUENTE
    run3.font.size = Pt(9.5)
    run3.italic = True
    run3.font.color.rgb = GRIS

    documento.add_paragraph().paragraph_format.space_after = Pt(150)

    datos = [
        ("Integrantes", "Ian Oscani Díaz Vázquez — 253685\nJahaziel Valencia — 253451"),
        ("Asignatura", "Estructuras de Datos"),
        ("Unidad", "Estructuras de datos avanzadas — Unidad 3"),
        ("Entrega", "30 de noviembre de 2026"),
        ("Repositorio", "github.com/HVT-IAN/253685_253451_U3_CP"),
    ]
    for etiqueta, valor in datos:
        p = documento.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(2)
        run = p.add_run(f"{etiqueta}:  ")
        run.font.name = FUENTE
        run.font.size = Pt(9.5)
        run.bold = True
        run.font.color.rgb = GRIS
        run2 = p.add_run(valor)
        run2.font.name = FUENTE
        run2.font.size = Pt(9.5)
        run2.font.color.rgb = NEGRO


def seccion_idea(documento) -> None:
    titulo(documento, "1. La idea en un minuto")
    parrafo(documento,
            "El programa registra a los participantes de un concurso. De cada uno "
            "se guardan tres datos: matrícula, categoría (Principiante, Intermedio "
            "o Avanzado) y edad. La matrícula es única, así que sirve como "
            "identificador de cada participante.")
    parrafo(documento,
            "En lugar de guardar a los participantes en una lista o en un arreglo, "
            "se guardan en un árbol binario de búsqueda (BST, por sus siglas en "
            "inglés). La clave del árbol es la matrícula: todo el que tiene una "
            "matrícula menor se coloca a la izquierda y todo el que tiene una "
            "mayor, a la derecha. Con esa regla se consiguen dos cosas: buscar es "
            "rápido (se descarta la mitad del árbol en cada comparación) y, al "
            "recorrer el árbol en orden izquierdo-raíz-derecho, los participantes "
            "salen ya ordenados por matrícula, sin necesidad de ordenarlos después.")
    parrafo(documento,
            "La ventana hecha en Swing solo captura los datos y los muestra: toda "
            "la lógica del árbol vive en las clases ArbolBinario y "
            "GestorParticipantes. Esa separación es la que permite probar el árbol "
            "sin abrir la ventana.")

    caja(documento, "Frase para abrir:",
         "«Resolvimos el registro con un árbol binario de búsqueda porque la "
         "matrícula es única y ordenable: con ella el árbol mantiene el orden "
         "solo y las búsquedas son logarítmicas en el mejor caso.»")


def seccion_arquitectura(documento, diagrama: Path) -> None:
    titulo(documento, "2. Quién hace qué")
    parrafo(documento,
            "El proyecto tiene siete clases. Cada una tiene una sola "
            "responsabilidad, y esa es la primera pregunta que suele hacer la "
            "profesora: por qué no está todo en una sola clase.")

    tabla(documento,
          ["Clase", "Responsabilidad", "Papel en el diseño"],
          [
              ("Categoria", "Enumeración con las tres categorías y su nombre visible.",
               "Evita texto libre: solo existen tres valores válidos."),
              ("Participante", "Entidad con matrícula, categoría y edad; valida los datos al construirse.",
               "Define la clave del árbol mediante compareTo."),
              ("NodoArbol", "Guarda un participante y los enlaces a sus dos hijos.",
               "Es la unidad con la que se arma el árbol."),
              ("ArbolBinario", "Inserta, busca, recorre y calcula estadísticas.",
               "Es la estructura de datos del caso."),
              ("GestorParticipantes", "Agrupa las operaciones que pide el organizador.",
               "Separa la interfaz de la estructura."),
              ("VentanaParticipantes", "Formulario, tabla, tarjetas y mensajes.",
               "Es la capa de presentación."),
              ("Main", "Configura el estilo y abre la ventana.",
               "Es el punto de entrada."),
          ],
          [3.6, 7.4, 5.4], size=8.8, primera_columna_bold=True)

    parrafo(documento,
            "La dirección de las flechas importa: la ventana conoce al gestor, el "
            "gestor conoce al árbol y el árbol conoce a sus nodos. Nunca al revés. "
            "Por eso el árbol no sabe que existe una ventana, y se puede usar desde "
            "las pruebas o desde una consola sin cambiar una línea.")

    if diagrama.exists():
        imagen(documento, diagrama, 12.2,
               "Figura 1. Relación entre las clases del programa.")


def seccion_flujo(documento) -> None:
    titulo(documento, "3. Qué pasa cuando se agrega un participante")
    parrafo(documento,
            "Este es el recorrido completo de un alta. Conviene contarlo una vez "
            "de principio a fin antes de entrar al detalle de cada clase.")

    numerada(documento, 1,
             "La persona escribe la matrícula y la edad, elige la categoría en el "
             "combo y presiona «Agregar participante».")
    numerada(documento, 2,
             "La ventana ejecuta agregarParticipante(). Primero revisa que la "
             "matrícula no esté vacía y que la edad sea un número entero.")
    numerada(documento, 3,
             "Llama a gestor.agregar(matricula, categoria, edad). El gestor crea "
             "el objeto Participante; el constructor vuelve a validar: matrícula "
             "no vacía, categoría no nula y edad entre 1 y 120.")
    numerada(documento, 4,
             "El gestor delega en arbol.insertar(participante). Aquí empieza el "
             "árbol: se compara la matrícula nueva con la del nodo actual.")
    numerada(documento, 5,
             "Si la comparación da cero, la matrícula ya existe: insertar devuelve "
             "false y la ventana muestra «Ya existe un participante con la "
             "matrícula …». El árbol no cambia.")
    numerada(documento, 6,
             "Si es menor, se baja por la izquierda; si es mayor, por la derecha. "
             "Cuando el lado está vacío, ahí se cuelga el nodo nuevo y se "
             "incrementa el contador de elementos.")
    numerada(documento, 7,
             "La ventana llama a actualizarVista(): vacía la tabla, pide los "
             "participantes al árbol, los agrega en el orden que llegan y "
             "recalcula el promedio y los conteos de las tarjetas.")
    numerada(documento, 8,
             "La barra de estado confirma el alta en verde y el formulario se "
             "limpia para el siguiente registro.")

    caja(documento, "Detalle que suma puntos:",
         "la tabla no se ordena con un sort. Se llena con el recorrido inorden del "
         "árbol, que ya devuelve las matrículas de menor a mayor. El orden es una "
         "consecuencia de la estructura, no un paso extra.")


def seccion_clases(documento, arbol_png: Path) -> None:
    titulo(documento, "4. El código, clase por clase")

    titulo(documento, "4.1  Categoria: tres valores y nada más", 2)
    parrafo(documento,
            "Es una enumeración, no una clase normal. Sirve para que la categoría "
            "solo pueda tomar tres valores y para que el combo de la ventana se "
            "llene solo.")
    bloque_codigo(documento, [
        "public enum Categoria {",
        "    PRINCIPIANTE(\"Principiante\"),",
        "    INTERMEDIO(\"Intermedio\"),",
        "    AVANZADO(\"Avanzado\");",
        "",
        "    private final String nombreVisible;",
        "}",
    ])
    parrafo(documento,
            "Cada constante guarda el texto que se muestra en pantalla. Así el "
            "código usa Categoria.AVANZADO y la interfaz muestra «Avanzado» sin "
            "repetir cadenas de texto por todo el programa. El método "
            "desdeOpcion(int) convierte 1, 2 o 3 en la categoría correspondiente y "
            "lanza una excepción si el número no existe.")

    titulo(documento, "4.2  Participante: la entidad y la clave del árbol", 2)
    parrafo(documento,
            "Tiene tres atributos final, es decir, un participante no cambia "
            "después de crearse. El constructor valida antes de asignar: si algo "
            "está mal, lanza IllegalArgumentException y el objeto no llega a "
            "existir. Esa es la primera barrera de validación del sistema.")
    parrafo(documento,
            "Lo más importante de esta clase es compareTo, porque es lo que define "
            "el orden del árbol:", space_after=4)
    bloque_codigo(documento, [
        "@Override",
        "public int compareTo(Participante otro) {",
        "    Objects.requireNonNull(otro, \"El participante a comparar no puede ser nulo.\");",
        "    return this.matricula.compareTo(otro.matricula);",
        "}",
    ])
    parrafo(documento,
            "El árbol nunca compara edades ni categorías: compara matrículas. Por "
            "eso la clase implementa Comparable<Participante> y el árbol puede "
            "trabajar con cualquier objeto que sepa compararse.")
    caja(documento, "Posible pregunta:",
         "«¿Por qué String.compareTo y no == ?» Porque == compara si son el mismo "
         "objeto en memoria, no si el texto es igual. compareTo devuelve negativo, "
         "cero o positivo, que es justo lo que el árbol necesita para decidir si "
         "va a la izquierda, si es duplicado o si va a la derecha.")
    caja(documento, "Matiz que conviene mencionar:",
         "la comparación es lexicográfica. Funciona porque todas las matrículas "
         "tienen el mismo formato de seis dígitos. Si unas tuvieran tres y otras "
         "cuatro, «999» quedaría después de «1000»; en ese caso habría que "
         "comparar como número o rellenar con ceros.", color_hex="B45309",
         fondo="FDF6EC")

    titulo(documento, "4.3  NodoArbol: el eslabón", 2)
    parrafo(documento,
            "Son 36 líneas: un dato y dos referencias. El dato es final porque un "
            "nodo no cambia de participante; los hijos sí se modifican, porque "
            "insertar consiste precisamente en colgar un nodo donde había un "
            "hueco.")
    bloque_codigo(documento, [
        "public class NodoArbol {",
        "    private final Participante dato;",
        "    private NodoArbol izquierdo;",
        "    private NodoArbol derecho;",
        "",
        "    public NodoArbol(Participante dato) {",
        "        this.dato = Objects.requireNonNull(dato, \"El dato del nodo no puede ser nulo.\");",
        "    }",
        "}",
    ])
    parrafo(documento,
            "No tiene lógica de árbol: solo guarda y devuelve. Toda la inteligencia "
            "está en ArbolBinario. Esa división es la que permite que un nodo sea "
            "tan simple.")

    titulo(documento, "4.4  ArbolBinario: el corazón del programa", 2)
    parrafo(documento,
            "Aquí están las seis operaciones del caso. La clase guarda solo dos "
            "cosas: la referencia a la raíz y el contador de elementos. El "
            "contador se mantiene al insertar, así que total() y el denominador "
            "del promedio son inmediatos, sin recorrer el árbol.", space_after=4)

    titulo(documento, "Insertar", 3)
    bloque_codigo(documento, [
        "public boolean insertar(Participante participante) {",
        "    Objects.requireNonNull(participante, \"El participante no puede ser nulo.\");",
        "",
        "    if (raiz == null) {",
        "        raiz = new NodoArbol(participante);",
        "        tamanio++;",
        "        return true;",
        "    }",
        "",
        "    NodoArbol actual = raiz;",
        "    while (true) {",
        "        int comparacion = participante.compareTo(actual.getDato());",
        "        if (comparacion == 0) {",
        "            return false;",
        "        }",
        "        if (comparacion < 0) {",
        "            if (actual.getIzquierdo() == null) {",
        "                actual.setIzquierdo(new NodoArbol(participante));",
        "                tamanio++;",
        "                return true;",
        "            }",
        "            actual = actual.getIzquierdo();",
        "        } else {",
        "            if (actual.getDerecho() == null) {",
        "                actual.setDerecho(new NodoArbol(participante));",
        "                tamanio++;",
        "                return true;",
        "            }",
        "            actual = actual.getDerecho();",
        "        }",
        "    }",
        "}",
    ], size=7.8)
    parrafo(documento,
            "Se resuelve en tres casos: si el árbol está vacío, el nuevo nodo es la "
            "raíz; si la comparación da cero, la matrícula está repetida y se "
            "rechaza; si no, se avanza al hijo izquierdo o derecho hasta encontrar "
            "un hueco. El while es iterativo a propósito: con una lista de miles de "
            "participantes, una versión recursiva podría agotar la pila, y aquí no "
            "hay ese riesgo. Además, el método devuelve boolean, y ese valor es lo "
            "que la ventana usa para saber si debe mostrar el error de duplicado.")

    titulo(documento, "Buscar", 3)
    parrafo(documento,
            "Es el mismo camino, pero sin insertar: en cada paso se descarta un "
            "subárbol completo. Si llega a null, la matrícula no existe y devuelve "
            "null. La ventana no lo usa todavía, pero sí las pruebas, y es lo que "
            "demuestra que la estructura sirve para consultar y no solo para "
            "guardar.")
    bloque_codigo(documento, [
        "public Participante buscar(String matricula) {",
        "    if (matricula == null) {",
        "        return null;",
        "    }",
        "    String clave = matricula.trim();",
        "    NodoArbol actual = raiz;",
        "    while (actual != null) {",
        "        int comparacion = clave.compareTo(actual.getDato().getMatricula());",
        "        if (comparacion == 0) {",
        "            return actual.getDato();",
        "        }",
        "        actual = comparacion < 0 ? actual.getIzquierdo() : actual.getDerecho();",
        "    }",
        "    return null;",
        "}",
    ])

    titulo(documento, "Recorrido inorden", 3)
    bloque_codigo(documento, [
        "private void inOrden(NodoArbol nodo, List<Participante> resultado) {",
        "    if (nodo == null) {",
        "        return;",
        "    }",
        "    inOrden(nodo.getIzquierdo(), resultado);",
        "    resultado.add(nodo.getDato());",
        "    inOrden(nodo.getDerecho(), resultado);",
        "}",
    ])
    parrafo(documento,
            "Tres líneas en el orden correcto: primero todo el subárbol izquierdo, "
            "luego el nodo actual y al final el derecho. Como a la izquierda solo "
            "hay matrículas menores, el resultado sale ascendente. Este método es "
            "el que llena la tabla de la ventana.")

    titulo(documento, "Promedio y conteo por categoría", 3)
    bloque_codigo(documento, [
        "public double promedioEdades() {",
        "    if (tamanio == 0) {",
        "        return 0.0;",
        "    }",
        "    return (double) sumarEdades(raiz) / tamanio;",
        "}",
        "",
        "private int sumarEdades(NodoArbol nodo) {",
        "    if (nodo == null) {",
        "        return 0;",
        "    }",
        "    return nodo.getDato().getEdad()",
        "            + sumarEdades(nodo.getIzquierdo())",
        "            + sumarEdades(nodo.getDerecho());",
        "}",
    ])
    parrafo(documento,
            "El promedio no se guarda: se calcula cuando la ventana lo pide. Si el "
            "árbol está vacío devuelve 0.0 y se evita la división entre cero. El "
            "cast a double es necesario; sin él, la división sería entera y "
            "20.5 se convertiría en 20.")
    parrafo(documento,
            "El conteo usa un EnumMap con las tres categorías inicializadas en "
            "cero, de modo que nunca hay que preguntar si una clave existe antes "
            "de sumar:", space_after=4)
    bloque_codigo(documento, [
        "Map<Categoria, Integer> conteo = new EnumMap<>(Categoria.class);",
        "for (Categoria categoria : Categoria.values()) {",
        "    conteo.put(categoria, 0);",
        "}",
        "contarPorCategoria(raiz, conteo);",
    ])
    caja(documento, "¿Por qué EnumMap?",
         "porque la clave es una enumeración de tres valores. Internamente usa un "
         "arreglo, es más rápido que un HashMap y no permite claves nulas. "
         "Además, al inicializar en cero, una categoría sin participantes aparece "
         "como 0 y no desaparece de las tarjetas.")

    titulo(documento, "Altura", 3)
    parrafo(documento,
            "Cuenta niveles: un árbol vacío mide 0 y cada nivel agrega 1 al máximo "
            "entre el hijo izquierdo y el derecho. No la pide el caso, pero sirve "
            "para explicar el rendimiento: la altura es el peor camino que puede "
            "recorrer una búsqueda. Con los datos de la demostración la altura es "
            "4.")

    titulo(documento, "4.5  GestorParticipantes: la fachada del proceso", 2)
    parrafo(documento,
            "No tiene lógica propia: recibe las peticiones del organizador y las "
            "traduce a operaciones del árbol. Tiene dos versiones de agregar, una "
            "que recibe los datos sueltos y otra que recibe el objeto ya armado; "
            "la segunda la usan las pruebas y la carga de datos de demostración. "
            "El resto de los métodos solo delega.")
    bloque_codigo(documento, [
        "public boolean agregar(String matricula, Categoria categoria, int edad) {",
        "    return arbol.insertar(new Participante(matricula, categoria, edad));",
        "}",
    ])
    parrafo(documento,
            "¿Por qué existe esta clase si el árbol ya hace todo? Porque la ventana "
            "no debe saber cómo se guardan los datos. Si mañana el registro "
            "cambiara de árbol a tabla hash, se modifica el gestor y la ventana "
            "sigue igual. Es el mismo principio de responsabilidad única.")

    titulo(documento, "4.6  VentanaParticipantes: la interfaz", 2)
    parrafo(documento,
            "Es la clase más larga (473 líneas) porque casi todo es configuración "
            "visual: colores, bordes, fuentes y tamaños. La lógica real es corta y "
            "está concentrada en dos métodos.")
    parrafo(documento,
            "La ventana se arma con BorderLayout: el encabezado arriba, el "
            "formulario a la izquierda, la tabla con las tarjetas al centro y la "
            "barra de estado abajo. La tabla usa un DefaultTableModel que no "
            "permite editar celdas: los datos solo entran por el formulario, así "
            "que la vista no puede desincronizarse del árbol.")
    parrafo(documento,
            "El método agregarParticipante() valida en este orden: matrícula vacía, "
            "edad numérica, edad en rango y, al final, duplicado. El duplicado no "
            "se revisa antes porque es el árbol quien lo detecta al insertar:",
         space_after=4)
    bloque_codigo(documento, [
        "Categoria categoria = (Categoria) comboCategoria.getSelectedItem();",
        "try {",
        "    if (!gestor.agregar(matricula, categoria, edad)) {",
        "        mostrarError(\"Ya existe un participante con la matrícula \" + matricula + \".\");",
        "        campoMatricula.requestFocusInWindow();",
        "        campoMatricula.selectAll();",
        "        return;",
        "    }",
        "    actualizarVista();",
        "    limpiarFormulario();",
        "    mostrarExito(\"Participante \" + matricula + \" agregado correctamente.\");",
        "} catch (IllegalArgumentException ex) {",
        "    mostrarError(ex.getMessage());",
        "}",
    ])
    parrafo(documento,
            "El false de insertar se convierte en un mensaje rojo en la barra de "
            "estado, y el catch recoge los errores del constructor del "
            "participante. Nada de esto cierra la ventana ni pierde lo que la "
            "persona ya escribió.")
    parrafo(documento,
            "El otro método importante es actualizarVista(), el único punto de "
            "refresco: vacía la tabla, la vuelve a llenar con el recorrido inorden "
            "y actualiza las cinco tarjetas. Como es público, las pruebas y la "
            "utilidad de capturas pueden precargar datos y refrescar la pantalla "
            "sin tocar la interfaz.")
    caja(documento, "Detalle curioso:",
         "los campos y botones tienen un nombre interno (setName) para que las "
         "pruebas y las capturas los encuentren sin depender de su posición en "
         "pantalla. Es una buena práctica: la automatización no se rompe si cambia "
         "el diseño.")

    titulo(documento, "4.7  Main: el arranque", 2)
    bloque_codigo(documento, [
        "public static void main(String[] args) {",
        "    try {",
        "        UIManager.setLookAndFeel(UIManager.getSystemLookAndFeelClassName());",
        "    } catch (Exception ex) {",
        "        // Si no se puede cargar el look and feel del sistema se usa el predeterminado.",
        "    }",
        "    SwingUtilities.invokeLater(() -> new VentanaParticipantes().setVisible(true));",
        "}",
    ])
    parrafo(documento,
            "Dos detalles de Swing que pueden preguntar: el look and feel hace que "
            "la ventana se vea como el sistema operativo, y invokeLater coloca la "
            "creación de la ventana en el hilo de eventos. Swing no es seguro entre "
            "hilos, así que la interfaz debe construirse ahí, no en el hilo "
            "principal.")


def seccion_arbol(documento, arbol_png: Path) -> None:
    titulo(documento, "5. El árbol que resulta con los datos de la demostración")
    parrafo(documento,
            "Estos son los ocho participantes que se cargan para las capturas, en "
            "el orden en que se insertaron: 253685, 253612, 253740, 253598, "
            "253701, 253655, 253720 y 253633. El primero queda como raíz y los "
            "demás bajan según su comparación.")
    imagen(documento, arbol_png, 15.4,
           "Figura 2. Árbol resultante con los ocho participantes de la demostración.")
    parrafo(documento,
            "El recorrido inorden de este árbol devuelve 253598, 253612, 253633, "
            "253655, 253685, 253701, 253720 y 253740: exactamente el orden "
            "ascendente. La altura es 4, así que una búsqueda revisa como máximo "
            "cuatro nodos.")

    titulo(documento, "Cómo se decide dónde va uno nuevo", 2)
    parrafo(documento,
            "Ejemplo con 253633, el último que se insertó. Cada fila es una "
            "comparación y la decisión que toma el árbol:", space_after=4)
    tabla(documento,
          ["Comparación", "Resultado", "Decisión"],
          [
              ("253633 contra 253685", "menor", "bajar por la izquierda"),
              ("253633 contra 253612", "mayor", "bajar por la derecha"),
              ("253633 contra 253655", "menor", "bajar por la izquierda"),
              ("hueco a la izquierda de 253655", "—", "se crea el nodo y termina"),
          ],
          [5.6, 3.2, 7.6], size=9)
    caja(documento, "Punto fuerte para la presentación:",
         "el orden en que se insertan los datos cambia la forma del árbol, pero no "
         "el resultado del recorrido inorden. Si se insertaran ya ordenados, el "
         "árbol se convertiría en una lista inclinada a la derecha: seguiría "
         "funcionando, pero buscar pasaría de logarítmico a lineal. Eso es lo que "
         "resuelven los árboles balanceados como AVL o rojo-negro, que quedan "
         "fuera del alcance de este caso.", color_hex="B45309", fondo="FDF6EC")


def seccion_complejidad(documento) -> None:
    titulo(documento, "6. Por qué un árbol y cuánto cuesta cada operación")
    tabla(documento,
          ["Operación", "Método", "Costo", "Por qué"],
          [
              ("Insertar", "insertar", "O(h)", "un nodo por nivel hasta el hueco"),
              ("Buscar", "buscar", "O(h)", "se descarta un subárbol por comparación"),
              ("Listar ordenado", "inOrden", "O(n)", "visita cada nodo una vez"),
              ("Promedio de edades", "promedioEdades", "O(n)", "suma todas las edades"),
              ("Conteo por categoría", "contarPorCategoria", "O(n)", "visita cada nodo una vez"),
              ("Altura", "altura", "O(n)", "recorre todos los nodos"),
          ],
          [3.9, 4.4, 2.0, 6.1], size=9)
    parrafo(documento,
            "h es la altura del árbol. En un árbol razonablemente equilibrado, "
            "h ≈ log₂(n); en el peor caso, cuando los datos llegan ordenados, "
            "h = n y el árbol se comporta como una lista. Con ocho participantes "
            "la diferencia es invisible, pero con un millón sí importa.")
    parrafo(documento,
            "Comparado con un arreglo o una lista, el árbol gana en dos frentes: "
            "buscar una matrícula cuesta O(log n) en promedio en lugar de O(n), y "
            "el orden se mantiene gratis, sin ordenar en cada consulta. La "
            "desventaja es que no hay acceso por índice: para llegar al quinto "
            "participante hay que recorrer el camino desde la raíz.")


def seccion_validaciones(documento) -> None:
    titulo(documento, "7. Validaciones y mensajes")
    parrafo(documento,
            "El sistema valida en dos niveles: la ventana revisa lo que se escribe "
            "y el constructor del participante revisa lo que se construye. Aunque "
            "alguien llame al gestor sin pasar por la ventana, los datos siguen "
            "siendo válidos.")
    tabla(documento,
          ["Situación", "Mensaje", "Dónde se detecta"],
          [
              ("Matrícula vacía", "La matrícula no puede estar vacía.", "Ventana y constructor"),
              ("Edad no numérica", "La edad debe ser un número entero.", "Ventana"),
              ("Edad fuera de 1 a 120", "La edad debe estar entre 1 y 120 años.", "Ventana y constructor"),
              ("Matrícula repetida", "Ya existe un participante con la matrícula …", "ArbolBinario.insertar"),
              ("Categoría nula", "La categoría es obligatoria.", "Constructor"),
          ],
          [5.4, 7.4, 3.6], size=9)
    parrafo(documento,
            "Los mensajes aparecen en la barra inferior, en rojo cuando hay error y "
            "en verde cuando el alta funciona. No se usan ventanas emergentes para "
            "no interrumpir el flujo de registro.")


def seccion_pruebas(documento) -> None:
    titulo(documento, "8. Las pruebas")
    parrafo(documento,
            "Las pruebas están en PruebasArbol.java y no usan librerías externas: "
            "comparan el resultado esperado con el obtenido y llevan la cuenta. En "
            "total son 40 verificaciones.")
    tabla(documento,
          ["Grupo", "Qué comprueba"],
          [
              ("Inserción y orden", "que el inorden devuelva las matrículas ascendentes aunque se inserten desordenadas"),
              ("Búsqueda", "que encuentre las que existen y devuelva null con las que no"),
              ("Duplicados", "que insertar dos veces la misma matrícula devuelva false y no crezca el total"),
              ("Estadísticas", "promedio correcto, conteo por categoría y árbol vacío sin división entre cero"),
              ("Altura y validaciones", "altura esperada y rechazo de datos inválidos"),
              ("Prueba aleatoria", "200 matrículas al azar, todas presentes y sin duplicados"),
          ],
          [4.6, 11.8], size=9)
    parrafo(documento,
            "Para ejecutarlas, desde la carpeta del proyecto:", space_after=4,
            keep_with_next=True)
    bloque_codigo(documento, [
        "javac -encoding UTF-8 -d out src\\*.java test\\*.java",
        "java -cp out PruebasArbol",
    ], etiqueta="Consola")
    parrafo(documento,
            "El programa termina con «Verificaciones ejecutadas: 40, Fallidas: 0, "
            "RESULTADO: TODAS LAS PRUEBAS PASARON». Ese mensaje es la evidencia que "
            "se incluye en el informe.")


def seccion_preguntas(documento) -> None:
    titulo(documento, "9. Preguntas probables de la profesora")
    preguntas = [
        ("¿Por qué un árbol y no un ArrayList?",
         "Porque la búsqueda por matrícula baja a O(log n) en promedio y el orden "
         "sale del recorrido, sin ordenar la lista cada vez que se consulta."),
        ("¿Por qué la matrícula es la clave y no la edad?",
         "Porque la matrícula es única: no puede haber dos iguales. La edad se "
         "repite y no identifica a nadie, y además cambia con el tiempo."),
        ("¿Cómo evitan las matrículas repetidas?",
         "No se busca antes: insertar recorre el árbol y, si compareTo devuelve "
         "cero, retorna false sin crear el nodo. Un solo recorrido hace las dos "
         "cosas, validar y ubicar."),
        ("¿Qué pasa si insertan los datos ya ordenados?",
         "El árbol se inclina y queda como una lista: la altura pasa a ser n y "
         "buscar cuesta O(n). Se resolvería con un árbol balanceado, pero el caso "
         "pedía un árbol binario de búsqueda."),
        ("¿Por qué el recorrido inorden devuelve ordenado?",
         "Por la propiedad del BST: todo lo de la izquierda es menor y todo lo de "
         "la derecha es mayor. Al visitar izquierda, raíz y derecha, se recorre de "
         "menor a mayor."),
        ("¿Por qué insertar es iterativo y el recorrido recursivo?",
         "Insertar con un while no consume pila aunque el árbol sea muy profundo. "
         "El recorrido es recursivo porque expresa mejor la definición del árbol y "
         "su profundidad es la altura, que es manejable."),
        ("¿Qué pasa si el árbol está vacío?",
         "El promedio devuelve 0.0 sin dividir entre cero, la altura es 0, la "
         "tabla queda vacía y las tarjetas muestran 0. Hay una prueba específica "
         "para ese caso."),
        ("¿Los datos se guardan al cerrar el programa?",
         "No. El alcance del caso es la estructura en memoria; no se pidió "
         "persistencia. Se podría agregar guardando el recorrido en un archivo y "
         "reconstruyendo el árbol al iniciar."),
        ("¿Por qué Swing y no consola?",
         "Porque el caso lo presenta a un organizador que necesita ver la tabla y "
         "las estadísticas. La lógica está separada, así que se podría usar la "
         "misma estructura desde una consola sin cambios."),
        ("¿Qué pasa si dos participantes tienen la misma edad o categoría?",
         "No pasa nada: solo la matrícula es clave. Edad y categoría son datos "
         "del nodo, y se cuentan recorriendo el árbol."),
    ]
    tabla(documento,
          ["Pregunta", "Respuesta corta"],
          preguntas,
          [6.4, 10.0], size=8.6)


def seccion_guion(documento) -> None:
    titulo(documento, "10. Guion sugerido para la presentación")
    parrafo(documento,
            "Cinco minutos alcanzan si se respeta este orden. La columna de la "
            "derecha indica qué conviene tener en pantalla en cada momento.")

    tabla(documento,
          ["Tiempo", "Qué decir", "Qué mostrar"],
          [
              ("0:00 – 0:30",
               "Quiénes somos y qué resuelve el programa: registrar participantes "
               "con matrícula única, categoría y edad, y consultar promedio y "
               "conteos.",
               "Portada del informe o la ventana abierta."),
              ("0:30 – 1:15",
               "La decisión de diseño: un árbol binario de búsqueda con la "
               "matrícula como clave. Menores a la izquierda, mayores a la derecha.",
               "Figura 2 de esta guía (el árbol dibujado)."),
              ("1:15 – 2:45",
               "Demostración: agregar dos participantes, intentar un duplicado, "
               "escribir una edad inválida y mostrar cómo la tabla queda ordenada "
               "y las tarjetas se actualizan.",
               "La aplicación en vivo."),
              ("2:45 – 3:45",
               "Recorrido del código: Main abre la ventana, la ventana valida y "
               "delega en el gestor, el gestor llama al árbol, el árbol inserta.",
               "Las clases en el editor, en ese orden."),
              ("3:45 – 4:30",
               "El inorden y el rendimiento: por qué el orden sale solo y qué "
               "significa O(h). Mencionar el caso inclinado.",
               "El método inOrden y la tabla de complejidad."),
              ("4:30 – 5:15",
               "Pruebas: 40 verificaciones, incluida una con 200 matrículas "
               "aleatorias. Cierre con el repositorio.",
               "La consola con el resultado de las pruebas."),
          ],
          [3.0, 9.2, 4.2], size=8.8)

    titulo(documento, "Reparto sugerido entre los dos", 2)
    parrafo(documento,
            "Si exponen los dos, conviene alternar para que nadie se quede "
            "callado mucho tiempo. Esta división es solo una propuesta; lo "
            "importante es que ambos puedan responder cualquier pregunta.")
    tabla(documento,
          ["Momento", "Quién", "Qué cubre"],
          [
              ("0:00 – 1:15", "Ian", "presentación, problema y decisión del árbol"),
              ("1:15 – 2:45", "Jahaziel", "demostración en vivo de la ventana"),
              ("2:45 – 3:45", "Ian", "recorrido del código y clases"),
              ("3:45 – 5:15", "Jahaziel", "inorden, complejidad y pruebas"),
              ("Preguntas", "Ambos", "cada uno responde lo de su parte y se apoyan"),
          ],
          [3.2, 2.6, 10.6], size=9)

    titulo(documento, "Antes de entrar al salón", 2)
    vineta(documento, "compilar y abrir la ventana una vez para que no haya sorpresas.",
           negrita_hasta="Ejecutar el programa: ")
    vineta(documento, "java -cp out PruebasArbol debe terminar en «TODAS LAS PRUEBAS PASARON».",
           negrita_hasta="Correr las pruebas: ")
    vineta(documento, "dejar el árbol dibujado y la tabla de complejidad a la mano en el PDF.",
           negrita_hasta="Tener esta guía abierta: ")
    vineta(documento, "ensayar la demostración con matrículas inventadas, no con las de la captura.",
           negrita_hasta="Preparar los datos: ")
    vineta(documento, "si falla el proyector, el informe impreso y esta guía cubren toda la exposición.",
           negrita_hasta="Plan B: ")

    caja(documento, "Cierre de 20 segundos:",
         "«Con esto el registro queda ordenado por matrícula, las consultas bajan "
         "a O(log n) en el mejor caso y las estadísticas se obtienen con un solo "
         "recorrido del árbol. El código, las pruebas y el informe están en el "
         "repositorio.»")


# --------------------------------------------------------------------------
def main() -> None:
    DOCS.mkdir(exist_ok=True)
    arbol_png = dibujar_arbol()

    documento = docx.Document()
    configurar_documento(documento)
    agregar_pie(documento)

    portada(documento)
    salto_pagina(documento)

    seccion_idea(documento)
    seccion_arquitectura(documento, ASSETS / "diagrama_clases.png")
    seccion_flujo(documento)
    seccion_clases(documento, arbol_png)
    seccion_arbol(documento, arbol_png)
    seccion_complejidad(documento)
    seccion_validaciones(documento)
    seccion_pruebas(documento)
    seccion_preguntas(documento)
    seccion_guion(documento)

    documento.save(SALIDA)
    print(f"Guía generada: {SALIDA}")


if __name__ == "__main__":
    main()
