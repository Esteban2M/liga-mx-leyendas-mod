"""Ajusta los roles y rasgos de FM de las leyendas que tenían confianza Baja.

Los 117 jugadores con confianza Baja tenían roles genéricos por posición
(por ejemplo, todos los delanteros como Centre Forward). Aquí se les da un
rol y rasgos según su estilo de juego conocido. Los que siguen en Baja son
jugadores de los que no hay suficiente información de estilo (casi todos de
antes de 1970 o suplentes de plantillas campeonas).

Lee y escribe en su lugar, buscando por nombre, sin tocar otras columnas:
    data/Liga MX Leyendas - Plantillas.csv
    data/Liga MX Leyendas - Plantillas.xlsx   (hoja "Plantillas")

Uso:
    python scripts/ajustar_roles.py

Después conviene volver a correr scripts/calcular_atributos.py, porque los
roles y rasgos mueven los atributos.
"""

import csv
from pathlib import Path

import openpyxl

RAIZ = Path(__file__).resolve().parent.parent
CSV = RAIZ / "data" / "Liga MX Leyendas - Plantillas.csv"
XLSX = RAIZ / "data" / "Liga MX Leyendas - Plantillas.xlsx"

# nombre: (rol con balón, rol sin balón, rasgos separados por "; ", confianza)
AJUSTES = {
    # --- América ---
    "Isaac Terrazas": ("Centre-Back", "Stopping Centre-Back",
                       "Marks Opponent Tightly", "Media"),
    # --- Chivas ---
    "Isidoro Díaz": ("Winger", "Wide Outlet Winger",
                     "Runs With Ball Down Left; Tries Long Range Shots", "Media"),
    # --- Cruz Azul ---
    "Javier Guzmán": ("Centre-Back", "Stopping Centre-Back",
                      "Marks Opponent Tightly", "Media"),
    "Fernando Bustos": ("Box-to-Box Midfielder", "Central Midfielder",
                        "Gets Into Opposition Area; Tries Long Range Shots", "Media"),
    "Horacio López Salgado": ("Poacher", "Splitting Outlet Centre Forward",
                              "Gets Into Opposition Area", "Media"),
    # --- Pumas ---
    "Alejandro Palacios": ("Goalkeeper", "Line-Holding Keeper", "—", "Media"),
    # --- Toluca ---
    "José Manuel Cruzalta": ("Centre-Back", "Stopping Centre-Back", "—", "Media"),
    "Edgar Dueñas": ("No-Nonsense Centre-Back", "Stopping Centre-Back",
                     "Dives Into Tackles", "Media"),
    "José Manuel Abundis": ("Poacher", "Central Outlet Centre Forward",
                            "Gets Into Opposition Area", "Media"),
    "Héctor Mancilla": ("Poacher", "Central Outlet Centre Forward",
                        "Gets Into Opposition Area; Tries First Time Shots", "Media"),
    # --- Tigres ---
    "Enrique Palos": ("Goalkeeper", "Line-Holding Keeper", "—", "Media"),
    # --- Monterrey ---
    "Hiram Mier": ("Centre-Back", "Covering Centre-Back", "—", "Media"),
    "Sebastián Vegas": ("Ball-Playing Centre-Back", "Covering Centre-Back",
                        "Tries Long Range Passes", "Media"),
    # --- León ---
    "William Yarbrough": ("Goalkeeper", "Line-Holding Keeper", "—", "Media"),
    "Fernando Navarro": ("Wing-Back", "Full-Back",
                         "Gets Forward Whenever Possible", "Media"),
    "Ignacio 'Nacho' González": ("Centre-Back", "Stopping Centre-Back", "—", "Media"),
    "Stiven Barreiro": ("No-Nonsense Centre-Back", "Stopping Centre-Back",
                        "Dives Into Tackles", "Media"),
    # --- Santos ---
    "José Abella": ("Wing-Back", "Full-Back",
                    "Gets Forward Whenever Possible", "Media"),
    "Rafael Figueroa": ("Centre-Back", "Covering Centre-Back", "—", "Media"),
    "Ulises Rivas": ("Defensive Midfielder", "Pressing Defensive Midfielder",
                     "Dives Into Tackles", "Media"),
    # --- Pachuca ---
    "Óscar Ustari": ("Goalkeeper", "Line-Holding Keeper", "—", "Media"),
    "Leobardo López": ("Centre-Back", "Stopping Centre-Back", "—", "Media"),
    "Andrés Chitiva": ("Advanced Playmaker", "Attacking Midfielder",
                       "Tries Killer Balls Often; Curls Ball", "Media"),
    "Cesáreo Victorino": ("Second Striker", "Central Outlet Attacking Midfielder",
                          "Gets Into Opposition Area", "Media"),
    # --- Necaxa ---
    "Pablo Quatrocchi": ("No-Nonsense Centre-Back", "Stopping Centre-Back",
                         "Dives Into Tackles", "Media"),
    "Sergio 'Ratón' Zárate": ("Advanced Playmaker", "Attacking Midfielder",
                              "Gets Into Opposition Area; Tries Tricks", "Media"),
    "Víctor Lojero": ("Poacher", "Central Outlet Centre Forward",
                      "Gets Into Opposition Area", "Media"),
    # --- Atlante ---
    "Ricardo La Volpe": ("Ball-Playing Goalkeeper", "Sweeper Keeper", "—", "Media"),
    "Raúl 'Potro' Gutiérrez": ("Centre-Back", "Stopping Centre-Back",
                               "Marks Opponent Tightly", "Media"),
    "Javier Muñoz Mustafá": ("No-Nonsense Centre-Back", "Stopping Centre-Back",
                             "—", "Media"),
    "Martí Ventolrà": ("Winger", "Wide Outlet Winger",
                       "Runs With Ball Down Right", "Media"),
    "Luis Miguel Salvador": ("Poacher", "Central Outlet Centre Forward",
                             "Gets Into Opposition Area", "Media"),
    "Clemente Ovalle": ("Channel Forward", "Splitting Outlet Centre Forward",
                        "Runs With Ball Often", "Media"),
    # --- Atlas ---
    "Diego Barbosa": ("Wing-Back", "Full-Back",
                      "Gets Forward Whenever Possible", "Media"),
    "Anderson Santamaría": ("Centre-Back", "Stopping Centre-Back", "—", "Media"),
    "Hugo Nervo": ("Centre-Back", "Stopping Centre-Back",
                   "Dives Into Tackles", "Media"),
    "Juan Carlos Medina": ("Central Midfielder", "Pressing Central Midfielder",
                           "Dives Into Tackles", "Media"),
    # --- Puebla ---
    "Brayan Angulo": ("Wing-Back", "Full-Back",
                      "Gets Forward Whenever Possible", "Media"),
    "Muricy Ramalho": ("Advanced Playmaker", "Attacking Midfielder",
                       "Tries Killer Balls Often", "Media"),
    "Silvio Fogel": ("Poacher", "Central Outlet Centre Forward",
                     "Gets Into Opposition Area", "Media"),
    # --- Monarcas ---
    "Joel Huiqui": ("No-Nonsense Centre-Back", "Stopping Centre-Back",
                    "Dives Into Tackles", "Media"),
    "Claudio da Silva 'Claudinho'": ("Advanced Playmaker", "Attacking Midfielder",
                                     "Tries Tricks; Curls Ball", "Media"),
    # --- Tecos ---
    "Javier Hernández Gutiérrez": ("Box-to-Box Midfielder", "Central Midfielder",
                                   "Tries Long Range Shots; Gets Into Opposition Area",
                                   "Media"),
    "Osmar Donizete": ("Poacher", "Central Outlet Centre Forward",
                       "Gets Into Opposition Area", "Media"),
    "Miguel Ángel Gamboa": ("Channel Forward", "Splitting Outlet Centre Forward",
                            "Gets Into Opposition Area", "Media"),
    # --- Tiburones Rojos ---
    "Salustiano Candia": ("No-Nonsense Centre-Back", "Stopping Centre-Back",
                          "—", "Media"),
    "Iván Valenciano": ("Target Forward", "Central Outlet Centre Forward",
                        "Shoots With Power", "Media"),
    # --- Querétaro ---
    "George Corral": ("Box-to-Box Midfielder", "Pressing Central Midfielder",
                      "—", "Media"),
    "Mauro Gerk": ("Target Forward", "Central Outlet Centre Forward", "—", "Media"),
}

CAMPOS = ["rol_con_balon", "rol_sin_balon", "rasgos", "confianza_roles"]
COLUMNAS_XLSX = ["Rol con balón", "Rol sin balón", "Rasgos (PPMs)", "Confianza de roles"]


def actualizar_csv():
    with open(CSV, encoding="utf-8", newline="") as f:
        lector = csv.DictReader(f)
        campos = lector.fieldnames
        filas = list(lector)
    vistos = set()
    for fila in filas:
        if fila["nombre"] in AJUSTES:
            fila.update(zip(CAMPOS, AJUSTES[fila["nombre"]]))
            vistos.add(fila["nombre"])
    faltan = set(AJUSTES) - vistos
    if faltan:
        raise SystemExit(f"No encontré en el CSV: {sorted(faltan)}")
    with open(CSV, "w", encoding="utf-8", newline="") as f:
        escritor = csv.DictWriter(f, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(filas)
    return filas


def actualizar_xlsx():
    wb = openpyxl.load_workbook(XLSX)
    ws = wb["Plantillas"]
    encabezados = [c.value for c in ws[1]]
    cols = [encabezados.index(t) + 1 for t in COLUMNAS_XLSX]
    for fila in range(2, ws.max_row + 1):
        nombre = ws.cell(fila, 1).value
        if nombre in AJUSTES:
            for col, valor in zip(cols, AJUSTES[nombre]):
                ws.cell(fila, col).value = valor
    wb.save(XLSX)


def main():
    filas = actualizar_csv()
    actualizar_xlsx()
    conteo = {}
    for fila in filas:
        conteo[fila["confianza_roles"]] = conteo.get(fila["confianza_roles"], 0) + 1
    print(f"Ajustados {len(AJUSTES)} jugadores. Confianza de roles: {conteo}")


if __name__ == "__main__":
    main()
