# Liga MX de Leyendas – Mod de Football Manager

Mod para Football Manager que recrea la Liga MX con jugadores leyenda de cada club.
Es para un torneo entre amigos de la oficina. Repositorio privado (más adelante tendrá logos oficiales).

## Empieza aquí

- [Guía completa paso a paso](docs/Guia%20completa.md): todo el mod en FM27, por fases cortas con una prueba al final de cada una.
- [PROGRESO.md](PROGRESO.md): qué ya está hecho y cuál es el siguiente paso.
- `docs/fichas/`: una ficha de captura por club (y una de árbitros), con los datos en el orden del editor. Se generan con `python scripts/generar_fichas.py`.

## Estructura

```
data/       Datos del mod: plantillas de jugadores y árbitros (.xlsx y .csv)
scripts/    Scripts en Python para validar y convertir los datos al formato del editor de FM
graphics/   Logos de clubes (logos/) y caras de jugadores (caras/)
docs/       Plan del mod y notas
```

## Archivos actuales

- `data/Liga MX Leyendas - Plantillas.xlsx` / `.csv`: plantillas de los equipos
- `data/Liga MX Leyendas - Arbitros.xlsx` / `.csv`: árbitros del torneo

## Flujo de trabajo

1. Editar los datos en el `.xlsx`.
2. Exportar también a `.csv` (es lo que leen los scripts y lo que se ve bien en los diffs de git).
3. `git add`, `git commit -m "mensaje claro"` y `git push`.
