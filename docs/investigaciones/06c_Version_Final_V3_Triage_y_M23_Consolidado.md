# Versión Final V3 (Consolidada Post-Auditoría Dual A/B): Triage Evaluativo, Ciclo de Práctica Deliberada en Papel y Milestone 23 (`/tops-system2`)

> **Estado:** ✅ **Especificación Final Consolidada (V3)** — Sincronizada con **Milestone 23** en [`docs/future_milestones/FUTURE_MILESTONES.md`](file:///d:/Augusto/personal_portfolio/Tops_academy/docs/future_milestones/FUTURE_MILESTONES.md)  
> **Fecha:** 2026-12-08  
> **Ubicación Canónica:** `docs/investigaciones/06c_Version_Final_V3_Triage_y_M23_Consolidado.md`  
> **Linaje de Auditoría:** Sintetiza `05_Auditoria_First_Principles_Adaptive_Expertise_y_Milestones.md`, `06_Triage_Evaluativo_Free_Recall_Persistente_y_Sinergia_Antigravity.md` (V1), `06b_Propuesta_V2_MVP_50Cut_Triage_y_M23_Consolidado.md` (V2), **3 auditorías independientes** (1.ª Auditoría FP + Auditor A Ciego sobre V1 + Auditor B sobre V2 con `/learning-architect` y `/first-principles-critic`) y evidencia empírica `N=1` directa del estudiante.

---

## 1. Contexto Empírico y Evidencia `N = 1` Validada

1. **Varianza extrema entre profesores bajo techo de nota ($\text{Nota} \le 20$):**
   $$\max_{\{t_c\}} \sum_{c=1}^C w_c \cdot \min\!\big(20,\; f_c(t_c)\big) \quad \text{s.a.} \quad \sum_{c=1}^C t_c \le \bar{T}$$
   Los 6 instrumentos reales de Economía UNMSM (PDs 1–4 de Micro I; **Examen 1 Micro I — Prof. Eloy Ávalos**; **Examen Final Mateco IV — Dr. Abraham Llanos / Mgtr. Saúl Elguera**) establecen 3 rutas operativas irreducibles:
   - **Régimen A (Bajo techo / MC4 fácil / delegable):** lectura dirigida mínima; `0` C2C, `0` `/tops-system2`.
   - **Régimen B (Fluidez operativa tipo PDs 1–4):** **Top's Academy PWA (`$0 API`)** cubre el `~70–80%` operativo.
   - **Régimen C/D (Rigor formal, perturbaciones y cadena larga):**
     - **Eloy Ávalos:** `0` cálculos numéricos; `25%` definiciones formales exactas (`1.1–1.5`: dominio, cuantificadores, equivalencia) + `75%` perturbaciones fuera de molde (`2.2` descuento $r\%$ hasta $\bar{x}_1$ = restricción presupuestaria **no convexa con *kink***) y construcción de pares contrastantes (`2.3` árboles de memoria perfecta vs. imperfecta).
     - **Llanos / Saúl:** reglas duras letales (`3` problemas = máx. `5/20`; `P1+P2` = techo `17/20`; método distinto al pedido = `0 pts`) + cadena de 35–45 min desde prosa pura hasta trayectorias óptimas y **diagrama de fase $(g,y)$**.
2. **Evidencia empírica directa del estudiante sobre Anki (`N=1`):**
   - En el ciclo anterior, el estudiante probó Anki de forma intensiva y confirmó exactamente la falla predicha por `/learning-architect`: **fatiga acumulativa de backlog** al crecer los temas y **ausencia de precisión formal real** en memoria operativa (*trampa Facts-First*, `PL N°16`). **Anki queda descartado permanentemente.**
3. **Resolución práctica del cuello de botella de evaluación:**
   - No se requiere una ceremonia pesada de transcripción OCR línea por línea: los modelos multimodales (Gemini en Antigravity) leen fotos manuscritas de forma nativa, pueden **generar simulacros calibrados al estilo de profesores C/D** (anclados en `content/*.pdf`, exámenes pasados y verificados con `SymPy`/`Z3`) y mantener el tracking ligero directamente en `.md`.

---

## 2. Matriz de Convergencia de las 3 Auditorías Independientes

| Decisión | 1.er Auditor | Auditor A (Ciego V1) | Auditor B (V2) | Veredicto Final V3 |
| :--- | :---: | :---: | :---: | :---: |
| **Micro-Recall nuevo en React/C2C (PWA)** | `CUT` | `CUT` | `CUT` | ❌ **CORTADO** (viola M22 Fase 0; ROI negativo en `N=1`) |
| **Fallback móvil en App de Gemini** | `CUT` | `CUT` | `CUT` | ❌ **CORTADO** (falsa confianza Sistema 1; rompe estado y *waking rest*) |
| **Anki FSRS-5 para definiciones (3.ª cola SRS)** | Propuesto | `CUT` (*Facts-First*) | `RESHAPE`/Kill Switch | ❌ **CORTADO** (confirmado por fatiga empírica previa del estudiante) |
| **Recetario de 8 técnicas por profesor** | `CUT` | `CUT` | `CUT` | ❌ **CORTADO** (*Expertise Reversal*: la técnica depende del nivel previo) |
| **Mezcla `.git` dentro de Google Drive** | `CUT` | `CUT` | `CUT` | ❌ **CORTADO** (solo Git) |
| **Tabla Triage 15–20 min + Re-Triage post-PC1** | `KEEP` | `KEEP` | `KEEP` | ✅ **CONSERVAR** (`semester_triage.md`, sin código) |
| **Fusionar Harness en Milestone 23 (0 paralelos)** | `KEEP` | `KEEP` | `KEEP` | ✅ **CONSERVAR** (todo vive en `/tops-system2`) |
| **Incorporación Inmediata + Pausa 15m + Auto-chequeo** | Omitido | Exigido | Exigido | ✅ **INTEGRADO EN V3** (`PL N°22`, `PL N°27`, `LF`) |
| **Lynchpins + *Contrasting Cases* + *Variety of Attention*** | Omitido | Exigido | Exigido | ✅ **INTEGRADO EN V3** (`PL N°12/17/29`, `LF`) |
| **Tablero por *Behavioral Inputs* + 3 estados (`ROJO/ÁMBAR/VERDE`)** | Binario *outcome* | Exigido | Exigido | ✅ **INTEGRADO EN V3** (`LF # Rewards`, `# Self-Efficacy`) |
| **Lectura multimodal directa de fotos (sin OCR línea a línea)** | OCR estricto | OCR estricto | Reducir OCR 70% | ✅ **INTEGRADO EN V3** (aclaración selectiva de 1 línea solo si un símbolo falla) |

---

## 3. Arquitectura Final V3: Estrictamente 2 Superficies, `0` Código Nuevo en PWA

### Pieza 0 — Triage Semestral de 15–20 Minutos (`semester_triage.md`, sin código)
- **Semana 1 (20 min) + Re-triage obligatorio post-PC1 (5 min contra *professor drift*):**
  Tabla única de 15 líneas para todo el ciclo con 5 columnas:
  1. `Curso & Cubeta`: **`A`** (mínimo viable, **sin C2C**), **`B`** (solo Top's Academy), **`C/D`** (Top's Academy hasta techo `Proficient` + lotes semanales M23).
  2. `Reglas Letales del Profesor`: penalizaciones (ej. 3 problemas = `5/20`), techos por combinación (`P1+P2 = 17`), **método forzado**, `%` definiciones vs. prosa vs. numérico.
  3. `Tope Semanal de Horas (% de T)`.
  4. `Exámenes Semilla` (PDFs reales recolectados).
  5. `Ajuste Post-PC1` (si el examen real difiere $\ge 25\%$ del estimado, reclasificar ese mismo día).

---

### Superficie 1 — Top's Academy PWA (`$0 API`, Fluidez Diaria y Celular — `0` Features Nuevos en Semestre)
- **Uso exclusivo:** Automatizar operativa/álgebra de cursos **Cubeta B** y la base PD (ej. PDs 1–4) de cursos **Cubeta C/D** (`$0 API`, offline, celular).
- **Regla de Techo de Fluidez calibrado (`PL N°24` *Unlocking Activities*):**
  - El corte en cursos C/D se fija estrictamente en **`Proficient`** (nunca `Familiar`, para no lanzar al estudiante a hojas en blanco con memoria de trabajo saturada por álgebra básica).
  - Al alcanzar `Proficient` en una unidad de un curso C/D, se **bloquea la práctica nueva etiquetada por unidad** (evitando refugiarse en la zona de confort) y se mantiene únicamente: **(a)** repasos FSRS cortos y **(b)** **1 sesión semanal de `IronExamSession` / `CourseChallenge`** (interleaving sin etiqueta ni pistas, ya construido a `$0`) como puente hacia el papel.
- **Compuerta de M22:** Se respeta estrictamente M22 Fase 0 (`archetype` + log `N=1` + Sonda Fría) antes de cualquier cambio pedagógico futuro en la PWA.

---

### Superficie 2 — Milestone 23 Consolidado (`/tops-system2`, solo Cubeta C/D, 1–2×/semana en Lote)

- **Desacoplamiento:** Modos **0, A y C** operan desde el Día 1 con **`0` líneas de código en la PWA** (solo Modo B cruza opcionalmente el snapshot JSON de M22 Fase 0 cuando esté disponible).
- **Presupuesto duro de construcción:** Piloto manual de **2 semanas** con `tracker.md` + prompts limpios antes de automatizar nada pesado; implementación del skill MVP en **$\le 2\text{–}4$ horas**, sincronizado **exclusivamente con Git** (nunca `.git` dentro de Google Drive).

#### A. Los 3 Modos de `/tops-system2`
1. **Modo 0 — Triage Ligero (`1×/ciclo + post-PC1`):** Analiza exámenes pasados + sílabo y produce/actualiza `semester_triage.md` con reglas letales del profesor.
2. **Modo A+C — Simulacros Calibrados al Profesor C/D + Auditoría Multimodal con `SymPy`/`Z3` (`1–2×/semana`):**
   - **Generación o selección de simulacros tipo profesor C/D:** A partir de `content/*.pdf`, `courses/*.json` (`assumptions`) y exámenes pasados, Antigravity prepara hojas de examen calibradas al estilo exacto del docente:
     - *Formato Eloy (Rigor Formal + Contrasting Cases):* **15 min** de 2–3 *Lynchpins* en hoja en blanco (**definición formal exacta + par contrastante vecino + contraejemplo mínimo** donde falla exactamente 1 cláusula, p. ej. *Continuidad* vs. *Lexicográficas*, *memoria imperfecta* vs. *información imperfecta*, *Slutsky* vs. *Hicks*) + **35 min** de 1–2 *Boss Fights* con ruptura de supuestos (ej. *kink* no convexo, dotación de tiempo, construcción original desde cero).
     - *Formato Llanos/Saúl (Cadena Larga + Variety of Attention `PL N°29`):* Alterna semanas entre **(i) Micro-Bloque de Variedad de Atención (`15–20 min`)**: solo formulación *Stage-0* de 3 enunciados en prosa pura (*Analogical Examples*: variables, funcional, restricción dinámica, transversalidad y elección de método, sin álgebra) y **(ii) Cadena Completa (`45–50 min`)**: 1 problema entero desde prosa hasta trayectorias y diagrama de fase $(g,y)$ con **Encabezado de Restricción Dura** (método forzado + puntaje + tiempo).
     - *Regla anti-alucinación en exámenes generados:* Toda variante algebraica nueva generada por Antigravity **debe verificarse primero con Python/`SymPy`/`Z3`** antes de entregarse al alumno para garantizar que esté bien planteada y sin degeneraciones.
3. **Modo B — Post-Exam Transfer Ledger (`4–8×/ciclo`):** Al recibir una PC o parcial corregido real, clasifica cada punto perdido en 3 buckets — **(a) Fluidez $\to$ PWA**, **(b) Framing/Reglas Duras $\to$ Modo A+C (*Stage-0*)**, **(c) Prueba/Perturbación Abierta $\to$ Modo A+C (Boss Fights)** — actualiza `semester_triage.md` y evalúa los *Kill Switches*.

#### B. El Ciclo Cognitivo Completo del Lote Semanal (`~75 min`, siempre $\le 90\text{ min}$)
1. **Fase Offline (`45–50 min`, laptop CERRADA — Air-Gap físico):** Resolver el simulacro completo en papel físico con cronómetro.
2. **Pausa Opuesta (`10–15 min`, sin pantallas — `PL N°27` + retardo metacognitivo `LF`):** Alejarse del escritorio (caminar/estirarse) para proteger consolidación biológica y enfriar memoria de trabajo.
3. **Auto-Evaluación Previa (`5 min`, lápiz de otro color — `PL N°22` paso 3):** El alumno marca sus pasos dudosos y contrasta primero contra solucionario/apuntes si existen.
4. **Auditoría Multimodal Directa + Incorporación Inmediata (`10–15 min`):**
   - Sube las fotos directamente a Antigravity (sin ceremonia obligatoria de OCR línea por línea; Gemini lee la imagen nativamente y **solo pide confirmación de 1 línea si un símbolo/cuantificador del paso fallido es ilegible**; para diagramas de fase o árboles, el alumno agrega 3 líneas con sus invariantes cualitativos: punto silla, isoclinas, conjuntos de información).
   - **Salida del auditor (`Locked Single-Shot`):** entrega únicamente el **1.er fallo crítico** (+ contraejemplo ejecutado en `SymPy`/`Z3` o cita exacta a `assumptions`/PDF) **+** una lista muda de 1 línea con *flags* de pasos posteriores con error si existen (sin dar la solución, para no tardar 3 semanas en un problema largo). Violar el método forzado = **ROJO automático** aunque el resultado algebraico coincida.
   - **Incorporación Inmediata (`PL N°22` paso 5):** El alumno escribe en 1 línea **"¿Qué haré diferente la próxima vez?"** y **re-ejecuta en el acto (5–10 min en hoja limpia) únicamente el sub-paso fallido**. Al corregirlo, la brecha pasa a **`ÁMBAR`**.

#### C. Tracker Ligero en Markdown (`study_state/<curso>/tracker.md`, solo Git)
Actualizado automáticamente al cierre de cada sesión (cero llenado manual):
- **Encabezado de *Behavioral Inputs* (`LF # Rewards` y `# Self-Efficacy`):** métrica principal en verde por cumplir el proceso (*"Lotes offline completados del ciclo: `X / 24` ✅"*), evitando desmoralización por *outcome*.
- **Cola acotada a máx. 5 brechas abiertas** con **3 estados**:
  - 🔴 **`ROJO`:** fallo detectado aún sin incorporación inmediata.
  - 🟡 **`ÁMBAR`:** incorporación inmediata completada; bloqueado en cooldown **$\ge 48\text{–}72\text{h}$** pendiente de re-test en frío.
  - 🟢 **`VERDE`:** aprobado en hoja en blanco fría $\ge 48\text{–}72\text{h}$ después.
- **Delta de progreso parcial (1 línea por ítem):** p. ej. *"S2: falló en Stage-0 $\to$ S4: Stage-0 limpio, error solo en plano de fase"*.

---

## 4. Guardrails Duros, Prueba Piloto de 2 Semanas y *Kill Switches*

1. **Prueba Piloto de 2 Semanas (Anti-Procrastinación por Ingeniería):** Ejecutar primero 2 semanas reales usando únicamente `semester_triage.md`, `tracker.md` y el prompt/skill mínimo (`/tops-system2`) antes de escribir scripts auxiliares adicionales.
2. **6 Guardrails *Anti-Crutch*:** (1) Air-gap físico (PWA cerrada y laptop cerrada durante el bloque en papel); (2) Cero escritura hacia `masteryStorage`/FSRS; (3) `Locked Single-Shot` (cero pistas antes de entregar borrador completo); (4) `First-Failure-Only` + lista muda de *flags* + contraejemplo `SymPy`/`Z3`; (5) Techo de Fluidez en `Proficient` (con puente `IronExamSession`) antes de Boss Fights; (6) Encabezado de Restricción Dura (método distinto al pedido = `ROJO` automático).
3. **Criterios de Aceptación Falsables (`N=1`) y *Kill Switches*:**
   - **AC-1 (Cero Contaminación):** `0%` ítems in-app asistidos en chat; `0` mutaciones FSRS.
   - **AC-2 (Anclaje Formal):** $\ge 90\%$ de críticas algebraicas/formales respaldadas por `SymPy`/`Z3` o cita exacta a `assumptions`/PDF.
   - **AC-3 (Transferencia Externa):** Caída $\ge 20\text{ pp}$ de errores en Buckets `(b)+(c)` en $\ge 2$ parciales/simulacros reales sobre temas con $\ge 2$ lotes semanales.
   - **AC-4 (Adherencia Real):** $\ge 75\%$ de los lotes semanales planeados completados durante 4 semanas consecutivas con $\ge 70\%$ del tiempo dedicado a escritura activa del alumno.
   - **Kill Switch 1 (*Muleta*):** $> 2$ usos durante sesiones activas de la PWA o como solucionador de pistas $\to$ archivar el skill.
   - **Kill Switch 2 (*Falsos Positivos*):** $> 15\%$ falsos positivos en las primeras 10 auditorías $\to$ restringir auditoría estrictamente a contraejemplos `SymPy`/`Z3` + contraste contra solucionarios oficiales.
   - **Kill Switch 3 (*Fricción / Sin Transferencia*):** 2 semanas consecutivas de abandono o $< 10\%$ de errores reales en Buckets `(b)+(c)` tras 2 exámenes $\to$ congelar M23 y volver a papel puro + fluidez en PWA.
