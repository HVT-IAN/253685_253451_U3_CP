"""Genera imágenes con resaltado de sintaxis para la sección de codificación."""
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from pygments import highlight
from pygments.formatters import ImageFormatter
from pygments.lexers import JavaLexer

BASE = Path(__file__).resolve().parent.parent
SRC = BASE / "src"
ASSETS = BASE / "assets"
ASSETS.mkdir(exist_ok=True)

FUENTE_CODIGO = r"C:\Windows\Fonts\consola.ttf"
FUENTE_NEGRITA = r"C:\Windows\Fonts\segoeuib.ttf"
FUENTE_NORMAL = r"C:\Windows\Fonts\segoeui.ttf"

LINEAS_POR_IMAGEN = 70
TAMANO_FUENTE = 24
DPI_OBJETIVO = 192  # 24 px equivalen aproximadamente a 9 pt al imprimir.


def crear_formateador(inicio: int) -> ImageFormatter:
    return ImageFormatter(
        font_name=FUENTE_CODIGO,
        font_size=TAMANO_FUENTE,
        line_pad=4,
        line_numbers=True,
        line_number_start=inicio,
        line_number_bg="#f1f3f5",
        line_number_fg="#868e96",
        line_number_separator=True,
        line_number_pad=14,
        image_pad=24,
        style="vs",
        background_color="#ffffff",
    )


def agregar_cabecera(imagen: Image.Image, titulo: str, parte: str | None) -> Image.Image:
    alto = 54
    lienzo = Image.new("RGB", (imagen.width, imagen.height + alto), "white")
    dibujo = ImageDraw.Draw(lienzo)
    dibujo.rectangle([0, 0, imagen.width, alto], fill="#1f2937")
    dibujo.rectangle([0, alto - 4, imagen.width, alto], fill="#2f5597")

    fuente_titulo = ImageFont.truetype(FUENTE_NEGRITA, 23)
    dibujo.text((22, 14), titulo, font=fuente_titulo, fill="#ffffff")

    if parte:
        fuente_parte = ImageFont.truetype(FUENTE_NORMAL, 18)
        ancho = dibujo.textlength(parte, font=fuente_parte)
        dibujo.text((imagen.width - ancho - 22, 17), parte,
                    font=fuente_parte, fill="#cbd5e1")

    lienzo.paste(imagen, (0, alto))
    dibujo.rectangle([0, 0, lienzo.width - 1, lienzo.height - 1],
                     outline="#cbd5e1", width=2)
    return lienzo


def generar_clase(nombre: str, dividir: bool = True) -> None:
    ruta = SRC / nombre
    lineas = ruta.read_text(encoding="utf-8").splitlines()
    if not lineas:
        return

    total_partes = max(1, (len(lineas) + LINEAS_POR_IMAGEN - 1) // LINEAS_POR_IMAGEN)
    tamano_parte = (len(lineas) + total_partes - 1) // total_partes
    base = ruta.stem

    for indice in range(total_partes):
        inicio = indice * tamano_parte
        fin = min(inicio + tamano_parte, len(lineas))
        fragmento = "\n".join(lineas[inicio:fin]) + "\n"

        png = highlight(fragmento, JavaLexer(), crear_formateador(inicio + 1))
        imagen = Image.open(BytesIO(png)).convert("RGB")

        if total_partes > 1:
            titulo = f"{nombre}  ·  líneas {inicio + 1}-{fin}"
            parte = f"Parte {indice + 1} de {total_partes}"
            destino = ASSETS / f"codigo_{base}_{indice + 1}.png"
        else:
            titulo = nombre
            parte = None
            destino = ASSETS / f"codigo_{base}.png"

        final = agregar_cabecera(imagen, titulo, parte)
        final.save(destino)
        print(f"Generado: {destino.name} ({final.width}x{final.height})")


def main() -> None:
    generar_clase("Categoria.java", dividir=False)
    generar_clase("Participante.java")
    generar_clase("NodoArbol.java", dividir=False)
    generar_clase("ArbolBinario.java")
    generar_clase("GestorParticipantes.java")
    generar_clase("VentanaParticipantes.java")
    generar_clase("Main.java", dividir=False)


if __name__ == "__main__":
    main()
