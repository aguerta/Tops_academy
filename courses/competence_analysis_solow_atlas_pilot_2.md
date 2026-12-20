# Cognitive Task Analysis (CTA): Solow Atlas Pilot 2

- **Course ID:** `solow_atlas_pilot_2`
- **Macro-Competency:** Dominio y aplicación analítica integral de Solow Atlas Pilot 2
- **Structure:** 5 total competencies (1 Facts, 2 Concepts, 2 Skills) with 21 fused distractors.

## Curriculum Overview

| ID | Name | Type | Bloom | Session | Prerequisites | Distractors |
|:---|:---|:---:|:---:|:---|:---|:---:|
| `H-01` | Hipótesis de Producción y Dinámica en Solow | Fact | Understand | Unidad 2: Hipótesis de Producción y Dinámica en Solow | - | 3 |
| `C-01` | Ecuación Fundamental y Línea de Fase de Solow | Concept | Evaluate | Unidad 3: Ecuación Fundamental y Línea de Fase de Solow | H-01 | 3 |
| `C-02` | Estado Uniforme y Progreso Tecnológico Multiplicativo | Concept | Analyze | Unidad 4: Estado Uniforme y Progreso Tecnológico Multiplicativo | C-01 | 3 |
| `Hab-01` | Linealización de Bernoulli para Solow Cobb-Douglas | Skill | Evaluate | Unidad 4: Linealización de Bernoulli para Solow Cobb-Douglas | C-01 | 6 |
| `Hab-02` | Convergencia y Equilibrio Cobb-Douglas de Solow | Skill | Evaluate | Unidad 5: Convergencia y Equilibrio Cobb-Douglas de Solow | Hab-01, C-02 | 6 |

---

## Detailed Competency Specifications

### [H-01] Hipótesis de Producción y Dinámica en Solow (Fact)

- **Bloom Level:** Understand
- **Session:** Unidad 2: Hipótesis de Producción y Dinámica en Solow
- **Prerequisites:** None
- **Recommended Modalities:** fill_in_the_blank, multiple_select, concept_matching
- **Evidence Citations:** `05_15_07_El_modelo_de_crecimiento_de_Solow.pdf` (page 2)

#### Description & Cognitive Model
El modelo de Solow usa una función de producción linealmente homogénea neta de depreciación $Q=f(K,L)=L\phi(k)$ ($k\equiv K/L$, $f_K,f_L>0$, $f_{KK},f_{LL}<0$), con inversión $\dot{K}=sQ$ y crecimiento laboral $\dot{L}/L=\lambda>0$.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-H01-01` | Proporción fija Domar | conceptual_swap | high | $Q=\rho K$ | Recuerde que Solow permite proporciones variables $Q=f(K,L)$ con ambos insumos $K,L>0$ sustituibles. |
| `D-H01-02` | Ahorro sobre capital | conceptual_swap | high | $\dot{K}=sK$ | Aplique la tasa constante de ahorro $s$ sobre el flujo de producto neto $Q$, nunca sobre el stock físico $K$. |
| `D-H01-03` | Crecimiento laboral lineal | conceptual_swap | high | $\dot{L}=\lambda$ | Exprese el crecimiento laboral como tasa proporcional $\dot{L}/L=\lambda>0$, lo que implica trayectoria exponencial. |

---

### [C-01] Ecuación Fundamental y Línea de Fase de Solow (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 3: Ecuación Fundamental y Línea de Fase de Solow
- **Prerequisites:** H-01
- **Recommended Modalities:** adversarial_break, unstructured_model, multiple_select
- **Evidence Citations:** `05_15_07_El_modelo_de_crecimiento_de_Solow.pdf` (page 3)

#### Description & Cognitive Model
Igualar $\dot{K}=sL\phi(k)$ con $\dot{K}=L\dot{k}+k\lambda L$ deduce la ecuación fundamental $\dot{k}=s\phi(k)-\lambda k$. En el plano $(k,\dot{k})$, el equilibrio $\bar{k}$ donde $s\phi(\bar{k})=\lambda\bar{k}$ es estable si la línea de fase cruza con pendiente negativa.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C01-01` | Omite término de dilución | conceptual_swap | high | $\dot{k}=s\phi(k)$ | Diferencie $K=kL$ mediante la regla del producto antes de despejar $\dot{k}$, conservando el término $-\lambda k$. |
| `D-C01-02` | Inversión de signos en fase | conceptual_swap | high | $\dot{k}=\lambda k-s\phi(k)$ | Mida $\dot{k}$ como la distancia vertical de $s\phi(k)$ sobre $\lambda k$; el cruce estable exige pendiente negativa. |
| `D-C01-03` | Todo cruce es equilibrio estable | conceptual_swap | high | $\dot{k}=0 \Rightarrow \bar{k}\text{ estable}$ | Verifique el signo de la pendiente $\frac{d\dot{k}}{dk}$ en la intersección; solo pendiente negativa asegura convergencia. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C01-01` | - | $K$ es indispensable ($\phi(0)=0$) y existe un intervalo con $s\phi(k)>\lambda k$ | Sin estos supuestos puede no existir un equilibrio positivo interior $\bar{k}>0$. | - |
| `A-C01-02` | - | La función de producción es cóncava con $\phi'(k)=f_K>0$ y $\phi''(k)=\frac{f_{KK}}{L^{-1}}<0$ | Si $\phi''(k)\ge 0$, la línea de fase puede cortar $\lambda k$ con pendiente positiva e inestabilidad. | - |

---

### [C-02] Estado Uniforme y Progreso Tecnológico Multiplicativo (Concept)

- **Bloom Level:** Analyze
- **Session:** Unidad 4: Estado Uniforme y Progreso Tecnológico Multiplicativo
- **Prerequisites:** C-01
- **Recommended Modalities:** adversarial_break, multiple_select, open_symbolic
- **Evidence Citations:** `05_15_07_El_modelo_de_crecimiento_de_Solow.pdf` (page 4)

#### Description & Cognitive Model
En el equilibrio $\bar{k}$ la relación capital-mano de obra es invariante, por lo que $K$, $L$, la inversión neta $\dot{K}$ y el producto $Q=L\phi(\bar{k})$ crecen todos automáticamente a la tasa $\lambda$ (estado uniforme). Si $Q=T(t)f(K,L)$ con $dT/dt>0$, $s\phi(k)$ se desplaza hacia arriba elevando $\bar{k}$.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C02-01` | Confunde con estado estacionario | conceptual_swap | high | $\dot{K}/K=\dot{Q}/Q=0$ en $\bar{k}$ | Distinga estado estacionario (tasa cero) de estado uniforme, donde $k$ es constante pero $K,L,\dot{K},Q$ crecen a tasa $\lambda$. |
| `D-C02-02` | Filo de navaja de Domar | conceptual_swap | high | Requiere ajuste exógeno de $s$ y $\lambda$ | En Solow el ajuste de $k$ hacia $\bar{k}$ es automático gracias a la sustituibilidad factorial y no requiere equilibrio delicado. |
| `D-C02-03` | Tecnología rota el rayo laboral | conceptual_swap | high | $dT/dt>0$ desplaza $\lambda k$ | El factor creciente $T(t)$ escala la función de producción, desplazando secularmente $s\phi(k)$ hacia arriba y elevando $\bar{k}$. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C02-01` | - | Los parámetros $s$ y $\lambda>0$ permanecen constantes en el tiempo | Si $s$ o $\lambda$ varían, la economía no converge a una única tasa común de crecimiento uniforme. | - |
| `A-C02-02` | - | Progreso tecnológico exógeno multiplicativo $Q=T(t)f(K,L)$ con $dT/dt>0$ | Sin mejora tecnológica ($T$ constante), $k$ y la productividad media $Q/L$ quedan acotados por $\bar{k}$ y $\phi(\bar{k})$. | - |

---

### [Hab-01] Linealización de Bernoulli para Solow Cobb-Douglas (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 4: Linealización de Bernoulli para Solow Cobb-Douglas
- **Prerequisites:** C-01
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, proof_dag
- **Evidence Citations:** `05_15_07_El_modelo_de_crecimiento_de_Solow.pdf` (page 4)

#### Description & Cognitive Model
Dada $Q=K^{\alpha}L^{1-\alpha}$ ($\phi(k)=k^{\alpha}$), transforme la ecuación de Bernoulli $\dot{k}+\lambda k=sk^{\alpha}$ mediante $z=k^{1-\alpha}$ en la EDO lineal $\dot{z}+(1-\alpha)\lambda z=(1-\alpha)s$ y resuelva su trayectoria explícita $k(t)^{1-\alpha}$.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab01-01` | Sustitución sin regla de la cadena | skipped_step | high | $\dot{z}=k^{-\alpha}\dot{k}$ | Aplique la regla de la cadena al diferenciar $z=k^{1-\alpha}$: debe multiplicar ambos lados de la EDO por $(1-\alpha)k^{-\alpha}$. |
| `D-Hab01-02` | Olvida multiplicar el término independiente | skipped_step | high | $\dot{z}+(1-\alpha)\lambda z=s$ | Mantenga la igualdad multiplicando el término constante $s$ del miembro derecho por el mismo factor $(1-\alpha)$. |
| `D-Hab01-03` | Exponente exponencial sin factor | conceptual_swap | high | $z(t)=\left[z(0)-\frac{s}{\lambda}\right]e^{-\lambda t}+\frac{s}{\lambda}$ | Sustituya el coeficiente completo $a=(1-\alpha)\lambda$ en el exponente $e^{-at}$ de la solución lineal general. |
| `D-Hab01-04` | Cociente particular incorrecto | conceptual_swap | high | $z(t)=\left[z(0)-\frac{(1-\alpha)s}{\lambda}\right]e^{-(1-\alpha)\lambda t}+\frac{(1-\alpha)s}{\lambda}$ | Simplifique el cociente $b/a=\frac{(1-\alpha)s}{(1-\alpha)\lambda}$ cancelando el factor positivo $(1-\alpha)$ para obtener $s/\lambda$. |
| `D-Hab01-05` | Cambio de variable con exponente errado | conceptual_swap | high | $z=k^{\alpha}$ | Para una ecuación $\dot{k}+Rk=Tk^{m}$ con $m=\alpha$, la linealización exige exactamente la sustitución $z=k^{1-\alpha}$. |
| `D-Hab01-06` | No revierte a variable original | conceptual_swap | high | $k(t)=\left[k(0)-\frac{s}{\lambda}\right]e^{-(1-\alpha)\lambda t}+\frac{s}{\lambda}$ | Reemplace tanto $z(t)$ por $k(t)^{1-\alpha}$ como el valor inicial $z(0)$ por $k(0)^{1-\alpha}$ al deshacer el cambio de variable. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab01-01` | - | Función Cobb-Douglas linealmente homogénea con $\alpha\in(0,1)$ y $\lambda>0$ | Si $\alpha=1$, la EDO ya es lineal en $k$ y la sustitución $z=k^{1-\alpha}=1$ degenera. | - |

---

### [Hab-02] Convergencia y Equilibrio Cobb-Douglas de Solow (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 5: Convergencia y Equilibrio Cobb-Douglas de Solow
- **Prerequisites:** Hab-01, C-02
- **Recommended Modalities:** open_symbolic, adversarial_break, unstructured_model
- **Evidence Citations:** `05_15_07_El_modelo_de_crecimiento_de_Solow.pdf` (page 5)

#### Description & Cognitive Model
Evalúe el límite $t\to\infty$ de $k(t)^{1-\alpha}=\left[k(0)^{1-\alpha}-\frac{s}{\lambda}\right]e^{-(1-\alpha)\lambda t}+\frac{s}{\lambda}$ para demostrar la convergencia al equilibrio único $\bar{k}=(s/\lambda)^{1/(1-\alpha)}$ y su estática comparativa respecto a $s$ y $\lambda$.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab02-01` | Exponente directo en lugar de recíproco | skipped_step | high | $\bar{k}=\left(\frac{s}{\lambda}\right)^{1-\alpha}$ | Al despejar $\bar{k}$ desde una potencia $\bar{k}^{1-\alpha}$, eleve ambos miembros al exponente recíproco $\frac{1}{1-\alpha}$. |
| `D-Hab02-02` | Invierte razón ahorro-crecimiento | skipped_step | high | $\bar{k}=\left(\frac{\lambda}{s}\right)^{\frac{1}{1-\alpha}}$ | Verifique que en equilibrio $s\bar{k}^{\alpha}=\lambda\bar{k}$ entrega $\bar{k}^{1-\alpha}=s/\lambda$: mayor ahorro eleva $\bar{k}$. |
| `D-Hab02-03` | Omite condición de estabilidad | conceptual_swap | high | Converge sin importar signo de $(1-\alpha)\lambda$ | Justifique explícitamente que $1-\alpha>0$ y $\lambda>0$ garantizan exponente negativo y extinción del transitorio. |
| `D-Hab02-04` | Asume dependencia del estado inicial | conceptual_swap | high | $\bar{k}$ depende de $k(0)$ | El término $[k(0)^{1-\alpha}-s/\lambda]e^{-(1-\alpha)\lambda t}$ se anula cuando $t\to\infty$, por lo que $\bar{k}$ es independiente de $k(0)$. |
| `D-Hab02-05` | Potencia errónea con alfa | conceptual_swap | high | $\bar{k}=\left(\frac{s}{\lambda}\right)^{\frac{1}{\alpha}}$ | Reste primero los exponentes en $\bar{k}/\bar{k}^{\alpha}=\bar{k}^{1-\alpha}=s/\lambda$ antes de aplicar la potencia recíproca. |
| `D-Hab02-06` | Relación inversa con ahorro | conceptual_swap | high | $\frac{\partial\bar{k}}{\partial s}<0$ | Diferencie $\bar{k}=(s/\lambda)^{1/(1-\alpha)}$ respecto a $s$: al ser $s,\lambda>0$ y $1-\alpha>0$, la derivada es positiva. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab02-01` | - | Condición inicial positiva $k(0)>0$ | Si $k(0)=0$ con $K$ indispensable, la economía permanece en el equilibrio trivial $k(t)=0$. | - |
| `A-Hab02-02` | - | Positividad conjunta $(1-\alpha)>0$ y $\lambda>0$ | Si $(1-\alpha)\lambda\le 0$, el factor exponencial no decae a cero y $\bar{k}$ no es atractor global. | - |

---
