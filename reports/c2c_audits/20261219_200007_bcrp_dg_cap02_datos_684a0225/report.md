# Informe de Auditoría Arquitectónica Forense: Rendimiento, Shards y Telemetría Multi-Agente
## Curso: Bcrp Dg Cap02 Datos (`bcrp_dg_cap02_datos`)

**Fecha de Auditoría:** `2026-12-20 01:00:07 UTC`  
**Conversación Orquestadora:** [`684a0225-8e63-4d0a-b780-014fd87d034d`](conversation://684a0225-8e63-4d0a-b780-014fd87d034d)  
**Directorio de Trabajo Validado (Zero-Collision):** `D:\Augusto\personal_portfolio\Tops_academy\courses\bcrp_dg_cap02_datos\work` (`match=True`)  
**Enfoque:** Telemetría Determinista de API, Subagentes, Shards, Latencias, Costos USD (Gemini 4 Helium) y Operaciones del Orquestador.

---

## 1. Consolidación de Métricas y Caracterización de Carga

| Dimensión / Métrica | Valor Registrado | Observaciones de Ingeniería |
| :--- | :--- | :--- |
| **Material de Entrada** | `1 archivos` (47 págs / 1.34 MB) | DG_Cap02_Los_Datos_COMPLETO.pdf |
| **Requerimiento de Visión** | `0 páginas` (0 handouts) | Cuadrículas generadas para diagramas/fórmulas |
| **Corpus Sintetizado** | `0 caracteres` (0 palabras) | Texto consolidado tras ingesta y visión |
| **Competencias Extraídas** | **`24 competencias`** | Desglose pedagógico (Hechos, Conceptos, Habilidades) |
| **Shards Particionados** | **`24 shards`** | Unidades de trabajo concurrentes |
| **Subagentes Desplegados** | **`40 subagentes`** | Visión (0), CTA (4), Autores (24), Repairs (2), Jueces (10) |
| **Reactivos Finales Validados** | **`0 preguntas`** | Evaluadas en sandbox |
| **Tokens Entrada (Subagentes)** | **`1,947,380` tokens** | Contexto acumulativo enviado a subagentes |
| **Tokens Salida (Subagentes)** | **`656,312` tokens** | Código de plantillas y JSON generado |
| **Tokens Caché (Leídos)** | **`4,757,277` tokens** | Caché de contexto reutilizado por la API |
| **Gran Total Tokens Activos** | **`2,684,364` tokens** | Entrada + Salida neto (sin contar caché) |
| **Gran Total Tokens (con Caché)** | **`7,441,641` tokens** | Consumo total de cuota facturable |
| **Costo Estimado Total (Gemini 4 Helium)** | **`$8.33 USD`** | In: `$3.04` (`$1.50/1M`), Out+Think: `$4.94` (`$7.50/1M`), Cache: `$0.36` (`$0.075/1M`) |

---

## 2. Ratios Unitarios Normalizados (Unit Economics)

Métricas normalizadas para comparación *apples-to-apples* frente a cursos de diferente volumen de contenido:

| Métrica Unitaria | Valor Obtenido | Interpretación de Eficiencia |
| :--- | :--- | :--- |
| **Tokens Totales por Pregunta** | **`0.0 tokens/preg`** | Esfuerzo de API por cada reactivo jugable |
| **Tokens Activos por Pregunta** | **`0.0 tokens/preg`** | Tokens netos de razonamiento y código por reactivo |
| **Tokens por Competencia (Global)** | **`310,068.4 tokens/comp`** | Densidad de diseño instruccional del curso |
| **Tokens de Autor por Competencia** | **`76,314.7 tokens/comp`** | Costo puro de la etapa de autoría por competencia |
| **Tokens Totales por Página / Slide** | **`158,332.8 tokens/pág`** | Esfuerzo cognitivo por diapositiva original |
| **Costo Estimado por Pregunta (Helium)** | **`$0.00 USD/preg`** | Costo monetario valorizado por reactivo |
| **Costo Estimado por Competencia (Helium)** | **`$0.35 USD/comp`** | Costo monetario valorizado por competencia |
| **Segundos de Pared por Pregunta** | **`0.0 s/preg`** | Ritmo de entrega percibido |
| **Rendimiento de Generación (QPM)** | **`0.0 preg/min`** | Velocidad de producción del pipeline |
| **Factor de Aceleración Paralela** | **`5.6x`** | Relación tiempo cómputo vs tiempo de pared |

---

## 3. Desglose Forense por Etapas Críticas

### 3.0a. Valorización Monetaria por Etapa (Tarifas Gemini 4 Helium)
> Tarifas oficiales aplicables (nuevo motor base, idénticas a Gemini 4 Hydrogen): Entrada `$1.50/1M`, Caché leído `$0.075/1M`, Salida (incl. thinking) `$7.50/1M`.

| Etapa / Rol | Agentes | Tokens Entrada | Tokens Salida | Caché Leído | Costo Estimado (USD) | % del Total |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stage 1A: Visión** | 0 | 0 | 0 | 0 | **`$0.00`** | 0.0% |
| **Stage 1B: CTA Architects** | 4 | 189,497 | 47,759 | 383,895 | **`$0.67`** | 8.0% |
| **Stage 3: Shard Authors** | 24 | 1,338,145 | 493,407 | 3,649,996 | **`$5.98`** | 71.8% |
| **Stage 3B: Repair Engineers** | 2 | 87,764 | 10,432 | 237,221 | **`$0.23`** | 2.8% |
| **Stage 5: Blind Judges** | 10 | 331,974 | 104,714 | 371,407 | **`$1.31`** | 15.7% |
| **Orquestador Principal (Director)** | 1 | 78,544 | 2,128 | 114,758 | **`$0.14`** | 1.7% |
| **TOTAL CORRIDA (Gemini 4 Helium)** | **41** | **2,025,924** | **658,440** | **4,757,277** | **`$8.33 USD`** | **100.0%** |

### 3.0. Telemetría Incremental por Etapa C2C v3.2 (`work/telemetry/*.json` & `state.json`)
- **Snapshots de Etapa Verificados (`conversation_id` = `684a0225`):** `9 etapas`
- **Estado Maestro (`work/state.json`):** `completed` (Etapa actual/final: `publish`)

| Etapa (Snapshot) | Timestamp (UTC) | Duración Etapa | Tokens Etapa (Total / Activos) | Subagentes Capturados | Artefactos / Metadatos de Etapa |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`00_prepare`** | `2026-12-20 00:50:16` | `0.42s` | `0` (`0` act) | 0 | `—` |
| **`00b_bootstrap`** | `2026-12-20 00:50:16` | `0.48s` | `0` (`0` act) | 0 | `lock_file=D:\Augusto\personal_portfolio\Tops_academy\courses\bcrp_dg_cap02_datos\work\.c2c_subagent_lock.json` |
| **`01_cta`** | `2026-12-20 00:52:37` | `0.84s` | `0` (`0` act) | 0 | `competencies=24` |
| **`02_shard`** | `2026-12-20 00:52:38` | `0.03s` | `0` (`0` act) | 0 | `shards=24` |
| **`03_templates`** | `2026-12-20 00:59:55` | `0.43s` | `0` (`0` act) | 0 | `count=24` |
| **`04_build`** | `2026-12-20 01:00:02` | `6.57s` | `0` (`0` act) | 0 | `total_questions=768` |
| **`05_verify`** | `2026-12-20 01:00:03` | `1.5s` | `0` (`0` act) | 0 | `verified_course_path=D:\Augusto\personal_portfolio\Tops_academy\courses\bcrp_dg_cap02_datos\work\course_verified.json` |
| **`05b_judge_compare`** | `2026-12-20 00:58:12` | `0.23s` | `0` (`0` act) | 0 | `passed=False` |
| **`06_publish`** | `2026-12-20 01:00:07` | `3.31s` | `0` (`0` act) | 0 | `published_json=D:\Augusto\personal_portfolio\Tops_academy\courses\bcrp_dg_cap02_datos.json` |

---

### 3.1. Stage 1A: Preprocesamiento de Visión
- **Subagentes de Visión Desplegados:** `0 agentes en paralelo`
- **Tiempo de Pared de la Etapa (Máximo / Critical Path):** **`0.0s`** (`0.0 min`)
- **Costo Estimado Etapa 1A (Gemini 4 Helium):** **`$0.00 USD`**
- **Agente Determinante del Camino Crítico:** `N/A`

| Subagente de Visión | Turnos | Tokens In | Tokens Out | Cache Leído | Total Activo | Costo (USD) | Duración |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: | :--- |

---

### 3.2. Stage 1B: Análisis Cognitivo de Competencias (CTA)
- **Arquitectura:** `MAPREDUCE (3 Mappers + 1 Harmonizer)`
- **Tiempo de Pared Fase Mappers (Máximo):** **`84.0s`** (determinado por `Cognitive Task Analysis Architect part_01`)
- **Tiempo Fase Harmonizer (Barrera Síncrona):** **`46.0s`**
- **Tiempo de Pared Total de Etapa 1B:** **`130.0s`** (`2.2 min`)
- **Costo Estimado Etapa 1B (Gemini 4 Helium):** **`$0.67 USD`**

| Subagente CTA | Rol / Sección | Turnos | Tokens In | Tokens Out | Cache Leído | Costo (USD) | Errores | Duración |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **Cognitive Task Analysis Architect part_01** | Mapper | 4 | 76,294 | 17,836 | 141,668 | `$0.26` | 0 | **84.0s** |
| **Cognitive Task Analysis Architect part_02** | Mapper | 4 | 40,899 | 11,034 | 77,841 | `$0.15` | 0 | **65.0s** |
| **Cognitive Task Analysis Architect part_03** | Mapper | 4 | 31,213 | 10,281 | 59,006 | `$0.13` | 0 | **59.0s** |
| **CTA Harmonizer** | Harmonizer | 5 | 41,091 | 8,608 | 105,380 | `$0.13` | 0 | **46.0s** |

---

### 3.3. Stage 3: Autoría de Reactivos por Shard y Análisis por Competencia
- **Total de Shards Auditados:** `24 shards concurrentes`
- **Tasa de Aprobación en 1ra Compilación:** **`16/24 (66.67%)`** (Reglas en 1er fallo: `[INVARIANT]` (3), `[TPL-STEM-EQUATION-PARITY]` (2), `[KATEX-TEXT-PROSE]` (1), `[TPL-DEGENERATE-LITERAL-COND]` (1), `[TPL-DYNAMIC-RATIONALE]` (1), `[R-20]` (1))
- **Duración Mínima de Shard:** `64.0s` | **Mediana:** `85.0s`
- **Tiempo de Pared Máximo (Straggler Crítico):** **`149.0s`** (`2.5 min`) por `Shard Author shard_05`
- **Retraso de Sincronización Impuesto por el Straggler:** **`+64.0s`** frente a la mediana
- **Tokens Promedio por Competencia en Autores:** **`76,314.7 tokens/competencia`**
- **Costo Estimado Etapa 3 (Gemini 4 Helium):** **`$5.98 USD`**

| Shard ID | Competencias Asignadas | Comps | Tokens In | Tokens Out | Cache Leído | Total Activo | Costo (USD) | Tokens / Comp | Turnos | Errores | Duración |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- | :--- |
| **Shard Author shard_01** | `Hab-11` | 1 | 53,889 | 20,103 | 106,739 | 73,992 | `$0.24` | **73,992.0** | 4 | 0 | **85.0s** |
| **Shard Author shard_10** | `Hab-09` | 1 | 55,417 | 22,040 | 106,740 | 77,457 | `$0.26` | **77,457.0** | 4 | 0 | **94.0s** |
| **Shard Author shard_19** | `C-03` | 1 | 47,354 | 15,784 | 98,287 | 63,138 | `$0.20` | **63,138.0** | 4 | 0 | **66.0s** |
| **Shard Author shard_11** | `Hab-10` | 1 | 55,833 | 22,702 | 107,729 | 78,535 | `$0.26` | **78,535.0** | 4 | 0 | **86.0s** |
| **Shard Author shard_02** | `Hab-01` | 1 | 52,531 | 19,636 | 104,293 | 72,167 | `$0.23` | **72,167.0** | 4 | 0 | **83.0s** |
| **Shard Author shard_20** | `C-05` | 1 | 49,562 | 17,737 | 100,855 | 67,299 | `$0.21` | **67,299.0** | 4 | 0 | **71.0s** |
| **Shard Author shard_21** | `C-06` | 1 | 65,566 | 22,367 | 357,770 | 87,933 | `$0.29` | **87,933.0** | 9 | 1 | **110.0s** |
| **Shard Author shard_03** | `Hab-02` | 1 | 59,144 | 21,251 | 203,224 | 80,395 | `$0.26` | **80,395.0** | 6 | 1 | **95.0s** |
| **Shard Author shard_12** | `Hab-12` | 1 | 59,425 | 26,077 | 110,916 | 85,502 | `$0.29` | **85,502.0** | 4 | 0 | **91.0s** |
| **Shard Author shard_13** | `C-01` | 1 | 49,668 | 16,819 | 101,208 | 66,487 | `$0.21` | **66,487.0** | 4 | 0 | **68.0s** |
| **Shard Author shard_04** | `Hab-03` | 1 | 61,506 | 23,631 | 212,151 | 85,137 | `$0.29` | **85,137.0** | 6 | 1 | **95.0s** |
| **Shard Author shard_22** | `C-07` | 1 | 54,602 | 17,850 | 190,579 | 72,452 | `$0.23` | **72,452.0** | 6 | 1 | **85.0s** |
| **Shard Author shard_05 🛑** | `Hab-04` | 1 | 93,952 | 40,988 | 333,648 | 134,940 | `$0.47` | **134,940.0** | 7 | 1 | **149.0s** |
| **Shard Author shard_14** | `C-04` | 1 | 52,194 | 19,531 | 103,944 | 71,725 | `$0.23` | **71,725.0** | 4 | 0 | **74.0s** |
| **Shard Author shard_23** | `H-01` | 1 | 46,043 | 14,007 | 97,350 | 60,050 | `$0.18` | **60,050.0** | 4 | 0 | **65.0s** |
| **Shard Author shard_15** | `C-08` | 1 | 52,300 | 19,553 | 104,157 | 71,853 | `$0.23` | **71,853.0** | 4 | 0 | **78.0s** |
| **Shard Author shard_24** | `H-02` | 1 | 46,172 | 14,155 | 97,483 | 60,327 | `$0.18` | **60,327.0** | 4 | 0 | **64.0s** |
| **Shard Author shard_06** | `Hab-05` | 1 | 60,153 | 24,174 | 210,687 | 84,327 | `$0.29` | **84,327.0** | 6 | 1 | **94.0s** |
| **Shard Author shard_16** | `C-10` | 1 | 48,159 | 16,170 | 99,457 | 64,329 | `$0.20` | **64,329.0** | 4 | 0 | **71.0s** |
| **Shard Author shard_07** | `Hab-06` | 1 | 49,945 | 17,236 | 101,807 | 67,181 | `$0.21` | **67,181.0** | 4 | 0 | **69.0s** |
| **Shard Author shard_08** | `Hab-07` | 1 | 60,636 | 22,591 | 208,812 | 83,227 | `$0.28` | **83,227.0** | 6 | 1 | **95.0s** |
| **Shard Author shard_17** | `C-11` | 1 | 55,338 | 18,813 | 194,173 | 74,151 | `$0.24` | **74,151.0** | 6 | 1 | **86.0s** |
| **Shard Author shard_09** | `Hab-08` | 1 | 52,630 | 20,143 | 104,351 | 72,773 | `$0.24` | **72,773.0** | 4 | 0 | **77.0s** |
| **Shard Author shard_18** | `C-02` | 1 | 56,126 | 20,049 | 193,636 | 76,175 | `$0.25` | **76,175.0** | 6 | 1 | **83.0s** |

---

### 3.3b. Stage 3B: Remediación y Repair Engineers (Ingenieros de Reparación)
- **Total de Repair Engineers Desplegados:** `2 subagentes` en **`1 ronda(s)`** (`DONE`: `2`, `BLOCKED`: **`0`**)
- **Duración Mínima:** `37.0s` | **Mediana:** `39.0s` | **Máxima:** `39.0s` (`0.7 min`)
- **Tokens Activos Totales en Reparación:** `98,196 tokens`
- **Costo Estimado Etapa 3B (Gemini 4 Helium):** **`$0.23 USD`**
- **Agente Determinante del Retraso:** `Repair Engineer Hab-07`

| Repair Engineer | Estado | Turnos | Tokens In | Tokens Out | Cache Leído | Total Activo | Costo (USD) | Errores | Duración |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Repair Engineer C-05** | `DONE` | 5 | 45,041 | 4,334 | 126,994 | 49,375 | `$0.11` | 0 | **37.0s** |
| **Repair Engineer Hab-07** | `DONE` | 5 | 42,723 | 6,098 | 110,227 | 48,821 | `$0.12` | 0 | **39.0s** |

---

### 3.4. Evaluación y Arbitraje de Blind Judges (Verificación Psicométrica Ciega)

> [!NOTE]
> **Dictamen de Blind Judges:** ⚠️ NO PASÓ AL PRIMER INTENTO — APROBADO POST-REJUDGE (143/143 REACTIVOS)  
> La Ronda 1 de Blind Judges registró 2 discrepancia(s), por lo que no hubo acuerdo limpio al primer intento. Tras correcciones y Rejudge, el resultado final alcanzó 100.0% de acuerdo (0 discrepancias).

| Dimensión de Arbitraje Ciego | Valor Registrado | Observación Técnica |
| :--- | :--- | :--- |
| **Lote Estratificado Ciego** | `143 reactivos` (24 comps × 2) | Lote de evaluación sin soluciones (`judge_batch.json`) |
| **Subagentes Jueces Ciegos** | `10 jueces` | Aislamiento epistémico en Stage 5 |
| **Costo Etapa 5 (Gemini 4 Helium)** | **`$1.31 USD`** | Evaluado sobre los 10 Blind Judges (In: `331,974`, Out: `104,714`, Cache: `371,407`) |
| **Resultado al Primer Intento** | **`❌ Falló al primer intento`** | Ronda 1: 2 discrepancia(s) (`flaw_detected`: 0, `kernel_override`: 0); 0 violaciones iniciales |
| **Resultado Final Post-Rejudge** | **`✅ Aprobado`** | `100.0%` acuerdo, `0` discrepancia(s) |
| **Iteraciones de Auto-Reparación** | `0 iteraciones` en sandbox | 0 iteraciones ejecutadas |
| **Intervenciones del Supervisor** | 🛠️ `0 operaciones directas` | Ninguna (ejecución autónoma) |

#### Detalle de Acciones Registradas:
- 1. **Ronda 1 (`judge_report_round_1.json` / `rounds_history`)**: 2 discrepancia(s) detectada(s).
- 2. **Bucle de Auto-Reparación / Rejudge**: 2 ola(s) de jueces ejecutada(s) (0 intervenciones de supervisor).
- 3. **Resultado Final Post-Rejudge (`judge_report.json`)**: ✅ Aprobado (`100.0% agreement rate`, `0 discrepancias` sobre 143 reactivos).

---

## 4. Auditoría Forense del Orquestador y Catálogo de Intervenciones Manuales

### 4.1. Descomposición del Tiempo y Costo del Orquestador
- 💵 **Costo Estimado del Orquestador Principal (Gemini 4 Helium):** **`$0.14 USD`** (In: `78,544`, Out: `2,128`, Cache: `114,758`)
- ⏱️ **Tiempo Total de Pared del Orquestador:** `10.0 min` (`600.0s`)
- 💻 **Tiempo Activo Ejecutando Comandos CLI (`run.py`):** `0.27 min` (`16.0s`)
- 🛠️ **Tiempo Gastado en Intervenciones Manuales (Supervisor Repair):** **`0.0 min`** (`0.0s`)
- ⏳ **Tiempo Ocioso en Barreras de Sincronización (Esperando Subagentes):** `9.43 min` (`566.0s`)
- 🧠 **Tiempo de Inferencia y Razonamiento del Modelo:** `0.3 min` (`18.0s`)

### 4.2. Catálogo Cronológico de Reparaciones Manuales del Orquestador
Operaciones directas de edición de código ejecutadas por el orquestador: **`0`**

| Paso | Archivo Afectado | Tipo de Acción | Causa Raíz / Justificación Técnica | Herramienta | Tokens Paso |
| :---: | :--- | :--- | :--- | :--- | :--- |
| — | *Ninguna intervención registrada* | — | — | — | 0 |

---

## 5. Diagnóstico de Cuellos de Botella y Antipatrones Detectados

> ✅ **0 cuellos de botella detectados según los umbrales deterministas.**
---

## 6. Telemetría de Razonamiento Cognitivo (Thinking Traces)

- **Total de Turnos con Razonamiento:** `54 turnos`
- **Volumen Total de Razonamiento:** `151,971 caracteres`
- **Razonamiento del Orquestador:** `2 turnos` (280 chars)
- **Razonamiento de Subagentes:** `52 turnos` (151,691 chars)

| Agente / Subagente | Turnos de Thinking | Caracteres de Thinking | Trazas de Error Capturadas |
| :--- | :---: | :---: | :---: |
| **Cognitive Task Analysis Architect part_01** | 2 | 2,933 | 0 |
| **Cognitive Task Analysis Architect part_02** | 3 | 3,629 | 0 |
| **Cognitive Task Analysis Architect part_03** | 2 | 4,097 | 0 |
| **CTA Harmonizer** | 1 | 4,027 | 0 |
| **Shard Author shard_01** | 1 | 3,103 | 0 |
| **Shard Author shard_10** | 1 | 5,320 | 0 |
| **Shard Author shard_19** | 1 | 1,516 | 0 |
| **Shard Author shard_11** | 1 | 4,142 | 0 |
| **Shard Author shard_02** | 1 | 3,768 | 0 |
| **Shard Author shard_20** | 1 | 2,125 | 0 |
| **Shard Author shard_21** | 2 | 2,685 | ⚠️ 1 |
| **Shard Author shard_03** | 2 | 4,696 | ⚠️ 1 |
| **Shard Author shard_12** | 1 | 6,472 | 0 |
| **Shard Author shard_13** | 1 | 1,536 | 0 |
| **Shard Author shard_04** | 2 | 5,049 | ⚠️ 1 |
| **Shard Author shard_22** | 2 | 2,615 | ⚠️ 1 |
| **Shard Author shard_05** | 2 | 4,567 | ⚠️ 1 |
| **Shard Author shard_14** | 1 | 1,920 | 0 |
| **Shard Author shard_23** | 1 | 2,455 | 0 |
| **Blind Judge 03** | 1 | 5,581 | 0 |
| **Blind Judge 02** | 1 | 6,230 | 0 |
| **Blind Judge 04** | 1 | 6,023 | 0 |
| **Blind Judge 05** | 1 | 6,489 | 0 |
| **Blind Judge 06** | 1 | 5,861 | 0 |
| **Blind Judge 07** | 1 | 5,360 | 0 |
| **Blind Judge 08** | 1 | 5,386 | 0 |
| **Blind Judge 09** | 1 | 6,079 | 0 |
| **Repair Engineer C-05** | 1 | 2,353 | 0 |
| **Repair Engineer Hab-07** | 1 | 2,209 | 0 |
| **Blind Judge 01** | 1 | 964 | 0 |
| **Shard Author shard_15** | 1 | 3,157 | 0 |
| **Shard Author shard_24** | 1 | 2,906 | 0 |
| **Shard Author shard_06** | 2 | 3,048 | ⚠️ 1 |
| **Shard Author shard_16** | 1 | 2,027 | 0 |
| **Shard Author shard_07** | 1 | 2,989 | 0 |
| **Shard Author shard_08** | 1 | 4,664 | ⚠️ 1 |
| **Shard Author shard_17** | 2 | 1,972 | ⚠️ 1 |
| **Shard Author shard_09** | 1 | 4,060 | 0 |
| **Shard Author shard_18** | 2 | 2,506 | ⚠️ 1 |
| **Blind Judge 01** | 1 | 5,172 | 0 |

---
*Reporte forense determinista emitido por `c2c-run-auditor`.*