"""Genera los diagramas UML del informe con PlantUML a través de Kroki."""
from pathlib import Path

import requests

BASE = Path(__file__).resolve().parent.parent
ASSETS = BASE / "assets"
ASSETS.mkdir(exist_ok=True)

CASOS_USO = r"""
@startuml
left to right direction
skinparam defaultFontName Arial
skinparam shadowing false
skinparam actorStyle awesome
skinparam usecase {
  BackgroundColor #EAF2FB
  BorderColor #2F5597
  FontColor #1F2937
  FontSize 12
}
skinparam rectangle {
  BackgroundColor #FFFFFF
  BorderColor #2F5597
  FontColor #1F2937
}
actor "Organizador del evento" as Organizador
rectangle "Sistema de registro de participantes" {
  usecase "Agregar participante" as UC1
  usecase "Validar matrícula única" as UC2
  usecase "Validar categoría y edad" as UC3
  usecase "Visualizar participantes" as UC4
  usecase "Consultar estadísticas" as UC5
  usecase "Calcular promedio de edades" as UC6
  usecase "Contar participantes por categoría" as UC7
}
Organizador --> UC1
Organizador --> UC4
Organizador --> UC5
UC1 ..> UC2 : <<include>>
UC1 ..> UC3 : <<include>>
UC5 ..> UC6 : <<include>>
UC5 ..> UC7 : <<include>>
@enduml
"""

CLASES = r"""
@startuml
skinparam classAttributeIconSize 0
skinparam defaultFontName Arial
skinparam shadowing false
skinparam dpi 150
skinparam nodesep 30
skinparam ranksep 40
skinparam class {
  BackgroundColor #F8FBFF
  BorderColor #2F5597
  HeaderBackgroundColor #DCE8F7
  FontColor #1F2937
  FontSize 12
}
hide circle

class Main {
  + main()
}

class VentanaParticipantes {
  - gestor : GestorParticipantes
  + VentanaParticipantes()
  + actualizarVista()
  - agregarParticipante()
}

class GestorParticipantes {
  - arbol : ArbolBinario
  + agregar()
  + obtenerParticipantes()
  + promedioEdades()
  + contarPorCategoria()
}

class ArbolBinario {
  - raiz : NodoArbol
  - tamanio : int
  + insertar()
  + buscar()
  + inOrden()
  + promedioEdades()
  + contarPorCategoria()
}

class NodoArbol {
  - dato : Participante
  - izquierdo : NodoArbol
  - derecho : NodoArbol
  + getDato()
  + getIzquierdo()
  + getDerecho()
}

class Participante {
  - matricula : String
  - categoria : Categoria
  - edad : int
  + getMatricula()
  + getCategoria()
  + getEdad()
  + compareTo()
}

enum Categoria {
  PRINCIPIANTE
  INTERMEDIO
  AVANZADO
}

Main -down-> VentanaParticipantes : crea
VentanaParticipantes -down-> GestorParticipantes : usa
GestorParticipantes -right-> ArbolBinario : contiene
ArbolBinario -down-> NodoArbol : raíz
NodoArbol -right-> Participante : dato
Participante -down-> Categoria : categoría
@enduml
"""


def generar(nombre: str, fuente: str) -> None:
    respuesta = requests.post(
        "https://kroki.io/plantuml/png",
        data=fuente.encode("utf-8"),
        headers={"Content-Type": "text/plain; charset=utf-8"},
        timeout=60,
    )
    respuesta.raise_for_status()
    destino = ASSETS / nombre
    destino.write_bytes(respuesta.content)
    print(f"Generado: {destino} ({len(respuesta.content)} bytes)")


if __name__ == "__main__":
    generar("diagrama_casos_uso.png", CASOS_USO)
    generar("diagrama_clases.png", CLASES)
