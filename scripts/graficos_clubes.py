"""
Prepara los gráficos de los 18 clubes: hoja de uniformes, kits 2D y config.xml.

Lee:
    data/Liga MX Leyendas - Uniformes.csv   colores de local, visita y portero
    data/Liga MX Leyendas - Escudos.csv     nombre de archivo y ID de FM de cada club

Escribe:
    data/Liga MX Leyendas - Uniformes.xlsx  la misma hoja, con cada celda pintada
                                            de su color y el RGB al lado del HEX
    graphics/kits/lmxl-<club>-<uniforme>.png  kits 2D sencillos (solo colores y
                                            patrón, sin marcas), 200x200
    graphics/logos/lmxl-<club>-chico.png    escudo chico (25x25), si ya pusiste
                                            el grande y falta el chico
    graphics/logos/config.xml               liga cada escudo con el ID del club
    graphics/kits/config.xml                liga cada kit 2D con el ID del club

Cómo funciona (la idea en 3 pasos):
  1. Las dos hojas CSV son la "fuente de verdad": si un color está mal,
     lo corriges ahí y vuelves a correr el script.
  2. Los config.xml solo incluyen los clubes que ya tienen id_fm en la hoja
     de escudos. Ese ID existe hasta que creas el club en el editor, así que
     al principio el script te dice "faltan 18 IDs" y no pasa nada.
  3. Al final imprime un resumen: qué escudos faltan y qué IDs faltan.

Es idempotente: si lo corres dos veces, el resultado es el mismo.

Uso (desde la raíz del repo):
    python scripts/graficos_clubes.py
"""

import csv
from pathlib import Path
from xml.sax.saxutils import quoteattr

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from PIL import Image, ImageDraw

RAIZ = Path(__file__).resolve().parent.parent
CSV_UNIFORMES = RAIZ / "data" / "Liga MX Leyendas - Uniformes.csv"
CSV_ESCUDOS = RAIZ / "data" / "Liga MX Leyendas - Escudos.csv"
XLSX = RAIZ / "data" / "Liga MX Leyendas - Uniformes.xlsx"
DIR_LOGOS = RAIZ / "graphics" / "logos"
DIR_KITS = RAIZ / "graphics" / "kits"

COLUMNAS_COLOR = [
    "camiseta_base_hex", "camiseta_detalle_hex", "ribete_hex",
    "numero_hex", "short_hex", "medias_hex",
]
# Uniforme de la hoja -> nombre que usa FM en la ruta del config.xml
UNIFORME_FM = {"Local": "home", "Visita": "away", "Portero": "goalkeeper"}
TAM_KIT = 200
TAM_CHICO = 25


def leer_csv(ruta):
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def hex_a_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def texto_legible(h):
    """Negro o blanco, lo que se lea mejor sobre ese color."""
    r, g, b = hex_a_rgb(h)
    return "000000" if (0.299 * r + 0.587 * g + 0.114 * b) > 150 else "FFFFFF"


def slug_de(escudo):
    # "lmxl-america.png" -> "lmxl-america"
    return Path(escudo["archivo_grande"]).stem


# ---------------------------------------------------------------- 1. Excel
def escribir_xlsx(uniformes, escudos):
    wb = Workbook()
    ws = wb.active
    ws.title = "Uniformes"
    cab = list(uniformes[0].keys())
    ws.append(cab)
    for fila in uniformes:
        valores = []
        for c in cab:
            v = fila[c]
            if c in COLUMNAS_COLOR:
                v = f"{v}  ({', '.join(map(str, hex_a_rgb(v)))})"
            valores.append(v)
        ws.append(valores)
        n = ws.max_row
        for i, c in enumerate(cab, start=1):
            if c in COLUMNAS_COLOR:
                h = fila[c].lstrip("#")
                celda = ws.cell(row=n, column=i)
                celda.fill = PatternFill("solid", fgColor=h)
                celda.font = Font(color=texto_legible(h), bold=True)
            if c == "buscar_foto":
                ws.cell(row=n, column=i).hyperlink = fila[c]
                ws.cell(row=n, column=i).value = "ver fotos"
    anchos = {"club": 26, "uniforme": 10, "epoca_referencia": 30, "diseno": 18,
              "diseno_fm": 17, "confianza": 10, "nota": 60, "buscar_foto": 11}
    for i, c in enumerate(cab, start=1):
        letra = ws.cell(row=1, column=i).column_letter
        ws.column_dimensions[letra].width = anchos.get(c, 22)
        ws.cell(row=1, column=i).font = Font(bold=True)
    ws.freeze_panes = "C2"

    ws2 = wb.create_sheet("Escudos")
    cab2 = list(escudos[0].keys())
    ws2.append(cab2)
    for fila in escudos:
        ws2.append([fila[c] for c in cab2])
        n = ws2.max_row
        i = cab2.index("buscar_imagen") + 1
        ws2.cell(row=n, column=i).hyperlink = fila["buscar_imagen"]
        ws2.cell(row=n, column=i).value = "buscar"
    for i, c in enumerate(cab2, start=1):
        letra = ws2.cell(row=1, column=i).column_letter
        ws2.column_dimensions[letra].width = {"club": 26, "escudo_que_buscar": 60}.get(c, 24)
        ws2.cell(row=1, column=i).font = Font(bold=True)
    ws2.freeze_panes = "B2"
    wb.save(XLSX)


# ---------------------------------------------------------------- 2. Kits 2D
def dibujar_kit(fila, ruta):
    """Una camiseta simple: base, patrón (franjas o banda), ribete y short."""
    base = hex_a_rgb(fila["camiseta_base_hex"])
    detalle = hex_a_rgb(fila["camiseta_detalle_hex"])
    ribete = hex_a_rgb(fila["ribete_hex"])
    s = TAM_KIT
    # Silueta de la camiseta (polígono) como máscara
    silueta = [(0.30, 0.08), (0.42, 0.04), (0.58, 0.04), (0.70, 0.08), (0.96, 0.28),
               (0.86, 0.42), (0.76, 0.36), (0.76, 0.96), (0.24, 0.96), (0.24, 0.36),
               (0.14, 0.42), (0.04, 0.28)]
    puntos = [(x * s, y * s) for x, y in silueta]
    mascara = Image.new("L", (s, s), 0)
    ImageDraw.Draw(mascara).polygon(puntos, fill=255)

    tela = Image.new("RGBA", (s, s), base + (255,))
    d = ImageDraw.Draw(tela)
    if fila["diseno_fm"] == "Vertical Stripes":
        ancho = s // 10
        for x in range(ancho, s, ancho * 2):
            d.rectangle([x, 0, x + ancho - 1, s], fill=detalle + (255,))
    elif fila["diseno_fm"] == "Sash":
        d.polygon([(0.24 * s, 0.30 * s), (0.36 * s, 0.30 * s),
                   (0.76 * s, 0.84 * s), (0.76 * s, 1.00 * s)], fill=detalle + (255,))

    kit = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    kit.paste(tela, (0, 0), mascara)
    d = ImageDraw.Draw(kit)
    d.polygon(puntos, outline=ribete + (255,), width=max(2, s // 60))
    d.arc([0.42 * s, -0.02 * s, 0.58 * s, 0.12 * s], 0, 180,
          fill=ribete + (255,), width=max(2, s // 50))  # cuello
    kit.save(ruta)


def escribir_kits(uniformes, slug_por_club):
    DIR_KITS.mkdir(parents=True, exist_ok=True)
    for fila in uniformes:
        slug = slug_por_club[fila["club"]]
        nombre = f"{slug}-{fila['uniforme'].lower()}.png"
        dibujar_kit(fila, DIR_KITS / nombre)


# ---------------------------------------------------------------- 3. Escudos chicos
def escudos_chicos(escudos):
    """Si ya pusiste el escudo grande y falta el chico, lo genera."""
    hechos = []
    for e in escudos:
        grande = DIR_LOGOS / e["archivo_grande"]
        chico = DIR_LOGOS / e["archivo_chico"]
        if grande.exists() and not chico.exists():
            img = Image.open(grande).convert("RGBA")
            img.thumbnail((TAM_CHICO, TAM_CHICO), Image.LANCZOS)
            lienzo = Image.new("RGBA", (TAM_CHICO, TAM_CHICO), (0, 0, 0, 0))
            lienzo.paste(img, ((TAM_CHICO - img.width) // 2, (TAM_CHICO - img.height) // 2))
            lienzo.save(chico)
            hechos.append(e["club"])
    return hechos


# ---------------------------------------------------------------- 4. config.xml
def config_xml(lineas, comentario):
    cuerpo = "\n".join(f"\t\t{l}" for l in lineas) or "\t\t<!-- Todavía no hay clubes con id_fm -->"
    return (
        "<record>\n"
        f"\t<!-- {comentario} -->\n"
        '\t<boolean id="preload" value="false"/>\n'
        '\t<boolean id="amap" value="false"/>\n'
        '\t<list id="maps">\n'
        f"{cuerpo}\n"
        "\t</list>\n"
        "</record>\n"
    )


def record(desde, hacia):
    return f"<record from={quoteattr(desde)} to={quoteattr(hacia)}/>"


def escribir_configs(escudos):
    logos, kits = [], []
    for e in escudos:
        id_fm = e["id_fm"].strip()
        if not id_fm:
            continue
        slug = slug_de(e)
        logos.append(f"<!-- {e['club']} -->")
        logos.append(record(slug, f"graphics/pictures/club/{id_fm}/logo"))
        logos.append(record(Path(e["archivo_chico"]).stem, f"graphics/pictures/club/{id_fm}/icon"))
        kits.append(f"<!-- {e['club']} -->")
        for uniforme, fm in UNIFORME_FM.items():
            kits.append(record(f"{slug}-{uniforme.lower()}", f"graphics/pictures/team/{id_fm}/kits/{fm}"))
    DIR_LOGOS.mkdir(parents=True, exist_ok=True)
    (DIR_LOGOS / "config.xml").write_text(
        config_xml(logos, "Generado por scripts/graficos_clubes.py. No lo edites a mano."),
        encoding="utf-8")
    (DIR_KITS / "config.xml").write_text(
        config_xml(kits, "Generado por scripts/graficos_clubes.py. No lo edites a mano."),
        encoding="utf-8")
    return len(logos) // 3


def main():
    uniformes = leer_csv(CSV_UNIFORMES)
    escudos = leer_csv(CSV_ESCUDOS)
    slug_por_club = {e["club"]: slug_de(e) for e in escudos}
    faltan = sorted({u["club"] for u in uniformes} - set(slug_por_club))
    if faltan:
        raise SystemExit(f"Estos clubes no están en la hoja de escudos: {faltan}")

    escribir_xlsx(uniformes, escudos)
    escribir_kits(uniformes, slug_por_club)
    chicos = escudos_chicos(escudos)
    con_id = escribir_configs(escudos)

    sin_png = [e["club"] for e in escudos if not (DIR_LOGOS / e["archivo_grande"]).exists()]
    sin_id = [e["club"] for e in escudos if not e["id_fm"].strip()]
    print(f"Hoja de colores: {XLSX.relative_to(RAIZ)}")
    print(f"Kits 2D: {len(uniformes)} en {DIR_KITS.relative_to(RAIZ)}")
    if chicos:
        print(f"Escudos chicos generados: {', '.join(chicos)}")
    print(f"config.xml: {con_id} de {len(escudos)} clubes con ID de FM")
    print(f"Escudos por conseguir ({len(sin_png)}): {', '.join(sin_png) or 'ninguno'}")
    print(f"IDs por poner ({len(sin_id)}): {', '.join(sin_id) or 'ninguno'}")


if __name__ == "__main__":
    main()
