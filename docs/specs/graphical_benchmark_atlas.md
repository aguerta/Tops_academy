# Graphical Benchmark Atlas v2 & Engine Gap Analysis — Top's Academy

> **Propósito:** Especificación literaria, pedagógica y de ingeniería para erradicar reactivos gráficos triviales ("1+1" o "mover 1 punto sobre una curva fija") en **Top's Academy**. Todo reactivo gráfico —estático (`Nivel A`), selección visual (`Nivel B`) o interactivo multi-DOF (`Nivel C`, `invariant_canvas` v2)— debe anclarse en las Fichas Oro verificadas de este Atlas y cumplir simultáneamente:
> 1. Los **5 arquetipos exigentes** acordados en *"Cómo traducir esto a una modalidad gráfica exigente en Top's Academy"* (quiebres/frontera, dinámica de shocks en fase, traducción entre espacios, lectura inversa/sensibilidad paramétrica, y detección de inconsistencias gráficas anti-intuición).
> 2. Los **3 requisitos obligatorios de reintroducción** de [`FUTURE_MILESTONES.md`](file:///d:/Augusto/personal_portfolio/Tops_academy/docs/future_milestones/FUTURE_MILESTONES.md#L98-L125).
> 3. **100% compatibilidad estática** en GitHub Pages (`$0` API en runtime), evaluación determinística cliente (`mathjs` + `TopologyValidator.ts`) y verificación simbólica en compilación (`SymPy`).

---

## 1. Corpus Literario Base (Cosechado con 0 Tokens y Verificado Visualmente)

Cosechado mediante [`scripts/harvest_graph_candidates.py`](file:///d:/Augusto/personal_portfolio/Tops_academy/scripts/harvest_graph_candidates.py) (v2 con detección `OCR_SCAN`, exclusión de imágenes de fondo $\ge 72\%$, filtro de tablas/fracciones LaTeX y matrices de pagos puras, y diversidad por ventanas de capítulo). **Cada figura citada en la Sección 2 fue verificada visualmente en hojas de contacto PNG (`scratch/graph_harvest_v3/` y `scratch/osborne_deep_figs/`).**

| Pilar | Dominio | Fuentes Verificadas (con tipo real en Harvester v2) | Notas de Cobertura Real |
| :---: | :--- | :--- | :--- |
| **P1** | Sistemas Dinámicos, Fase y Bifurcaciones | **Ronald Shone** — *Economic Dynamics* (2.ª ed., 724 pp., `TEXT`, 367 hits); **Saúl** — `TEMA 2.2 (APLICACIONES ECONOMICAS).pdf` | Líneas de fase 1D, contraejemplo cúbico, cobweb con precio tope, isoclinas 2D + 4 cuadrantes, traza–determinante, ciclos límite, bifurcaciones/histéresis, Mundell. |
| **P2** | Macroeconomía Dinámica y Sendas de Ensilladura | **Ronald Shone** (Caps. 6, 8, 10, 11, 13); **José De Gregorio** — *Macroeconomía* (1.ª ed., 781 pp., `TEXT`, 126 hits). *(Nota: `Romer_2005` en `content/` es un escaneo puro sin OCR que inicia en Cap. 4 p. 209 con marcadores automáticos `_ 000.._ 484`; por rigor, todas las citas de P2 se anclan en figuras verificadas de Shone y De Gregorio).* | Ramsey $(k,c)$ + Regla de Oro Modificada, choques anticipados vs. no anticipados, *overshooting* acoplado IS–LM/UIP de Dornbusch, anuncio renegado, trampa de liquidez ZLB, ciclo de vida. |
| **P3** | Geometría Microeconómica, Quiebres y Traducción | **Bergstrom & Varian** — *Workouts in Intermediate Microeconomics* (612 pp., `OCR_SCAN`, 118 hits en 12+ caps.); `Banco_Ejercicios_Resueltos_Exa2_MicroI.pdf` (22 pp., `SLIDES`, Prof. R. Candela UNMSM); `content/gavilano/Monopolio. (1).pdf` | Restricciones quebradas, preferencias no convexas/Leontief/bliss/kinked, WARP, **descomposición de Slutsky**, Edgeworth, LP/isocuantas/costos, **Producto Total $\leftrightarrow$ PMg/PMe**, **Empresa $\leftrightarrow$ Mercado (3 choques)**, monopolio/impuestos/PIE. |
| **P4** | Teoría de Juegos y Organización Industrial | **Martin J. Osborne** — *An Introduction to Game Theory* (568 pp., `OCR_SCAN`, 145 hits verificados en Caps. 2, 3, 4, 6, 7, 10, 11, 12, 14, 16); `content/gavilano/` (10 PDFs de teoría algebraica/paramétrica de oligopolio) | Cournot/Stackelberg + isobeneficios, **Bertrand 3 paneles de beneficio discontinuo**, mixtas en $[0,1]^2$, **Folk Theorem (polígono convexo + IR)**, **Nash Bargaining (hipérbolas + IIA)**, **Cheap Talk (parábolas + $t_1$)**, **Maxmin (envolvente inferior)**, Sweezy y árboles extensivos. |
| **P5** | Procesos Estocásticos y Sensibilidad Paramétrica | **Luis Rincón** — `03_rincon_cl_caps1_2.pdf` (22 pp., `TEXT`, 10 hits); **Baltazar-Larios** — `Procesos Estocasticos_Baltazar-Larios.pdf` (43 pp., `TEXT`, 9 hits) | Caminatas aleatorias en $\mathbb{Z}/\mathbb{Z}^2$, **ruina del jugador con barreras absorbentes $0, N$**, **familia paramétrica $u_k(p,k)$ y $m_k(k)$ (`Figs. 2.5–2.7`)**, trayectorias $\cos/\sin$ aleatorizadas (`Ej. 2a`), **Cramér–Lundberg / Poisson no homogéneo** (`Baltazar-Larios pp. 35–36, Fig. 3.2`). |
| **P6** | **Anti-Intuición (Transversal — Arquetipo 5)** | Transversal sobre Shone, De Gregorio, Bergstrom–Varian, Osborne, Rincón y Baltazar-Larios | Gráficos deliberadamente rotos con errores matemáticos sutiles (violación de *single-crossing*, flechas incompatibles con signo de $\dot{x}$, Slutsky invertido, axioma de negociación/árbol ilegal, barrera absorbente violada). |

---

## 2. Cobertura Explícita de los 5 Arquetipos Acordados

| Arquetipo (*"Cómo traducir esto a una modalidad gráfica exigente"*) | Fichas Oro que lo implementan directamente |
| :--- | :--- |
| **A1. Construcción con quiebres y casos frontera** | `P1-03`, `P2-05`, `P3-01`, `P3-02`, `P3-03`, `P3-06`, `P3-08`, `P4-02`, `P4-07` (9 fichas) |
| **A2. Estática comparativa y dinámica de shocks en fase** | `P1-01`, `P1-04`, `P1-07`, `P2-01`, `P2-02`, `P2-03`, `P2-04`, `P2-06` (8 fichas) |
| **A3. Traducción entre espacios (acoplamiento multi-gráfico)** | `P1-01`, `P2-01`, `P2-03`, `P2-06`, **`P3-07` (Micro: PT $\leftrightarrow$ PMg/PMe y Empresa $\leftrightarrow$ Mercado)**, `P4-02` (6 fichas) |
| **A4. Lectura inversa y sensibilidad paramétrica** | `P1-02`, `P1-05`, `P1-06`, `P1-07`, `P3-04`, `P4-05`, `P4-06`, **`P5-02` (Rincón Figs. 2.5–2.7)** (8 fichas) |
| **A5. Detección de inconsistencias gráficas (anti-intuición)** | **`P6-01`, `P6-02`, `P6-03`, `P6-04`, `P6-05`** (5 fichas dedicadas, 1 por dominio) |

---

## 3. Catálogo Ejecutable de 38 Fichas Oro (*Golden Exemplars*)

Convención de campos ejecutables:
- **Nivel:** `A` (Estímulo gráfico rico + lectura/extracción en FIB/symbolic/MC), `B` (Selección/predicción entre 4 mini-gráficos 2×2), `C` (`invariant_canvas` v2 multi-DOF con $\ge 2$ grados de libertad reales).
- **Invariante:** Nombres en código corresponden a `TopologyValidator.ts` real; los marcados `[NEW]` requieren la extensión exacta detallada en la Sección 4.

### Pilar 1 — Sistemas Dinámicos, Diagramas de Fase y Bifurcaciones (7 fichas)

| ID | Arquetipo y Fuente Exacta Verificada | Nivel / Arq. L2 / DOF | Parámetros & Dominio (`SymPy`) | Operación Cognitiva + Invariante Exacto | Distractores Visuales Determinísticos (Nivel B / Feedback) |
| :---: | :--- | :---: | :--- | :--- | :--- |
| **P1-01** | **Línea de fase 1D acoplada a $\dot{x}=f(x)$ y $x(t)$**<br>*Shone Figs. 2.14–2.15, 2.17* | `A / B / C`<br>A2+A3 · `DOF=3` | $f(x)=a(x-r_1)(x-r_2)^m$, $r_1<r_2$, $m\in\{1,2\}$, $a\in\{-1,1\}$ | Clasificar raíces (`attractor`, `repellor`, `shunt`) y asignar signos en los 3 intervalos. Inv: `region_arrows_match` `[NEW]` + `point_coords` en $r_1, r_2$. | (D1) Invertir flechas cuando $f(x)<0$; (D2) Marcar raíz doble $m=2$ como atractor; (D3) Dibujar $x(t)$ convergiendo al repulsor. |
| **P1-02** | **Contraejemplo cúbico no hiperbólico $\dot{x}=a(x-x^*)^3$**<br>*Shone Fig. 2.19* | `A / B`<br>A4 · `DOF=0` | $a\in[-2,-0.2]\cup[0.2,2]$, $x^*\in[1,5]$ | Refutar que $f'(x^*)=0$ implique inestabilidad o *shunt* leyendo la curvatura impar de $\dot{x}$ y el signo en ambos lados. Inv (`SymPy`): $f'(x^*)=0 \land f'''(x^*)=6a < 0 \implies \text{estable}$. | (D1) *Shunt* derecho (confundir con grado par); (D2) Estabilidad neutra (flechas nulas); (D3) Repulsor por confundir $a<0$ con $a>0$. |
| **P1-03** | **Cobweb no lineal y precio tope $p_c$ (ciclo-2)**<br>*Shone Figs. 1.2–1.3, 8.6, 8.13 (Ej. 8.5)* | `A / B / C`<br>A1 · `DOF=2` | $p_{t+1}=\min(p_c, \alpha - \beta p_t)$ con $\beta>1$, $p_c > p^*$ | Evaluar $|g'(p^*)|>1$, detectar quiebre en $p_c$ y construir los 4 vértices del rectángulo ciclo-2. Inv: `kink_at` + `path_invariants` `[NEW]` ($p_{t+2}=p_t \neq p^*$). | (D1) Proyectar horizontal antes que vertical; (D2) Divergencia sin tope ignorando $p_c$; (D3) Convergencia monótona al equilibrio $p^*$. |
| **P1-04** | **Plano de fases 2D: isoclinas, 4 cuadrantes y brazo de silla**<br>*Shone Figs. 2.7, 4.11–4.12, 8.20–8.21 (`pp. 59, 171, 377`)* | `A / B / C`<br>A2 · `DOF=4` | $\dot{x}=a_{11}x+a_{12}y+b_1$, $\dot{y}=a_{21}x+a_{22}y+b_2$, $\det(A)<0$ | Asignar $(\dot{x},\dot{y})$ en regiones I–IV usando parciales e identificar la orientación de $SS'$. Inv: `region_arrows_match` `[NEW]` (4 cuadrantes) + `curves_intersect_at`. | (D1) Invertir $\dot{x}$ al cruzar $\dot{y}=0$; (D2) Brazo estable con pendiente invertida (brazo inestable); (D3) Espiral en vez de silla. |
| **P1-05** | **Plano Traza–Determinante y espacio de parámetros Samuelson**<br>*Shone Fig. 4.28 (`p.195`) & Fig. 3.17* | `A / C`<br>A4 · `DOF=2` | $(\tau, \Delta)\in[-6,6]\times[-6,9]$ o $(b,v)\in[0,2]^2$, frontera $\Delta=\tau^2/4$ o $(b+v)^2=4v$ | Ubicar $(\operatorname{tr}(A), \det(A))$ al perturbar un parámetro estructural y clasificar la transición (nodo $\to$ foco $\to$ silla). Inv: `point_coords` + `point_in_region` + `expr_true`. | (D1) Confundir foco estable con nodo estable ($\Delta \lessgtr \tau^2/4$); (D2) Clasificar $\Delta<0, \tau<0$ como estable; (D3) Confundir frontera de oscilación con estabilidad. |
| **P1-06** | **Ciclo límite (Goodwin) vs. centro conservativo**<br>*Shone Figs. 4.29–4.31; Saúl `TEMA 2.2` p. 13* | `A / B`<br>A4 · `DOF=0` | $\dot{r}=r(\mu-r^2)$, $\dot{\theta}=\omega$, $\mu\in[0.5,4]$ | Distinguir ciclo límite atractivo ($r^*=\sqrt{\mu}$ independiente de $r_0$) de centro neutro (órbitas dependientes de $r_0$) y predecir contracción al bajar $\mu$. Inv (`SymPy`): $\partial r^*/\partial \mu > 0$. | (D1) Trayectoria interior convergiendo al origen (foco estable); (D2) Órbitas cerradas concéntricas (centro); (D3) Radio expandiéndose cuando $\mu$ cae. |
| **P1-07** | **Bifurcaciones (silla-nodo/horquilla), caos logístico, histéresis y Mundell**<br>*Shone Figs. 7.1–7.4, 7.10 (`p.315`, serie caótica $\lambda=3.94$), 7.12 (diagrama de bifurcación), 7.16; Figs. 5.17–5.19* | `A / B`<br>A2+A4 · `DOF=0` | $\dot{x}=\mu+x-x^3$ (histéresis en $\mu=\pm\frac{2}{3\sqrt{3}}$) o $IB/XB$ en $(r,G)$ | Leer valor crítico $\mu_c$, distinguir ramas sólidas/punteadas y trazar el salto irreversible de histéresis (o diagnosticar estabilidad de asignación Mundell según $|m_{IB}|\gtrless|m_{XB}|$). | (D1) Reversibilidad simétrica sin salto; (D2) Todas las ramas dibujadas como estables; (D3) Invertir regla de asignación de Mundell. |

### Pilar 2 — Macroeconomía Dinámica, Choques y Sendas de Ensilladura (6 fichas)

| ID | Arquetipo y Fuente Exacta Verificada | Nivel / Arq. L2 / DOF | Parámetros & Dominio (`SymPy`) | Operación Cognitiva + Invariante Exacto | Distractores Visuales Determinísticos (Nivel B / Feedback) |
| :---: | :--- | :---: | :--- | :--- | :--- |
| **P2-01** | **Ramsey $(k,c)$ acoplado a producción $(k,y)$ y Regla de Oro**<br>*Shone Figs. 6.15–6.18; De Gregorio Figs. 14.1–14.2 (`pp. 384–385`)* | `A / B / C`<br>A2+A3 · `DOF=5` | $f(k)=A k^\alpha$, $\alpha\in(0.25,0.45)$, $\delta+n\in(0.05,0.12)$, $\rho\in(0.02,0.06)$ | Ubicar vertical $\dot{c}=0$ en $k^* < k^{RD}$ (Regla de Oro Modificada), asignar 4 cuadrantes y alinear tangente en $(k,y)$. Inv: `slider_eq` ($k^*$) + `region_arrows_match` `[NEW]`. | (D1) Colocar $\dot{c}=0$ a la derecha de $k^{RD}$ (ineficiencia dinámica); (D2) Brazo estable $SS$ con pendiente negativa; (D3) Confundir $k^*$ con $k^{RD}$. |
| **P2-02** | **Choque fiscal/noticias no anticipado vs. anticipado ($t=T$)**<br>*Shone Figs. 10.18–10.25, 11.29 (`p.530`); De Gregorio p. 389* | `A / B`<br>A2 · `DOF=0` | $\Delta G>0$ en $t=0$ vs. anunciado en $t=0$ para $t=T>0$ | Predecir salto vertical de $c$ (o $q$) en $t=0$ con $k_0$ fijo, deriva curva $A'\to B'$ bajo dinámica vieja en $[0,T)$, y cruce sin salto en $B'\in SS_{nuevo}$. | (D1) Salto directo a $SS_{nuevo}$ en $t=0$ (confundir con no anticipado); (D2) Salto horizontal de $k$ en $t=0$; (D3) Segundo salto vertical en $t=T$ (viola no-arbitraje). |
| **P2-03** | **Dornbusch: *overshooting* acoplado IS–LM / UIP y $s(t)$**<br>*De Gregorio Fig. 20.11 (`p.578`); Shone Figs. 13.11–13.19 (`p.587`)* | `A / B`<br>A2+A3 · `DOF=0` | Expansión monetaria $\Delta m>0$, perfecta movilidad vs. inmovilidad de capital | Acoplar caída de $i$ en $(Y,i)$ con depreciación $e_D > \bar{e}_2$ en $(e,i)$ y elegir la trayectoria $s(t), p(t)$ correspondiente (distinguiendo *overshooting* vs. *undershooting*). | (D1) Salto directo a $\bar{e}_2$ sin sobreajuste; (D2) Apreciación inicial; (D3) $s(t)$ divergiendo monótonamente sin reversión parcial. |
| **P2-04** | **Anuncio monetario renegado (bucle $E_0 \to F \to G \to H \to E_0$)**<br>*Shone Fig. 13.20 (`p.597`) & Figs. 13.20–13.21* | `A / B`<br>A2 · `DOF=0` | Anuncio $\Delta m>0$ en $t=0$, cancelado sorpresivamente en $t=T$ | Seguir el doble salto vertical ($E_0\to F$ en $p_0$, deriva $F\to G$, salto correctivo $G\to H$ en $p_G$ hasta $SS_0$, retorno $H\to E_0$). | (D1) Regreso en línea recta instantáneo $G\to E_0$ (viola rigidez de $p$); (D2) Quedarse atrapado en $G$; (D3) Salto $G\to H$ hacia arriba en vez de abajo. |
| **P2-05** | **Trampa de liquidez dinámica (isoclina quebrada en ZLB $r^*=0$)**<br>*Shone Figs. 11.16–11.17* | `A / B / C`<br>A1 · `DOF=2` | $i=\max(0, r^*+\pi+\phi_\pi(\pi-\pi^*))$, quiebre en $\pi_{ZLB}$ | Localizar el quiebre ZLB, clasificar los dos equilibrios (normal $E_1$ y deflacionario $E_2$) y ubicar un punto dentro de la región de espiral deflacionaria sombreada. Inv: `kink_at` + `point_in_region`. | (D1) Extender isoclina lineal con $i<0$; (D2) Marcar $E_2$ como estable; (D3) Sombrear el corredor de oportunidad en lugar de la trampa. |
| **P2-06** | **IS–LM dinámica ($T_1..T_4$) y Ciclo de Vida sombreado**<br>*Shone Figs. 10.7–10.8 (`p.459`); De Gregorio Fig. 3.5 (`p.100`)* | `A / B`<br>A2+A3 · `DOF=0` | Velocidad de ajuste monetario $\beta\in(0,\infty)$ o perfil $Y_t-T$ vs. $\bar{C}$ | Comparar ajuste instantáneo (sobre LM) vs. rezagado con *overshooting* de $r(t)$ (o identificar áreas de endeudamiento/ahorro/desahorro y máximo de activos en jubilación). | (D1) Suponer movimiento sobre LM con $\beta$ finito; (D2) Ubicar máximo de activos en el pico de ingreso en vez de en la jubilación. |

### Pilar 3 — Geometría Microeconómica, Quiebres y Traducción (8 fichas)

| ID | Arquetipo y Fuente Exacta Verificada | Nivel / Arq. L2 / DOF | Parámetros & Dominio (`SymPy`) | Operación Cognitiva + Invariante Exacto | Distractores Visuales Determinísticos (Nivel B / Feedback) |
| :---: | :--- | :---: | :--- | :--- | :--- |
| **P3-01** | **Restricción presupuestaria quebrada: cupones vs. suma alzada**<br>*Bergstrom & Varian Cap. 2 (`pp. 17–22`) & `pp. 87, 100, 131`* | `A / B / C`<br>A1 · `DOF=3` | $m, p_1, p_2$, cupón $F$ no revendible; quiebre en $(F/p_1, m/p_2)$ | Construir el tramo plano horizontal + pendiente $-p_1/p_2$, sombrear conjunto factible e identificar el segmento $AB$ donde suma alzada domina estrictamente. Inv: `kink_at` + `slope_at` + `point_in_region`. | (D1) Recta continua sin tramo horizontal (asumir reventa); (D2) Desplazamiento vertical en vez de horizontal; (D3) Pendiente errónea tras el quiebre. |
| **P3-02** | **Preferencias límite: Leontief, bandas, *bliss*, no convexas y *Sally Kink***<br>*Bergstrom & Varian Cap. 3 (`pp. 28, 33, 44`) & Cap. 12 (`p.502` Ex. 12.3)* | `A / B / C`<br>A1 · `DOF=2` | $u=\min(ax,by)$ o $u(x)=2x$ ($x<K$), $K+x$ ($x\ge K$) | Reconocer quiebres en L, zonas de indiferencia gruesas (Elmo p. 33), círculos concéntricos de saciedad o cambio local de aversión al riesgo en el quiebre $x=4000$ de *Sally Kink*. Inv: `kink_at` + `slope_at` + `expr_true`. | (D1) Aplicar tangencia suave en Leontief; (D2) Asumir aversión al riesgo global en *Sally Kink* cuando es neutral en cada tramo lineal; (D3) Gradiente alejándose del *bliss point*. |
| **P3-03** | **Óptimo del consumidor (tangencia, quiebre, esquina) y exclusión WARP**<br>*Bergstrom & Varian Cap. 5 (`pp. 59–62`) & Cap. 10 (`p.144`)* | `A / B / C`<br>A1 · `DOF=2` | $u(x,y)=x+a\sqrt{y}$ o sustitutos perfectos; rotación por alza de $r$ ($10\%\to 20\%$) | Determinar umbral de $p_1/p_2$ donde ocurre salto a esquina, o sombrear el tramo exacto de la nueva recta presupuestaria prohibido por WARP dado el punto inicial $A$. Inv: `point_coords` + `expr_true`. | (D1) Forzar $RMS=p_1/p_2$ dando $x<0$; (D2) Elegir tangencia en preferencias no convexas (mínimo); (D3) Marcar el tramo opuesto en la exclusión WARP. |
| **P3-04** | **Descomposición de Slutsky (normal, inferior y Giffen)**<br>*Bergstrom & Varian Cap. 8 (`p.108` Ex. 8.1 Gentle Charlie)* | `A / B / C`<br>A4 · `DOF=3` | $m'=p_1'x_A + p_2 y_A$ (pivote en $A$), puntos $A, B, C$ | Trazar la recta compensada de Slutsky que pivota exactamente en $A$, ubicar el óptimo compensado $B$ y el final $C$, y leer signos de $ES = x_B - x_A$ y $EI = x_C - x_B$. Inv: `point_coords` ($A, B, C$) + `curves_intersect_at` (recta compensada pasa por $A$). | (D1) Pivotear la recta compensada tangente a $U_0$ (Hicks) llamándola Slutsky; (D2) Invertir $ES$ y $EI$; (D3) Dibujar $ES>0$ ante alza de precio. |
| **P3-05** | **Caja de Edgeworth, lente de Pareto y externalidades**<br>*Bergstrom & Varian Cap. 31 (`pp. 391–393`) & Cap. 34 (`p.429` Tom & Jerry)* | `A / B`<br>A2 · `DOF=0` | Dotaciones $(\omega_x,\omega_y)$, $E=(\omega_x^A,\omega_y^A)$, $U_A, U_B$ (incl. 1 mal: música) | Identificar la lente de mejoras paretianas desde $E$, la curva de contrato y el equilibrio Walrasiano (o el cambio de lente al cambiar derechos de propiedad en externalidades). | (D1) Leer coordenadas de $B$ desde $O_A$; (D2) Dibujar las curvas de indiferencia de Jerry creciendo hacia arriba cuando la música es un mal; (D3) Equilibrio fuera de la lente. |
| **P3-06** | **Producción LP multi-restricción, isocuantas y costos $CMg/CMeV$**<br>*Bergstrom & Varian Cap. 19 (`p.258` Ex. 19.4), Cap. 20 (`p.272`), Cap. 22 (`p.288` Ex. 22.2)* | `A / B / C`<br>A1 · `DOF=2` | $c(y)=y^3-8y^2+30y+5$ o 3 restricciones lineales de capacidad | Encontrar el mínimo de $CMeV$ donde $CMg=CMeV$, sombrear áreas de $CT, IT, \Pi$, o intersectar 3 restricciones de capacidad identificando el vértice óptimo. Inv: `curves_intersect_at` + `point_in_region`. | (D1) Cruzar $CMg$ por fuera del mínimo de $CMeV$; (D2) Sombrear rectángulo de $CV$ como $CT$; (D3) Elegir un vértice infactible fuera de la 3.ª restricción. |
| **P3-07** | **Traducción Micro Multi-Panel: PT $\leftrightarrow$ PMg/PMe y Empresa $\leftrightarrow$ Mercado**<br>*`Banco_Ejercicios_Resueltos_Exa2_MicroI.pdf` `p.1` (Fametsa) & `pp. 16–19` (Ejs. 20–25)* | `A / B`<br>A3 · `DOF=0` | $Q=10L^2+100L-L^3$ (OTP $L=5$, MTP $L=10$) o 3 choques encadenados Empresa/Mercado | Alinear inflexión de $Q(L)$ con máximo de $PMg$, rayo tangente con $OTP$ ($PMg=PMe$) y máximo con $MTP$ ($PMg=0$); o propagar 3 choques simultáneos entre $(CMg,CMe)$ y $(S,D)$. | (D1) Ubicar $OTP$ en el máximo de $PMg$ en vez de $PMg=PMe$; (D2) Desplazar $S$ sin mover $CMg$ ante alza de insumo; (D3) Confundir cambio en $Q_d$ con desplazamiento de $D$. |
| **P3-08** | **Monopolio, capacidad vertical, impuestos y Pérdida Irrecuperable (PIE)**<br>*Bergstrom & Varian Cap. 15 (`p.205`), Cap. 24 (`p.313`), Cap. 23 (`p.527`)* | `A / B / C`<br>A1 · `DOF=2` | $P=a-bQ$, $IMg=a-2bQ$, restricción vertical $Q\le \bar{Q}$ o impuesto $t$ | Determinar si la capacidad del estadio $\bar{Q}$ restringe al monopolista ($IMg(\bar{Q})\gtrless 0$), ubicar $(Q_M, P_M)$ y calcular/sombrear la PIE. Inv: `curves_intersect_at` + `point_coords` ($P_M$ sobre demanda, no sobre $IMg$). | (D1) Leer $P_M$ en el cruce $IMg=CMg$ en vez de subir a la demanda; (D2) Dibujar $IMg$ con misma pendiente que $D$; (D3) Asumir que un impuesto específico se traslada 100% al precio. |

### Pilar 4 — Teoría de Juegos y Organización Industrial (8 fichas — Osborne Verificado)

| ID | Arquetipo y Fuente Exacta Verificada | Nivel / Arq. L2 / DOF | Parámetros & Dominio (`SymPy`) | Operación Cognitiva + Invariante Exacto | Distractores Visuales Determinísticos (Nivel B / Feedback) |
| :---: | :--- | :---: | :--- | :--- | :--- |
| **P4-01** | **Cournot vs. Stackelberg: $b_1, b_2$ e isobeneficios del líder**<br>*Osborne `p.91 Fig. 59.1` & `p.222 Fig. 190.1`; Shone Fig. 9.1* | `A / B / C`<br>A2 · `DOF=2` | $P=\max(0,\alpha-q_1-q_2)$, $c_1, c_2$, $b_i(q_j)=\frac{\alpha-c_i-q_j}{2}$ | Distinguir Nash $(\bar{q}_1,\bar{q}_2)$ (cruce $b_1\cap b_2$) de Stackelberg $(q_1^*, q_2^*)$ (tangencia de la curva de isobeneficio más baja posible de J1 con $b_2$). Inv: `curves_intersect_at` + `slope_at`. | (D1) Ubicar Stackelberg en $b_1\cap b_2$; (D2) Asumir que curvas de isobeneficio más altas dan mayor beneficio a J1; (D3) Confundir punto de colusión con Stackelberg. |
| **P4-02** | **Bertrand: 3 cortes discontinuos de $\pi_i(p_i)$ y correspondencias $B_i(p_j)$**<br>*Osborne `p.97 Fig. 65.1`, `p.98 Fig. 66.1`, `p.105 Fig. 73.1` (Hotelling)* | `A / B`<br>A1+A3 · `DOF=0` | Regímenes $p_j<c$, $c<p_j\le p^m$, $p_j>p^m$ con puntos abiertos/cerrados | Explicar mediante los 3 cortes de $\pi_i(p_i)$ por qué $B_i(p_j)=\varnothing$ cuando $c<p_j\le p^m$ (salto con círculo abierto en el supremo) y por qué $(c,c)$ es el único Nash. | (D1) Cerrar el círculo en $p_i=p_j$ concluyendo $B_i(p_j)=\{p_j\}$; (D2) Dibujar $B_i$ continua lineal; (D3) Omitir el tramo multivaluado $\{p_i\ge p_j\}$ cuando $p_j\le c$. |
| **P4-03** | **Estrategias mixtas en $[0,1]^2$: correspondencias escalonadas**<br>*Osborne `p.144 Fig. 112.1`, `p.145 Fig. 113.2` (BoS), `p.70 Fig. 38.2`* | `A / B / C`<br>A1 · `DOF=3` | Matriz $2\times 2$ parametrizada; umbrales $p^*, q^* \in (0,1)$ | Construir las correspondencias escalonadas (incl. segmentos verticales/horizontales completos en $p^*, q^*$) y marcar todos los Nash (puros en esquinas + mixto interior). Inv: `slider_eq` ($p^*,q^*$) + `point_coords` en intersecciones. | (D1) Intercambiar los ejes de indiferencia ($p^*$ vs. $q^*$); (D2) Omitir los equilibrios puros en $(0,0)$ y $(1,1)$ en BoS; (D3) Dibujar las BR como rectas diagonales. |
| **P4-04** | ***Folk Theorem*: polígono convexo de pagos factibles e IR**<br>*Osborne `p.465 Fig. 433.1` (Ex. 433.1) & `p.468 Fig. 436.1`* | `A / B / C`<br>A1 · `DOF=2` | Vértices de pagos de etapa (ej. $(0,3),(2,2),(3,0),(1,1)$) y minmax $(v_1^{mm}, v_2^{mm})$ | Construir la envolvente convexa de pagos factibles, recortar con $v_i \ge v_i^{mm}$ y evaluar si un par $(x_1, x_2)$ es sostenible para $\delta \to 1$. Inv: `point_in_region` + `expr_true` (envoltura convexa $\cap$ IR). | (D1) Incluir el triángulo bajo $(1,1)$ como sostenible en Nash; (D2) Tomar el rectángulo $[0,3]^2$ sin recorte de frontera Pareto; (D3) Incluir solo pagos puros ignorando combinaciones convexas. |
| **P4-05** | **Negociación de Nash $\mathcal{N}(U,d)$: hipérbolas y axioma IIA**<br>*Osborne `p.518 Fig. 486.1` (Ex. 486.1), `p.519 Fig. 487.1`, `p.522 Fig. 490.1`* | `A / B / C`<br>A4 · `DOF=2` | Conjunto convexo $U$, punto de desacuerdo $d=(d_1,d_2)$, hipérbola $(v_1-d_1)(v_2-d_2)=c$ | Hallar gráficamente la tangencia entre la frontera Pareto de $U$ y la hipérbola más al noreste, y predecir el efecto de contraer $U\to U'$ (IIA) o subir $d_1$ (poder de negociación). Inv: `point_coords` + `slope_at` (pendiente $= -\frac{v_2-d_2}{v_1-d_1}$). | (D1) Maximizar $v_1+v_2$ (recta $-45^\circ$) ignorando $d$; (D2) Cambiar el acuerdo cuando $w\in U'\subset U$ (viola IIA); (D3) Desplazar el acuerdo en contra del jugador cuyo $d_i$ subió. |
| **P4-06** | **Señalización y *Cheap Talk*: parábolas de pago y umbral $t_1$**<br>*Osborne `p.378 Fig. 346.1` & Ex. 346.1* | `A / B`<br>A4 · `DOF=0` | Sesgo $b\in(0, 1/4)$, $u_S(y,t)=-(y-(t+b))^2$, $t_1=\frac{1}{2}-2b$ | Leer el punto de indiferencia $t_1$ entre las acciones del receptor $\frac{1}{2}t_1$ y $\frac{1}{2}(t_1+1)$, y verificar gráficamente por qué el equilibrio informativo colapsa cuando $b \ge 1/4$. | (D1) Colocar el vértice de la parábola del emisor en $t_1$ en vez de $t_1+b$; (D2) Asumir comunicación informativa para $b=0.3$; (D3) Ignorar el quiebre de la utilidad del receptor en $t_1$. |
| **P4-07** | **Envolvente inferior Maxmin y demanda quebrada de Sweezy**<br>*Osborne `p.396 Fig. 364.1`; `content/gavilano/8. Sweezy` (`pp. 14, 19, 21`)* | `A / B / C`<br>A1 · `DOF=2` | Rectas $u_1(p,L), u_1(p,R)$ en $p\in[0,1]$ **o** Sweezy $c\in[p^*-b_L q^*, p^*-b_H q^*]$ | Localizar el máximo de la envolvente inferior $\min_j u_1(p, a_j)$ (vértice en $p^*=2/5, u_1=1/5$) **o** el intervalo de $CMg$ que mantiene rígido $(q^*, p^*)$ en la discontinuidad de $IMg$. Inv: `curves_intersect_at` + `kink_at` + `slider_range`. | (D1) Maximizar la envolvente *superior* en vez de la inferior; (D2) Unir el salto de $IMg$ en Sweezy con una recta continua; (D3) Predecir alza de $p^*$ para $c$ dentro de $[c_{\min}, c_{\max}]$. |
| **P4-08** | **Árboles extensivos: SPE, información imperfecta y dominancia**<br>*Osborne `p.263 Fig. 231.1`, `p.347 Fig. 315.1`, `p.423 Fig. 391.1`* | `A / C`<br>A2 · `DOF>=3` | Árbol finito 2–3 niveles con jugador actuando antes/después del rival o info-sets | Agrupar nodos indistinguibles en conjuntos de información válidos y marcar el perfil SPE completo (incluidas acciones fuera de la ruta de equilibrio). Inv: `tree_invariants` (`required_edges` + `required_info_sets`). | (D1) Omitir las aristas óptimas en subjuegos fuera de ruta; (D2) Seleccionar una amenaza no creíble (Nash no SPE); (D3) Agrupar nodos de jugadores distintos en un info-set. |

### Pilar 5 — Procesos Estocásticos y Sensibilidad Paramétrica (4 fichas — 100% Verificadas)

| ID | Arquetipo y Fuente Exacta Verificada | Nivel / Arq. L2 / DOF | Parámetros & Dominio (`SymPy`) | Operación Cognitiva + Invariante Exacto | Distractores Visuales Determinísticos (Nivel B / Feedback) |
| :---: | :--- | :---: | :--- | :--- | :--- |
| **P5-01** | **Caminata aleatoria en $\mathbb{Z}$ y Ruina del Jugador con barreras $0, N$**<br>*Rincón `p.8 Fig. 2.2`, `p.16 Fig. 2.4`, `pp. 7, 15 Figs. 2.1, 2.3`* | `A / B / C`<br>A2 · `DOF=3` | $X_0=k\in(0,N)$, $\Delta X_n\in\{-1,+1\}$, barreras absorbentes $0$ y $N$ | Trazar/validar una trayectoria admisible hasta el tiempo de absorción $\tau$ y determinar si el proceso absorbe en $0$ o $N$ respetando pasos unitarios. Inv: `path_invariants` `[NEW]` ($|\Delta X_n|=1$, constante tras tocar $\{0,N\}$). | (D1) Saltos de tamaño $\pm 2$ en un paso; (D2) Rebote después de tocar la barrera absorbente $0$ o $N$; (D3) Deriva determinista lineal sin fluctuación. |
| **P5-02** | **Sensibilidad paramétrica y lectura inversa de $u_k(p,k)$ y $m_k(k)$**<br>*Rincón `p.19 Fig. 2.5`, `p.20 Fig. 2.6`, `p.22 Fig. 2.7`* | `A / B`<br>A4 · `DOF=0` | $N=50$, $u_k=\frac{(q/p)^k-(q/p)^N}{1-(q/p)^N}$ ($p\neq\frac{1}{2}$), $m_k=k(N-k)$ ($p=\frac{1}{2}$) | **Lectura inversa:** dada una curva $u_k(k)$ sin etiqueta, inferir si $p < 1/2$ (cóncava, ruina casi segura), $p = 1/2$ (recta $1-k/N$) o $p > 1/2$ (convexa), y explicar la transición abrupta en $p=1/2$ (`Fig. 2.6`) y el pico $(N/2)^2=625$ en `Fig. 2.7`. | (D1) Invertir concavidad ($p>1/2$ asignado a curva cóncava); (D2) Creer que $u_k(p)$ varía linealmente con $p$; (D3) Ubicar el pico de $m_k$ en $k=N/2$ cuando $p=0.9$. |
| **P5-03** | **Trayectorias continuas de procesos aleatorizados**<br>*Rincón `p.6 Ej. 2a`* | `A / B`<br>A3 · `DOF=0` | $X\sim\text{Ber}(p)$, $X_t=\cos(\pi t)$ si $X=0$, $\sin(\pi t)$ si $X=1$, $t\in[0,4]$ | Construir el conjunto completo de trayectorias muestrales posibles (solo 2 curvas continuas superpuestas) y distinguir la distribución marginal $X_t$ en un $t$ fijo de la trayectoria completa. | (D1) Dibujar la esperanza $E[X_t]=(1-p)\cos(\pi t)+p\sin(\pi t)$ como única trayectoria; (D2) Saltar aleatoriamente entre $\cos$ y $\sin$ en cada $t$; (D3) Confundir espacio de estados con índice temporal. |
| **P5-04** | **Modelo de Cramér–Lundberg y Poisson no homogéneo**<br>*Baltazar-Larios `p.35` & `p.36 Fig. 3.2`* | `A / B`<br>A1+A4 · `DOF=0` | $U(t)=u + ct - \sum_{i=1}^{N(t)} Y_i$ (deriva $c>0$, saltos negativos $Y_i>0$ en tiempos $T_i$) | Leer capital inicial $u$, pendiente de primas $c$, número y magnitud de siniestros $Y_i$, y detectar si ocurrió ruina ($U(t)<0$); o inferir la intensidad $\lambda(t)$ a partir de $\Lambda(t)$ (`p.35`). | (D1) Saltos positivos en vez de negativos ante siniestros; (D2) Deriva plana entre arribos (confundir con Poisson simple); (D3) Puntos abiertos/cerrados invertidos (càglàd). |

### Pilar 6 — Arquetipo 5 Transversal: Detección de Inconsistencias Gráficas (Anti-Intuición, 5 fichas)

| ID | Trampa Matemática / Supuesto Violado y Fuente | Nivel / Arq. L2 | Error Visual Sutil Inyectado en el Estímulo | Operación Cognitiva + Verificación |
| :---: | :--- | :---: | :--- | :--- |
| **P6-01** | **Violación de *Single-Crossing* / Transitividad en preferencias**<br>*Bergstrom & Varian Cap. 3 & 5* | `A` (MC/FIB)<br>A5 | Dos curvas de indiferencia $U_1, U_2$ del mismo consumidor se cruzan en $A$, con $B$ dominando estrictamente a $C$ sobre las ramas posteriores. | Diagnosticar qué axioma se rompió (transitividad + monotonicidad) e identificar el par de canastas que exhibe contradicción estricta. |
| **P6-02** | **Diagrama de fase con flechas contradictorias o salto ilegal de estado**<br>*Shone Cap. 4/6; De Gregorio Fig. 14.2 (`p.385`)* | `A` (MC/FIB)<br>A5 | En Ramsey $(k,c)$ con $\dot{k}=f(k)-c-(\delta+n)k$: (a) flechas horizontales hacia la derecha *por encima* de $\dot{k}=0$, o (b) salto horizontal instantáneo de $k_0$ en $t=0$ tras choque fiscal. | Identificar la región donde el vector contradice $\partial \dot{k}/\partial c = -1 < 0$ (o refutar el salto de $k$ por ser variable de estado predeterminada). |
| **P6-03** | **Descomposición de Slutsky con efecto sustitución positivo ante alza de $p_1$**<br>*Bergstrom & Varian Cap. 8 (`p.108`)* | `A` (MC/FIB)<br>A5 | Ante $p_1' > p_1$, la recta compensada pivotea en $A$, pero el punto marcado como óptimo compensado $B$ aparece a la *derecha* de $A$ ($x_B > x_A$). | Demostrar gráficamente mediante preferencia revelada (WARP) por qué $x_B > x_A$ es matemáticamente imposible incluso para un bien Giffen. |
| **P6-04** | **Violación axiomática en Juegos: conjunto de información ilegal o Nash Bargaining no Pareto**<br>*Osborne Cap. 10 & Cap. 16 (`pp. 347, 519`)* | `A` (MC/FIB)<br>A5 | (a) Un óvalo de conjunto de información une dos nodos con distinto número de acciones disponibles o corta un subjuego; o (b) $\mathcal{N}(U,d)$ se ubica en el interior de $U$ o con $v_2 < d_2$. | Señalar exactamente qué condición formal falla (indistinguibilidad de acciones factibles en info-set; o violación de PAR / racionalidad individual en Nash Bargaining). |
| **P6-05** | **Trayectoria estocástica imposible (barrera absorbente o Cramér–Lundberg)**<br>*Rincón Figs. 2.4–2.5; Baltazar-Larios Fig. 3.2* | `A` (MC/FIB)<br>A5 | (a) Caminata de ruina que rebota tras tocar $X_n=0$, (b) curva $u_k(k)$ cóncava etiquetada con $p=0.8 > 1/2$, o (c) trayectoria de Cramér–Lundberg con saltos hacia arriba y pendiente negativa. | Detectar el instante o propiedad exacta que contradice la definición del proceso estocástico sin necesidad de hacer cálculos largos. |

---

## 4. Gap Analysis Honesto contra el Motor Actual (`G1`–`G10`)

Auditoría directa sobre [`CoordinatePlane.tsx`](file:///d:/Augusto/personal_portfolio/Tops_academy/platform/src/components/CoordinatePlane.tsx), [`InvariantCanvas.tsx`](file:///d:/Augusto/personal_portfolio/Tops_academy/platform/src/components/InvariantCanvas.tsx), [`TopologyValidator.ts`](file:///d:/Augusto/personal_portfolio/Tops_academy/platform/src/components/canvas/TopologyValidator.ts) y [`types.ts`](file:///d:/Augusto/personal_portfolio/Tops_academy/platform/src/types.ts).

### 4.1 Bugs y Limitaciones Reales del Motor Actual

1. **`CoordinatePlane.tsx` usa `new Function('x', ...)`** ([L50](file:///d:/Augusto/personal_portfolio/Tops_academy/platform/src/components/CoordinatePlane.tsx#L50)) y solo renderiza $y=f(x)$ sólida + puntos `open/closed`. No tiene `x_label/y_label`, `dashed`, `segments`, `arrows`, `polygons`, `shaded_regions`, curvas verticales/paramétricas ni paneles duales.
2. **Bug real de discontinuidades finitas en `InvariantCanvas.tsx` ([L449](file:///d:/Augusto/personal_portfolio/Tops_academy/platform/src/components/InvariantCanvas.tsx#L449)):** Solo rompe una curva si `Math.abs(y - prevY) > ySpan * 1.4` (pensado para asíntotas verticales). Cualquier salto finito (Sweezy $IMg$, Bertrand $\pi_i$, Cramér–Lundberg) se dibuja unido por una recta casi vertical falsa.
3. **`QuestionOption` ([`types.ts` L119–126](file:///d:/Augusto/personal_portfolio/Tops_academy/platform/src/types.ts#L119-L126)) no tiene `graph?: GraphSpec`:** Bloquea totalmente el **Nivel B** (selección visual 2×2).
4. **Limitaciones de `mode: 'tree'` ([`TopologyValidator.ts` L293–304](file:///d:/Augusto/personal_portfolio/Tops_academy/platform/src/components/canvas/TopologyValidator.ts#L293-L304)):** Solo acepta un único conjunto `required_edges` (falla con múltiples SPEs) y no soporta nodos de azar/Naturaleza (`chance: true`).

### 4.2 Las 10 Primitivas Necesarias (`G1`–`G10`)

| # | Primitiva | Cambio Concreto en `types.ts` / Motor | Nivel que Habilita |
| :-: | :--- | :--- | :---: |
| **G1** | **Renderizador SVG unificado sin `new Function` + ruptura en discontinuidades finitas** | Migrar `CoordinatePlane.tsx` a `mathjs`, soportar `x_label`, `y_label`, `style: 'dashed'`, `segments`, `polygons`, `shaded_regions`, `annotations` y cortes explícitos `discontinuities?: number[]` (arreglando también `InvariantCanvas.tsx` L449). | `A`, `B`, `C` |
| **G2** | **Opciones visuales 2×2 (`QuestionOption.graph`)** | Agregar `graph?: GraphSpec` a `QuestionOption` y grid 2×2 responsivo en `QuestionCard.tsx`. | `B` |
| **G3** | **Flechas direccionales (`arrow`)** | Agregar `arrow?: 'end' | 'start' | 'mid' | 'both'` a `CanvasSegment` y `CanvasCurve` reutilizando `<marker>`. | `A`, `B`, `C` |
| **G4** | **Curvas verticales y paramétricas (`kind`)** | Agregar `kind?: 'explicit' | 'vertical' | 'parametric'` (`x_const`, `x_expr`, `y_expr`, `t_range`) para isoclinas $\dot{c}=0$, Leontief, círculos *bliss*, espirales/ciclos límite e hipérbolas. | `A`, `B`, `C` |
| **G5** | **Selector interactivo de flechas por región (`region_arrows`)** | Widget SVG clickeable en 1D ($\leftarrow/\rightarrow$) y 2D ($\nearrow/\nwarrow/\searrow/\swarrow$) + validador `region_arrows_match` en `TopologyValidator.ts`. | `C` |
| **G6** | **Paneles duales sincronizados (`panels`)** | Layout 2 paneles (`layout: 'vertical' | 'horizontal'`) con guías punteadas de alineación para Ramsey $(k,y)/(k,c)$, Dornbusch $(Y,i)/(e,i)$ y Micro PT $\leftrightarrow$ PMg/PMe o Empresa $\leftrightarrow$ Mercado. | `A`, `B` |
| **G7** | **Polilínea / correspondencia a tramos (`piecewise_path`)** | Segmentos arbitrarios (horizontales, verticales o diagonales) con extremos `open | closed` + etiquetas: cubre Bertrand (`P4-02`), Mixtas $[0,1]^2$ (`P4-03`), Sweezy (`P4-07`), Caminatas/Ruina (`P5-01`) y Cramér–Lundberg (`P5-04`). | `A`, `B` |
| **G8** | **Marco de Caja de Edgeworth (`secondary_axes`)** | Ejes superior/derecho invertidos con origen $O_B$ (`top-right`) + transformación $(\omega_x - x, \omega_y - y)$ para renderizar curvas de $B$ (`P3-05`). | `A`, `B` |
| **G9** | **Constructor interactivo de trayectoria/escalera (`interactive_path` + `path_invariants`)** | Click-to-place secuencia de vértices en grilla (con snap) validando pasos unitarios, proyección a $45^\circ$ (cobweb `P1-03`) o absorción en barreras (`P5-01`) en `TopologyValidator.ts`. | `C` |
| **G10** | **Extensión `mode: 'tree'` v2 (`accepted_edge_sets` + `chance`)** | Permitir múltiples SPEs válidos (`accepted_edge_sets?: string[][]`) y nodos de Naturaleza/azar (`chance?: boolean`) en `InvariantCanvas.tsx` y `TopologyValidator.ts`. | `C` |

### 4.3 Matriz Honesta de Cobertura: Nivel A/B vs. Nivel C (Sin *Overclaiming*)

| Modalidad | Fichas Cubiertas | Cobertura Real | Fichas Deliberadamente Fuera de Nivel C (y por qué) |
| :--- | :---: | :---: | :--- |
| **Nivel A + Nivel B** (`G1–G4, G6–G8`) | **38 / 38** | **100%** | Ninguna — todas las 38 fichas (incluidas bifurcaciones complejas, ciclos límite, anuncio renegado, Edgeworth, Cheap Talk y Anti-Intuición P6) se evalúan con rigor en lectura directa (`A`) o selección visual 2×2 (`B`). |
| **Nivel C (`invariant_canvas` v2, $\ge 2$ DOF)** con `G1–G5, G9–G10` | **19 / 38** | **50.0%** *(y 100% de las 19 fichas marcadas con `C` en la Sección 3)* | Las 19 fichas restantes (`P1-02`, `P1-06`, `P1-07`, `P2-02..04`, `P2-06`, `P3-05`, `P3-07`, `P4-02`, `P4-06`, `P5-02..04`, `P6-01..05`) son estructuralmente superiores en **Nivel A o Nivel B** (no se fuerza dibujo libre de curvas de deriva no lineales ni interacción artificial donde un diagnóstico visual/analítico es más fiel al examen real). |

---

## 5. Apéndice: 5 Payloads JSON Ejecutables de Referencia (1 por Pilar + Anti-Intuición)

Estos payloads sirven como contrato directo para ingeniería frontend y plantillas C2C (`compile_shard.py`):

### Ejemplo 1 — Pilar 1/2 (`Nivel C`, `invariant_canvas` v2, `DOF = 5`): Ramsey $(k, c)$ con `region_arrows` (`P2-01`)
```json
{
  "type": "invariant_canvas",
  "invariant_canvas": {
    "mode": "cartesian",
    "x_range": [0, 12],
    "y_range": [0, 4],
    "x_label": "k",
    "y_label": "c",
    "sliders": [
      { "id": "k_star", "label": "Capital de estado estacionario (k*)", "min": 1, "max": 10, "step": 0.5, "initial": 8 }
    ],
    "fixed_curves": [
      { "id": "k_dot_0", "label": "k_dot = 0", "expression": "2*sqrt(x) - 0.5*x", "domain": [0, 12], "color": "#1865f2" }
    ],
    "interactive_curves": [
      { "id": "c_dot_0", "label": "c_dot = 0", "kind": "vertical", "x_const": "k_star", "color": "#dc2626" }
    ],
    "region_arrows": [
      { "id": "R1", "x": 1.8, "y": 2.9, "mode": "2d", "initial": "ne" },
      { "id": "R2", "x": 6.5, "y": 2.9, "mode": "2d", "initial": "ne" },
      { "id": "R3", "x": 6.5, "y": 0.7, "mode": "2d", "initial": "ne" },
      { "id": "R4", "x": 1.8, "y": 0.7, "mode": "2d", "initial": "ne" }
    ],
    "invariants": [
      { "id": "INV_KSTAR", "kind": "slider_eq", "slider_id": "k_star", "expected": 2.56, "tolerance": 0.3, "error_rationale": "En Ramsey, f'(k*) = delta + n + rho > delta + n = f'(k_GR), por lo que k* debe ubicarse estrictamente a la izquierda del máximo k_GR = 4." },
      { "id": "INV_ARROWS", "kind": "region_arrows_match", "expected": { "R1": "nw", "R2": "sw", "R3": "se", "R4": "ne" }, "error_rationale": "Arriba de k_dot=0 el consumo excede la producción neta (k_dot<0); a la izquierda de c_dot=0 el PMgK supera delta+n+rho (c_dot>0)." }
    ]
  }
}
```

### Ejemplo 2 — Pilar 3 (`Nivel C`, `DOF = 3`): Restricción Quebrada por Cupones de Alimentos (`P3-01`)
```json
{
  "type": "invariant_canvas",
  "invariant_canvas": {
    "mode": "cartesian",
    "x_range": [0, 120],
    "y_range": [0, 120],
    "x_label": "Alimentos (x1)",
    "y_label": "Otros bienes (x2)",
    "sliders": [
      { "id": "kink_x", "label": "Quiebre de cupones (x_k)", "min": 0, "max": 80, "step": 5, "initial": 10 },
      { "id": "p_ratio", "label": "Pendiente |p1/p2|", "min": 0.5, "max": 2.0, "step": 0.25, "initial": 1.5 }
    ],
    "interactive_curves": [
      { "id": "bc_stamps", "label": "Con cupones", "expression": "x <= kink_x ? 80 : max(0, 80 - p_ratio*(x - kink_x))", "color": "#0f766e" }
    ],
    "fixed_curves": [
      { "id": "bc_lumpsum", "label": "Suma alzada", "expression": "max(0, 110 - x)", "style": "dashed", "color": "#64748b" }
    ],
    "interactive_points": [
      { "id": "P_diff", "label": "Canasta donde suma alzada domina", "x": 60, "y": 40, "snap": 5 }
    ],
    "invariants": [
      { "id": "INV_KINK", "kind": "kink_at", "curve_id": "bc_stamps", "x": 30, "error_rationale": "El cupón de $30 a p1=1 genera un tramo horizontal hasta x1=30." },
      { "id": "INV_SLOPE", "kind": "slope_at", "curve_id": "bc_stamps", "x": 50, "target": -1, "tolerance": 0.05 },
      { "id": "INV_TRIANGLE", "kind": "point_in_region", "point_id": "P_diff", "expr": "x > 0 and x < 30 and y > 80 and y < 110 - x", "error_rationale": "Solo en el triángulo superior izquierdo (x1<30, 80<x2<110-x1) la suma alzada permite canastas inalcanzables con cupones." }
    ]
  }
}
```

### Ejemplo 3 — Pilar 4 (`Nivel C`, `DOF = 2`): *Folk Theorem* en Dilema del Prisionero Repetido (`P4-04`, Osborne `Fig. 436.1`)
```json
{
  "type": "invariant_canvas",
  "invariant_canvas": {
    "mode": "cartesian",
    "x_range": [0, 3.5],
    "y_range": [0, 3.5],
    "x_label": "Pago J1 (v1)",
    "y_label": "Pago J2 (v2)",
    "polygons": [
      { "id": "feasible", "vertices": [[0, 3], [2, 2], [3, 0], [1, 1]], "fill": "rgba(148,163,184,0.18)", "stroke": "#475569", "label": "Pagos factibles" }
    ],
    "segments": [
      { "from": [1, 0], "to": [1, 3.5], "style": "dashed", "color": "#dc2626" },
      { "from": [0, 1], "to": [3.5, 1], "style": "dashed", "color": "#dc2626" }
    ],
    "interactive_points": [
      { "id": "E_coop", "label": "Equilibrio sostenible", "x": 0.5, "y": 2.2, "snap": 0.1 },
      { "id": "E_infeas", "label": "Factible pero no IR", "x": 2.0, "y": 2.0, "snap": 0.1 }
    ],
    "invariants": [
      { "id": "INV_IR", "kind": "point_in_region", "point_id": "E_coop", "expr": "x > 1 and y > 1 and x + 2*y <= 6 and 2*x + y <= 6" },
      { "id": "INV_NOT_IR", "kind": "point_in_region", "point_id": "E_infeas", "expr": "(x < 1 or y < 1) and x >= 0 and y >= 0 and x + 2*y <= 6 and 2*x + y <= 6 and 2*x + y >= 3 and x + 2*y >= 3" }
    ]
  }
}
```

### Ejemplo 4 — Pilar 5 (`Nivel B`, Selección Visual 2×2 + Lectura Inversa): Sensibilidad Paramétrica $u_k(p, k)$ (`P5-02`, Rincón `Fig. 2.5`)
```json
{
  "type": "multiple_choice_7_options",
  "stem": "En el problema de la ruina del jugador con capital total $N=50$, se incrementa la probabilidad de ganar cada apuesta de $p=0.35$ a $p=0.65$. ¿Cuál de los siguientes gráficos muestra correctamente la curva original (punteada) y la nueva curva de probabilidad de ruina $u_k$ en función del capital inicial $k$ (sólida)?",
  "options": [
    {
      "id": "A",
      "is_correct": true,
      "content": "Pasa de cóncava ($p=0.35$) a convexa ($p=0.65$) con $u_0=1, u_{50}=0$.",
      "graph": {
        "x_range": [0, 50], "y_range": [0, 1.05], "x_label": "k", "y_label": "u_k",
        "curves": [
          { "id": "old", "expression": "((0.65/0.35)^x - (0.65/0.35)^50)/(1 - (0.65/0.35)^50)", "style": "dashed", "color": "#64748b" },
          { "id": "new", "expression": "((0.35/0.65)^x - (0.35/0.65)^50)/(1 - (0.35/0.65)^50)", "color": "#1865f2" }
        ]
      }
    },
    {
      "id": "B",
      "is_correct": false,
      "distractor_id": "D_INVERT_CONCAVITY",
      "content": "Pasa de convexa a cóncava.",
      "graph": { "x_range": [0, 50], "y_range": [0, 1.05], "x_label": "k", "y_label": "u_k", "curves": [
        { "expression": "((0.35/0.65)^x - (0.35/0.65)^50)/(1 - (0.35/0.65)^50)", "style": "dashed", "color": "#64748b" },
        { "expression": "((0.65/0.35)^x - (0.65/0.35)^50)/(1 - (0.65/0.35)^50)", "color": "#1865f2" }
      ]}
    }
  ]
}
```

### Ejemplo 5 — Pilar 6 (`Nivel A`, Anti-Intuición — Arquetipo 5): Slutsky Imposible (`P6-03`)
```json
{
  "type": "multiple_choice_7_options",
  "stem": "Un estudiante dibujó la descomposición de Slutsky tras un **alza** en $p_1$ (recta original negra con óptimo $A=(10,10)$, recta compensada punteada roja que pivota en $A$ y nuevo óptimo compensado $B=(13, 4)$). Sin conocer la función de utilidad, ¿por qué el gráfico es matemáticamente imposible?",
  "graph": {
    "x_range": [0, 30], "y_range": [0, 30], "x_label": "x1", "y_label": "x2",
    "curves": [
      { "id": "bc0", "label": "Original", "expression": "20 - x", "domain": [0, 20], "color": "#0f172a" },
      { "id": "bc_comp", "label": "Compensada (p1' > p1)", "expression": "30 - 2*x", "domain": [0, 15], "style": "dashed", "color": "#dc2626" }
    ],
    "points": [
      { "x": 10, "y": 10, "type": "closed", "label": "A", "color": "#0f172a" },
      { "x": 13, "y": 4, "type": "closed", "label": "B (imposible)", "color": "#dc2626" }
    ]
  },
  "options": [
    { "id": "A", "is_correct": true, "content": "Viola WARP / negatividad del efecto sustitución: $B=(13,4)$ ya era estrictamente asequible bajo el presupuesto original ($13+4=17 < 20$), luego no puede ser óptimo compensado tras encarecer $x_1$." }
  ]
}
```

---

## 6. Hoja de Ruta Incremental (Alineada con `FUTURE_MILESTONES.md`)

1. **Fase 1 (Nivel A — Estímulo Rico + Anti-Intuición):** Implementar **G1 + G3 + G4 + G7** en `CoordinatePlane.tsx` (eliminando `new Function` y arreglando el bug de saltos finitos también en `InvariantCanvas.tsx` L449). Desbloquea lectura directa, sensibilidad paramétrica y todo P6.
2. **Fase 2 (Nivel B — Selección Visual 2×2 + Multi-Panel):** Implementar **G2** (`QuestionOption.graph` en `types.ts` + `QuestionCard.tsx`), **G6** (paneles duales) y **G8** (Caja de Edgeworth). Desbloquea el 100% de las 38 Fichas Oro en modalidad A/B.
3. **Fase 3 (Nivel C — Reactivación Controlada de `invariant_canvas` v2):** Implementar **G5** (`region_arrows` + `region_arrows_match`), **G9** (`interactive_path` + `path_invariants`) y **G10** (`accepted_edge_sets` + `chance`), más la compuerta C2C QA de `>= 2` DOF reales. Validar primero en un curso piloto (`Solow_model` o `just_ricon`) antes de habilitar en producción.

---

## 7. Actualización de Optimizaciones Visuales (2026-12-20)

- **Reglas activas en C2C (`3d92b9e` + ajustes de `dispatch.py`/`prompt_shard_author.md`):**
  - Validación automática de gráficos mediante `engine/graph_checks.py` (`validate_question_graphs` en `check_templates.py`).
  - **Nivel A:** máximo 1 plantilla con `graph` por competencia; al menos 1 parámetro clave debe vivir exclusivamente en la gráfica (anti-decorativo).
  - **Nivel B:** **5–6 opciones** visuales distintas (prohibido 7), etiquetas `value` breves y neutras (`<= 72c`), activado **solo por criterio semántico** (sin cuota automática en `MS`).
- **Plataforma (`7c800e8`):** `CoordinatePlane.tsx` y `types.ts` extendidos con `x_min`/`x_max` y estilo `'dotted'`.
- **Cursos en plataforma tras purga:** únicamente `bcrp_dg_cap02_datos` (768) y `solow_v17_m20` (570). Se eliminaron `estadistica_3_facts_concepts`, `gavilano_cournot_sweezy_pilot_4` y `mateco_k3_todo_o_nada` (vía `delete_course.py`), y se retiró `atlas_graficos_curado.json` (vía `git rm`) tras corregirlo y commitearlo en `15dbde0`.
- **Corrección registrada en `atlas_graficos_curado.json` (`15dbde0`):**
  - `0` errores en `graph_checks.py`, todos los ítems incluyen `detailed_solution` y `hints` (3).
  - Reparado LaTeX truncado en `Q-C05-179` (`stem`, `opt_a`, `opt_d`: `$p=0.35$`, `$q=0.65$`, `$N=3$`, `$0$`, `$3$`).
  - Añadida 7.ª opción con `error_rationale` a `Q-ATL-RAMSEY` y `Q-ATL-SLUTSKY` para cumplir `multiple_choice_7_options` (`7/7`).
  - Pendiente: endurecer detección de LaTeX truncado y consistencia `interaction_type` vs. `len(options)` en los validadores deterministas.
  - Ver handoff completo para Trello (*Lo avanzado*) en [`HANDOFF_VISUAL_ATLAS_V2.md`](file:///d:/Augusto/personal_portfolio/Tops_academy/docs/future_milestones/HANDOFF_VISUAL_ATLAS_V2.md).
