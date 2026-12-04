# Guía completa: montar el mod Liga MX de Leyendas en FM27

4 de diciembre de 2026 · Para Football Manager 27 en PC (Steam o Epic)

Esta guía te lleva de "tengo el juego" a "jugamos una jornada en la oficina". Sigue las fases del [Plan v1](Plan%20v1%20-%20Mod%20Liga%20MX%20de%20Leyendas.md) y del [PROGRESO](../PROGRESO.md), pero aquí está el **cómo**, clic por clic.

## Cómo usar esta guía (léelo una vez)

- **Una sesión = un bloque de 15 a 30 minutos.** Cada fase está partida en sesiones. Pon un temporizador. Al sonar, terminas la casilla en la que vas y paras.
- **Cada sesión termina con una prueba ✅.** Si la prueba pasa, márcala en `PROGRESO.md` y anota una línea en la bitácora. Si no pasa, ve a la sección 🆘 de esa fase.
- **No saltes fases del Bloque A.** De la 6 en adelante puedes cambiar el orden.
- **Guarda siempre con versión** (`LigaMXLeyendas_v01.fmf`, `v02`…). Si algo se rompe, regresas al anterior y no pierdes nada.
- **Los nombres de menús están en inglés** porque el editor viene así. Si en FM27 algún botón se llama un poco distinto, usa la caja de búsqueda del editor o busca la palabra parecida. Lo que cambia entre versiones es el nombre del botón, no la idea.

### Mapa de todo el trabajo

| Fase | Qué haces | Sesiones aprox. | ¿Necesita el juego? |
| --- | --- | --- | --- |
| 0 | Instalar el editor y guardar un archivo vacío | 1 | Sí |
| 1 | Prueba mínima: 1 club con 5 leyendas | 2 | Sí |
| 2 | Revisar datos y generar las fichas de captura | 1 | No |
| 3 | Capturar las 18 plantillas | 18 a 36 (una por club) | Sí |
| 4 | Formato de liga | 2 | Sí |
| 5 | Árbitros | 2 | Sí |
| 6 | Un DT por club | 3 | Sí |
| 7 | Escudos y uniformes | ver su guía | Sí, para probar |
| 7b | Caras (opcional) | 2 | Sí, para probar |
| 8 | Interfaz (skin) | 1 a 2 | Sí |
| 9 | Paquete para la oficina y jornada de prueba | 2 | Sí |

### Tus archivos y para qué sirve cada uno

| Archivo | Qué tiene | Cuándo lo usas |
| --- | --- | --- |
| `data/Liga MX Leyendas - Plantillas.csv` | Los 353 jugadores: posición, nacionalidad, roles, rasgos y apariencia | Fuente de verdad. Si corriges algo, es aquí |
| `data/Liga MX Leyendas - Atributos FM.csv` | CA, PA, fecha de nacimiento y 47 atributos por jugador | Lo genera `scripts/calcular_atributos.py` |
| `data/Liga MX Leyendas - Arbitros.csv` | 27 árbitros con CA/PA y atributos | Fase 5 |
| `docs/fichas/` | **Una ficha por club**, con todo en el orden del editor | Fase 3: es lo único que tienes abierto al capturar |

---

## Fase 0. Instalar el editor y guardar un archivo vacío

⏱ 1 sesión de 20 min · 🎯 Que el juego cargue un archivo hecho por ti

1. Abre Steam → **Biblioteca**. En el filtro de arriba, activa **Herramientas** (Tools).
2. Busca **Football Manager 27 Pre-Game Editor** (puede salir como *Football Manager 2027 Editor*) e instálalo. Es gratis si tienes el juego. En Epic, búscalo en la tienda como *Football Manager 2027 Editor*.
3. Ábrelo. Te pide qué base de datos cargar: elige la **más reciente** (la de la última actualización del juego) y espera a que cargue. Tarda unos minutos la primera vez.
4. Sin cambiar nada, ve a **File → Save As** y guarda como `LigaMXLeyendas_v00.fmf`.
   - Se guarda en `Documentos\Sports Interactive\Football Manager 27\editor data\`. Si la carpeta `editor data` no existe, créala tú con ese nombre exacto.
5. Cierra el editor. Abre el juego → **New Career** (nueva partida).
6. En la pantalla de inicio de la partida busca **Database** (arriba a la derecha) → en **Editor Data Files** marca `LigaMXLeyendas_v00`.
7. Avanza hasta elegir ligas. No hace falta empezar a jugar.

✅ **Prueba:** tu archivo aparece en la lista de Editor Data Files y el juego avanza sin error.

🆘 **Si algo falla**
- *El archivo no aparece:* revisa que esté en `editor data` dentro de la carpeta de **Football Manager 27** (no la de 26).
- *Error de versión:* el editor y el juego no tienen la misma actualización. Actualiza ambos en Steam y vuelve a guardar.

📌 **Regla de oro desde hoy:** todos en la oficina deben tener FM27 con la misma actualización. Si el juego se actualiza a mitad del torneo, abre tu .fmf en el editor actualizado y guárdalo de nuevo.

---

## Fase 1. Prueba mínima: 1 club con 5 leyendas

⏱ 2 sesiones de 25 min · 🎯 Comprobar el camino completo con poco trabajo, y tomar 2 decisiones

### Sesión 1.1: decidir qué hacer con los clubes que no existen

La Liga MX de FM27 ya trae 18 clubes con su calendario armado. Lo más fácil y estable es **no crear una liga nueva**, sino **reemplazar** los clubes actuales que no están en tu torneo.

1. En el editor abre `LigaMXLeyendas_v00.fmf` y guárdalo como `v01`.
2. Ve a **Competitions** → busca **Liga MX** → mira la lista de clubes.
3. Compárala con tus 18. Los 14 "de siempre" ya están: América, Chivas (Guadalajara), Cruz Azul, Pumas UNAM, Toluca, Tigres, Monterrey, León, Santos Laguna, Pachuca, Necaxa, Atlas, Puebla y Querétaro. Atlante volvió a la Liga MX en el Apertura 2026 en lugar de Mazatlán ([Excélsior](https://www.excelsior.com.mx/deportes/oficial-atlante-celebra-regreso-liga-mx)), así que probablemente también esté.
4. Anota los clubes que **sobran** (lo normal: Tijuana, Juárez y San Luis, y Mazatlán si la base aún lo trae).
5. **Recomendación:** renombra cada club que sobra como uno de tus históricos. Ejemplo: Tijuana → Tecos UAG, Juárez → Tiburones Rojos de Veracruz, San Luis → Monarcas Morelia. Así conservas su lugar en la liga, el calendario y el estadio.

| Opción | Ventaja | Desventaja |
| --- | --- | --- |
| **Reemplazar (recomendada)** | La liga sigue funcionando sola; menos pasos | El club conserva el ID del club viejo (no importa para jugar) |
| Crear clubes nuevos | Quedan "limpios" | Tienes que meterlos a la liga y sacar a otros: más riesgo de romper el calendario |

Anota tu decisión en `PROGRESO.md` (sección Decisiones abiertas).

### Sesión 1.2: el club de prueba

Usa el **América** (su ficha es `docs/fichas/01 - America.md`).

1. **Vacía la plantilla actual.** Ve a **People**, usa el filtro por club = América, selecciona a todos los jugadores actuales y bórralos (**Delete**) o pásalos a otro club de la Liga de Expansión. Para la prueba, bórralos.
2. **Crea 5 leyendas.** En **People → Add → Player**. Toma los primeros 5 de la ficha y copia campo por campo (ver la tabla de abajo).
3. **Experimento importante:** a 2 de los 5 captúralos **solo con lo básico** (nombre, fecha, nación, club, CA, PA, posición) y **deja los atributos sin tocar**. A los otros 3 captúralos completos.
4. Guarda (`v01`). Carga en el juego como en la Fase 0 y entra a la plantilla del América.

✅ **Prueba:** los 5 aparecen en el América con su edad correcta (24 a 31 años) y su posición.

🔍 **Lo que tienes que ver:** ¿los 2 jugadores "solo básicos" tienen atributos razonables (el juego los generó) o salen en 1 y todo mal?
- Si el juego **sí** los genera bien → en la Fase 3 puedes capturar solo lo básico. Te ahorras como 70 % del tiempo.
- Si **no** → captura los atributos completos. Las fichas ya los traen.

Anota el resultado en `PROGRESO.md`.

💡 **Vía automática (por probar).** En la comunidad de sortitoutsi se menciona una herramienta para FM27, *Seer Forge*, que importaría clubes, jugadores y uniformes desde Excel directo a un `.fmf`. Todavía no está confirmado qué campos acepta ni si es gratis. Si la encuentras: baja su plantilla de Excel, pruébala solo con el América y, si funciona, armamos un script que pase tus CSV a ese formato. Si no funciona en una sesión, sigue con la captura manual de la Fase 3.

🆘 **Si algo falla**
- *Los jugadores salen sin club:* te faltó la pestaña **Contract** (club).
- *Salen con 40 años o más:* la fecha de inicio de FM27 no es la que usa el script. Abre `scripts/calcular_atributos.py`, cambia `FECHA_INICIO` por la fecha en que empieza tu partida, corre los scripts de la Fase 2 y recaptura.
- *No encuentras un campo de apariencia:* sáltalo. No impide jugar.

### Qué columna va en qué campo del editor

Ya no tienes que buscar columnas: las fichas de `docs/fichas/` vienen en este orden. Esta tabla es para que entiendas de dónde sale cada dato.

| Pestaña del editor | Campo | Columna de la hoja | Ejemplo |
| --- | --- | --- | --- |
| Details | First Name / Second Name | `nombre` (separado) | Guillermo / Ochoa |
| Details | Common Name | El apodo entre comillas en `nombre` | Chicharito |
| Details | Date of Birth | `fecha_nacimiento` (Atributos FM) | 1997-08-16 |
| Details | Nation | `nacionalidad` (traducido al inglés). Si tiene dos, la segunda va como segunda nacionalidad | Argentina / Mexico |
| Details | Ethnicity | `etnia` → *Mediterranean/Hispanic*, *African/Caribbean* o *Mixed Race (White/Black)* | |
| Details | Skin Tone | `tono_piel` (1 claro a 20 oscuro) | 8 |
| Details | Hair Colour | `color_pelo` → Black, Dark Brown, Light Brown, Blond | |
| Details | Hair Length | `largo_pelo` → Short, Medium, Long, Bald | |
| Contract | Club | `club` | América |
| General | Current Ability (CA) | `ca` (Atributos FM) | 149 |
| General | Potential Ability (PA) | `pa` (Atributos FM) | 150 |
| Positions | Cada posición, de 1 a 20 | `posiciones_fm`: *Natural* = 20, *Competente* = 12 | GK = 20 |
| Preferred Moves | Rasgos (Player Traits) | `rasgos` | Curls Ball |
| Attributes | Los 47 atributos | Columnas `Corners` … `Throwing` (Atributos FM) | |
| No se captura | — | `rol_con_balon` y `rol_sin_balon`: en FM los roles son de la táctica, no del jugador. Úsalos en la Fase 6 y en tu propia táctica | |
| No se captura | — | `prime`, `nivel`, `nota`, `confianza*`: son para ti | |

---

## Fase 2. Revisar datos y generar las fichas (sin el juego)

⏱ 1 sesión de 20 min · 🎯 Tener una ficha lista por club antes de capturar

1. Si cambiaste algo de la hoja de plantillas, vuelve a exportar a CSV.
2. En la raíz del repo, corre en este orden:

   ```bash
   python scripts/calcular_atributos.py
   python scripts/generar_fichas.py
   ```

3. El segundo script imprime cada club con su número de jugadores y porteros, y marca `<-- revisar` si alguno tiene menos de 18, más de 22 o menos de 2 porteros.
4. Abre una ficha (por ejemplo `docs/fichas/05 - Toluca.md`) y revisa que se lea bien.
5. `git add`, `git commit -m "Fichas de captura"` y `git push`.

✅ **Prueba:** hay 19 archivos en `docs/fichas/` (18 clubes + árbitros) y ningún club dice `<-- revisar`.

💡 Los pendientes de la hoja (73 roles en Baja, 126 apariencias con foto) **no bloquean** la captura. Si luego corriges a alguien, solo cambias ese jugador en el editor.

---

## Fase 3. Capturar las 18 plantillas

⏱ 1 o 2 sesiones de 30 min por club · 🎯 18 clubes con 18 a 22 jugadores y al menos 2 porteros

Si la vía automática de la Fase 1 funcionó, esta fase se vuelve: correr el script, importar, y revisar cada club con su ficha. Si no, sigue esta rutina.

**La rutina de cada sesión (siempre igual, para no pensar):**

1. Abre el último `.fmf` y guárdalo con el número siguiente (`v05` → `v06`).
2. Abre la ficha del club en `docs/fichas/`.
3. Si es la primera sesión de ese club:
   - Renombra el club si es histórico (pestaña **Details** del club: *Name*, *Short Name*, *Nickname*). Aprovecha y pon el nombre y capacidad del estadio si los sabes.
   - Borra o mueve la plantilla actual (como en la Fase 1).
4. Por cada jugador de la ficha: **People → Add → Player**, copia de arriba abajo y marca su casilla **Capturado** en la ficha.
5. Al sonar el temporizador, termina el jugador en el que vas, **guarda el .fmf** y haz commit de la ficha con las casillas marcadas.

✅ **Prueba de cada club:** en el editor el club tiene a todos los de su ficha. Cada 3 clubes, carga el `.fmf` en el juego y mira las plantillas.

✅ **Prueba de la fase:** los 18 clubes cargan en una partida nueva, cada uno con 18 a 22 jugadores y al menos 2 porteros. Actualiza "Clubes capturados: N de 18" en `PROGRESO.md`.

💡 **Trucos para ir más rápido**
- Captura primero los 2 porteros y los 11 titulares de cada club. Si te cansas, el club ya es jugable.
- Si la Fase 1 dijo que el juego genera atributos solo con CA/PA, salta las tablas de atributos y captura solo la primera tabla de cada jugador.
- Orden sugerido: el de las fichas (01 a 18). Los históricos están en medio para que no se te junten al final.

🆘 **Si algo falla**
- *El editor dice que hay jugadores con el mismo nombre:* es normal (por ejemplo, Rafael Márquez ya existe en la base). Crea uno nuevo, no edites el existente.
- *Un jugador no tiene posición clara en el juego:* revisa que su posición natural esté en 20.

---

## Fase 4. Formato de liga

⏱ 2 sesiones de 30 min · 🎯 Apertura y Clausura de 17 jornadas, liguilla de 8, sin descenso

El formato actual (AP2026): 18 equipos, 17 jornadas, los 8 primeros van directo a cuartos sin play-in, y no hay descenso ([Récord](https://www.record.com.mx/historia/liga-mx-liguilla-del-apertura-2026-al-momento-2026110904344240345), [La Razón](https://www.razon.com.mx/deportes/2026/07/15/oficial-el-ascenso-y-descenso-desaparecen-por-completo-en-la-liga-mx-y-expansion-mx/)). FM27 ya trae Apertura y Clausura, así que **solo ajustas lo que no cuadre**.

### Sesión 4.1: revisar y ajustar

1. Abre el `.fmf`, guarda con número nuevo.
2. **Competitions → Liga MX → Rules** (en algunas versiones el botón dice **Advanced Rules**). Verás las **Stages** (etapas): fase regular, play-in (si existe), cuartos, semifinales y final.
3. Revisa y cambia solo esto:
   - **Fase regular:** 18 equipos, todos contra todos a **una vuelta** (17 partidos).
   - **Play-in:** si existe una etapa de play-in o repechaje, quítala, y haz que cuartos tome a los **8 primeros** de la tabla.
   - **Cuartos, semis y final:** a **ida y vuelta** (*two legs*). Ojo: en la liguilla, si hay empate global avanza el mejor de la tabla. Si el editor no tiene esa opción, deja penales. No es grave.
   - **Descenso:** busca *relegation* o el número de equipos que descienden y ponlo en **0**. Revisa también que la Liga de Expansión no tenga ascenso a Liga MX.
4. Guarda.

### Sesión 4.2: simular

1. Carga el `.fmf` en una partida nueva. Elige solo México para que sea rápido.
2. Ponte de vacaciones (**Holiday**) hasta después de la final del Apertura.

✅ **Prueba:** viste 17 jornadas, una liguilla con 8 equipos, final de ida y vuelta, un campeón, y nadie descendió.

🆘 **Si algo falla**
- *La liguilla sale rara:* no edites más etapas. Deja la regla que trae el juego y anótalo para la v1.1. Que se pueda jugar importa más que que sea exacta.
- *Se rompió el calendario:* vuelve al `.fmf` anterior. Cambia una cosa a la vez y simula después de cada cambio.

---

## Fase 5. Árbitros

⏱ 2 sesiones de 25 min · 🎯 Los 27 árbitros en el juego

Ficha: `docs/fichas/19 - Arbitros.md`. La fecha de nacimiento está ajustada para que tengan 34 a 44 años, porque con la real varios tendrían más de 90 y el juego no los usaría.

1. **People → Add → Official** (en algunas versiones: *Add → Non-Player* y luego eliges *Official* como tipo).
2. Llena **Details**: nombre, fecha de nacimiento y nación de la ficha.
3. En **General**: CA y PA.
4. En **Attributes**: ventaja, disciplina, consistencia, partidos importantes, presión y físico. Los nombres en inglés de la ficha son aproximados; elige el más parecido.
5. Asígnalos a **México** y a la categoría de **primera división** (puede llamarse *Officiating Level*, *Category* o *Competition*). Sin esto no pitan en la Liga MX.
6. Haz 14 en la primera sesión y 13 en la segunda.

✅ **Prueba:** simula 2 jornadas y abre un partido: el árbitro es uno de los tuyos.

---

## Fase 6. Un DT por club

⏱ 3 sesiones de 25 min (6 clubes por sesión) · 🎯 Cada club manejado por la computadora juega con su estilo

1. Para cada club decide **formación** y **estilo** (por ejemplo: América 4-3-3 ofensivo, Toluca 4-4-2 de contragolpe). Usa los roles de las fichas (*con balón* y *sin balón*) como guía.
2. **People → Add → Non-Player** con trabajo de *Manager* (DT) en ese club. Puede ser el DT histórico del club.
3. En sus datos de entrenador pon la **formación preferida** y el **estilo táctico** (*Preferred Formation*, *Tactical Style* o parecido).
4. Si el club ya tiene un DT actual, cámbialo o bórralo.

✅ **Prueba:** simula unas jornadas y abre partidos de 3 clubes de la computadora: cada uno usa la formación que le pusiste.

💡 Esto solo afecta a los clubes que maneja la computadora. Cada amigo pone su propia táctica.

---

## Fase 7. Escudos y uniformes

Esta fase tiene su propia guía, con la hoja de colores y patrones de los 18 clubes, la lista de escudos por conseguir y un script que arma el `config.xml`: **[Uniformes y escudos](Uniformes%20y%20escudos.md)** (en el PR #8; si el enlace no abre, es que aún no se fusiona).

Lo que necesitas saber antes de empezar:

- Los **colores y el patrón** del uniforme (lo que se ve en el partido 3D) se ponen en el editor: club → pestaña **Kits**.
- Los **escudos** y los **kits en 2D** (lo que se ve en los menús) son archivos PNG en `Documentos\Sports Interactive\Football Manager 27\graphics\`, con un `config.xml` que liga cada imagen al **ID del club**.
- Haz los escudos **después** de la Fase 1, porque si creaste o renombraste clubes, necesitas su ID final.

✅ **Prueba:** los 18 escudos y kits se ven en la pantalla de cada club, y los colores en el partido 3D son los correctos.

---

## Fase 7b. Caras reales (opcional)

⏱ 2 sesiones de 20 min · 🎯 Que las leyendas se vean como ellos en los menús

⚠️ **Ve con calma aquí.** En FM26 hubo muchos reportes de que las caras **no se ven en jugadores creados en el editor** ([FM Scout](https://www.fmscout.com/q-34177-Faces-for-players-created-in-pregame-editor-not-working.html), [Steam](https://steamcommunity.com/app/3551340/discussions/0/691996029262842765/)). Por eso primero se prueba con **un solo jugador**. Si no sale, no pasa nada: la apariencia 3D que ya capturaste (etnia, piel y pelo) es el plan B.

### Sesión 7b.1: prueba con un jugador

1. En el juego: **Preferences** → busca "ID" → activa **Show Unique IDs in Title Bar**. Desactiva también **Use caching to decrease page loading times** y activa **Reload skin when confirming changes in Preferences**.
2. Abre el perfil de un jugador tuyo (por ejemplo Cuauhtémoc Blanco). Anota el número que sale junto a su nombre en la barra de título. Usa **ese** ID, no el del editor.
3. Consigue una foto cuadrada, recortada y con fondo transparente. Guárdala como `<ID>.png` (por ejemplo `2002041234.png`).
4. Ponla en `Documentos\Sports Interactive\Football Manager 27\graphics\caras\` junto con un `config.xml` así:

   ```xml
   <record>
     <boolean id="preload" value="false"/>
     <boolean id="amap" value="false"/>
     <list id="maps">
       <record from="2002041234" to="graphics/pictures/person/r-2002041234/portrait"/>
     </list>
   </record>
   ```

   El prefijo `r-` es el que reportan para jugadores creados en el editor. Si no funciona con `r-`, prueba sin él.
5. Cierra el juego por completo y vuelve a abrirlo.

✅ **Prueba:** Cuauhtémoc Blanco se ve con su foto.

🆘 *Si no sale:* prueba quitar la subcarpeta `caras` y poner el PNG y el `config.xml` directo en `graphics`. Si aun así no sale, anótalo para v1.1 y sigue. No le dediques más de 2 sesiones.

### Sesión 7b.2 en adelante (solo si la prueba pasó)

Repite con el resto, un club por sesión. Agrega una línea `<record …/>` por jugador. Guarda los PNG en `graphics/caras/` de tu copia del repo para no perderlos, pero **no los subas a GitHub**: el repositorio es público y las fotos tienen dueño (ya están ignorados en `.gitignore`).

---

## Fase 8. Interfaz (skin)

⏱ 1 o 2 sesiones · 🎯 Un toque mexicano, sin atorarte

1. Busca una skin para FM27 en [FM Scout](https://www.fmscout.com/c-fm27-skins.html) que tenga buena calificación y sea de la última actualización del juego.
2. Instálala siguiendo las instrucciones de su autor (suelen ir en `graphics` o usar un instalador).
3. Si la skin permite cambiar colores o un logo, pon verde, blanco y rojo, o el logo de la liga.

✅ **Prueba:** el juego abre con la skin y nada se ve roto.

💡 SI (los creadores del juego) dijo que FM27 no tiene soporte oficial para skins ni límites nuevos respecto a FM26 ([FM Scout](https://www.fmscout.com/a-what-we-know-about-football-manager-2027.html)). Si no sale a la primera, **pasa a v1.1 sin culpa**. El torneo no depende de esto.

---

## Fase 9. Paquete para la oficina y jornada de prueba

⏱ 2 sesiones · 🎯 Que un amigo instale todo solo, con una hoja

### Sesión 9.1: armar el paquete

1. Crea una carpeta `LigaMXLeyendas_v1` con:
   - `LigaMXLeyendas_vXX.fmf` (tu último archivo, renombrado como `LigaMXLeyendas_v1.fmf`)
   - `graphics/` con escudos, kits y caras (si salieron)
   - `LEEME.txt` (ver abajo)
2. Comprímela en un `.zip`.
3. Compártela solo por un canal privado de la oficina (carpeta compartida o chat interno). **No la subas a sitios públicos:** escudos, uniformes y nombres reales tienen dueño.

**Contenido del LEEME (cópialo y ajusta):**

```
LIGA MX DE LEYENDAS v1 · Para FM27 (actualización XX.X)

1. Descomprime el zip.
2. Copia LigaMXLeyendas_v1.fmf a:
   Documentos\Sports Interactive\Football Manager 27\editor data\
3. Copia la carpeta graphics a:
   Documentos\Sports Interactive\Football Manager 27\
   (si ya existe, acepta combinar carpetas)
4. Abre FM27 → Preferences → desactiva "Use caching..." → cierra y abre el juego.
5. New Career → Database (arriba a la derecha) → marca LigaMXLeyendas_v1.
6. Elige México y tu club.

Si no te aparece: revisa que tu FM27 esté actualizado a la misma versión.
```

### Sesión 9.2: jornada de prueba

1. Un amigo instala el paquete **solo con el LEEME**, sin que le ayudes. Si se atora, corrige el LEEME.
2. Arman una partida en línea (**Network Game**) con 2 o 3 personas. Juegan una jornada.

✅ **Prueba final:** la jornada se juega en línea sin errores y todos ven los mismos clubes y jugadores. 🎉 Marca la Fase 9 y el Bloque C.

---

## Cuando algo cambia después de entregar

| Si cambias… | Qué haces |
| --- | --- |
| Un jugador en la hoja | Corrígelo a mano en el editor, guarda nueva versión y reparte el `.fmf` |
| Varios atributos | Corre los 2 scripts de la Fase 2 y recaptura solo los afectados |
| Un escudo o una cara | Reparte solo la carpeta `graphics` |
| El juego se actualiza | Abre el `.fmf` en el editor actualizado, guarda como nueva versión y repártelo |

## Fuentes

Consultadas el 4 de diciembre de 2026:
[FM Scout, guía del Pre-Game Editor](https://www.fmscout.com/a-football-manager-pre-game-editor-guide.html?pg=1) ·
[Football Manager Blog, editor de FM26](https://www.footballmanagerblog.org/2025/11/football-manager-2026-pre-game-and-in-game-editor.html) ·
[FMRTE, instalar archivos .fmf](https://docs.fmrte.com/graphics-and-files/editor-data/) ·
[Passion4FM, carpetas de gráficos en FM26](https://www.passion4fm.com/?p=18759) ·
[FM Scout, caras de jugadores del editor](https://www.fmscout.com/q-34177-Faces-for-players-created-in-pregame-editor-not-working.html) ·
[Steam, caras con prefijo r-](https://steamcommunity.com/app/3551340/discussions/0/691996029262842765/) ·
[FM Scout, lo que se sabe de FM27](https://www.fmscout.com/a-what-we-know-about-football-manager-2027.html) ·
[Excélsior, regreso de Atlante](https://www.excelsior.com.mx/deportes/oficial-atlante-celebra-regreso-liga-mx) ·
[Récord, liguilla AP2026](https://www.record.com.mx/historia/liga-mx-liguilla-del-apertura-2026-al-momento-2026110904344240345) ·
[La Razón, fin del descenso](https://www.razon.com.mx/deportes/2026/07/15/oficial-el-ascenso-y-descenso-desaparecen-por-completo-en-la-liga-mx-y-expansion-mx/)

Los guías de la comunidad todavía son de FM26: FM27 usa el mismo editor y no cambió el modding, pero si un botón tiene otro nombre, dime qué ves y ajusto la guía.
