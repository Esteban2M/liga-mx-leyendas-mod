"""
Calcula los datos de Football Manager para todas las leyendas de la plantilla.

Lee:    data/Liga MX Leyendas - Plantillas.csv
Escribe: data/Liga MX Leyendas - Atributos FM.csv

Por cada jugador produce:
  - CA (Current Ability) y PA (Potential Ability), escala 1-200
  - Fecha de nacimiento para que tenga 24-31 años al iniciar la partida
  - Los atributos de FM (1-20): técnicos, mentales, físicos y de portero

Cómo funciona (la idea en 4 pasos):
  1. NIVEL -> CA con una recta: nivel 15 = CA 140 y cada nivel suma 10.
  2. BALANCE: acerca un poco el promedio de cada club al promedio de la liga,
     para que los grandes sigan siendo más fuertes, pero el torneo sea parejo.
  3. PERFIL: cada posición tiene un "peso" (0 a 1) por atributo: qué tan
     importante es ese atributo para la posición. El rol y los rasgos suben
     algunos pesos (ej. "Target Forward" sube Cabezazo y Fuerza).
  4. ATRIBUTO = piso + peso * (techo - piso) + un poco de ruido.
     El techo y el piso dependen del CA: un jugador mejor tiene todo más alto.

Es determinista: la semilla sale del nombre del jugador, así que cada vez
que corras el script obtienes exactamente los mismos números.

Uso (desde la raíz del repo):
    python scripts/calcular_atributos.py
    python scripts/calcular_atributos.py --club "América"   # muestra un club
"""

import argparse
import csv
import datetime as dt
import random
from pathlib import Path

# ---------------------------------------------------------------------------
# Parámetros que puedes mover
# ---------------------------------------------------------------------------
SEMILLA = "liga-mx-leyendas-v1"   # cambia esto y todos los números cambian
CA_NIVEL_15 = 140                 # el plan v1 dice: nivel 15 ≈ CA 140
CA_POR_NIVEL = 10                 # cuánto CA vale cada nivel
COMPRESION_CLUBES = 0.4           # 0 = sin balance, 1 = todos los clubes iguales
RUIDO_CA = 3                      # +- CA aleatorio para que no todos sean iguales
RUIDO_ATRIBUTO = 1.0              # desviación del ruido en cada atributo
FECHA_INICIO = dt.date(2026, 7, 1)  # inicio de la partida (ajustar para FM26/FM27)
EDAD_MIN, EDAD_MAX = 24, 31

RAIZ = Path(__file__).resolve().parent.parent
ENTRADA = RAIZ / "data" / "Liga MX Leyendas - Plantillas.csv"
SALIDA = RAIZ / "data" / "Liga MX Leyendas - Atributos FM.csv"

# ---------------------------------------------------------------------------
# Atributos de FM (nombres en inglés, como aparecen en el editor)
# ---------------------------------------------------------------------------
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

TODOS_CAMPO = TECNICOS + MENTALES + FISICOS

# Peso por defecto de un atributo que la posición no menciona.
PESO_BASE = 0.30
# Atributos mentales que toda leyenda tiene buenos (por eso es leyenda).
PESO_LEYENDA = {"Determination": 0.75, "Teamwork": 0.55, "Decisions": 0.55,
                "Composure": 0.50, "Natural Fitness": 0.55}

# ---------------------------------------------------------------------------
# Perfiles por posición: peso de 0 (no importa) a 1 (clave)
# La columna "posicion" de la hoja usa códigos en español.
# ---------------------------------------------------------------------------
PERFILES = {
    "POR": {  # portero: lo de campo casi no cuenta
        "Aerial Reach": 0.9, "Command Of Area": 0.8, "Communication": 0.8,
        "Handling": 0.9, "Kicking": 0.6, "One On Ones": 0.85,
        "Reflexes": 1.0, "Throwing": 0.6, "Eccentricity": 0.3,
        "Punching (Tendency)": 0.4, "Rushing Out (Tendency)": 0.5,
        "Positioning": 0.9, "Concentration": 0.85, "Anticipation": 0.7,
        "Agility": 0.8, "Jumping Reach": 0.5, "Bravery": 0.7,
        "Passing": 0.35, "First Touch": 0.3,
    },
    "DFC": {  # defensa central
        "Heading": 0.9, "Marking": 0.95, "Tackling": 0.9,
        "Positioning": 0.95, "Anticipation": 0.8, "Concentration": 0.8,
        "Bravery": 0.75, "Aggression": 0.6, "Jumping Reach": 0.85,
        "Strength": 0.85, "Composure": 0.6, "Pace": 0.45, "Passing": 0.45,
    },
    "LD": {  # lateral derecho
        "Crossing": 0.75, "Marking": 0.7, "Tackling": 0.75, "Positioning": 0.7,
        "Pace": 0.8, "Acceleration": 0.75, "Stamina": 0.85, "Work Rate": 0.8,
        "Teamwork": 0.7, "Dribbling": 0.5, "Passing": 0.55,
        "Anticipation": 0.6, "Concentration": 0.6, "Agility": 0.6,
    },
    "MCD": {  # medio de contención
        "Tackling": 0.85, "Marking": 0.7, "Positioning": 0.85,
        "Anticipation": 0.8, "Passing": 0.7, "Teamwork": 0.8,
        "Work Rate": 0.8, "Stamina": 0.75, "Strength": 0.65,
        "Concentration": 0.7, "Aggression": 0.6, "First Touch": 0.55,
    },
    "MC": {  # medio centro
        "Passing": 0.85, "First Touch": 0.75, "Technique": 0.7,
        "Vision": 0.7, "Teamwork": 0.8, "Work Rate": 0.8, "Stamina": 0.8,
        "Tackling": 0.55, "Off The Ball": 0.55, "Long Shots": 0.5,
        "Anticipation": 0.65, "Composure": 0.65,
    },
    "MCO": {  # medio ofensivo / enganche
        "Passing": 0.9, "Vision": 0.95, "Technique": 0.9, "First Touch": 0.85,
        "Flair": 0.85, "Dribbling": 0.75, "Off The Ball": 0.7,
        "Long Shots": 0.6, "Free Kick Taking": 0.55, "Corners": 0.45,
        "Agility": 0.65, "Balance": 0.6, "Finishing": 0.55, "Composure": 0.7,
    },
    "ED": {  # extremo derecho
        "Dribbling": 0.9, "Crossing": 0.8, "Pace": 0.9, "Acceleration": 0.9,
        "Agility": 0.75, "Technique": 0.75, "Flair": 0.75, "First Touch": 0.7,
        "Off The Ball": 0.65, "Balance": 0.65, "Finishing": 0.5,
        "Stamina": 0.65, "Work Rate": 0.55,
    },
    "DC": {  # delantero centro
        "Finishing": 1.0, "Off The Ball": 0.9, "Composure": 0.85,
        "First Touch": 0.75, "Anticipation": 0.8, "Heading": 0.65,
        "Acceleration": 0.7, "Pace": 0.6, "Strength": 0.55, "Technique": 0.6,
        "Dribbling": 0.55, "Penalty Taking": 0.55, "Long Shots": 0.45,
        "Jumping Reach": 0.5, "Balance": 0.55,
    },
}
# Laterales y extremos izquierdos usan el mismo perfil que los derechos.
PERFILES["LI"] = PERFILES["LD"]
PERFILES["EI"] = PERFILES["ED"]

# ---------------------------------------------------------------------------
# Ajustes por rol (columnas rol_con_balon / rol_sin_balon): suman al peso
# ---------------------------------------------------------------------------
AJUSTES_ROL = {
    "Ball-Playing Goalkeeper": {"Kicking": 0.3, "Passing": 0.4, "First Touch": 0.3,
                                "Rushing Out (Tendency)": 0.3, "Composure": 0.2},
    "Sweeper Keeper": {"Rushing Out (Tendency)": 0.4, "One On Ones": 0.1},
    "Ball-Playing Centre-Back": {"Passing": 0.35, "Composure": 0.25, "Vision": 0.25,
                                 "First Touch": 0.2},
    "No-Nonsense Centre-Back": {"Heading": 0.1, "Strength": 0.1, "Bravery": 0.15},
    "Wing-Back": {"Crossing": 0.15, "Stamina": 0.1, "Off The Ball": 0.2},
    "Advanced Wing-Back": {"Crossing": 0.2, "Dribbling": 0.25, "Off The Ball": 0.3},
    "Half-Back": {"Positioning": 0.1, "Marking": 0.15, "Passing": 0.1},
    "Deep-Lying Playmaker": {"Passing": 0.15, "Vision": 0.3, "Composure": 0.2},
    "Midfield Playmaker": {"Passing": 0.1, "Vision": 0.25, "Technique": 0.15},
    "Box-to-Box Midfielder": {"Stamina": 0.15, "Work Rate": 0.15,
                              "Off The Ball": 0.2, "Long Shots": 0.1},
    "Box-to-Box Playmaker": {"Stamina": 0.1, "Vision": 0.2, "Off The Ball": 0.15},
    "Advanced Playmaker": {"Vision": 0.05, "Passing": 0.05, "Flair": 0.1},
    "Free Role": {"Flair": 0.15, "Dribbling": 0.15},
    "Wide Playmaker": {"Passing": 0.25, "Vision": 0.3},
    "Inside Forward": {"Finishing": 0.35, "Off The Ball": 0.2, "Long Shots": 0.15},
    "Inside Winger": {"Passing": 0.15, "Vision": 0.15},
    "Poacher": {"Finishing": 0.0, "Off The Ball": 0.1, "Anticipation": 0.15},
    "Target Forward": {"Heading": 0.3, "Strength": 0.4, "Jumping Reach": 0.35,
                       "Bravery": 0.2, "Pace": -0.15},
    "Channel Forward": {"Pace": 0.25, "Acceleration": 0.2, "Work Rate": 0.2},
    "Second Striker": {"Passing": 0.2, "Vision": 0.2, "Long Shots": 0.15},
    # Roles sin balón (FM26)
    "Pressing Full-Back": {"Work Rate": 0.15, "Aggression": 0.15, "Stamina": 0.1},
    "Pressing Wing-Back": {"Work Rate": 0.15, "Aggression": 0.15, "Stamina": 0.1},
    "Pressing Central Midfielder": {"Work Rate": 0.15, "Aggression": 0.15,
                                    "Stamina": 0.1},
    "Pressing Defensive Midfielder": {"Work Rate": 0.1, "Aggression": 0.2,
                                      "Tackling": 0.1},
    "Screening Defensive Midfielder": {"Positioning": 0.1, "Concentration": 0.15},
    "Stopping Centre-Back": {"Aggression": 0.2, "Tackling": 0.1, "Bravery": 0.1},
    "Covering Centre-Back": {"Pace": 0.2, "Anticipation": 0.15},
    "Holding Full-Back": {"Positioning": 0.15, "Marking": 0.1},
    "Tracking Winger": {"Work Rate": 0.25, "Stamina": 0.1, "Tackling": 0.15},
    "Tracking Centre Forward": {"Work Rate": 0.25, "Stamina": 0.15},
    "Line-Holding Keeper": {"Command Of Area": 0.1, "Positioning": 0.05},
}

# Ajustes por rasgo (columna rasgos, separados por ";")
AJUSTES_RASGO = {
    "Tries Long Range Shots": {"Long Shots": 0.3},
    "Curls Ball": {"Free Kick Taking": 0.25, "Technique": 0.1},
    "Tries Killer Balls Often": {"Vision": 0.2, "Passing": 0.1},
    "Dictates Tempo": {"Passing": 0.1, "Composure": 0.15, "Decisions": 0.15},
    "Tries Tricks": {"Flair": 0.25, "Dribbling": 0.1},
    "Likes To Beat Opponent Repeatedly": {"Dribbling": 0.2, "Flair": 0.1},
    "Runs With Ball Often": {"Dribbling": 0.2, "Balance": 0.1},
    "Gets Into Opposition Area": {"Off The Ball": 0.15},
    "Gets Forward Whenever Possible": {"Off The Ball": 0.15, "Stamina": 0.05},
    "Tries First Time Shots": {"Finishing": 0.05, "Composure": 0.1},
    "Dives Into Tackles": {"Aggression": 0.25, "Tackling": 0.1, "Bravery": 0.15},
    "Marks Opponent Tightly": {"Marking": 0.15, "Concentration": 0.1},
}


# ---------------------------------------------------------------------------
# Paso 1 y 2: nivel -> CA, y balance entre clubes
# ---------------------------------------------------------------------------
def nivel_a_ca(nivel: int) -> float:
    """Recta simple: nivel 15 = 140, cada nivel = 10 puntos de CA."""
    return CA_NIVEL_15 + (nivel - 15) * CA_POR_NIVEL


def calcular_ca_balanceado(jugadores: list[dict]) -> None:
    """Agrega 'ca' a cada jugador acercando cada club al promedio de la liga.

    Ejemplo: si la liga promedia CA 141 y un club promedia 147, con
    COMPRESION_CLUBES = 0.4 cada jugador de ese club pierde 0.4 * 6 = 2.4.
    Así el orden entre clubes se mantiene, pero la distancia se achica.
    """
    ca_base = [nivel_a_ca(j["nivel"]) for j in jugadores]
    promedio_liga = sum(ca_base) / len(ca_base)

    # Promedio por club (agrupar = un diccionario de listas)
    por_club: dict[str, list[float]] = {}
    for j, ca in zip(jugadores, ca_base):
        por_club.setdefault(j["club"], []).append(ca)
    promedio_club = {c: sum(v) / len(v) for c, v in por_club.items()}

    for j, ca in zip(jugadores, ca_base):
        ajuste = -COMPRESION_CLUBES * (promedio_club[j["club"]] - promedio_liga)
        ruido = j["rng"].uniform(-RUIDO_CA, RUIDO_CA)
        j["ca"] = round(min(200, max(1, ca + ajuste + ruido)))
        # Leyendas en su mejor momento: casi no crecen. PA = CA + 0..5
        j["pa"] = min(200, j["ca"] + j["rng"].randint(0, 5))


# ---------------------------------------------------------------------------
# Paso 3: pesos de cada atributo para un jugador
# ---------------------------------------------------------------------------
def pesos_del_jugador(j: dict) -> dict[str, float]:
    es_portero = j["posicion"] == "POR"
    perfil = PERFILES[j["posicion"]]

    pesos = {}
    for attr in TODOS_CAMPO + (PORTERO if es_portero else []):
        base = PESO_LEYENDA.get(attr, PESO_BASE)
        if es_portero and attr in TECNICOS and attr not in perfil:
            base = 0.10   # un portero no remata ni centra
        pesos[attr] = max(base, perfil.get(attr, 0.0))

    # Rol y rasgos suman sobre el perfil
    ajustes = [AJUSTES_ROL.get(j["rol_con_balon"], {}),
               AJUSTES_ROL.get(j["rol_sin_balon"], {})]
    for rasgo in j["rasgos"].split(";"):
        ajustes.append(AJUSTES_RASGO.get(rasgo.strip(), {}))
    for ajuste in ajustes:
        for attr, extra in ajuste.items():
            if attr in pesos:
                pesos[attr] = min(1.0, max(0.0, pesos[attr] + extra))
    return pesos


# ---------------------------------------------------------------------------
# Paso 4: pesos + CA -> atributos 1-20
# ---------------------------------------------------------------------------
def calcular_atributos(j: dict) -> dict[str, int]:
    ca = j["ca"]
    # Techo: lo que vale un atributo clave (peso 1). CA 140 -> ~16, CA 190 -> ~19.6
    techo = 6 + ca / 14
    # Piso: lo que vale un atributo que no importa (peso 0). CA 140 -> ~6.5
    piso = 3 + ca / 40

    atributos = {}
    for attr, peso in pesos_del_jugador(j).items():
        valor = piso + peso * (techo - piso) + j["rng"].gauss(0, RUIDO_ATRIBUTO)
        atributos[attr] = int(min(20, max(1, round(valor))))
    return atributos


# ---------------------------------------------------------------------------
# Fecha de nacimiento: edad 24-31 al inicio de la partida
# ---------------------------------------------------------------------------
def fecha_nacimiento(j: dict) -> str:
    edad_dias = j["rng"].randint(EDAD_MIN * 365 + 10, (EDAD_MAX + 1) * 365 - 10)
    return (FECHA_INICIO - dt.timedelta(days=edad_dias)).isoformat()


# ---------------------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------------------
def leer_jugadores() -> list[dict]:
    with open(ENTRADA, encoding="utf-8") as f:
        jugadores = list(csv.DictReader(f))
    for j in jugadores:
        j["nivel"] = int(j["nivel"])
        # Un generador aleatorio por jugador, sembrado con su nombre:
        # el resultado no depende del orden de las filas.
        j["rng"] = random.Random(f"{SEMILLA}|{j['club']}|{j['nombre']}")
    return jugadores


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    parser.add_argument("--club", help="imprime la muestra de un club")
    args = parser.parse_args()

    jugadores = leer_jugadores()
    calcular_ca_balanceado(jugadores)

    columnas_fijas = ["nombre", "club", "posicion", "posiciones_fm", "nivel",
                      "ca", "pa", "fecha_nacimiento"]
    filas = []
    for j in jugadores:
        fila = {c: j[c] for c in columnas_fijas if c in j}
        fila["fecha_nacimiento"] = fecha_nacimiento(j)
        attrs = calcular_atributos(j)
        # Los de portero quedan vacíos para jugadores de campo
        for attr in TODOS_CAMPO + PORTERO:
            fila[attr] = attrs.get(attr, "")
        filas.append(fila)

    with open(SALIDA, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=columnas_fijas + TODOS_CAMPO + PORTERO)
        w.writeheader()
        w.writerows(filas)
    print(f"Listo: {len(filas)} jugadores -> {SALIDA.relative_to(RAIZ)}")

    # Resumen de balance por club (CA promedio)
    por_club: dict[str, list[int]] = {}
    for fila in filas:
        por_club.setdefault(fila["club"], []).append(fila["ca"])
    print("\nCA promedio por club:")
    for club, cas in sorted(por_club.items(), key=lambda kv: -sum(kv[1]) / len(kv[1])):
        print(f"  {club:<30} {sum(cas) / len(cas):6.1f}")

    if args.club:
        print(f"\nMuestra: {args.club}")
        for fila in filas:
            if fila["club"] == args.club:
                top = sorted(((v, k) for k, v in fila.items()
                              if k in TODOS_CAMPO + PORTERO and v != ""),
                             reverse=True)[:5]
                top_txt = ", ".join(f"{k} {v}" for v, k in top)
                print(f"  {fila['posicion']:<4} {fila['nombre']:<28} "
                      f"CA {fila['ca']:>3} PA {fila['pa']:>3}  "
                      f"{fila['fecha_nacimiento']}  | {top_txt}")


if __name__ == "__main__":
    main()
