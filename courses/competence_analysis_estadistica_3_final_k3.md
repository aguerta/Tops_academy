# Cognitive Task Analysis (CTA): Estadistica 3 Final K3

- **Course ID:** `estadistica_3_final_k3`
- **Macro-Competency:** Dominio y aplicación analítica integral de Estadistica 3 Final K3
- **Structure:** 23 total competencies (1 Facts, 12 Concepts, 10 Skills) with 99 fused distractors.

## Curriculum Overview

| ID | Name | Type | Bloom | Session | Prerequisites | Distractors |
|:---|:---|:---:|:---:|:---|:---|:---:|
| `C-01` | Proceso Estocástico y Espacio Parametral | Concept | Analyze | Unidad 5: Proceso Estocástico y Espacio Parametral | - | 3 |
| `C-02` | Momentos y Regularidad Temporal | Concept | Evaluate | Unidad 7: Momentos y Regularidad Temporal | C-01 | 3 |
| `Hab-01` | Modelado del Proceso de Cramér-Lundberg | Skill | Evaluate | Unidad 9: Modelado del Proceso de Cramér-Lundberg | C-01 | 6 |
| `C-03` | Cadenas de Markov Homogéneas y Matriz Estocástica | Concept | Evaluate | Unidad 11: Cadenas de Markov Homogéneas y Matriz Estocástica | C-02 | 3 |
| `Hab-02` | Ecuación de Chapman-Kolmogorov y Potencias de P | Skill | Evaluate | Unidad 13: Ecuación de Chapman-Kolmogorov y Potencias de P | C-03 | 6 |
| `C-04` | Clases de Comunicación e Irreducibilidad | Concept | Analyze | Unidad 13: Clases de Comunicación e Irreducibilidad | C-03 | 3 |
| `C-05` | Recurrencia, Transitoriedad y Descomposición | Concept | Evaluate | Unidad 14: Recurrencia, Transitoriedad y Descomposición | C-04 | 3 |
| `H-01` | Tiempos de Paro y Primera Entrada | Fact | Understand | Unidad 15: Tiempos de Paro y Primera Entrada | C-03 | 3 |
| `Hab-03` | Periodo, Tiempo Medio de Recurrencia y Visitas | Skill | Evaluate | Unidad 17: Periodo, Tiempo Medio de Recurrencia y Visitas | C-05 | 6 |
| `Hab-04` | Distribuciones Invariantes, Regularidad y Límite | Skill | Evaluate | Unidad 19: Distribuciones Invariantes, Regularidad y Límite | C-05, Hab-03 | 6 |
| `C-06` | Ergodicidad y Convergencia en Cadenas Regulares | Concept | Evaluate | Unidad 20: Ergodicidad y Convergencia en Cadenas Regulares | C-05, Hab-03 | 3 |
| `Hab-05` | Simulación Constructiva y Modelado de Transiciones | Skill | Evaluate | Unidad 22: Simulación Constructiva y Modelado de Transiciones | C-06 | 6 |
| `Hab-06` | Estimación Máximo Verosímil de Matriz de Transición | Skill | Evaluate | Unidad 24: Estimación Máximo Verosímil de Matriz de Transición | C-06 | 6 |
| `C-07` | Definiciones Equivalentes del Proceso de Poisson | Concept | Evaluate | Unidad 28: Definiciones Equivalentes del Proceso de Poisson | C-06 | 3 |
| `Hab-07` | Cálculo y Adelgazamiento en Procesos de Poisson | Skill | Evaluate | Unidad 29: Cálculo y Adelgazamiento en Procesos de Poisson | C-07 | 6 |
| `C-08` | Adelgazamiento del Proceso de Poisson | Concept | Evaluate | Unidad 29: Adelgazamiento del Proceso de Poisson | C-07 | 3 |
| `Hab-08` | Esperanza en Poisson Compuesto y Cramér-Lundberg | Skill | Evaluate | Unidad 30: Esperanza en Poisson Compuesto y Cramér-Lundberg | C-08 | 6 |
| `C-09` | Proceso de Poisson No Homogéneo e Intensidad Integrada | Concept | Evaluate | Unidad 32: Proceso de Poisson No Homogéneo e Intensidad Integrada | C-08 | 3 |
| `Hab-09` | Simulación por Muestreo Aleatorio en Poisson No Homogéneo | Skill | Analyze | Unidad 34: Simulación por Muestreo Aleatorio en Poisson No Homogéneo | C-09 | 6 |
| `C-10` | Filtraciones, Tiempos de Paro y Martingalas | Concept | Evaluate | Unidad 37: Filtraciones, Tiempos de Paro y Martingalas | C-08 | 3 |
| `C-11` | Teorema de Paro Opcional de Doob | Concept | Evaluate | Unidad 38: Teorema de Paro Opcional de Doob | C-10 | 3 |
| `C-12` | Movimiento Browniano Estándar y Geométrico | Concept | Analyze | Unidad 39: Movimiento Browniano Estándar y Geométrico | C-10 | 3 |
| `Hab-10` | Aplicación del Lema de Itô y Procesos de Difusión | Skill | Evaluate | Unidad 41: Aplicación del Lema de Itô y Procesos de Difusión | C-12 | 6 |

---

## Detailed Competency Specifications

### [C-01] Proceso Estocástico y Espacio Parametral (Concept)

- **Bloom Level:** Analyze
- **Session:** Unidad 5: Proceso Estocástico y Espacio Parametral
- **Prerequisites:** None
- **Recommended Modalities:** multiple_select, concept_matching, adversarial_break
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 5)

#### Description & Cognitive Model
Definición de proceso estocástico $X=\{X_t\}_{t\in T}$ sobre $(\Omega,\mathcal{F},P)$, distinción entre tiempo discreto o continuo, espacio de estados $E$ y trayectorias $t\mapsto X_t(\omega)$

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C01-01` | Confunde trayectoria con variable | conceptual_swap | high | $t\mapsto X_t(\omega)$ es una variable aleatoria | Distinga que fijando $t$ se obtiene una variable aleatoria $\omega\mapsto X_t(\omega)$, mientras que fijando $\omega$ se obtiene una trayectoria determinista $t\mapsto X_t(\omega)$. |
| `D-C01-02` | Espacios de probabilidad distintos | conceptual_swap | high | $X_t$ en $(\Omega_t,\mathcal{F}_t,P_t)$ separados | Verifique que todas las variables aleatorias $X_t$ de la colección están definidas sobre el mismo espacio de probabilidad $(\Omega,\mathcal{F},P)$ para poder relacionarlas. |
| `D-C01-03` | Confunde espacio parametral y estados | conceptual_swap | high | $T$ es el conjunto de valores de $X_t$ | Separe el espacio parametral $T$ (conjunto de índices temporales, discreto o continuo) del espacio de estados $E$ donde toman valores las variables aleatorias $X_t$. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C01-01` | - | Todas las $X_t$ comparten el mismo espacio $(\Omega,\mathcal{F},P)$ | Sin espacio común no están definidas las distribuciones conjuntas del proceso. | - |

---

### [C-02] Momentos y Regularidad Temporal (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 7: Momentos y Regularidad Temporal
- **Prerequisites:** C-01
- **Recommended Modalities:** multiple_select, adversarial_break, open_symbolic
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 7)

#### Description & Cognitive Model
Caracterización mediante esperanza $E(X_t)$, autocorrelación $E(X_{t_1}X_{t_2})$, autocovarianza $R_X(t_1,t_2)$, incrementos independientes, estacionariedad y propiedad de Markov

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C02-01` | Confunde autocorrelación y autocovarianza | conceptual_swap | high | $R_X(t_1,t_2)=E(X_{t_1}X_{t_2})$ | Reste la esperanza $E(X_t)$ a cada variable antes de tomar el producto esperado para obtener la autocovarianza; el producto sin centrar corresponde a la autocorrelación. |
| `D-C02-02` | Confunde estacionario con incrementos estacionarios | conceptual_swap | high | Estacionario $\Rightarrow$ variables independientes | Note que la estacionariedad exige invariancia de la distribución conjunta ante traslaciones temporales $h>0$, lo cual no implica independencia entre $X_t$ y $X_s$. |
| `D-C02-03` | Memoria completa en Markov | conceptual_swap | high | $P(X_{t_n}=x_n\mid X_{t_{n-1}},\dots,X_{t_0})$ depende de $X_{t_0}$ | Aplique la propiedad de Markov: dado el estado presente $X_{t_{n-1}}$, la distribución futura de $X_{t_n}$ es condicionalmente independiente de toda la historia previa. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C02-01` | - | Existencia de segundos momentos finitos $E(X_t^2)<\infty$ | Si el segundo momento diverge, la autocovarianza y autocorrelación no están definidas. | - |

---

### [Hab-01] Modelado del Proceso de Cramér-Lundberg (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 9: Modelado del Proceso de Cramér-Lundberg
- **Prerequisites:** C-01
- **Recommended Modalities:** unstructured_model, open_symbolic, fill_in_the_blank
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 9)

#### Description & Cognitive Model
Formulación del proceso de riesgo $C_t = u + ct - \sum_{j=1}^{N_t} Y_j$ en tiempo continuo para el superávit de una aseguradora y caracterización del evento de ruina $C_t < 0$

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab01-01` | Invierte signo de primas y siniestros | skipped_step | high | $C_t = u - ct + \sum_{j=1}^{N_t} Y_j$ | Verifique el balance financiero: el capital inicial $u$ aumenta con el flujo positivo de primas $ct$ y disminuye con el monto agregado de las reclamaciones $\sum_{j=1}^{N_t} Y_j$. |
| `D-Hab01-02` | Omite capital inicial u | skipped_step | high | $C_t = ct - \sum_{j=1}^{N_t} Y_j$ | Incluya la reserva o capital inicial $u$ en el superávit $C_t$, ya que representa el respaldo inicial de la aseguradora al tiempo $t=0$. |
| `D-Hab01-03` | Suma determinista en lugar de aleatoria | conceptual_swap | high | $C_t = u + ct - \sum_{j=1}^{t} Y_j$ | Sustituya el límite superior determinista por el proceso de conteo $N_t$, pues el número de reclamaciones ocurridas hasta el tiempo $t$ es aleatorio. |
| `D-Hab01-04` | Prima independiente del tiempo | conceptual_swap | high | $C_t = u + c - \sum_{j=1}^{N_t} Y_j$ | Multiplique la tasa constante de primas $c>0$ por el tiempo transcurrido $t$ para obtener el ingreso acumulado por primas en el intervalo $[0,t]$. |
| `D-Hab01-05` | Condición de ruina incorrecta | conceptual_swap | high | Ruina cuando $C_t = u$ | Recuerde que la ruina técnica ocurre cuando el superávit cae por debajo de cero ($C_t<0$), es decir, cuando los egresos superan el capital inicial más las primas. |
| `D-Hab01-06` | Producto directo $N_t$ $Y_1$ | conceptual_swap | high | $C_t = u + ct - N_t Y_1$ | Sume las variables individuales $Y_1,\dots,Y_{N_t}$ de cada reclamación en lugar de multiplicar $N_t$ por un único monto, pues cada siniestro tiene severidad aleatoria propia. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab01-01` | - | $N=\{N_t\}_{t\ge 0}$ es un proceso de Poisson de parámetro $\lambda>0$ y $c>0$ | Sin tasa positiva de primas o conteo Poisson válido se pierde el modelo clásico. | - |

---

### [C-03] Cadenas de Markov Homogéneas y Matriz Estocástica (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 11: Cadenas de Markov Homogéneas y Matriz Estocástica
- **Prerequisites:** C-02
- **Recommended Modalities:** adversarial_break, multiple_select, unstructured_model
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 11)

#### Description & Cognitive Model
Definición de cadena de Markov a tiempo discreto $\{X_n\}_{n\ge 0}$ en espacio $E$ numerable, distribución inicial $\pi$, homogeneidad $p_{ij}=P(X_{n+1}=j\mid X_n=i)$ y matriz estocástica $P$

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C03-01` | Suma por columnas igual a uno | conceptual_swap | high | $\sum_{i\in E} p_{ij}=1$ | Recuerde que la entrada $p_{ij}$ condiciona en el estado actual $i$ (renglón), por lo que la suma de las probabilidades de salida sobre todos los destinos $j$ es $\sum_{j\in E}p_{ij}=1$. |
| `D-C03-02` | Permite probabilidades negativas | conceptual_swap | high | $p_{ij}\in[-1,1]$ con renglones sumando $1$ | Exija que todas las entradas de la matriz de transición $P$ sean no negativas ($p_{ij}\ge 0$), además de sumar uno por renglón, para que definan distribuciones condicionales válidas. |
| `D-C03-03` | Confunde homogeneidad con estacionariedad | conceptual_swap | high | $P(X_{n+1}=j\mid X_n=i)=P(X_n=j)$ | Distinga que la homogeneidad temporal significa independencia de $p_{ij}=P(X_{n+1}=j\mid X_n=i)$ respecto a $n$, no que el estado futuro sea independiente del actual. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C03-01` | - | Espacio de estados $E$ a lo más numerable y tiempo discreto $n\in\mathbb{N}_0$ | En espacios no numerables o tiempo continuo la matriz $P$ no basta para describir transiciones. | - |

---

### [Hab-02] Ecuación de Chapman-Kolmogorov y Potencias de P (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 13: Ecuación de Chapman-Kolmogorov y Potencias de P
- **Prerequisites:** C-03
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, proof_dag
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 13)

#### Description & Cognitive Model
Cálculo de probabilidades de transición en $n+m$ pasos $p_{ij}^{(n+m)}=\sum_{k\in E}p_{ik}^{(n)}p_{kj}^{(m)}$ y distribución marginal al paso $n$ mediante $P[X_n=i]=\pi P_{*i}^n$

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab02-01` | Suma probabilidades sin multiplicar | skipped_step | high | $p_{ij}^{(n+m)}=\sum_{k\in E}(p_{ik}^{(n)}+p_{kj}^{(m)})$ | Multiplique $p_{ik}^{(n)}$ por $p_{kj}^{(m)}$ para cada estado intermedio $k\in E$, aplicando la propiedad de Markov al condicionamiento en el paso $n$, antes de sumar sobre $k$. |
| `D-Hab02-02` | Omite estados intermedios | skipped_step | high | $p_{ij}^{(n+m)}=p_{ii}^{(n)}p_{ij}^{(m)}$ | Sume sobre todos los posibles estados intermedios $k\in E$ que la cadena puede visitar en el instante $n$, no únicamente el estado inicial $i$. |
| `D-Hab02-03` | Invierte índices en producto matricial | conceptual_swap | high | $p_{ij}^{(n+m)}=\sum_{k\in E}p_{ki}^{(n)}p_{jk}^{(m)}$ | Respete el orden origen-destino en cada factor: primero va del estado $i$ al intermedio $k$ en $n$ pasos ($p_{ik}^{(n)}$) y luego de $k$ a $j$ en $m$ pasos ($p_{kj}^{(m)}$). |
| `D-Hab02-04` | Multiplica por renglón en lugar de columna | conceptual_swap | high | $P[X_n=i]=\pi P_{i*}^n$ | Tome el producto del vector renglón inicial $\pi$ por la $i$-ésima columna $P_{*i}^n$ de la $n$-ésima potencia de $P$ para acumular $\sum_{k}\pi_k p_{ki}^{(n)}$. |
| `D-Hab02-05` | Eleva entrada a la potencia | conceptual_swap | high | $p_{ij}^{(n)}=(p_{ij})^n$ | Calcule la entrada $(i,j)$ de la $n$-ésima potencia matricial $P^n$ en lugar de elevar la entrada individual $p_{ij}$ a la $n$, pues hay trayectorias por otros estados. |
| `D-Hab02-06` | Confunde distribución inicial con uniforme | conceptual_swap | high | $P[X_n=i]=\frac{1}{|E|}\sum_k p_{ki}^{(n)}$ | Pondere cada transición $p_{ki}^{(n)}$ por la probabilidad inicial real $\pi_k=P(X_0=k)$ en lugar de asumir equiprobabilidad inicial. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab02-01` | - | La cadena es homogénea en el tiempo con matriz de transición fija $P$ | Sin homogeneidad no aplica $P^n$ como operador de transición en $n$ pasos. | - |

---

### [C-04] Clases de Comunicación e Irreducibilidad (Concept)

- **Bloom Level:** Analyze
- **Session:** Unidad 13: Clases de Comunicación e Irreducibilidad
- **Prerequisites:** C-03
- **Recommended Modalities:** proof_dag, multiple_select, adversarial_break
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 13)

#### Description & Cognitive Model
Relación de accesibilidad $i\to j$, comunicación $i\leftrightarrow j$ como relación de equivalencia que induce partición en clases $C_i$, cadenas irreducibles y clases cerradas frente a abiertas

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C04-01` | Exige accesibilidad en un paso | conceptual_swap | high | $i\to j \iff p_{ij}>0$ | Recuerde que $j$ es accesible desde $i$ si existe algún $n\in\mathbb{N}_0$ tal que $p_{ij}^{(n)}>0$, permitiendo trayectorias de múltiples pasos. |
| `D-C04-02` | Asume simetría automática | conceptual_swap | high | $i\to j \Rightarrow j\to i$ | Verifique ambas direcciones ($i\to j$ y $j\to i$) para concluir comunicación $i\leftrightarrow j$; la accesibilidad por sí sola es transitiva pero no simétrica. |
| `D-C04-03` | Confunde clase cerrada con irreducible | conceptual_swap | high | Toda clase cerrada es toda la cadena irreducible | Distinga que una clase $C\subset E$ es cerrada si no hay transiciones hacia $E-C$, mientras que la cadena es irreducible solo cuando existe una única clase de comunicación igual a $E$. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C04-01` | - | La reflexividad $i\leftrightarrow i$ se garantiza tomando $n=0$ con $p_{ii}^{(0)}=1$ | Sin $n=0$ un estado sin retorno no se comunicaría consigo mismo. | - |

---

### [C-05] Recurrencia, Transitoriedad y Descomposición (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 14: Recurrencia, Transitoriedad y Descomposición
- **Prerequisites:** C-04
- **Recommended Modalities:** proof_dag, adversarial_break, multiple_select
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 14)

#### Description & Cognitive Model
Probabilidad de primera visita $f_{ij}^{(n)}$, retorno eventual $f_i=\sum_{n=1}^\infty f_{ii}^{(n)}$, criterio $\sum_{n=1}^\infty p_{ii}^{(n)}=\infty$, relación $p_{ij}^{(n)}=\sum_{k=1}^n f_{ij}^{(k)}p_{jj}^{(n-k)}$ y partición $E=T\cup C_1\cup C_2\cup\dots$

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C05-01` | Confunde $f_{ii}^{(n)}$ con $p_{ii}^{(n)}$ | conceptual_swap | high | $f_{ii}^{(n)}=P(X_n=i\mid X_0=i)$ | Exija en $f_{ii}^{(n)}$ que los estados intermedios $X_1,\dots,X_{n-1}$ sean distintos de $i$, diferenciándola de $p_{ii}^{(n)}$ que permite visitas previas. |
| `D-C05-02` | Invierte criterio de convergencia | conceptual_swap | high | $i$ es recurrente $\iff \sum_{n=1}^\infty p_{ii}^{(n)}<\infty$ | Recuerde que la serie $\sum_{n=1}^\infty p_{ii}^{(n)}$ representa el número esperado de visitas a $i$: diverge si y solo si el estado es recurrente, y converge si es transitorio. |
| `D-C05-03` | Clase abierta puede ser recurrente | conceptual_swap | high | Una clase abierta en $E$ finito es recurrente | Aplique el criterio de cierre: toda clase abierta permite escapar hacia otro estado con probabilidad positiva y nunca regresar, por lo que necesariamente es transitoria. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C05-01` | - | La recurrencia y la transitoriedad son propiedades de clase de comunicación | Si no fueran propiedades de clase, fallaría la partición en clases recurrentes y transitorias. | - |

---

### [H-01] Tiempos de Paro y Primera Entrada (Fact)

- **Bloom Level:** Understand
- **Session:** Unidad 15: Tiempos de Paro y Primera Entrada
- **Prerequisites:** C-03
- **Recommended Modalities:** fill_in_the_blank, multiple_select, concept_matching
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 15)

#### Description & Cognitive Model
Definición de tiempo de paro $\{T=n\}=\{(X_0,\dots,X_n)\in A_n\}$, tiempo de primera entrada $T_A=\min\{n\ge 1\mid X_n\in A\}$ y enunciado de la Propiedad Fuerte de Markov

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-H01-01` | Depende del futuro | conceptual_swap | high | $\{T=n\}$ depende de $X_{n+1}$ | Verifique que el evento $\{T=n\}$ quede completamente determinado por la trayectoria observada hasta el tiempo $n$, $(X_0,\dots,X_n)$, sin consultar valores futuros. |
| `D-H01-02` | Última visita es tiempo de paro | conceptual_swap | high | El último tiempo de visita a $A$ es tiempo de paro | Distinga que saber si la visita actual es la última requiere conocer toda la trayectoria futura, mientras que el primer tiempo de entrada $T_A$ solo depende del pasado hasta $n$. |
| `D-H01-03` | Olvida condicionar en $X_T$ | conceptual_swap | high | $\{X_{T+m}\}_{m\ge 0}$ inicia en $X_0$ | Aplique la Propiedad Fuerte de Markov condicionando en $\{T=n, X_n=j\}$: el proceso desplazado $\{X_{n+m}\}_{m\ge 0}$ es una cadena de Markov con matriz $P$ que inicia en $j$. |

---

### [Hab-03] Periodo, Tiempo Medio de Recurrencia y Visitas (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 17: Periodo, Tiempo Medio de Recurrencia y Visitas
- **Prerequisites:** C-05
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, adversarial_break
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 17)

#### Description & Cognitive Model
Cálculo del periodo $d(i)=\mathrm{MCD}\{n\in\mathbb{N}:p_{ii}^{(n)}>0\}$, clasificación en recurrencia positiva ($\mu_i<\infty$) o nula ($\mu_i=\infty$) y esperanza de visitas $E[V_{ij}]$

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab03-01` | Toma mínimo en lugar de MCD | skipped_step | high | $d(i)=\min\{n\in\mathbb{N}:p_{ii}^{(n)}>0\}$ | Calcule el máximo común divisor de todo el conjunto de tiempos de retorno posibles $\{n\in\mathbb{N}:p_{ii}^{(n)}>0\}$, no simplemente su elemento mínimo. |
| `D-Hab03-02` | Usa $p_{ii}^{(n)}$ en tiempo medio | skipped_step | high | $\mu_i=\sum_{n=1}^\infty n p_{ii}^{(n)}$ | Utilice las probabilidades de primer regreso $f_{ii}^{(n)}$ para calcular el tiempo medio de recurrencia $\mu_i=\sum_{n=1}^\infty n f_{ii}^{(n)}$, pues $p_{ii}^{(n)}$ diverge para estados recurrentes. |
| `D-Hab03-03` | Asume recurrencia nula en E finito | conceptual_swap | high | Una cadena finita irreducible tiene estados recurrentes nulos | Recuerde que en toda cadena de Markov irreducible con espacio de estados finito todos los estados son necesariamente recurrentes positivos ($\mu_i<\infty$). |
| `D-Hab03-04` | Fórmula errónea para E[$V_{ij}$] | conceptual_swap | high | $E[V_{ij}]=\frac{f_{jj}}{1-f_{ij}}$ para $0\le f_{jj}<1$ | Coloque la probabilidad de primera llegada $f_{ij}$ en el numerador y $1-f_{jj}$ en el denominador, pues las visitas posteriores a $j$ forman una serie geométrica de razón $f_{jj}$. |
| `D-Hab03-05` | Confunde aperiodicidad con $p_{ii}$>0 para todo i | conceptual_swap | high | Aperiodica $\Rightarrow p_{ii}>0$ para todo $i$ | Note que basta que $\mathrm{MCD}\{n\in\mathbb{N}:p_{ii}^{(n)}>0\}=1$ (por ejemplo retornos en $2$ y $3$ pasos) para tener periodo $1$ sin requerir $p_{ii}^{(1)}>0$. |
| `D-Hab03-06` | Periodo distinto en misma clase | conceptual_swap | high | $i\leftrightarrow j$ pueden tener $d(i)\ne d(j)$ | Aplique el teorema de propiedad de clase: todos los estados pertenecientes a una misma clase de comunicación comparten exactamente el mismo periodo. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab03-01` | - | Para definir $\mu_i$ el estado $i$ debe ser recurrente ($f_i=1$) | En un estado transitorio existe probabilidad positiva de no regresar nunca. | - |

---

### [Hab-04] Distribuciones Invariantes, Regularidad y Límite (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 19: Distribuciones Invariantes, Regularidad y Límite
- **Prerequisites:** C-05, Hab-03
- **Recommended Modalities:** open_symbolic, unstructured_model, proof_dag
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 19)

#### Description & Cognitive Model
Resolución de $\nu P=\nu$ con $\sum_{i\in E}\nu_i=1$, unicidad $\nu_i=1/\mu_i$ en cadenas irreducibles recurrentes positivas y convergencia $\lim_{n\to\infty}p_{ij}^{(n)}=\nu_j$ en cadenas regulares

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab04-01` | Resuelve sistema por columnas | skipped_step | high | $P\nu=\nu$ con $\nu$ vector columna | Plantee la ecuación de invariancia $\nu P=\nu$ multiplicando el vector renglón $\nu$ por la izquierda de $P$, es decir $\sum_{i\in E}\nu_i p_{ij}=\nu_j$ para cada $j$. |
| `D-Hab04-02` | Omite restricción de normalización | skipped_step | high | Solo resuelve $\nu(P-I)=0$ sin $\sum_{i\in E}\nu_i=1$ | Agregue la ecuación de normalización $\sum_{i\in E}\nu_i=1$ junto con $\nu_i\ge 0$ al sistema lineal homogéneo $\nu(P-I)=0$ para obtener una distribución de probabilidad. |
| `D-Hab04-03` | Asigna peso positivo a transitorios | conceptual_swap | high | $\nu_i>0$ para un estado transitorio | Asigne $\nu_i=0$ a todo estado transitorio o recurrente nulo en cualquier distribución estacionaria $\nu$, pues la cadena no permanece en ellos a largo plazo. |
| `D-Hab04-04` | Confunde regular con irreducible | conceptual_swap | high | Irreducible finita $\Rightarrow$ existe distribución límite | Verifique las tres condiciones de regularidad en cadenas finitas (irreducible, finita y aperiódica) antes de asegurar la existencia de $\lim_{n\to\infty}p_{ij}^{(n)}=\nu_j$. |
| `D-Hab04-05` | Invierte relación con $\mu_i$ | conceptual_swap | high | $\nu_i=\mu_i$ en cadena recurrente positiva | Tome el recíproco del tiempo medio de recurrencia ($\nu_i=1/\mu_i$) en una cadena irreducible recurrente positiva, garantizando $\nu_i\in(0,1]$. |
| `D-Hab04-06` | Hace depender el límite de $\pi$ | conceptual_swap | high | $\lim_{n\to\infty}P[X_n=j]$ depende de $\pi$ en cadena regular | Recuerde que en una cadena regular todas las filas de $\lim_{n\to\infty}P^n$ son iguales a la única distribución estacionaria $\nu$, independientemente de la distribución inicial $\pi$. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab04-01` | - | Para garantizar $\lim_{n\to\infty}p_{ij}^{(n)}=\nu_j$ la cadena debe ser irreducible, aperiódica y recurrente positiva | Si es periódica, $p_{ij}^{(n)}$ oscila y no converge puntualmente aunque exista $\nu$ única. | - |

---

### [C-06] Ergodicidad y Convergencia en Cadenas Regulares (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 20: Ergodicidad y Convergencia en Cadenas Regulares
- **Prerequisites:** C-05, Hab-03
- **Recommended Modalities:** unstructured_model, adversarial_break, multiple_select
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 20)

#### Description & Cognitive Model
Existencia y unicidad de la distribución límite $w$ en cadenas finitas, irreducibles y aperiódicas mediante $\lim_{n\to\infty} p_{ij}^{(n)}=w_j$

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C06-01` | Dependencia inicial | conceptual_swap | high | $\lim_{n\to\infty} p_{ij}^{(n)}$ depende del estado inicial $i$ | Recuerde que en una cadena regular todas las filas de $W=\lim_{n\to\infty} P^n$ son idénticas al único vector invariante $w$, sin importar $X_0$. |
| `D-C06-02` | Omite aperiodicidad | conceptual_swap | high | Irreducibilidad y finitud bastan para que exista $\lim_{n\to\infty} P^n$ | Verifique que la cadena sea aperiódica además de finita e irreducible; si el periodo $d(i)>1$, las potencias $P^n$ oscilan y no convergen. |
| `D-C06-03` | Confunde invariante y límite | conceptual_swap | high | Cualquier vector $v$ con $vP=v$ es distribución de probabilidad límite | Normalice el vector propio izquierdo $vP=v$ para que sus entradas no negativas sumen la unidad antes de identificarlo con la distribución límite $w$. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C06-01` | - | Cadena regular: espacio de estados finito, irreducible y aperiódica ($d(i)=1$) | Sin aperiodicidad o irreducibilidad, el límite de $P^n$ puede no existir o no ser único. | - |

---

### [Hab-05] Simulación Constructiva y Modelado de Transiciones (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 22: Simulación Constructiva y Modelado de Transiciones
- **Prerequisites:** C-06
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, unstructured_model
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 22)

#### Description & Cognitive Model
Construcción de trayectorias vía función de cuantiles $X_{n+1}=\phi_{X_n}(U_{n+1})$ y formulación de matrices de transición $P$ en modelos aplicados

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab05-01` | Reutiliza uniforme | skipped_step | high | $X_{n+1}=\phi_{X_n}(U_1)$ usando la misma variable uniforme | Genere variables aleatorias uniformes independientes $U_{n+1}$ en cada iteración para preservar la propiedad de Markov e independencia condicional. |
| `D-Hab05-02` | Cuantil de distribución inicial | skipped_step | high | $X_{n+1}=\phi_0(U_{n+1})$ en todos los pasos | Utilice la función de cuantiles $\phi_{X_n}$ asociada al renglón del estado actual $X_n$ de la matriz $P$, reservando $\phi_0$ solo para $X_0$. |
| `D-Hab05-03` | Suma de columnas unitaria | conceptual_swap | high | Construir $P$ haciendo que cada columna sume $1$ | Verifique que cada renglón de la matriz estocástica $P$ represente la distribución condicional dado el estado origen y sume exactamente la unidad. |
| `D-Hab05-04` | Transición determinista errónea | conceptual_swap | high | En Bonus-Malus, un siniestro pasa de categoría $i$ a $i+1$ | Aplique la regla exacta del modelo: sin siniestros desciende a $\max\{1, i-1\}$ y con al menos un siniestro salta directamente al estado máximo. |
| `D-Hab05-05` | Invariante sin normalizar | conceptual_swap | high | Resolver $\nu P=\nu$ sin imponer $\sum_i \nu_i=1$ | Imponga la restricción de normalización $\sum_{i\in E}\nu_i=1$ al resolver el sistema lineal $\nu P=\nu$ para obtener proporciones límite válidas. |
| `D-Hab05-06` | Olvida estado cero | conceptual_swap | high | En el problema de los $r$ paraguas usar espacio $E=\{1,\dots,r\}$ | Incluya el estado $0$ en $E=\{0,1,\dots,r\}$ para capturar el evento en que la persona llega sin paraguas disponibles y queda expuesta. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab05-01` | - | Sucesión $\{U_n\}_{n\in\mathbb{N}}$ de variables aleatorias i.i.d. $\text{Unif}(0,1)$ | Si las variables uniformes están correlacionadas, la trayectoria simulada viola la propiedad de Markov. | - |

---

### [Hab-06] Estimación Máximo Verosímil de Matriz de Transición (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 24: Estimación Máximo Verosímil de Matriz de Transición
- **Prerequisites:** C-06
- **Recommended Modalities:** open_symbolic, proof_dag, fill_in_the_blank
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 24)

#### Description & Cognitive Model
Derivación de estimadores de máxima verosimilitud $\hat{p}_{ij}=\frac{n_{ij}}{n_i}$ mediante multiplicadores de Lagrange sujetos a $\sum_{j\in E}p_{ij}=1$

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab06-01` | Denominador total global | skipped_step | high | $\hat{p}_{ij}=\frac{n_{ij}}{n}$ dividiendo entre el total de transiciones | Divida los saltos $n_{ij}$ únicamente entre $n_i=\sum_{j\in E}n_{ij}$, el total de salidas desde el estado $i$, para respetar la restricción por renglón. |
| `D-Hab06-02` | Omite multiplicador de Lagrange | skipped_step | high | Derivar $\ell_n(P)$ respecto a $p_{ij}$ igualando a cero sin restricción | Incorpore el término $\sum_{i\in E}\lambda_i(1-\sum_{j\in E}p_{ij})$ en el Lagrangiano para garantizar que cada renglón estimado sume la unidad. |
| `D-Hab06-03` | Invierte razón de conteos | conceptual_swap | high | $\hat{p}_{ij}=\frac{n_i}{n_{ij}}$ | Despeje $p_{ij}=\frac{n_{ij}}{\lambda_i}$ de la condición de primer orden y sustituya $\lambda_i=n_i$, asegurando probabilidades en $[0,1]$. |
| `D-Hab06-04` | Confunde logaritmo en derivada | conceptual_swap | high | $\frac{\partial}{\partial p_{ij}}(n_{ij}\log p_{ij})=n_{ij}p_{ij}$ | Aplique correctamente la derivada $\frac{d}{dp_{ij}}\log(p_{ij})=\frac{1}{p_{ij}}$ antes de despejar en función del multiplicador $\lambda_i$. |
| `D-Hab06-05` | Incluye estado inicial en suma | conceptual_swap | high | $n_i=\sum_{j\in E} n_{ij} + \pi(x_0)$ | Note que $\log(\pi(x_0))$ es constante respecto a los parámetros $p_{ij}$, por lo que se anula al derivar la log-verosimilitud. |
| `D-Hab06-06` | Aplica en cadena absorbente | conceptual_swap | high | Estimar $\hat{p}_{ij}=\frac{n_{ij}}{n_i}$ sin verificar ergodicidad | Verifique primero que la cadena sea finita, irreducible y aperiódica para asegurar que todos los estados sean visitados suficientemente. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab06-01` | - | La cadena observada es finita, irreducible y aperiódica con $n_i>0$ | Si un estado $i$ no tiene transiciones salientes observadas ($n_i=0$), $\hat{p}_{ij}$ queda indeterminado. | - |

---

### [C-07] Definiciones Equivalentes del Proceso de Poisson (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 28: Definiciones Equivalentes del Proceso de Poisson
- **Prerequisites:** C-06
- **Recommended Modalities:** proof_dag, adversarial_break, multiple_select
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 28)

#### Description & Cognitive Model
Equivalencia entre las definiciones de proceso de Poisson por distribución $\text{Poisson}(\lambda t)$, incrementos infinitesimales y tiempos de interarribo exponenciales

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C07-01` | Confunde interarribo y ocurrencia | conceptual_swap | high | $T_n \sim \text{Gamma}(n,\lambda)$ y $S_n \sim \text{Exp}(\lambda)$ | Distinga los tiempos entre arribos $T_n=S_n-S_{n-1}$, que son i.i.d. $\text{Exp}(\lambda)$, de los tiempos de ocurrencia acumulados $S_n=\sum_{k=1}^n T_k \sim \text{Gamma}(n,\lambda)$. |
| `D-C07-02` | Omite incrementos independientes | conceptual_swap | high | $N_t\sim\text{Poisson}(\lambda t)$ con $N_0=0$ define un proceso de Poisson | Exija explícitamente que los incrementos $N_t-N_s$ sobre intervalos disjuntos sean independientes además de seguir una distribución $\text{Poisson}(\lambda(t-s))$. |
| `D-C07-03` | Probabilidad infinitesimal cuadrática | conceptual_swap | high | $\mathbb{P}(N_{t+h}-N_t \ge 2)=\lambda h + o(h)$ cuando $h\to 0$ | Recuerde que en un proceso de Poisson simple la ocurrencia de dos o más eventos en un intervalo infinitesimal tiene orden $o(h)$, despreciable frente a $\lambda h$. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C07-01` | - | Intensidad constante $\lambda>0$, $N_0=0$ e incrementos independientes y estacionarios | Si $\lambda$ varía con el tiempo o hay arribos múltiples simultáneos, no es un proceso de Poisson homogéneo. | - |

---

### [Hab-07] Cálculo y Adelgazamiento en Procesos de Poisson (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 29: Cálculo y Adelgazamiento en Procesos de Poisson
- **Prerequisites:** C-07
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, unstructured_model
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 29)

#### Description & Cognitive Model
Evaluación de $\mathbb{P}(N_t=k)$, esperanzas $\mathbb{E}[N_t]=\lambda t$, $\mathbb{E}[S_n]=\frac{n}{\lambda}$ y descomposición en subprocesos independientes $N_t^i\sim\text{Poisson}(p_i\lambda t)$

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab07-01` | Omite factor de tiempo en tasa | skipped_step | high | $N_t \sim \text{Poisson}(\lambda)$ para cualquier horizonte $t>0$ | Escale siempre la intensidad unitaria $\lambda$ por la longitud del intervalo $t$ para obtener el parámetro $\lambda t$ de la distribución de $N_t$. |
| `D-Hab07-02` | Invierte esperanza de ocurrencia | skipped_step | high | $\mathbb{E}[S_n]=n\lambda$ | Recuerde que $S_n\sim\text{Gamma}(n,\lambda)$ es suma de $n$ exponenciales con media $\frac{1}{\lambda}$, por lo que $\mathbb{E}[S_n]=\frac{n}{\lambda}$. |
| `D-Hab07-03` | Subprocesos dependientes | conceptual_swap | high | Los conteos clasificados $\{N_t^1\}$ y $\{N_t^2\}$ son dependientes | Aplique la propiedad de adelgazamiento de Poisson: al clasificar cada evento independientemente con probabilidad $p_i$, los procesos $N_t^i$ resultan independientes. |
| `D-Hab07-04` | No adelgaza la intensidad | conceptual_swap | high | $N_t^i \sim \text{Poisson}(\lambda t)$ para cada categoría $i$ | Multiplique la intensidad total $\lambda$ por la probabilidad de clasificación $p_i$ para obtener la tasa efectiva $p_i\lambda$ de cada subproceso. |
| `D-Hab07-05` | Confunde evento mismo tipo | conceptual_swap | high | $\mathbb{P}(\text{todos mismo tipo}|N_t=n)=p_i^n$ para un solo $i$ | Sume las potencias $\sum_{i=1}^k p_i^n$ sobre todas las categorías posibles cuando el evento pide que todos los arribos pertenezcan al mismo tipo. |
| `D-Hab07-06` | Condicional uniforme errónea | conceptual_swap | high | $\mathbb{P}(T_1\le s | N_t=1)=\frac{t}{s}$ para $s\le t$ | Note que dado $N_t=1$, el instante de ocurrencia se distribuye $\text{Unif}(0,t)$, cuya función de distribución acumulada en $s\in[0,t]$ es $\frac{s}{t}$. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab07-01` | - | Clasificación independiente de cada evento con $\sum_{i=1}^k p_i=1$ y $p_i\in(0,1)$ | Si las probabilidades de clasificación dependen del número de eventos previos, se pierde la independencia de los subprocesos. | - |

---

### [C-08] Adelgazamiento del Proceso de Poisson (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 29: Adelgazamiento del Proceso de Poisson
- **Prerequisites:** C-07
- **Recommended Modalities:** proof_dag, adversarial_break, multiple_select
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 29)

#### Description & Cognitive Model
Descomposición de un proceso de Poisson $\{N_t\}_{t\ge 0}$ de tasa $\lambda$ en $k$ subprocesos independientes $\{N_t^i\}_{t\ge 0}$ según probabilidades $p_i\in(0,1)$ con tasas $p_i\lambda$

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C08-01` | Subprocesos dependientes | conceptual_swap | high | $\{N_t^1\}$ y $\{N_t^2\}$ están correlacionados negativamente | Recuerde que la aleatoriedad del conteo total $N_t$ de Poisson cancela la covarianza y vuelve independientes a los subprocesos clasificados. |
| `D-C08-02` | Tasa sin ponderar | conceptual_swap | high | $N_t^i \sim \mathrm{Poisson}(\lambda t)$ | Multiplique la intensidad global $\lambda$ por la probabilidad de clasificación $p_i$ para obtener la tasa efectiva de cada subproceso. |
| `D-C08-03` | Suma de tasas distinta | conceptual_swap | high | $\sum_{i=1}^k p_i \lambda \neq \lambda$ | Verifique que la partición de eventos es exhaustiva y mutuamente excluyente, por lo que $\sum_{i=1}^k p_i=1$ y las tasas suman $\lambda$. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C08-01` | - | Clasificación independiente de cada evento con $\sum_{i=1}^k p_i = 1$ | Si la clasificación depende del historial o $\sum p_i\neq 1$, los subprocesos dejan de ser Poisson independientes. | - |

---

### [Hab-08] Esperanza en Poisson Compuesto y Cramér-Lundberg (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 30: Esperanza en Poisson Compuesto y Cramér-Lundberg
- **Prerequisites:** C-08
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, unstructured_model
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 30)

#### Description & Cognitive Model
Cálculo analítico de la esperanza $E[X_t]=\lambda t E[Y]$ en procesos de Poisson compuestos y del superávit esperado $E[C_t]=u+ct-\lambda t E[Y]$ en el modelo de Cramér-Lundberg

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab08-01` | Ignora independencia | skipped_step | high | $E[X_t] = E[N_t] + E[Y]$ | Aplique la ley de la esperanza total condicionando en $N_t$ y usando la independencia entre $N_t$ y los saltos $Y_i$ para multiplicar $\lambda t$ por $E[Y]$. |
| `D-Hab08-02` | Olvida prima ct | skipped_step | high | $E[C_t] = u - \lambda t E[Y]$ | Incluya el término determinista de primas acumuladas $u+ct$ antes de restar la esperanza del proceso de reclamaciones agregadas. |
| `D-Hab08-03` | Confunde media lognormal | conceptual_swap | high | $E[Y_i] = e^\mu$ | Para una variable log-normal con parámetros $\mu$ y $\sigma$, agregue la corrección de convexidad $\sigma^2/2$ en el exponente de su esperanza. |
| `D-Hab08-04` | Signo invertido en ruina | conceptual_swap | high | $E[C_t] = u + ct + \lambda t E[Y]$ | Distinga los flujos positivos de capital inicial y primas respecto de las salidas aleatorias por reclamaciones en el modelo de riesgo. |
| `D-Hab08-05` | Omite factor t | conceptual_swap | high | $E[X_t] = \lambda E[Y]$ | Recuerde que en un proceso de Poisson homogéneo el número esperado de arribos en $[0,t]$ escala linealmente como $\lambda t$. |
| `D-Hab08-06` | Confunde esperanza con varianza | conceptual_swap | high | $E[X_t] = \lambda t E[Y^2]$ | Reserve el segundo momento $E[Y^2]$ para el cálculo de la varianza $\mathrm{Var}(X_t)=\lambda t E[Y^2]$ y use $E[Y]$ para la media. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab08-01` | - | Independencia entre $\{N_t\}_{t\ge 0}$ y la sucesión i.i.d. $\{Y_i\}_{i\ge 1}$ con $E[|Y_1|]<\infty$ | Sin independencia o esperanza finita no aplica la factorización $E[N_t]E[Y_1]$. | - |

---

### [C-09] Proceso de Poisson No Homogéneo e Intensidad Integrada (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 32: Proceso de Poisson No Homogéneo e Intensidad Integrada
- **Prerequisites:** C-08
- **Recommended Modalities:** unstructured_model, adversarial_break, multiple_select
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 32)

#### Description & Cognitive Model
Caracterización de procesos de Poisson con función de intensidad $\lambda(t)\ge 0$ localmente integrable, donde los incrementos $N_{t+s}-N_t$ siguen $\mathrm{Poisson}(\Lambda(t+s)-\Lambda(t))$

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C09-01` | Evalúa tasa puntual | conceptual_swap | high | $N_t \sim \mathrm{Poisson}(\lambda(t)t)$ | Integre la función de intensidad $\lambda(u)$ sobre el intervalo $[0,t]$ para obtener la medida media acumulada $\Lambda(t)$ en lugar de multiplicar por $t$. |
| `D-C09-02` | Asume incrementos estacionarios | conceptual_swap | high | $N_{t+s}-N_t \sim \mathrm{Poisson}(\Lambda(s))$ | Recuerde que un proceso no homogéneo relaja la estacionariedad de los incrementos, por lo que el parámetro depende de ambos extremos del intervalo $[t,t+s]$. |
| `D-C09-03` | Pierde incrementos independientes | conceptual_swap | high | $N_{t+s}-N_t$ depende de $N_t$ | Distinga entre estacionariedad e independencia: la variación determinista de $\lambda(t)$ preserva incrementos independientes en intervalos disjuntos. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C09-01` | - | Función $\lambda(t)\ge 0$ localmente integrable en $[0,\infty)$ | Si $\lambda(t)$ no es localmente integrable o toma valores negativos, $\Lambda(t)$ deja de ser una medida de tasa válida. | - |

---

### [Hab-09] Simulación por Muestreo Aleatorio en Poisson No Homogéneo (Skill)

- **Bloom Level:** Analyze
- **Session:** Unidad 34: Simulación por Muestreo Aleatorio en Poisson No Homogéneo
- **Prerequisites:** C-09
- **Recommended Modalities:** open_symbolic, adversarial_break, multiple_select
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 34)

#### Description & Cognitive Model
Diseño del algoritmo de muestreo aleatorio (thinning) para simular un proceso de Poisson no homogéneo en $[0,T]$ mediante cota superior $\lambda\ge\sup_{t\le T}\lambda(t)$ y aceptación $U\le\lambda(t)/\lambda$

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab09-01` | Cota insuficiente | skipped_step | high | Elegir $\lambda < \sup_{t\le T}\lambda(t)$ | Asegure que la tasa dominante $\lambda$ acote superiormente a $\lambda(t)$ en todo $[0,T]$ para que $\lambda(t)/\lambda$ sea una probabilidad válida en $[0,1]$. |
| `D-Hab09-02` | Acepta con probabilidad inversa | skipped_step | high | Aceptar si $U \le \lambda/\lambda(t)$ | Compare la uniforme $U\sim U(0,1)$ contra el cociente $\lambda(t)/\lambda\le 1$ para conservar la fracción correcta de arribos. |
| `D-Hab09-03` | Genera tiempos con lambda(t) | conceptual_swap | high | $s \sim \mathrm{Exp}(\lambda(t))$ | Genere los tiempos interarribo del proceso mayorante homogéneo usando la cota constante $\lambda$ y aplique la dependencia temporal solo en el paso de rechazo. |
| `D-Hab09-04` | Evalúa en tiempo previo | conceptual_swap | high | Aceptar con $\lambda(t_{\mathrm{prev}})/\lambda$ | Actualice primero el reloj candidato $t \leftarrow t+s$ y evalúe la intensidad $\lambda(t)$ exactamente en el instante propuesto del salto. |
| `D-Hab09-05` | Omite detenerse en T | conceptual_swap | high | Aceptar eventos con $t > T$ | Verifique la condición de parada $t > T$ inmediatamente después de actualizar el tiempo para restringir la trayectoria al intervalo simulado. |
| `D-Hab09-06` | Descarta rechazo con t fijo | conceptual_swap | high | No avanzar el reloj $t$ cuando $U > \lambda(t)/\lambda$ | Mantenga siempre el avance del reloj $t \leftarrow t+s$ del proceso mayorante aunque el evento candidato sea rechazado y no incremente $n$. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab09-01` | - | Acotamiento uniforme $\sup_{t\in[0,T]}\lambda(t)\le \lambda < \infty$ | Si $\lambda(t)$ es no acotada en $[0,T]$, no existe un proceso homogéneo mayorante de tasa finita para aplicar thinning. | - |

---

### [C-10] Filtraciones, Tiempos de Paro y Martingalas (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 37: Filtraciones, Tiempos de Paro y Martingalas
- **Prerequisites:** C-08
- **Recommended Modalities:** concept_matching, adversarial_break, multiple_select
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 37)

#### Description & Cognitive Model
Estructura de filtración $\{\mathcal{F}_n\}_{n\ge 1}$, procesos adaptados y predecibles, tiempos de paro $\{T=n\}\in\mathcal{F}_n$ y caracterización de martingalas, submartingalas y supermartingalas

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C10-01` | Confunde adaptado y predecible | conceptual_swap | high | Todo proceso adaptado es $\mathcal{F}_{n-1}$-medible | Distinga que un proceso adaptado solo requiere que $X_n$ sea $\mathcal{F}_n$-medible, mientras que la predecibilidad exige medibilidad respecto a $\mathcal{F}_{n-1}$. |
| `D-C10-02` | Tiempo de paro anticipatorio | conceptual_swap | high | $\{T=n\}$ depende de $X_{n+1}$ | Verifique que la ocurrencia $\{T=n\}$ quede completamente determinada por la trayectoria observada hasta el instante $n$, sin mirar eventos futuros. |
| `D-C10-03` | Invierte sub y supermartingala | conceptual_swap | high | $E[X_m\mid\mathcal{F}_n]\le X_n$ define una submartingala | Recuerde que en una submartingala la esperanza condicional futura crece o se mantiene ($E[X_m\mid\mathcal{F}_n]\ge X_n$), y decrece en una supermartingala. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C10-01` | - | Sucesión creciente de $\sigma$-álgebras $\mathcal{F}_n\subseteq\mathcal{F}_{n+1}$ e integrabilidad $E[|X_n|]<\infty$ | Sin integrabilidad o sin filtración creciente las esperanzas condicionales $E[X_m\mid\mathcal{F}_n]$ no están bien definidas. | - |

---

### [C-11] Teorema de Paro Opcional de Doob (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 38: Teorema de Paro Opcional de Doob
- **Prerequisites:** C-10
- **Recommended Modalities:** proof_dag, adversarial_break, multiple_select
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 38)

#### Description & Cognitive Model
Condiciones del Teorema de Paro Opcional para martingalas $\{X_n\}_{n\ge 1}$ y tiempos de paro finitos $\tau$: integrabilidad de $X_\tau$ y $\lim_{n\to\infty}E[X_n\mathbf{1}_{\{\tau>n\}}]=0$ implican $E[X_\tau]=E[X_n]$

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C11-01` | Aplica sin hipótesis de cola | conceptual_swap | high | $E[X_\tau]=E[X_1]$ para todo tiempo de paro finito | Compruebe siempre la integrabilidad de $X_\tau$ y que $\lim_{n\to\infty}E[X_n\mathbf{1}_{\{\tau>n\}}]=0$, pues sin ellas la igualdad puede fallar. |
| `D-C11-02` | Permite tiempo infinito | conceptual_swap | high | $\tau$ puede tomar el valor $\infty$ con probabilidad positiva | Exija que el tiempo de paro sea finito casi seguramente para que $X_\tau$ esté bien definida en toda realización relevante. |
| `D-C11-03` | Confunde esperanza condicional | conceptual_swap | high | $\lim_{n\to\infty}E[X_n\mathbf{1}_{\{\tau\le n\}}]=0$ | Note que la condición de cierre asintótico controla la cola no detenida $\{\tau>n\}$, asegurando que las trayectorias que tardan en parar no sesguen $E[X_\tau]$. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C11-01` | - | Tiempo de paro finito c.s., $E[|X_\tau|]<\infty$ y $\lim_{n\to\infty}E[X_n\mathbf{1}_{\{\tau>n\}}]=0$ | Violar la condición de cola permite estrategias tipo martingala de duplicación donde $E[X_\tau]\neq E[X_1]$. | - |

---

### [C-12] Movimiento Browniano Estándar y Geométrico (Concept)

- **Bloom Level:** Analyze
- **Session:** Unidad 39: Movimiento Browniano Estándar y Geométrico
- **Prerequisites:** C-10
- **Recommended Modalities:** unstructured_model, adversarial_break, multiple_select
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 39)

#### Description & Cognitive Model
Propiedades definitorias del Movimiento Browniano estándar ($B_0=0$ c.s., trayectorias continuas c.s., incrementos normales independientes $\mathcal{N}(0,t-s)$) y su transformación geométrica $G_t=G_0\exp\{(\mu-\sigma^2/2)t+\sigma B_t\}$

#### Fused Distractor Models (3)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C12-01` | Omite corrección de Itô en GBM | conceptual_swap | high | $G_t = G_0 \exp\{\mu t + \sigma B_t\}$ | Incluya la corrección $-\sigma^2/2$ en la deriva logarítmica para que la tasa media de crecimiento de $G_t$ coincida con $\mu$. |
| `D-C12-02` | Varianza cuadrática en t | conceptual_swap | high | $B_t - B_s \sim \mathcal{N}(0,(t-s)^2)$ | Recuerde que la varianza de los incrementos brownianos es lineal en el tiempo, $\mathrm{Var}(B_t-B_s)=t-s$, y la desviación estándar es $\sqrt{t-s}$. |
| `D-C12-03` | Confunde continuidad con derivabilidad | conceptual_swap | high | Las trayectorias de $B_t$ son diferenciables c.s. | Distinga que el Movimiento Browniano tiene trayectorias continuas casi seguramente pero de variación total infinita y no diferenciables en ningún punto. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C12-01` | - | Incrementos estacionarios e independientes gaussianos y continuidad de trayectorias c.s. | Sin trayectorias continuas o con variación finita el proceso no corresponde a un Movimiento Browniano estándar. | - |

---

### [Hab-10] Aplicación del Lema de Itô y Procesos de Difusión (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 41: Aplicación del Lema de Itô y Procesos de Difusión
- **Prerequisites:** C-12
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, proof_dag
- **Evidence Citations:** `Procesos Estocasticos_Baltazar-Larios.pdf` (page 41)

#### Description & Cognitive Model
Derivación de la ecuación diferencial estocástica de $Y_t=f(X_t,t)$ mediante el Lema de Itô $dY_t=(\partial_t f + b\,\partial_x f + \frac{1}{2}\sigma^2\partial_{xx}f)dt + \sigma\,\partial_x f\,dW_t$ para difusiones y puente Browniano

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab10-01` | Aplica regla de cadena clásica | skipped_step | high | $dY_t = \frac{\partial f}{\partial t}dt + \frac{\partial f}{\partial x}dX_t$ | Incorpore la corrección de segundo orden $\frac{1}{2}\sigma^2\frac{\partial^2 f}{\partial x^2}dt$ proveniente de la variación cuadrática no nula $(dW_t)^2=dt$. |
| `D-Hab10-02` | Olvida factor 1/2 | skipped_step | high | $dY_t = (\partial_t f + b\partial_x f + \sigma^2\partial_{xx}f)dt + \sigma\partial_x f\,dW_t$ | Conserve el factor $1/2$ de la serie de Taylor de segundo orden al sustituir $(dX_t)^2=\sigma^2 dt$ en la fórmula de Itô. |
| `D-Hab10-03` | Eleva $dW_t$ al cuadrado cero | conceptual_swap | high | $(dW_t)^2 = 0$ | Aplique las reglas del cálculo estocástico de Itô: $(dt)^2=0$, $dt\,dW_t=0$ y $(dW_t)^2=dt$. |
| `D-Hab10-04` | No eleva sigma al cuadrado | conceptual_swap | high | $\frac{1}{2}\sigma\frac{\partial^2 f}{\partial x^2}dt$ | Eleve al cuadrado el coeficiente de difusión $\sigma(t,X_t)$ al calcular $(dX_t)^2=\sigma^2(t,X_t)dt$ en el término de deriva adicional. |
| `D-Hab10-05` | Omite derivada parcial temporal | conceptual_swap | high | $dY_t = (b\partial_x f + \frac{1}{2}\sigma^2\partial_{xx}f)dt + \sigma\partial_x f\,dW_t$ | Incluya la derivada parcial respecto al tiempo $\frac{\partial f}{\partial t}dt$ siempre que la transformación $f(X_t,t)$ dependa explícitamente de $t$. |
| `D-Hab10-06` | Signo erróneo en puente Browniano | conceptual_swap | high | $dX_t = \frac{X_t}{1-t}dt + dB_t$ | Verifique el signo negativo en la deriva $-\frac{X_t}{1-t}dt$ del puente Browniano, que atrae la trayectoria hacia cero cuando $t\to 1^-$. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab10-01` | - | Transformación $f(x,t)\in C^{1,2}(\mathbb{R}\times[0,T])$ y proceso de Itô $dX_t=b\,dt+\sigma\,dW_t$ | Si $f$ carece de segunda derivada continua respecto a $x$, el Lema de Itô estándar no es aplicable. | - |

---
