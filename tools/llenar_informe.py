"""Llena la plantilla ED_U3_DocumentaciónTecnica.docx con el informe resuelto."""
from __future__ import annotations

import itertools
import shutil
from pathlib import Path

import docx
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from PIL import Image

BASE = Path(__file__).resolve().parent.parent
ASSETS = BASE / "assets"
DOCS = BASE / "docs"
PLANTILLA = Path(r"C:\Users\ian22\Downloads\ED_U3_DocumentaciónTecnica.docx")
SALIDA = DOCS / "ED_U3_DocumentacionTecnica_Resuelta.docx"

AZUL = RGBColor(0x1F, 0x38, 0x64)
GRIS = RGBColor(0x59, 0x59, 0x59)
BLANCO = RGBColor(0xFF, 0xFF, 0xFF)

figuras = itertools.count(1)


def desarmar_sdt(documento: docx.Document) -> None:
    """Convierte los controles de contenido en tablas normales."""
    cuerpo = documento.element.body
    for sdt in list(cuerpo.findall(qn("w:sdt"))):
        contenido = sdt.find(qn("w:sdtContent"))
        if contenido is None:
            continue
        padre = sdt.getparent()
        posicion = padre.index(sdt)
        for hijo in list(contenido):
            padre.insert(posicion, hijo)
            posicion += 1
        padre.remove(sdt)


def limpiar_celda(celda) -> None:
    for hijo in list(celda._tc):
        if hijo.tag in (qn("w:p"), qn("w:tbl")):
            celda._tc.remove(hijo)
    celda.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP


def parrafo(
    celda,
    texto: str = "",
    *,
    bold: bool = False,
    italic: bool = False,
    size: float = 11,
    color: RGBColor | None = None,
    align=WD_ALIGN_PARAGRAPH.JUSTIFY,
    space_before: float = 0,
    space_after: float = 6,
    left_indent: float = 0,
    keep_with_next: bool = False,
):
    p = celda.add_paragraph()
    p.alignment = align
    formato = p.paragraph_format
    formato.space_before = Pt(space_before)
    formato.space_after = Pt(space_after)
    formato.line_spacing = 1.15
    formato.left_indent = Inches(left_indent)
    formato.keep_with_next = keep_with_next
    if texto:
        run = p.add_run(texto)
        run.font.name = "Arial"
        run.font.size = Pt(size)
        run.bold = bold
        run.italic = italic
        if color is not None:
            run.font.color.rgb = color
    return p


def agregar_run(p, texto: str, *, bold=False, italic=False, size=11,
                color: RGBColor | None = None, font="Arial"):
    run = p.add_run(texto)
    run.font.name = font
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color is not None:
        run.font.color.rgb = color
    return run


def caption(celda, descripcion: str):
    numero = next(figuras)
    return parrafo(
        celda,
        f"Figura {numero}. {descripcion}",
        size=9,
        italic=True,
        color=GRIS,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        space_after=10,
    )


def agregar_imagen(
    celda,
    ruta: Path,
    *,
    ancho_objetivo: float | None = None,
    ancho_max: float = 7.2,
    alto_max: float = 7.7,
    descripcion: str | None = None,
):
    with Image.open(ruta) as imagen:
        ancho_px, alto_px = imagen.size

    if ancho_objetivo is None:
        ancho = min(ancho_max, ancho_px / 192.0)
    else:
        ancho = ancho_objetivo

    alto = ancho * alto_px / ancho_px
    if alto > alto_max:
        alto = alto_max
        ancho = alto * ancho_px / alto_px

    p = celda.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = descripcion is not None
    p.add_run().add_picture(str(ruta), width=Inches(ancho))

    if descripcion:
        caption(celda, descripcion)


def sombrear(celda, color: str) -> None:
    tc_pr = celda._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color)
    tc_pr.append(shd)


def bordes_tabla(tabla, color="B4C6E7") -> None:
    tbl_pr = tabla._tbl.tblPr
    bordes = OxmlElement("w:tblBorders")
    for borde in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{borde}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "6")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), color)
        bordes.append(el)
    tbl_pr.append(bordes)


def ancho_tabla(tabla, porcentaje: int = 5000) -> None:
    tbl_pr = tabla._tbl.tblPr
    ancho = OxmlElement("w:tblW")
    ancho.set(qn("w:w"), str(porcentaje))
    ancho.set(qn("w:type"), "pct")
    tbl_pr.append(ancho)


def configurar_celda_tabla(celda, texto: str, *, bold=False,
                           color: RGBColor | None = None, size=9.5):
    celda.text = ""
    p = celda.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.0
    agregar_run(p, texto, bold=bold, size=size, color=color)


def tabla_operaciones(celda) -> None:
    tabla = celda.add_table(rows=1, cols=3)
    tabla.alignment = WD_TABLE_ALIGNMENT.CENTER
    tabla.autofit = False
    ancho_tabla(tabla)
    bordes_tabla(tabla)

    encabezados = ["Requerimiento del caso", "Operación del árbol", "Complejidad"]
    tabla.rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
    for indice, texto in enumerate(encabezados):
        configurar_celda_tabla(tabla.rows[0].cells[indice], texto,
                               bold=True, color=BLANCO, size=9.5)
        sombrear(tabla.rows[0].cells[indice], "1F3864")

    filas = [
        ("Agregar ordenado y sin duplicados",
         "insertar con búsqueda previa", "O(h)"),
        ("Visualizar matrícula y categoría",
         "recorrido inorden", "O(n)"),
        ("Promedio de las edades",
         "recorrido con suma y total de nodos", "O(n)"),
        ("Cantidad de participantes por categoría",
         "recorrido con EnumMap", "O(n)"),
    ]

    for posicion, (requerimiento, operacion, complejidad) in enumerate(filas, start=1):
        celdas = tabla.add_row().cells
        configurar_celda_tabla(celdas[0], requerimiento)
        configurar_celda_tabla(celdas[1], operacion)
        configurar_celda_tabla(celdas[2], complejidad)
        if posicion % 2 == 0:
            for celda_fila in celdas:
                sombrear(celda_fila, "EEF4FB")

    for fila in tabla.rows:
        tr_pr = fila._tr.get_or_add_trPr()
        tr_pr.append(OxmlElement("w:cantSplit"))
        for celda_fila in fila.cells:
            for p in celda_fila.paragraphs:
                p.paragraph_format.keep_with_next = True

    for indice, ancho in enumerate((2.55, 3.2, 1.35)):
        tabla.columns[indice].width = Inches(ancho)


def llenar_encabezado(documento: docx.Document) -> None:
    tabla = documento.sections[0].header.tables[0]

    p_nombres = tabla.cell(1, 0).paragraphs[0]
    for nombre in ("Ian Oscani Díaz Vázquez", "Jahaziel Valencia"):
        run = p_nombres.add_run()
        run.add_break()
        run.add_text(nombre)
        run.font.name = "Arial"
        run.font.size = Pt(11)

    p_matriculas = tabla.cell(1, 4).paragraphs[0]
    for matricula in ("253685", "253451"):
        run = p_matriculas.add_run()
        run.add_break()
        run.add_text(matricula)
        run.font.name = "Arial"
        run.font.size = Pt(11)


def llenar_enunciado(celda) -> None:
    limpiar_celda(celda)
    parrafo(celda, "Caso Práctico #4", bold=True, size=11.5, color=AZUL,
            align=WD_ALIGN_PARAGRAPH.LEFT, space_after=6)
    parrafo(celda, "El registro de los participantes en un concurso incluye: "
                   "matrícula, categoría en la que participa y la edad. Las "
                   "matrículas entre los participantes no se repiten.")
    parrafo(celda, "Las categorías serán: Principiante, Intermedio o Avanzado.")
    parrafo(celda, "El programa deberá permitir al organizador del evento:")
    parrafo(celda, "1. Agregar a los participantes, organizándolos por matrícula.",
            left_indent=0.25, space_after=3)
    parrafo(celda, "2. Visualizar matrícula y categoría de todos los participantes.",
            left_indent=0.25, space_after=3)
    parrafo(celda, "3. Visualizar estadísticas:", left_indent=0.25, space_after=3)
    parrafo(celda, "→  Mostrar el promedio de las edades de los participantes.",
            left_indent=0.55, space_after=3)
    parrafo(celda, "→  Mostrar cantidad de participantes en cada categoría.",
            left_indent=0.55, space_after=6)


def llenar_descripcion(celda) -> None:
    limpiar_celda(celda)

    parrafo(celda,
            "El caso práctico requiere registrar participantes identificados por "
            "una matrícula única y mantenerlos organizados por dicha matrícula. "
            "Por esa razón se implementó un árbol binario de búsqueda (BST) "
            "artesanal, en lugar de usar directamente una colección de Java. "
            "La decisión permite modelar de forma explícita el nodo, los enlaces "
            "y los recorridos recursivos revisados en la unidad.")
    parrafo(celda,
            "Cada nodo almacena un objeto Participante con matrícula, categoría y "
            "edad. La matrícula funciona como clave: si es menor que la del nodo "
            "actual se desciende por el subárbol izquierdo; si es mayor, por el "
            "derecho; si es igual, la inserción se rechaza para garantizar que no "
            "existan participantes repetidos.")
    parrafo(celda,
            "La interfaz Swing captura los datos y delega la lógica en "
            "GestorParticipantes. El gestor encapsula el árbol y expone las "
            "operaciones que necesita la ventana. Después de cada alta, la tabla "
            "se reconstruye con el recorrido inorden y las tarjetas de "
            "estadísticas se recalculan.")

    parrafo(celda, "Operaciones del árbol y su relación con el caso",
            bold=True, size=11.5, color=AZUL, space_before=8, space_after=4,
            keep_with_next=True)
    tabla_operaciones(celda)

    parrafo(celda,
            "La búsqueda se utiliza durante la inserción para detectar "
            "matrículas repetidas; por eso la interfaz no necesita una opción "
            "independiente de búsqueda. El recorrido inorden visita el subárbol "
            "izquierdo, la raíz y el subárbol derecho, y como el BST ordena por "
            "matrícula, devuelve a los participantes en el orden solicitado.",
            space_before=8)
    parrafo(celda,
            "El promedio de edades se obtiene con un recorrido que acumula la "
            "suma de las edades y divide entre el total de nodos. El conteo por "
            "categoría utiliza un EnumMap con las tres categorías y un recorrido "
            "que incrementa el contador correspondiente. Ambas operaciones son "
            "O(n).")
    parrafo(celda,
            "En cuanto a la complejidad, la inserción y la búsqueda son O(h), "
            "donde h es la altura del árbol. En el mejor caso h = log n y en el "
            "peor caso h = n si las matrículas se insertan ya ordenadas. El "
            "recorrido, el promedio y el conteo son O(n). Para el volumen de un "
            "concurso, el árbol ofrece un buen equilibrio entre orden, búsqueda y "
            "recorrido.")
    parrafo(celda,
            "Validaciones implementadas: matrícula no vacía y única, edad entre 1 "
            "y 120 años y categoría obligatoria. Los errores se muestran en la "
            "barra de estado de la ventana sin cerrar la aplicación. La tabla y "
            "las estadísticas se actualizan automáticamente después de cada alta.")
    parrafo(celda,
            "Diseño de clases: Participante modela la entidad; NodoArbol "
            "representa cada nodo; ArbolBinario implementa la estructura; "
            "GestorParticipantes modela el proceso; VentanaParticipantes "
            "concentra la interacción y Main inicia la aplicación.")


def llenar_casos_uso(celda) -> None:
    limpiar_celda(celda)
    agregar_imagen(
        celda,
        ASSETS / "diagrama_casos_uso.png",
        ancho_objetivo=6.9,
        alto_max=6.0,
        descripcion="Diagrama de casos de uso del registro de participantes.",
    )
    parrafo(celda,
            "Actor principal: Organizador del evento. Casos de uso: agregar "
            "participante (incluye validar matrícula única y validar categoría y "
            "edad), visualizar participantes y consultar estadísticas (incluye "
            "calcular el promedio de edades y contar participantes por categoría).",
            align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    parrafo(celda,
            "La validación de la matrícula única y la validación de categoría y "
            "edad son comportamientos incluidos en el alta: el sistema no registra "
            "un participante si los datos no cumplen las reglas. La visualización "
            "usa el recorrido inorden y las estadísticas se calculan a partir de "
            "los nodos del árbol.")


def llenar_diagrama_clases(celda) -> None:
    limpiar_celda(celda)
    titulo = parrafo(celda, "Diagrama de clases", bold=True, size=11,
                     align=WD_ALIGN_PARAGRAPH.LEFT, space_after=6)
    p_pr = titulo._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), "D9D9D9")
    p_pr.append(shd)

    agregar_imagen(
        celda,
        ASSETS / "diagrama_clases.png",
        ancho_objetivo=5.6,
        alto_max=6.1,
        descripcion="Diagrama de clases del sistema de registro de participantes.",
    )
    parrafo(celda,
            "Participante contiene matrícula, categoría y edad; NodoArbol enlaza "
            "los subárboles; ArbolBinario implementa inserción, búsqueda y "
            "recorridos; GestorParticipantes modela el proceso; "
            "VentanaParticipantes presenta la interfaz y Main contiene el método "
            "main. Categoria es la enumeración con los tres valores permitidos.")


def llenar_codificacion(celda) -> None:
    limpiar_celda(celda)

    parrafo(celda,
            "El programa se organiza en siete clases. Se compila con:", space_after=2)
    p = parrafo(celda, "", align=WD_ALIGN_PARAGRAPH.LEFT, space_after=2,
                left_indent=0.25)
    agregar_run(p, "javac -encoding UTF-8 -d out src/*.java", font="Consolas", size=10)
    parrafo(celda, "y se ejecuta con:", space_after=2)
    p = parrafo(celda, "", align=WD_ALIGN_PARAGRAPH.LEFT, space_after=2,
                left_indent=0.25)
    agregar_run(p, "java -cp out Main", font="Consolas", size=10)
    parrafo(celda,
            "Las pruebas automatizadas se ejecutan con java -cp out PruebasArbol. "
            "A continuación se presenta el código fuente de cada clase del programa.",
            space_after=8)

    clases = [
        ("Categoria.java", ["codigo_Categoria.png"]),
        ("Participante.java", ["codigo_Participante.png"]),
        ("NodoArbol.java", ["codigo_NodoArbol.png"]),
        ("ArbolBinario.java", [f"codigo_ArbolBinario_{i}.png" for i in range(1, 4)]),
        ("GestorParticipantes.java", ["codigo_GestorParticipantes.png"]),
        ("VentanaParticipantes.java",
         [f"codigo_VentanaParticipantes_{i}.png" for i in range(1, 8)]),
        ("Main.java", ["codigo_Main.png"]),
    ]

    for nombre, archivos in clases:
        for indice, archivo in enumerate(archivos, start=1):
            if len(archivos) == 1:
                descripcion = f"Código fuente de la clase {nombre}."
            else:
                descripcion = (f"Código fuente de la clase {nombre} "
                               f"(parte {indice} de {len(archivos)}).")
            agregar_imagen(
                celda,
                ASSETS / archivo,
                ancho_max=7.2,
                alto_max=7.65,
                descripcion=descripcion,
            )


def llenar_ejecucion(celda) -> None:
    limpiar_celda(celda)

    parrafo(celda,
            "Se ejecutaron pruebas automatizadas sobre el modelo y casos manuales "
            "sobre la interfaz. Las capturas siguientes muestran el estado con "
            "ocho participantes, el estado inicial vacío y dos validaciones de "
            "error. Los datos de ejemplo se eligieron con edades y categorías "
            "variadas para comprobar el promedio y los contadores.")
    parrafo(celda,
            "En la primera captura se observa la tabla ordenada por matrícula, "
            "producto del recorrido inorden, y las estadísticas actualizadas: "
            "ocho participantes, promedio de 20.50 años, tres principiantes, dos "
            "intermedios y tres avanzados.")

    agregar_imagen(
        celda,
        ASSETS / "ejecucion_exito.png",
        ancho_objetivo=6.2, alto_max=4.8,
        descripcion="Registro exitoso: participantes ordenados por matrícula y "
                    "estadísticas actualizadas.",
    )
    parrafo(celda,
            "La segunda captura corresponde a un árbol vacío. El promedio se "
            "muestra como 0.00 y todos los contadores valen cero, sin producir "
            "errores de división entre cero.")
    agregar_imagen(
        celda,
        ASSETS / "ejecucion_vacio.png",
        ancho_objetivo=6.2, alto_max=4.8,
        descripcion="Estado inicial sin participantes: promedio y contadores en cero.",
    )
    parrafo(celda,
            "La tercera captura muestra el caso de fallo por matrícula duplicada. "
            "El sistema conserva los datos existentes, marca el error en la barra "
            "de estado y no incrementa el total de participantes.")
    agregar_imagen(
        celda,
        ASSETS / "ejecucion_fallo_duplicado.png",
        ancho_objetivo=6.2, alto_max=4.8,
        descripcion="Caso de fallo: intento de registrar una matrícula duplicada.",
    )
    parrafo(celda,
            "La cuarta captura muestra el caso de fallo por edad fuera de rango. "
            "La validación impide agregar el registro y explica el rango permitido "
            "de 1 a 120 años.")
    agregar_imagen(
        celda,
        ASSETS / "ejecucion_fallo_edad.png",
        ancho_objetivo=6.2, alto_max=4.8,
        descripcion="Caso de fallo: edad fuera del rango permitido.",
    )
    parrafo(celda,
            "Finalmente, se ejecutó la clase PruebasArbol, que verifica la "
            "inserción, el recorrido inorden, la búsqueda, el rechazo de "
            "duplicados, el promedio, los conteos, el árbol vacío, la altura, las "
            "validaciones y una inserción aleatoria de 200 matrículas. Todas las "
            "verificaciones finalizaron correctamente.")
    agregar_imagen(
        celda,
        ASSETS / "pruebas_arbol_1.png",
        ancho_objetivo=6.0,
        alto_max=7.3,
        descripcion="Pruebas automatizadas del árbol binario (parte 1 de 2).",
    )
    agregar_imagen(
        celda,
        ASSETS / "pruebas_arbol_2.png",
        ancho_objetivo=6.0,
        alto_max=7.3,
        descripcion="Pruebas automatizadas del árbol binario (parte 2 de 2).",
    )


def agregar_hipervinculo(p, url: str, texto: str) -> None:
    r_id = p.part.relate_to(url, RT.HYPERLINK, is_external=True)
    enlace = OxmlElement("w:hyperlink")
    enlace.set(qn("r:id"), r_id)

    run = OxmlElement("w:r")
    r_pr = OxmlElement("w:rPr")
    fuentes = OxmlElement("w:rFonts")
    fuentes.set(qn("w:ascii"), "Consolas")
    fuentes.set(qn("w:hAnsi"), "Consolas")
    r_pr.append(fuentes)
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "1F4E79")
    r_pr.append(color)
    tamano = OxmlElement("w:sz")
    tamano.set(qn("w:val"), "20")
    r_pr.append(tamano)
    subrayado = OxmlElement("w:u")
    subrayado.set(qn("w:val"), "single")
    r_pr.append(subrayado)
    run.append(r_pr)

    nodo_texto = OxmlElement("w:t")
    nodo_texto.set(qn("xml:space"), "preserve")
    nodo_texto.text = texto
    run.append(nodo_texto)
    enlace.append(run)
    p._p.append(enlace)


def llenar_repositorio(celda) -> None:
    limpiar_celda(celda)
    parrafo(celda, "Repositorio local (Git):", bold=True, size=11,
            align=WD_ALIGN_PARAGRAPH.LEFT, space_after=4)
    p = parrafo(celda, "", align=WD_ALIGN_PARAGRAPH.LEFT, space_after=4)
    agregar_run(p, r"C:\Users\ian22\Desktop\ED_U3_CP4_ArbolBinario",
                size=10, font="Consolas", color=RGBColor(0x1F, 0x4E, 0x79))
    p = parrafo(celda, "", align=WD_ALIGN_PARAGRAPH.LEFT, space_after=4)
    agregar_run(p, "URI local: ", bold=True, size=10)
    agregar_hipervinculo(
        p,
        "file:///C:/Users/ian22/Desktop/ED_U3_CP4_ArbolBinario",
        "file:///C:/Users/ian22/Desktop/ED_U3_CP4_ArbolBinario",
    )
    parrafo(celda,
            "El repositorio incluye las carpetas src y test, los diagramas y "
            "capturas en assets, el informe en docs, el archivo README.md y el "
            "control de versiones local. El proyecto puede publicarse en GitHub "
            "con git remote add origin y git push cuando se requiera un enlace "
            "remoto.",
            align=WD_ALIGN_PARAGRAPH.JUSTIFY)


def main() -> None:
    DOCS.mkdir(exist_ok=True)
    if not PLANTILLA.exists():
        raise FileNotFoundError(PLANTILLA)

    documento = docx.Document(PLANTILLA)
    desarmar_sdt(documento)
    llenar_encabezado(documento)

    tablas = documento.tables
    llenar_enunciado(tablas[0].cell(1, 0))
    llenar_descripcion(tablas[0].cell(5, 0))
    llenar_casos_uso(tablas[1].cell(1, 0))

    # Se elimina la fila de encabezado de la tabla del diagrama de clases y se
    # usa un título sombreado dentro de la celda de contenido. Así Word no puede
    # dejar el título solo al final de una página.
    tabla_clases = tablas[2]
    tabla_clases._tbl.remove(tabla_clases.rows[0]._tr)
    salto = documento.add_paragraph()
    salto.add_run().add_break(WD_BREAK.PAGE)
    tabla_clases._tbl.addprevious(salto._p)
    tabla_clases.rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
    llenar_diagrama_clases(tabla_clases.cell(0, 0))
    llenar_codificacion(tablas[3].cell(2, 0))

    # La columna de la etiqueta "Ejecución" se reduce para que las capturas
    # aprovechen el ancho disponible sin recortarse.
    tabla_ejecucion = tablas[4]
    tabla_ejecucion.autofit = False
    tabla_ejecucion.cell(0, 0).width = Inches(1.0)
    tabla_ejecucion.cell(0, 1).width = Inches(6.5)
    llenar_ejecucion(tabla_ejecucion.cell(0, 1))
    llenar_repositorio(tablas[5].cell(0, 1))

    documento.save(SALIDA)
    print(f"Informe generado: {SALIDA}")


if __name__ == "__main__":
    main()

