# Propuesta V2 (MVP 50%-Cut Post-Auditoría): Triage Evaluativo de 20 Minutos, Anki FSRS-5 y Milestone 23 Consolidado (`/tops-system2`)

> **Estado:** Propuesta Revisada V2 (Construida con base en las observaciones de la 1.ª Auditoría *First Principles*; lista para auditoría independiente con `/learning-architect` y `/first-principles-critic`)  
> **Fecha:** 2026-12-08  
> **Ubicación Canónica:** `docs/investigaciones/06b_Propuesta_V2_MVP_50Cut_Triage_y_M23_Consolidado.md`  
> **Documentos Relacionados:** `docs/investigaciones/05_Auditoria_First_Principles_Adaptive_Expertise_y_Milestones.md`, `docs/investigaciones/06_Triage_Evaluativo_Free_Recall_Persistente_y_Sinergia_Antigravity.md`, `docs/future_milestones/FUTURE_MILESTONES.md` (M22 y M23)  
> **Población Objetivo:** Estudiante universitario de Economía (`N = 1`, UNMSM — Facultad de Ciencias Económicas) bajo restricción dura de tiempo semestral, techo de nota (`Nota <= 20`), `$0 API` en la PWA y `0` telemetría empírica acumulada en producción.

---

## 0. Contexto del Estudiante y Evidencia Empírica de Evaluaciones Reales

### 0.1. Planteamiento del Estudiante

El estudiante busca cerrar una brecha crítica en su ecosistema de estudio (**Top's Academy** + **Antigravity**): prepararse de forma óptima para **evaluaciones universitarias de alto calibre** sin desperdiciar horas en cursos cuyas evaluaciones no lo exigen.

1. **Varianza extrema entre profesores y techo de nota (`<= 20`):**
   - Desde cursos de "20 garantizado" (trabajos delegables o preguntas directas) y controles de lectura MC4 obvios, hasta exámenes de aplicación procedimental (4 problemas en 1.5–2h), exámenes de formulación desde prosa con método forzado, y exámenes abiertos de rigor formal sin números.
   - Sobre-invertir en cursos fáciles destruye el retorno por hora del semestre debido al techo de `20`. Al haber muchos profesores distintos en la facultad, conviene recolectar exámenes pasados al inicio del ciclo para ajustar la estrategia a cada curso.
2. **Hipótesis del *Free Recall* y la *Trampa del Progreso Invisible*:**
   - El estudiante intuye que el *free recall* organizado es el mejor mecanismo para exámenes de alto rigor, pero históricamente lo abandona porque **el progreso es invisible** y no hay bucle cerrado de repaso (a diferencia de Top's Academy, donde al abrir ve `25%`, unidades completadas, trampas activas y `Up Next`).
   - Top's Academy funciona muy bien para las **Prácticas Dirigidas (PDs)** operativas, pero **se queda corto** frente a exámenes formalmente rigurosos como **Eloy Ávalos** (Micro I) o el **Final de Mateco IV** (Llanos/Saúl).

### 0.2. Evidencia Empírica Adjunta (6 Evaluaciones Reales de UNMSM — Economía)

1. **Prácticas Dirigidas 1, 2, 3 y 4 — *Microeconomía I* (Padilla / Uzuriaga / Mendoza, 2025-I / 2026-I):**
   - `PD 1` (10 prob.): matrices de pagos, dominancia estricta, estrategias mixtas y creencias, mejor respuesta, árboles extensivos, subárboles y demostración de memoria imperfecta.
   - `PD 2` (16 prob.): simplex de loterías, VNM con $u(x)=\sqrt{x}$, equivalente cierto, prima de riesgo, linealidad en probabilidades, portafolio con $\ln(w)$, Cobb-Douglas (Marshallianas, Hicksianas, gasto, Shephard, Slutsky, VC, compensación Slutsky vs. Hicks) y soluciones de esquina.
   - `PD 3` (14 prob.): producción, costos, competencia perfecta a corto/largo plazo, impuesto unitario, Edgeworth cuasilineal/lineal, equilibrio walrasiano e interpretación (insulina/drogas: monopolio ordinario vs. discriminador).
   - `PD 4` (20 prob.): curva de contrato, FPU, demostraciones formales (Primer Teorema del Bienestar, imputaciones, superaditividad/convexidad/esencialidad, core vacío, covarianza estratégica), estabilidad walrasiana vs. marshalliana (incluyendo EDO no lineal de tatonnement) y equilibrio general $2\times 2$.
   - *Balance:* `~70–80%` derivaciones operativas/verificables (terreno de Top's Academy) + `~20–30%` demostraciones guiadas e interpretaciones.
2. **Examen 1 — *Microeconomía I* (Prof. Eloy Ávalos, 2026-I — 20 pts, 0 cálculos numéricos):**
   - **Pregunta 1 (5 pts = 25%, 1 pt c/u) — *"Defina correctamente"*:** `1.1` Utilidad esperada; `1.2` Axioma de continuidad de las preferencias; `1.3` Información imperfecta; `1.4` Decisión en forma estratégica; `1.5` Efecto sustitución bajo el criterio de Slutsky. *(Exige dominio, cuantificadores y precisión terminológica exacta).*
   - **Pregunta 2 (15 pts = 75%, 5 pts c/u) — *"Responda de forma precisa"*:**
     - `2.1` Oferta laboral $(c, \sigma)$ con $T=\bar{T}$ y precios $(p,w)$: descomposición formal e interpretativa del efecto total ante un cambio del precio (Slutsky con efecto dotación).
     - `2.2` Preferencias regulares $u_i(x_1,x_2)$, $p_2=1$, con **descuento de $r\%$ por cada unidad adicional de $B1$ hasta $\bar{x}_1$** (**restricción presupuestaria no convexa con *kink***): explicar condiciones del óptimo del hogar *(la tangencia clásica falla; posibles óptimos múltiples, esquina o solución en el kink)*.
     - `2.3` **Construcción original de par contrastante:** describir los elementos de dos situaciones de decisión estratégica cuya única diferencia sea memoria perfecta vs. imperfecta, y representarlas mediante árboles.
3. **Examen Final — *Matemática para Economistas IV* (Dr. Abraham Llanos / Mgtr. Saúl Elguera — 27 pts ofertados, elegir 2 de 3):**
   - **Reglas duras letales:** (a) Resolver los 3 problemas penaliza la nota máxima a **5/20**; (b) `P1 (7 pts) + P2 (10 pts)` fija un techo matemático de **17/20** (solo `P2 + P3` permite `20/20`); (c) **Método forzado obligatorio** (*"Los resultados obtenidos mediante otros métodos no serán considerados válidos"*).
   - **P1 (7 pts):** Prosa pura de ahorro vitalicio con $U(C_t)=\frac{C_t^{1-\gamma}}{1-\gamma}$, salario $w$, tasa $r$, $S(0)=S(T)=0$ $\to$ formular restricción dinámica $\dot{S}_t = rS_t + w - C_t$ y resolver **obligatoriamente por Cálculo de Variaciones**.
   - **P2 (10 pts):** $\max -\frac{1}{2}\int_0^\infty (\theta y_t^2 + \delta g_t^2)\,dt$ s.a. $y(0)=y_0$, $\dot{y}=\alpha y_t + \beta g_t$, $\lim_{t\to\infty} y_t=0$ $\to$ Pontryagin $\to$ sistema de EDOs en $(y,g)$ $\to$ clasificar equilibrio y **esbozar diagrama de fase en $(g,y)$**.
   - **P3 (10 pts):** Prosa pura de inventarios y producción (empresa ABC, pedido $W$ en $N$ meses, costo proporcional $\alpha>0$ + almacenamiento) $\to$ formular modelo desde prosa y resolver.

---

## 1. Diagnóstico *First Principles* Consolidado (Restricciones Duras)

1. **Riesgo #1 — Procrastinación Productiva por Ingeniería:** Top's Academy ya acumula 20 milestones cerrados, 6 pendientes y `0` telemetría empírica de aprendizaje real en producción. Construir nuevos `qtypes` en React/C2C o integraciones móviles entrega dopamina de "avance", pero **0 transferencia** a Eloy o Llanos. Cualquier solución nueva debe tener presupuesto duro de construcción **$\le 4$ horas totales** y **0 líneas nuevas en la PWA** durante el semestre.
2. **Economía del Tiempo con Techo en 20:** $\max \sum w_c \min(20, f_c(t_c))$. Invertir en cursos Régimen A tiene productividad marginal nula; el salto real de `12/20` a `18+/20` en cursos C/D proviene de:
   - **Eloy:** `+3 pts` en definiciones formales exactas (`2/5 -> 5/5`) y `+4 pts` en ruptura de supuestos/construcción (`10/15 -> 14/15`).
   - **Llanos/Saúl:** respeto estricto de reglas duras (`P2+P3` y método forzado) + sostener cadenas de 35–45 min desde prosa hasta el diagrama de fase.
3. **Resolución de la *Trampa del Progreso Invisible* sin Fricción Diaria Mortal:** Un tablero persistente (`state.json` $\to$ `board.md`) resuelve la invisibilidad y cierra el bucle (*lo ROJO no pasa a VERDE hasta aprobarse en frío $\ge 72\text{h}$ después*), **pero muere en la Semana 3 si se intenta usar a diario** por la fricción de `papel -> foto celular -> PC -> OCR -> esperar 30s`. Por tanto, la auditoría System-2 debe operar exclusivamente en **lotes offline-first de 45–60 min, 1–2 veces/semana**.

---

## 2. Propuesta V2: El Sistema Operativo Mínimo de 3 Piezas (MVP 50%-Cut)

### Pieza 1 — Hoja de Triage de 20 Minutos (`semester_triage.md`, sin código ni skill aparte)
- **Frecuencia:** 20 minutos en Semana 1 (con exámenes pasados + sílabo) + **re-triage obligatorio de 5 minutos tras la Evaluación #1 (PC1)** para blindarse contra *professor drift*.
- **Formato rígido (15 líneas para todo el ciclo, 5 columnas):**
  1. `Curso & Régimen`: estrictamente 3 rutas discretas (`A`: mínimo viable **sin C2C** | `B`: solo Top's Academy | `C/D`: Top's Academy con techo de fluidez + Boss Fights en papel).
  2. `Reglas Letales del Prof.`: penalizaciones, combinaciones con techo `<20`, métodos forzados, `%` definiciones vs. prosa vs. numérico.
  3. `Tope Semanal de Horas (% de T)`.
  4. `Exámenes Semilla` (PDFs recolectados).
  5. `Verificación Post-PC1` (si el formato real diverge $\ge 25\%$, reclasificar ese mismo día).
- **Qué elimina:** Elimina el "recetario científico de 8 técnicas por profesor" (falsa precisión: *practice testing* y *spacing* son universales; *worked examples* dependen del conocimiento previo del estudiante por *Expertise Reversal Effect*, no del estilo del profesor).

### Pieza 2 — Capa Diaria de Cero Fricción y Cero Código Nuevo (`$0`, móvil + PC)
1. **Top's Academy PWA (ya construida):**
   - Uso pleno para cursos **Régimen B** y para la base procedimental (PDs 1–4) de cursos **Régimen C/D**.
   - **Regla de Techo de Fluidez (anti zona de confort):** En cursos Régimen C/D, cuando una unidad alcanza `Familiar`/`Proficient` en la PWA, **se prohíbe farmear sesiones nuevas** de esa unidad en la app (solo se mantienen repasos FSRS) y esas horas se reasignan obligatoriamente a Boss Fights en papel.
2. **Anki con FSRS-5 nativo (solo cursos Régimen D tipo Eloy — `0` código en React/C2C):**
   - Antigravity extrae en 15 min las **25–40 definiciones formales clave** del curso a un `.tsv` con **3–4 cláusulas atómicas verificables** en el reverso (dominio, cuantificadores, equivalencia exacta).
   - **Protocolo físico anti-IoED:** prohibido responder "en la mente"; se escribe la definición en papel borrador antes de voltear, y **1 sola cláusula omitida = `Again` (regla todo-o-nada)**.
   - Validación externa semanal mediante el sprint ciego de 5 definiciones en la Pieza 3.

### Pieza 3 — Milestone 23 Consolidado (`/tops-system2` MVP, $\le 4\text{ h}$ de construcción, 1–2×/semana solo en C/D)
Absorbe completamente el Harness Persistente dentro de **Milestone 23** (cero sistemas paralelos), con **3 ajustes respecto a la versión previa de M23**:
1. **Desacoplamiento de M22 Fase 0 para Modos A y C:** Auditar pruebas y Boss Fights en papel con `SymPy`/`Z3` requiere `0` código en la PWA y puede operar desde el Día 1 (solo el Modo B usa el export JSON de M22 cuando exista).
2. **Tablero Persistente con Bucle Cerrado (`study_state/<curso>/state.json` $\to$ `board.md`):**
   - Al abrir sesión, muestra `%` de cobertura, ítems en **ROJO** (brechas abiertas que **no pasan a VERDE hasta aprobar una nueva hoja en blanco $\ge 72\text{h}$ después**) y **1 sola acción siguiente (`Up Next`)**.
   - **Sincronización exclusiva con Git** (`commit/push` limpio entre PCs; **prohibido** meter `.git` dentro de Google Drive).
3. **Promoción de Modo C (*Cold Framing / Boss Fights*) al MVP para cursos C/D:** Dado que los exámenes reales de Eloy y Llanos ya prueban empíricamente el cuello de botella en formulación/perturbación/construcción, no se espera a perder el Parcial 1 para activarlo.

#### Protocolo Operativo Semanal *Offline-First* en Lote (45–60 min)
- **Fase Offline (45 min, laptop CERRADA):**
  - *Bloque tipo Eloy:* `10 min` Sprint ciego de 5 definiciones en hoja en blanco + `35 min` 1–2 Boss Fights reales o con ruptura de supuestos (ej. *kink* no convexo, construcción de árboles contrastantes, Slutsky con dotación).
  - *Bloque tipo Llanos/Saúl:* `45–60 min` 1–2 problemas completos de prosa $\to$ formulación *Stage-0* con **método forzado** $\to$ trayectoria completa + plano de fase a mano.
- **Fase Auditoría en 1 Lote (10–15 min):**
  - Transferencia en 1 clic de las fotos (*LocalSend* / *Phone Link* preconfigurado en Semana 1) $\to$ **Compuerta de Confirmación OCR** $\to$ auditoría **Locked Single-Shot + First-Failure-Only + contraejemplo ejecutado en `SymPy`/`Z3`** + **Encabezado de Restricción Dura** *(usar un método distinto al pedido marca el intento como ROJO automático aunque el resultado coincida)* $\to$ actualización automática de `state.json` y `board.md`.
- **Cierre Post-Examen (Modo B, 4–8×/ciclo):** Autopsia de cada PC/Parcial real clasificando cada punto perdido en `(a) Fluidez`, `(b) Framing` o `(c) Prueba Abierta` para re-calibrar horas y evaluar *Kill Switches*.

---

## 3. Cortes Explícitos (>50% del Alcance Original Eliminado)

- ❌ **Corte total de Módulo 1 en la PWA (`Micro-Recall` en React/C2C):** ROI negativo (`1.5–3 d` de código + deuda) y violación de la compuerta empírica de M22 Fase 0; reemplazado por Anki FSRS-5 + sprint semanal.
- ❌ **Corte total del fallback de prompts en Gemini Móvil:** Sin `SymPy`/`Z3` ni PDFs locales inyecta falsa confianza Sistema 1, rompe el cierre de estado, viola *Transfer-Appropriate Processing* (chatear en el bus $\neq$ dibujar árboles/planos de fase) y abre puerta a muleta LLM.
- ❌ **Corte del recetario de 8 técnicas científicas por profesor** y del ***free recall* genérico de "todos los temas"**.
- ❌ **Corte de sistemas paralelos a M23** y de la **mezcla Git + Google Drive**.
- ❌ **Congelamiento de ingeniería durante el semestre:** no bloquear el estudio esperando M19 `k=4`, M9 Fase B ni M22 Fase 1.

---

## 4. Los 6 Candados Mecánicos Conductuales y Cognitivos

| Riesgo / Modo de Fallo | Candado Mecánico en Propuesta V2 |
| :--- | :--- |
| **1. Procrastinación por ingeniería** | Presupuesto duro $\le 4\text{ h}$ para `/tops-system2` MVP; `0` features nuevos en React/C2C durante clases. |
| **2. Zona de confort (sobre-fluidez en PWA)** | **Techo de Fluidez en C/D:** al llegar a `Proficient` en la PD, prohibido abrir sesiones nuevas en PWA; pasar a Boss Fights en papel. |
| **3. Abandono por fricción foto $\to$ PC** | Operación en **lote semanal (1–2×/sem)**, nunca diario + puente 1 clic (*LocalSend*/*Phone Link*) configurado en Semana 1. |
| **4. Auto-engaño en definiciones (*IoED*)** | Papel borrador obligatorio + regla todo-o-nada en Anki + sprint ciego semanal de 5 definiciones auditado por System-2. |
| **5. Muleta LLM (*Cognitive Offloading*)** | Air-gap físico (laptop cerrada) + `Locked Single-Shot` + `First-Failure-Only` + **Kill Switch 1** ($>2$ usos como muleta $\to$ archivar skill). |
| **6. Ceguera a reglas duras de examen** | **Encabezado de Restricción Dura** en cada Boss Fight (método forzado + puntaje + tiempo); otro método = **ROJO automático**. |

---

## 5. Preguntas para la Auditoría Independiente (`/learning-architect` + `/first-principles-critic`)

Un auditor independiente debe someter esta **Propuesta V2** al rigor combinado de `/learning-architect` (ciencia cognitiva basada en la base de conocimiento del skill) y `/first-principles-critic` (desmontaje implacable de supuestos ocultos y analogías prestadas):
1. **¿Qué supuestos ocultos o puntos ciegos persisten en esta Propuesta V2?** (¿El primer auditor cortó demasiado, dejó un punto ciego cognitivo grave, o introdujo sus propios supuestos no probados —ej. sobre Anki, el lote semanal de 45–60 min, el *Techo de Fluidez*, la *Consolidación* o *Feedback Loops*?)
2. **Evaluación desde `/learning-architect`:** Contrastando explícitamente contra `learning-fundamentals.md` y `practice-of-learning.md` (*Sailing Framework*, *Expertise Reversal Effect*, *Deliberate Practice Cycle: Information $\to$ Interpretation $\to$ Incorporation*, *Contrasting Cases*, *Lynchpins*, *3 Varieties*, *Intentional Breaks*, *Desirable Difficulties*): ¿dónde acierta V2 y dónde falla cognitivamente?
3. **Evaluación desde `/first-principles-critic`:** Exponer 2–4 supuestos no probados incrustados en V2, separar verdades fundamentales de convenciones/analogías, y señalar el **mayor riesgo real de fracaso en un semestre universitario**.
4. **Veredicto final:** ¿V2 está lista para ejecutarse, o qué 1–3 ajustes quirúrgicos son indispensables antes de tocar cualquier archivo o empezar a estudiar?
