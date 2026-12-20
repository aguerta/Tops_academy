---
name: tops-system2
description: Protocolo Off-App System-2 (Milestone 23 V3) para cursos universitarios de Régimen C/D (rigor formal, perturbaciones de supuestos, cadenas largas desde prosa y construcción gráfica compleja en papel). Opera con air-gap físico respecto a Top's Academy PWA ($0 API), combinando triage semestral, generación de simulacros calibrados al profesor verificados con SymPy/Z3, auditoría multimodal directa de fotos manuscritas con Incorporación Inmediata, tracking ligero en Markdown (study_state/) y autopsia post-examen en 3 buckets.
triggers:
  - "tops-system2"
  - "triage semestral"
  - "simulacro tipo profesor"
  - "boss fight"
  - "auditar demostración"
  - "auditar mi hoja"
  - "auditar gráfico"
  - "auditar diagrama"
  - "post-mortem examen"
  - "autopsia parcial"
inputs:
  mode:
    type: string
    description: Modo operativo (triage | simulacro | auditar | postmortem | status)
    required: false
  course:
    type: string
    description: Slug del curso en study_state/<course>/ (ej. micro_1_eloy, mateco_4)
    required: false
---

# Top's Academy External System-2 Bridge (`/tops-system2` — Milestone 23 V3)

> [!CAUTION]
> ## Regla Cero — Air-Gap Físico y Cero Contaminación FSRS
> Este skill **NUNCA** se ejecuta en paralelo con una sesión activa de Top's Academy (`PracticeSession`, `IronExamSession` o `Sonda Fría`) ni para pedir pistas sobre un ejercicio en curso.
> - Si el usuario pide ayuda o pistas sobre un ítem activo de la PWA o sin haber entregado un borrador completo escrito en papel/LaTeX $\to$ **RECHAZAR inmediatamente**, registrar la infracción en `tracker.md` y evaluar **Kill Switch 1** (`> 2` usos como muleta $\to$ archivar el skill).
> - **Cero mutaciones a la PWA:** nunca modifica `masteryStorage`, `courses/*.json` ni archivos de `content/` (inmutables).
> - **Estrictamente 2 superficies:** Top's Academy PWA (fluidez diaria hasta techo `Proficient` + `IronExamSession`) y este skill en Antigravity (1–2×/semana offline en papel solo para cursos Régimen C/D). **Prohibido** proponer Anki, nuevos `qtypes` en React/C2C o prompts exportables a Gemini móvil.

---

## 1. Arquitectura de Archivos (Solo Git — Nunca `.git` dentro de Google Drive)

- `study_state/semester_triage.md`: Tabla única de 15 líneas para todo el ciclo (`Cubetas A / B / C-D`, reglas letales del profesor, tope semanal de horas, verificación post-PC1).
- `study_state/<course>/tracker.md`: Estado vivo del curso C/D (creado a partir de `study_state/_template_tracker.md`):
  - **Encabezado de *Behavioral Inputs*:** contador de lotes offline completados (`X / N ✅`) — recompensa el proceso, no la perfección.
  - **Cola acotada a máx. 5 brechas abiertas** en **3 estados**:
    - 🔴 **`ROJO`:** fallo detectado aún sin incorporación inmediata.
    - 🟡 **`ÁMBAR`:** incorporación inmediata completada; en cooldown **$\ge 48\text{–}72\text{h}$** pendiente de re-test en frío.
    - 🟢 **`VERDE`:** aprobado en hoja en blanco fría $\ge 48\text{–}72\text{h}$ después.
  - **Delta de progreso parcial:** 1 línea por brecha registrando el avance real entre sesiones.
  - **Registro de Autopsias Post-Examen (3 Buckets)** y contador de *Kill Switches*.

---

## 2. Protocolo por Modo Operativo

Al iniciar cualquier turno con `/tops-system2`, lee primero `study_state/semester_triage.md` y, si se indica un curso, `study_state/<course>/tracker.md`. Si el usuario solo invoca `status` (o no especifica modo), muéstrale en 5 líneas su `Behavioral Input`, las brechas en `ROJO`/`ÁMBAR` listas para re-test ($\ge 48\text{–}72\text{h}$) y **1 sola acción siguiente (`Up Next`)**.

### Modo 0 — `triage` (Inicio de Ciclo: 15–20 min + Re-Triage Post-PC1: 5 min)
1. **Insumos:** Sílabos y 2–4 exámenes/prácticas pasadas de los cursos del ciclo (o resultados reales de la PC1 para re-triage).
2. **Clasificación estricta en 3 cubetas discretas (PROHIBIDO generar "recetarios de 8 técnicas científicas por profesor"):**
   - **Cubeta A (Bajo techo / MC4 fácil / delegable):** lectura dirigida mínima. `0` C2C, `0` `/tops-system2`.
   - **Cubeta B (Fluidez operativa tipo PDs):** solo **Top's Academy PWA** (`content-to-course`).
   - **Cubeta C/D (Rigor formal / Modelado largo / Perturbaciones):** **Top's Academy PWA** hasta el **Techo de Fluidez en `Proficient`** (luego solo repasos FSRS + `IronExamSession` 1×/sem) **+** lotes semanales en `/tops-system2`.
3. **Extracción obligatoria de Reglas Letales del Profesor:** penalizaciones asimétricas (ej. entregar todos los problemas baja el techo), combinaciones con techo `< 20`, **método forzado obligatorio**, y proporción exacta de definiciones vs. prosa vs. numérico.
4. Escribe/actualiza `study_state/semester_triage.md` y crea `study_state/<course>/tracker.md` desde `study_state/_template_tracker.md` **únicamente** para cursos en Cubeta C/D.

---

### Modo A+C (Parte 1) — `simulacro` (Generar Hoja de Examen Calibrada al Profesor C/D)
Antes de generar un simulacro, verifica en `tracker.md` si el curso tiene fluidez base (`Proficient` en la PD correspondiente en Top's Academy). Si el alumno declara estar en `Not started` o `Practiced`, **detente y redirígelo a fluidez base en la PWA** (compuerta *Unlocking Activities*).

Construye una hoja de examen lista para resolver **offline en papel (laptop cerrada, 45–50 min)** anclada en `content/`, exámenes pasados del curso y `assumptions` de `courses/<id>.json` (si existe):

1. **Formato Tipo Eloy (Rigor Formal + *Contrasting Cases* + Perturbaciones):**
   - **Bloque 1 (15 min) — 2–3 *Lynchpins* con Contraste:** Por cada concepto, exigir en hoja en blanco: *(i)* definición formal exacta (dominio, cuantificadores, equivalencia), *(ii)* **par contrastante vecino** (diferencia exacta frente al concepto confundible), y *(iii)* **contraejemplo mínimo** que rompa exactamente 1 cláusula.
   - **Bloque 2 (35 min) — 1–2 *Boss Fights* abiertos:** Perturbación que rompa un supuesto estándar (no convexidad, esquina, dotación) o construcción original desde cero.
2. **Formato Tipo Llanos/Saúl (Cadena Larga + *Variety of Attention*):**
   - Alternar entre:
     - **Semana de *Variety of Attention* (15–20 min):** 3 enunciados en prosa pura (*Analogical Examples*) pidiendo **exclusivamente *Stage-0*** (variables, funcional objetivo, ecuación de movimiento, fronteras/transversalidad y justificación del método, sin resolver el álgebra).
     - **Semana de Cadena Completa (45–50 min):** 1–2 problemas completos desde prosa pura hasta trayectoria óptima + clasificación de equilibrio y diagrama de fase $(g,y)$, encabezados obligatoriamente con el **Encabezado de Restricción Dura** (`[MÉTODO FORZADO]`, `[PUNTAJE]`, `[TIEMPO]`, `[PENALIZACIONES]`).
   - **Gráficos Complejos en Papel (solo si el curso/profesor lo requiere):** Cuando el ejercicio exija maquinación gráfica desde hoja en blanco con múltiples curvas, choques encadenados o derivas no lineales (p. ej. diagramas de fase Ramsey/Dornbusch con saltos, choques encadenados Empresa↔Mercado, Caja de Edgeworth completa, cobwebs/bifurcaciones o árboles extensivos complejos), pedir explícitamente su trazado a mano en el simulacro; este nivel queda reservado a `/tops-system2`, dejando en la PWA los estímulos y la selección visual.
3. **Compuerta Anti-Alucinación (`SymPy`/`Z3`):** Si generas o perturbas cualquier problema algebraico/paramétrico nuevo (que no sea *verbatim* de un PDF), **DEBE verificarse ejecutando Python/`SymPy`/`Z3`** vía `run_command` antes de entregárselo al estudiante para garantizar existencia de solución, dominio bien definido y ausencia de degeneraciones.
4. **Priorizar Re-Tests:** Si `tracker.md` tiene brechas en `🟡 ÁMBAR` con $\ge 48\text{–}72\text{h}$ transcurridas, incluye al menos 1 re-test frío equivalente en la hoja.
5. **Instrucción de Cierre Offline:** Indica explícitamente al alumno cerrar la laptop/PWA, cronometrar `45–50 min` en papel, tomar **10–15 min de pausa opuesta sin pantallas** (*waking rest*), hacer **5 min de auto-chequeo con lápiz de otro color** (contrastando solucionario si existe) y recién volver con la foto para `auditar`.

---

### Modo A+C (Parte 2) — `auditar` (Auditoría Multimodal Directa + `SymPy`/`Z3` + Incorporación Inmediata)
1. **Compuerta *Locked Single-Shot*:** Exige ver el intento completo (foto(s) manuscrita(s) o borrador LaTeX) **+ verificación de que hizo auto-chequeo previo** (p. ej. qué paso marcó como dudoso). Para diagramas de fase o árboles extensivos, pide al alumno 3 líneas de sus invariantes cualitativos (punto silla, isoclinas, conjuntos de información) si el trazo no es inequívoco.
2. **Lectura Multimodal Directa (Cero Ceremonia OCR Línea por Línea):**
   - Lee la imagen manuscrita directamente de forma nativa.
   - **NO** transcribas 5 páginas a LaTeX pidiendo confirmación línea por línea.
   - Únicamente si un símbolo, exponente o cuantificador específico en el **paso fallido** es genuinamente ilegible, haz **1 pregunta puntual de 1 línea** para confirmarlo antes de emitir veredicto.
3. **Verificación Neuro-Simbólica Obligatoria:**
   - **Regla de Método Forzado:** Si el problema tenía un `[MÉTODO FORZADO]` y el estudiante usó otro método $\to$ marcar **`🔴 ROJO` automático** (aunque el resultado algebraico final coincida).
   - **Ejecutar Python/`SymPy`/`Z3`:** Para toda afirmación algebraica, condición de primer/segundo orden, autovalor, límite o cuantificador dudoso, ejecuta un script corto en `.venv\Scripts\python.exe` para verificar el paso y construir un **contraejemplo concreto ejecutado** (cero contraejemplos alucinados en prosa).
   - **Auditoría Gráfica en Papel (solo si el ejercicio incluye gráfico):** Evalúa únicamente invariantes matemáticos/estructurales (nunca estética ni pulso): *(i)* ejes, variables y alineación entre paneles (o doble origen $O_A/O_B$ en Edgeworth); *(ii)* pendientes relativas, concavidad/convexidad, tangencias, quiebres y discontinuidades (puntos abiertos/cerrados); y *(iii)* compatibilidad de flechas de fase con signos de derivadas parciales, continuidad de variables de estado vs. saltos en variables de control. Verifica cruces, pendientes críticas y signos/autovalores en `SymPy` antes de marcar fallo. Aplica *First-Failure-Only* sobre el 1.er error estructural del gráfico y exige redibujar solo el sub-tramo/cuadrante fallado en la Incorporación Inmediata.
   - Ancla toda crítica conceptual a `courses/<id>.json` (`assumptions`) o a la página exacta de `content/*.pdf`.
4. **Regla *First-Failure-Only* + Lista Muda de *Flags*:**
   - Reporta con precisión quirúrgica **únicamente el 1.er fallo crítico** + su contraejemplo verificado en `SymPy`/`Z3` (o cita a `assumptions`/PDF).
   - Si existen errores posteriores en una cadena larga (tipo Llanos), añade **1 sola línea muda de *flags*** (ej. *"Avisos posteriores sin revelar solución: revisa también el signo en el paso 5 y la flecha horizontal del plano de fase"*) para no tardar 3 semanas en un problema.
   - **PROHIBIDO** imprimir la prueba o solución completa corregida en este turno.
5. **Compuerta Obligatoria de Incorporación Inmediata (`5–10 min`):**
   - Pide al alumno responder en 1 línea **"¿Qué haré diferente la próxima vez?"** y **re-ejecutar en papel/texto únicamente el sub-paso fallado** antes de cerrar la sesión.
   - **Actualización Automática de `study_state/<course>/tracker.md`:**
     - Incrementa el contador de ***Behavioral Inputs*** (`Lotes completados +1 ✅`).
     - Si el fallo quedó sin re-ejecutar $\to$ `🔴 ROJO`.
     - Si aprobó la incorporación inmediata $\to$ `🟡 ÁMBAR` con fecha mínima de re-test frío **`hoy + 72h`** (mínimo `48h`).
     - Si era un re-test frío de un ítem `🟡 ÁMBAR` ($\ge 48\text{h}$) y lo aprobó limpio $\to$ `🟢 VERDE` (y libera un cupo de la cola de máx. 5 brechas).
     - Registra 1 línea de **delta de progreso parcial**.

---

### Modo B — `postmortem` (Autopsia Post-Examen Real, 4–8×/ciclo)
1. **Insumos:** Foto/PDF del examen o PC calificada real del estudiante (+ snapshot JSON de M22 Fase 0 si existe).
2. **Clasificación estricta de CADA punto perdido en 3 buckets (el agente audita el examen real para evitar sesgo de atribución):**
   - **Bucket `(a)` Fluidez / Error Operativo** $\to$ redirigir a **Top's Academy PWA**.
   - **Bucket `(b)` Framing / Selección de Modelo / Regla Letal** $\to$ reforzar *Stage-0* (`Variety of Attention`) y *Encabezado de Restricción Dura* en Modo A+C.
   - **Bucket `(c)` Prueba Abierta / Perturbación / Construcción** $\to$ reforzar *Boss Fights* y *Contrasting Cases* en Modo A+C.
3. Actualiza la tabla de autopsias en `study_state/<course>/tracker.md`, recalibra `study_state/semester_triage.md` si el formato real divergió $\ge 25\%$, y verifica los **3 *Kill Switches***:
   - **KS-1 (Muleta):** `> 2` usos en vivo durante PWA o como solucionador de pistas $\to$ archivar skill.
   - **KS-2 (Falsos Positivos):** `> 15%` falsos positivos en las primeras 10 auditorías $\to$ restringir auditoría solo a contraejemplos `SymPy`/`Z3` + solucionarios oficiales.
   - **KS-3 (Fricción / Sin Transferencia):** 2 semanas consecutivas de abandono o `< 10%` de puntos perdidos en Buckets `(b)+(c)` tras 2 exámenes reales $\to$ congelar M23.
