# Plan v1 — Mod Liga MX de Leyendas

2 de diciembre de 2026 · Versión editable: https://claude.ai/artifact/WYDo8QNpHSbKx5StUBjdS1

## Resumen

La v1 es un archivo de base de datos (.fmf) hecho con el Pre-Game Editor, más un paquete de gráficos que tus amigos copian en su carpeta de FM. El orden recomendado es: primero la base de datos jugable, después lo visual. Así, aunque lo visual se retrase, el torneo con la oficina ya puede arrancar.

| Elemento | Estado en v1 | Ya avanzado |
| --- | --- | --- |
| 18 equipos con leyendas | Incluido | 347 jugadores en la hoja de Plantillas (327 confianza alta, 20 media) |
| Valoraciones realistas | Incluido | Columna de nivel 12–20 lista para convertir |
| Estilos de juego realistas | Incluido | Pendiente |
| Formato actual Liga MX | Incluido | Pendiente |
| Uniformes clásicos y escudos | Incluido | Pendiente |
| Árbitros reales | Incluido | 27 árbitros con CA/PA y atributos |
| Interfaz mexicana y marcador | Incluido, con límites (ver abajo) | Pendiente |
| Intro Liga MX | Probablemente no posible; alternativa propuesta | Pendiente |
| Estadios reales | Plus si sobra tiempo | Pendiente |
| Narración por voz | Fuera: FM solo tiene narración en texto | No aplica |

Ojo: los 18 clubes incluyen históricos (Atlante, Tecos, Tiburones Rojos, Monarcas). En el juego se crean como clubes nuevos o reemplazan a clubes actuales; se decide en la Fase 1.

## Qué implica cada elemento en FM

Primera decisión: FM27 salió el 10 de noviembre de 2026 ([Gematsu](https://www.gematsu.com/2026/09/football-manager-27-launches-november-10-for-ps5-xbox-series-pc-ios-and-android)). Todos en la oficina deben tener la misma versión, porque el .fmf solo carga en la versión con la que se hizo. Si todos tienen FM27, conviene FM27: ya hay skins de la comunidad, y en FM26 las skins no existían al lanzamiento ([FM Scout](https://www.fmscout.com/a-fm26-modding-support.html)).

| Elemento | Cómo se hace en FM | Dificultad | Nota realista |
| --- | --- | --- | --- |
| Valoraciones | Cada jugador tiene CA y PA (1–200) y atributos (1–20). Un script de Python convierte tu columna "nivel" a CA/PA, por ejemplo nivel 15 ≈ CA 140 | Media | Se capturan en el Pre-Game Editor. Probar si el juego genera los atributos solo a partir de CA/PA; si sí, ahorra muchísimo trabajo |
| Edad de las leyendas | Fecha de nacimiento por jugador | Baja | Ponerles a todos fechas que den 24–31 años al iniciar la partida, o se retiran en la primera temporada |
| Estilos de juego | El DT de cada club (un staff) tiene formación preferida y estilo táctico; la IA juega con eso | Media | Solo afecta a los clubes que maneja la computadora. Cada amigo pone su propia táctica |
| Formato Liga MX | Reglas de competición en el editor: Apertura y Clausura | Media-alta | Formato actual (AP2026): 18 equipos, 17 jornadas, los 8 primeros van directo a cuartos, sin play-in ([Récord](https://www.record.com.mx/historia/liga-mx-liguilla-del-apertura-2026-al-momento-2026110904344240345)) y sin descenso ([La Razón](https://www.razon.com.mx/deportes/2026/07/15/oficial-el-ascenso-y-descenso-desaparecen-por-completo-en-la-liga-mx-y-expansion-mx/)). Lo más fácil es editar la Liga MX que ya trae el juego en lugar de crear una desde cero |
| Escudos | Paquete de logos en la carpeta graphics, con config.xml que liga cada imagen al ID del club | Baja | Cada archivo necesita nombre único ([FM Scout](https://www.fmscout.com/q-34017-The-State-of-Custom-Graphics-in-FM26.html)). Los clubes creados en el editor reciben IDs nuevos: los logos se hacen después de crear los clubes |
| Uniformes | Kits 2D (imágenes) para pantallas; colores del kit en el editor para el partido 3D | Media | Kits 3D personalizados son más frágiles. En v1: 2D clásicos + colores correctos en 3D |
| Árbitros | Oficiales en el editor con CA/PA y atributos | Baja | Tu hoja ya tiene los campos que pide FM |
| Interfaz mexicana | Skin de la comunidad (archivos de UI de Unity, a veces con BepInEx) | Alta | Una skin propia es un proyecto aparte. En v1: usar una skin existente y cambiar colores y logo de la liga |
| Marcador | Forma parte de la skin del partido | Alta | Solo si la skin elegida permite editarlo. Si no, pasa a v1.1 |
| Intro Liga MX | No hay forma soportada de cambiar el video de inicio | No viable | Alternativa: un video corto que pones en la oficina antes de cada jornada, o un fondo de Liga MX en la pantalla principal si la skin lo permite |
| Estadios (plus) | Nombre y capacidad en el editor; fotos solo con skins que las soporten | Baja / Alta | Nombres y capacidades sí entran en v1 casi gratis |
| Narración | FM solo tiene comentarios en texto | Fuera | Se puede traducir o ajustar texto, pero no hay voz |

## Fases y orden sugerido

Diez fases cortas, en este orden. Cada una cabe en 1 a 3 sesiones de unos 45 minutos y termina con una prueba concreta. Marca la casilla solo cuando la prueba pase. Las fases 0 a 5 ya dan un torneo jugable; de la 6 en adelante es lo visual.

**Bloque A: torneo jugable**

- [ ] Fase 0. Elegir versión (FM26 o FM27) y abrir el Pre-Game Editor
  - Hecho cuando: confirmaste qué versión tienen todos, guardaste un .fmf vacío y el juego lo carga al iniciar partida.
- [ ] Fase 1. Prueba mínima: 1 club con 5 leyendas
  - Hecho cuando: el club aparece en una partida nueva con sus jugadores. Aquí decides si los 4 clubes históricos se crean nuevos o reemplazan a clubes actuales, y pruebas si el juego genera atributos solo con CA/PA.
- [ ] Fase 2. Cerrar los pendientes de la hoja y correr el script de Python (sin el juego)
  - Hecho cuando: los 4 jugadores "por confirmar" y los 20 de confianza media están revisados, y el script produce un CSV con CA, PA, fecha de nacimiento y posición para los 347.
- [ ] Fase 3. Capturar las 18 plantillas en el editor
  - Hecho cuando: los 18 clubes tienen de 17 a 22 jugadores y al menos 2 porteros cada uno. Tip: un club por sesión.
- [ ] Fase 4. Formato de liga
  - Hecho cuando: simulas un Apertura completo en vacaciones y ves 17 jornadas, liguilla de 8, final a ida y vuelta y ningún descenso.
- [ ] Fase 5. Árbitros
  - Hecho cuando: los 27 aparecen en el editor y al menos uno pita un partido en la simulación.

**Bloque B: identidad y estilo**

- [ ] Fase 6. Estilos de juego: un DT por club con formación y estilo
  - Hecho cuando: los 18 clubes tienen DT y en una simulación cada IA usa la formación que le pusiste.
- [ ] Fase 7. Escudos y uniformes clásicos (se preparan sin el juego, se prueban con él)
  - Hecho cuando: los 18 escudos y kits 2D se ven en las pantallas del club, y los colores del partido 3D son los correctos.
- [ ] Fase 8. Interfaz mexicana y marcador
  - Hecho cuando: hay una skin instalada con colores y logo de Liga MX. El marcador propio solo si la skin lo permite; si no, se anota para v1.1.

**Bloque C: entrega**

- [ ] Fase 9. Paquete para la oficina y prueba en línea
  - Hecho cuando: un amigo copia el .fmf y la carpeta de gráficos siguiendo un README de una página, y juegan una jornada en línea sin errores.

Plus si sobra tiempo: nombres y capacidades reales de estadios (se pueden hacer en la Fase 3 casi sin costo), fotos de estadios solo si la skin las soporta.

## Con juego instalado y sin él

Cerca de la mitad del trabajo se puede hacer lejos de la PC del juego, por ejemplo en la laptop del trabajo o desde aquí conmigo.

| Sin el juego | Con el juego y el editor |
| --- | --- |
| Revisar pendientes de la hoja de plantillas | Crear clubes y capturar jugadores |
| Script de Python: nivel a CA/PA, fechas de nacimiento | Reglas de la competición |
| Elegir formación y estilo de cada club | Crear DTs y árbitros |
| Juntar y nombrar escudos y kits, armar config.xml | Probar que los gráficos cargan |
| Escribir el README para los amigos | Instalar y ajustar la skin |
| Datos de estadios (nombre, capacidad) | Simulaciones de prueba y partida en línea |

## Riesgos y nota legal

El mayor riesgo es lo visual (skin, marcador), no los datos. Por eso va al final y no bloquea el torneo.

| Riesgo | Qué hacer |
| --- | --- |
| Versiones distintas del juego en la oficina | Confirmarlo en la Fase 0, antes de capturar nada |
| Un parche del juego rompe la skin o los gráficos | Guardar copia del paquete; la base de datos casi nunca se rompe |
| Capturar 347 jugadores a mano agota | Un club por sesión; si el juego genera atributos con CA/PA, solo capturas lo básico |
| Leyendas con edad real se retiran pronto | Fechas de nacimiento ajustadas (Fase 2) |
| Las reglas de liguilla del editor no cuadran exacto (desempates por posición en tabla) | Partir de la Liga MX que trae el juego y probar con simulación |
| Perfeccionismo en lo visual | Lo que no salga en la Fase 8 pasa a v1.1 sin culpa |

**Nota legal:** escudos, uniformes, logo de la Liga MX y nombres de jugadores reales son marcas y derechos de imagen de terceros. Usarlos en un mod privado entre amigos es la práctica común de la comunidad de FM, pero no conviene publicarlo, venderlo ni subirlo a sitios públicos con esos gráficos. Compártelo solo dentro de la oficina.

Fuentes consultadas el 2 de diciembre de 2026: [FM Scout, soporte de mods FM26](https://www.fmscout.com/a-fm26-modding-support.html), [FM Scout, gráficos en FM26](https://www.fmscout.com/q-34017-The-State-of-Custom-Graphics-in-FM26.html), [mods y skins de FM27](https://ingenuityfantasy.com/?p=11759), [Récord, liguilla AP2026](https://www.record.com.mx/historia/liga-mx-liguilla-del-apertura-2026-al-momento-2026110904344240345), [La Razón, fin del descenso](https://www.razon.com.mx/deportes/2026/07/15/oficial-el-ascenso-y-descenso-desaparecen-por-completo-en-la-liga-mx-y-expansion-mx/), [Gematsu, lanzamiento FM27](https://www.gematsu.com/2026/09/football-manager-27-launches-november-10-for-ps5-xbox-series-pc-ios-and-android).
