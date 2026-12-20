# Cognitive Task Analysis (CTA): Gavilano Cournot Sweezy Pilot 4

- **Course ID:** `gavilano_cournot_sweezy_pilot_4`
- **Macro-Competency:** Dominio y aplicación analítica integral de Gavilano Cournot Sweezy Pilot 4
- **Structure:** 21 total competencies (3 Facts, 10 Concepts, 8 Skills) with 88 fused distractors.

## Curriculum Overview

| ID | Name | Type | Bloom | Session | Prerequisites | Distractors |
|:---|:---|:---:|:---:|:---|:---|:---:|
| `H-01` | Estructura y Primitivas del Juego de Cournot | Fact | Understand | Unidad 2: Estructura y Primitivas del Juego de Cournot | - | 3 |
| `C-01` | Optimización de Cournot y Efecto Inframarginal | Concept | Evaluate | Unidad 4: Optimización de Cournot y Efecto Inframarginal | H-01 | 3 |
| `Hab-01` | Pendiente de Mejor Respuesta vía Función Implícita | Skill | Evaluate | Unidad 6: Pendiente de Mejor Respuesta vía Función Implícita | C-01 | 6 |
| `C-02` | Equilibrio de Nash-Cournot y Condiciones de Kuhn-Tucker | Concept | Analyze | Unidad 8: Equilibrio de Nash-Cournot y Condiciones de Kuhn-Tucker | C-01 | 3 |
| `C-03` | Existencia del Equilibrio de Cournot por Punto Fijo | Concept | Evaluate | Unidad 10: Existencia del Equilibrio de Cournot por Punto Fijo | C-01, C-02 | 3 |
| `C-04` | Unicidad de Cournot por Contracción de Banach | Concept | Evaluate | Unidad 12: Unicidad de Cournot por Contracción de Banach | Hab-01, C-03 | 3 |
| `C-05` | Estabilidad Dinámica Local de Cournot y Radio Espectral | Concept | Evaluate | Unidad 14: Estabilidad Dinámica Local de Cournot y Radio Espectral | C-04 | 3 |
| `Hab-02` | Estática Comparativa Simétrica de Cournot ante Cambios en n | Skill | Evaluate | Unidad 17: Estática Comparativa Simétrica de Cournot ante Cambios en n | Hab-01, C-02 | 6 |
| `Hab-03` | Derivación del Índice de Lerner en Oligopolio de Cournot | Skill | Analyze | Unidad 18: Derivación del Índice de Lerner en Oligopolio de Cournot | C-02 | 6 |
| `Hab-04` | Resolución de Cournot Lineal con Costos Heterogéneos | Skill | Evaluate | Unidad 20: Resolución de Cournot Lineal con Costos Heterogéneos | C-02, Hab-01 | 6 |
| `C-06` | Cournot Lineal Simétrico y Convergencia Competitiva | Concept | Evaluate | Unidad 21: Cournot Lineal Simétrico y Convergencia Competitiva | Hab-04, Hab-02 | 3 |
| `H-02` | Conjeturas Asimétricas en el Modelo de Sweezy | Fact | Understand | Unidad 2: Conjeturas Asimétricas en el Modelo de Sweezy | - | 3 |
| `C-07` | Demanda Inversa Quebrada y Elasticidades Laterales de Sweezy | Concept | Evaluate | Unidad 5: Demanda Inversa Quebrada y Elasticidades Laterales de Sweezy | H-02 | 4 |
| `Hab-05` | Cálculo del Ingreso Marginal por Tramos en Sweezy | Skill | Analyze | Unidad 8: Cálculo del Ingreso Marginal por Tramos en Sweezy | C-07 | 6 |
| `C-08` | Brecha de Discontinuidad del Ingreso Marginal en Sweezy | Concept | Evaluate | Unidad 9: Brecha de Discontinuidad del Ingreso Marginal en Sweezy | Hab-05 | 3 |
| `C-09` | Concavidad Estricta de Beneficios por Rama en Sweezy | Concept | Evaluate | Unidad 11: Concavidad Estricta de Beneficios por Rama en Sweezy | Hab-05 | 3 |
| `Hab-06` | Condiciones Laterales de Optimalidad y Rigidez en el Quiebre | Skill | Evaluate | Unidad 12: Condiciones Laterales de Optimalidad y Rigidez en el Quiebre | C-08, C-09 | 6 |
| `C-10` | Zona de Insensibilidad y Salida de la Brecha de Costos | Concept | Evaluate | Unidad 14: Zona de Insensibilidad y Salida de la Brecha de Costos | Hab-06 | 3 |
| `Hab-07` | Brecha de Rigidez en el Caso Lineal de Sweezy | Skill | Analyze | Unidad 18: Brecha de Rigidez en el Caso Lineal de Sweezy | Hab-06 | 6 |
| `Hab-08` | Intervalo de Costo Marginal Constante Compatible con el Quiebre | Skill | Evaluate | Unidad 19: Intervalo de Costo Marginal Constante Compatible con el Quiebre | Hab-07 | 6 |
| `H-03` | Alcance Explicativo y Limitación Fundamental de Sweezy | Fact | Understand | Unidad 20: Alcance Explicativo y Limitación Fundamental de Sweezy | C-10, C-02 | 3 |

---

## Detailed Competency Specifications

### [H-01] Estructura y Primitivas del Juego de Cournot (Fact)

- **Bloom Level:** Understand
- **Session:** Unidad 2: Estructura y Primitivas del Juego de Cournot
- **Prerequisites:** None
- **Recommended Modalities:** fill_in_the_blank, multiple_select, concept_matching
- **Evidence Citations:** `3. Cournot.pdf` (page 2)

#### Description & Cognitive Model
Representación normal $G=\langle N,\{A_i\}_{i=1}^n,\{\pi_i\}_{i=1}^n\rangle$ del oligopolio simultáneo en cantidades con $A_i=\mathbb{R}_+$, $Q=q_i+Q_{-i}$, demanda inversa $P(Q)$ con $P'(Q)<0$ y costos potencialmente heterogéneos $C_i(q_i)$ con $C_i'\ge 0$ y $C_i''\ge 0$.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-H01-01` | Simetría obligatoria | conceptual_swap | high | $C_i(\cdot)=C_j(\cdot)$ para todo par de empresas en la formulación general | Recuerde que la formulación general permite empresas heterogéneas con $C_i(\cdot)$ distintos; la simetría es un caso particular posterior. |
| `D-H01-02` | Precio individual | conceptual_swap | high | $\pi_i(q_i,q_{-i})=P(q_i)q_i-C_i(q_i)$ | En Cournot el bien es homogéneo y el precio depende de la producción agregada $Q=q_i+Q_{-i}$, no solo de la cantidad propia $q_i$. |
| `D-H01-03` | Secuencia temporal | conceptual_swap | high | Las empresas eligen sus cantidades secuencialmente observando la acción rival | Distinga el juego estático simultáneo de Cournot de modelos secuenciales donde un líder decide antes que las seguidoras. |

---

### [C-01] Optimización de Cournot y Efecto Inframarginal (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 4: Optimización de Cournot y Efecto Inframarginal
- **Prerequisites:** H-01
- **Recommended Modalities:** adversarial_break, multiple_select, unstructured_model
- **Evidence Citations:** `3. Cournot.pdf` (page 4)

#### Description & Cognitive Model
Problema $\max_{q_i\ge 0}\pi_i(q_i,q_{-i})$ con condición interior de primer orden $P(Q)+q_iP'(Q)=C_i'(q_i)$, brecha inframarginal $IMg_i<P(Q)$ cuando $q_i>0$, y condición de segundo orden estricta $2P'(Q)+q_iP''(Q)-C_i''(q_i)<0$.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C01-01` | Iguala precio y costo | conceptual_swap | high | $P(Q)=C_i'(q_i)$ | Aplique la regla del producto al derivar $P(Q)q_i$ respecto de $q_i$: además de vender una unidad extra, baja el precio de las unidades inframarginales. |
| `D-C01-02` | Error en derivada segunda | conceptual_swap | high | $\frac{\partial^2\pi_i}{\partial q_i^2}=P'(Q)+q_iP''(Q)-C_i''(q_i)$ | Derive nuevamente $P(Q)+q_iP'(Q)$ respecto de $q_i$: el primer término aporta $P'(Q)$ y la regla del producto sobre $q_iP'(Q)$ aporta otro $P'(Q)+q_iP''(Q)$. |
| `D-C01-03` | Convavidad exige linealidad | conceptual_swap | high | Se requiere $P''(Q)=0$ para que $\pi_i$ sea estrictamente cóncava en $q_i$ | Observe que $P'(Q)<0$, $P''(Q)\le 0$ y $C_i''(q_i)\ge 0$ bastan para asegurar la concavidad estricta sin exigir demanda lineal. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C01-01` | - | Demanda dos veces diferenciable con $P'(Q)<0$ y $P''(Q)\le 0$ | Sin concavidad de $\pi_i$, la CPO puede no identificar un máximo único. | - |
| `A-C01-02` | - | Solución interior con $q_i>0$ y $C_i''(q_i)\ge 0$ | En la esquina $q_i=0$ la igualdad $IMg_i=CMg_i$ puede no cumplirse. | - |

---

### [Hab-01] Pendiente de Mejor Respuesta vía Función Implícita (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 6: Pendiente de Mejor Respuesta vía Función Implícita
- **Prerequisites:** C-01
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, adversarial_break, multiple_select
- **Evidence Citations:** `3. Cournot.pdf` (page 6)

#### Description & Cognitive Model
Aplicación del Teorema de la Función Implícita sobre $F_i(q_i,Q_{-i})=P(q_i+Q_{-i})+q_iP'(q_i+Q_{-i})-C_i'(q_i)=0$ para derivar $R_i'(Q_{-i})=-\frac{P'(Q)+q_iP''(Q)}{2P'(Q)+q_iP''(Q)-C_i''(q_i)}$ y evaluar la condición de sustitutos estratégicos $R_i'(Q_{-i})<0$.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab01-01` | Omite signo negativo | skipped_step | high | $R_i'(Q_{-i})=\frac{P'(Q)+q_iP''(Q)}{2P'(Q)+q_iP''(Q)-C_i''(q_i)}$ | Al diferenciar $F_i(R_i(Q_{-i}),Q_{-i})=0$ se obtiene $(\partial F_i/\partial q_i)R_i'+(\partial F_i/\partial Q_{-i})=0$, por lo que aparece un signo menos al despejar. |
| `D-Hab01-02` | Invierte fracción | skipped_step | high | $R_i'(Q_{-i})=-\frac{2P'(Q)+q_iP''(Q)-C_i''(q_i)}{P'(Q)+q_iP''(Q)}$ | Divida siempre por la derivada respecto de la variable endógena $q_i$ ($\partial F_i/\partial q_i$) y mantenga $\partial F_i/\partial Q_{-i}$ en el numerador. |
| `D-Hab01-03` | Incluye costo en numerador | skipped_step | high | $R_i'(Q_{-i})=-\frac{P'(Q)+q_iP''(Q)-C_i''(q_i)}{2P'(Q)+q_iP''(Q)-C_i''(q_i)}$ | Verifique que el costo $C_i(q_i)$ solo depende de la producción propia $q_i$, de modo que su derivada parcial respecto de $Q_{-i}$ es cero. |
| `D-Hab01-04` | Factor dos en numerador | conceptual_swap | high | $R_i'(Q_{-i})=-\frac{2P'(Q)+q_iP''(Q)}{2P'(Q)+q_iP''(Q)-C_i''(q_i)}$ | Mantenga $q_i$ constante al derivar respecto de $Q_{-i}$: solo $\partial Q/\partial Q_{-i}=1$ aporta un $P'(Q)$ y $q_iP'(Q)$ aporta $q_iP''(Q)$. |
| `D-Hab01-05` | Omite curvatura demanda | conceptual_swap | high | $R_i'(Q_{-i})=-\frac{P'(Q)}{2P'(Q)-C_i''(q_i)}$ | Conserve el término $q_iP''(Q)$ tanto en el numerador como en el denominador mientras no se imponga una función de demanda lineal. |
| `D-Hab01-06` | Confunde signo estratégico | conceptual_swap | high | Si $P'(Q)+q_iP''(Q)<0$ bajo concavidad, entonces $R_i'(Q_{-i})>0$ | Evalúe los tres signos: numerador negativo entre denominador negativo es positivo, y con el signo menos externo resulta $R_i'(Q_{-i})<0$ (sustitutos estratégicos). |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab01-01` | - | Condición de regularidad $\partial F_i/\partial q_i=2P'(Q)+q_iP''(Q)-C_i''(q_i)\neq 0$ | Si la derivada se anula, no aplica el Teorema de la Función Implícita. | - |
| `A-Hab01-02` | - | Concavidad estricta $\partial F_i/\partial q_i<0$ en una solución interior | Sin signo conocido del denominador no se determina el signo de $R_i'(Q_{-i})$. | - |

---

### [C-02] Equilibrio de Nash-Cournot y Condiciones de Kuhn-Tucker (Concept)

- **Bloom Level:** Analyze
- **Session:** Unidad 8: Equilibrio de Nash-Cournot y Condiciones de Kuhn-Tucker
- **Prerequisites:** C-01
- **Recommended Modalities:** proof_dag, adversarial_break, multiple_select
- **Evidence Citations:** `3. Cournot.pdf` (page 8)

#### Description & Cognitive Model
Caracterización del equilibrio de Nash-Cournot $q_i^*\in\arg\max_{q_i\ge 0}\pi_i(q_i,q_{-i}^*)$ mediante el lagrangiano $\mathcal{L}_i=P(Q)q_i-C_i(q_i)+\lambda_i q_i$ con $\lambda_i\ge 0$ y holgura complementaria $q_i[C_i'(q_i)-P(Q)-q_iP'(Q)]=0$.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C02-01` | Exige producción positiva | conceptual_swap | high | Todo equilibrio de Nash-Cournot satisface $P(Q^*)+q_i^*P'(Q^*)=C_i'(q_i^*)$ para toda empresa | La restricción de no negatividad $q_i\ge 0$ admite soluciones de esquina donde $q_i^*=0$ y se cumple $C_i'(0)\ge P(Q^*)$ sin igualdad. |
| `D-C02-02` | Signo del multiplicador | conceptual_swap | high | $P(Q)+q_iP'(Q)-C_i'(q_i)-\lambda_i=0$ con $\lambda_i\ge 0$ | Al maximizar $\pi_i+\lambda_i q_i$ con $\lambda_i\ge 0$, el término $+\lambda_i$ debe sumarse en la CPO, implicando $IMg_i\le CMg_i$ en la esquina. |
| `D-C02-03` | Holgura omitida | conceptual_swap | high | Basta con $q_i\ge 0$ y $C_i'(q_i)-P(Q)-q_iP'(Q)\ge 0$ para caracterizar el óptimo | Sin la condición $q_i[C_i'(q_i)-P(Q)-q_iP'(Q)]=0$ no se garantiza que toda empresa activa con $q_i>0$ iguale su ingreso y costo marginal. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C02-01` | - | Restricción de no negatividad $q_i\ge 0$ en cada empresa | Sin ella podrían aparecer cantidades negativas económicamente inviables. | - |
| `A-C02-02` | - | Cada empresa toma $q_{-i}^*$ como dado al optimizar | Si anticipa respuestas rivales, se abandona el concepto de Nash-Cournot. | - |

---

### [C-03] Existencia del Equilibrio de Cournot por Punto Fijo (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 10: Existencia del Equilibrio de Cournot por Punto Fijo
- **Prerequisites:** C-01, C-02
- **Recommended Modalities:** proof_dag, adversarial_break, multiple_select
- **Evidence Citations:** `3. Cournot.pdf` (page 10)

#### Description & Cognitive Model
Existencia de $q^*\in B(q^*)$ bajo conjuntos de estrategias no vacíos, compactos y convexos $A_i=[0,\bar{q}_i]$, continuidad de $\pi_i$ en $q\in A$ y cuasiconcavidad en $q_i$; la concavidad estricta asegura cuasiconcavidad y mejor respuesta única, pero no unicidad del equilibrio.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C03-01` | Concavidad implica unicidad | conceptual_swap | high | Si $\partial^2\pi_i/\partial q_i^2<0$ para toda empresa, el equilibrio de Nash-Cournot es único | La concavidad estricta garantiza una única mejor respuesta $R_i(q_{-i})$ para cada perfil rival, pero varias curvas de reacción aún pueden cruzarse más de una vez. |
| `D-C03-02` | Omite acotamiento | conceptual_swap | high | $A_i=\mathbb{R}_+$ cumple directamente las hipótesis de compacidad del teorema de existencia | Para aplicar el teorema de punto fijo sobre la correspondencia $B(q)$ se exige un conjunto compacto y convexo $A_i=[0,\bar{q}_i]$ con $\bar{q}_i<\infty$. |
| `D-C03-03` | Exige concavidad global | conceptual_swap | high | Se necesita concavidad estricta conjunta de $\pi_i$ en todo el vector $q=(q_1,\dots,q_n)$ | La hipótesis de existencia requiere continuidad de $\pi_i$ en $q\in A$, pero cuasiconcavidad únicamente respecto de la acción propia $q_i$ para todo $q_{-i}$. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C03-01` | - | Conjuntos de estrategias $A_i=[0,\bar{q}_i]$ compactos y convexos con $\bar{q}_i<\infty$ | Sin compacidad no se garantiza la existencia de un punto fijo $q^*\in B(q^*)$. | - |
| `A-C03-02` | - | Continuidad de $\pi_i$ en $A$ y cuasiconcavidad en $q_i$ | Si falla la cuasiconcavidad, $B_i(q_{-i})$ puede dejar de ser convexa. | - |

---

### [C-04] Unicidad de Cournot por Contracción de Banach (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 12: Unicidad de Cournot por Contracción de Banach
- **Prerequisites:** Hab-01, C-03
- **Recommended Modalities:** proof_dag, adversarial_break, multiple_select
- **Evidence Citations:** `3. Cournot.pdf` (page 12)

#### Description & Cognitive Model
Condición suficiente de unicidad del punto fijo $q^*=R(q^*)$ mediante contracción $\|R(q)-R(\tilde{q})\|\le \kappa\|q-\tilde{q}\|$ con $\kappa\in[0,1)$ por el teorema de Banach, expresada bajo norma infinito y diferenciabilidad como $\max_i\sum_{j\neq i}|\partial R_i(q_{-i})/\partial q_j|<1$.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C04-01` | Suma menor o igual | conceptual_swap | high | $\max_i\sum_{j\neq i}|\partial R_i/\partial q_j|\le 1$ basta para garantizar contracción estricta | El teorema del punto fijo de Banach exige una constante estrictamente menor que la unidad, $\kappa\in[0,1)$, para excluir múltiples puntos fijos. |
| `D-C04-02` | Omite valor absoluto | conceptual_swap | high | $\max_i\sum_{j\neq i}\partial R_i/\partial q_j<1$ | Como las cantidades suelen ser sustitutos estratégicos con pendientes negativas, sin valor absoluto la suma negativa cumpliría trivialmente la desigualdad sin ser contracción. |
| `D-C04-03` | Norma por empresa individual | conceptual_swap | high | Basta con $|\partial R_i/\partial q_j|<1$ para cada par $(i,j)$ en un oligopolio de $n$ empresas | Bajo la norma infinito se debe acotar la suma fila $\sum_{j\neq i}|\partial R_i/\partial q_j|<1$ sobre todos los rivales, no solo cada entrada por separado. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C04-01` | - | Operador de mejores respuestas $R(q)$ diferenciable en el conjunto relevante | Sin diferenciabilidad no puede aplicarse la cota con derivadas parciales. | - |
| `A-C04-02` | - | Existencia de una constante uniforme $\kappa\in[0,1)$ en todo $A$ | Si $\kappa\ge 1$, pueden coexistir múltiples intersecciones de $R$. | - |

---

### [C-05] Estabilidad Dinámica Local de Cournot y Radio Espectral (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 14: Estabilidad Dinámica Local de Cournot y Radio Espectral
- **Prerequisites:** C-04
- **Recommended Modalities:** adversarial_break, multiple_select, unstructured_model
- **Evidence Citations:** `3. Cournot.pdf` (page 14)

#### Description & Cognitive Model
Proceso iterativo de ajuste $q^{t+1}=R(q^t)$ linealizado alrededor del equilibrio como $q^{t+1}-q^*\approx J_R(q^*)(q^t-q^*)$, donde la estabilidad local queda garantizada por $\rho(J_R(q^*))<1$, diferenciando existencia, unicidad y estabilidad.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C05-01` | Unicidad implica estabilidad | conceptual_swap | high | Si el equilibrio de Nash-Cournot es único, entonces la dinámica $q^{t+1}=R(q^t)$ siempre converge | Existencia, unicidad y estabilidad son propiedades distintas: un equilibrio único puede ser inestable localmente si el radio espectral de $J_R(q^*)$ supera o iguala a $1$. |
| `D-C05-02` | Parte real negativa | conceptual_swap | high | En tiempo discreto $q^{t+1}=R(q^t)$ la estabilidad local exige que todos los autovalores tengan parte real negativa | La dinámica de ajuste es en tiempo discreto, por lo que los autovalores de $J_R(q^*)$ deben quedar estrictamente dentro del círculo unitario: $\rho(J_R(q^*))<1$. |
| `D-C05-03` | Determinante menor a uno | conceptual_swap | high | La condición suficiente de estabilidad local equivale únicamente a $\det(J_R(q^*))<1$ | Un determinante menor que $1$ no impide que algún autovalor tenga módulo mayor que $1$; verifique siempre el mayor módulo $\rho(J_R(q^*))<1$. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C05-01` | - | Desviaciones pequeñas alrededor del equilibrio $q^*$ donde vale la linealización | Lejos de $q^*$ los términos de orden superior pueden alterar la convergencia. | - |
| `A-C05-02` | - | Diferenciabilidad de $R(q)$ en una vecindad de $q^*$ | Sin Jacobiano bien definido no se puede calcular el radio espectral. | - |

---

### [Hab-02] Estática Comparativa Simétrica de Cournot ante Cambios en n (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 17: Estática Comparativa Simétrica de Cournot ante Cambios en n
- **Prerequisites:** Hab-01, C-02
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, proof_dag, adversarial_break
- **Evidence Citations:** `3. Cournot.pdf` (page 17)

#### Description & Cognitive Model
Diferenciación implícita de la condición simétrica $H(q,n)=P(nq)+qP'(nq)-C'(q)=0$ para obtener $\frac{dq^*}{dn}=-\frac{q^*P'(Q^*)+(q^*)^2P''(Q^*)}{(n+1)P'(Q^*)+nq^*P''(Q^*)-C''(q^*)}$ y probar $\frac{dq^*}{dn}<0$ bajo $P'<0$, $P''\le 0$ y $C''\ge 0$.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab02-01` | Omite exponente q cuadrado | skipped_step | high | $\frac{dq^*}{dn}=-\frac{q^*P'(Q^*)+q^*P''(Q^*)}{(n+1)P'(Q^*)+nq^*P''(Q^*)-C''(q^*)}$ | Al derivar $qP'(nq)$ respecto de $n$, la regla de la cadena multiplica por $\partial(nq)/\partial n=q$, generando el factor cuadrático $q^2P''(nq)$. |
| `D-Hab02-02` | Omite término P prima | skipped_step | high | $H_q=nP'(nq)+nqP''(nq)-C''(q)$ | Sume los dos aportes a $P'(nq)$: $P(nq)$ aporta $nP'(nq)$ y la regla del producto sobre $qP'(nq)$ aporta un $P'(nq)$ adicional, dando $(n+1)P'(nq)$. |
| `D-Hab02-03` | Signo positivo en cociente | skipped_step | high | $\frac{dq^*}{dn}=\frac{q^*P'(Q^*)+(q^*)^2P''(Q^*)}{(n+1)P'(Q^*)+nq^*P''(Q^*)-C''(q^*)}$ | Mantenga el signo negativo externo del Teorema de la Función Implícita: como $H_n<0$ y $H_q<0$, resulta $dq^*/dn=-H_n/H_q<0$. |
| `D-Hab02-04` | Incluye costo en $H_n$ | conceptual_swap | high | $H_n=qP'(nq)+q^2P''(nq)-C'(q)$ | Recuerde que la función de costo individual $C(q)$ no depende del número de competidores $n$, por lo que $\partial C'(q)/\partial n=0$. |
| `D-Hab02-05` | Omite n en denominador | conceptual_swap | high | $H_q=2P'(nq)+qP''(nq)-C''(q)$ | En el equilibrio simétrico $Q=nq$ depende de $q$ a través de las $n$ empresas simultáneamente, por lo que aparecen los factores $(n+1)$ y $nq$ en $H_q$. |
| `D-Hab02-06` | Confunde con producto total | conceptual_swap | high | Como $dq^*/dn<0$, entonces necesariamente disminuye la producción agregada $Q^*=nq^*$ | Distinga la producción individual $q^*$ de la agregada $Q^*=nq^*$: la caída de $q^*$ es compatible con una expansión de la oferta total del mercado. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab02-01` | - | Empresas idénticas $C_i(q)=C(q)$ con equilibrio simétrico interior $q^*>0$ | Con asimetría de costos no se reduce el sistema a una sola ecuación $H(q,n)=0$. | - |
| `A-Hab02-02` | - | Signos $P'<0$, $P''\le 0$ y $C''\ge 0$ en torno al equilibrio | Si $P''>0$ fuese muy grande, el signo de $dq^*/dn$ podría revertirse. | - |

---

### [Hab-03] Derivación del Índice de Lerner en Oligopolio de Cournot (Skill)

- **Bloom Level:** Analyze
- **Session:** Unidad 18: Derivación del Índice de Lerner en Oligopolio de Cournot
- **Prerequisites:** C-02
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, unstructured_model
- **Evidence Citations:** `3. Cournot.pdf` (page 18)

#### Description & Cognitive Model
Reordenamiento de la condición interior $P(Q)+q_iP'(Q)=C_i'(q_i)$ en función de la cuota de mercado $s_i=q_i/Q$ y la elasticidad-precio de demanda $\varepsilon=\frac{dQ}{dP}\frac{P}{Q}=\frac{P}{QP'(Q)}<0$ para derivar $\frac{P-C_i'}{P}=\frac{s_i}{|\varepsilon|}$.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab03-01` | Multiplica por elasticidad | skipped_step | high | $\frac{P-C_i'}{P}=s_i|\varepsilon|$ | Verifique que $\varepsilon=\frac{P}{QP'(Q)}$, de modo que su recíproco es $-\frac{QP'(Q)}{P}=\frac{1}{|\varepsilon|}$: mayor elasticidad reduce el poder de mercado. |
| `D-Hab03-02` | Omite cuota de mercado | skipped_step | high | $\frac{P-C_i'}{P}=\frac{1}{|\varepsilon|}$ | Al multiplicar y dividir $-q_iP'(Q)/P$ por $Q$ aparece el factor $s_i=q_i/Q$; el caso de monopolio se recupera únicamente cuando $s_i=1$. |
| `D-Hab03-03` | Omite valor absoluto | skipped_step | high | $\frac{P-C_i'}{P}=\frac{s_i}{\varepsilon}$ con $\varepsilon<0$ | Como $P'(Q)<0$ implica $\varepsilon<0$, el término $-QP'(Q)/P$ equivale a $-1/\varepsilon=1/|\varepsilon|>0$, garantizando $P>C_i'$ para toda empresa activa. |
| `D-Hab03-04` | Divide entre costo marginal | conceptual_swap | high | $\frac{P-C_i'}{C_i'}=\frac{s_i}{|\varepsilon|}$ | El índice de Lerner se define sobre el precio de mercado $P(Q)$ como denominador para poder expresar $-QP'(Q)/P$ en términos de la elasticidad de demanda. |
| `D-Hab03-05` | Invierte cuota de mercado | conceptual_swap | high | $\frac{P-C_i'}{P}=\frac{1}{s_i|\varepsilon|}$ | Recuerde que una mayor participación $s_i$ otorga mayor poder de fijación de margen sobre el costo marginal, por lo que $s_i$ debe ir en el numerador. |
| `D-Hab03-06` | Confunde elasticidad y pendiente | conceptual_swap | high | $\varepsilon=\frac{QP'(Q)}{P}$ | La elasticidad-precio de demanda es $\varepsilon=\frac{dQ}{dP}\frac{P}{Q}$; como $P'(Q)=dP/dQ$, debe invertirse a $\frac{P}{QP'(Q)}$. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab03-01` | - | Empresa activa con $q_i>0$, $P(Q)>0$ y $P'(Q)<0$ | Si $q_i=0$ no se cumple la igualdad $IMg_i=CMg_i$ ni aplica el índice de Lerner. | - |

---

### [Hab-04] Resolución de Cournot Lineal con Costos Heterogéneos (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 20: Resolución de Cournot Lineal con Costos Heterogéneos
- **Prerequisites:** C-02, Hab-01
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, unstructured_model, adversarial_break
- **Evidence Citations:** `3. Cournot.pdf` (page 20)

#### Description & Cognitive Model
Deducción de la mejor respuesta afín $R_i(Q_{-i})=\max\{0,\frac{a-c_i}{2b}-\frac{1}{2}Q_{-i}\}$ y las soluciones cerradas interiores $Q^*=\frac{na-\sum_{i=1}^n c_i}{b(n+1)}$, $P^*=\frac{a+\sum_{i=1}^n c_i}{n+1}$ y $q_i^*=\frac{P^*-c_i}{b}$ bajo demanda $P=a-bQ$ y costos $C_i=c_iq_i$.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab04-01` | Pendiente unitaria en BR | skipped_step | high | $R_i(Q_{-i})=\frac{a-c_i}{b}-Q_{-i}$ | Al escribir $Q=q_i+Q_{-i}$ dentro de $a-bQ-bq_i-c_i=0$ se acumulan dos términos $-bq_i$, dando pendiente $\partial R_i/\partial Q_{-i}=-1/2$. |
| `D-Hab04-02` | Divide Q por n en vez de n+1 | skipped_step | high | $Q^*=\frac{na-\sum_{i=1}^n c_i}{bn}$ | Al sumar $n$ veces $-Q$ en el lado derecho y trasladarlo al lado izquierdo junto con $Q$, el coeficiente total resulta $(n+1)Q$, no $nQ$. |
| `D-Hab04-03` | Precio sin a aislado | skipped_step | high | $P^*=\frac{na+\sum_{i=1}^n c_i}{n+1}$ | Sustituya $Q^*$ en $P^*=a-bQ^*$: al llevar a común denominador $(n+1)$, los términos $na$ y $-na$ se cancelan y queda $a+\sum c_i$. |
| `D-Hab04-04` | Omite restricción de no negatividad | conceptual_swap | high | $R_i(Q_{-i})=\frac{a-c_i}{2b}-\frac{1}{2}Q_{-i}$ para todo $Q_{-i}\ge 0$ | Incluya siempre el operador $\max\{0,\cdot\}$ en la mejor respuesta y verifique $q_i^*>0$ para confirmar que la empresa permanece activa. |
| `D-Hab04-05` | Error de signo en suma de costos | conceptual_swap | high | $Q^*=\frac{na+\sum_{i=1}^n c_i}{b(n+1)}$ | Verifique la estática económica: mayores costos marginales $c_i$ reducen la producción agregada $Q^*$ y elevan el precio de equilibrio $P^*$. |
| `D-Hab04-06` | Cantidad con costo promedio | conceptual_swap | high | $q_i^*=\frac{P^*-\bar{c}}{b}$ | El precio $P^*$ depende de la suma de costos, pero cada empresa activa ajusta su producción según su propio costo marginal: $q_i^*=(P^*-c_i)/b$. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab04-01` | - | Demanda lineal $P=a-bQ$ con $b>0$ y costos lineales $C_i=c_iq_i$ con $c_i<a$ | Sin estos supuestos la mejor respuesta deja de ser afín por tramos. | - |
| `A-Hab04-02` | - | Verificación de solución interior $q_i^*>0$ (es decir, $P^*>c_i$) para cada empresa incluida | Si alguna firma incumple $P^*>c_i$, debe excluirse del sistema interior. | - |

---

### [C-06] Cournot Lineal Simétrico y Convergencia Competitiva (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 21: Cournot Lineal Simétrico y Convergencia Competitiva
- **Prerequisites:** Hab-04, Hab-02
- **Recommended Modalities:** adversarial_break, multiple_select, unstructured_model
- **Evidence Citations:** `3. Cournot.pdf` (page 21)

#### Description & Cognitive Model
Especialización del equilibrio heterogéneo con $c_i=c$ a $q^*=\frac{a-c}{b(n+1)}$, $Q^*=\frac{n(a-c)}{b(n+1)}$, $P^*=\frac{a+nc}{n+1}$ y $\pi_i^*=\frac{(a-c)^2}{b(n+1)^2}$, analizando el límite competitivo cuando $n\to\infty$.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C06-01` | Beneficio sin cuadrado | conceptual_swap | high | $\pi_i^*=\frac{(a-c)^2}{b(n+1)}$ | Multiplique el margen $P^*-c=\frac{a-c}{n+1}$ por la cantidad $q^*=\frac{a-c}{b(n+1)}$: el denominador debe contener $(n+1)^2$. |
| `D-C06-02` | Límite de Q nulo | conceptual_swap | high | Cuando $n\to\infty$, la producción agregada $Q^*$ converge a $0$ igual que $q_i^*$ | Note que $\lim_{n\to\infty}\frac{n}{n+1}=1$, por lo que $Q^*\to\frac{a-c}{b}$ (el nivel competitivo donde $P=c$) aunque cada firma produzca casi cero. |
| `D-C06-03` | Precio límite en a | conceptual_swap | high | Cuando $n\to\infty$, el precio de equilibrio $P^*=\frac{a+nc}{n+1}$ converge a $a$ | Divida numerador y denominador entre $n$: $\frac{a/n+c}{1+1/n}\to c$, recuperando la condición competitiva de precio igual a costo marginal. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C06-01` | - | Costos marginales idénticos $c_i=c<a$ y demanda lineal $P=a-bQ$ con $b>0$ | Con heterogeneidad de costos no aplica la fórmula simétrica directa. | - |
| `A-C06-02` | - | Ausencia de costos fijos de entrada que limiten $n$ | Con costos fijos positivos no se alcanza el límite continuo $n\to\infty$. | - |

---

### [H-02] Conjeturas Asimétricas en el Modelo de Sweezy (Fact)

- **Bloom Level:** Understand
- **Session:** Unidad 2: Conjeturas Asimétricas en el Modelo de Sweezy
- **Prerequisites:** None
- **Recommended Modalities:** concept_matching, multiple_select, fill_in_the_blank
- **Evidence Citations:** `8. Sweezy.Rigidez de precio.pdf` (page 2)

#### Description & Cognitive Model
Partiendo de un precio oligopólico vigente $p^*>0$ y cantidad $q^*>0$, la empresa asume que si sube su precio ($p_i>p^*$) sus rivales no la seguirán (demanda relativamente elástica) y si lo baja ($p_i<p^*$) sí la seguirán (demanda relativamente inelástica).

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-H02-01` | Simetría de reacción | conceptual_swap | high | Los rivales siguen por igual alzas y bajas de precio | Distinga el caso de alza del caso de baja: la asimetría estratégica es el origen mismo del quiebre de la demanda. |
| `D-H02-02` | Inversión de conjeturas | conceptual_swap | high | Rivales siguen el alza y no siguen la baja de precio | Recuerde el incentivo de los rivales: mantienen precio para captar clientes ante un alza y reducen precio para no perderlos ante una baja. |
| `D-H02-03` | Confusión de elasticidades | conceptual_swap | high | Demanda inelástica por encima de $p^*$ y elástica por debajo | Si los rivales no siguen el alza, la empresa pierde muchas ventas, por lo que la rama superior resulta relativamente elástica. |

---

### [C-07] Demanda Inversa Quebrada y Elasticidades Laterales de Sweezy (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 5: Demanda Inversa Quebrada y Elasticidades Laterales de Sweezy
- **Prerequisites:** H-02
- **Recommended Modalities:** multiple_select, adversarial_break, open_symbolic
- **Evidence Citations:** `8. Sweezy.Rigidez de precio.pdf` (page 5)

#### Description & Cognitive Model
La demanda inversa por tramos $P(q)$ con ramas $P_H(q)$ ($0\le q<q^*$) y $P_L(q)$ ($q>q^*$) es continua en $(q^*,p^*)$ con $P_H(q^*)=P_L(q^*)=p^*$, pero no diferenciable porque $|P'_H(q^*)|<|P'_L(q^*)|$ (equivale a $P'_H(q^*)>P'_L(q^*)$) y $|\varepsilon_H|>|\varepsilon_L|$.

#### Fused Distractor Models (4)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C07-01` | Error de signo en pendientes | conceptual_swap | high | $P'_H(q^*)<P'_L(q^*)$ por ser la rama $H$ más plana | Considere que ambas pendientes son negativas: un número negativo de menor valor absoluto es algebraicamente mayor. |
| `D-C07-02` | Discontinuidad en la demanda | conceptual_swap | high | $P(q)$ presenta un salto en $q^*$ porque tiene un quiebre | Diferencie continuidad de diferenciabilidad: en el quiebre ambas ramas coinciden en $p^*$, pero cambian sus pendientes. |
| `D-C07-03` | Inversión de elasticidades laterales | conceptual_swap | high | $|\varepsilon_H|<|\varepsilon_L|$ alrededor del punto $(q^*,p^*)$ | Vincule elasticidad e inversa de la pendiente: una rama superior más plana implica mayor sensibilidad de la cantidad ante el precio. |
| `D-C07-04` | Dominio invertido de ramas | conceptual_swap | high | $P_H(q)$ rige para $q>q^*$ y $P_L(q)$ para $q<q^*$ | Relacione precio alto ($p>p^*$) con menor cantidad vendida ($q<q^*$) sobre una demanda decreciente. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C07-01` | - | Continuidad y monotonía decreciente: $P_H(q^*)=P_L(q^*)=p^*$ con $P'_H(q)<0$ y $P'_L(q)<0$ | Sin continuidad o pendiente negativa, el quiebre no separa correctamente los regímenes de alza y baja de precio. | - |

---

### [Hab-05] Cálculo del Ingreso Marginal por Tramos en Sweezy (Skill)

- **Bloom Level:** Analyze
- **Session:** Unidad 8: Cálculo del Ingreso Marginal por Tramos en Sweezy
- **Prerequisites:** C-07
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, unstructured_model
- **Evidence Citations:** `8. Sweezy.Rigidez de precio.pdf` (page 8)

#### Description & Cognitive Model
A partir del ingreso total continuo $IT(q)=P(q)q$ definido por tramos en $(q^*,p^*)$, se derivan los ingresos marginales laterales $IMg_H(q)=P_H(q)+qP'_H(q)$ para $q<q^*$ e $IMg_L(q)=P_L(q)+qP'_L(q)$ para $q>q^*$, evaluados en $q^*$ como $p^*+q^*P'_k(q^*)$.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab05-01` | Omite regla del producto | skipped_step | high | $IMg_k(q)=P_k(q)$ sin el término $qP'_k(q)$ | Aplique la regla del producto al derivar $P_k(q)q$: la empresa debe considerar el efecto precio $qP'_k(q)$ además del ingreso de la unidad adicional. |
| `D-Hab05-02` | Omite término $P_k(q)$ | skipped_step | high | $IMg_k(q)=qP'_k(q)$ al derivar el ingreso total | Incluya ambos sumandos de la derivada de $P_k(q)q$: el precio vigente $P_k(q)$ más el ajuste inframarginal $qP'_k(q)$. |
| `D-Hab05-03` | Signo negativo adicional | conceptual_swap | high | $IMg_k(q)=P_k(q)-qP'_k(q)$ restando la pendiente negativa | Recuerde que la pendiente $P'_k(q)$ ya es negativa; restarla duplicaría el signo y elevaría falsamente el ingreso marginal sobre el precio. |
| `D-Hab05-04` | Deriva solo el precio | conceptual_swap | high | $IMg_k(q)=P'_k(q)$ confundiendo ingreso marginal con pendiente | Distinga $\frac{dP_k}{dq}$ de $\frac{d(P_k(q)q)}{dq}$: debe multiplicar primero por $q$ antes de derivar. |
| `D-Hab05-05` | Evalúa en ramas erróneas | conceptual_swap | high | $IMg_H(q^*)=p^*+q^*P'_L(q^*)$ cruzando subíndices | Mantenga la correspondencia de cada rama lateral: el ingreso marginal superior usa exclusivamente la pendiente $P'_H(q^*)$. |
| `D-Hab05-06` | Asume igualdad lateral | conceptual_swap | high | $IMg_H(q^*)=IMg_L(q^*)$ por ser $IT(q)$ continuo en $q^*$ | Separe continuidad de diferenciabilidad: aunque $IT(q)$ converge a $p^*q^*$ por ambos lados, sus pendientes laterales difieren. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab05-01` | - | Diferenciabilidad unilateral de $P_H(q)$ para $q\le q^*$ y de $P_L(q)$ para $q\ge q^*$ | Sin derivadas laterales bien definidas no existen $IMg_H(q^*)$ ni $IMg_L(q^*)$. | - |

---

### [C-08] Brecha de Discontinuidad del Ingreso Marginal en Sweezy (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 9: Brecha de Discontinuidad del Ingreso Marginal en Sweezy
- **Prerequisites:** Hab-05
- **Recommended Modalities:** proof_dag, adversarial_break, multiple_select
- **Evidence Citations:** `8. Sweezy.Rigidez de precio.pdf` (page 9)

#### Description & Cognitive Model
Dado $q^*>0$ y la desigualdad $P'_H(q^*)>P'_L(q^*)$, se deduce $p^*+q^*P'_H(q^*)>p^*+q^*P'_L(q^*)$, por lo que $IMg_H(q^*)>IMg_L(q^*)$. Definiendo $\underline{m}\equiv IMg_L(q^*)$ y $\overline{m}\equiv IMg_H(q^*)$, el intervalo $[\underline{m},\overline{m}]$ constituye la brecha del ingreso marginal.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C08-01` | Cotas de la brecha invertidas | conceptual_swap | high | $\underline{m}=IMg_H(q^*)$ y $\overline{m}=IMg_L(q^*)$ | Verifique el orden algebraico: como $P'_H(q^*)>P'_L(q^*)$ y $q^*>0$, el límite superior corresponde a la rama $H$ y el inferior a la rama $L$. |
| `D-C08-02` | Confusión de discontinuidad con salto de precio | conceptual_swap | high | El precio de mercado salta verticalmente entre $\underline{m}$ y $\overline{m}$ | Recuerde que la discontinuidad ocurre en la función de ingreso marginal en $q^*$, mientras la demanda inversa permanece fija y continua en $p^*$. |
| `D-C08-03` | Omisión de q* positivo | conceptual_swap | high | La brecha existe incluso cuando $q^*=0$ | Evalúe en $q^*=0$: el término $q^*P'_k(q^*)$ se anula y ambos ingresos marginales coinciden en $p^*$, cerrando la brecha. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C08-01` | - | Producción de referencia positiva $q^*>0$ y quiebre estricto $P'_H(q^*)>P'_L(q^*)$ | Si $q^*=0$ o $P'_H(q^*)=P'_L(q^*)$, la brecha colapsa a un punto y desaparece la discontinuidad. | - |

---

### [C-09] Concavidad Estricta de Beneficios por Rama en Sweezy (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 11: Concavidad Estricta de Beneficios por Rama en Sweezy
- **Prerequisites:** Hab-05
- **Recommended Modalities:** proof_dag, adversarial_break, multiple_select
- **Evidence Citations:** `8. Sweezy.Rigidez de precio.pdf` (page 11)

#### Description & Cognitive Model
En el problema $\max_{q\ge 0}\pi(q)=P(q)q-C(q)$, la segunda derivada en cada rama $k\in\{H,L\}$ es $\pi''_k(q)=2P'_k(q)+qP''_k(q)-C''(q)$. Bajo $P'_k(q)<0$, $P''_k(q)\le 0$ y $C''(q)\ge 0$, resulta $\pi''_k(q)<0$, garantizando unicidad de cualquier óptimo interior dentro de cada rama.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C09-01` | Omite el factor 2 | conceptual_swap | high | $\pi''_k(q)=P'_k(q)+qP''_k(q)-C''(q)$ | Aplique la regla del producto a $qP'_k(q)$: aparece un segundo $P'_k(q)$ que se suma al proveniente de derivar $P_k(q)$. |
| `D-C09-02` | Signo erróneo del costo | conceptual_swap | high | $\pi''_k(q)=2P'_k(q)+qP''_k(q)+C''(q)$ | Mantenga el signo negativo de $-C(q)$ al derivar sucesivamente: costos convexos ($C''\ge 0$) refuerzan la concavidad del beneficio. |
| `D-C09-03` | Confunde concavidad por rama con diferenciabilidad global | conceptual_swap | high | $\pi''_k(q)<0$ implica que $\pi'(q^*)=0$ en el quiebre | Recuerde que la condición de segundo orden $\pi''_k(q)<0$ opera en el interior de cada rama y no elimina el quiebre en $q^*$. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C09-01` | - | Condiciones de curvatura $P'_k(q)<0$, $P''_k(q)\le 0$ y $C''(q)\ge 0$ para $k\in\{H,L\}$ | Si la demanda fuera muy convexa o los costos fuertemente cóncavos, $\pi''_k(q)$ podría volverse positiva y perderse la unicidad. | - |

---

### [Hab-06] Condiciones Laterales de Optimalidad y Rigidez en el Quiebre (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 12: Condiciones Laterales de Optimalidad y Rigidez en el Quiebre
- **Prerequisites:** C-08, C-09
- **Recommended Modalities:** proof_dag, open_symbolic, adversarial_break
- **Evidence Citations:** `8. Sweezy.Rigidez de precio.pdf` (page 12)

#### Description & Cognitive Model
Como $\pi(q)$ no es diferenciable en $q^*$, la optimalidad local del quiebre exige que las derivadas laterales satisfagan $\pi'_-(q^*)=IMg_H(q^*)-CMg(q^*)\ge 0$ y $\pi'_+(q^*)=IMg_L(q^*)-CMg(q^*)\le 0$, lo que equivale a $IMg_L(q^*)\le CMg(q^*)\le IMg_H(q^*)$ y sostiene $p=p^*$.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab06-01` | Condición clásica de igualdad | skipped_step | high | Exige $IMg(q^*)=CMg(q^*)$ como condición necesaria de óptimo | En un punto con quiebre no existe una única derivada; sustituya la igualdad por las dos desigualdades laterales $\pi'_-(q^*)\ge 0$ y $\pi'_+(q^*)\le 0$. |
| `D-Hab06-02` | Signos laterales invertidos | skipped_step | high | $\pi'_-(q^*)\le 0$ y $\pi'_+(q^*)\ge 0$ para un máximo | Para un máximo local en $q^*$, el beneficio debe crecer al acercarse por la izquierda ($\pi'_-\ge 0$) y decrecer al alejarse por la derecha ($\pi'_+\le 0$). |
| `D-Hab06-03` | Intercambio H y L en derivadas | conceptual_swap | high | $\pi'_-(q^*)=IMg_L(q^*)-CMg(q^*)$ y $\pi'_+(q^*)=IMg_H(q^*)-CMg(q^*)$ | Recuerde qué rama rige a cada lado de $q^*$: por la izquierda ($q<q^*$) aplica $P_H$ y por la derecha ($q>q^*$) aplica $P_L$. |
| `D-Hab06-04` | Desigualdad de intervalo invertida | conceptual_swap | high | $IMg_H(q^*)\le CMg(q^*)\le IMg_L(q^*)$ | Alinee los extremos con el tamaño de los ingresos marginales: el menor valor $\underline{m}=IMg_L(q^*)$ siempre va a la izquierda. |
| `D-Hab06-05` | Comparación con precio en vez de IMg | conceptual_swap | high | Optimalidad requiere $p^*\in[\underline{m},\overline{m}]$ | Evalúe la variable de costo marginal $CMg(q^*)$ dentro del intervalo $[\underline{m},\overline{m}]$ para decidir si conviene alterar la producción. |
| `D-Hab06-06` | Rigidez sin verificar concavidad | conceptual_swap | high | Cualquier $CMg(q^*)$ en la brecha impide saltos globales sin restricciones | Apoye la suficiencia del máximo en la concavidad por ramas para asegurar que las derivadas no vuelvan a cambiar de signo. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab06-01` | - | Función de costos diferenciable en $q^*$ con $CMg(q^*)=C'(q^*)$ bien definido | Si $C(q)$ tuviera un quiebre adicional en $q^*$, habría que distinguir costos marginales laterales. | - |

---

### [C-10] Zona de Insensibilidad y Salida de la Brecha de Costos (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 14: Zona de Insensibilidad y Salida de la Brecha de Costos
- **Prerequisites:** Hab-06
- **Recommended Modalities:** adversarial_break, unstructured_model, multiple_select
- **Evidence Citations:** `8. Sweezy.Rigidez de precio.pdf` (page 14)

#### Description & Cognitive Model
Dada una familia $CMg(q;\theta)$, el conjunto $\Theta^*=\{\theta:\underline{m}\le CMg(q^*;\theta)\le\overline{m}\}$ induce estática comparativa local nula ($\frac{dq}{d\theta}=0$, $\frac{dp}{d\theta}=0$). Si $CMg(q^*)>\overline{m}$ entonces $\pi'_-(q^*)<0$; si $CMg(q^*)<\underline{m}$ entonces $\pi'_+(q^*)>0$, induciendo el abandono del quiebre.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C10-01` | Rigidez absoluta | conceptual_swap | high | El precio permanece en $p^*$ ante cualquier perturbación de costos | Distinga zona de insensibilidad de invariancia total: choques grandes que sacan al costo marginal de la brecha rompen la rigidez. |
| `D-C10-02` | Dirección errónea al salir por arriba | conceptual_swap | high | Si $CMg(q^*)>\overline{m}$, la empresa expande cantidad por encima de $q^*$ | Evalúe el signo marginal: con costo marginal mayor que $IMg_H(q^*)$, reducir ligeramente la producción respecto a $q^*$ incrementa el beneficio. |
| `D-C10-03` | Dirección errónea al salir por abajo | conceptual_swap | high | Si $CMg(q^*)<\underline{m}$, la empresa contrae cantidad por debajo de $q^*$ | Observe el incentivo de la rama inferior: como el ingreso marginal adicional supera al costo marginal, producir más que $q^*$ eleva beneficios. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C10-01` | - | Perturbación paramétrica $\theta$ que desplaza $CMg(q^*;\theta)$ manteniendo fija la brecha $[\underline{m},\overline{m}]$ | Si el parámetro también desplaza la demanda, los límites $\underline{m}$ y $\overline{m}$ cambian simultáneamente. | - |

---

### [Hab-07] Brecha de Rigidez en el Caso Lineal de Sweezy (Skill)

- **Bloom Level:** Analyze
- **Session:** Unidad 18: Brecha de Rigidez en el Caso Lineal de Sweezy
- **Prerequisites:** Hab-06
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, unstructured_model
- **Evidence Citations:** `8. Sweezy.Rigidez de precio.pdf` (page 18)

#### Description & Cognitive Model
Con ramas lineales $P_H(q)=p^*-b_H(q-q^*)$ ($q\le q^*$) y $P_L(q)=p^*-b_L(q-q^*)$ ($q\ge q^*$) donde $0<b_H<b_L$, los ingresos marginales son $IMg_k(q)=p^*+b_kq^*-2b_kq$. Evaluando en $q^*$ se obtiene $IMg_k(q^*)=p^*-b_kq^*$ y la brecha $\Delta IMg=(b_L-b_H)q^*>0$.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab07-01` | Duplicación del término en q* | skipped_step | high | $IMg_k(q^*)=p^*-2b_kq^*$ en lugar de $p^*-b_kq^*$ | Expanda primero $P_k(q)=p^*+b_kq^*-b_kq$ antes de duplicar la pendiente: al evaluar en $q^*$, $+b_kq^*-2b_kq^*$ se simplifica a $-b_kq^*$. |
| `D-Hab07-02` | Factor 2 en la brecha | skipped_step | high | $\Delta IMg=2(b_L-b_H)q^*$ | Calcule la resta exacta $(p^*-b_Hq^*)-(p^*-b_Lq^*)$: el coeficiente de $(b_L-b_H)q^*$ es la unidad. |
| `D-Hab07-03` | Orden de pendientes invertido | conceptual_swap | high | $\Delta IMg=(b_H-b_L)q^*$ o condición $0<b_L<b_H$ | Recuerde que la rama superior $H$ es más plana ($b_H<b_L$), por lo que $b_L-b_H>0$ asegura una brecha estrictamente positiva. |
| `D-Hab07-04` | Omisión del factor q* | conceptual_swap | high | $\Delta IMg=b_L-b_H$ independiente de la cantidad vendida | Verifique las unidades económicas: el tamaño de la brecha escala proporcionalmente con la cantidad de referencia $q^*$. |
| `D-Hab07-05` | Suma en vez de resta | conceptual_swap | high | $\Delta IMg=(b_L+b_H)q^*$ | Calcule la diferencia entre el límite superior $p^*-b_Hq^*$ y el inferior $p^*-b_Lq^*$; al distribuir el signo menos se cancela $p^*$ y se obtiene $(b_L-b_H)q^*$. |
| `D-Hab07-06` | Intercambio de cotas en el caso lineal | conceptual_swap | high | $p^*-b_Hq^*\le CMg(q^*)\le p^*-b_Lq^*$ | Como $b_L>b_H$ y $q^*>0$, restar un término mayor produce un número menor; por ello $p^*-b_Lq^*$ es la cota inferior. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab07-01` | - | Linealidad por tramos con parámetros de pendiente que cumplen $0<b_H<b_L$ y punto $(q^*,p^*)\in\mathbb{R}_{++}^2$ | Si $b_H=b_L$ la demanda no tiene quiebre; si $b_H>b_L$ se invierte la hipótesis de Sweezy. | - |

---

### [Hab-08] Intervalo de Costo Marginal Constante Compatible con el Quiebre (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 19: Intervalo de Costo Marginal Constante Compatible con el Quiebre
- **Prerequisites:** Hab-07
- **Recommended Modalities:** fill_in_the_blank, open_symbolic, adversarial_break
- **Evidence Citations:** `8. Sweezy.Rigidez de precio.pdf` (page 19)

#### Description & Cognitive Model
Bajo la función de costos lineal $C(q)=cq+F$ con costo marginal constante $CMg(q)=c$, el punto quebrado $(q^*,p^*)$ permanece óptimo para todo $c\in[c_{\min},c_{\max}]$, donde $c_{\min}=p^*-b_Lq^*$, $c_{\max}=p^*-b_Hq^*$ y la amplitud del rango es $c_{\max}-c_{\min}=(b_L-b_H)q^*$.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab08-01` | Inclusión del costo fijo F | skipped_step | high | $c_{\min}=p^*-b_Lq^*-F$ o $c+F\in[c_{\min},c_{\max}]$ | Al derivar $C(q)=cq+F$, el costo fijo $F$ desaparece; solo el costo marginal $c$ se compara con los ingresos marginales laterales. |
| `D-Hab08-02` | Límites $c_min$ y $c_max$ invertidos | skipped_step | high | $c_{\min}=p^*-b_Hq^*$ y $c_{\max}=p^*-b_Lq^*$ | Compare ambos extremos usando $b_H<b_L$: restar $b_Lq^*$ a $p^*$ siempre genera el menor valor del intervalo. |
| `D-Hab08-03` | Punto único de costo marginal | conceptual_swap | high | Solo un valor exacto de $c$ sostiene el equilibrio $(q^*,p^*)$ | Reconozca la implicación central de Sweezy: todo el intervalo continuo $[c_{\min},c_{\max}]$ genera exactamente el mismo par $(q^*,p^*)$. |
| `D-Hab08-04` | Amplitud independiente de la brecha | conceptual_swap | high | $c_{\max}-c_{\min}=p^*$ o depende de $F$ | Reste ambos extremos: el precio vigente $p^*$ se cancela y la longitud resulta exactamente $(b_L-b_H)q^*$. |
| `D-Hab08-05` | Uso de pendiente errónea para $c_max$ | conceptual_swap | high | $c_{\max}=p^*-2b_Hq^*$ aplicando el factor del IMg global | Recuerde la simplificación en $q^*$: el ingreso marginal lateral de la rama $H$ es $p^*-b_Hq^*$, no $p^*-2b_Hq^*$. |
| `D-Hab08-06` | No verifica positividad de c | conceptual_swap | high | El intervalo $[c_{\min},c_{\max}]$ nunca requiere restricción económica de costos | En aplicaciones económicas, el costo marginal debe ser no negativo ($c\ge 0$); si $c_{\min}<0$, la región factible se trunca en cero. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab08-01` | - | Tecnología de costo marginal constante $C(q)=cq+F$ con $c\ge 0$ y $F\ge 0$ | Si el costo marginal fuera creciente o decreciente, habría que evaluar $CMg(q^*)$ en lugar del escalar constante $c$. | - |

---

### [H-03] Alcance Explicativo y Limitación Fundamental de Sweezy (Fact)

- **Bloom Level:** Understand
- **Session:** Unidad 20: Alcance Explicativo y Limitación Fundamental de Sweezy
- **Prerequisites:** C-10, C-02
- **Recommended Modalities:** multiple_select, concept_matching, fill_in_the_blank
- **Evidence Citations:** `8. Sweezy.Rigidez de precio.pdf` (page 20)

#### Description & Cognitive Model
El modelo de Sweezy explica por qué un precio oligopólico vigente puede ser rígido y por qué variaciones moderadas de costos no se trasladan a precios mediante conjeturas asimétricas y la brecha del ingreso marginal, pero no determina cómo se formó el precio inicial $p^*$.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-H03-01` | Determinación del precio inicial | conceptual_swap | high | Sweezy determina endógenamente el valor inicial de $(q^*,p^*)$ | Diferencie rigidez de determinación: Sweezy toma $(q^*,p^*)$ como dato observado de referencia y no resuelve su origen. |
| `D-H03-02` | Equivalencia con Cournot o Bertrand | conceptual_swap | high | Sweezy predice el mismo equilibrio inicial único que Cournot | Recuerde el contraste inicial del modelo: a diferencia de Cournot o Bertrand, su objetivo no es calcular inicialmente $(q^*,p^*)$. |
| `D-H03-03` | Traslado nulo ante todo choque | conceptual_swap | high | El modelo demuestra que ningún choque de costos altera jamás el precio | Acote el alcance explicativo: el modelo justifica la ausencia de traslado únicamente para variaciones moderadas de costos dentro de la brecha. |

---
