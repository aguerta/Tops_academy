# Documento Canónico de Análisis y Propuesta: Triage Evaluativo por Profesor, *Free Recall* Persistente y Arquitectura Multi-Capa (Top's Academy + Antigravity)

> **Estado:** Borrador Canónico de Investigación (Pendiente de Auditoría Independiente *First Principles*)  
> **Fecha:** 2026-12-08  
> **Ubicación Canónica:** `docs/investigaciones/06_Triage_Evaluativo_Free_Recall_Persistente_y_Sinergia_Antigravity.md`  
> **Predecesor Directo:** `docs/investigaciones/05_Auditoria_First_Principles_Adaptive_Expertise_y_Milestones.md`  
> **Población Objetivo:** Estudiante universitario de Economía (`N = 1`, UNMSM — Facultad de Ciencias Económicas) optimizando aprendizaje profundo y calificación bajo restricción de tiempo semestral y techo de nota (`Nota <= 20`).

---

## 0. Contexto del Estudiante y Evidencia Empírica de Evaluaciones Reales

### 0.1. Planteamiento del Estudiante ("Lo que comenta el estudiante dado estas evaluaciones")

El estudiante busca cerrar una brecha crítica en su ecosistema de estudio actual (**Top's Academy** + **Antigravity**): prepararse de forma óptima para **evaluaciones universitarias de alto calibre** sin desperdiciar tiempo en cursos o evaluaciones que no lo ameritan.

Sus observaciones centrales parten de la experiencia real en la universidad:

1. **Varianza extrema entre profesores y evaluaciones:**
   - **Nivel mínimo ("20 garantizado"):** Trabajos de investigación ampliamente delegables o preguntas directas que se resuelven con una lectura rápida.
   - **Controles de lectura MC4 básicos:** Quizzes vigilados de 4 alternativas donde una respuesta sobresale con facilidad por reconocimiento o descarte.
   - **Controles de lectura estrictos (Bloom *Analyze/Evaluate*):** Quizzes donde las 4 alternativas exigen análisis conceptual fino y no memoria literal.
   - **Exámenes de aplicación / resolución (4 problemas en 1.5–2 horas):** Aquí la varianza vuelve a abrirse drásticamente:
     - *Tipo procedimiento directo:* Te dan el modelo y pides aplicar una fórmula o método estándar.
     - *Tipo formulación desde prosa:* Te entregan un párrafo/contexto sin ecuaciones y debes **construir el modelo** (variables, objetivo, restricción dinámica, fronteras) y luego resolverlo con un método forzado.
     - *Tipo perturbación / situación hipotética fuera de molde:* Te presentan una situación no estándar o un quiebre de supuestos y te piden evaluar/explicar cómo se comporta el óptimo en base a las propiedades del curso.
     - *Tipo examen abierto formal-interpretativo:* Te dan conceptos o situaciones sin números y exigen tanto **precisión formal rigurosa** (definiciones, condiciones, demostraciones, construcción de ejemplos) como **interpretación económica**.

2. **Restricción de optimización con techo de nota (`<= 20`):**
   - El estudiante señala que *"de nada sirve hacer problemas muy difíciles —o tal vez sí sirven para el conocimiento—, pero el costo de oportunidad del tiempo no vale la pena"* si el profesor solo evaluará con un control de lectura MC4. La nota tiene techo en `20`; sobre-invertir en un curso fácil roba horas vitales a cursos de alta exigencia formal.
   - Como en la facultad existen muchos más que dos profesores y todos evalúan distinto, propone recolectar **exámenes pasados al inicio del semestre** para analizar con Antigravity cómo estructura cada profesor su curso, qué niveles de la Taxonomía de Bloom demanda realmente, y cuál —entre **todas las técnicas de estudio con evidencia científica**— resulta más **costo-eficiente** para cada curso.

3. **La Hipótesis del *Free Recall* y el Problema de la Visibilidad Conductual:**
   - **Hipótesis inicial del estudiante:** Lo ideal cognitivamente sería hacer *free recall* organizado de todos los temas (clase aprendida $\to$ clase repasada y practicada).
   - **Por qué históricamente le ha fallado:** **Invisibilidad del progreso (*Invisible Progress Trap*) y falta de gratificación/bucle cerrado.**
     - En *free recall* libre (o pidiéndole a un chat de IA que evalúe tu *free recall*), ves qué te falta en ese momento, pero el progreso *"está ahí, pero no lo ves"*: al volver días después, el chat no te dice *"hiciste este free recall hace 6 días, ahora toca repasar, estos 3 huecos siguen abiertos y aún no los has corregido en frío"*. Tener que autogestionar proactivamente cuándo repetir cada *free recall* genera alta fricción ejecutiva y abandono.
     - En contraste, en **Top's Academy** abres la app y ves de inmediato: *"estás en 25%, ya completaste X, te falta Y, tienes 6 trampas activas, toca reparar Z"*.
   - **El techo actual de Top's Academy:** Para las **Prácticas Dirigidas (PDs)** de corte operativo/numérico, Top's Academy funciona muy bien. Pero para exámenes formalmente rigurosos (como **Eloy Ávalos** en Microeconomía I o el **Final de Mateco IV** de Llanos/Saúl), Top's Academy **se queda corto** porque se concentra en prácticas numéricas/fragmentadas y no en definiciones formales desde cero, perturbaciones no estándar ni desarrollos abiertos completos.

---

### 0.2. Evidencia Empírica Adjunta (6 Evaluaciones Reales de UNMSM — Economía)

Las siguientes evaluaciones reales entregadas por el estudiante constituyen la verdad terreno (*ground truth*) sobre la que se construye este análisis:

#### A. Prácticas Dirigidas 1, 2, 3 y 4 — *Microeconomía I* (Ivan Padilla / Joel Uzuriaga / Bradd Mendoza, UNMSM 2025-I / 2026-I)
- **PD 1 (3 págs., 10 problemas):** Teoría de decisión y juegos en forma estratégica y extensiva — matrices de pagos, dominancia estricta, pagos esperados con estrategias mixtas y creencias, función de mejor respuesta $\varphi_i^\Theta$, longitud de árboles, conteo y enumeración de estrategias, subárboles, verificación de estrategia mixta $\sigma$, y **demostración de memoria imperfecta** en árboles con conjuntos de información (Figuras 1–3, Casos 1 y 2).
- **PD 2 (5 págs., 16 problemas):** Elección bajo incertidumbre y Óptimo del hogar — loterías en el simplex $(p_1, p_2)$, combinaciones convexas, curvas de igual valor esperado, utilidad esperada VNM con $u(x)=\sqrt{x}$, equivalente cierto, prima de riesgo, **demostración de linealidad en probabilidades**, TMS entre probabilidades en el simplex, portafolio óptimo con $u(w)=\ln(w)$, recta presupuestaria con subsidio, Cobb-Douglas $x_1^{1/3}x_2^{2/3}$ (Marshallianas, Hicksianas, función de gasto, identidad de dualidad, Lema de Shephard, ecuación de Slutsky, Variación Compensadora, compensación de Slutsky vs. Hicks) y preferencias lineales (soluciones de esquina y cambio de régimen).
- **PD 3 (3 págs., 14 problemas):** Producción, costos, competencia perfecta e intercambio puro — rendimientos a escala, producto marginal, TMS técnica, funciones de costo/beneficio/oferta, punto de cierre a corto plazo, equilibrio de largo plazo con libre entrada ($N$ empresas), impuesto unitario sobre CV, caja de Edgeworth con preferencias cuasilineales y lineales, equilibrio walrasiano e **interpretación aplicada** (mercado de insulina y drogas ilegales: monopolio ordinario vs. discriminador, eficiencia de Pareto).
- **PD 4 (4 págs., 20 problemas):** Óptimo de Pareto, juegos cooperativos, equilibrio parcial y equilibrio general — curva de contrato en Edgeworth (Cobb-Douglas, Leontief + lineal, logarítmica $\to$ FPU), **demostraciones formales** (caracterización de óptimo de Pareto, **Primer Teorema del Bienestar**, $I(N)\neq\emptyset \iff \sum v(\{i\}) \le v(N)$, superaditividad vs. convexidad vs. esencialidad con contraejemplo, condición necesaria del core $m_{12}+m_{13}+m_{23}\le 2M$, core vacío en juego de votación, covarianza estratégica del core $C(w)=\alpha C(v)+\beta$), estabilidad walrasiana vs. marshalliana (incluyendo **EDO no lineal de tatonnement** con cambio de variable $u(t)=p(t)^2$ y demostración general de signos para $S'>0$ y $S'<0$), y equilibrio general de producción $2\times 2$.
- **Diagnóstico de las PDs:** `~70–80%` son derivaciones operativas/algebraicas/paramétricas con respuesta verificable (exactamente el terreno donde Top's Academy domina), más un `~20–30%` de demostraciones algebraicas guiadas e interpretaciones.

#### B. Examen 1 — *Microeconomía I* (Prof. Eloy Ávalos, UNMSM 2026-I — 1 página, 20 puntos totales)
- **Estructura exacta:** **Cero cálculos numéricos.** 100% rigor formal, conceptualización y construcción desde hoja en blanco:
  - **Pregunta 1 (5 puntos = 25% del examen, 1 pt c/u) — *"Defina correctamente"*:**
    - `1.1` Utilidad esperada.
    - `1.2` Axioma de continuidad de las preferencias.
    - `1.3` Información imperfecta.
    - `1.4` Decisión en forma estratégica.
    - `1.5` Efecto sustitución bajo el criterio de Slutsky.
    *(Exige definiciones formales completas: dominio, cuantificadores, equivalencia exacta y precisión terminológica; una aproximación vaga pierde el punto).*
  - **Pregunta 2 (15 puntos = 75% del examen, 5 pts c/u) — *"Responda de forma precisa"*:**
    - `2.1` **Descomposición con dotación de tiempo (oferta laboral):** Hogar elige consumo $c$ y ocio $\sigma$, con $T=\bar{T}=\ell+\sigma$, precios $(p, w)$. Ante un cambio del precio, explicar la descomposición del efecto total (exige formular restricción de ingreso pleno, derivar Slutsky con efecto dotación y explicar formal e interpretativamente ambos signos).
    - `2.2` **Perturbación no estándar (restricción presupuestaria no convexa con *kink*):** Preferencias regulares $u_i(x_1, x_2)$, $p_2=1$, y **descuento de $r\%$ por cada unidad adicional del bien $B1$ hasta comprar $\bar{x}_1$ unidades**. Explicar las condiciones del óptimo del hogar *(aquí el conjunto presupuestario deja de ser convexo o presenta quiebre de pendiente: la condición mecánica $\text{TMS}=p_1/p_2$ falla o admite múltiples óptimos locales, esquinas o solución en el kink $\bar{x}_1$).*
    - `2.3` **Construcción original de par contrastante:** *"Describa los elementos de dos situaciones de decisión estratégica, donde la única diferencia es que en el primer caso la memoria del agente es perfecta y en la segunda es imperfecta. Luego, represéntelos mediante un árbol."* *(Demanda Bloom `Create`: construir desde cero ambos objetos formales y sus árboles aislando exactamente una propiedad).*

#### C. Examen Final — *Matemática para Economistas IV* (Dr. Abraham Llanos / Mgtr. Saúl Elguera — 2 páginas, 27 pts ofertados, elegir 2 de 3 problemas $\to$ máx. 17 o 20 pts; resolver los 3 penaliza a máx. 5 pts)
- **Regla dura:** *"Se deberá utilizar el método de resolución solicitado en cada problema. Los resultados obtenidos mediante otros métodos no serán considerados válidos."*
- **Problema 1 (7 pts) — *"¿Cómo debe ahorrar una persona a lo largo de su vida?"* (Prosa pura $\to$ Formulación $\to$ Cálculo de Variaciones):**
  - Vida finita $T$, salario constante $w$, tasa de interés $r$ sobre ahorros acumulados $S_t$, utilidad CRRA $U(C_t)=\frac{C_t^{1-\gamma}}{1-\gamma}$ ($\gamma>0, \gamma\neq 1$), $S(0)=0$, $S(T)=0$, sin tasa de descuento temporal.
  - `(i)` Formular el problema de optimización dinámica (funcional objetivo, restricción dinámica $\dot{S}_t = rS_t + w - C_t$, condiciones de frontera).
  - `(ii)` Sustituir $C_t$ para resolver **obligatoriamente por Cálculo de Variaciones** (Euler-Lagrange) y hallar trayectorias óptimas de ahorro acumulado y ahorro por periodo.
- **Problema 2 (10 pts) — *"Un modelo de estabilidad económica óptima"* (Control Óptimo $\to$ Sistema de EDOs $\to$ Diagrama de Fase):**
  - $\max -\frac{1}{2}\int_0^\infty (\theta y_t^2 + \delta g_t^2)\,dt$ s.a. $y(0)=y_0$, $\dot{y}=\alpha y_t + \beta g_t$, $\lim_{t\to\infty} y_t = 0$.
  - `(i)` Aplicar Principio de Pontryagin $\to$ derivar sistema de EDOs en $(y, g)$ y hallar trayectorias óptimas.
  - `(ii)` Evaluación cualitativa: **clasificar el punto de equilibrio y esbozar el diagrama de fase en el plano $(g, y)$**.
- **Problema 3 (10 pts) — *"Inventarios y producción"* (Prosa pura $\to$ Formulación):**
  - Empresa ABC debe entregar $W$ unidades al finalizar $N$ meses; costo de producción por unidad proporcional a la cantidad producida ($\alpha > 0$) + costos de almacenamiento $\to$ formular modelo de control óptimo/cálculo de variaciones desde prosa y resolver.

---

## 1. Análisis *First Principles* del Problema y los 4 Regímenes de Evaluación

### 1.1. Optimización Semestral bajo Techo de Nota ($\text{Nota} \le 20$)

Desde la microeconomía básica, el estudiante resuelve un problema de asignación de tiempo escaso $\bar{T}$ entre $C$ cursos:
$$\max_{\{t_c\}} \sum_{c=1}^C w_c \cdot \min\!\big(20,\; f_c(t_c;\, \text{método}_c)\big) \quad \text{s.a.} \quad \sum_{c=1}^C t_c \le \bar{T}$$
La función de producción de nota $f_c(\cdot)$ cambia drásticamente según el **régimen evaluativo del profesor**:

| Régimen | Perfil de Evaluación | Evidencia Real | Qué Evalúa de Verdad | Herramienta / Estrategia Óptima |
| :--- | :--- | :--- | :--- | :--- |
| **A. Bajo Techo / Reconocimiento** | Trabajos delegables, controles de lectura MC4 obvios | Descrito por el estudiante | Lectura básica y reconocimiento superficial | Lectura dirigida / pasada ligera *(sobre-estudiar tiene ROI negativo)* |
| **B. Fluidez Operativa (PD)** | Prácticas dirigidas y exámenes procedimentales | PDs 1–4 de Micro I (Cobb-Douglas, Slutsky, Edgeworth, juegos) | Velocidad algebraica, propiedades estándar, inmunidad a trampas operativas | **Top's Academy (`k=3` M20, FSRS, Modo Hierro)** — dominio casi total |
| **C. Modelado + Cadena Larga** | Problemas de prosa pura con método forzado, trayectoria completa y análisis cualitativo | Final Mateco IV (Llanos/Saúl: P1–P3) | Formulación *Stage-0* desde prosa + sostener cadena simbólica de 30–40 min + esbozar plano de fase $(g,y)$ | **Top's Academy** (fluidez de piezas) + **Simulaciones completas en papel/LaTeX auditadas por System-2** |
| **D. Rigor Formal + Transferencia Adversarial** | Definiciones exactas sin números, ruptura de supuestos clásicos y construcción original | Examen 1 Micro I (Eloy Ávalos: `1.1–1.5`, `2.1–2.3`) | Precisión formal en definiciones (`25%`), detectar quiebres de convexidad/regularidad y construir contraejemplos/árboles (`75%`) | **Micro-Recall Formal** (`25%`) + **Retos Abiertos de Perturbación y Construcción** auditados por System-2 (`75%`) |

### 1.2. Crítica *First Principles* a la Hipótesis del *Free Recall*

- **Lo que es científicamente sólido:** Para Regímenes **C** y **D**, la recuperación libre desde hoja en blanco (*free recall* + formulación + demostración/construcción) es el mecanismo de mayor transferencia real (*testing effect* + *transfer-appropriate processing*).
- **Dos correcciones necesarias a la hipótesis original ("hacer free recall de todos los temas"):**
  1. **Selectividad por Régimen:** Aplicar *free recall* formal exhaustivo a cursos de Régimen A o a temas de bajo peso viola la asignación óptima de tiempo bajo el techo de `20`.
  2. **Diferenciación dentro del *Free Recall*:** Pedirle al estudiante *"explica el tema 3 en blanco"* es difuso y no entrena Eloy `2.2` ni Llanos `P1`. El *free recall* de alto calibre se descompone en tres músculos concretos:
     - **Micro-Recall Formal:** producir definiciones/teoremas exactos (dominio, cuantificadores, hipótesis).
     - **Formulación *Stage-0* + Cadena Larga:** pasar de prosa pura a sistema formal, aplicar el método exigido y completar el análisis cualitativo/diagrama de fase.
     - **Estrés Estructural y Construcción:** resolver qué pasa cuando se rompe un supuesto clásico (no convexidad por descuento $r\%$) o construir desde cero un par contrastante (memoria perfecta vs. imperfecta).

### 1.3. La Trampa del Progreso Invisible (*Behavioral Failure Mode*)

El fracaso histórico del *free recall* libre no es un problema de "falta de disciplina", sino de diseño de interfaz cognitiva. Top's Academy logra adherencia porque implementa **3 primitivas conductuales** ausentes en un chat genérico:
1. **Entrada de fricción cero (*Up Next*):** al abrir, no hay que decidir qué repasar.
2. **Estado y decaimiento visibles (`%`, `R(t)`, semáforo):** evidencia objetiva de avance y de temas que se están enfriando.
3. **Bucle cerrado obligatorio:** un error no desaparece en el historial del chat; permanece **rojo** hasta que el estudiante logra aprobar una nueva prueba en frío días después.

---

## 2. Los 3 Trade-offs Irreducibles del Espacio de Soluciones

| Trade-off | Tensión Fundamental | Consecuencia de Diseño |
| :--- | :--- | :--- |
| **1. Velocidad `$0 API` vs. Profundidad Abierta** | La calificación determinista es instantánea, offline y móvil, pero ciega ante pruebas largas, *kinks* no estándar y construcciones originales. La auditoría System-2 cubre Regímenes C/D, pero es más lenta (~20–40s) y conlleva riesgo de muleta si se usa mal. | No forzar una sola herramienta a resolver ambos polos; delimitar fronteras limpias. |
| **2. Progreso Visible vs. Burocracia de Registro** | Sin estado persistente el *free recall* muere por invisibilidad; con registro manual excesivo muere por fricción administrativa. | El tablero de progreso debe actualizarse **como subproducto automático** de evaluar un intento, nunca llenando planillas a mano. |
| **3. Portabilidad Móvil vs. Poder del Workspace** | Antigravity ofrece persistencia real (`.md`/`.json`), acceso a PDFs locales, `SymPy`/`Z3` y sincronización entre PCs vía `.git` o Google Drive, pero **no corre en el celular**. | Si la persistencia vive en Antigravity, se necesita una vía ligera (ej. prompts exportables para Gemini móvil o flashcards de rúbrica en la PWA) si se quiere aprovechar tiempos muertos en celular. |

---

## 3. Evolución de las 4 Ideas Iniciales (Incorporando el Feedback del Estudiante)

| Idea | Descripción Base | Evaluación y Aportes del Estudiante | Brechas / Riesgos a Auditar |
| :--- | :--- | :--- | :--- |
| **Idea 1: Profiler Evaluativo de Inicio de Semestre (Triage + Ciencia del Aprendizaje)** | Clasificar cursos por régimen (A/B/C/D) para asignar tiempo según techo de nota. | *"No cuesta nada, buena idea inicial... hay más de 2 profesores en la facu; al inicio del semestre recolectar exámenes pasados y analizar con Antigravity cómo estructuran sus cursos, qué Bloom requieren y cuál de TODAS las técnicas de estudio más eficaces según la ciencia es más costo-eficiente."* | Riesgo de "teatro de planificación" al inicio del ciclo si el profiler no se traduce en acciones semanales concretas y simples; riesgo de overfitting a exámenes pasados si el profesor cambia de estilo. |
| **Idea 2: Micro-Recall con Rúbrica Atómica en Top's Academy (`$0 API`)** | Tarjetas de hoja en blanco con checklist de 3–5 cláusulas binarias integradas a FSRS-5/6 dentro de la PWA. | *"No está mal como idea inicial, ya luego se puede parchar el otro 75% con otras ideas."* | Cubre bien el `25%` de definiciones (Eloy `1.1–1.5`) y checklists *Stage-0*, pero **riesgo de auto-engaño suave** en checklist manual y ceguera total ante demostraciones/perturbaciones originales (`75%` restante). |
| **Idea 3: Skill Persistente de *Free Recall* / Maestría Abierta en Antigravity (`.md`/`.json` + Git/Drive + Export a Gemini Móvil)** | Skill en Antigravity que persiste estado por curso (temas, brechas rojas, fechas de re-testeo en frío), evalúa con System-2 + `SymPy` y sincroniza entre PCs vía `.git` o Google Drive. | *"EXACTO... hacer una skill para guardar progresos de free recall y afinar continuamente al estudiante en los cursos que sí lo demandan... junto con `.git` o Drive pasa a otras computadoras; y una vez lista la skill/framework podemos crear prompts para usar en la app de Gemini en celular."* | Dependencia de PC con Antigravity para actualizar el estado real; el fallback en Gemini móvil rompe el cierre automático del estado (¿cómo regresa el resultado del celular al tablero `.md`/`.json` sin burocracia?); riesgo de fricción o muleta LLM. |
| **Idea 4: Arquitectura Integrada de 2 Capas + Profiler de Inicio de Semestre** | Combinar Profiler de inicio de ciclo (Capa 0) $\to$ Top's Academy para Fluidez + Micro-Recall diario (Capa 1) $\to$ Antigravity *Free-Recall / Boss-Fight Harness* persistente solo para cursos C/D (Capa 2). | *"En general la última idea va en buen camino."* | Complejidad de mantener 2–3 superficies distintas (Profiler + PWA + Skill Antigravity + Prompts Gemini móvil) para un solo estudiante (`N=1`) durante un semestre real con carga académica alta. |

---

## 4. Propuesta Consolidada (Borrador para Auditoría *First Principles*)

La propuesta candidata resultante combina **3 módulos desacoplados** pensados para maximizar **nota y dominio por hora invertida** sin duplicar esfuerzos ni contaminar la arquitectura `$0 API` de Top's Academy:

### Módulo 0 — **Profiler Evaluativo de Inicio de Semestre (`semester-triage` en Antigravity, 1 vez por ciclo)**
- **Input:** Sílabos + 2–4 exámenes/prácticas pasadas de **todos** los cursos del semestre.
- **Proceso:** Antigravity analiza la anatomía real de cada profesor (peso de definiciones, cálculos, formulación desde prosa, demostraciones, interpretación, nivel Bloom real, penalizaciones como la de Llanos) y construye una **Matriz de Asignación Costo-Eficiente** seleccionando, de todo el repertorio de técnicas basadas en evidencia científica (*practice testing*, *spaced repetition*, *interleaving*, *worked examples*, *self-explanation*, *elaborative interrogation*, *blank-page derivations*, *contrasting cases*), el paquete mínimo eficaz para cada curso:
  - **Cursos Régimen A:** paquete mínimo viable (sin construir curso C2C ni *free recall* pesado).
  - **Cursos Régimen B:** generación de curso en **Top's Academy** (`content-to-course`).
  - **Cursos Régimen C/D:** **Top's Academy** (fluidez base hasta *Familiar/Proficient*) + activación del **Módulo 2** (*Harness* de *Free Recall* Persistente).

### Módulo 1 — **Top's Academy (`$0 API`, uso diario / móvil / alta frecuencia)**
- Mantiene intacta su fortaleza en **Fluidez y Discriminación Formal** (`k=3`, FSRS-5/6, Modo Hierro, M22 Sonda Fría).
- *(Expansión incremental opcional)* Incorpora tarjetas de **Micro-Recall con Rúbrica Atómica** (`3–5` cláusulas binarias verificables) para definiciones formales clave (cubriendo el `25%` tipo Eloy `1.1–1.5` y listas de verificación *Stage-0*) con barra de progreso visible y calendario FSRS dentro de la misma PWA.

### Módulo 2 — **Harness de *Free Recall* y *Boss Fights* Persistente en Antigravity (solo cursos Régimen C/D)**
- **Persistencia portable:** Skill en Antigravity que guarda el estado por curso en archivos legibles (`.md` + `.json`, ej. `study_state/<curso>/board.md` y `state.json`) versionados en **`.git`** o sincronizados en **Google Drive** para continuidad entre computadoras.
- **Visibilidad y Bucle Cerrado (solución a la *Trampa del Progreso Invisible*):**
  - Al iniciar sesión, el skill lee `state.json` y muestra inmediatamente: `%` de cobertura, ítems en **ROJO** (brechas abiertas de sesiones pasadas que aún no aprueban un re-testeo en frío $\ge 48\text{h}$ después), ítems vencidos por espaciado y la **próxima acción concreta (*Up Next*)**.
  - **Dos tipos de prueba en frío:**
    1. *Definiciones y Propiedades Formales* (si no viven en la PWA, o como auditoría estricta de cuantificadores/notación).
    2. *Boss Fights tipo Eloy / Llanos:* problemas reales de exámenes pasados o perturbaciones estructurales (ej. *kinks* no convexos, construcción de árboles/contraejemplos, cadenas completas de prosa $\to$ modelo $\to$ EDOs $\to$ plano de fase), auditados por **System-2 + `SymPy`/`Z3`** tras entrega completa en papel (foto con confirmación OCR) o LaTeX.
  - Al terminar cada intento, el skill actualiza automáticamente el `.md`/`.json` (cero registro manual).
- **Puente Móvil Ligero (Fallback para App de Gemini en celular):**
  - El skill puede exportar un **bloque/prompt compacto autocontenido** con los 3–5 ítems en rojo/vencidos del curso para practicar *free recall* desde la app de Gemini en el celular cuando no hay PC con Antigravity (asumiendo conscientemente que el cierre oficial de estado ocurre al volver a Antigravity o al pegar un resumen corto).

---

## 5. Preguntas Clave para la Auditoría Independiente *First Principles*

Un auditor independiente debe evaluar sin complacencia esta propuesta frente a los principios cognitivos de `05_Auditoria_First_Principles_Adaptive_Expertise_y_Milestones.md` y la realidad `N=1` del estudiante:
1. **¿Qué partes de la propuesta (Módulo 0, Módulo 1, Módulo 2 + Fallback Gemini móvil) generan ganancia neta real y cuáles son sobre-ingeniería, redundancia o trampas conductuales disfrazadas?**
2. **Evaluación crítica del Módulo 0 (Profiler de Inicio de Semestre):** ¿Es de altísimo ROI real o corre riesgo de falsa precisión científica ("elegir la técnica óptima")? ¿Qué hace que funcione en <30 min en vez de volverse procrastinación productiva?
3. **Evaluación crítica del Módulo 1 (Micro-Recall con Rúbrica Atómica en PWA) vs. mantener definiciones dentro del Módulo 2 (Antigravity):** ¿Vale la pena construir un tipo de tarjeta nuevo en React/C2C para el 25% de Eloy, o la autocalificación binaria en papel/PWA ya sufre de *Illusion of Explanatory Depth*?
4. **Evaluación crítica del Módulo 2 (Persistencia `.md`/`.json` en Git/Drive + Fallback Gemini móvil):**
   - ¿Realmente resuelve la *Trampa del Progreso Invisible* o el simple hecho de tener que abrir Antigravity + escribir/tomar foto genera suficiente fricción como para morir a la semana 3?
   - ¿El fallback de prompts en Gemini móvil ayuda o **perjudica** (sin estado cerrado, sin `SymPy`, posible modelo Sistema 1 dando falsa confianza)?
   - ¿Cómo encaja/se fusiona esto con **Milestone 22** y **Milestone 23** ya definidos en `FUTURE_MILESTONES.md` para evitar proliferación de sistemas paralelos?
5. **Recomendación final brutalmente honesta:** Si tuvieras que cortar el 50% del alcance para diseñar el **MVP mínimo con máxima probabilidad de uso real durante todo un semestre** y máxima mejora en notas tipo Eloy/Llanos, ¿qué exactamente dejarías y qué cortarías?
