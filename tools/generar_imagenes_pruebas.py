"""Convierte la salida real de PruebasArbol en capturas tipo consola."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
ASSETS = BASE / "assets"
LOG = ASSETS / "pruebas_arbol.txt"

FUENTE = r"C:\Windows\Fonts\consola.ttf"
FUENTE_NEGRITA = r"C:\Windows\Fonts\consolab.ttf"

FONDO = "#0d1117"
BARRA = "#161b22"
TEXTO = "#c9d1d9"
VERDE = "#3fb950"
ROJO = "#f85149"
AZUL = "#58a6ff"
GRIS = "#8b949e"
BLANCO = "#e6edf3"

TAMANO = 21
ALTO_LINEA = 29
MARGEN = 24


def dividir(lineas: list[str]) -> list[list[str]]:
    mitad = len(lineas) // 2
    corte = mitad
    for desplazamiento in range(0, 12):
        for candidato in (mitad + desplazamiento, mitad - desplazamiento):
            if 0 < candidato < len(lineas) and not lineas[candidato].strip():
                corte = candidato
                break
        else:
            continue
        break
    return [lineas[:corte], lineas[corte:]]


def dibujar_parte(lineas: list[str], numero: int, total: int) -> None:
    fuente = ImageFont.truetype(FUENTE, TAMANO)
    fuente_negrita = ImageFont.truetype(FUENTE_NEGRITA, TAMANO)
    ancho_texto = max(
        ImageDraw.Draw(Image.new("RGB", (1, 1))).textlength(linea, font=fuente)
        for linea in lineas
    )
    ancho = int(max(920, ancho_texto + MARGEN * 2 + 10))
    alto_barra = 48
    alto = alto_barra + MARGEN + len(lineas) * ALTO_LINEA + MARGEN

    imagen = Image.new("RGB", (ancho, alto), FONDO)
    dibujo = ImageDraw.Draw(imagen)
    dibujo.rectangle([0, 0, ancho, alto_barra], fill=BARRA)

    for indice, color in enumerate(("#ff5f56", "#ffbd2e", "#27c93f")):
        cx = 22 + indice * 22
        dibujo.ellipse([cx, 18, cx + 12, 30], fill=color)

    titulo = f"PruebasArbol.java  ·  consola  ·  parte {numero} de {total}"
    dibujo.text((110, 13), titulo, font=fuente_negrita, fill=BLANCO)

    y = alto_barra + MARGEN
    for linea in lineas:
        x = MARGEN
        if linea.startswith("[OK]"):
            prefijo, resto = linea[:5], linea[5:]
            dibujo.text((x, y), prefijo, font=fuente_negrita, fill=VERDE)
            x += dibujo.textlength(prefijo, font=fuente)
            dibujo.text((x, y), resto, font=fuente, fill=TEXTO)
        elif linea.startswith("[FALLO]"):
            prefijo, resto = linea[:7], linea[7:]
            dibujo.text((x, y), prefijo, font=fuente_negrita, fill=ROJO)
            x += dibujo.textlength(prefijo, font=fuente)
            dibujo.text((x, y), resto, font=fuente, fill=TEXTO)
        elif linea.startswith("[Prueba"):
            dibujo.text((x, y), linea, font=fuente_negrita, fill=AZUL)
        elif linea.startswith("==="):
            dibujo.text((x, y), linea, font=fuente_negrita, fill=BLANCO)
        elif linea.startswith("---"):
            dibujo.text((x, y), linea, font=fuente, fill=GRIS)
        elif linea.startswith("RESULTADO:"):
            dibujo.text((x, y), linea, font=fuente_negrita, fill=VERDE)
        else:
            dibujo.text((x, y), linea, font=fuente, fill=TEXTO)
        y += ALTO_LINEA

    destino = ASSETS / f"pruebas_arbol_{numero}.png"
    imagen.save(destino)
    print(f"Generado: {destino.name} ({imagen.width}x{imagen.height})")


def main() -> None:
    lineas = LOG.read_text(encoding="utf-16").splitlines()
    partes = dividir(lineas)
    for indice, parte in enumerate(partes, start=1):
        dibujar_parte(parte, indice, len(partes))


if __name__ == "__main__":
    main()
