> **Scope:** swarm intelligence and emergent behaviour; natural ant behaviour; pheromones, reinforcement and evaporation; dynamic routing; Ant-Based Control (ABC) with pheromone tables; Ant Colony Optimization (ACO) for the TSP; (C)VRP and time windows; when to use ant algorithms.
>
> **Sources:** `AI5.1.pdf` (17 slides), `AI5.2.pdf` (19 slides), WS 2024 variants `AAI5.1/5.2/5.3/5.3example`, `AISummary_1.pdf` ch. 5, reference papers (`SwarmIntelligenceSystemsTeodorovic`, `Iwanowski-Walther`), exams 2015–2026.
>
> **Exam weight:** 1–7 points in almost every exam, almost always as one or two tasks — usually an **ABC table update** or a **TSP/pheromone computation**, plus a "when/why ants" discussion.
> **Excluded:** `AI5.1ext.pdf` was not covered in class and is **not exam-relevant** (official summary, slide 3).

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| Topic | Slides | Exams |
|---|---|---|
| Dynamic routing, swarm intelligence, natural ants | AI51 2–9 | 2017, 2022SS, 2023WS |
| Routing tables, forward/backward ants | AI51 11–13 | 2015, 2021SS, 2024WS, 2025WS |
| ABC update formula + examples | AI51 14–17 | 2015, 2017, 2018, 2021SS, 2022WS, 2024WS, 2025WS |
| ACO for TSP: initialisation, probability, evaporation, reinforcement | AI52 4–11 | 2016, 2019SS, 2020WS, 2022SS, 2023SS, 2025SS, 2026SS |
| Elite ants, nearest-neighbour lists | AI52 12–13 | 2023SS, 2026SS |
| (C)VRP, time windows | AI52 14–17 | — (theory only) |
| When to use / when not | AI52 19 | 2017, 2022SS, 2023WS, 2025SS, 2026SS |

---

<a id="1-definitions-with-slide-numbers"></a>
## 1. Definitions (with slide numbers)

> **Definition (dynamic routing).** Navigation that considers the **current quality of each road segment**. Precondition: continuous, up-to-date information about every segment; the scenario assumes all information is available when the request is made — which makes **on-board computation of the optimal route infeasible** (AI51 slide 2).

> **Definition (swarm intelligence).** Many small autonomous units, each with limited ability; the total organism has a **higher ability than the sum of the units** — "**emergent behaviour**" — based on a determined rule system, with **anytime ability** (first seen in ch. 01, AI1 slide 19; used here for routing).

> **Definition (pheromone, nature).** Each ant deposits pheromone continuously while walking; at a junction the probability of choosing a direction is **proportional to the pheromone concentration** in that direction. Real ants return along the same path once they found food; in nature, **different pheromone types** are used for the two directions (AI51 slide 8).

> **Definition (pheromone / routing table, simulation).** Each node holds a table whose **rows are destinations** and whose **columns are the next hop** (a neighbour); the entry is the **probability** of using that neighbour for that destination. Every row sums to 1. "This need not necessarily correspond to the current traffic situation" (AI51 slide 11).

![AI51-slide11.png](attachments/AI51-slide11.png)

> **Definition (forward ant / backward ant).** *Forward ant (simulation phase):* run from source to destination, at each junction choose the next edge **probabilistically** according to the current table, collect information (edge lengths, times). *Backward ant (update phase):* trace the path back and **update** the table entries according to what the ant experienced (AI51 slide 12).

> **Definition (ABC — Ant Based Control).** A simple ACO variant for **shortest paths**: easy to explain, works only for small systems (AI51 slide 13). Pheromones are stored as **normalised probabilities** in the routing tables and are updated **after each single ant**.

> **Definition (ACO — Ant Colony Optimization, as used for the TSP).** An iterative method with two alternating phases: **tour construction** by $m$ ants on the same pheromone distribution, then a **batch pheromone update** (evaporation + reinforcement) once all ants have finished (AI52 slide 4).

> **Definition (TSP).** Given a set of cities with mutual distances, find the **shortest round trip passing each city at least once**. The problem is **NP-complete** — "almost no hope for an efficient optimal solution", even in the static case; therefore probabilistic methods and heuristics without a sound proof are used (AI52 slide 3).

> **Definition (VRP).** A supplier with a set of trucks must deliver to a set of customers; each customer is supplied by **exactly one** truck; each truck starts at the depot, visits its customers **exactly once** and returns. For one truck this is a TSP ⇒ **VRP generalises TSP** (AI52 slide 15).

> **Definition (CVRP / time windows).** CVRP = VRP with **limited truck capacity**. Time windows = customers can only be served in given intervals. Both together are the typical real case; the optimisation criteria are (1) **minimise the number of parallel routes (trucks)** and (2) minimise the overall delivery time — **truck minimisation normally has priority** (AI52 slide 17).

> **Definition (elite ants).** Not all ants are equal: after all tours, the lengths are compared and **only the best ants may deposit new pheromone** (AI52 slide 13).

> **Definition (nearest-neighbour list).** For big networks it is infeasible to compare all nodes for the next step; an ant therefore decides only among the nodes of its **nearest-neighbour list** (AI52 slide 12).

---

<a id="2-intuition-analogy-real-world-example"></a>
## 2. Intuition, analogy, real-world example

| Concept | Intuition | Analogy | Real-world example |
|---|---|---|---|
| swarm intelligence | no central planner, only local rules + shared memory | a football crowd finding the exit without a plan | traffic flows that self-organise at a junction |
| probabilistic choice | random but biased; keeps alternatives alive | rolling a loaded die instead of always taking the same door | an ant colony exploring two branches after an obstacle |
| pheromone | shared, decaying memory of "this worked" | a worn footpath across a lawn | HVV road navigation with current travel times |
| evaporation | forgetting old evidence so that changes can win | the footpath growing over if nobody walks it | a road that is suddenly closed (traffic jam) |
| routing table (ABC) | one probability distribution **per destination** | a signpost at each junction, different for each destination | AntNet in telecommunications / ABC in small networks |
| ACO tour construction | each ant builds a complete tour using τ (past) + η (distance) | a courier who follows habit but also prefers short legs | delivery tour planning (FH Wedel theses) |
| reinforcement 1/L | a better tour shouts louder | the best route gets the most chalk marks | oil/gas delivery re-planning (Blöcker 2011) |
| elite ants | only the winners write history | only the best athletes get sponsors | TSP solvers |
| nearest-neighbour list | look only at plausible next cities | checking only the nearby shelves in a supermarket | large TSP instances |
| VRP / time windows | several tours sharing a fleet and deadlines | several postmen, each with a shift and a bag of limited size | fleet management of electric vehicles (Döppers 2012) |

**Why randomness helps at all (AI51 slide 9).** With 30 pioneer ants and equal initial pheromone, the colony must **not** commit to one branch too early: probabilistic choice lets a fraction explore the longer branch, and the shorter branch accumulates pheromone faster because more ants return over it sooner. Deterministic choice would freeze the first (possibly wrong) decision.

**Why evaporation helps.** It removes pheromone from edges that are no longer used, so the system can **forget** a route that became bad (closed road, changed travel time). Without evaporation the first tours would dominate forever, and integer pheromones would grow without bound.

---

<a id="3-formulas-all-symbols-defined"></a>
## 3. Formulas (all symbols defined)

<a id="3-1-abc-pheromone-update-ai51-slide-14"></a>
### 3.1 ABC — pheromone update (AI51 slide 14)

$$\Delta P_{s,d} \;=\; \frac{c_1}{t_{s,d}} \;+\; c_2$$

- $s$ — source (here: the node whose table is updated), $d$ — destination of the ant,
- $t_{s,d}$ — **total travel time from the current node to the destination along the path the ant used** (in the slide example: from F via C to B = 1.5 + 0.5 = 2),
- $c_1, c_2$ — constants given in the task (they control how strongly the time and a constant confirmation count).

The **used** entry is increased by $\Delta P$, the others are only diminished by normalisation:

$$P^{\text{new}}_{\text{used}} = \frac{P^{\text{old}}_{\text{used}} + \Delta P}{1+\Delta P}, \qquad
P^{\text{new}}_{\text{other}} = \frac{P^{\text{old}}_{\text{other}}}{1+\Delta P}.$$

**Why the denominator $1+\Delta P$:** the row must sum to 1; adding $\Delta P$ to one entry makes the raw sum $1+\Delta P$, so everything is divided by it.

<a id="3-2-aco-movement-probability-ai52-slide-7"></a>
### 3.2 ACO — movement probability (AI52 slide 7)

$$p^k_{ij} \;=\; \frac{[\tau_{ij}]^{\alpha}\,[\eta_{ij}]^{\beta}}{\sum_{l \in \mathcal N_i^k} [\tau_{il}]^{\alpha}\,[\eta_{il}]^{\beta}} \qquad \text{for } j \in \mathcal N_i^k$$

- $\tau_{ij}$ — pheromone value of edge $(i,j)$ ("what was experienced in the past"),
- $\eta_{ij}$ — heuristic information, e.g. $1/d_{ij}$ ("how good is this edge normally"),
- $\alpha,\beta$ — internal parameters that weigh past experience against distance,
- $\mathcal N_i^k$ — the nodes adjacent to $i$ that are still candidates for ant $k$ (unvisited, and in the nearest-neighbour list if used).

![AI52-slide07.png](attachments/AI52-slide07.png)

<a id="3-3-aco-evaporation-and-reinforcement-ai52-slides-910"></a>
### 3.3 ACO — evaporation and reinforcement (AI52 slides 9–10)

$$\tau_{ij} \;\longleftarrow\; (1-\rho)\,\tau_{ij} \qquad \forall (i,j)\in E, \quad 0<\rho\le 1$$

$$\Delta\tau^k_{ij} = \begin{cases} 1/L_k & \text{if ant } k \text{ used } (i,j)\\ 0 & \text{otherwise}\end{cases}
\qquad
\tau_{ij} \;\longleftarrow\; \tau_{ij} + \sum_{k=1}^{m}\Delta\tau^k_{ij}$$

- $L_k$ — length of the tour found by ant $k$, $m$ — number of ants in the cycle, $\rho$ — evaporation rate.

**Initialisation (slide 5):** distribute pheromone **uniformly** over all edges; work with $m \gg n$ ants on $n$ nodes. Too weak an initial value biases everything to the first tour; too strong a value makes the later ants ignore the scouts.

![AI52-slide10.png](attachments/AI52-slide10.png)

---

<a id="4-worked-example-a-abc-update-the-marked-exam-task-ws-2018-19"></a>
## 4. Worked example A — ABC update, the marked exam task (WS 2018/19)

**Task** (English paper, Problem 10; German "Aufgabe 19"): ant "Paul" runs **A → D → E**; update the pheromone table of A with $\Delta P = \frac{7}{t}+2$. Before the start all directions are equally likely.

**Graph data used:** $t_{A,D}=3$, $t_{D,E}=4$.

**Step 1 — initial table of A.** A has four neighbours (B, D, F, G); all directions equally likely ⇒ every entry of every row is $\tfrac14 = 0.25$.

**Step 2 — the relevant entry.** The ant's destination is **E**, and at A it leaves towards **D** ⇒ only the row *E* and the column *D* are updated. $t = t_{A,D}+t_{D,E} = 3+4 = 7$.

**Step 3 — the increment.**

$$\Delta P = \frac{7}{7}+2 = 1+2 = 3.$$

**Step 4 — update and normalise** ($1+\Delta P = 4$):

| Row E, column | old | computation | new |
|---|---|---|---|
| via **D** | 0.25 | $(0.25+3)/4$ | $\mathbf{0.8125 = 13/16}$ |
| via B | 0.25 | $0.25/4$ | $0.0625 = 1/16$ |
| via F | 0.25 | $0.25/4$ | $0.0625 = 1/16$ |
| via G | 0.25 | $0.25/4$ | $0.0625 = 1/16$ |

Check: $13/16 + 3\cdot 1/16 = 1$ ✓. *Verified by recomputation; identical to the marked solution.*

> **The same method as the slide example (AI51 16–17):** from C to B, $t=0.5$ ⇒ $\Delta P = 2/0.5+1 = 5$ ⇒ used entry $(0.85+5)/6 = 0.97$, others $0.05/6 = 0.01$. From F (to B via C, $t=1.5+0.5=2$) ⇒ $\Delta P = 2/2+1 = 2$ ⇒ used $(0.5+2)/3 = 0.83$, others $0.35/3 = 0.12$, $0.15/3 = 0.05$. **Note how $t$ is always the time of the whole remaining path, not of a single edge.**

![AI51-slide16.png](attachments/AI51-slide16.png)

**What the update does:** the probability of the used next hop rises sharply (0.25 → 0.81), the alternatives lose — the table now "believes" the ant's experience. After many ants, the table converges to the currently fastest route, and because each ant also **diminishes** the alternatives, a change of traffic is learned gradually (this is the "indirect evaporation" of ABC).

---

<a id="5-worked-example-b-one-aco-cycle-exam-task-ss-2025-task-13"></a>
## 5. Worked example B — one ACO cycle (exam task SS 2025, task 13)

**Task.** 4 cities A, B, C, D with travel times A–B 1, B–C 5, C–D 1, D–A 2, A–C 2, B–D 2. Initial pheromone $\tau_0 = 1$ on every edge. **Each of the 6 possible round trips is traversed by exactly one ant** before the pheromone is updated; the update must take the tour length into account (any such formula accepted).

**Step 1 — the six tours and their lengths:**

| # | Tour | Length |
|---|---|---|
| 1 | A–B–C–D–A | 1+5+1+2 = **9** |
| 2 | A–B–D–C–A | 1+2+1+2 = **6** |
| 3 | A–C–B–D–A | 2+5+2+2 = **11** |
| 4 | A–C–D–B–A | 2+1+2+2 = **6** |
| 5 | A–D–B–C–A | 2+2+5+2 = **11** |
| 6 | A–D–C–B–A | 2+1+5+1 = **9** |

Shortest tour: **6** (two of them: A–B–D–C–A and A–C–D–B–A).

**Step 2 — usage.** 6 tours × 4 edges = 24 edge uses over 6 edges ⇒ **every edge is used exactly 4 times**.

**Step 3 — evaporation with $\rho = 0.5$:** $\tau \leftarrow 0.5\cdot 1 = 0.5$ everywhere.

**Step 4 — reinforcement with $\Delta\tau = 1/L$.** For the three edges asked:

| Edge | tours using it (lengths) | $\sum 1/L$ | $\tau_{\text{new}} = 0.5 + \sum 1/L$ |
|---|---|---|---|
| **A–B** | 1(9), 2(6), 4(6), 6(9) | 0.1111+0.1667+0.1667+0.1111 = 0.5556 | **1.0556** |
| **A–C** | 2(6), 3(11), 4(6), 5(11) | 0.1667+0.0909+0.1667+0.0909 = 0.5152 | **1.0152** |
| **A–D** | 1(9), 3(11), 5(11), 6(9) | 0.1111+0.0909+0.0909+0.1111 = 0.4040 | **0.9040** |

*Verified by recomputation (Python, all six tours and all six edges).*

**Interpretation.** A–B and C–D belong to both shortest tours and gain most; A–C and B–D are in one short and one long tour; A–D and B–C only in long tours and end up **below** their initial value. That is exactly the desired behaviour: after the cycle, the shortest-tour edges are more attractive even though a single ant cannot see the difference.

> **The slides' own practice exercise** (`AAI5.3example.pdf`) is the same game with two cycles, two ants (most-probable / least-probable edge), $\alpha=\beta=1$, admissible neighbours within 10 units, $\rho=0.5$ — do it once; it is the fastest way to internalise $\mathcal N_i^k$.

---

<a id="6-comparison-tables"></a>
## 6. Comparison tables

<a id="6-1-abc-shortest-path-vs-aco-tsp-ai52-slide-11-a-standard-exam-question"></a>
### 6.1 ABC (shortest path) vs. ACO (TSP) — AI52 slide 11, a standard exam question

| | ABC (shortest path) | ACO (TSP) |
|---|---|---|
| Relation pheromone/probability | probabilities **are** the pheromones (normalised) | pheromones are **separate** from probabilities (not normalised) |
| Effect of one ant | enforces its own path **and diminishes the others** (indirect evaporation) | enforces **its own path only** |
| Consequence | no separate evaporation phase needed | **separate evaporation phase is necessary** |
| Update timing | after **each single** ant | after a **batch** of several ants |
| Stored per | destination **and** next hop (per-node table) | edge (global view of the tour quality) |

<a id="6-2-ant-algorithms-vs-dijkstra-a"></a>
### 6.2 Ant algorithms vs. Dijkstra / A*

| | Ant algorithms | Dijkstra / A* |
|---|---|---|
| Optimality | none guaranteed (probabilistic heuristic) | exact (given nonnegative weights / admissible+monotone h) |
| Runtime | many iterations, slow convergence | polynomial, fast |
| Dynamic changes | adapt continuously, no restart | restart the computation |
| Knowledge needed | only local information, no global model | full graph with current weights |
| Suitable for | dynamic routing, NP-hard tour problems | static shortest path with known weights |

<a id="6-3-when-to-use-and-when-not-ai52-slide-19-exact-wording"></a>
### 6.3 When to use — and when not (AI52 slide 19, exact wording)

- **Navigation: only in the dynamic case** — "when rapid and unexpected changes matter".
- **Logistics: even in the static case** — "when the computation of the mathematically best solution is not feasible or not necessary".

---

<a id="7-recurring-exam-questions-with-model-answers"></a>
## 7. Recurring exam questions with model answers

> German originals quoted and translated. Task numbers follow the English papers; the German papers and the handwritten solution booklets number continuously across the whole exam.

<a id="q1-which-part-of-the-pheromone-table-is-relevant-when-an-ant-runs-from-a-to-f-let-the-ant-run-from-a-via-c-and-d-to-f-and-update-the-table-according-to-abc-with-delta-p-2-t-0-5-ws-2015-16-problem-8-6-ec"></a>
### Q1. "Which part of the pheromone table is relevant when an ant runs from A to F? Let the ant run from A via C and D to F and update the table according to ABC with \Delta P = 2/t + 0.5." (WS 2015/16, Problem 8, 6 EC)
**Answer.** Only the **row of the destination** (F) and, at each node the ant passes, the **column of the next hop it actually used** (at A: C; at C: D; at D: F). All other rows/columns are untouched; within the row, the used entry gets $+\Delta P$ and the row is renormalised by $1+\Delta P$.

<a id="q2-before-the-ant-s-start-all-directions-are-equally-advantageous-give-the-starting-pheromone-table-of-a-ws-2017-18-2018-19-ss-2021"></a>
### Q2. "Before the ant's start all directions are equally advantageous. Give the starting pheromone table of A." (WS 2017/18, 2018/19, SS 2021)
**Answer.** Every neighbour of A gets $1/\deg(A)$ in every row (4 neighbours ⇒ 0.25 each; 2 neighbours ⇒ 0.5 each). The marked solution writes exactly these fractions (e.g. $1/4,1/4,1/4,1/4$).

<a id="q3-ant-paul-runs-from-a-via-d-to-e-use-delta-p-7-t-2-and-update-the-table-of-a-ws-2018-19-problem-10-the-worked-example-of-4"></a>
### Q3. "Ant Paul runs from A via D to E. Use \Delta P = 7/t + 2 and update the table of A." (WS 2018/19, Problem 10 — the worked example of §4)
**Answer.** $t = t_{A,D}+t_{D,E} = 3+4 = 7$, $\Delta P = 3$; used entry $(0.25+3)/4 = 13/16$, the others $1/16$. Marked answer: $\frac{1}{16},\frac{13}{16},\frac{1}{16},\frac{1}{16}$.

<a id="q4-explain-how-the-routing-table-is-updated-by-abc-if-an-artificial-ant-takes-the-path-a-d-e-c1-6-c2-1-only-the-information-for-destination-e-ws-2025-26-task-10-6-ec"></a>
### Q4. "Explain how the routing table is updated by ABC if an artificial ant takes the path A, D, E (c_1=6, c_2=1; only the information for destination E)." (WS 2025/26, task 10, 6 EC)
*DE:* „Erklären Sie, wie die Routingtabelle nach dem ABC-Verfahren aktualisiert wird, wenn eine künstliche Ameise den Weg A,D,E nimmt … nur die Information zum Ziel E …"

**Answer.** In row E: $t = t_{A,D}+t_{D,E}$; $\Delta P = 6/t + 1$; the entry "via D" becomes $(P_{D}+\Delta P)/(1+\Delta P)$, the entries "via B", "via F" become $P/(1+\Delta P)$. Read $t_{A,D}$ and $t_{D,E}$ from the given graph — this is the only place where the numbers enter.

<a id="q5-which-path-does-the-first-ant-take-in-the-tsp-if-all-ants-start-at-a-initial-pheromones-are-constant-and-each-ant-always-takes-the-most-probable-direction-ws-2016-17-ws-2020-21"></a>
### Q5. "Which path does the first ant take in the TSP if all ants start at A, initial pheromones are constant, and each ant always takes the most probable direction?" (WS 2016/17, WS 2020/21)
**Answer.** With constant $\tau$, the probability $p^k_{ij}\propto \eta_{ij}^{\beta}$ is determined by the **distances alone** (for $\beta=1$: proportional to $1/d_{ij}$), so the first ant takes the **shortest available edge** at every node and never revisits a node — it builds the **greedy nearest-neighbour tour**, returning to A from the last node.

<a id="q6-after-the-update-of-that-one-ant-which-edges-have-a-higher-and-which-a-lower-pheromone-value-than-average-does-any-edge-have-a-higher-value-than-before-the-update-on-which-parameter-does-that-depend-ws-2016-17-ws-2020-21"></a>
### Q6. "After the update of that one ant, which edges have a higher and which a lower pheromone value than average? Does any edge have a higher value than before the update? On which parameter does that depend?" (WS 2016/17, WS 2020/21)
**Answer.** The edges of the ant's tour are reinforced ($+1/L$), all others lose pheromone by evaporation. Compared to the **average** after the update, the tour edges are higher and the rest lower. Compared to **before**, an edge is higher iff $1/L > \rho\,\tau_{ij}$ — i.e. it depends on the **evaporation rate** $\rho$ (and on the tour length $L$ and the initial value $\tau$).

<a id="q7-name-one-advantage-of-the-probabilistic-decisions-and-one-advantage-of-evaporation-in-ant-algorithms-ws-2023-24-task-14"></a>
### Q7. "Name one advantage of the probabilistic decisions and one advantage of evaporation in ant algorithms." (WS 2023/24, task 14)
*DE:* „Geben Sie jeweils einen Vorteil der … Probabilistik und Verdunstung an."

**Answer.** Probabilistic choice: **alternatives stay reachable** — the colony can still discover a better route, and it adapts to a changing environment (no premature commitment). Evaporation: **old/obsolete information disappears**, so a route that became bad (jam, closed road) can be abandoned; it also keeps pheromone values bounded.

<a id="q8-sketch-in-words-how-evaporation-is-practised-in-artificial-ant-algorithms-distinguish-between-methods-for-the-shortest-path-and-for-the-shortest-round-trip-ws-2023-24-task-14b"></a>
### Q8. "Sketch in words how evaporation is practised in artificial ant algorithms: distinguish between methods for the shortest path and for the shortest round trip." (WS 2023/24, task 14b)
**Answer.** **Shortest path (ABC):** there is no separate evaporation phase — each ant reduces all *other* entries of the row by the renormalisation $1/(1+\Delta P)$, which is an implicit evaporation of the alternatives. **TSP (ACO):** a separate evaporation phase $\tau \leftarrow (1-\rho)\tau$ on **all** edges before reinforcement, because each ant enforces only its own edges.

<a id="q9-why-are-ant-algorithms-in-practice-used-mainly-for-round-trip-problems-and-not-for-shortest-path-problems-although-nature-uses-them-for-the-latter-ws-2023-24-task-15"></a>
### Q9. "Why are ant algorithms in practice used mainly for round-trip problems and not for shortest-path problems, although nature uses them for the latter?" (WS 2023/24, task 15)
**Answer.** For shortest paths there are **exact, fast algorithms** (Dijkstra, A*) that work on a known graph; ants only pay off when the graph is *not* known/stable or changes faster than recomputation. For tours (TSP/VRP) the problem is **NP-hard**, so a good heuristic is the only practical option — even in the static case. (The lecture's rule: navigation only in the dynamic case, TSP even in the static case.)

<a id="q10-which-application-property-must-hold-for-ant-methods-to-have-any-advantage-over-dijkstra-a-what-disadvantages-do-they-have-in-any-case-why-are-they-used-for-tsp-anyway-ss-2022-task-9-same-as-ss-2025-task-14-and-ss-2026-task-9"></a>
### Q10. "Which application property must hold for ant methods to have any advantage over Dijkstra/A*? What disadvantages do they have in any case? Why are they used for TSP anyway?" (SS 2022, task 9; same as SS 2025 task 14 and SS 2026 task 9)
**Answer.** (a) The situation must be **dynamic / not fully known**: changing edge costs, no central computation, information only arriving locally. (b) **No optimality guarantee**, slow convergence, parameter tuning, probabilistic results, overhead of continuous ant traffic. (c) For TSP/VRP the problem is **NP-hard**, so there is no efficient exact alternative and a heuristic is justified even without dynamism.

<a id="q11-what-is-stored-in-the-pheromones-for-tour-planning-characterise-the-pheromones-relevant-for-a-specific-node-ws-2017-18-task-10a"></a>
### Q11. "What is stored in the pheromones for tour planning? Characterise the pheromones relevant for a specific node." (WS 2017/18, task 10a)
**Answer.** The pheromone $\tau_{ij}$ of an **edge** $(i,j)$ — how promising it was in previous tours to go directly from $i$ to $j$. For a node $i$ one stores the values of all its incident edges (plus the heuristic $\eta_{ij}=1/d_{ij}$); unlike ABC there is **no per-destination table** — the tour is a global object.

<a id="q12-why-is-the-use-of-ant-algorithms-more-promising-for-tour-planning-than-for-navigation-ws-2017-18-task-10b"></a>
### Q12. "Why is the use of ant algorithms more promising for tour planning than for navigation?" (WS 2017/18, task 10b)
**Answer.** Tour planning is **static and offline**: there is time for many iterations, and quality matters more than response time; the search space is huge (NP-hard), so a heuristic adds real value. Navigation needs an answer **immediately**, on a graph whose costs change constantly — exactly the case where exact shortest-path algorithms win as long as the graph is known.

<a id="q13-name-2-features-in-which-an-ant-method-for-the-shortest-round-trip-differs-from-one-for-the-shortest-path-ss-2026-task-8-also-ss-2023-task-12"></a>
### Q13. "Name 2 features in which an ant method for the shortest round trip differs from one for the shortest path." (SS 2026, task 8; also SS 2023 task 12)
**Answer.** Any two of: pheromone vs. probability handling (normalised tables per destination vs. separate edge pheromones); update after each ant vs. after a batch; implicit vs. explicit evaporation; per-destination tables vs. global tour values.

<a id="q14-if-every-ant-increases-the-pheromone-of-the-first-edge-it-used-how-are-good-and-bad-tours-distinguished-and-how-is-unbounded-growth-avoided-ss-2026-task-8b"></a>
### Q14. "If every ant increases the pheromone of the first edge it used, how are good and bad tours distinguished, and how is unbounded growth avoided?" (SS 2026, task 8b)
**Answer.** The reinforcement is **proportional to the tour quality** ($1/L$): a shorter tour deposits more on each of its edges, so good tours win. Growth is bounded by the **evaporation** $(1-\rho)\tau$, which removes a fixed fraction every cycle, so values converge to a fixed point instead of growing linearly.

---

<a id="8-traps-and-true-false-drills"></a>
## 8. Traps and true/false drills

| Statement | Verdict | Reason |
|---|---|---|
| In ACO the pheromone values are the probabilities | **False** | that is ABC; ACO keeps them separate and computes $p$ via $\tau^\alpha\eta^\beta$ |
| In ABC an ant also lowers the alternatives explicitly | **True** | indirectly, by the renormalisation $1/(1+\Delta P)$ |
| ACO updates pheromones after each ant | **False** | after the whole batch (cycle) |
| Evaporation is needed in ACO because ants only reinforce their own edges | **True** | otherwise unused edges never decay |
| $\eta_{ij}=1/d_{ij}$ grows with distance | **False** | it shrinks — closer is better |
| $\rho=1$ means no evaporation | **False** | $\rho=1$ removes everything ($\tau\leftarrow 0$) |
| A larger $\alpha$ weights experience more, larger $\beta$ weights distance more | **True** | |
| Elite ants are a random subset | **False** | they are the ants with the best tour lengths |
| Nearest-neighbour lists improve the solution quality | **Not directly** | they make the choice feasible/faster for big instances |
| Ant algorithms guarantee the optimal tour for small instances | **False** | no guarantee, even if they often find it |
| VRP is a special case of TSP | **False** | VRP generalises TSP (several tours, one per truck) |
| In (C)VRP the number of trucks is usually minimised with priority over total time | **True** | slide 17 |
| For static shortest paths ants are the method of choice | **False** | Dijkstra/A* are exact and faster; ants pay off when the situation is dynamic/unknown |
| An ant's "memory" is the pheromone table | **Half true** | the table is the colony's memory; the individual ant also stores the visited nodes (and its path for the backward phase) |

---

<a id="9-one-page-recall-sheet"></a>
## 9. One-page recall sheet

- **Dynamic routing:** costs change; optimal on-board computation infeasible; Google (2013) computed for the normal situation and only adapted the forecast.
- **Nature:** pheromone proportional choice at junctions; same path back; different pheromone types per direction.
- **ABC:** per-node routing table (rows = destinations, columns = next hop), row sums to 1; forward ant chooses, backward ant updates; $\Delta P=c_1/t+c_2$ with $t$ = time of the **whole remaining path**; used entry $(P+\Delta P)/(1+\Delta P)$, others $P/(1+\Delta P)$; update after **each** ant.
- **ACO/TSP:** init uniform $\tau$, $m\gg n$; $p\propto\tau^\alpha\eta^\beta$; evaporation $(1-\rho)\tau$; reinforcement $1/L$ per used edge, summed over the batch; elite ants; nearest-neighbour lists.
- **TSP is NP-complete**; **VRP = several TSPs**; CVRP adds capacity; time windows add intervals; minimise trucks first.
- **ABC vs ACO in one line:** probabilities = pheromones and per-ant update (ABC) vs separate pheromones, batch update and explicit evaporation (ACO).
- **When:** navigation only dynamic; logistics even static when the optimum is infeasible or unnecessary.

---

<a id="sources"></a>
## Sources

- `WS25/class slides/AI5.1.pdf` — slides 1–17 (dynamic routing, ABC, tables, worked example)
- `WS25/class slides/AI5.2.pdf` — slides 1–19 (TSP with ACO, comparison to ABC, VRP, lessons learnt)
- `WS25/class slides/WS2024/AAI5.1.pdf`, `AAI5.2.pdf`, `AAI5.3.pdf`, `AAI5.3example.pdf` — content-identical older variants; `AAI5.3` adds the FH Wedel applications (oil/gas delivery, TIS, e-fleet, map labelling) and the two-cycle practice exercise
- `WS25/class slides/AISummary_1.pdf` — chapter 5 (official scope; states that `AI5.1ext` is not exam-relevant)
- `Ref/SwarmIntelligenceSystemsTeodorovic.pdf` — background on swarm intelligence (reference, not slides; not used for any claim in this note)
- `Ref/Iwanowski Walther Dynamic Road Navigation preprint 2009.pdf` — the FH Wedel road-navigation application (reference, not slides)
- Exams: `finalexamAAI2015WSeng` (ABC table), `2016WSeng` (TSP first ant), `2017WSeng` (ABC + what pheromones store), `2018WSeng` (ABC Paul — worked example A), `2019SSeng` (TSP with $\tau_0=2$), `2019WSeng` (routing table), `2020WSeng` (TSP first ant), `2021SSeng` (ABC table), `2021WSeng` (few ants / ABC vs TSP), `2022SSeng` (advantage condition + probability formula), `AI2022WSeng` (ABC G→D→E), `2023SSeng` (ordering edges by probability), `2023WSeng` (probabilistic + evaporation), `2024WSeng` (ABC table), `2025SSeng` (six tours — worked example B), `FinalExamAI2025WS`, `KlausurAI2025WS` (ABC A,D,E), `KlausurKI2026SS` (differences, growth)
- Answers cross-checked against the handwritten solution booklets `LsgKlausur*.pdf` (rendered and read): 2018WS (ABC "Paul" task — the numbers in §4 are identical to the marked page)
- Numeric checks: ABC increment and normalisation, and the six-tour ACO cycle, **recomputed** (Python); the ABC result matches the marked solution, the ACO cycle follows the lecture formula exactly (the exam explicitly allows any length-based formula, so state yours)
- Images: `attachments/AI51-slide11/16.png`, `attachments/AI52-slide07/10.png`

> Task numbers follow the English papers; the German papers and the handwritten solution booklets number continuously across the whole exam.

Related: [AI Final Exam – Study Guide](exam-prep.md) · [04. Knowledge-Based Systems](04-knowledge-based-systems.md) · [06. Machine Learning Foundations](06-machine-learning-foundations.md)
