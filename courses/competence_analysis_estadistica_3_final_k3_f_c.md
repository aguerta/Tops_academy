# Cognitive Task Analysis (CTA): Estadistica 3 Final K3 F C

- **Course ID:** `estadistica_3_final_k3_f_c`
- **Macro-Competency:** Dominio y aplicación analítica integral de Estadistica 3 Final K3 F C
- **Structure:** 24 total competencies (1 Facts, 11 Concepts, 12 Skills) with 109 fused distractors.

## Curriculum Overview

| ID | Name | Type | Bloom | Session | Prerequisites | Distractors |
|:---|:---|:---:|:---:|:---|:---|:---:|
| `C-01` | Definición de Proceso Estocástico y Trayectorias | Concept | Evaluate | Unidad 5: Definición de Proceso Estocástico y Trayectorias | - | 3 |
| `H-01` | Incrementos Independientes y Estacionarios | Fact | Understand | Unidad 6: Incrementos Independientes y Estacionarios | C-01 | 3 |
| `Hab-01` | Cálculo de Autocovarianza y Covarianza Cruzada | Skill | Analyze | Unidad 7: Cálculo de Autocovarianza y Covarianza Cruzada | C-01 | 6 |
| `C-02` | Modelo de Riesgo de Cramér-Lundberg | Concept | Evaluate | Unidad 9: Modelo de Riesgo de Cramér-Lundberg | C-01 | 3 |
| `C-03` | Propiedad de Markov y Homogeneidad Temporal | Concept | Evaluate | Unidad 11: Propiedad de Markov y Homogeneidad Temporal | C-01, H-01 | 3 |
| `Hab-02` | Ecuación de Chapman-Kolmogorov y Distribución al Paso n | Skill | Evaluate | Unidad 13: Ecuación de Chapman-Kolmogorov y Distribución al Paso n | C-03 | 6 |
| `C-04` | Clases de Comunicación, Irreducibilidad y Conjuntos Cerrados | Concept | Analyze | Unidad 13: Clases de Comunicación, Irreducibilidad y Conjuntos Cerrados | C-03 | 3 |
| `C-05` | Recurrencia, Transitividad y Teorema de Descomposición | Concept | Evaluate | Unidad 14: Recurrencia, Transitividad y Teorema de Descomposición | C-04 | 3 |
| `Hab-03` | Tiempo Medio de Recurrencia y Número Esperado de Visitas | Skill | Evaluate | Unidad 17: Tiempo Medio de Recurrencia y Número Esperado de Visitas | C-05 | 6 |
| `Hab-04` | Distribución Invariante, Periodicidad y Distribución Límite | Skill | Evaluate | Unidad 19: Distribución Invariante, Periodicidad y Distribución Límite | Hab-02, Hab-03 | 6 |
| `C-06` | Regularidad y Distribución Límite | Concept | Evaluate | Unidad 20: Regularidad y Distribución Límite | Hab-04 | 3 |
| `Hab-05` | Simulación por Cuantiles | Skill | Analyze | Unidad 22: Simulación por Cuantiles | C-06 | 6 |
| `Hab-06` | Estimación Máximo Verosímil | Skill | Evaluate | Unidad 24: Estimación Máximo Verosímil | C-06 | 6 |
| `Hab-07` | Sistema Bonus-Malus Actuarial | Skill | Evaluate | Unidad 26: Sistema Bonus-Malus Actuarial | C-06 | 6 |
| `C-07` | Proceso de Poisson e Interarribos | Concept | Analyze | Unidad 28: Proceso de Poisson e Interarribos | C-06 | 4 |
| `Hab-08` | Adelgazamiento y Condicional Poisson | Skill | Evaluate | Unidad 29: Adelgazamiento y Condicional Poisson | C-07 | 6 |
| `C-08` | Adelgazamiento de Poisson y Estadísticas de Orden | Concept | Evaluate | Unidad 29: Adelgazamiento de Poisson y Estadísticas de Orden | C-07 | 3 |
| `Hab-09` | Cálculo en Poisson Compuesto y Cramér-Lundberg | Skill | Evaluate | Unidad 31: Cálculo en Poisson Compuesto y Cramér-Lundberg | C-08 | 6 |
| `C-09` | Proceso de Poisson No Homogéneo e Intensidad Integrada | Concept | Analyze | Unidad 32: Proceso de Poisson No Homogéneo e Intensidad Integrada | C-08 | 3 |
| `Hab-10` | Simulación por Muestreo Aleatorio en Poisson | Skill | Evaluate | Unidad 33: Simulación por Muestreo Aleatorio en Poisson | C-09, Hab-09 | 6 |
| `C-10` | Filtraciones, Tiempos de Paro y Martingalas | Concept | Analyze | Unidad 37: Filtraciones, Tiempos de Paro y Martingalas | C-08 | 3 |
| `Hab-11` | Aplicación del Teorema de Paro Opcional | Skill | Evaluate | Unidad 38: Aplicación del Teorema de Paro Opcional | C-10 | 6 |
| `C-11` | Movimiento Browniano Estándar y Geométrico | Concept | Analyze | Unidad 39: Movimiento Browniano Estándar y Geométrico | C-10 | 3 |
| `Hab-12` | Transformación de Difusiones y Lema de Itô | Skill | Evaluate | Unidad 41: Transformación de Difusiones y Lema de Itô | C-11 | 6 |

---

## Detailed Competency Specifications

### [C-01] Definición de Proceso Estocástico y Trayectorias (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 5: Definición de Proceso Estocástico y Trayectorias
- **Prerequisites:** None
- **Recommended Modalities:** concept_matching, multiple_select, adversarial_break
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 5)

#### Description & Cognitive Model
Proceso estocástico $X=\{X_t\}_{t\in T}$ como función $X:T\times\Omega\to E$ que induce variables aleatorias $\omega\mapsto X_t(\omega)$ y trayectorias $t\mapsto X_t(\omega)$.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C01-01` | Confunde trayectoria con v.a. | conceptual_swap | high | $t \mapsto X_t(\omega)$ es una variable aleatoria | Fije $\omega\in\Omega$ para obtener una función determinista del tiempo llamada trayectoria, y fije $t\in T$ para obtener la variable aleatoria $X_t$. |
| `D-C01-02` | Espacio de estados vs parametral | conceptual_swap | high | $T$ es el espacio de estados | Distinga el espacio parametral $T$ (índice temporal discreto o continuo) del espacio de estados $E$ donde toman valores las variables aleatorias. |
| `D-C01-03` | Espacios de probabilidad distintos | conceptual_swap | high | Cada $X_t$ tiene su propio $\Omega_t$ | Verifique que todas las variables aleatorias $\{X_t\}_{t\in T}$ comparten un único espacio de probabilidad $(\Omega,\mathcal{F},P)$ para definir distribuciones conjuntas. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C01-01` | - | Existencia de un espacio de probabilidad común $(\Omega,\mathcal{F},P)$ para toda $t\in T$ | Sin un espacio común no pueden definirse distribuciones conjuntas ni trayectorias consistentes. | - |

---

### [H-01] Incrementos Independientes y Estacionarios (Fact)

- **Bloom Level:** Understand
- **Session:** Unidad 6: Incrementos Independientes y Estacionarios
- **Prerequisites:** C-01
- **Recommended Modalities:** concept_matching, multiple_select, fill_in_the_blank
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 6)

#### Description & Cognitive Model
Tipología de regularidad: variables independientes, incrementos independientes $X_{t_k}-X_{t_{k-1}}$ para $t_0<\dots<t_n$, e incrementos estacionarios $X_{t+h}-X_{s+h}\stackrel{d}{=}X_t-X_s$.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-H01-01` | Confunde variables con incrementos | conceptual_swap | high | $X_{t_k}-X_{t_{k-1}}$ indep. $\Rightarrow$ $X_{t_k}$ indep. | Distinga la independencia entre variables $X_n$ de la independencia entre diferencias consecutivas $X_{t_k}-X_{t_{k-1}}$ sobre intervalos disjuntos. |
| `D-H01-02` | Estacionariedad igual a constante | conceptual_swap | high | $X_{t+h}-X_{s+h} = X_t-X_s$ casi seguramente | Recuerde que la estacionariedad de los incrementos exige igualdad en distribución probabilística y nunca igualdad trayectoria a trayectoria. |
| `D-H01-03` | Invierte orden temporal | conceptual_swap | high | Estacionario implica incremento independiente | Verifique ambas propiedades por separado: la estacionariedad solo garantiza invarianza distribucional ante traslaciones $h>0$, no independencia. |

---

### [Hab-01] Cálculo de Autocovarianza y Covarianza Cruzada (Skill)

- **Bloom Level:** Analyze
- **Session:** Unidad 7: Cálculo de Autocovarianza y Covarianza Cruzada
- **Prerequisites:** C-01
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, adversarial_break
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 7)

#### Description & Cognitive Model
Evaluación de la función de autocovarianza $R_X(t_1,t_2)=E[(X_{t_1}-E(X_{t_1}))(X_{t_2}-E(X_{t_2}))]$ y covarianza cruzada entre dos procesos $\{X_t\}$ y $\{Y_t\}$.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab01-01` | Confunde autocorrelación con autocovarianza | skipped_step | high | $R_X(t_1,t_2) = E(X_{t_1}X_{t_2})$ | Reste las esperanzas $E(X_{t_1})$ y $E(X_{t_2})$ antes de tomar el producto esperado, salvo cuando ambos procesos tengan media nula. |
| `D-Hab01-02` | Signo erróneo al expandir | skipped_step | high | $R_X(t_1,t_2) = E(X_{t_1}X_{t_2}) + E(X_{t_1})E(X_{t_2})$ | Aplique la linealidad de la esperanza en el producto centrado para obtener $E(X_{t_1}X_{t_2})-E(X_{t_1})E(X_{t_2})$ con signo negativo. |
| `D-Hab01-03` | Evaluación en un solo tiempo | conceptual_swap | high | $R_X(t_1,t_2) = E(X_{t_1}^2) - [E(X_{t_1})]^2$ | Evalúe los dos instantes $t_1$ y $t_2$ por separado en la autocovarianza; solo cuando $t_1=t_2$ se reduce a $\text{Var}(X_{t_1})$. |
| `D-Hab01-04` | Asume simetría en cruzada | conceptual_swap | high | $E[(X_{t_1}-E(X_{t_1}))(Y_{t_2}-E(Y_{t_2}))] = R_{YX}(t_1,t_2)$ | Mantenga correspondencia entre el proceso y su índice temporal: al intercambiar $X$ e $Y$ también debe intercambiar $t_1$ y $t_2$. |
| `D-Hab01-05` | Omite producto conjunto | conceptual_swap | high | $R_X(t_1,t_2) = E(X_{t_1})E(X_{t_2})$ | Integre respecto a la distribución conjunta $F_{X_{t_1},X_{t_2}}(x_1,x_2)$ porque las variables en distintos tiempos pueden ser dependientes. |
| `D-Hab01-06` | Media fuera del cuadrado | conceptual_swap | high | $E[(X_{t_1}-E(X_{t_1}))^2]$ siempre | Distinga la función de autocovarianza bivariada $(t_1,t_2)$ de la función de varianza puntual evaluada en un único tiempo. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab01-01` | - | Existencia de segundos momentos finitos $E(X_t^2)<\infty$ para todo $t\in T$ | Sin segundos momentos finitos la autocorrelación y autocovarianza pueden no existir. | - |

---

### [C-02] Modelo de Riesgo de Cramér-Lundberg (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 9: Modelo de Riesgo de Cramér-Lundberg
- **Prerequisites:** C-01
- **Recommended Modalities:** unstructured_model, adversarial_break, multiple_select
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 9)

#### Description & Cognitive Model
Proceso de superávit $C_t=u+ct-\sum_{j=1}^{N_t}Y_j$ con capital inicial $u$, primas acumuladas $ct$ ($c>0$), reclamaciones $Y_j$ y conteo Poisson $N_t$, definiendo ruina cuando $C_t<0$.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C02-01` | Signo invertido en primas o siniestros | conceptual_swap | high | $C_t = u - ct + \sum_{j=1}^{N_t} Y_j$ | Verifique el balance de la aseguradora: las primas $ct$ incrementan el superávit y las reclamaciones $\sum_{j=1}^{N_t}Y_j$ lo disminuyen. |
| `D-C02-02` | Número fijo de reclamaciones | conceptual_swap | high | $C_t = u + ct - \sum_{j=1}^n Y_j$ | Incorpore la aleatoriedad en la frecuencia de siniestros mediante el proceso de Poisson $N_t$ como límite superior de la suma. |
| `D-C02-03` | Condición de ruina errónea | conceptual_swap | high | Hay ruina únicamente si $C_t = 0$ | Recuerde que la ruina ocurre en cuanto el superávit cae estrictamente por debajo de cero ($C_t<0$), indicando insolvencia. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C02-01` | - | Tasa de prima constante $c>0$ y proceso de Poisson $N=\{N_t\}_{t\ge 0}$ de parámetro $\lambda>0$ | Sin $c>0$ o sin conteo Poisson no aplica la dinámica clásica de Cramér-Lundberg. | - |

---

### [C-03] Propiedad de Markov y Homogeneidad Temporal (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 11: Propiedad de Markov y Homogeneidad Temporal
- **Prerequisites:** C-01, H-01
- **Recommended Modalities:** proof_dag, adversarial_break, multiple_select
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 11)

#### Description & Cognitive Model
Cadena de Markov $\{X_n\}_{n\ge 0}$ con espacio de estados $E$ numerable que cumple $P(X_{n+1}=x_{n+1}\mid X_n=x_n,\dots,X_0=x_0)=P(X_{n+1}=x_{n+1}\mid X_n=x_n)$ y matriz estocástica $P=(p_{ij})$.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C03-01` | Dependencia de toda la historia | conceptual_swap | high | $P(X_{n+1}=j\mid X_n=i,X_0=k)=P(X_{n+1}=j\mid X_0=k)$ | Aplique la propiedad de Markov conservando exclusivamente el estado presente $X_n$ y descartando los estados pasados $X_0,\dots,X_{n-1}$. |
| `D-C03-02` | Suma de columnas igual a uno | conceptual_swap | high | $\sum_{i\in E} p_{ij} = 1$ | Verifique que cada renglón $i$ representa la distribución condicional dado $X_n=i$, por lo cual la suma sobre $j\in E$ de cada renglón es $1$. |
| `D-C03-03` | Confunde Markov con homogeneidad | conceptual_swap | high | Toda cadena de Markov tiene $p_{ij}$ independiente de $n$ | Distinga la pérdida de memoria (propiedad de Markov) de la invarianza temporal $P(X_{n+1}=j\mid X_n=i)=p_{ij}$ (homogeneidad). |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C03-01` | - | Espacio de estados $E$ finito o infinito numerable y entradas $p_{ij}\ge 0$ | Si alguna entrada es negativa o una fila no suma uno, $P$ no define probabilidades de transición. | - |

---

### [Hab-02] Ecuación de Chapman-Kolmogorov y Distribución al Paso n (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 13: Ecuación de Chapman-Kolmogorov y Distribución al Paso n
- **Prerequisites:** C-03
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, unstructured_model
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 13)

#### Description & Cognitive Model
Cálculo de probabilidades de transición en $n+m$ pasos mediante $p_{ij}^{(n+m)}=\sum_{k\in E}p_{ik}^{(n)}p_{kj}^{(m)}$ y distribución marginal $P(X_n=i)=(\pi P^n)_i$ dada $\pi$.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab02-01` | Suma sobre índice equivocado | skipped_step | high | $p_{ij}^{(n+m)} = \sum_{k\in E} p_{ki}^{(n)} p_{jk}^{(m)}$ | Alinee el estado intermedio $k$ como destino del primer tramo ($i\to k$ en $n$ pasos) y origen del segundo ($k\to j$ en $m$ pasos). |
| `D-Hab02-02` | Producto directo sin sumar | skipped_step | high | $p_{ij}^{(n+m)} = p_{ij}^{(n)} p_{ij}^{(m)}$ | Recuerde que la cadena puede transitar por cualquier estado intermedio $k\in E$, por lo que debe realizar producto matricial $P^n P^m$. |
| `D-Hab02-03` | Orden invertido con distribución inicial | conceptual_swap | high | $P(X_n=i) = (P^n \pi)_i$ con $\pi$ vector renglón | Premultiplique $P^n$ por el vector renglón $\pi$ ($\pi P^n$) para sumar $\sum_{k\in E}\pi_k p_{ki}^{(n)}$ sobre los estados iniciales. |
| `D-Hab02-04` | Suma de probabilidades en lugar de producto | conceptual_swap | high | $p_{ij}^{(n+m)} = p_{ij}^{(n)} + p_{ij}^{(m)}$ | Aplique la ley de probabilidad total condicionando en $X_n=k$ y la propiedad de Markov para multiplicar probabilidades independientes. |
| `D-Hab02-05` | Potencia de entrada individual | conceptual_swap | high | $p_{ij}^{(n)} = (p_{ij})^n$ | Calcule la $n$-ésima potencia matricial $P^n$ antes de extraer la entrada $(i,j)$, considerando todas las trayectorias de longitud $n$. |
| `D-Hab02-06` | Omite distribución inicial | conceptual_swap | high | $P(X_n=i) = \sum_{k\in E} p_{ki}^{(n)}$ | Pondere cada probabilidad de transición $p_{ki}^{(n)}$ por la probabilidad inicial $\pi_k=P(X_0=k)$ para obtener $P(X_n=i)$. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab02-01` | - | Cadena de Markov homogénea en el tiempo con matriz de transición $P$ fija | Sin homogeneidad temporal $P^{(n+m)}$ no equivale a la potencia matricial $P^{n+m}$. | - |

---

### [C-04] Clases de Comunicación, Irreducibilidad y Conjuntos Cerrados (Concept)

- **Bloom Level:** Analyze
- **Session:** Unidad 13: Clases de Comunicación, Irreducibilidad y Conjuntos Cerrados
- **Prerequisites:** C-03
- **Recommended Modalities:** proof_dag, multiple_select, adversarial_break
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 13)

#### Description & Cognitive Model
Accesibilidad $i\to j$ ($p_{ij}^{(n)}>0$ para algún $n$), relación de equivalencia $i\leftrightarrow j$ que particiona $E$ en clases $C_i$, irreducibilidad y clases cerradas vs abiertas.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C04-01` | Confunde accesibilidad con comunicación | conceptual_swap | high | $i\to j \Rightarrow i\leftrightarrow j$ | Verifique ambas direcciones ($i\to j$ y $j\to i$) para afirmar comunicación $i\leftrightarrow j$, pues la accesibilidad no es simétrica. |
| `D-C04-02` | Exige transición en un paso | conceptual_swap | high | $i\to j \Leftrightarrow p_{ij} > 0$ | Considere que el estado $j$ es accesible desde $i$ si existe cualquier número de pasos $n\in\mathbb{N}$ tal que $p_{ij}^{(n)}>0$. |
| `D-C04-03` | Confunde clase cerrada con irreducible | conceptual_swap | high | Toda clase cerrada hace irreducible la cadena | Distinga una clase cerrada propia $C\subsetneq E$ de una cadena irreducible, donde todo $E$ forma una única clase de comunicación. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C04-01` | - | Reflexividad de la comunicación $i\leftrightarrow i$ mediante $p_{ii}^{(0)}=1>0$ | Sin reflexividad la relación $i\leftrightarrow j$ no sería de equivalencia ni particionaría $E$. | - |

---

### [C-05] Recurrencia, Transitividad y Teorema de Descomposición (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 14: Recurrencia, Transitividad y Teorema de Descomposición
- **Prerequisites:** C-04
- **Recommended Modalities:** proof_dag, adversarial_break, multiple_select
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 14)

#### Description & Cognitive Model
Clasificación mediante $f_i=\sum_{n=1}^\infty f_{ii}^{(n)}$ ($f_i=1$ recurrente, $f_i<1$ transitorio), criterio $\sum_n p_{ii}^{(n)}=\infty$, partición $E=T\cup C_1\cup C_2\cup\dots$ y tiempos de paro.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C05-01` | Confunde recurrencia con absorción | conceptual_swap | high | Recurrente $\Leftrightarrow p_{ii}=1$ | Distinga un estado absorbente ($f_{ii}^{(1)}=p_{ii}=1$) de un estado recurrente general, cuyo eventual regreso ocurre con probabilidad $f_i=1$. |
| `D-C05-02` | Invierte criterio de la serie | conceptual_swap | high | $i$ es recurrente $\Leftrightarrow \sum_{n=1}^{\infty} p_{ii}^{(n)} < \infty$ | Recuerde que un estado recurrente se visita infinitas veces con probabilidad $1$, por lo que la suma de $p_{ii}^{(n)}$ diverge a infinito. |
| `D-C05-03` | Clase abierta recurrente en E finito | conceptual_swap | high | Una clase abierta en $E$ finito puede ser recurrente | Aplique el criterio de estados finitos: si la cadena puede escapar de una clase hacia otro estado sin retorno, la clase es abierta y transitoria. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C05-01` | - | La recurrencia y transitividad son propiedades de clase de comunicación | Si no fueran propiedades de clase, no existiría la descomposición única en clases cerradas recurrentes. | - |

---

### [Hab-03] Tiempo Medio de Recurrencia y Número Esperado de Visitas (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 17: Tiempo Medio de Recurrencia y Número Esperado de Visitas
- **Prerequisites:** C-05
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, adversarial_break
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 17)

#### Description & Cognitive Model
Clasificación en recurrencia positiva ($\mu_i=\sum_{n=1}^\infty n f_{ii}^{(n)}<\infty$) vs nula ($\mu_i=\infty$), cálculo de $E[V_{ij}]=\frac{f_{ij}}{1-f_{jj}}$ para $0\le f_{jj}<1$ y teorema ergódico $\lim_{n\to\infty}\frac{V_{ij}(n)}{n}=\frac{1}{\mu_j}$.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab03-01` | Usa $p_ii$ en lugar de $f_ii$ | skipped_step | high | $\mu_i = \sum_{n=1}^{\infty} n p_{ii}^{(n)}$ | Utilice exclusivamente la distribución del primer regreso $f_{ii}^{(n)}$ en la esperanza $\mu_i$, pues $p_{ii}^{(n)}$ incluye regresos múltiples. |
| `D-Hab03-02` | Recurrente nulo en espacio finito | skipped_step | high | Una cadena finita irreducible puede tener estados recurrentes nulos | Aplique la proposición de cadenas finitas irreducibles: todo estado es necesariamente recurrente positivo con tiempo medio $\mu_i<\infty$. |
| `D-Hab03-03` | Fórmula errónea para E[$V_ij$] | conceptual_swap | high | $E[V_{ij}] = \frac{1}{1-f_{ij}}$ | Distinga la probabilidad de primera llegada $f_{ij}$ en el numerador de la probabilidad de regreso al mismo estado $f_{jj}$ en el denominador $1-f_{jj}$. |
| `D-Hab03-04` | Límite ergódico sin invertir | conceptual_swap | high | $\lim_{n\to\infty} \frac{V_{ij}(n)}{n} = \mu_j$ | Invierta el tiempo medio de recurrencia $\mu_j$ al calcular la proporción asintótica de visitas por unidad de tiempo. |
| `D-Hab03-05` | Probabilidad infinita de visitas transitorias | conceptual_swap | high | $P(V_{ij}=\infty) = f_{ij}$ cuando $j$ es transitorio | Verifique que para un estado $j$ transitorio el número de visitas es finito casi seguramente, por lo que $P(V_{ij}=\infty)=0$. |
| `D-Hab03-06` | Confunde $f_i$ < 1 con $mu_i$ = infinito | conceptual_swap | high | Si $\mu_i = \infty$ entonces el estado $i$ es transitorio | Verifique primero si $f_i=1$; un estado recurrente nulo regresa con probabilidad $1$ aunque su tiempo esperado de regreso $\mu_i$ sea infinito. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab03-01` | - | Para el teorema ergódico se requiere que la cadena de Markov sea irreducible | Sin irreducibilidad la frecuencia límite de visitas depende del estado inicial o de la clase alcanzada. | - |

---

### [Hab-04] Distribución Invariante, Periodicidad y Distribución Límite (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 19: Distribución Invariante, Periodicidad y Distribución Límite
- **Prerequisites:** Hab-02, Hab-03
- **Recommended Modalities:** open_symbolic, unstructured_model, adversarial_break
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 19)

#### Description & Cognitive Model
Cálculo de distribución invariante $\nu P=\nu$ ($\sum_{i\in E}\nu_i p_{ij}=\nu_j$, $\sum_{i\in E}\nu_i=1$, $\nu_i\ge 0$), relación $\nu_i=1/\mu_i$, periodo $d(i)=\text{MCD}\{n\in\mathbb{N}:p_{ii}^{(n)}>0\}$ y convergencia $\lim_{n\to\infty}p_{ij}^{(n)}=\nu_j$.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab04-01` | Multiplica por derecha en vez de izquierda | skipped_step | high | $P\nu = \nu$ con $\nu$ vector columna | Plantee $\nu P=\nu$, es decir $\sum_{i\in E}\nu_i p_{ij}=\nu_j$, ponderando cada fila $i$ de $P$ por la probabilidad estacionaria $\nu_i$. |
| `D-Hab04-02` | Omite restricción de normalización | skipped_step | high | Resuelve $\nu P=\nu$ sin imponer $\sum_{i\in E}\nu_i=1$ | Añada la ecuación de normalización $\sum_{i\in E}\nu_i=1$ y no negatividad $\nu_i\ge 0$ para determinar una distribución de probabilidad válida. |
| `D-Hab04-03` | Ignora aperiodicidad en distribución límite | conceptual_swap | high | Irreducible y recurrente positiva $\Rightarrow \lim_{n\to\infty}p_{ij}^{(n)}=\nu_j$ | Compruebe la aperiodicidad ($d(i)=1$) además de irreducibilidad y recurrencia positiva; en cadenas periódicas $p_{ij}^{(n)}$ oscila sin límite. |
| `D-Hab04-04` | Confunde periodo con primer retorno | conceptual_swap | high | $d(i) = \min\{n\in\mathbb{N} : p_{ii}^{(n)}>0\}$ | Calcule el máximo común divisor ($\text{MCD}$) de todos los $n\ge 1$ con $p_{ii}^{(n)}>0$, no únicamente el menor tiempo de retorno. |
| `D-Hab04-05` | Masa positiva en transitorios | conceptual_swap | high | $\nu_i > 0$ para estados transitorios o recurrentes nulos | Anule $\nu_i=0$ para todo estado transitorio o recurrente nulo en cualquier distribución estacionaria de la cadena. |
| `D-Hab04-06` | Confunde regularidad con irreducibilidad | conceptual_swap | high | Toda cadena finita irreducible es regular | Verifique que la cadena finita e irreducible sea también aperiódica para que exista una potencia $P^m$ con todas las entradas positivas. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab04-01` | - | Para la existencia de $\lim_{n\to\infty}p_{ij}^{(n)}=\nu_j$ se requiere irreducibilidad, aperiodicidad y recurrencia positiva | Si falla la aperiodicidad o la recurrencia positiva, las potencias $P^n$ no convergen a una distribución límite única. | - |

---

### [C-06] Regularidad y Distribución Límite (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 20: Regularidad y Distribución Límite
- **Prerequisites:** Hab-04
- **Recommended Modalities:** proof_dag, adversarial_break, multiple_select
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 20)

#### Description & Cognitive Model
Caracterización de cadenas de Markov regulares (finitas, irreducibles y aperiódicas) y convergencia de $P^n \to W$ hacia la única distribución invariante $\nu$

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C06-01` | Periodicidad ignorada | conceptual_swap | high | Toda cadena finita e irreducible converge a $W$ | Verifique aperiodicidad además de irreducibilidad y finitud, pues ciclos de periodo mayor a uno impiden la convergencia puntual. |
| `D-C06-02` | Dependencia inicial | conceptual_swap | high | La distribución límite depende de $\pi_0$ | Recuerde que en cadenas regulares todas las filas de $W$ son idénticas a $\nu$, eliminando la memoria de la distribución inicial. |
| `D-C06-03` | Regularidad sin positividad | conceptual_swap | high | Existe $n$ con $P^n$ teniendo ceros y es regular | Exija que exista alguna potencia de la matriz de transición con todas sus entradas estrictamente positivas para garantizar regularidad. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C06-01` | - | Espacio de estados $E$ finito con cadena irreducible y $d(i)=1$ | Sin aperiodicidad o irreducibilidad, las potencias $P^n$ oscilan o dependen del estado inicial. | - |

---

### [Hab-05] Simulación por Cuantiles (Skill)

- **Bloom Level:** Analyze
- **Session:** Unidad 22: Simulación por Cuantiles
- **Prerequisites:** C-06
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, unstructured_model
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 22)

#### Description & Cognitive Model
Construcción iterativa de trayectorias markovianas mediante $X_0 = \phi_0(U_1)$ y $X_{n+1} = \phi_{X_n}(U_{n+1})$ usando variables uniformes independientes

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab05-01` | Misma uniforme | skipped_step | high | Usa $U_1$ en todos los pasos $X_{n+1}=\phi_{X_n}(U_1)$ | Asigne una variable uniforme independiente nueva en cada iteración para preservar la independencia condicional de la propiedad de Markov. |
| `D-Hab05-02` | Cuantil fijo inicial | skipped_step | high | Usa $\phi_0(U_{n+1})$ para todo $n \ge 0$ | Seleccione la función de cuantiles asociada al renglón del estado actual $X_n$ en lugar de usar la distribución inicial. |
| `D-Hab05-03` | Omite distribución inicial | conceptual_swap | high | Fija $X_0$ determinista sin usar $\phi_0(U_1)$ | Muestree el estado inicial $X_0$ aplicando la función de cuantiles $\phi_0$ de la distribución inicial $\pi$ sobre $U_1$. |
| `D-Hab05-04` | Condiciona en historial | conceptual_swap | high | Usa $\phi_{X_0,\dots,X_n}(U_{n+1})$ dependiente del pasado | Utilice únicamente el último estado $X_n$ para determinar el renglón de $P$, cumpliendo la propiedad de homogeneidad y Markov. |
| `D-Hab05-05` | Uniformes correlacionadas | conceptual_swap | high | Toma $U_{n+1}=1-U_n$ en la simulación | Garantice que la sucesión $\{U_k\}$ sea independiente e idénticamente distribuida en $(0,1)$ para que las transiciones sean válidas. |
| `D-Hab05-06` | Horizonte incorrecto | conceptual_swap | high | Detiene el algoritmo en $n=m-1$ sin generar $X_m$ | Verifique la condición de paro en $n=m$ después de generar $X_n$ para obtener la trayectoria completa hasta el horizonte. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab05-01` | - | Sucesión $\{U_n\}_{n\in\mathbb{N}}$ i.i.d. $\mathrm{Uniforme}(0,1)$ | Si las variables uniformes están correlacionadas, el proceso simulado pierde la propiedad de Markov. | - |

---

### [Hab-06] Estimación Máximo Verosímil (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 24: Estimación Máximo Verosímil
- **Prerequisites:** C-06
- **Recommended Modalities:** open_symbolic, unstructured_model, adversarial_break
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 24)

#### Description & Cognitive Model
Obtención de los estimadores $\hat{p}_{ij} = n_{ij}/n_i$ de la matriz de transición mediante log-verosimilitud y multiplicadores de Lagrange

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab06-01` | Normaliza por total | skipped_step | high | $\hat{p}_{ij} = \frac{n_{ij}}{\sum_{k,l} n_{kl}}$ | Normalice cada conteo $n_{ij}$ por el total de salidas $n_i$ desde el estado origen $i$, pues cada renglón suma uno. |
| `D-Hab06-02` | Normaliza por columna | skipped_step | high | $\hat{p}_{ij} = \frac{n_{ij}}{\sum_k n_{kj}}$ | Aplique la restricción estocástica por renglones $\sum_j p_{ij}=1$, sumando las transiciones que parten del estado $i$. |
| `D-Hab06-03` | Omite multiplicadores | conceptual_swap | high | Maximiza $\ell_n(P)$ sin $\lambda_i(1-\sum_j p_{ij})$ | Incorpore un multiplicador de Lagrange $\lambda_i$ por cada renglón para asegurar que las probabilidades estimadas sumen la unidad. |
| `D-Hab06-04` | Invierte cociente | conceptual_swap | high | $\hat{p}_{ij} = \frac{n_i}{n_{ij}}$ | Despeje $p_{ij}=n_{ij}/\lambda_i$ de la derivada nula y sustituya $\lambda_i=n_i$ para obtener frecuencias relativas menores o iguales a uno. |
| `D-Hab06-05` | Ignora regularidad | conceptual_swap | high | Estima $P$ sobre cadena reducible o periódica sin cautela | Verifique que la cadena sea finita, irreducible y aperiódica para asegurar que todos los estados sean visitados al hacer inferencia. |
| `D-Hab06-06` | Producto en log | conceptual_swap | high | Escribe $\ell_n(P) = \pi(x_0)\sum n_{ij}\log p_{ij}$ | Aplique el logaritmo a toda la función de verosimilitud para convertir el producto completo en una suma de logaritmos. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab06-01` | - | Cadena irreducible, finita y aperiódica con $n_i = \sum_{j\in E} n_{ij} > 0$ | Si un estado no tiene salidas observadas ($n_i=0$), el estimador $\hat{p}_{ij}=n_{ij}/n_i$ queda indeterminado. | - |

---

### [Hab-07] Sistema Bonus-Malus Actuarial (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 26: Sistema Bonus-Malus Actuarial
- **Prerequisites:** C-06
- **Recommended Modalities:** unstructured_model, open_symbolic, fill_in_the_blank
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 26)

#### Description & Cognitive Model
Modelado de primas de automóviles mediante cadena Bonus-Malus de seis clases con matriz de transición, distribución invariante $\nu$ y prima promedio $\sum \nu_i g(i)$

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab07-01` | Siniestro baja un nivel | skipped_step | high | Al tener siniestro pasa de $i$ a $\min\{6, i+1\}$ | Aplique la regla de transición del modelo donde cualquier siniestro penaliza enviando directamente a la clase máxima de malus. |
| `D-Hab07-02` | Invierte orden de nu | skipped_step | high | $\nu = (1-p, p(1-p), \dots, p^5)$ | Verifique la ecuación $\nu P = \nu$: la mayor masa estacionaria se concentra en la clase de bonificación máxima cuando $p$ es alto. |
| `D-Hab07-03` | Olvida exponente final | conceptual_swap | high | $\nu_1 = p^4(1-p)$ en lugar de $p^5$ | Compruebe que las componentes de $\nu$ sumen uno; la entrada correspondiente al estado de máximo bonus no lleva el factor $(1-p)$. |
| `D-Hab07-04` | Promedio uniforme | conceptual_swap | high | Calcula la prima promedio como $\frac{1}{6}\sum_{i=1}^6 g(i)$ | Pondere cada tarifa $g(i)$ por la proporción límite de tiempo $\nu_i$ que el asegurado permanece en cada categoría. |
| `D-Hab07-05` | Suma sin normalizar | conceptual_swap | high | Usa $\sum_{i=1}^n g(X_i)$ como prima promedio por periodo | Divida el monto acumulado entre $n$ periodos para que la frecuencia relativa $V_i^{(n)}/n$ converja a $\nu_i$ con probabilidad uno. |
| `D-Hab07-06` | Confunde p con siniestro | conceptual_swap | high | Coloca $1-p$ en la diagonal inferior y $p$ en última columna | Recuerde que $p$ denota la probabilidad de no tener siniestros (mejorar clase) y $1-p$ la de tener al menos uno (pasar a malus). |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab07-01` | - | Probabilidad de no siniestro $p\in(0,1)$ constante y función de prima $g>0$ no decreciente | Si $p\in\{0,1\}$, la cadena pierde irreducibilidad y se absorbe en un solo extremo. | - |

---

### [C-07] Proceso de Poisson e Interarribos (Concept)

- **Bloom Level:** Analyze
- **Session:** Unidad 28: Proceso de Poisson e Interarribos
- **Prerequisites:** C-06
- **Recommended Modalities:** proof_dag, adversarial_break, multiple_select
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 28)

#### Description & Cognitive Model
Definiciones equivalentes del proceso de Poisson $\{N_t\}_{t\ge 0}$ con intensidad $\lambda>0$, tiempos de interarribo $T_n \stackrel{\mathrm{i.i.d.}}{\sim} \mathrm{Exp}(\lambda)$ y ocurrencia $S_n \sim \mathrm{Gamma}(n,\lambda)$

#### Fused Distractor Models (4)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C07-01` | Media temporal invertida | conceptual_swap | high | $N_t \sim \mathrm{Poisson}(\lambda / t)$ | Multiplique la tasa de intensidad $\lambda$ por la duración $t$ del intervalo, pues el número esperado de eventos crece linealmente con $t$. |
| `D-C07-02` | Interarribos dependientes | conceptual_swap | high | Los tiempos $T_n$ están correlacionados entre sí | Relacione los incrementos independientes y estacionarios del conteo con la independencia e idéntica distribución exponencial de $T_n$. |
| `D-C07-03` | Confunde Tn con Sn | conceptual_swap | high | $T_n \sim \mathrm{Gamma}(n,\lambda)$ y $S_n \sim \mathrm{Exp}(\lambda)$ | Distinga el tiempo entre dos eventos consecutivos $T_n$ (exponencial) del tiempo acumulado hasta el $n$-ésimo evento $S_n$ (Gamma). |
| `D-C07-04` | Omite N0 cero | conceptual_swap | high | Un proceso de Poisson puede iniciar con $N_0 > 0$ | Verifique la condición inicial $N_0=0$ en ambas definiciones del proceso de conteo antes de aplicar la distribución Poisson. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C07-01` | - | $N_0=0$ con incrementos independientes, estacionarios e intensidad constante $\lambda>0$ | Si la intensidad varía en el tiempo o hay saltos múltiples simultáneos, no es un proceso de Poisson homogéneo. | - |

---

### [Hab-08] Adelgazamiento y Condicional Poisson (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 29: Adelgazamiento y Condicional Poisson
- **Prerequisites:** C-07
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, adversarial_break
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 29)

#### Description & Cognitive Model
Descomposición de un proceso de Poisson en $k$ procesos independientes $N_t^i \sim \mathrm{Poisson}(p_i\lambda t)$ y cálculo de la distribución condicional uniforme $P(T_1 \le s \mid N_t = 1) = s/t$

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab08-01` | Subprocesos dependientes | skipped_step | high | $N_t^1$ y $N_t^2$ son dependientes porque $N_t^1+N_t^2=N_t$ | Aplique la propiedad de adelgazamiento: al clasificar eventos de un proceso de Poisson independientemente, los conteos resultantes son independientes. |
| `D-Hab08-02` | Tasa sin ponderar | skipped_step | high | Cada subproceso tiene parámetro $\lambda$ sin factor $p_i$ | Escale la intensidad global $\lambda$ por la probabilidad de clasificación $p_i$ correspondiente a cada tipo de evento. |
| `D-Hab08-03` | Condicional exponencial | conceptual_swap | high | $P(T_1 \le s \mid N_t = 1) = 1 - e^{-\lambda s}$ | Evalúe el cociente $P(N_s=1, N_{t-s}=0)/P(N_t=1)$ para ver que los factores exponenciales se cancelan dando distribución uniforme. |
| `D-Hab08-04` | Cociente invertido | conceptual_swap | high | $P(T_1 \le s \mid N_t = 1) = \frac{t}{s}$ | Verifique que para $s \le t$ la probabilidad debe estar acotada entre cero y uno, correspondiendo a la razón $s/t$. |
| `D-Hab08-05` | Probabilidades no suman 1 | conceptual_swap | high | Usa $p_i$ sin exigir $\sum_{i=1}^k p_i = 1$ | Compruebe que las probabilidades de las categorías formen una partición completa de los eventos con suma igual a la unidad. |
| `D-Hab08-06` | Suma en vez de producto | conceptual_swap | high | Calcula $P(N_s=1, N_{t-s}=0)$ sumando ambas probabilidades | Utilice la propiedad de incrementos independientes en intervalos disjuntos $(0,s]$ y $(s,t]$ para factorizar como producto. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab08-01` | - | Clasificación independiente por evento con $p_i\in(0,1)$ y $\sum_{i=1}^k p_i = 1$ | Si la clasificación depende del historial de llegadas, los subprocesos pierden la independencia y el carácter Poisson. | - |

---

### [C-08] Adelgazamiento de Poisson y Estadísticas de Orden (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 29: Adelgazamiento de Poisson y Estadísticas de Orden
- **Prerequisites:** C-07
- **Recommended Modalities:** multiple_select, adversarial_break, unstructured_model
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 29)

#### Description & Cognitive Model
Descomposición de un proceso de Poisson en subprocesos independientes $N_t^i$ con tasa $p_i\lambda$ y distribución uniforme ordenada de tiempos de ocurrencia dado $N_t=n$.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C08-01` | Subprocesos dependientes | conceptual_swap | high | $\text{Cov}(N_t^1, N_t^2) < 0$ | Verifique que la clasificación aleatoria independiente de eventos en un proceso de Poisson produce subprocesos independientes. |
| `D-C08-02` | Tasa sin ponderar | conceptual_swap | high | $N_t^i \sim \text{Poisson}(\lambda t)$ | Pondere la intensidad global $\lambda$ por la probabilidad de pertenencia $p_i$ para obtener la tasa efectiva de cada tipo. |
| `D-C08-03` | Omite factorial en orden | conceptual_swap | high | $f_{S_1,\dots,S_n|N_t}(s_1,\dots,s_n|n)=\frac{1}{t^n}$ | Incluya el factor $n!$ correspondiente a las permutaciones de las $n$ variables uniformes en $[0,t]$ al ordenar los tiempos. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C08-01` | - | Clasificación independiente con $\sum_{i=1}^k p_i = 1$ y $p_i \in (0,1)$ | Si las probabilidades cambian según conteos previos, se pierde la independencia de los subprocesos. | - |
| `A-C08-02` | - | Condicionamiento exacto al evento $N_t = n$ en $[0,t]$ | Sin fijar $N_t=n$, los tiempos de llegada conservan distribución Gamma y no son estadísticas de orden uniformes. | - |

---

### [Hab-09] Cálculo en Poisson Compuesto y Cramér-Lundberg (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 31: Cálculo en Poisson Compuesto y Cramér-Lundberg
- **Prerequisites:** C-08
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, unstructured_model
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 31)

#### Description & Cognitive Model
Evaluación de esperanza en procesos de Poisson compuestos $X_t=\sum_{i=1}^{N_t} Y_i$ y modelación del proceso de riesgo $C_t=u+ct-\sum_{j=1}^{N_t} Y_j$ con criterio de ruina.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab09-01` | Suma lineal sin tasa | skipped_step | high | $E[X_t]=E[Y]$ | Aplique la ley de esperanza total condicionando en $N_t$ para multiplicar $E[Y]$ por el conteo esperado $E[N_t]=\lambda t$. |
| `D-Hab09-02` | Error en media log-normal | skipped_step | high | $E[Y]=\exp(\mu+\sigma^2)$ | Recuerde que para $Y$ log-normal con parámetros $\mu$ y $\sigma$, la media incluye exactamente $\sigma^2/2$ en el exponente. |
| `D-Hab09-03` | Invierte signo de primas | conceptual_swap | high | $C_t=u-ct+\sum_{j=1}^{N_t} Y_j$ | Distinga ingresos por primas $ct$ que incrementan el superávit de los egresos por reclamaciones que lo reducen. |
| `D-Hab09-04` | Confunde ruina con media negativa | conceptual_swap | high | $E[C_t] < 0$ | Caracterice la ruina como el evento aleatorio donde la trayectoria del superávit $C_t$ cae estrictamente por debajo de cero. |
| `D-Hab09-05` | Asume dependencia $N_t$ y $Y_i$ | conceptual_swap | high | $E[X_t]=E[N_t Y_1]$ | Utilice la independencia entre el proceso de conteo $N_t$ y la sucesión i.i.d. $\{Y_i\}$ para factorizar la esperanza. |
| `D-Hab09-06` | Omite capital inicial | conceptual_swap | high | $C_t=ct-\sum_{j=1}^{N_t} Y_j$ | Incorpore el capital inicial $u$ como término constante base antes de acumular primas netas y reclamaciones. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab09-01` | - | Independencia entre $\{N_t\}_{t\ge 0}$ y $\{Y_i\}_{i\ge 1}$ i.i.d. con $E[|Y_1|]<\infty$ | Sin independencia o integrabilidad no se cumple la identidad de Wald $E[X_t]=\lambda t E[Y]$. | - |

---

### [C-09] Proceso de Poisson No Homogéneo e Intensidad Integrada (Concept)

- **Bloom Level:** Analyze
- **Session:** Unidad 32: Proceso de Poisson No Homogéneo e Intensidad Integrada
- **Prerequisites:** C-08
- **Recommended Modalities:** multiple_select, adversarial_break, proof_dag
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 32)

#### Description & Cognitive Model
Caracterización de procesos de conteo con tasa variable $\lambda(t)$ mediante la función de intensidad acumulada $\Lambda(t)=\int_0^t \lambda(s)\,ds$ y distribución de incrementos.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C09-01` | Usa tasa instantánea directa | conceptual_swap | high | $N_t \sim \text{Poisson}(\lambda(t)t)$ | Integre la función de intensidad $\lambda(s)$ desde $0$ hasta $t$ para obtener el parámetro $\Lambda(t)$ del conteo. |
| `D-C09-02` | Incrementos estacionarios | conceptual_swap | high | $N_{t+s}-N_t \sim \text{Poisson}(\Lambda(s))$ | Recuerde que el proceso no homogéneo pierde incrementos estacionarios; el parámetro depende del intervalo $[t, t+s]$. |
| `D-C09-03` | Incrementos dependientes | conceptual_swap | high | $\text{Cov}(N_t, N_{t+s}-N_t) > 0$ | Distinga estacionariedad de independencia: el proceso no homogéneo conserva incrementos independientes en intervalos disjuntos. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C09-01` | - | Función $\lambda(t) \ge 0$ localmente integrable en $[0,\infty)$ | Si $\lambda(t)$ no es localmente integrable, $\Lambda(t)$ diverge en tiempo finito y el conteo explota. | - |

---

### [Hab-10] Simulación por Muestreo Aleatorio en Poisson (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 33: Simulación por Muestreo Aleatorio en Poisson
- **Prerequisites:** C-09, Hab-09
- **Recommended Modalities:** unstructured_model, adversarial_break, fill_in_the_blank
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 33)

#### Description & Cognitive Model
Generación algorítmica de trayectorias de Poisson homogéneo, no homogéneo por adelgazamiento $\lambda(t)/\lambda$ y compuesto mediante tiempos exponenciales y variables uniformes.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab10-01` | Cota menor que intensidad | skipped_step | high | $\lambda < \sup_{t\le T} \lambda(t)$ | Garantice que $\lambda(t)\le \lambda$ en todo $[0,T]$ para que la razón de aceptación $\lambda(t)/\lambda$ sea una probabilidad válida. |
| `D-Hab10-02` | Invierte desigualdad de aceptación | skipped_step | high | $U \ge \frac{\lambda(t)}{\lambda}$ | Contabilice el evento candidato solo cuando $U \le \lambda(t)/\lambda$, pues esa es la probabilidad de aceptación deseada. |
| `D-Hab10-03` | Rechaza sin avanzar reloj | conceptual_swap | high | $t = t$ si $U > \frac{\lambda(t)}{\lambda}$ | Avance siempre el reloj $t \leftarrow t+s$ con $s\sim\text{Exp}(\lambda)$ antes de evaluar la aceptación en el instante actualizado. |
| `D-Hab10-04` | Genera salto antes de parada | conceptual_swap | high | $\text{Generar } Y_n \text{ incluso si } t > T$ | Detenga el algoritmo inmediatamente cuando $t+s > T$ antes de incrementar el conteo o sumar un nuevo salto. |
| `D-Hab10-05` | Muestra exponencial con tasa variable | conceptual_swap | high | $s \sim \text{Exp}(\lambda(t))$ | En muestreo aleatorio genere tiempos entre arribos del proceso homogéneo dominante con tasa constante $\lambda$ y luego filtre. |
| `D-Hab10-06` | No reinicia acumulador | conceptual_swap | high | $S_0 \neq 0$ en trayectoria | Inicie siempre la simulación de trayectorias en $[0,T]$ con $t=0$ y conteo $n=0$ para respetar la condición inicial. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab10-01` | - | Existencia de cota finita $\lambda \ge \sup_{0\le t\le T}\lambda(t)$ y $U_n \sim U(0,1)$ i.i.d. | Si $\lambda(t)$ no es acotada en $[0,T]$, no existe proceso homogéneo dominante para el muestreo aleatorio. | - |

---

### [C-10] Filtraciones, Tiempos de Paro y Martingalas (Concept)

- **Bloom Level:** Analyze
- **Session:** Unidad 37: Filtraciones, Tiempos de Paro y Martingalas
- **Prerequisites:** C-08
- **Recommended Modalities:** multiple_select, proof_dag, adversarial_break
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 37)

#### Description & Cognitive Model
Definición de filtración $\{\mathcal{F}_n\}_{n\ge 1}$, adaptabilidad, tiempos de paro $\{T=n\}\in\mathcal{F}_n$, y propiedad de martingala $E[X_m|\mathcal{F}_n]=X_n$ junto con sub/supermartingalas.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C10-01` | Confunde adaptado con predecible | conceptual_swap | high | $X_n \text{ es } \mathcal{F}_{n-1}\text{-medible}$ | Distinga adaptabilidad ($\mathcal{F}_n$-medible) de predecibilidad ($\mathcal{F}_{n-1}$-medible), siendo la segunda una condición más fuerte. |
| `D-C10-02` | Tiempo de paro anticipativo | conceptual_swap | high | $\{T=n\} \text{ depende de } X_{n+1}$ | Verifique que el evento $\{T=n\}$ dependa únicamente de la historia observada $(X_0,\dots,X_n)$ hasta el tiempo $n$. |
| `D-C10-03` | Invierte desigualdad submartingala | conceptual_swap | high | $E[X_m|\mathcal{F}_n] \le X_n \Rightarrow \text{submartingala}$ | Asocie submartingala con tendencia creciente $E[X_m|\mathcal{F}_n]\ge X_n$ y supermartingala con tendencia decreciente. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C10-01` | - | Integrabilidad $E[|X_n|] < \infty$ para todo $n\ge 1$ y filtración creciente $\mathcal{F}_n \subset \mathcal{F}_{n+1}$ | Sin integrabilidad la esperanza condicional $E[X_m|\mathcal{F}_n]$ no está bien definida. | - |

---

### [Hab-11] Aplicación del Teorema de Paro Opcional (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 38: Aplicación del Teorema de Paro Opcional
- **Prerequisites:** C-10
- **Recommended Modalities:** proof_dag, adversarial_break, multiple_select
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 38)

#### Description & Cognitive Model
Verificación de hipótesis y cálculo de esperanzas $E[X_\tau]=E[X_n]$ en tiempos de paro finitos $\tau$ usando integrabilidad de $X_\tau$ y la condición de cola $\lim_{n\to\infty} E[X_n\mathbf{1}_{\{\tau>n\}}]=0$.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab11-01` | Aplica paro sin integrabilidad | skipped_step | high | $E[X_\tau]=E[X_1] \text{ para todo } \tau \text{ finito}$ | Verifique ambas hipótesis del teorema de paro opcional antes de igualar $E[X_\tau]$ con $E[X_n]$. |
| `D-Hab11-02` | Omite condición de cola | skipped_step | high | $\lim_{n\to\infty} E[X_n \mathbf{1}_{\{\tau>n\}}] \neq 0$ | Evalúe el límite cuando $n\to\infty$ de $E[X_n \mathbf{1}_{\{\tau>n\}}]$ para descartar fugas de masa en el infinito. |
| `D-Hab11-03` | Confunde tiempo finito con acotado | conceptual_swap | high | $\tau < \infty \text{ c.s.} \Rightarrow \tau \le M$ | Distinga finitud casi segura de acotación uniforme; los tiempos no acotados requieren validar la condición de cola. |
| `D-Hab11-04` | Usa tiempo anticipativo como paro | conceptual_swap | high | $\tau \text{ no adaptado a } \mathcal{F}_n$ | Confirme primero que $\tau$ es un tiempo de paro respecto a la misma filtración $\{\mathcal{F}_n\}$ de la martingala. |
| `D-Hab11-05` | Iguala esperanza en submartingala | conceptual_swap | high | $E[X_\tau]=E[X_1] \text{ si } \{X_n\} \text{ es submartingala}$ | Recuerde que la igualdad $E[X_\tau]=E[X_n]$ exige que el proceso sea martingala estricta, no solo sub o supermartingala. |
| `D-Hab11-06` | Olvida indicador en cola | conceptual_swap | high | $\lim_{n\to\infty} E[X_n] = 0$ | Restrinja la esperanza límite al evento $\{\tau>n\}$ mediante la función indicadora, pues $E[X_n]$ es constante en martingalas. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab11-01` | - | $\{X_n\}$ es martingala, $\tau$ es tiempo de paro finito, $E[|X_\tau|]<\infty$ y $\lim_{n\to\infty} E[X_n\mathbf{1}_{\{\tau>n\}}]=0$ | Si falla la condición límite (como en el paro al alcanzar ganancia positiva en caminata simétrica), $E[X_\tau]\neq E[X_1]$. | - |

---

### [C-11] Movimiento Browniano Estándar y Geométrico (Concept)

- **Bloom Level:** Analyze
- **Session:** Unidad 39: Movimiento Browniano Estándar y Geométrico
- **Prerequisites:** C-10
- **Recommended Modalities:** multiple_select, adversarial_break, open_symbolic
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 39)

#### Description & Cognitive Model
Propiedades del Movimiento Browniano Estándar $B_t$ (continuidad casi segura, incrementos normales independientes) y su transformación exponencial $G_t=G_0\exp\{(\mu-\sigma^2/2)t+\sigma B_t\}$.

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C11-01` | Varianza cuadrática en tiempo | conceptual_swap | high | $B_t-B_s \sim \mathcal{N}(0, (t-s)^2)$ | Recuerde que la varianza de $B_t-B_s$ crece linealmente como $t-s$, mientras la desviación estándar escala como $\sqrt{t-s}$. |
| `D-C11-02` | Omite corrección de Itô en MBG | conceptual_swap | high | $G_t = G_0 \exp\{\mu t + \sigma B_t\}$ | Incluya el término de corrección $-\frac{\sigma^2}{2}t$ en el exponente para que la tasa de crecimiento esperado sea $\mu$. |
| `D-C11-03` | Asume trayectorias diferenciables | conceptual_swap | high | $B_t \text{ es diferenciable c.s.}$ | Distinga continuidad de diferenciabilidad: las trayectorias brownianas son continuas c.s. pero de variación infinita y no diferenciables. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C11-01` | - | $\mathbb{P}[B_0=0]=1$, trayectorias continuas c.s., e incrementos estacionarios e independientes | Sin continuidad o independencia de incrementos el proceso no es Movimiento Browniano estándar. | - |

---

### [Hab-12] Transformación de Difusiones y Lema de Itô (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 41: Transformación de Difusiones y Lema de Itô
- **Prerequisites:** C-11
- **Recommended Modalities:** open_symbolic, proof_dag, fill_in_the_blank
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 41)

#### Description & Cognitive Model
Cálculo de la ecuación diferencial estocástica de $Y_t=f(X_t,t)$ mediante el Lema de Itô y obtención de parámetros infinitesimales $\mu_Y, \sigma_Y^2$ en procesos de difusión.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab12-01` | Omite término de segundo orden | skipped_step | high | $dY_t = \frac{\partial f}{\partial t}dt + \frac{\partial f}{\partial x}dX_t$ | Agregue el término cuadrático de Itô $\frac{1}{2}\frac{\partial^2 f}{\partial x^2}(dX_t)^2$ usando $(dW_t)^2 = dt$. |
| `D-Hab12-02` | Omite factor 1/2 en Itô | skipped_step | high | $\mu_Y = \sigma^2 g''(x) + \mu g'(x)$ | Conserve el factor $1/2$ proveniente de la expansión de Taylor de segundo orden en la deriva transformada. |
| `D-Hab12-03` | Olvida elevar g'(x) al cuadrado | conceptual_swap | high | $\sigma_Y^2(x,t) = \sigma^2(x,t) g'(x)$ | Eleve al cuadrado la derivada $g'(x)$ al pasar de la volatilidad $\sigma g'(x)$ a la varianza infinitesimal $\sigma_Y^2$. |
| `D-Hab12-04` | Confunde difusión con varianza | conceptual_swap | high | $\lim_{h\downarrow 0} \frac{1}{h}\mathbb{P}[(\Delta_h X_t)^2|X_t=x]=\sigma(x,t)$ | Defina la varianza infinitesimal como $\lim_{h\downarrow 0} \frac{1}{h}E[(\Delta_h X_t)^2|X_t=x]=\sigma^2(x,t)$. |
| `D-Hab12-05` | Descarta derivada temporal | conceptual_swap | high | $dY_t = \left(b\frac{\partial f}{\partial x}+\frac{1}{2}\sigma^2\frac{\partial^2 f}{\partial x^2}\right)dt + \sigma\frac{\partial f}{\partial x}dW_t$ | Incluya siempre la derivada parcial respecto al tiempo $\frac{\partial f}{\partial t}dt$ en la parte de deriva del Lema de Itô. |
| `D-Hab12-06` | Aplica $dW_t$ dt = dt | conceptual_swap | high | $(dX_t)^2 = b^2 dt + 2b\sigma dt dW_t + \sigma^2 dt$ | Aplique las reglas de cálculo estocástico $dt^2=0$, $dt\,dW_t=0$ y $(dW_t)^2=dt$ al expandir $(dX_t)^2$. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab12-01` | - | Función $f(x,t)$ de clase $C^{1,2}$ (o $g$ estrictamente monótona $C^2$) sobre proceso de difusión regular | Sin derivabilidad de segundo orden en $x$, la fórmula diferencial de Itô no es aplicable directamente. | - |

---
