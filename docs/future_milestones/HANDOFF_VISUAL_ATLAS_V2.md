# Handoff Visual — Pipeline C2C & Atlas Gráfico v2 (Para Trello: *Lo avanzado*)

**Fecha:** 2026-12-20  
**Rama:** `main`  
**Objetivo:** Consolidar lo avanzado en generación, validación y renderizado de gráficos nativos en Top's Academy para continuar desde otro chat o agente sin perder contexto.

---

## 1. Lo avanzado (Completado en `main`)

### A. Pipeline C2C y validación determinista de gráficos (`3d92b9e` + ajustes pendientes)
- Nuevo módulo [graph_checks.py](file:///d:/Augusto/personal_portfolio/Tops_academy/.agents/skills/content-to-course/engine/graph_checks.py) conectado en [check_templates.py](file:///d:/Augusto/personal_portfolio/Tops_academy/.agents/skills/content-to-course/check_templates.py).
- Regla oro **Dato Exclusivo en el Gráfico (Nivel A)**: al menos 1 parámetro o lectura clave vive únicamente en el gráfico (asíntota, intercepto, punto de quiebre, pendiente o peso de arista), prohibiendo gráficos decorativos.
- Límite de **máx. 1 plantilla con `graph` por competencia** en [dispatch.py](file:///d:/Augusto/personal_portfolio/Tops_academy/.agents/skills/content-to-course/dispatch.py) (0 si es algebraica pura o repetiría topología).
- **Nivel B (selección visual)**: restringido a **5–6 opciones** distintas con `graph` (nunca 7), etiquetas `value` breves y neutras (`<= 72c`, sin spoiler), y uso **por criterio semántico** (sin cuota automática en `MS`).
- Actualización de prompts lean ([prompt_shard_author.md](file:///d:/Augusto/personal_portfolio/Tops_academy/.agents/skills/content-to-course/system_prompts/lean/prompt_shard_author.md) y [prompt_blind_judge.md](file:///d:/Augusto/personal_portfolio/Tops_academy/.agents/skills/content-to-course/system_prompts/lean/prompt_blind_judge.md)).

### B. Renderizador Frontend (`7c800e8`)
- Actualización de [CoordinatePlane.tsx](file:///d:/Augusto/personal_portfolio/Tops_academy/platform/src/components/CoordinatePlane.tsx) para soportar `domain` / `x_min` / `x_max`, trazos `'dotted'`, y claridad visual de guías/segmentos.
- Actualización de tipos en [types.ts](file:///d:/Augusto/personal_portfolio/Tops_academy/platform/src/types.ts) (`CurveSpec`, `CanvasCurve`, `GraphPiecewiseSegment`, `StateGraphEdgeSpec`).

### C. Limpieza de cursos en plataforma (2026-12-20)
- Eliminados con `delete_course.py` (conservando auditorías QA selladas con `ELIMINADO` e inmutabilidad total de `content/`):
  - `estadistica_3_facts_concepts`
  - `gavilano_cournot_sweezy_pilot_4`
  - `mateco_k3_todo_o_nada`
- Cursos vigentes en plataforma: **`bcrp_dg_cap02_datos`** (768 preg.), **`solow_v17_m20`** (570 preg.), y **`atlas_graficos_curado`** (11 preg., en revisión como muestrario visual).

---

## 2. Evaluación de `atlas_graficos_curado.json` (11 reactivos)

- **Fortalezas:** 0 errores bajo `validate_question_graphs(..., strict=True)`. Cubre 4 dominios (Gavilano, Solow, Rincón, Atlas), Nivel A (cartesiano y `adversarial_break`), Nivel B (`multiple_select` de 5–6 gráficos y `state_graph`), doble panel Ramsey y descomposición de Slutsky. Todos tienen 3 pistas.
- **Defectos a corregir antes de usarlo para estudio autónomo:**
  1. `Q-C05-179` (`U3-RIN`): LaTeX corrupto en el `stem` (`"con =0.35$, =0.65$ y capital total $."` — faltan `$p`, `$q`, `$N`).
  2. `Q-ATL-RAMSEY` y `Q-ATL-SLUTSKY` (`U4-ATL`): `interaction_type: "multiple_choice_7_options"` pero solo tienen **6 opciones** (`opts=6`).
  3. Los 11 reactivos tienen `explanation`/`solution` vacío (`len=0`).
  4. En los `multiple_select` visuales, `opt["value"]` es `None` (dependen de `content`/`graph`).

---

## 3. Pendientes / Próximas Optimizaciones
1. Corregir `Q-C05-179` y alinear `Q-ATL-RAMSEY` / `Q-ATL-SLUTSKY` (o retirar `atlas_graficos_curado` si ya solo se requiere para QA visual).
2. Validar `atlas_graficos_curado` (y futuros pilotos visuales) visualmente en el navegador con `CoordinatePlane.tsx`.
3. Añadir chequeo estricto de LaTeX truncado (ej. `=0.35$` sin variable izquierda) y consistencia `interaction_type` vs `len(options)` en `graph_checks.py` / `check_templates.py`.
4. Subir esta tarjeta al tablero real de **Trello → Lo avanzado** una vez conectado el plugin oficial de Trello.
