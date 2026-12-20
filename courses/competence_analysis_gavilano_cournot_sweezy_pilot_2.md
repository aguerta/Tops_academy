# Cognitive Task Analysis (CTA): Gavilano Cournot Sweezy Pilot 2

- **Course ID:** `gavilano_cournot_sweezy_pilot_2`
- **Macro-Competency:** Dominio y aplicación analítica integral de Gavilano Cournot Sweezy Pilot 2
- **Structure:** 20 total competencies (3 Facts, 9 Concepts, 8 Skills) with 85 fused distractors.

## Curriculum Overview

| ID | Name | Type | Bloom | Session | Prerequisites | Distractors |
|:---|:---|:---:|:---:|:---|:---|:---:|
| `H-01` | Primitivas del Juego de Cournot | Fact | Remember | Unidad 3: Primitivas del Juego de Cournot | - | 3 |
| `C-01` | Optimización y Concavidad de Cournot | Concept | Evaluate | Unidad 5: Optimización y Concavidad de Cournot | H-01 | 3 |
| `Hab-01` | Derivación Implícita de Mejor Respuesta | Skill | Evaluate | Unidad 6: Derivación Implícita de Mejor Respuesta | C-01 | 6 |
| `C-02` | Equilibrio de Nash-Cournot y Kuhn-Tucker | Concept | Evaluate | Unidad 9: Equilibrio de Nash-Cournot y Kuhn-Tucker | C-01 | 3 |
| `C-03` | Existencia de Punto Fijo en Cournot | Concept | Analyze | Unidad 10: Existencia de Punto Fijo en Cournot | C-02 | 3 |
| `C-04` | Unicidad por Contracción en Cournot | Concept | Evaluate | Unidad 13: Unicidad por Contracción en Cournot | Hab-01, C-03 | 3 |
| `C-05` | Estabilidad Local de Mejores Respuestas | Concept | Evaluate | Unidad 14: Estabilidad Local de Mejores Respuestas | C-04 | 3 |
| `Hab-02` | Estática Comparativa Simétrica respecto a n | Skill | Evaluate | Unidad 17: Estática Comparativa Simétrica respecto a n | Hab-01, C-02 | 6 |
| `Hab-03` | Derivación del Índice de Lerner en Cournot | Skill | Analyze | Unidad 18: Derivación del Índice de Lerner en Cournot | C-02 | 6 |
| `Hab-04` | Equilibrio de Cournot Lineal Heterogéneo | Skill | Evaluate | Unidad 20: Equilibrio de Cournot Lineal Heterogéneo | Hab-01, C-02 | 6 |
| `Hab-05` | Límite Competitivo del Cournot Simétrico | Skill | Evaluate | Unidad 21: Límite Competitivo del Cournot Simétrico | Hab-04, Hab-02 | 6 |
| `H-02` | Conjeturas Asimétricas de Sweezy | Fact | Understand | Unidad 3: Conjeturas Asimétricas de Sweezy | H-01 | 3 |
| `C-06` | Demanda Inversa Quebrada y Elasticidades Laterales | Concept | Analyze | Unidad 5: Demanda Inversa Quebrada y Elasticidades Laterales | H-02 | 4 |
| `C-07` | Discontinuidad y Brecha del Ingreso Marginal en Sweezy | Concept | Analyze | Unidad 9: Discontinuidad y Brecha del Ingreso Marginal en Sweezy | C-06 | 3 |
| `C-08` | Concavidad por Ramas del Beneficio en Sweezy | Concept | Analyze | Unidad 11: Concavidad por Ramas del Beneficio en Sweezy | C-07 | 3 |
| `C-09` | Optimalidad No Diferenciable y Rigidez de Precios en Sweezy | Concept | Evaluate | Unidad 12: Optimalidad No Diferenciable y Rigidez de Precios en Sweezy | C-07, C-08 | 3 |
| `Hab-06` | Región de Insensibilidad de Costos y Abandono del Quiebre | Skill | Evaluate | Unidad 15: Región de Insensibilidad de Costos y Abandono del Quiebre | C-09 | 6 |
| `Hab-07` | Cálculo del Ingreso Marginal en Demanda Quebrada Lineal | Skill | Analyze | Unidad 17: Cálculo del Ingreso Marginal en Demanda Quebrada Lineal | C-07 | 6 |
| `Hab-08` | Brecha Lineal e Intervalo de Costo Marginal Constante | Skill | Evaluate | Unidad 19: Brecha Lineal e Intervalo de Costo Marginal Constante | C-09, Hab-07 | 6 |
| `H-03` | Alcance y Limitación del Precio Inicial en Sweezy | Fact | Understand | Unidad 20: Alcance y Limitación del Precio Inicial en Sweezy | C-09 | 3 |

---

## Detailed Competency Specifications

### [H-01] Primitivas del Juego de Cournot (Fact)

- **Bloom Level:** Remember
- **Session:** Unidad 3: Primitivas del Juego de Cournot
- **Prerequisites:** None
- **Recommended Modalities:** fill_in_the_blank, multiple_select, concept_matching
- **Evidence Citations:** `3. Cournot.pdf` (page 3)

#### Description & Cognitive Model
El juego simultáneo de Cournot $G=\langle N,\{A_i\}_{i=1}^n,\{\pi_i\}_{i=1}^n\rangle$ con $n\ge 2$ empresas potencialmente heterogéneas define $Q=q_i+Q_{-i}$, demanda inversa $P(Q)$ con $P'(Q)<0$ y beneficios $\pi_i(q_i,q_{-i})=P(Q)q_i-C_i(q_i)$.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-H01-01` | Demanda individual | conceptual_swap | high | $\pi_i=P(q_i)q_i-C_i(q_i)$ | Incluya la producción rival $Q_{-i}$ dentro de la demanda inversa $P(q_i+Q_{-i})$ porque todas las empresas afectan el precio agregado. |
| `D-H01-02` | Simetría obligatoria | conceptual_swap | high | $C_i(\cdot)=C_j(\cdot)$ para todo par | Reconozca que la formulación general admite funciones de costos heterogéneas $C_i(q_i)$ antes de imponer casos simétricos particulares. |
| `D-H01-03` | Pendiente positiva | conceptual_swap | high | $P'(Q)>0$ en el intervalo relevante | Verifique que la demanda inversa es decreciente en la cantidad agregada $Q$, por lo que $P'(Q)<0$ en todo el rango relevante. |

---

### [C-01] Optimización y Concavidad de Cournot (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 5: Optimización y Concavidad de Cournot
- **Prerequisites:** H-01
- **Recommended Modalities:** unstructured_model, adversarial_break, multiple_select
- **Evidence Citations:** `3. Cournot.pdf` (page 5)

#### Description & Cognitive Model
Para una solución interior en Cournot, la condición de primer orden $P(Q)+q_i P'(Q)=C_i'(q_i)$ refleja el efecto inframarginal ($IMg_i<P(Q)$) y la condición suficiente de concavidad estricta exige $2P'(Q)+q_i P''(Q)-C_i''(q_i)<0$.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C01-01` | Precio igual a CMg | conceptual_swap | high | $P(Q)=C_i'(q_i)$ | Al derivar $P(Q)q_i$ respecto de $q_i$, aplique la regla del producto para capturar la caída del precio sobre las unidades inframarginales. |
| `D-C01-02` | Factor uno en CSO | conceptual_swap | high | $P'(Q)+q_i P''(Q)-C_i''(q_i)<0$ | Al volver a derivar $P(Q)+q_i P'(Q)$ respecto de $q_i$, obtenga $2P'(Q)+q_i P''(Q)$ antes de restar $C_i''(q_i)$ para evaluar concavidad. |
| `D-C01-03` | Exige P'' positiva | conceptual_swap | high | $P''(Q)>0$ garantiza concavidad estricta | Para asegurar $\partial^2\pi_i/\partial q_i^2<0$ junto con $P'<0$ y $C_i''\ge 0$, se requiere demanda cóncava o lineal, es decir $P''(Q)\le 0$. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C01-01` | - | Diferenciabilidad $C^2$ de $P(Q)$ y $C_i(q_i)$ | Sin derivadas segundas continuas no aplica la condición de segundo orden estándar. | - |
| `A-C01-02` | - | Comportamiento de Cournot: $\partial Q_{-i}/\partial q_i=0$ | Con conjeturas no nulas cambia el término de efecto inframarginal en la CPO. | - |

---

### [Hab-01] Derivación Implícita de Mejor Respuesta (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 6: Derivación Implícita de Mejor Respuesta
- **Prerequisites:** C-01
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, adversarial_break
- **Evidence Citations:** `3. Cournot.pdf` (page 6)

#### Description & Cognitive Model
Aplicando el Teorema de la Función Implícita a $F_i(q_i,Q_{-i})=P(Q)+q_i P'(Q)-C_i'(q_i)=0$ se obtiene la pendiente de la función de reacción $R_i'(Q_{-i})=-\frac{P'(Q)+q_i P''(Q)}{2P'(Q)+q_i P''(Q)-C_i''(q_i)}$ y el criterio de sustitutos estratégicos.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab01-01` | Omite signo menos | skipped_step | high | $R_i'(Q_{-i})=\frac{P'(Q)+q_i P''(Q)}{2P'(Q)+q_i P''(Q)-C_i''(q_i)}$ | Conserve el signo negativo del Teorema de la Función Implícita: $R_i'(Q_{-i})=-(\partial F_i/\partial Q_{-i})/(\partial F_i/\partial q_i)$. |
| `D-Hab01-02` | Invierte derivadas | skipped_step | high | $R_i'(Q_{-i})=-\frac{2P'(Q)+q_i P''(Q)-C_i''(q_i)}{P'(Q)+q_i P''(Q)}$ | Ubique la parcial respecto de la variable exógena $Q_{-i}$ en el numerador y la parcial respecto de $q_i$ en el denominador. |
| `D-Hab01-03` | Incluye C'' arriba | conceptual_swap | high | $R_i'(Q_{-i})=-\frac{P'(Q)+q_i P''(Q)-C_i''(q_i)}{2P'(Q)+q_i P''(Q)-C_i''(q_i)}$ | Recuerde que el costo propio $C_i(q_i)$ no depende de $Q_{-i}$, por lo que su derivada parcial respecto de $Q_{-i}$ es idénticamente nula. |
| `D-Hab01-04` | Omite $q_i$ P'' | conceptual_swap | high | $R_i'(Q_{-i})=-\frac{P'(Q)}{2P'(Q)-C_i''(q_i)}$ | Diferencie el término $q_i P'(q_i+Q_{-i})$ respecto de $Q_{-i}$ para conservar $q_i P''(Q)$ tanto en el numerador como en el denominador. |
| `D-Hab01-05` | Confunde sustitutos | conceptual_swap | high | $P'(Q)+q_i P''(Q)>0\Rightarrow R_i'(Q_{-i})<0$ | Bajo concavidad el denominador es negativo; con el signo menos externo, $R_i'(Q_{-i})<0$ exige un numerador $P'(Q)+q_i P''(Q)<0$. |
| `D-Hab01-06` | Trata $Q_{-i}$ nulo | conceptual_swap | high | $R_i'(Q_{-i})=0$ para toda demanda decreciente | Como la producción rival altera el precio y el ingreso marginal, la pendiente $R_i'(Q_{-i})$ solo se anula si $P'(Q)+q_i P''(Q)=0$. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab01-01` | - | Condición de regularidad $\partial F_i/\partial q_i\ne 0$ | Si el denominador se anula no puede definirse localmente $q_i=R_i(Q_{-i})$. | - |
| `A-Hab01-02` | - | Concavidad estricta $\partial F_i/\partial q_i<0$ | Sin denominador negativo no se deduce $R_i'<0$ desde $P'+q_i P''<0$. | - |

---

### [C-02] Equilibrio de Nash-Cournot y Kuhn-Tucker (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 9: Equilibrio de Nash-Cournot y Kuhn-Tucker
- **Prerequisites:** C-01
- **Recommended Modalities:** proof_dag, adversarial_break, multiple_select
- **Evidence Citations:** `3. Cournot.pdf` (page 9)

#### Description & Cognitive Model
Con la restricción de no negatividad $q_i\ge 0$, el equilibrio de Nash-Cournot satisface el sistema de Kuhn-Tucker $\mathcal{L}_i=P(Q)q_i-C_i(q_i)+\lambda_i q_i$ con $C_i'(q_i)-P(Q)-q_i P'(Q)\ge 0$ y holgura complementaria nula.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C02-01` | Fuerza interioridad | conceptual_swap | high | $P(Q^*)+q_i^*P'(Q^*)=C_i'(q_i^*)$ para toda empresa | Permita soluciones de esquina cuando una empresa menos eficiente queda fuera: en $q_i^*=0$ puede cumplirse $C_i'(0)>P(Q^*)$. |
| `D-C02-02` | Signo inverso KT | conceptual_swap | high | $P(Q)+q_i P'(Q)-C_i'(q_i)\ge 0$ con $q_i\ge 0$ | Despeje el multiplicador $\lambda_i\ge 0$ desde $IMg_i-CMg_i+\lambda_i=0$ para obtener $C_i'(q_i)-P(Q)-q_i P'(Q)\ge 0$ en equilibrio. |
| `D-C02-03` | Omite holgura | conceptual_swap | high | $q_i\ge 0$ y $\lambda_i\ge 0$ sin exigir $\lambda_i q_i=0$ | Exija $\lambda_i q_i=0$ para que cualquier empresa activa ($q_i^*>0$) anule $\lambda_i$ y satisfaga necesariamente $IMg_i=CMg_i$. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C02-01` | - | Restricción de no negatividad $q_i\ge 0$ para todo $i$ | Si se permitieran cantidades negativas desaparecerían las soluciones de esquina. | - |

---

### [C-03] Existencia de Punto Fijo en Cournot (Concept)

- **Bloom Level:** Analyze
- **Session:** Unidad 10: Existencia de Punto Fijo en Cournot
- **Prerequisites:** C-02
- **Recommended Modalities:** proof_dag, adversarial_break, multiple_select
- **Evidence Citations:** `3. Cournot.pdf` (page 10)

#### Description & Cognitive Model
Si cada $A_i=[0,\bar{q}_i]$ es no vacío, compacto y convexo, $\pi_i(q_i,q_{-i})$ es continua en $q$ y cuasiconcava en $q_i$ (lo que garantiza concavidad estricta cuando $P'<0,P''\le 0,C_i''\ge 0$), la correspondencia $B(q)=\prod_{i=1}^n B_i(q_{-i})$ admite un punto fijo $q^*\in B(q^*)$.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C03-01` | Confunde con unicidad | conceptual_swap | high | Concavidad estricta $\Rightarrow$ equilibrio de Nash único | Distinga óptimo individual y equilibrio global: la concavidad estricta garantiza mejor respuesta única, pero no impide múltiples intersecciones. |
| `D-C03-02` | Omite compacidad | conceptual_swap | high | Existencia asegurada en $A_i=\mathbb{R}_+$ sin cota $\bar{q}_i$ | Acote el espacio de estrategias a $A_i=[0,\bar{q}_i]$ compacto y convexo para que las mejores respuestas sean no vacías, compactas y convexas. |
| `D-C03-03` | Cuasiconcavidad en Q | conceptual_swap | high | Exige cuasiconcavidad conjunta en todo el vector $q$ | La hipótesis de existencia requiere que $\pi_i(q_i,q_{-i})$ sea cuasiconcava únicamente en la estrategia propia $q_i$, dado cada perfil rival $q_{-i}$. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C03-01` | - | Espacio de estrategias compacto $A_i=[0,\bar{q}_i]$ con $\bar{q}_i<\infty$ | Sin compacidad la correspondencia de mejor respuesta puede no alcanzar máximo. | - |
| `A-C03-02` | - | Continuidad de $\pi_i$ y cuasiconcavidad en $q_i$ | Si falla la cuasiconcavidad $B_i(q_{-i})$ puede perder convexidad y el punto fijo fallar. | - |

---

### [C-04] Unicidad por Contracción en Cournot (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 13: Unicidad por Contracción en Cournot
- **Prerequisites:** Hab-01, C-03
- **Recommended Modalities:** proof_dag, adversarial_break, multiple_select
- **Evidence Citations:** `3. Cournot.pdf` (page 13)

#### Description & Cognitive Model
Con mejores respuestas diferenciables, una condición suficiente fuerte para unicidad del punto fijo $q^*=R(q^*)$ por el teorema de Banach es que el operador $R$ sea una contracción ($\|R(q)-R(\tilde{q})\|\le\kappa\|q-\tilde{q}\|$, $\kappa\in[0,1)$), garantizada en norma infinito por $\max_i\sum_{j\ne i}|\partial R_i/\partial q_j|<1$.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C04-01` | Usa factor kappa=1 | conceptual_swap | high | $\max_i\sum_{j\ne i}|\partial R_i/\partial q_j|\le 1$ basta para Banach | El teorema del punto fijo de Banach requiere contracción estricta con $\kappa\in[0,1)$; la igualdad $\kappa=1$ permite múltiples puntos fijos. |
| `D-C04-02` | Omite valor absoluto | conceptual_swap | high | $\max_i\sum_{j\ne i}\partial R_i/\partial q_j<1$ basta para unicidad | Tome valor absoluto $|\partial R_i/\partial q_j|$ porque respuestas muy negativas satisfacen la suma con signo pero violan la condición de contracción. |
| `D-C04-03` | Suma por columnas | conceptual_swap | high | $\max_i |\partial R_i/\partial q_j|<1$ sin sumar sobre rivales $j\ne i$ | En la norma infinito sume sobre todos los rivales $j\ne i$ para cada empresa $i$ antes de exigir que el máximo sea estrictamente menor que uno. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C04-01` | - | Mejor respuesta univaluada y diferenciable $q_i=R_i(q_{-i})$ | Sin diferenciabilidad no puede evaluarse el criterio jacobiano en norma infinito. | - |
| `A-C04-02` | - | Propiedad válida en todo el conjunto relevante $A$ | Si la cota solo se cumple en un punto local, no descarta equilibrios lejanos adicionales. | - |

---

### [C-05] Estabilidad Local de Mejores Respuestas (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 14: Estabilidad Local de Mejores Respuestas
- **Prerequisites:** C-04
- **Recommended Modalities:** unstructured_model, adversarial_break, multiple_select
- **Evidence Citations:** `3. Cournot.pdf` (page 14)

#### Description & Cognitive Model
La dinámica de ajuste $q^{t+1}=R(q^t)$ linealizada alrededor del equilibrio $q^*=R(q^*)$ sigue $q^{t+1}-q^*\approx J_R(q^*)(q^t-q^*)$, siendo localmente estable cuando el radio espectral de la matriz Jacobiana satisface $\rho(J_R(q^*))<1$.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C05-01` | Traza en vez de radio | conceptual_swap | high | Estabilidad local equivale a $\operatorname{tr}(J_R(q^*))<1$ | Determine la estabilidad dinámica local exigiendo que todos los autovalores de $J_R(q^*)$ tengan módulo menor que uno, esto es $\rho(J_R(q^*))<1$. |
| `D-C05-02` | Equivalencia estática | conceptual_swap | high | Existencia y unicidad implican estabilidad automáticamente | Separe los tres conceptos: existencia, unicidad y estabilidad son propiedades distintas y un equilibrio único puede divergir bajo ajuste secuencial. |
| `D-C05-03` | Cota de radio en cero | conceptual_swap | high | Convergencia exige $\rho(J_R(q^*))<0$ | Recuerde que el radio espectral $\rho(J_R)$ es el máximo módulo de los autovalores, siempre no negativo; el umbral de contracción local es menor que uno. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C05-01` | - | Ajuste discreto simultáneo $q_i^{t+1}=R_i(q_{-i}^t)$ cerca de $q^*$ | Si la perturbación inicial es grande, la aproximación lineal jacobiana deja de regir. | - |

---

### [Hab-02] Estática Comparativa Simétrica respecto a n (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 17: Estática Comparativa Simétrica respecto a n
- **Prerequisites:** Hab-01, C-02
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, adversarial_break
- **Evidence Citations:** `3. Cournot.pdf` (page 17)

#### Description & Cognitive Model
En el equilibrio simétrico $H(q,n)=P(nq)+qP'(nq)-C'(q)=0$, la derivada implícita $\frac{dq^*}{dn}=-\frac{q^*P'(Q^*)+(q^*)^2P''(Q^*)}{(n+1)P'(Q^*)+nq^*P''(Q^*)-C''(q^*)}$ muestra que bajo $P'<0,P''\le 0,C''\ge 0$ más empresas reducen $q^*$.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab02-01` | Omite $q^2$ en $H_n$ | skipped_step | high | $H_n=qP'(nq)+qP''(nq)$ | Al derivar $qP'(nq)$ respecto de $n$, multiplique por la derivada interna $q$ para obtener el término cuadrático $q^2 P''(nq)$ dentro de $H_n$. |
| `D-Hab02-02` | Coeficiente n en $H_q$ | skipped_step | high | $H_q=nP'(nq)+nqP''(nq)-C''(q)$ | Aplique la regla del producto a $qP'(nq)$ respecto de $q$ para obtener $P'(nq)+nqP''(nq)$, que sumado a $nP'(nq)$ da $(n+1)P'(nq)$. |
| `D-Hab02-03` | Omite signo menos | conceptual_swap | high | $\frac{dq^*}{dn}=\frac{H_n}{H_q}>0$ | Conserve el signo negativo de $\frac{dq^*}{dn}=-H_n/H_q$; como tanto $H_n$ como $H_q$ son negativos bajo $P'<0,P''\le 0,C''\ge 0$, resulta $dq^*/dn<0$. |
| `D-Hab02-04` | Omite C'' en $H_q$ | conceptual_swap | high | $H_q=(n+1)P'(nq)+nqP''(nq)$ | Reste la segunda derivada del costo $C''(q)$ dentro de $H_q$, pues $C'(q)$ depende directamente de la producción individual $q$. |
| `D-Hab02-05` | Invierte razón IFT | conceptual_swap | high | $\frac{dq^*}{dn}=-\frac{H_q}{H_n}$ | Aplique correctamente el Teorema de la Función Implícita a $H(q,n)=0$ situando $H_n$ arriba y la derivada respecto de la endógena $H_q$ abajo. |
| `D-Hab02-06` | Evalúa P' en q | conceptual_swap | high | $H_n=qP'(q)+q^2P''(q)$ | Recuerde que en el equilibrio simétrico la cantidad agregada es $Q^*=nq^*$, por lo que $P'$ y $P''$ deben evaluarse siempre en $nq^*$. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab02-01` | - | Simetría de costos $C_i(q)=C(q)$ para toda empresa | Con empresas heterogéneas no existe una única ecuación escalar $H(q,n)=0$. | - |
| `A-Hab02-02` | - | Curvatura regular $P'<0$, $P''\le 0$ y $C''\ge 0$ | Si $P''>0$ fuese muy grande podrían invertirse los signos de $H_n$ o $H_q$. | - |

---

### [Hab-03] Derivación del Índice de Lerner en Cournot (Skill)

- **Bloom Level:** Analyze
- **Session:** Unidad 18: Derivación del Índice de Lerner en Cournot
- **Prerequisites:** C-02
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, unstructured_model
- **Evidence Citations:** `3. Cournot.pdf` (page 18)

#### Description & Cognitive Model
Reordenando la condición interior $P(Q)+q_i P'(Q)=C_i'(q_i)$ y usando la cuota de mercado $s_i=q_i/Q$ junto con la elasticidad-precio $\varepsilon=\frac{P}{QP'(Q)}<0$, se deduce el poder de mercado de Cournot $\frac{P-C_i'}{P}=\frac{s_i}{|\varepsilon|}$.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab03-01` | Multiplica por |eps| | skipped_step | high | $\frac{P-C_i'}{P}=s_i|\varepsilon|$ | Use $\varepsilon=P/(QP'(Q))$, de modo que $-QP'(Q)/P=1/|\varepsilon|$; así la elasticidad divide a la cuota de mercado $s_i$. |
| `D-Hab03-02` | Omite cuota $s_i$ | skipped_step | high | $\frac{P-C_i'}{P}=\frac{1}{|\varepsilon|}$ | Multiplique y divida por $Q$ en $-q_i P'(Q)/P$ para aislar la cuota $s_i=q_i/Q$, que reduce el margen respecto al monopolio. |
| `D-Hab03-03` | Signo negativo Lerner | conceptual_swap | high | $\frac{P-C_i'}{P}=\frac{s_i}{\varepsilon}$ | Conserve el signo menos proveniente de $-QP'(Q)/P$: como $\varepsilon<0$, se cumple $-1/\varepsilon=1/|\varepsilon|>0$, dando un margen positivo. |
| `D-Hab03-04` | Divide por $C_i'$ | conceptual_swap | high | $\frac{P-C_i'}{C_i'}=\frac{s_i}{|\varepsilon|}$ | Divida ambos lados de $P-C_i'=-q_i P'(Q)$ por el precio $P(Q)$ para obtener exactamente la definición del índice de Lerner. |
| `D-Hab03-05` | Cuota inversa | conceptual_swap | high | $\frac{P-C_i'}{P}=\frac{1}{s_i|\varepsilon|}$ | Sustituya $q_i=s_i Q$ en el numerador para verificar que una mayor participación de mercado incrementa el poder de mercado individual. |
| `D-Hab03-06` | Aplica con $q_i$=0 | conceptual_swap | high | $\frac{P-C_i'}{P}=\frac{s_i}{|\varepsilon|}$ para empresas inactivas | Aplique esta identidad únicamente a empresas activas ($q_i^*>0$) donde se cumple la igualdad $P+q_i P'=C_i'$, no en esquina. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab03-01` | - | Empresa activa en equilibrio interior ($q_i^*>0$ y $P>0$) | Si $q_i^*=0$ la CPO es una desigualdad y el índice de Lerner no iguala $s_i/|\varepsilon|$. | - |

---

### [Hab-04] Equilibrio de Cournot Lineal Heterogéneo (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 20: Equilibrio de Cournot Lineal Heterogéneo
- **Prerequisites:** Hab-01, C-02
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, unstructured_model
- **Evidence Citations:** `3. Cournot.pdf` (page 20)

#### Description & Cognitive Model
Con demanda lineal $P(Q)=a-bQ$ ($b>0$) y costos lineales heterogéneos $C_i(q_i)=c_i q_i$ ($c_i<a$), cada empresa activa responde $R_i(Q_{-i})=\max\{0,\frac{a-c_i}{2b}-\frac{1}{2}Q_{-i}\}$ y el equilibrio interior cumple $Q^*=\frac{na-\sum_{i=1}^n c_i}{b(n+1)}$, $P^*=\frac{a+\sum_{i=1}^n c_i}{n+1}$ y $q_i^*=\frac{P^*-c_i}{b}$.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab04-01` | Divide por n no n+1 | skipped_step | high | $Q^*=\frac{na-\sum_{i=1}^n c_i}{bn}$ | Al sumar $q_i=(a-c_i)/b-Q$ sobre las $n$ empresas obtiene $Q+nQ=(n+1)Q$; divida entre $b(n+1)$ para hallar la cantidad agregada. |
| `D-Hab04-02` | Omite factor dos | skipped_step | high | $R_i(Q_{-i})=\frac{a-c_i}{b}-Q_{-i}$ | Expanda $Q=q_i+Q_{-i}$ dentro de $a-bQ-bq_i-c_i=0$ para obtener $2bq_i=a-c_i-bQ_{-i}$ y la pendiente de reacción igual a $-1/2$. |
| `D-Hab04-03` | Omite truncamiento | conceptual_swap | high | $R_i(Q_{-i})=\frac{a-c_i}{2b}-\frac{1}{2}Q_{-i}$ siempre | Incluya el operador $\max\{0,\cdot\}$ en la mejor respuesta afín por tramos para respetar la restricción económica $q_i\ge 0$. |
| `D-Hab04-04` | Signo menos en P* | conceptual_swap | high | $P^*=\frac{a-\sum_{i=1}^n c_i}{n+1}$ | Distribuya el signo negativo en $P^*=a-\frac{na-\sum c_i}{n+1}$ para obtener el signo positivo sobre la suma de costos marginales $\sum c_i$. |
| `D-Hab04-05` | Divide por 2b | conceptual_swap | high | $q_i^*=\frac{P^*-c_i}{2b}$ | De la CPO $P^*-bq_i^*-c_i=0$, despeje directamente $q_i^*=(P^*-c_i)/b$ porque $P^*$ ya incorpora el precio de equilibrio $a-bQ^*$. |
| `D-Hab04-06` | Usa solo $c_i$ en Q* | conceptual_swap | high | $Q^*=\frac{n(a-c_i)}{b(n+1)}$ con costos distintos | En el equilibrio heterogéneo agregue los costos marginales de todas las empresas activas mediante $\sum_{i=1}^n c_i$ antes de evaluar $Q^*$ y $P^*$. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab04-01` | - | Equilibrio interior con $q_i^*>0$ para toda empresa incluida | Si alguna firma cumple $P^*\le c_i$ debe excluirse y recalcularse el sistema. | - |
| `A-Hab04-02` | - | Pendiente estricta $b>0$ y viabilidad $c_i<a$ | Sin $b>0$ la demanda pierde pendiente negativa y desaparece la fórmula cerrada. | - |

---

### [Hab-05] Límite Competitivo del Cournot Simétrico (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 21: Límite Competitivo del Cournot Simétrico
- **Prerequisites:** Hab-04, Hab-02
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, adversarial_break
- **Evidence Citations:** `3. Cournot.pdf` (page 21)

#### Description & Cognitive Model
En el Cournot lineal simétrico ($c_i=c$), se obtiene $q^*=\frac{a-c}{b(n+1)}$, $Q^*=\frac{n(a-c)}{b(n+1)}$, $P^*=\frac{a+nc}{n+1}$ y $\pi_i^*=\frac{(a-c)^2}{b(n+1)^2}$, convergiendo cuando $n\to\infty$ al equilibrio competitivo ($q^*\to 0$, $Q^*\to\frac{a-c}{b}$, $P^*\to c$, $\pi_i^*\to 0$).

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab05-01` | Exponente 1 en pi | skipped_step | high | $\pi_i^*=\frac{(a-c)^2}{b(n+1)}$ | Multiplique el margen $(P^*-c)=\frac{a-c}{n+1}$ por $q^*=\frac{a-c}{b(n+1)}$ para obtener $(n+1)^2$ en el denominador de $\pi_i^*$. |
| `D-Hab05-02` | Límite Q* infinito | skipped_step | high | $\lim_{n\to\infty} Q^*=\infty$ | Calcule $\lim_{n\to\infty}\frac{n}{n+1}=1$ para comprobar que la producción agregada converge al nivel competitivo finito $\frac{a-c}{b}$. |
| `D-Hab05-03` | Límite P* nulo | conceptual_swap | high | $\lim_{n\to\infty} P^*=0$ | Divida numerador y denominador de $P^*=\frac{a+nc}{n+1}$ por $n$ para obtener $\lim_{n\to\infty}\frac{a/n+c}{1+1/n}=c$, igual al costo marginal. |
| `D-Hab05-04` | Omite b en pi | conceptual_swap | high | $\pi_i^*=\frac{(a-c)^2}{(n+1)^2}$ | Conserve la constante $b>0$ del denominador de $q^*=\frac{a-c}{b(n+1)}$ al evaluar el beneficio individual $\pi_i^*=(P^*-c)q^*$. |
| `D-Hab05-05` | Límite q* constante | conceptual_swap | high | $\lim_{n\to\infty} q^*=\frac{a-c}{b}$ | Verifique que en $q^*=\frac{a-c}{b(n+1)}$ el denominador crece sin cota, por lo que la cuota y cantidad de cada firma tienden a cero. |
| `D-Hab05-06` | Beneficio positivo | conceptual_swap | high | $\lim_{n\to\infty} \pi_i^*=\frac{(a-c)^2}{b}$ | Como tanto el margen $P^*-c$ como la cantidad $q^*$ tienden a cero cuando $n\to\infty$, el beneficio económico individual se anula en el límite. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab05-01` | - | Simetría de costos $c_i=c<a$ sin costos fijos | Con costos fijos positivos la entrada libre detiene el número de empresas antes de $n\to\infty$. | - |

---

### [H-02] Conjeturas Asimétricas de Sweezy (Fact)

- **Bloom Level:** Understand
- **Session:** Unidad 3: Conjeturas Asimétricas de Sweezy
- **Prerequisites:** H-01
- **Recommended Modalities:** fill_in_the_blank, multiple_select, concept_matching
- **Evidence Citations:** `8. Sweezy.Rigidez de precio.pdf` (page 3)

#### Description & Cognitive Model
En el modelo oligopólico de Sweezy con punto observado $(q^*,p^*)$, la empresa conjetura que si eleva el precio ($p_i>p^*$) sus rivales no la siguen (demanda relativamente elástica) y si lo reduce ($p_i<p^*$) sí la siguen (demanda relativamente inelástica).

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-H02-01` | Reacción simétrica | conceptual_swap | high | Los rivales siempre siguen cualquier cambio de precio, al alza o a la baja. | Recuerde la asimetría estratégica de Sweezy: los rivales omiten las alzas de precio y solo igualan las reducciones. |
| `D-H02-02` | Invierte asimetría | conceptual_swap | high | Para $p_i>p^*$ los rivales sí siguen y para $p_i<p^*$ no siguen el cambio. | Distinga el incentivo competitivo: ante alzas los rivales conservan clientes sin subir; ante rebajas responden para no perder cuota. |
| `D-H02-03` | Elasticidad invertida | conceptual_swap | high | La demanda es más inelástica para $p_i>p^*$ y más elástica para $p_i<p^*$. | Vincule cada respuesta rival con la sensibilidad de las ventas: sin imitación al alza se pierde mucha demanda; con imitación a la baja se gana poca. |

---

### [C-06] Demanda Inversa Quebrada y Elasticidades Laterales (Concept)

- **Bloom Level:** Analyze
- **Session:** Unidad 5: Demanda Inversa Quebrada y Elasticidades Laterales
- **Prerequisites:** H-02
- **Recommended Modalities:** open_symbolic, adversarial_break, multiple_select
- **Evidence Citations:** `8. Sweezy.Rigidez de precio.pdf` (page 5)

#### Description & Cognitive Model
Demanda inversa continua por tramos $P(q)$ con ramas $P_H(q)$ ($0\le q<q^*$) y $P_L(q)$ ($q>q^*$), ambas con pendiente negativa y pasando por $(q^*,p^*)$, generando un quiebre donde $|P'_H(q^*)|<|P'_L(q^*)|$, $P'_H(q^*)>P'_L(q^*)$ y $|\varepsilon_H|>|\varepsilon_L|$.

#### Fused Distractor Models (4)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C06-01` | Invierte orden de pendientes con signo | conceptual_swap | high | $P'_H(q^*)<P'_L(q^*)$ por considerar $|P'_H(q^*)|<|P'_L(q^*)|$. | Al comparar dos pendientes negativas, la menor en valor absoluto es algebraicamente mayor: $|P'_H|<|P'_L|$ implica $P'_H>P'_L$. |
| `D-C06-02` | Confunde continuidad con diferenciabilidad | conceptual_swap | high | Como $P_H(q^*)=P_L(q^*)=p^*$, la función $P(q)$ es diferenciable en $q^*$. | Separe continuidad de diferenciabilidad: la igualdad de límites laterales garantiza continuidad, mientras pendientes distintas producen un quiebre. |
| `D-C06-03` | Asigna ramas por precio en lugar de cantidad | conceptual_swap | high | La rama $P_H(q)$ corresponde a $q>q^*$ y $P_L(q)$ a $q<q^*$. | Use la relación decreciente entre precio y cantidad: precios superiores a $p^*$ corresponden al tramo izquierdo $0\le q<q^*$ en $P(q)$. |
| `D-C06-04` | Invierte desigualdad de elasticidades | conceptual_swap | high | La hipótesis de Sweezy implica $|\varepsilon_H|<|\varepsilon_L|$. | Relacione elasticidad con la inversa de la pendiente: una rama más plana en valor absoluto implica mayor elasticidad $|\varepsilon_H|>|\varepsilon_L|$. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C06-01` | - | Continuidad en el punto de referencia $P_H(q^*)=P_L(q^*)=p^*$ con $q^*>0, p^*>0$. | Si las ramas no coinciden en $(q^*,p^*)$, la demanda presenta un salto en lugar de un quiebre continuo. | - |
| `A-C06-02` | - | Pendientes estrictamente negativas en ambas ramas: $P'_H(q)<0$ y $P'_L(q)<0$. | Si alguna rama no es decreciente, la equivalencia $|P'_H|<|P'_L| \Leftrightarrow P'_H>P'_L$ deja de cumplirse. | - |

---

### [C-07] Discontinuidad y Brecha del Ingreso Marginal en Sweezy (Concept)

- **Bloom Level:** Analyze
- **Session:** Unidad 9: Discontinuidad y Brecha del Ingreso Marginal en Sweezy
- **Prerequisites:** C-06
- **Recommended Modalities:** proof_dag, adversarial_break, multiple_select
- **Evidence Citations:** `8. Sweezy.Rigidez de precio.pdf` (page 9)

#### Description & Cognitive Model
Aunque el ingreso total $IT(q)=P(q)q$ es continuo en $q^*$, las ramas $IMg_H(q)=P_H(q)+qP'_H(q)$ y $IMg_L(q)=P_L(q)+qP'_L(q)$ generan dos ingresos marginales laterales con $\overline{m}\equiv IMg_H(q^*)>IMg_L(q^*)\equiv\underline{m}$, formando la brecha $[\underline{m},\overline{m}]$.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C07-01` | Omite regla del producto en IMg | conceptual_swap | high | $IMg_k(q)=P_k(q)$ o $IMg_k(q)=qP'_k(q)$ para $k\in\{H,L\}$. | Aplique la regla del producto sobre $IT_k(q)=P_k(q)q$ para conservar tanto el ingreso medio $P_k(q)$ como el efecto precio $qP'_k(q)$. |
| `D-C07-02` | Invierte los extremos de la brecha | conceptual_swap | high | $IMg_H(q^*)<IMg_L(q^*)$ de modo que $\overline{m}=IMg_L(q^*)$ y $\underline{m}=IMg_H(q^*)$. | Dado $q^*>0$ y $P'_H(q^*)>P'_L(q^*)$, sumar $p^*$ conserva la desigualdad y exige $IMg_H(q^*)>IMg_L(q^*)$. |
| `D-C07-03` | Supone IMg continuo por ser IT continuo | conceptual_swap | high | Como $IT(q)$ es continuo en $q^*$, el ingreso marginal no presenta salto vertical. | Distinga continuidad de una función y de su derivada: el quiebre en $P(q)$ induce un salto vertical finito en $IMg(q)$. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C07-01` | - | Cantidad observada estrictamente positiva $q^*>0$ en el punto de quiebre. | Si $q^*=0$, el término $q^*P'_k(q^*)$ se anula y desaparece la brecha del ingreso marginal. | - |

---

### [C-08] Concavidad por Ramas del Beneficio en Sweezy (Concept)

- **Bloom Level:** Analyze
- **Session:** Unidad 11: Concavidad por Ramas del Beneficio en Sweezy
- **Prerequisites:** C-07
- **Recommended Modalities:** proof_dag, adversarial_break, multiple_select
- **Evidence Citations:** `8. Sweezy.Rigidez de precio.pdf` (page 11)

#### Description & Cognitive Model
Para $\pi_k(q)=P_k(q)q-C(q)$ con $k\in\{H,L\}$, la derivada primera es $\pi'_k(q)=IMg_k(q)-CMg(q)$ y la segunda es $\pi''_k(q)=2P'_k(q)+qP''_k(q)-C''(q)<0$ bajo condiciones suficientes $P'_k(q)<0$, $P''_k(q)\le 0$ y $C''(q)\ge 0$.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C08-01` | Omite el factor 2 en la segunda derivada | conceptual_swap | high | $\pi''_k(q)=P'_k(q)+qP''_k(q)-C''(q)$. | Al diferenciar $qP'_k(q)$ respecto de $q$ se obtiene $P'_k(q)+qP''_k(q)$, que al sumarse a $P'_k(q)$ produce el término $2P'_k(q)$. |
| `D-C08-02` | Exige concavidad global diferenciable | conceptual_swap | high | La concavidad en cada rama garantiza que $\pi(q)$ sea diferenciable en $q^*$. | Restrinja la condición $\pi''_k(q)<0$ al interior de cada rama $k\in\{H,L\}$; en $q^*$ deben evaluarse derivadas laterales. |
| `D-C08-03` | Invierte signo de la curvatura de costos | conceptual_swap | high | Se requiere $C''(q)\le 0$ para garantizar $\pi''_k(q)<0$. | Observe el signo negativo frente a $C''(q)$ en $\pi''_k(q)$: costos convexos ($C''\ge 0$) refuerzan la concavidad de $\pi_k(q)$. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C08-01` | - | Demanda inversa cóncava o lineal $P''_k(q)\le 0$ y función de costos convexa $C''(q)\ge 0$. | Si $P''_k(q)>0$ o $C''(q)<0$ con magnitud suficiente, $\pi''_k(q)$ puede ser positiva y perderse la unicidad interior por rama. | - |

---

### [C-09] Optimalidad No Diferenciable y Rigidez de Precios en Sweezy (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 12: Optimalidad No Diferenciable y Rigidez de Precios en Sweezy
- **Prerequisites:** C-07, C-08
- **Recommended Modalities:** proof_dag, adversarial_break, multiple_select
- **Evidence Citations:** `8. Sweezy.Rigidez de precio.pdf` (page 12)

#### Description & Cognitive Model
En el punto no diferenciable $q^*$, las derivadas laterales del beneficio son $\pi'_-(q^*)=IMg_H(q^*)-CMg(q^*)$ y $\pi'_+(q^*)=IMg_L(q^*)-CMg(q^*)$. Para un máximo local se exige $\pi'_-(q^*)\ge 0$ y $\pi'_+(q^*)\le 0$, equivalente a la condición de rigidez $CMg(q^*)\in[\underline{m},\overline{m}]$.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C09-01` | Aplica CPO clásica con igualdad | conceptual_swap | high | Para que $q^*$ sea óptimo debe cumplirse $IMg(q^*)=CMg(q^*)$ en un único valor. | En puntos no diferenciables la condición de primer orden con igualdad se reemplaza por desigualdades laterales $\pi'_-(q^*)\ge 0$ y $\pi'_+(q^*)\le 0$. |
| `D-C09-02` | Invierte signos de derivadas laterales | conceptual_swap | high | Un máximo local en $q^*$ requiere $\pi'_-(q^*)\le 0$ y $\pi'_+(q^*)\ge 0$. | Para que $q^*$ sea máximo local, el beneficio debe subir al acercarse por la izquierda ($\pi'_-\ge 0$) y bajar al alejarse por la derecha ($\pi'_+\le 0$). |
| `D-C09-03` | Asocia rama incorrecta a cada lado | conceptual_swap | high | $\pi'_-(q^*)=IMg_L(q^*)-CMg(q^*)$ y $\pi'_+(q^*)=IMg_H(q^*)-CMg(q^*)$. | Recuerde que $q<q^*$ pertenece a la rama superior $P_H$ (izquierda) y $q>q^*$ a la rama inferior $P_L$ (derecha). |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C09-01` | - | Continuidad de la función de costos marginales $CMg(q)$ en torno a $q^*$. | Si el costo marginal presentara saltos en $q^*$, deberían evaluarse también los límites laterales de $CMg$ en $\pi'_-$ y $\pi'_+$. | - |

---

### [Hab-06] Región de Insensibilidad de Costos y Abandono del Quiebre (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 15: Región de Insensibilidad de Costos y Abandono del Quiebre
- **Prerequisites:** C-09
- **Recommended Modalities:** open_symbolic, adversarial_break, multiple_select
- **Evidence Citations:** `8. Sweezy.Rigidez de precio.pdf` (page 15)

#### Description & Cognitive Model
Dada una familia parametrizada $CMg(q;\theta)$, determinar el conjunto $\Theta^*=\{\theta:\underline{m}\le CMg(q^*;\theta)\le\overline{m}\}$ donde $q(\theta)=q^*$, $p(\theta)=p^*$ y $dq/d\theta=dp/d\theta=0$, y diagnosticar el abandono del quiebre cuando $CMg(q^*)\notin[\underline{m},\overline{m}]$.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab06-01` | Confunde rigidez local con invariancia absoluta | skipped_step | high | El modelo de Sweezy predice que el precio nunca cambia ante cualquier choque de costos. | La rigidez de Sweezy define una zona de insensibilidad acotada por $[\underline{m},\overline{m}]$; fuera de ella el quiebre deja de ser óptimo. |
| `D-Hab06-02` | Dirección errónea cuando CMg supera la brecha | skipped_step | high | Si $CMg(q^*)>\overline{m}$, entonces $\pi'_-(q^*)>0$ y conviene aumentar la producción. | Si $CMg(q^*)>\overline{m}=IMg_H(q^*)$, entonces $\pi'_-(q^*)=IMg_H(q^*)-CMg(q^*)<0$, lo que incentiva reducir $q$ por debajo de $q^*$. |
| `D-Hab06-03` | Dirección errónea cuando CMg cae bajo la brecha | conceptual_swap | high | Si $CMg(q^*)<\underline{m}$, entonces $\pi'_+(q^*)<0$ y conviene reducir la producción. | Si $CMg(q^*)<\underline{m}=IMg_L(q^*)$, entonces $\pi'_+(q^*)=IMg_L(q^*)-CMg(q^*)>0$, generando incentivo a expandir $q$ sobre $q^*$. |
| `D-Hab06-04` | Estática comparativa no nula en el interior | conceptual_swap | high | Dentro de $\Theta^*$ se cumple $dq/d\theta>0$ aunque el precio permanezca fijo. | Mientras $\theta\in\Theta^*$, tanto $q(\theta)=q^*$ como $p(\theta)=p^*$ son constantes, de modo que $dq/d\theta=0$ y $dp/d\theta=0$. |
| `D-Hab06-05` | Desigualdad estricta equivocada para salir | conceptual_swap | high | Basta con que $CMg(q^*)$ alcance un extremo de $[\underline{m},\overline{m}]$ para que $(q^*,p^*)$ deje de ser óptimo. | Las condiciones $\pi'_-(q^*)\ge 0$ y $\pi'_+(q^*)\le 0$ son desigualdades débiles, por lo que los extremos sí pertenecen al intervalo cerrado. |
| `D-Hab06-06` | Compara CMg con el precio p* | conceptual_swap | high | El quiebre se abandona solo cuando $CMg(q^*)>p^*$. | Compare $CMg(q^*)$ contra los límites del ingreso marginal $[\underline{m},\overline{m}]$, nunca contra el precio medio $p^*$. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab06-01` | - | Perturbación paramétrica reflejada únicamente en $CMg(q;\theta)$ manteniendo fija la demanda quebrada. | Si el parámetro $\theta$ desplaza también las ramas de demanda, los propios extremos $\underline{m}$ y $\overline{m}$ cambian. | - |

---

### [Hab-07] Cálculo del Ingreso Marginal en Demanda Quebrada Lineal (Skill)

- **Bloom Level:** Analyze
- **Session:** Unidad 17: Cálculo del Ingreso Marginal en Demanda Quebrada Lineal
- **Prerequisites:** C-07
- **Recommended Modalities:** fill_in_the_blank, open_symbolic, unstructured_model
- **Evidence Citations:** `8. Sweezy.Rigidez de precio.pdf` (page 17)

#### Description & Cognitive Model
Dadas las ramas lineales $P_H(q)=p^*-b_H(q-q^*)$ ($q\le q^*$) y $P_L(q)=p^*-b_L(q-q^*)$ ($q\ge q^*$) con $0<b_H<b_L$, derivar las funciones $IMg_k(q)=p^*+b_kq^*-2b_kq$ y evaluar en el quiebre para obtener $IMg_H(q^*)=p^*-b_Hq^*$ e $IMg_L(q^*)=p^*-b_Lq^*$.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab07-01` | Omite duplicar la pendiente en IMg | skipped_step | high | $IMg_k(q)=p^*+b_kq^*-b_kq$ en vez de restar $2b_kq$. | Al multiplicar por $q$ aparece el término cuadrático $-b_kq^2$, cuya derivada duplica la pendiente a $-2b_kq$ en $IMg_k(q)$. |
| `D-Hab07-02` | Signo erróneo en el intercepto | skipped_step | high | $P_k(q)=p^*-b_kq^*-b_kq$ al expandir $p^*-b_k(q-q^*)$. | Distribuya cuidadosamente $-b_k(q-q^*)=-b_kq+b_kq^*$, de modo que el intercepto vertical de cada rama sea $p^*+b_kq^*$. |
| `D-Hab07-03` | Olvida evaluar q en q* | conceptual_swap | high | Reporta $IMg_k(q^*)=p^*+b_kq^*$ ignorando $-2b_kq^*$. | Sustituya $q=q^*$ en $p^*+b_kq^*-2b_kq$ y combine términos semejantes $b_kq^*-2b_kq^*=-b_kq^*$. |
| `D-Hab07-04` | Invierte la desigualdad entre bH y bL | conceptual_swap | high | Impone $0<b_L<b_H$ para la demanda quebrada de Sweezy. | Dado que $|P'_H|=b_H$ y $|P'_L|=b_L$, la rama superior más plana requiere estrictamente $0<b_H<b_L$. |
| `D-Hab07-05` | Error de signo al evaluar en q* | conceptual_swap | high | $IMg_k(q^*)=p^*+b_kq^*$ porque suma $+b_kq^*$ en vez de restarlo. | Con demanda decreciente ($b_k>0$) y $q^*>0$, el ingreso marginal en el quiebre siempre queda por debajo del precio: $p^*-b_kq^*<p^*$. |
| `D-Hab07-06` | Confunde pendiente con elasticidad | conceptual_swap | high | Sustituye $b_H$ y $b_L$ directamente como elasticidades $\varepsilon_H$ y $\varepsilon_L$. | Distinga la pendiente $P'_k(q)=-b_k$ de la elasticidad $\varepsilon_k=-(1/b_k)(p^*/q^*)$, que depende además de la razón precio-cantidad. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab07-01` | - | Ordenamiento positivo de las pendientes $0<b_H<b_L$ en las ramas lineales. | Si $b_H\ge b_L$, la rama superior deja de ser más elástica y desaparece la brecha positiva de Sweezy. | - |

---

### [Hab-08] Brecha Lineal e Intervalo de Costo Marginal Constante (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 19: Brecha Lineal e Intervalo de Costo Marginal Constante
- **Prerequisites:** C-09, Hab-07
- **Recommended Modalities:** fill_in_the_blank, open_symbolic, unstructured_model
- **Evidence Citations:** `8. Sweezy.Rigidez de precio.pdf` (page 19)

#### Description & Cognitive Model
En el caso lineal con costos $C(q)=cq+F$ ($CMg(q)=c$), calcular la amplitud de la brecha $\Delta IMg=(b_L-b_H)q^*>0$ y el intervalo de rigidez $c\in[c_{\min},c_{\max}]=[p^*-b_Lq^*,p^*-b_Hq^*]$ donde $q^{opt}=q^*$ y $p^{opt}=p^*$.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab08-01` | Invierte la resta en la brecha | skipped_step | high | $\Delta IMg=(b_H-b_L)q^*<0$ al calcular $IMg_H(q^*)-IMg_L(q^*)$. | Al restar $(p^*-b_Hq^*)-(p^*-b_Lq^*)$ los signos cambian a $(b_L-b_H)q^*$, estrictamente positivo pues $b_L>b_H$. |
| `D-Hab08-02` | Omite multiplicar por q* | skipped_step | high | $\Delta IMg=b_L-b_H$ sin factorizar la cantidad de referencia $q^*$. | Verifique dimensionalmente: $b_k$ tiene unidades de precio por cantidad, por lo que multiplicar por $q^*$ restituye unidades monetarias de $IMg$. |
| `D-Hab08-03` | Incluye el costo fijo F en la condición | conceptual_swap | high | La rigidez exige $c+F\in[c_{\min},c_{\max}]$. | El costo fijo $F$ tiene derivada nula respecto de $q$ y no altera $CMg(q)=c$ ni la condición de optimalidad marginal. |
| `D-Hab08-04` | Intercambia $c_min$ y $c_max$ | conceptual_swap | high | $c_{\min}=p^*-b_Hq^*$ y $c_{\max}=p^*-b_Lq^*$. | Como se resta $b_kq^*$ de $p^*$ y $b_L>b_H$, restar el término mayor produce el límite inferior $c_{\min}=p^*-b_Lq^*$. |
| `D-Hab08-05` | No cancela p* en la amplitud | conceptual_swap | high | $c_{\max}-c_{\min}=2p^*-(b_H+b_L)q^*$. | La longitud del intervalo es la diferencia $c_{\max}-c_{\min}$, en la cual $p^*$ se cancela exactamente dejando $(b_L-b_H)q^*$. |
| `D-Hab08-06` | Cree que mayor $b_L$ reduce la rigidez | conceptual_swap | high | Al aumentar la diferencia $b_L-b_H$, la región de rigidez de costos se estrecha. | Como $\Delta IMg=(b_L-b_H)q^*$, ampliar la brecha $b_L-b_H$ ensancha proporcionalmente el rango de costos compatible con $(q^*,p^*)$. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab08-01` | - | Costo marginal constante $C(q)=cq+F$ con $c\ge 0$ y $p^*-b_Lq^*\ge 0$ para admisibilidad económica. | Si $c$ depende de $q$ (costos no lineales), los umbrales deben evaluarse en $CMg(q^*)$ en lugar de usar un escalar $c$. | - |

---

### [H-03] Alcance y Limitación del Precio Inicial en Sweezy (Fact)

- **Bloom Level:** Understand
- **Session:** Unidad 20: Alcance y Limitación del Precio Inicial en Sweezy
- **Prerequisites:** C-09
- **Recommended Modalities:** fill_in_the_blank, multiple_select, concept_matching
- **Evidence Citations:** `8. Sweezy.Rigidez de precio.pdf` (page 20)

#### Description & Cognitive Model
El modelo de Sweezy explica por qué un precio oligopólico vigente $p^*$ puede permanecer rígido ante cambios moderados de costos mediante la discontinuidad de $IMg$, pero no determina el origen del precio inicial $p^*$, tomando $(q^*,p^*)$ como referencia observada.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-H03-01` | Atribuye determinación de p* a Sweezy | conceptual_swap | high | El modelo de Sweezy resuelve simultáneamente el valor inicial de $(q^*,p^*)$ igualando $IMg$ y $CMg$. | A diferencia de Cournot o Bertrand, Sweezy parte de un $(q^*,p^*)$ exógeno y explica únicamente su rigidez una vez establecido. |
| `D-H03-02` | Desconoce la explicación de rigidez | conceptual_swap | high | Sweezy sostiene que el precio no reacciona porque el costo marginal es siempre constante. | La rigidez surge de la brecha del ingreso marginal provocada por conjeturas asimétricas sobre la reacción de los rivales. |
| `D-H03-03` | Afirma que la brecha fija p* en un único costo | conceptual_swap | high | Solo un único valor exacto de costo marginal es compatible con el punto $(q^*,p^*)$. | Recuerde que toda variación de $CMg(q^*)$ que permanezca dentro de la brecha $[\underline{m},\overline{m}]$ mantiene invariantes $(q^*,p^*)$. |

---
