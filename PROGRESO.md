# Progreso del mod Liga MX de Leyendas

Última actualización: 4 de diciembre de 2026

## 👉 Siguiente paso (solo uno)

**Compra FM27 (con el descuento) y abre el Pre-Game Editor.**

Guarda un archivo .fmf vacío y comprueba que el juego lo carga. Con eso se cierra la Fase 0.

Cómo hacerlo, clic por clic: [Guía completa, Fase 0](docs/Guia%20completa.md#fase-0-instalar-el-editor-y-guardar-un-archivo-vacío).

---

## Resumen rápido

| Bloque | Fases | Estado |
| --- | --- | --- |
| Preparación (sin el juego) | Datos, plan, repo | ✅ Casi completo |
| A. Torneo jugable | 0 a 5 | ⏳ Sin empezar (falta comprar el juego) |
| B. Identidad y estilo | 6 a 8 | ⏳ Sin empezar |
| C. Entrega | 9 | ⏳ Sin empezar |

## Ya hecho ✅

- [x] Plan v1 escrito ([docs/Plan v1](docs/Plan%20v1%20-%20Mod%20Liga%20MX%20de%20Leyendas.md))
- [x] 18 clubes elegidos (incluye históricos: Atlante, Tecos, Tiburones Rojos, Monarcas)
- [x] Plantillas: 353 leyendas (v6) con posición, época, nacionalidad y nivel 12–20. Todas con datos confirmados (confianza Alta) y cada club con 18 a 22 jugadores
- [x] 27 árbitros con CA/PA y atributos (los atributos son estimados)
- [x] Roles y rasgos de FM para las 353 leyendas (PR #1)
- [x] Apariencia física de las 353 leyendas: etnia, tono de piel, color y largo de pelo ([scripts/agregar_apariencia.py](scripts/agregar_apariencia.py))
- [x] Repositorio en GitHub con datos, plan y carpetas para gráficos
- [x] [Guía completa](docs/Guia%20completa.md) de todas las fases y fichas de captura por club en `docs/fichas/` ([scripts/generar_fichas.py](scripts/generar_fichas.py))

## Decisiones abiertas 🤔

- [x] **¿FM26 o FM27?** Decidido: **FM27**, se comprará con descuento. Regla: todos en la oficina deben usar FM27, porque el archivo .fmf solo carga en la versión con la que se hizo.
- [ ] **Comprar FM27** (todavía no está comprado).
- [ ] Clubes históricos: ¿se crean nuevos o reemplazan clubes actuales? (se decide en la Fase 1)

## Pendientes de datos (se pueden hacer sin el juego)

- [x] Revisar los 4 jugadores "por confirmar"
- [x] Revisar los 20 jugadores de confianza media
- [x] Ajustar los roles de confianza baja: 49 de 117 con rol y rasgos según su estilo ([scripts/ajustar_roles.py](scripts/ajustar_roles.py))
- [ ] Quedan 73 en Baja (casi todos de antes de 1970, suplentes de Tecos/Puebla/Atlante y 5 de las leyendas nuevas de la v6): revisarlos si encuentras videos o crónicas
- [x] Primera pasada de apariencia dudosa: 6 confirmados y 3 ajustados (Antônio Carlos Santos, Juninho, Paulinho, Donizete, Valenciano…)
- [ ] Revisar con foto los 126 que quedan en amarillo, con la lista de enlaces: [docs/Revision apariencia con foto.md](docs/Revision%20apariencia%20con%20foto.md) (49 son de antes de 1980; 10 por sesión)
- [ ] Caras reales (facepack en graphics/caras), para después
- [ ] Juntar los 18 escudos en PNG (Paso 2 de [la guía](docs/Uniformes%20y%20escudos.md)); se puede hacer sin el juego
- [ ] Revisar con foto los colores de confianza Baja (Morelia, Tecos visita)
- [x] Atlas, Santos, Monarcas y Querétaro tenían 17 jugadores: se sumaron 7 leyendas y ahora todos tienen 18 o más
- [x] Script de Python: nivel → CA/PA, fecha de nacimiento (24–31 años) y atributos 1–20 ([scripts/calcular_atributos.py](scripts/calcular_atributos.py), PR #3)
- [ ] Revisar la muestra del América y ajustar el script si algo no te cuadra

## Fases del plan

Marca una fase solo cuando su prueba pase.

**Bloque A: torneo jugable**

- [ ] **Fase 0.** Comprar FM27 y abrir el Pre-Game Editor (versión ya elegida: FM27)
  - Prueba: guardaste un .fmf vacío en FM27 y el juego lo carga.
- [ ] **Fase 1.** Prueba mínima: 1 club con 5 leyendas
  - Prueba: el club aparece en una partida nueva. Decidir clubes históricos y probar si el juego genera atributos solo con CA/PA.
- [ ] **Fase 2.** Cerrar pendientes de la hoja y correr el script de Python
  - Prueba: el script produce un CSV con CA, PA, fecha de nacimiento y posición para los 353.
- [ ] **Fase 3.** Capturar las 18 plantillas en el editor (un club por sesión)
  - Prueba: 18 clubes con 18 a 22 jugadores y al menos 2 porteros cada uno.
  - Clubes capturados: 0 de 18
- [ ] **Fase 4.** Formato de liga (Apertura/Clausura, liguilla de 8, sin descenso)
  - Prueba: simulas un Apertura completo y ves 17 jornadas, liguilla y final de ida y vuelta.
- [ ] **Fase 5.** Árbitros
  - Prueba: los 27 están en el editor y al menos uno pita en la simulación.

**Bloque B: identidad y estilo**

- [ ] **Fase 6.** Un DT por club con formación y estilo
- [ ] **Fase 7.** Escudos y uniformes clásicos (2D + colores 3D)
  - Preparado sin el juego: colores de los 18 clubes, 54 kits 2D y script de config.xml. Guía en 5 pasos: [docs/Uniformes y escudos.md](docs/Uniformes%20y%20escudos.md)
  - Escudos conseguidos: 0 de 18 · IDs anotados: 0 de 18
- [ ] **Fase 8.** Interfaz mexicana y marcador (si no sale, pasa a v1.1 sin culpa)

**Bloque C: entrega**

- [ ] **Fase 9.** Paquete para la oficina + README de una página + jornada de prueba en línea

## Bitácora

Una línea por sesión de trabajo. Sirve para ver que sí avanzas.

| Fecha | Qué hice |
| --- | --- |
| 2 dic 2026 | Plan v1, repo en GitHub, roles y rasgos de FM para las 347 leyendas, este archivo de progreso |
| 2 dic 2026 | Script de atributos: CA/PA, fecha de nacimiento y 47 atributos para las 347 leyendas |
| 3 dic 2026 | Plantilla v5 (346 leyendas, revisados los 20 de confianza media) y apariencia física (etnia, piel, pelo) |
| 3 dic 2026 | Roles y rasgos de 49 leyendas que tenían rol genérico; atributos recalculados |
| 4 dic 2026 | Apariencia: corregidos 9 jugadores dudosos y lista de 120 con enlaces a fotos |
| 4 dic 2026 | Decidido FM27. Plantilla v6: 7 leyendas nuevas para Santos, Atlas, Morelia y Querétaro (353 en total), con roles, apariencia y atributos |
| 4 dic 2026 | Uniformes y escudos: hoja de colores de los 18 clubes, kits 2D, lista de escudos y script de config.xml |
| 4 dic 2026 | Guía completa paso a paso y fichas de captura (una por club + árbitros) |
