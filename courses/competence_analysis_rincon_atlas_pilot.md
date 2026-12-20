# Cognitive Task Analysis (CTA): Rincon Atlas Pilot

- **Course ID:** `rincon_atlas_pilot`
- **Macro-Competency:** Dominio y aplicación analítica integral de Rincon Atlas Pilot
- **Structure:** 11 total competencies (1 Facts, 6 Concepts, 4 Skills) with 56 fused distractors.

## Curriculum Overview

| ID | Name | Type | Bloom | Session | Prerequisites | Distractors |
|:---|:---|:---:|:---:|:---|:---|:---:|
| `C-01` | Espacio Parametral, Estados y Trayectorias Estocásticas | Concept | Evaluate | Unidad 1: Espacio Parametral, Estados y Trayectorias Estocásticas | - | 4 |
| `C-02` | Propiedad de Markov e Incrementos Independientes y Estacionarios | Concept | Evaluate | Unidad 4: Propiedad de Markov e Incrementos Independientes y Estacionarios | C-01 | 4 |
| `H-01` | Martingalas, Procesos de Lévy y Procesos Gaussianos | Fact | Understand | Unidad 5: Martingalas, Procesos de Lévy y Procesos Gaussianos | C-02 | 6 |
| `C-03` | Caminata Aleatoria Simple y Extensiones en Retícula | Concept | Evaluate | Unidad 7: Caminata Aleatoria Simple y Extensiones en Retícula | C-02 | 6 |
| `Hab-01` | Momentos, Deriva y Varianza de la Caminata Aleatoria | Skill | Evaluate | Unidad 8: Momentos, Deriva y Varianza de la Caminata Aleatoria | C-03 | 6 |
| `Hab-02` | Probabilidad de Transición en n Pasos con Restricción de Paridad | Skill | Evaluate | Unidad 10: Probabilidad de Transición en n Pasos con Restricción de Paridad | C-03 | 6 |
| `C-04` | Probabilidad de Retorno al Origen y Función Generadora | Concept | Evaluate | Unidad 12: Probabilidad de Retorno al Origen y Función Generadora | Hab-02 | 4 |
| `C-05` | Planteamiento del Problema de la Ruina del Jugador | Concept | Evaluate | Unidad 16: Planteamiento del Problema de la Ruina del Jugador | C-03 | 4 |
| `Hab-03` | Solución Exacta de la Probabilidad de Ruina del Jugador | Skill | Evaluate | Unidad 18: Solución Exacta de la Probabilidad de Ruina del Jugador | C-05 | 6 |
| `C-06` | Análisis Gráfico y Sensibilidad Paramétrica de la Ruina | Concept | Analyze | Unidad 19: Análisis Gráfico y Sensibilidad Paramétrica de la Ruina | Hab-03 | 4 |
| `Hab-04` | Número Esperado de Apuestas antes de la Ruina | Skill | Evaluate | Unidad 20: Número Esperado de Apuestas antes de la Ruina | C-05, Hab-03 | 6 |

---

## Detailed Competency Specifications

### [C-01] Espacio Parametral, Estados y Trayectorias Estocásticas (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 1: Espacio Parametral, Estados y Trayectorias Estocásticas
- **Prerequisites:** None
- **Recommended Modalities:** multiple_select, concept_matching, adversarial_break, unstructured_model
- **Evidence Citations:** `03_rincon_cl_caps1_2.pdf` (page 1)

#### Description & Cognitive Model
Definición de proceso estocástico $\{X_t:t\in T\}$ sobre $(\Omega,\mathscr{F},P)$ como función $X:T\times\Omega\to S$, distinguiendo tiempo discreto $T=\{0,1,2,\dots\}$ y continuo $T=[0,\infty)$, $\sigma$-álgebra $S\cap\mathscr{B}(\mathbb{R})$, variable aleatoria $\omega\mapsto X_t(\omega)$ y trayectoria $t\mapsto X_t(\omega)$.

#### Fused Distractor Models (4)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C01-01` | Confunde trayectoria y v.a. | conceptual_swap | high | Fijar $\omega\in\Omega$ produce una variable aleatoria y fijar $t\in T$ produce una trayectoria. | Fije el tiempo $t\in T$ para obtener la variable aleatoria $\omega\mapsto X_t(\omega)$ y fije el resultado $\omega\in\Omega$ para trazar la trayectoria $t\mapsto X_t(\omega)$. |
| `D-C01-02` | Exige independencia total | conceptual_swap | high | Las variables $\{X_t:t\in T\}$ de todo proceso estocástico deben ser mutuamente independientes. | Recuerde que la definición general no exige independencia; precisamente las relaciones de dependencia entre las variables distinguen a cada clase de proceso. |
| `D-C01-03` | Confunde T y S | conceptual_swap | high | En un proceso discreto el espacio de estados $S$ debe ser $\{0,1,2,\dots\}$ aunque el tiempo sea continuo. | Separe el espacio parametral $T$ (índice de tiempo discreto o continuo) del espacio de estados $S$ (conjunto donde toman valores las variables $X_t$). |
| `D-C01-04` | Omite σ-álgebra en S | conceptual_swap | high | Basta cualquier conjunto $S$ sin estructura medible para definir eventos $(X_n\in A)$. | Asocie siempre una $\sigma$-álgebra al espacio de estados $S$, como $S\cap\mathscr{B}(\mathbb{R})$ cuando $S\subseteq\mathbb{R}$, para garantizar la medibilidad de $X_t$. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C01-01` | - | Base de probabilidad $(\Omega,\mathscr{F},P)$ fija para todo $t\in T$ | Sin espacio de probabilidad común no pueden definirse eventos conjuntos $(X_{t_1}\in A_1,\dots,X_{t_k}\in A_k)$. | - |
| `A-C01-02` | - | Espacio de estados $S$ equipado con una $\sigma$-álgebra (p. ej. $S\cap\mathscr{B}(\mathbb{R})$) | Sin estructura medible en $S$ la función $X_t:\Omega\to S$ no es formalmente una variable aleatoria. | - |

---

### [C-02] Propiedad de Markov e Incrementos Independientes y Estacionarios (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 4: Propiedad de Markov e Incrementos Independientes y Estacionarios
- **Prerequisites:** C-01
- **Recommended Modalities:** multiple_select, proof_dag, adversarial_break
- **Evidence Citations:** `03_rincon_cl_caps1_2.pdf` (page 4)

#### Description & Cognitive Model
Caracterización de las dependencias temporales: propiedad de Markov $P(X_{n+1}=x_{n+1}\mid X_0=x_0,\dots,X_n=x_n)=P(X_{n+1}=x_{n+1}\mid X_n=x_n)$, incrementos independientes $X_{t_k}-X_{t_{k-1}}$, estacionariedad estricta de vectores $(X_{t_1},\dots,X_{t_n})$ e incrementos estacionarios dependientes solo de $t-s$.

#### Fused Distractor Models (4)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C02-01` | Iguala estacionariedad e inc. estac. | conceptual_swap | high | Todo proceso con incrementos estacionarios es estacionario en sentido estricto. | Distinga la invariancia bajo traslación de los vectores $(X_{t_1},\dots,X_{t_n})$ de la invariancia de los desplazamientos $X_{t+h}-X_{s+h}$ respecto de $h$. |
| `D-C02-02` | Condiciona solo al pasado lejano | conceptual_swap | high | La propiedad de Markov elimina la dependencia respecto del estado presente $X_n=x_n$. | No confunda pérdida de memoria pasada con independencia total: el futuro sigue dependiendo del estado presente $X_n=x_n$, aunque los estados anteriores sean irrelevantes. |
| `D-C02-03` | Confunde var. e inc. indep. | conceptual_swap | high | Si $X_{t_1},X_{t_2}-X_{t_1}$ son independientes, entonces $X_{t_1}$ y $X_{t_2}$ también lo son. | Note que $X_{t_2}=X_{t_1}+(X_{t_2}-X_{t_1})$ comparte el término $X_{t_1}$; la independencia aplica únicamente a desplazamientos sobre intervalos disjuntos. |
| `D-C02-04` | Niega inc. indep. ⇒ Markov | conceptual_swap | high | Un proceso discreto con incrementos independientes puede violar la propiedad de Markov. | Reescriba $(X_{n+1}=x_{n+1})$ como $(X_{n+1}-X_n=x_{n+1}-x_n)$ dado $X_n=x_n$ y aplique la independencia de ese incremento respecto de la historia pasada. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C02-01` | - | Orden temporal creciente $0\le t_1<t_2<\dots<t_n$ con intervalos disjuntos | Si los intervalos se solapan, los incrementos comparten desplazamientos y dejan de ser independientes. | - |
| `A-C02-02` | - | Evento condicionante $(X_0=x_0,\dots,X_n=x_n)$ de probabilidad estrictamente positiva | Si el evento condicionante tiene probabilidad nula, las probabilidades condicionales elementales no están definidas. | - |

---

### [H-01] Martingalas, Procesos de Lévy y Procesos Gaussianos (Fact)

- **Bloom Level:** Understand
- **Session:** Unidad 5: Martingalas, Procesos de Lévy y Procesos Gaussianos
- **Prerequisites:** C-02
- **Recommended Modalities:** multiple_choice_7_options, multiple_select, concept_matching
- **Evidence Citations:** `03_rincon_cl_caps1_2.pdf` (page 5)

#### Description & Cognitive Model
Definiciones básicas de clases especiales de procesos: martingala a tiempo discreto $E(X_{n+1}\mid X_0=x_0,\dots,X_n=x_n)=x_n$ (juego justo en promedio), proceso de Lévy (incrementos independientes y estacionarios) y proceso Gaussiano (todo vector finito $(X_{t_1},\dots,X_{t_n})$ tiene distribución normal multivariada).

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-H01-01` | Martingala constante | conceptual_swap | high | En una martingala se cumple $X_{n+1}=x_n$ de manera determinista en cada paso. | La propiedad de martingala exige equilibrio únicamente en promedio condicional, permitiendo fluctuaciones aleatorias alrededor del último valor observado $x_n$. |
| `D-H01-02` | Lévy omite estacionariedad | conceptual_swap | high | Basta que un proceso continuo tenga incrementos independientes para ser un proceso de Lévy. | Verifique ambas condiciones simultáneamente: un proceso de Lévy requiere incrementos que sean tanto independientes como estacionarios en el tiempo. |
| `D-H01-03` | Gaussiano solo marginal | conceptual_swap | high | Un proceso es Gaussiano si cada variable marginal $X_t$ tiene distribución normal univariada. | La normalidad marginal no garantiza normalidad conjunta; exija que todo vector finito $(X_{t_1},\dots,X_{t_n})$ siga una distribución normal multivariada. |
| `D-H01-04` | Martingala implica valor 0 | conceptual_swap | high | Toda martingala satisface $E(X_{n+1}\mid X_0=x_0,\dots,X_n=x_n)=0$ para todo $n$. | Contraste la ganancia media por apuesta (cero) con el capital esperado futuro, que permanece igual al último estado observado $x_n$. |
| `D-H01-05` | Lévy exige normalidad | conceptual_swap | high | Todo proceso de Lévy debe tener distribuciones finito-dimensionales normales multivariadas. | Un proceso de Lévy no requiere trayectorias continuas ni distribución normal; el proceso de Poisson es un ejemplo discreto válido por sus incrementos independientes y estacionarios. |
| `D-H01-06` | Confunde juego justo y estac. | conceptual_swap | high | Toda sucesión de ensayos Bernoulli independientes con parámetro $p\in(0,1)$ es una martingala. | Compare $E(X_{n+1}\mid X_0=x_0,\dots,X_n=x_n)=p$ con $x_n$; ambos no coinciden cuando $x_n\in\{0,1\}$ y $p\in(0,1)$. |

---

### [C-03] Caminata Aleatoria Simple y Extensiones en Retícula (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 7: Caminata Aleatoria Simple y Extensiones en Retícula
- **Prerequisites:** C-02
- **Recommended Modalities:** multiple_choice_7_options, multiple_select, adversarial_break
- **Evidence Citations:** `03_rincon_cl_caps1_2.pdf` (page 7)

#### Description & Cognitive Model
Caminata aleatoria simple $\{X_n:n\ge 0\}$ sobre $\mathbb{Z}$ con transiciones homogéneas $p$ a $i+1$ y $q=1-p$ a $i-1$, representación $X_n=X_0+\sum_{i=1}^n\xi_i$ con $\xi_i$ i.i.d. en $\{-1,+1\}$, y extensiones con permanencia $p+q+r=1$ en $\mathbb{Z}$ o en $\mathbb{Z}^2$ con $p+q+r+s=1$.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C03-01` | Omite normalización p+q=1 | conceptual_swap | high | En una caminata simple sobre $\mathbb{Z}$ basta que $p,q\in(0,1)$ sin exigir $p+q=1$. | Toda transición saliente de un estado debe sumar uno: si no hay permanencia use $p+q=1$, y si existe lazo de permanencia $r$ exija $p+q+r=1$. |
| `D-C03-02` | Dependencia temporal de p | conceptual_swap | high | Las probabilidades de transición homogéneas dependen explícitamente del índice de tiempo $n$. | La homogeneidad temporal significa que la ley de transición $P(X_{n+1}=j\mid X_n=i)$ es invariante respecto de $n$ para todos los enteros $i,j$. |
| `D-C03-03` | Permite saltos de longitud 2 | conceptual_swap | high | Una caminata aleatoria simple sobre $\mathbb{Z}$ puede saltar de $i$ a $i+2$ en un solo paso. | En la caminata simple los pasos $\xi_i$ solo toman valores en $\{-1,+1\}$, por lo que $P(X_{n+1}=j\mid X_n=i)=0$ siempre que $|j-i|\ne 1$. |
| `D-C03-04` | Confunde caminata perezosa | conceptual_swap | high | En la caminata sobre $\mathbb{Z}$ con lazo $r>0$ (permanencia), la paridad de $X_n$ sigue coincidiendo con la de $n$. | Cuando existe un lazo de permanencia $r>0$, el proceso puede permanecer en el mismo estado sin cambiar de paridad, rompiendo la alternancia par-impar en cada paso. |
| `D-C03-05` | Normalización incompleta en $Z^2$ | conceptual_swap | high | En la caminata sobre $\mathbb{Z}^2$ con pasos a los cuatro vecinos se cumple $p+q=1$ y $r+s=1$ por separado. | En cada paso la partícula elige un solo movimiento entre los cuatro vecinos posibles, por lo que la suma global de probabilidades es $p+q+r+s=1$. |
| `D-C03-06` | Identifica estado y paso ξ | conceptual_swap | high | La variable de estado $X_n$ tiene la misma distribución binaria $\{-1,+1\}$ que el paso $\xi_n$. | Distinga el incremento individual $\xi_n\in\{-1,+1\}$ de la posición acumulada $X_n=X_0+\xi_1+\dots+\xi_n$, cuyo rango crece linealmente con $n$. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C03-01` | - | Incrementos $\xi_1,\xi_2,\dots$ independientes e idénticamente distribuidos en $\{-1,+1\}$ | Si los pasos dependen entre sí o cambian de distribución con $n$, se pierde la homogeneidad y la propiedad de Markov. | - |
| `A-C03-02` | - | Conservación de probabilidad $p+q=1$ (o $p+q+r=1$ con lazo; $p+q+r+s=1$ en $\mathbb{Z}^2$) | Si la suma difiere de uno, el kernel de transición no define una medida de probabilidad válida. | - |

---

### [Hab-01] Momentos, Deriva y Varianza de la Caminata Aleatoria (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 8: Momentos, Deriva y Varianza de la Caminata Aleatoria
- **Prerequisites:** C-03
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, adversarial_break
- **Evidence Citations:** `03_rincon_cl_caps1_2.pdf` (page 8)

#### Description & Cognitive Model
Cálculo y análisis de la esperanza $E(X_n)=n(p-q)$ y la varianza $\mathrm{Var}(X_n)=4npq$ de una caminata aleatoria simple iniciada en $X_0=0$ (Proposición 2.1), identificando la deriva media según el signo de $p-q$ y la maximización de $\mathrm{Var}(X_n)$ en el caso simétrico $p=q=\frac{1}{2}$ donde $\mathrm{Var}(X_n)=n$.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab01-01` | Omite factor 4 en varianza | skipped_step | high | $\mathrm{Var}(X_n)=npq$ por analogía directa con la distribución binomial. | Al pasar de pasos $\{0,1\}$ a pasos $\{-1,+1\}$ se multiplica por dos, por lo que la varianza se multiplica por cuatro: $\mathrm{Var}(\xi)=1-(p-q)^2=4pq$. |
| `D-Hab01-02` | Eleva n al cuadrado | skipped_step | high | $\mathrm{Var}(X_n)=n^2\mathrm{Var}(\xi)=4n^2pq$ por linealidad cuadrática de la varianza. | Aplique la aditividad de la varianza para variables independientes: la suma de $n$ términos idénticos da $n\,\mathrm{Var}(\xi)$, no $n^2\,\mathrm{Var}(\xi)$. |
| `D-Hab01-03` | Varianza con signo de resta | conceptual_swap | high | $\mathrm{Var}(\xi)=(p-q)^2$ confundiendo $E(\xi^2)$ con $[E(\xi)]^2$. | Use la identidad $\mathrm{Var}(\xi)=E(\xi^2)-[E(\xi)]^2$ recordando que $\xi^2=1$ casi seguramente, lo cual produce $1-(p-q)^2=4pq$. |
| `D-Hab01-04` | Esperanza ignora q | conceptual_swap | high | $E(X_n)=np$ omitiendo la contribución negativa de los pasos hacia la izquierda. | Incluya ambos valores posibles en la esperanza de un paso: $E(\xi)=(+1)p+(-1)q=p-q$, y luego sume los $n$ pasos idénticos. |
| `D-Hab01-05` | Confunde deriva nula y certeza | conceptual_swap | high | Cuando $p=q=\frac{1}{2}$, como $E(X_n)=0$ se deduce que $\mathrm{Var}(X_n)=0$ y $X_n$ permanece en cero. | En la caminata simétrica la esperanza es cero pero la varianza alcanza su máximo $4npq=n$, creciendo linealmente con el número de pasos $n$. |
| `D-Hab01-06` | Incluye $X_0$ en varianza | conceptual_swap | high | Si $X_0=y$ es una constante determinista, entonces $\mathrm{Var}(X_n)=y^2+4npq$. | Una constante aditiva desplaza la esperanza a $y+n(p-q)$, pero su varianza es nula y no modifica $\mathrm{Var}(X_n)=4npq$. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab01-01` | - | Condición inicial $X_0=0$ (o determinista $X_0=y$) y pasos $\xi_i$ independientes con $p+q=1$ | Si los pasos están correlacionados aparecen covarianzas cruzadas $2\sum_{i<j}\mathrm{Cov}(\xi_i,\xi_j)$ en la varianza. | - |

---

### [Hab-02] Probabilidad de Transición en n Pasos con Restricción de Paridad (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 10: Probabilidad de Transición en n Pasos con Restricción de Paridad
- **Prerequisites:** C-03
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, adversarial_break
- **Evidence Citations:** `03_rincon_cl_caps1_2.pdf` (page 10)

#### Description & Cognitive Model
Determinación de $P(X_n=x\mid X_0=y)=\binom{n}{\frac{1}{2}(n+x-y)}p^{\frac{1}{2}(n+x-y)}q^{\frac{1}{2}(n-x+y)}$ (Proposiciones 2.2 y 2.3) reduciendo al número de pasos a la derecha $R_n=\frac{1}{2}(n+X_n-y)$ bajo las restricciones $|x-y|\le n$ y misma paridad entre $n$ y $x-y$.

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab02-01` | Omite restricción de paridad | skipped_step | high | Aplica la fórmula binomial aunque $n$ y $x-y$ tengan distinta paridad. | Compruebe siempre que $n$ y $x-y$ sean ambos pares o ambos impares; en caso contrario no existe trayectoria válida y la probabilidad es exactamente cero. |
| `D-Hab02-02` | Usa x en lugar de $R_n$ | skipped_step | high | $P(X_n=x\mid X_0=0)=\binom{n}{x}p^xq^{n-x}$ sustituyendo directamente el estado final. | Resuelva el sistema $R_n+L_n=n$ y $R_n-L_n=x-y$ para despejar $R_n=\frac{1}{2}(n+x-y)$ antes de aplicar la distribución binomial $\mathrm{Bin}(n,p)$. |
| `D-Hab02-03` | Invierte exponentes p y q | conceptual_swap | high | $P(X_n=x\mid X_0=y)=\binom{n}{\frac{1}{2}(n+x-y)}p^{\frac{1}{2}(n-x+y)}q^{\frac{1}{2}(n+x-y)}$. | Recuerde que $p$ corresponde a los pasos a la derecha $R_n=\frac{1}{2}(n+x-y)$ y $q$ a los pasos a la izquierda $L_n=\frac{1}{2}(n-x+y)$. |
| `D-Hab02-04` | Ignora alcance máximo | conceptual_swap | high | Permite valores de $|x-y|>n$ en la fórmula de transición de $n$ pasos. | En cada paso el proceso avanza una sola unidad, de modo que la distancia máxima en $n$ pasos es $n$; si $|x-y|>n$, la probabilidad es cero. |
| `D-Hab02-05` | Signo erróneo de y | conceptual_swap | high | Sustituye el desplazamiento neto por $x+y$ al generalizar desde $X_0=0$ a $X_0=y$. | Defina la caminata centrada $Z_n=X_n-y$ que inicia en cero; el evento $(X_n=x\mid X_0=y)$ equivale a $(Z_n=x-y\mid Z_0=0)$. |
| `D-Hab02-06` | Olvida factor binomial | conceptual_swap | high | $P(X_n=x\mid X_0=0)=p^{\frac{1}{2}(n+x)}q^{\frac{1}{2}(n-x)}$ contando una sola trayectoria. | Multiplique la probabilidad de cada trayectoria individual por $\binom{n}{R_n}$, el número de formas de elegir en qué pasos se avanza a la derecha. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab02-01` | - | Caminata simple sobre $\mathbb{Z}$ sin permanencia ($p+q=1$) con pasos unitarios $\pm 1$ | Si se permiten pasos nulos o saltos mayores, la relación lineal $R_n=\frac{1}{2}(n+X_n-y)$ deja de cumplirse. | - |
| `A-Hab02-02` | - | Restricciones $-n\le x-y\le n$ y misma paridad entre $n$ y $x-y$ | Fuera de estas condiciones $R_n$ no es un entero en $\{0,\dots,n\}$ y la probabilidad de transición es nula. | - |

---

### [C-04] Probabilidad de Retorno al Origen y Función Generadora (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 12: Probabilidad de Retorno al Origen y Función Generadora
- **Prerequisites:** Hab-02
- **Recommended Modalities:** proof_dag, adversarial_break, multiple_select
- **Evidence Citations:** `03_rincon_cl_caps1_2.pdf` (page 12)

#### Description & Cognitive Model
Análisis de recurrencia en $\mathbb{Z}$ (Proposición 2.4): descomposición de primer regreso $p_n=\sum_{k=0}^n f_k p_{n-k}$, función generadora de primer retorno $G(t)=1-(1-4pqt^2)^{1/2}$ obtenida vía $\sum_{n=0}^\infty p_n t^n=(1-4pqt^2)^{-1/2}$, probabilidad total $\sum_{n=0}^\infty f_n=1-|p-q|$ por el lema de Abel y tiempo medio infinito cuando $p=q=\frac{1}{2}$.

#### Fused Distractor Models (4)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C04-01` | Confunde $p_n$ y $f_n$ | conceptual_swap | high | La probabilidad de eventual regreso al origen es $\sum_{n=0}^\infty p_n$ en lugar de $\sum_{n=0}^\infty f_n$. | Los eventos de visita al origen en distintos tiempos no son disjuntos; use las probabilidades de primer regreso $f_k$, cuya suma sí acota la probabilidad de retorno por uno. |
| `D-C04-02` | Asume tiempo medio finito | conceptual_swap | high | Como la caminata simétrica ($p=q$) regresa con probabilidad uno, su tiempo promedio de regreso es finito. | Evalúe la derivada en el límite izquierdo: para $p=q$, $G'(t)=\frac{t}{\sqrt{1-t^2}}\to\infty$ cuando $t\nearrow 1$, mostrando recurrencia nula con media infinita. |
| `D-C04-03` | Omitir valor absoluto en 1-|p-q| | conceptual_swap | high | La probabilidad de eventual regreso al origen es $1-(p-q)$ para todo $p\in(0,1)$. | Al extraer la raíz cuadrada de $(p-q)^2$ obtenga siempre $|p-q|$, pues la probabilidad de retorno debe ser simétrica en $p,q$ y no puede exceder la unidad. |
| `D-C04-04` | Olvida término $p_0$=1 en G(t) | conceptual_swap | high | De la convolución $p_n=\sum_{k=0}^n f_k p_{n-k}$ se obtiene $P(t)=G(t)P(t)$ y por tanto $G(t)=1$. | Como $f_0=0$ y $p_0=1$, al sumar sobre $n\ge 1$ resulta $P(t)-1=G(t)P(t)$, lo que permite despejar correctamente $G(t)=1-1/P(t)$. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C04-01` | - | Caminata iniciada en el origen $X_0=0$ con convención $p_0=1$ y $f_0=0$ | Sin $f_0=0$ y $p_0=1$ no se cumple la relación algebraica $P(t)-1=G(t)P(t)$. | - |
| `A-C04-02` | - | Convergencia de series de potencias en $|t|<1$ para aplicar la expansión binomial y el lema de Abel | Fuera del radio de convergencia $|t|<1$ la expansión $(1-4pqt^2)^{-1/2}$ diverge y no valida el paso al límite. | - |

---

### [C-05] Planteamiento del Problema de la Ruina del Jugador (Concept)

- **Bloom Level:** Evaluate
- **Session:** Unidad 16: Planteamiento del Problema de la Ruina del Jugador
- **Prerequisites:** C-03
- **Recommended Modalities:** unstructured_model, adversarial_break, multiple_select
- **Evidence Citations:** `03_rincon_cl_caps1_2.pdf` (page 16)

#### Description & Cognitive Model
Modelado del juego de apuestas de suma cero como caminata aleatoria sobre $\{0,1,\dots,N\}$ con estados absorbentes $0$ y $N$, tiempo de paro $\tau=\min\{n\ge 0:X_n=0\text{ o }X_n=N\}$, y ecuación en diferencias homogénea de segundo orden $u_k=pu_{k+1}+qu_{k-1}$ para $u_k=P(X_\tau=0\mid X_0=k)$ con fronteras $u_0=1$ y $u_N=0$.

#### Fused Distractor Models (4)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C05-01` | Invierte condiciones de frontera | conceptual_swap | high | Asigna $u_0=0$ y $u_N=1$ al definir $u_k=P(X_\tau=0\mid X_0=k)$ como probabilidad de ruina. | Verifique el significado de cada frontera: si el jugador inicia en $0$ ya está arruinado ($u_0=1$), y si inicia en $N$ ya ganó todo el capital ($u_N=0$). |
| `D-C05-02` | Intercambia pesos p y q | conceptual_swap | high | Plantea la recurrencia $u_k=qu_{k+1}+pu_{k-1}$ al condicionar sobre la primera apuesta. | Alinee cada probabilidad con el estado resultante: ganar (prob. $p$) lleva a $k+1$ y perder (prob. $q$) lleva a $k-1$, dando $u_k=pu_{k+1}+qu_{k-1}$. |
| `D-C05-03` | Aplica recurrencia en fronteras | conceptual_swap | high | Usa $u_k=pu_{k+1}+qu_{k-1}$ también en los estados absorbentes $k=0$ y $k=N$. | Restrinja la ecuación en diferencias a los estados interiores $1\le k\le N-1$; en $0$ y $N$ la cadena queda absorbida y se fijan las fronteras. |
| `D-C05-04` | Permite empates sin ajustar | conceptual_swap | high | Mantiene $u_k=pu_{k+1}+qu_{k-1}$ sin término $ru_k$ cuando existe probabilidad $r>0$ de empate. | Si hay empates con probabilidad $r>0$ ($p+q+r=1$), añada el término $ru_k$ al lado derecho y despeje antes de resolver la recurrencia. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C05-01` | - | Estados $0$ y $N$ absorbentes y capital conjunto total $N$ fijo sin empates ($p+q=1$) | Si existen empates o fronteras reflejantes, cambian tanto la ecuación en diferencias como las condiciones de borde. | - |
| `A-C05-02` | - | Tiempo de absorción $\tau=\min\{n\ge 0:X_n=0\text{ o }X_n=N\}$ finito casi seguramente | Solo si el juego termina casi seguramente las probabilidades de absorción en $0$ y $N$ suman la unidad. | - |

---

### [Hab-03] Solución Exacta de la Probabilidad de Ruina del Jugador (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 18: Solución Exacta de la Probabilidad de Ruina del Jugador
- **Prerequisites:** C-05
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, unstructured_model
- **Evidence Citations:** `03_rincon_cl_caps1_2.pdf` (page 18)

#### Description & Cognitive Model
Resolución de la ecuación en diferencias $u_k=pu_{k+1}+qu_{k-1}$ mediante las diferencias $u_{k+1}-u_k=(q/p)(u_k-u_{k-1})$ y la suma geométrica $S_k=\sum_{j=0}^k (q/p)^j$, obteniendo $u_k=(N-k)/N$ para $p=\frac{1}{2}$ y $u_k=\frac{(q/p)^k-(q/p)^N}{1-(q/p)^N}$ para $p\ne\frac{1}{2}$ (ecuación 2.14).

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab03-01` | Divide por cero en p=1/2 | skipped_step | high | Evalúa $\frac{(q/p)^k-(q/p)^N}{1-(q/p)^N}$ directamente en $p=\frac{1}{2}$ obteniendo $0/0$. | Cuando $p=q=\frac{1}{2}$ la razón $q/p$ vale uno; use $S_k=k+1$ para obtener la solución lineal $u_k=(N-k)/N$ en lugar del cociente indeterminado. |
| `D-Hab03-02` | Invierte razón q/p a p/q | skipped_step | high | Escribe $u_k=\frac{(p/q)^k-(p/q)^N}{1-(p/q)^N}$ para el caso asimétrico $p\ne\frac{1}{2}$. | Verifique el álgebra de $(p+q)u_k=pu_{k+1}+qu_{k-1}\Rightarrow p(u_{k+1}-u_k)=q(u_k-u_{k-1})$, lo que produce la razón $q/p$ y no su recíproco. |
| `D-Hab03-03` | Calcula ganancia en vez de ruina | conceptual_swap | high | Usa $u_k=k/N$ en el caso simétrico $p=\frac{1}{2}$. | Compruebe la frontera $k=0$: la probabilidad de ruina debe dar $1$ y no $0$, lo que corresponde a $u_k=(N-k)/N=1-k/N$. |
| `D-Hab03-04` | Falta término (q/p)^N | conceptual_swap | high | Simplifica erróneamente la solución asimétrica como $u_k=(q/p)^k$ ignorando la barrera $N$. | La aproximación $u_k\approx(q/p)^k$ solo aplica cuando $N\to\infty$ y $p>q$; para $N$ finito debe conservar el término $-(q/p)^N$ para garantizar $u_N=0$. |
| `D-Hab03-05` | Índice desplazado en $S_k$ | conceptual_swap | high | Sustituye $S_k$ por $S_{k-1}$ con límite superior incorrecto obteniendo $u_k=1-S_k/S_N$. | Al sumar desde $u_2-u_1$ hasta $u_k-u_{k-1}$ intervienen potencias de $(q/p)$ desde $0$ hasta $k-1$, resultando $u_k=1-S_{k-1}/S_{N-1}$. |
| `D-Hab03-06` | Omite resta en numerador | conceptual_swap | high | Escribe $u_k=\frac{1-(q/p)^k}{1-(q/p)^N}$ cuando $p\ne\frac{1}{2}$. | Al restar $\frac{1-(q/p)^k}{1-(q/p)^N}$ de la unidad se cancelan los unos en el numerador y queda $\frac{(q/p)^k-(q/p)^N}{1-(q/p)^N}$. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab03-01` | - | Probabilidad de éxito estrictamente en el intervalo abierto $p\in(0,1)$ | Si $p=0$ el cociente $q/p$ no existe; en $p=0$ o $p=1$ la ruina se decide de forma determinista. | - |
| `A-Hab03-02` | - | Separación obligatoria entre el caso simétrico $p=\frac{1}{2}$ y el asimétrico $p\ne\frac{1}{2}$ | Evaluar la fórmula geométrica en $p=\frac{1}{2}$ produce una indeterminación $0/0$. | - |

---

### [C-06] Análisis Gráfico y Sensibilidad Paramétrica de la Ruina (Concept)

- **Bloom Level:** Analyze
- **Session:** Unidad 19: Análisis Gráfico y Sensibilidad Paramétrica de la Ruina
- **Prerequisites:** Hab-03
- **Recommended Modalities:** multiple_select, adversarial_break, unstructured_model
- **Evidence Citations:** `03_rincon_cl_caps1_2.pdf` (page 19)

#### Description & Cognitive Model
Interpretación cualitativa y visual de la probabilidad de ruina $u_k$: familia de curvas $u_k$ frente al capital inicial $k$ (Figura 2.5: cóncava para $p<\frac{1}{2}$, recta para $p=\frac{1}{2}$, convexa para $p>\frac{1}{2}$), sensibilidad abrupta respecto de $p$ cerca de $\frac{1}{2}$ (Figura 2.6) y desventaja estructural frente a un adversario con capital mucho mayor.

#### Fused Distractor Models (4)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-C06-01` | Invierte curvatura según p | conceptual_swap | high | En la gráfica de $u_k$ contra $k$, las curvas con $p>\frac{1}{2}$ quedan por encima de la recta $p=\frac{1}{2}$. | Una mayor probabilidad de ganar $p$ reduce la probabilidad de ruina $u_k$, situando las curvas con $p>\frac{1}{2}$ por debajo de la recta simétrica y con forma convexa. |
| `D-C06-02` | Supone linealidad en p | conceptual_swap | high | La probabilidad de ruina $u_k$ varía casi linealmente con $p$ en todo el intervalo $(0,1)$. | Para valores de $p$ alejados de $\frac{1}{2}$, la curva $u_k$ es casi plana cerca de sus extremos, mientras que en la vecindad de $p=\frac{1}{2}$ cambia rápidamente de un extremo al otro. |
| `D-C06-03` | Juego justo implica ruina 1/2 | conceptual_swap | high | Si el juego es justo ($p=\frac{1}{2}$), la probabilidad de ruina es cercana a $\frac{1}{2}$ sin importar cuán pequeño sea $k$ respecto de $N$. | En el caso justo $u_k=(N-k)/N=1-k/N$; si el capital inicial $k$ es muy pequeño comparado con el total $N$, la probabilidad de ruina se aproxima a la unidad. |
| `D-C06-04` | Confunde efecto de k en Fig. 2.6 | conceptual_swap | high | Aumentar el capital inicial $k$ desplaza el umbral de transición de $u_k(p)$ hacia valores mayores que $p=\frac{1}{2}$. | El cambio rápido permanece centrado en torno a $p=\frac{1}{2}$ para todo $k$ interior; aumentar $k$ acerca la curva a la zona de ruina baja sin trasladar el valor crítico. |

#### Formal Mathematical Assumptions (1)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-C06-01` | - | Capital total $N$ fijo y capital inicial interior $0<k<N$ | En los extremos $k=0$ o $k=N$ la función $u_k$ es constante respecto de $p$ y no exhibe transición. | - |

---

### [Hab-04] Número Esperado de Apuestas antes de la Ruina (Skill)

- **Bloom Level:** Evaluate
- **Session:** Unidad 20: Número Esperado de Apuestas antes de la Ruina
- **Prerequisites:** C-05, Hab-03
- **Recommended Modalities:** open_symbolic, fill_in_the_blank, adversarial_break
- **Evidence Citations:** `03_rincon_cl_caps1_2.pdf` (page 20)

#### Description & Cognitive Model
Deducción y cálculo del tiempo esperado hasta la absorción $m_k=E(\tau\mid X_0=k)$ (Proposición 2.5) a partir de la ecuación no homogénea $m_k=1+pm_{k+1}+qm_{k-1}$ con $m_0=m_N=0$, resultando $m_k=k(N-k)$ si $p=q$ y $m_k=\frac{1}{q-p}\bigl(k-N\frac{1-(q/p)^k}{1-(q/p)^N}\bigr)$ si $p\ne q$, con simetría $p\leftrightarrow q$ y máximo $(N/2)^2$ en $p=\frac{1}{2},k=N/2$ (Figura 2.7).

#### Fused Distractor Models (6)

| Distractor ID | Trap / Name | Error Type | Severity | Misconception / Omitted Step | Remediation Hint |
|:---|:---|:---:|:---:|:---|:---|
| `D-Hab04-01` | Omite término +1 | skipped_step | high | Plantea la ecuación homogénea $m_k=pm_{k+1}+qm_{k-1}$ olvidando contar la primera apuesta. | Condicionar sobre la primera apuesta siempre añade una unidad de tiempo antes de continuar desde $k+1$ o $k-1$, dando la recurrencia no homogénea $m_k=1+pm_{k+1}+qm_{k-1}$. |
| `D-Hab04-02` | Signo invertido en 1/(q-p) | skipped_step | high | Escribe $m_k=\frac{1}{p-q}\bigl(k-N\frac{1-(q/p)^k}{1-(q/p)^N}\bigr)$ produciendo duraciones negativas. | Compruebe la positividad de $m_k$ para todo $0<k<N$: el factor externo debe ser $\frac{1}{q-p}$ para compensar el signo de $k-N(1-u_k)$. |
| `D-Hab04-03` | Falta dividir por 2 en máximo | conceptual_swap | high | Afirma que la duración máxima promedio del juego justo ocurre en $k=N/2$ con valor $N^2$. | Sustituya $k=N/2$ en $m_k=k(N-k)$ para obtener $(N/2)(N/2)=(N/2)^2=N^2/4$, correspondiente al vértice de la parábola simétrica. |
| `D-Hab04-04` | Usa $m_k$=(N-k)k solo asim. | conceptual_swap | high | Aplica $m_k=k(N-k)$ incluso cuando el juego es desbalanceado ($p\ne q$). | La expresión cuadrática $m_k=k(N-k)$ vale únicamente cuando $p=q=\frac{1}{2}$; cualquier sesgo ($p\ne q$) exige la fórmula general con $(q/p)^k$ y $(q/p)^N$. |
| `D-Hab04-05` | Frontera $m_0$=1 | conceptual_swap | high | Asigna la condición de frontera $m_0=1$ o $m_N=1$ confundiendo con $u_0=1$. | Si el juego inicia en un estado absorbente ($k=0$ o $k=N$), termina de inmediato sin realizar ninguna apuesta, por lo que $m_0=0$ y $m_N=0$. |
| `D-Hab04-06` | Asume mayor duración con sesgo | conceptual_swap | high | Un juego muy sesgado ($p\gg q$ o $p\ll q$) tarda en promedio más apuestas en terminar que un juego justo. | Cuando $p\ne q$ existe una deriva neta hacia una de las barreras absorbentes que acelera la absorción; el tiempo esperado máximo se alcanza en el juego justo con capitales iguales. |

#### Formal Mathematical Assumptions (2)

| Assumption ID | Name / Label | Formal Statement (LaTeX) | Violation Consequence | Role in Proof |
|:---|:---|:---|:---|:---|
| `A-Hab04-01` | - | Condiciones de frontera homogéneas $m_0=0$ y $m_N=0$ sobre estados absorbentes | Sin anular $m_k$ en ambas fronteras la solución de la ecuación no homogénea no representa el tiempo hasta la absorción. | - |
| `A-Hab04-02` | - | Distinción entre $p=q$ y $p\ne q$ con $p\in(0,1)$ | El denominador $q-p$ y el cociente $(1-(q/p)^k)/(1-(q/p)^N)$ se indeterminan si $p=q$. | - |

---
