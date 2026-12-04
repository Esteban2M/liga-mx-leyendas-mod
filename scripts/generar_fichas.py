"""
Genera las "fichas de captura": una hoja por club, con los datos de cada
leyenda en el MISMO ORDEN en que aparecen en el Pre-Game Editor de FM.
Así, al capturar, solo copias de arriba abajo sin buscar columnas.

Lee:     data/Liga MX Leyendas - Plantillas.csv
         data/Liga MX Leyendas - Atributos FM.csv
         data/Liga MX Leyendas - Arbitros.csv
Escribe: docs/fichas/01 - America.md ... 18 - <club>.md
         docs/fichas/19 - Arbitros.md

Uso (desde la raíz del repo):
    python scripts/calcular_atributos.py   # primero, si cambiaste la hoja
    python scripts/generar_fichas.py
"""

import csv
import datetime as dt
import hashlib
import re
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PLANTILLAS = RAIZ / "data" / "Liga MX Leyendas - Plantillas.csv"
ATRIBUTOS = RAIZ / "data" / "Liga MX Leyendas - Atributos FM.csv"
ARBITROS = RAIZ / "data" / "Liga MX Leyendas - Arbitros.csv"
SALIDA = RAIZ / "docs" / "fichas"

# Misma fecha que usa calcular_atributos.py para las edades.
FECHA_INICIO = dt.date(2026, 7, 1)
EDAD_ARBITRO_MIN, EDAD_ARBITRO_MAX = 34, 44

# ---------------------------------------------------------------------------
# Traducciones de la hoja (español) a los valores del editor (inglés)
# ---------------------------------------------------------------------------
ETNIA = {
    "Mediterráneo/Hispano": "Mediterranean/Hispanic",
    "Africano/Caribeño": "African/Caribbean",
    "Mestizo (blanco/negro)": "Mixed Race (White/Black)",
    "Europeo del norte": "Northern European",
    "Indígena": "Native American",
}
PELO = {"negro": "Black", "castaño oscuro": "Dark Brown",
        "castaño claro": "Light Brown", "rubio": "Blond", "gris": "Grey"}
LARGO = {"corto": "Short", "medio": "Medium", "largo": "Long", "calvo": "Bald"}
PAIS = {
    "México": "Mexico", "Argentina": "Argentina", "Chile": "Chile",
    "Brasil": "Brazil", "Colombia": "Colombia", "Uruguay": "Uruguay",
    "Paraguay": "Paraguay", "Ecuador": "Ecuador", "Perú": "Peru",
    "EE.UU.": "United States", "España": "Spain", "Costa Rica": "Costa Rica",
    "Venezuela": "Venezuela", "Camerún": "Cameroon", "Portugal": "Portugal",
    "Francia": "France", "Panamá": "Panama", "Cabo Verde": "Cape Verde",
    "Canadá": "Canada", "Italia": "Italy",
}
# Nivel de cada posición en el editor (escala 1-20)
NIVEL_POSICION = {"Natural": 20, "Competente": 12}

TECNICOS = ["Corners", "Crossing", "Dribbling", "Finishing", "First Touch",
            "Free Kick Taking", "Heading", "Long Shots", "Long Throws",
            "Marking", "Passing", "Penalty Taking", "Tackling", "Technique"]
MENTALES = ["Aggression", "Anticipation", "Bravery", "Composure",
            "Concentration", "Decisions", "Determination", "Flair",
            "Leadership", "Off The Ball", "Positioning", "Teamwork",
            "Vision", "Work Rate"]
FISICOS = ["Acceleration", "Agility", "Balance", "Jumping Reach",
           "Natural Fitness", "Pace", "Stamina", "Strength"]
PORTERO = ["Aerial Reach", "Command Of Area", "Communication", "Eccentricity",
           "Handling", "Kicking", "One On Ones", "Punching (Tendency)",
           "Reflexes", "Rushing Out (Tendency)", "Throwing"]

ORDEN_POSICION = ["POR", "LD", "DFC", "LI", "MCD", "MC", "ED", "EI", "MCO", "DC"]


def leer(ruta: Path) -> list[dict]:
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def sin_acentos(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto)
    return "".join(c for c in texto if not unicodedata.combining(c))


def nombres(nombre: str) -> tuple[str, str, str]:
    """Separa 'Javier 'Chicharito' Hernández' en nombre, apellido y apodo."""
    apodo = ""
    m = re.search(r"'([^']+)'", nombre)
    if m:
        apodo = m.group(1)
        nombre = (nombre[:m.start()] + nombre[m.end():]).strip()
    partes = nombre.split()
    if len(partes) == 1:
        return "", partes[0], apodo or partes[0]
    return partes[0], " ".join(partes[1:]), apodo


def pais(texto: str) -> str:
    partes = [p.strip() for p in texto.split("/")]
    eng = [PAIS.get(p, p) for p in partes]
    if len(eng) == 1:
        return eng[0]
    return f"{eng[0]} (2.ª nacionalidad: {', '.join(eng[1:])})"


def posiciones(texto: str) -> str:
    """'M (C) Natural; DM Competente' -> 'M (C) = 20 · DM = 12'"""
    salida = []
    for bloque in texto.split(";"):
        bloque = bloque.strip()
        if not bloque:
            continue
        nivel = 20
        for palabra, valor in NIVEL_POSICION.items():
            if bloque.endswith(palabra):
                bloque = bloque[: -len(palabra)].strip()
                nivel = valor
        for pos in bloque.split("/"):  # "D (L)/WB (L)" son dos posiciones
            salida.append(f"{pos.strip()} = {nivel}")
    return " · ".join(salida)


def tabla_atributos(fila: dict, grupo: list[str]) -> str:
    cab = " | ".join(grupo)
    sep = " | ".join("---" for _ in grupo)
    val = " | ".join(fila[a] for a in grupo)
    return f"| {cab} |\n| {sep} |\n| {val} |\n"


def ficha_jugador(n: int, p: dict, a: dict) -> str:
    nombre, apellido, apodo = nombres(p["nombre"])
    es_portero = p["posicion"] == "POR"
    rasgos = p["rasgos"] if p["rasgos"] not in ("", "—") else "ninguno"
    lineas = [
        f"### {n}. {p['nombre']} · {p['posicion']} · CA {a['ca']}",
        "",
        "- [ ] Capturado",
        "",
        "| Pestaña del editor | Campo | Valor |",
        "| --- | --- | --- |",
        f"| Details | First Name | {nombre or '(vacío)'} |",
        f"| Details | Second Name | {apellido} |",
        f"| Details | Common Name | {apodo or '(vacío)'} |",
        f"| Details | Date of Birth | {a['fecha_nacimiento']} |",
        f"| Details | Nation | {pais(p['nacionalidad'])} |",
        f"| Details | Ethnicity | {ETNIA.get(p['etnia'], p['etnia'])} |",
        f"| Details | Skin Tone | {p['tono_piel']} |",
        f"| Details | Hair Colour | {PELO.get(p['color_pelo'], p['color_pelo'])} |",
        f"| Details | Hair Length | {LARGO.get(p['largo_pelo'], p['largo_pelo'])} |",
        f"| Contract | Club | {p['club']} |",
        f"| General | Current Ability | {a['ca']} |",
        f"| General | Potential Ability | {a['pa']} |",
        f"| Positions | Posiciones | {posiciones(p['posiciones_fm'])} |",
        f"| Preferred Moves | Rasgos | {rasgos} |",
        "",
    ]
    if es_portero:
        lineas += ["Attributes (portero):", "", tabla_atributos(a, PORTERO)]
        lineas += [tabla_atributos(a, MENTALES), tabla_atributos(a, FISICOS)]
        lineas += ["Técnicos (en porteros casi no importan, pero cópialos si el editor los pide):",
                   "", tabla_atributos(a, TECNICOS)]
    else:
        lineas += ["Attributes:", "", tabla_atributos(a, TECNICOS),
                   tabla_atributos(a, MENTALES), tabla_atributos(a, FISICOS)]
    lineas.append(f"Para tu táctica (no se captura en el jugador): "
                  f"con balón *{p['rol_con_balon']}*, sin balón *{p['rol_sin_balon']}*.")
    lineas.append("")
    return "\n".join(lineas)


def generar_clubes() -> list[tuple[str, int, int]]:
    plantillas = leer(PLANTILLAS)
    atributos = {(f["nombre"], f["club"]): f for f in leer(ATRIBUTOS)}
    clubes: list[str] = []
    for f in plantillas:
        if f["club"] not in clubes:
            clubes.append(f["club"])

    resumen = []
    for i, club in enumerate(clubes, start=1):
        jugadores = [f for f in plantillas if f["club"] == club]
        jugadores.sort(key=lambda f: (ORDEN_POSICION.index(f["posicion"])
                                      if f["posicion"] in ORDEN_POSICION else 99))
        porteros = sum(1 for f in jugadores if f["posicion"] == "POR")
        partes = [
            f"# {club}: ficha de captura",
            "",
            f"{len(jugadores)} jugadores · {porteros} porteros. "
            "Generado por `scripts/generar_fichas.py`: no lo edites a mano.",
            "",
            "Cómo usarla: abre el jugador en el editor y copia de arriba abajo. "
            "Marca la casilla al terminar cada uno. Si te cansas, para en una casilla: "
            "sabrás exactamente dónde seguir.",
            "",
            "Lista rápida:",
            "",
        ]
        for n, f in enumerate(jugadores, start=1):
            a = atributos[(f["nombre"], f["club"])]
            partes.append(f"{n}. {f['nombre']} · {f['posicion']} · CA {a['ca']} / PA {a['pa']} "
                          f"· {a['fecha_nacimiento']}")
        partes.append("")
        for n, f in enumerate(jugadores, start=1):
            partes.append(ficha_jugador(n, f, atributos[(f["nombre"], f["club"])]))
        archivo = SALIDA / f"{i:02d} - {sin_acentos(club)}.md"
        archivo.write_text("\n".join(partes), encoding="utf-8")
        resumen.append((club, len(jugadores), porteros))
    return resumen


def fecha_arbitro(nombre: str) -> str:
    """Fecha de nacimiento para que tenga 34-44 años al iniciar la partida."""
    h = int(hashlib.sha256(nombre.encode()).hexdigest(), 16)
    rango = (EDAD_ARBITRO_MAX - EDAD_ARBITRO_MIN) * 365
    dias = EDAD_ARBITRO_MIN * 365 + h % rango
    return (FECHA_INICIO - dt.timedelta(days=dias)).isoformat()


def generar_arbitros() -> int:
    filas = leer(ARBITROS)
    cols = list(filas[0].keys())
    ca = next(c for c in cols if c.startswith("Habilidad actual"))
    pa = next(c for c in cols if c.startswith("Potencial"))
    attrs = {
        "Ventaja (1-20)": "Allowing Advantage",
        "Disciplina / Severidad (1-20)": "Discipline",
        "Consistencia (1-20)": "Consistency",
        "Partidos importantes (1-20)": "Important Matches",
        "Presión (1-20)": "Pressure",
        "Físico (1-20)": "Physical / Fitness",
    }
    partes = [
        "# Árbitros: ficha de captura",
        "",
        f"{len(filas)} árbitros. Generado por `scripts/generar_fichas.py`: no lo edites a mano.",
        "",
        "La fecha de nacimiento NO es la real: está ajustada para que tengan "
        f"{EDAD_ARBITRO_MIN} a {EDAD_ARBITRO_MAX} años al iniciar la partida "
        "(con la real, varios tendrían más de 90 y el juego no los usaría).",
        "",
        "Los nombres de atributo en inglés son aproximados: en el editor busca el "
        "que más se parezca (por ejemplo *Allowing Advantage* puede salir como *Advantage*).",
        "",
        "| ✔ | Nombre | Nation | Date of Birth | CA | PA | " +
        " | ".join(attrs.values()) + " |",
        "| --- | --- | --- | --- | --- | --- | " + " | ".join("---" for _ in attrs) + " |",
    ]
    for f in filas:
        nacion = pais(f["Nacionalidad"].replace(" / ", "/"))
        valores = " | ".join(f[c] for c in attrs)
        partes.append(f"| [ ] | {f['Nombre']} | {nacion} | {fecha_arbitro(f['Nombre'])} | "
                      f"{f[ca]} | {f[pa]} | {valores} |")
    partes.append("")
    (SALIDA / "19 - Arbitros.md").write_text("\n".join(partes), encoding="utf-8")
    return len(filas)


def main() -> None:
    SALIDA.mkdir(parents=True, exist_ok=True)
    resumen = generar_clubes()
    n_arb = generar_arbitros()
    print(f"Listo: {len(resumen)} fichas de club y 1 de árbitros ({n_arb}) en "
          f"{SALIDA.relative_to(RAIZ)}")
    for club, n, porteros in resumen:
        aviso = "" if porteros >= 2 and 18 <= n <= 22 else "  <-- revisar"
        print(f"  {club:<30} {n:>2} jugadores, {porteros} porteros{aviso}")


if __name__ == "__main__":
    main()
