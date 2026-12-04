"""
Agrega la apariencia física de las leyendas a la plantilla.

Lee y reescribe:
    data/Liga MX Leyendas - Plantillas.csv
    data/Liga MX Leyendas - Plantillas.xlsx   (hoja "Plantillas")

Columnas nuevas (son los campos de apariencia del Pre-Game Editor de FM):
    etnia                 Ethnicity del editor (ver ETNIAS abajo)
    tono_piel             Skin Tone, 1 (muy claro) a 20 (muy oscuro)
    color_pelo            Hair Colour: rubio, castaño claro, castaño oscuro,
                          negro, pelirrojo, gris
    largo_pelo            Hair Length: calvo, corto, medio, largo
    confianza_apariencia  Media = lo recuerdo con cierta seguridad
                          Baja  = jugador antiguo u oscuro: revísalo con una foto

Cómo funciona (la idea en 3 pasos):
  1. La tabla APARIENCIA de abajo tiene una línea por jugador con códigos
     cortos (H|8|Ne|Co) para que sea fácil de leer y corregir.
  2. Los diccionarios ETNIAS, PELO y LARGO traducen cada código al texto final.
  3. Se une con la plantilla por nombre (un "join" como en pandas/SQL) y
     se escriben las 5 columnas nuevas en el CSV y en el Excel.

Es idempotente: si lo corres dos veces, el resultado es el mismo
(si las columnas ya existen, las sobrescribe en lugar de duplicarlas).

Uso (desde la raíz del repo):
    python scripts/agregar_apariencia.py
"""

import csv
from copy import copy
from pathlib import Path

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

RAIZ = Path(__file__).resolve().parent.parent
CSV = RAIZ / "data" / "Liga MX Leyendas - Plantillas.csv"
XLSX = RAIZ / "data" / "Liga MX Leyendas - Plantillas.xlsx"

# Código -> texto. Entre paréntesis, cómo aparece en el editor de FM en inglés.
ETNIAS = {
    "H": "Mediterráneo/Hispano",    # Mediterranean/Hispanic
    "A": "Africano/Caribeño",       # African/Caribbean
    "M": "Mestizo (blanco/negro)",  # Mixed Race (White/Black)
    "N": "Europeo del norte",       # Northern European
    "I": "Indígena americano",      # Native American
}
PELO = {
    "Ru": "rubio",           # Blond
    "CC": "castaño claro",   # Light Brown
    "CO": "castaño oscuro",  # Dark Brown
    "Ne": "negro",           # Black
    "Pe": "pelirrojo",       # Red
    "Gr": "gris",            # Grey
}
LARGO = {"Ca": "calvo", "Co": "corto", "Me": "medio", "La": "largo"}

# Notas para casos especiales (se agregan a la columna de confianza)
NOTAS = {
    "Luis Hernández": "Media (rubio teñido, su imagen de los 90)",
    "Antônio Carlos Santos": "Media (le apodaban 'el Negro Santos')",
    "Juninho": "Media (Anselmo Vendrechovski, bisabuelos polacos)",
    "Osmar Donizete": "Media ('Donizete Pantera', afrobrasileño)",
    "Raymundo 'Pelón' González": "Media (calvo, de ahí el apodo)",
}

# nombre | etnia | tono 1-20 | color pelo | largo | "?" si hay que revisar
# Basado en cómo se veían en su época de leyenda (columna "prime").
APARIENCIA = """
Guillermo Ochoa|H|6|CO|La|
Héctor Miguel Zelada|H|5|CO|Me|?
Adrián Chávez|H|8|Ne|Co|
Mario Trejo|H|9|Ne|Me|?
Paul Aguilar|H|9|Ne|Co|
Kevin Álvarez|H|8|Ne|Co|
Alfredo Tena|H|8|Ne|Me|
Duilio Davino|H|5|CO|Co|
Isaac Terrazas|H|9|Ne|Co|
Miguel Layún|H|5|CO|Co|
Pável Pardo|H|7|Ne|Co|
Germán Villa|H|8|Ne|Co|
Cristóbal Ortega|H|9|Ne|Me|
Antônio Carlos Santos|A|16|Ne|Co|
Carlos Reinoso|H|6|Ne|Me|
Cuauhtémoc Blanco|H|10|Ne|Co|
Luis Roberto Alves 'Zague'|M|13|Ne|Co|
Enrique Borja|H|7|Ne|Me|
Salvador Cabañas|H|9|Ne|Co|
François Omam-Biyik|A|18|Ne|Co|
Christian 'Chucho' Benítez|A|17|Ne|Co|
Ignacio Calderón|H|8|Ne|Co|?
Jaime 'Tubo' Gómez|H|8|Ne|Co|?
José 'Jamaicón' Villegas|H|12|Ne|Co|?
Guillermo Sepúlveda|H|8|Ne|Co|?
Arturo Chaires|H|8|Ne|Co|?
Fernando Quirarte|H|7|Ne|Me|
Héctor Reynoso|H|8|Ne|Co|
Carlos Salcido|H|9|Ne|Co|
Alberto Coyote|H|9|Ne|Co|
Francisco 'Pancho' Flores|H|8|Ne|Co|?
Benjamín Galindo|H|5|CO|Me|
José Manuel 'Chepo' de la Torre|H|6|Ne|Me|
Ramón Ramírez|H|9|Ne|Me|
Ramón Morales|H|7|Ne|Co|
Isidoro Díaz|H|8|Ne|Co|?
Salvador Reyes|H|8|Ne|Co|?
Héctor Hernández|H|8|Ne|Co|?
Omar Bravo|H|8|Ne|Co|
Javier 'Chicharito' Hernández|H|6|CO|Co|
Adolfo 'Bofo' Bautista|H|9|Ne|Me|
Miguel Marín|H|5|CO|Me|?
Óscar 'Conejo' Pérez|H|9|Ne|Co|
Jesús Corona|H|7|Ne|Co|
Ricardo Osorio|H|8|Ne|Co|
Alberto Quintano|H|5|CO|Me|?
Javier Guzmán|H|8|Ne|Me|?
Juan Reynoso|H|9|Ne|Co|
Melvin Brown|M|15|Ne|Co|
Julio César Domínguez|H|9|Ne|Co|
Gerardo Torrado|H|6|Ne|Co|
Luis Romo|H|8|Ne|Co|
Héctor Pulido|H|8|Ne|Me|?
Fernando Bustos|H|7|Ne|Me|?
Christian 'Chaco' Giménez|H|4|CO|Co|
Francisco 'Paco' Palencia|H|6|Ne|Me|
César 'Chelito' Delgado|H|5|CO|Me|
Carlos Hermosillo|H|6|Ne|Me|
Horacio López Salgado|H|8|Ne|Me|?
Octavio Muciño|H|8|Ne|Me|?
Jonathan 'Cabecita' Rodríguez|H|6|CO|Co|
Jorge Campos|H|10|Ne|La|
Sergio Bernal|H|8|Ne|Co|
Alejandro Palacios|H|7|Ne|Co|
Arturo Vázquez Ayala|H|7|Ne|Me|?
Claudio Suárez|H|9|Ne|Co|
Raúl Servín|H|7|Ne|Me|?
Joaquín Beltrán|H|7|Ne|Co|
Darío Verón|H|9|Ne|Co|
Félix Cruz|H|8|Ne|Me|?
Miguel España|H|6|Ne|Me|
Israel Castro|H|8|Ne|Co|
Leonardo Cuéllar|H|6|Ne|La|
Manuel Negrete|H|7|Ne|Me|
Jaime Lozano|H|6|Ne|Co|
Hugo Sánchez|H|7|Ne|Me|
Evanivaldo Castro 'Cabinho'|H|8|Ne|Me|?
Luis García|H|5|CO|Co|
Luis Flores|H|7|Ne|Me|?
Bruno Marioni|H|4|CO|Me|?
Francisco 'Kikín' Fonseca|H|9|Ne|Co|
Hernán Cristante|H|4|CO|Co|?
Alfredo Talavera|H|8|Ne|Co|
Salvador Carmona|H|7|Ne|Co|
Paulo da Silva|H|8|Ne|Co|
José Manuel Cruzalta|H|8|Ne|Co|
Edgar Dueñas|H|9|Ne|Co|
Walter Gassire|H|5|CO|Me|?
Antonio Naelson 'Sinha'|M|12|Ne|Co|?
Vicente Sánchez|H|6|Ne|Co|
Carlos Esquivel|H|9|Ne|Co|
Carlos María Morales|H|5|CO|Co|?
Alexis Vega|H|8|Ne|Co|
Vicente Pereda|H|8|Ne|Co|?
Amaury Epaminondas|H|6|Ne|Co|?
Ítalo Estupiñán|A|17|Ne|Me|
José Saturnino Cardozo|H|9|Ne|Co|
José Manuel Abundis|H|8|Ne|Co|
Héctor Mancilla|H|9|Ne|Co|
Paulinho|H|5|CO|Co|
Nahuel Guzmán|H|5|CO|La|
Enrique Palos|H|8|Ne|Co|
Israel Jiménez|H|8|Ne|Co|
Osvaldo Batocletti|H|4|CO|Me|?
Hugo Ayala|H|8|Ne|Co|
Juninho|H|4|CO|Co|
Jorge Torres Nilo|H|8|Ne|Co|
Guido Pizarro|H|4|CO|Co|
Rafael Carioca|A|15|Ne|Co|
Jesús Dueñas|H|9|Ne|Co|
Tomás Boy|H|5|CO|Me|
Lucas Lobos|H|4|CC|Me|?
Walter Gaitán|H|5|CO|Me|?
Javier Aquino|H|10|Ne|Co|
Damián Álvarez|H|5|CO|Co|?
Gerónimo Barbadillo|A|16|Ne|Me|
André-Pierre Gignac|H|6|CO|Co|
Eduardo Vargas|H|8|Ne|Co|
Enner Valencia|A|17|Ne|Co|
Jonathan Orozco|H|7|Ne|Co|
Esteban Andrada|H|4|CO|Co|
Severo Meza|H|9|Ne|Co|
José María Basanta|H|4|CO|Me|
Hiram Mier|H|7|Ne|Co|
Nicolás Sánchez|H|4|CO|Co|?
Sebastián Vegas|H|4|CO|Co|
Jesús Gallardo|H|9|Ne|Co|
Luis Ernesto Pérez|H|8|Ne|Co|
Carlos Sánchez|H|7|Ne|Co|
Neri Cardozo|H|6|Ne|Me|
Maximiliano Meza|H|6|CO|Co|
Jesús Arellano|H|8|Ne|Co|
Sergio Verdirame|H|5|CO|Me|?
Francisco Javier 'Abuelo' Cruz|H|8|Ne|Me|?
Guillermo Franco|H|6|CO|Me|?
Humberto 'Chupete' Suazo|H|8|Ne|Co|
Aldo de Nigris|H|5|CO|Co|
Rogelio Funes Mori|H|5|CO|Co|
Antonio Carbajal|H|6|Ne|Co|?
William Yarbrough|H|4|CO|Co|
Fernando Navarro|H|8|Ne|Co|
Ignacio 'Nacho' González|H|4|CO|Co|
Stiven Barreiro|A|17|Ne|Co|
William Tesillo|A|16|Ne|Co|
Edwin Hernández|H|8|Ne|Co|
José Juan Vázquez|H|9|Ne|Co|
Carlos Peña|H|6|CO|Co|
Milton 'Tita' Queiroz|M|14|Ne|Co|?
Luis 'Chapo' Montes|H|9|Ne|Co|
Elías Hernández|H|9|Ne|Co|
Ángel Mena|A|16|Ne|Co|
Joel Campbell|A|16|Ne|Co|
Jean Meneses|H|8|Ne|Co|
Adalberto 'Dumbo' López|H|8|Ne|Co|?
Marcos Aurelio|H|5|Ne|Co|?
Mauro Boselli|H|5|CO|Co|
Oswaldo Sánchez|H|8|Ne|Co|
Agustín Marchesín|H|4|CO|Co|
José Abella|H|8|Ne|Co|
Felipe Baloy|A|17|Ne|Co|
Carlos Izquierdoz|H|4|CO|Co|
Néstor Araujo|H|7|Ne|Co|
Rafael Figueroa|H|8|Ne|Co|
Jorge Villafaña|H|8|Ne|Co|
Ulises Rivas|H|9|Ne|Co|
Juan Pablo Rodríguez|H|6|Ne|Co|
Daniel Ludueña|H|5|CO|Co|?
Brian Lozano|H|6|CO|Co|
Carlos Darwin Quintero|A|17|Ne|Co|
Jared Borgetti|H|6|Ne|Co|
Oribe Peralta|H|9|Ne|Co|
Matías Vuoso|H|5|CO|Me|?
Djaniny Tavares|A|17|Ne|Co|
Pedro Muñoz|H|8|Ne|Co|?
Rodrigo 'Pony' Ruiz|H|6|Ne|Me|?
Miguel Calero|M|14|Ne|Co|?
Óscar Ustari|H|4|CO|Co|
Leobardo López|H|8|Ne|Co|
Aquivaldo Mosquera|A|18|Ne|Co|
Óscar Murillo|A|17|Ne|Co|
Gustavo Cabral|H|5|CO|Co|
Fausto Pinto|H|8|Ne|Co|
Jaime Correa|H|8|Ne|Co|
Gabriel Caballero|H|5|CO|Co|
Erick Gutiérrez|H|8|Ne|Co|
Andrés Chitiva|H|7|Ne|Co|?
Damián Manso|H|5|CO|Me|?
Víctor Guzmán|H|7|Ne|Co|
Cesáreo Victorino|H|10|Ne|Co|
Hirving 'Chucky' Lozano|H|8|Ne|Co|
Juan Carlos Cacho|H|8|Ne|Co|
Franco Jara|H|5|CO|Co|
Salomón Rondón|M|13|Ne|Co|
Nicolás Navarro|H|5|CO|Me|?
Gregorio 'Goyo' Cortez|H|8|Ne|Me|?
Octavio Becerril|H|8|Ne|Co|?
Ignacio Ambriz|H|7|Ne|Co|
Eduardo Vilches|H|5|CO|Co|?
Pablo Quatrocchi|H|4|CO|Co|?
Sergio Almaguer|H|8|Ne|Co|
Alberto García Aspe|H|6|Ne|Co|
Álex Aguinaga|H|7|Ne|La|
Sergio 'Ratón' Zárate|H|4|CO|Me|?
José María 'Chema' Higareda|H|8|Ne|Co|?
Horacio Casarín|H|6|Ne|Co|?
Hilario López|H|8|Ne|Co|?
Julio Lores|H|9|Ne|Co|?
Luis Hernández|H|6|Ru|La|
Ricardo Peláez|H|5|CO|Me|
Ivo Basay|H|7|Ne|Me|?
Julio María Palleiro|H|5|CO|Co|?
Agustín Delgado|A|18|Ne|Co|
Víctor Lojero|H|8|Ne|Co|
Ricardo La Volpe|H|4|CO|Me|
Félix Fernández|H|5|CO|Me|?
Federico Vilar|H|4|CO|Co|
Miguel 'Piojo' Herrera|H|6|Ne|Me|
Raúl 'Potro' Gutiérrez|H|6|Ne|Me|
Javier Muñoz Mustafá|H|5|CO|Co|
José Guadalupe Cruz|H|8|Ne|Co|?
Wilson Graniolatti|H|4|CO|Me|?
Guillermo Cantú|H|4|CO|Me|?
Gabriel Pereyra|H|5|CO|Co|
Pedro Massacessi|H|4|CO|Me|?
Christian Bermúdez|H|7|Ne|Co|
Martí Ventolrà|H|4|CO|Co|?
Juan Carreño|H|8|Ne|Co|?
Luis Miguel Salvador|H|7|Ne|Me|?
Daniel Guzmán|H|8|Ne|Me|?
Giancarlo Maldonado|H|6|Ne|Co|
Bernardo 'Manolete' Hernández|H|8|Ne|Co|?
Alberto 'Caballo' Mendoza|H|8|Ne|Co|?
Clemente Ovalle|H|9|Ne|Co|
Sebastián 'Chileno' González|H|7|Ne|Co|
Camilo Vargas|H|8|Ne|Co|
Héctor Brambila|H|7|Ne|Me|?
Luis Reyes|H|8|Ne|Co|
Mario Méndez|H|8|Ne|Co|
Rafael Márquez|H|6|Ne|Co|
Anderson Santamaría|H|8|Ne|Co|
Hugo Nervo|H|5|CO|Co|
Jesús Angulo|H|8|Ne|Co|
Omar Briceño|H|8|Ne|Co|?
Aldo Rocha|H|8|Ne|Co|
Jeremy Márquez|H|6|CO|Co|
Diego Barbosa|H|8|Ne|Co|
Miguel Zepeda|H|7|Ne|Co|
Juan Carlos Medina|H|7|Ne|Co|
Daniel Osorno|H|7|Ne|Me|
Julián Quiñones|A|17|Ne|Co|
Andrés Guardado|H|6|CO|Co|
Julio Furch|H|5|CO|Co|
Edwin Cubero|H|8|Ne|Co|?
Hugo Norberto Castillo|H|6|CO|Co|?
Pablo Larios|H|7|Ne|Me|
Jorge Villalpando|H|8|Ne|Co|
Arturo Álvarez|H|8|Ne|Me|?
Roberto Ruiz Esparza|H|5|CO|Me|?
Maximiliano Perg|H|4|CO|Co|
Arturo 'Mango' Orozco|H|8|Ne|Me|?
Eduardo Fuentes|H|8|Ne|Me|?
Brayan Angulo|A|17|Ne|Co|
Joaquín Velázquez|H|8|Ne|Co|?
Luis Miguel Noriega|H|7|Ne|Co|
Marcelino Bernal|H|8|Ne|Me|
Jorge Aravena|H|6|Ne|Me|
Muricy Ramalho|H|5|CO|Me|?
Julio César 'Romerito' Romero|H|8|Ne|Me|?
Paul René Moreno|H|7|Ne|Me|?
Carlos Muñoz Cobo|H|4|CO|Co|
Álvaro Fabián González|H|5|CO|Co|?
Carlos Poblete|H|6|Ne|Me|?
Matías Alustiza|H|4|CO|Co|
Lucas Cavallini|H|4|CO|Co|
Silvio Fogel|H|5|CO|Me|?
Ricardo Álvarez|H|8|Ne|Co|?
Ángel Comizzo|H|4|CO|Me|
Miguel Fuentes|H|8|Ne|Co|?
Joel Huiqui|H|9|Ne|Co|
Darío Franco|H|5|CO|Co|?
Mario Ruiz|H|7|Ne|Co|?
Carlos Adrián Morales|H|7|Ne|Co|
Jorge Almirón|H|4|CO|Me|?
Claudio da Silva 'Claudinho'|M|13|Ne|Co|?
Diego Valdés|H|7|Ne|Co|
Hugo Droguett|H|7|Ne|Co|
Marco Antonio 'Fantasma' Figueroa|H|7|Ne|Me|
Carlos Miloc|H|4|CO|Co|?
Alex Fernandes|M|12|Ne|Co|?
Miguel Sabah|H|8|Ne|Co|
Luis Gabriel Rey|H|7|Ne|Co|
Rafael Márquez Lugo|H|7|Ne|Co|
Raúl Ruidíaz|H|9|Ne|Co|
Heriberto Morales|H|8|Ne|Co|?
Mario 'Mudo' Juárez|H|8|Ne|Co|?
Carlos Briones|H|8|Ne|Co|?
Alan Cruz|H|8|Ne|Co|?
Marcelo Gonçalves|H|7|Ne|Co|?
José Luis Salgado|H|8|Ne|Co|?
Markus López|H|7|Ne|Co|?
Mauricio Gómez|H|8|Ne|Co|?
Héctor Vicente Enríquez|H|8|Ne|Co|?
Jaime Ordiales|H|5|CO|Me|?
Mauricio Gallaga|H|8|Ne|Co|?
Porfirio Jiménez|H|8|Ne|Co|?
Javier Hernández Gutiérrez|H|6|Ne|Me|
Juan Carlos Leaño|H|4|CO|Co|
Eustacio Rizo|H|8|Ne|Co|?
Osmar Donizete|A|17|Ne|Co|
Edson Zwaricz|H|4|CO|Co|?
Claudio Morena|H|5|CO|Me|?
Hugo Enrique Kiese|H|7|Ne|Me|?
Miguel Ángel Gamboa|H|7|Ne|Me|?
Sebastián Abreu|H|6|Ne|Me|
Reinaldo Navia|H|7|Ne|Co|
Adolfo Ríos|H|7|Ne|Co|
René Higuita|H|10|Ne|La|
Alexis Mendoza|A|17|Ne|Co|
Salustiano Candia|H|8|Ne|Co|
Sindey Balderas|H|8|Ne|Co|
Leonel Álvarez|H|7|Ne|La|
John Javier Restrepo|H|8|Ne|Co|?
Gustavo Gaytán|H|8|Ne|Co|?
José Mari Bakero|H|4|CO|Co|
Luis 'Pirata' de la Fuente|H|6|Ne|Co|?
Daniel Villalva|H|5|CO|Co|
Jorge Enrico|H|5|Ne|Co|?
Julio Ayllón|H|8|Ne|Co|?
José Luis 'Loco' Aussín|H|6|Ne|Co|?
Mariano Ubiracy|M|13|Ne|Co|?
Ricardo Brandón|H|5|CO|Me|?
Raymundo 'Pelón' González|H|8|Ne|Ca|
Jorge Comas|H|5|CO|La|?
Iván Valenciano|A|16|Ne|Co|
Gustavo Biscayzacú|H|5|CO|Co|?
Tiago Volpi|H|3|CO|Co|
José Guadalupe Martínez|H|8|Ne|Co|?
Antonio Valencia|A|17|Ne|Co|
Jaime Gómez Valencia|H|8|Ne|Co|
Miguel Ángel Martínez|H|8|Ne|Co|
Jonathan Bornstein|H|4|CO|Co|
William da Silva|M|13|Ne|Co|?
Rubén Omar Romano|H|5|CO|Me|
Sergio Bueno|H|6|Ne|Me|?
George Corral|H|6|Ne|Co|
Ronaldinho|M|14|Ne|La|
Yerson Candelo|A|17|Ne|Co|
Edgar Benítez|H|9|Ne|Co|
Danilinho|M|13|Ne|Co|
Emanuel Villa|H|5|CO|Co|
Camilo Sanvezzo|H|6|Ne|Co|
Mauro Gerk|H|4|CO|Co|?
Ángel Sepúlveda|H|9|Ne|Co|
"""

COLUMNAS = ["etnia", "tono_piel", "color_pelo", "largo_pelo", "confianza_apariencia"]
ENCABEZADOS_XLSX = ["Etnia (FM)", "Tono de piel (1-20)", "Color de pelo",
                    "Largo de pelo", "Confianza apariencia"]
ANCHOS_XLSX = [24, 12, 16, 13, 20]


def leer_apariencia():
    """Convierte la tabla de texto en {nombre: {columna: valor}}."""
    resultado = {}
    for linea in APARIENCIA.strip().splitlines():
        nombre, etnia, tono, pelo, largo, duda = linea.split("|")
        tono = int(tono)
        assert 1 <= tono <= 20, f"Tono fuera de rango: {nombre}"
        confianza = "Baja" if duda == "?" else "Media"
        resultado[nombre] = {
            "etnia": ETNIAS[etnia],
            "tono_piel": tono,
            "color_pelo": PELO[pelo],
            "largo_pelo": LARGO[largo],
            "confianza_apariencia": NOTAS.get(nombre, confianza),
        }
    return resultado


def actualizar_csv(apariencia):
    with open(CSV, encoding="utf-8", newline="") as f:
        lector = csv.DictReader(f)
        campos = [c for c in lector.fieldnames if c not in COLUMNAS] + COLUMNAS
        filas = list(lector)

    faltan = [f["nombre"] for f in filas if f["nombre"] not in apariencia]
    sobran = set(apariencia) - {f["nombre"] for f in filas}
    assert not faltan and not sobran, f"Faltan: {faltan} / Sobran: {sobran}"

    for fila in filas:
        fila.update(apariencia[fila["nombre"]])

    with open(CSV, "w", encoding="utf-8", newline="") as f:
        escritor = csv.DictWriter(f, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(filas)
    return filas


def actualizar_xlsx(apariencia):
    wb = openpyxl.load_workbook(XLSX)
    ws = wb["Plantillas"]
    encabezados = [c.value for c in ws[1]]

    # Si ya existen, reutiliza sus columnas; si no, van al final.
    if ENCABEZADOS_XLSX[0] in encabezados:
        primera = encabezados.index(ENCABEZADOS_XLSX[0]) + 1
    else:
        primera = len(encabezados) + 1

    modelo = ws.cell(1, 1)  # copia el estilo del encabezado existente
    amarillo = PatternFill("solid", fgColor="FFF2CC")
    for i, (titulo, ancho) in enumerate(zip(ENCABEZADOS_XLSX, ANCHOS_XLSX)):
        col = primera + i
        celda = ws.cell(1, col, titulo)
        celda.font = copy(modelo.font)
        celda.fill = copy(modelo.fill)
        celda.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        ws.column_dimensions[celda.column_letter].width = ancho

    for fila in range(2, ws.max_row + 1):
        nombre = ws.cell(fila, 1).value
        datos = apariencia[nombre]
        revisar = datos["confianza_apariencia"] == "Baja"
        for i, clave in enumerate(COLUMNAS):
            celda = ws.cell(fila, primera + i, datos[clave])
            if clave == "tono_piel":
                celda.alignment = Alignment(horizontal="center")
            # Quita el amarillo si ya se revisó (el script es idempotente)
            celda.fill = amarillo if revisar else PatternFill(fill_type=None)

    # Listas desplegables para que corregir sea elegir, no escribir.
    ultima = ws.max_row
    letra = lambda i: ws.cell(1, primera + i).column_letter
    ws.data_validations.dataValidation = []
    listas = [
        (0, list(ETNIAS.values())),
        (2, list(PELO.values())),
        (3, list(LARGO.values())),
        (4, ["Media", "Baja", "Alta"]),
    ]
    for i, opciones in listas:
        dv = DataValidation(type="list", formula1='"' + ",".join(opciones) + '"',
                            allow_blank=True)
        dv.add(f"{letra(i)}2:{letra(i)}{ultima}")
        ws.add_data_validation(dv)
    tono = DataValidation(type="whole", operator="between", formula1="1", formula2="20")
    tono.add(f"{letra(1)}2:{letra(1)}{ultima}")
    ws.add_data_validation(tono)

    ws.auto_filter.ref = f"A1:{letra(len(COLUMNAS) - 1)}{ultima}"

    # Nota en la hoja Léeme (solo una vez)
    leeme = wb["Léeme"]
    textos = [c.value for c in leeme["A"]]
    nota = ("• Apariencia (columnas N-R): etnia, tono de piel 1-20, color y largo de pelo "
            "para el editor de FM. Celdas amarillas = revisar con una foto.")
    if nota not in textos:
        leeme.cell(leeme.max_row + 2, 1, "Apariencia física").font = Font(bold=True)
        leeme.cell(leeme.max_row + 1, 1, nota)

    wb.save(XLSX)


def main():
    apariencia = leer_apariencia()
    filas = actualizar_csv(apariencia)
    actualizar_xlsx(apariencia)

    bajas = sum(1 for f in filas if f["confianza_apariencia"] == "Baja")
    print(f"Listo: {len(filas)} jugadores con apariencia; {bajas} para revisar con foto.")


if __name__ == "__main__":
    main()
