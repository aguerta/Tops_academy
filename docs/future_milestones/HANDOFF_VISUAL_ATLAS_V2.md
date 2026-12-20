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
- Cursos vigentes en plataforma tras retirar también `atlas_graficos_curado` (corregido en commit `15dbde0` y luego removido con `git rm` para preservarlo en historial): **`bcrp_dg_cap02_datos`** (768 preg.) y **`solow_v17_m20`** (570 preg.).

---

## 2. Evaluación, Corrección y Retiro de `atlas_graficos_curado.json` (11 reactivos)

- **Fortalezas:** 0 errores bajo `validate_question_graphs(..., strict=True)`. Cubre 4 dominios (Gavilano, Solow, Rincón, Atlas), Nivel A (cartesiano y `adversarial_break`), Nivel B (`multiple_select` de 5–6 gráficos y `state_graph`), doble panel Ramsey y descomposición de Slutsky. Todos cuentan con 3 pistas y `detailed_solution` (corregimos la nota previa: el campo real del esquema es `detailed_solution` y `content`, no `explanation`/`value`).
- **Correcciones aplicadas en commit `15dbde0` antes de retirarlo de `courses/`:**
  1. `Q-C05-179` (`U3-RIN`): reparado LaTeX truncado en `stem` (`$p=0.35$, $q=0.65$, $N=3$`), `opt_a` (`$0$ y $3$`) y `opt_d` (`$N=3$`).
  2. `Q-ATL-RAMSEY` y `Q-ATL-SLUTSKY` (`U4-ATL`): añadido distractor `opt_g` (`option_id: "G"`) con `error_rationale` para cumplir estrictamente `multiple_choice_7_options` (`7/7` opciones).
- **Retiro:** eliminado del árbol activo de `courses/` mediante `git rm` para dejar en plataforma únicamente **De Gregorio (`bcrp_dg_cap02_datos`)** y **Solow (`solow_v17_m20`)**. El JSON corregido permanece recuperable desde el commit `15dbde0`.

---

## 3. Pendientes / Próximas Optimizaciones
1. Añadir chequeo estricto de LaTeX truncado (ej. `=0.35$` sin variable izquierda) y consistencia `interaction_type` vs. `len(options)` en `graph_checks.py` / `check_templates.py`.
2. Validar futuros pilotos visuales directamente en el navegador con `CoordinatePlane.tsx` (`domain`/`x_min`/`x_max`/`dotted`).
3. Subir esta tarjeta al tablero real de **Trello → Lo avanzado** una vez conectado el plugin oficial de Trello.
