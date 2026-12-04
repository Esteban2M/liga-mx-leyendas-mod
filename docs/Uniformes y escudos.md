# Uniformes y escudos: cómo copiarlos al juego

Fase 7 del plan. Son 5 pasos cortos. **Haz uno por sesión** y márcalo.

Lo que ya está listo en el repo:

| Archivo | Para qué |
| --- | --- |
| [data/Liga MX Leyendas - Uniformes.xlsx](../data/Liga%20MX%20Leyendas%20-%20Uniformes.xlsx) | Colores de local, visita y portero de los 18 clubes. Cada celda está pintada de su color y trae el HEX y el RGB |
| [data/Liga MX Leyendas - Escudos.csv](../data/Liga%20MX%20Leyendas%20-%20Escudos.csv) | Qué escudo buscar de cada club, con qué nombre guardarlo y dónde poner su ID |
| `graphics/kits/` | 54 kits 2D sencillos (solo colores y patrón), ya hechos por el script |
| [scripts/graficos_clubes.py](../scripts/graficos_clubes.py) | Genera el Excel, los kits 2D, los escudos chicos y los dos `config.xml` |

Antes de empezar: los clubes tienen que existir en el editor (Fase 3). Los colores puedes copiarlos mientras capturas cada club.

---

## Paso 1. Colores de un club en el editor (10 min por club)

Esto es lo que se ve en el partido 3D. Hazlo con 1 club primero (el América) y prueba.

1. Abre el Pre-Game Editor y tu archivo `.fmf`.
2. Busca el club y entra a su pestaña **Kits** (en algunas versiones está dentro de **Details**).
3. Si el club trae la casilla **Allow Licensed Kits** (o "Usar kits con licencia"), quítala. Si no, el juego ignora tus colores.
4. Abre el Excel en la hoja **Uniformes** y filtra por el club. Vas a ver 3 filas: Local, Visita y Portero.
5. Para cada fila, agrega un kit con **Add** y llénalo así:

| En el editor (nombre aproximado) | Columna del Excel |
| --- | --- |
| Type / Kit Type: Home, Away o Goalkeeper | `uniforme` (Local = Home, Visita = Away, Portero = Goalkeeper) |
| Kit: Shirt | (camiseta) |
| Design / Style | `diseno_fm` (Plain, Vertical Stripes o Sash) |
| Background Colour | `camiseta_base_hex` |
| Foreground Colour | `camiseta_detalle_hex` (el color de las franjas) |
| Outline / Trim Colour | `ribete_hex` |
| Number Colour | `numero_hex` |
| Kit: Shorts, Background Colour | `short_hex` |
| Kit: Socks, Background Colour | `medias_hex` |

6. En el selector de color, pega el HEX (`#FFD100`). Si solo acepta números, usa el RGB que viene entre paréntesis (`255, 209, 0`).
7. Guarda.

**Prueba:** inicia una partida rápida, juega un amistoso con ese club y mira que los colores del 3D sean los de la hoja.

Los nombres de los campos pueden variar un poco en FM27. Si alguno no coincide, anótalo en la bitácora y lo ajusto en esta guía.

## Paso 2. Junta los escudos (1 sesión, unos 30 min)

1. Abre la hoja **Escudos** del Excel. Cada club tiene un enlace "buscar" con la búsqueda lista.
2. Busca un PNG **con fondo transparente** del escudo de esa época. Tip: sortitoutsi.net y fmscout.com tienen paquetes de logos de clubes mexicanos.
3. Guárdalo en `graphics/logos/` con el nombre exacto de la columna `archivo_grande`. Ejemplo: `lmxl-america.png`.
4. Tamaño: cuadrado, 180x180 o más grande. El chico (25x25) **no lo hagas**: lo genera el script.
5. Cambia `estado` a "Listo" en la hoja.

Si en una sesión solo consigues 6, está bien. Son 18 en total.

## Paso 3. Anota el ID de cada club (10 min)

El juego liga cada imagen al club por su número de ID. Los clubes nuevos reciben un ID al crearlos.

1. En el editor, abre cada club. Su ID sale como **Unique ID** en la pestaña de detalles.
   - También puedes verlo en el juego: Preferencias → Interfaz → activa "mostrar IDs en la barra de título" y abre el club.
2. Escríbelo en la columna `id_fm` de `data/Liga MX Leyendas - Escudos.csv`.

## Paso 4. Corre el script (2 min)

Desde la carpeta del repo:

```
python scripts/graficos_clubes.py
```

Hace esto solo:
- Crea los escudos chicos que falten.
- Escribe `graphics/logos/config.xml` y `graphics/kits/config.xml` con los IDs que pusiste.
- Te dice qué escudos y qué IDs siguen faltando.

Si cambias un color en el CSV, vuelve a correrlo: rehace el Excel y los kits 2D.

## Paso 5. Copia las carpetas al juego y prueba (15 min)

1. Copia `graphics/logos` y `graphics/kits` del repo a la carpeta de gráficos del juego:
   - Windows: `Documentos\Sports Interactive\Football Manager 2027\graphics\`
   - Mac: `~/Library/Application Support/Sports Interactive/Football Manager 2027/graphics/`
   - Si la carpeta `graphics` no existe, créala. Si la ruta de FM27 resulta distinta, anótala aquí.
2. Quedaría así:
   ```
   graphics/
     logos/  config.xml + lmxl-america.png + lmxl-america-chico.png + ...
     kits/   config.xml + lmxl-america-local.png + ...
   ```
3. En el juego: Preferencias → Interfaz → desmarca "usar caché" y marca "recargar skin al confirmar". Confirma.

**Prueba:** abre la pantalla del América. Si ves el escudo y los kits, la Fase 7 está lista para ese club.

Si no aparecen: revisa que el nombre del PNG sea igual al de la hoja (sin mayúsculas ni espacios), que el ID sea el correcto y que limpiaste la caché.

---

## Notas

- **Los kits 2D del repo son simples** (silueta con colores y patrón, sin marcas). Si quieres más detalle, reemplaza un PNG por uno mejor con el **mismo nombre** y listo.
- **Kit de portero 2D:** la ruta `kits/goalkeeper` no está confirmada en FM27. Si no se ve, no pasa nada: el 3D usa los colores del editor.
- **Confianza de los colores:** la columna `confianza` dice qué tan seguro es cada dato. Los de **Baja** (Morelia, Tecos visita y casi todos los porteros, que son inventados para que no choquen) conviene verlos con el enlace "ver fotos" antes de copiarlos.
- **Uso privado:** escudos y uniformes reales son marcas registradas. Para jugar en la oficina está bien, pero no subas los escudos a GitHub público ni a sitios de mods. Por eso `graphics/logos/*.png` ya está en el `.gitignore`: los escudos se quedan en tu computadora y los pasas a tus amigos por USB o una carpeta compartida privada.

Fuentes: [FM Scout, logos personalizados](https://www.fmscout.com/a-how-to-add-custom-logos-to-football-manager.html?pg=2), [FM Scout, archivos config.xml](https://www.fmscout.com/a-how-to-make-xml-config-files.html), [FM Scout, cambiar kits y "Allow Licensed Kits"](https://www.fmscout.com/q-34386-Kit-Changes.html), [Football Kit Archive, Tecos 1994-95](https://footballkitarchive.com/tecos-fc-1994-95-home-kit).
