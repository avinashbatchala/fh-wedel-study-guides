> **Scope:** constraint satisfaction problems (CSP), search graphs and trees, uninformed and informed search (BFS, DFS, best-first), Dijkstra, A*, admissibility and monotonicity, pruning (partial testing, forward checking), local optimisation (min-conflicts, tabu list, simulated annealing), 8-queens.
>
> **Sources:** `AI3.pdf` (37 slides), `AI3GraphSlides.pdf` (3 slides with the exam graphs), `AAI3.pdf` (WS 2024, 39 slides), `AAI3GraphExamples.pdf`, `AISummary_1.pdf` (chapter 3), exams 2015–2026.
>
> **Exam weight:** this is the biggest chapter of Part 1 — 2 to 9 points in **every** exam, usually 2–3 tasks: one graph search, one A*/Dijkstra, one CSP/N-queens.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| Topic | Slides | Exams |
|---|---|---|
| Why "all problem solvers search" | AI3 2–3 | — |
| CSP definition, scheduling, TSP, shortest path | AI3 4–7, 10 | 2021SS, 2024SS, 2025SS |
| Search graphs vs. trees, 2 search methods | AI3 8–9, 29 | 2019SS, 2025WS |
| BFS / DFS / bounded DFS / best-first, complexity | AI3 11–15 | 2017, 2018, 2021WS, 2023WS, 2026SS |
| Dijkstra | AI3 16–17 | 2018, 2020WS, 2021WS, 2022SS, 2024SS, 2025SS |
| A*, admissibility, monotonicity | AI3 18–24 | 2015, 2019SS, 2020WS, 2021WS, 2023SS, 2023WS, 2024WS, 2025WS, 2026SS |
| Pruning: partial testing, forward checking | AI3 25–28 | 2019SS, 2021SS, 2023WS, 2025SS, 2025WS |
| Min-conflicts, tabu, simulated annealing | AI3 30–37 | 2025WS |

---

<a id="1-the-one-sentence-the-chapter-is-built-on"></a>
## 1. The one sentence the chapter is built on

> **"All problem solvers search."** (AI3 slide 2)

A knowledge-based system has a **problem solving component**. If the knowledge is rule-based (Prolog, an expert system's rule network), this component almost always has to solve a **satisfiability problem over constraints of the knowledge base** — i.e. it searches for an assignment of values that makes the rules true.

**Intuition.** Even a deductive engine has no formula for "the answer"; it walks through possibilities until the constraints are satisfied. Prolog is the purest demonstration: SLD resolution is a depth-first search with backtracking (chapter 02).

**Analogy.** A detective does not compute the culprit — she searches the space of suspects, discarding those inconsistent with the evidence. The evidence is the constraint set; the search tree is her list of hypotheses.

**Why this matters for AI (link to chapter 01):** the problems are **NP-hard or not formalisable**, so there is no polynomial algorithm; therefore the only lever is *how cleverly you search*.

---

<a id="2-constraint-satisfaction-problem-csp"></a>
## 2. Constraint Satisfaction Problem (CSP)

<a id="2-1-formal-definition-ai3-slide-7-learn-verbatim"></a>
### 2.1 Formal definition (AI3 slide 7 — learn verbatim)

> **Definition (CSP).** A constraint satisfaction problem is specified by
> 1. a set of **variables** $X_1,\dots,X_n$,
> 2. **domains of definition** $D_1,\dots,D_n$ (the admissible values of each variable),
> 3. **constraints**: relations between variables, either **strict** (must hold) or **soft** (may be violated) — normally equations and inequalities,
> 4. an **optimisation criterion**: normally a real-valued function on the variables that has to be minimised or maximised.

> **Definition (valid solution).** An assignment of values to **all** variables such that **all strict constraints** are satisfied.

> **Definition (optimal solution).** A valid solution that optimises the optimisation criterion.

> **Definition (constraint solver).** A program that finds a valid or even optimal solution for a given CSP automatically.

**Intuition.** A CSP separates the *problem* (what is allowed, what is desirable) from the *method* (how to find a value assignment). The strict constraints carve out the feasible region; the optimisation function picks a point in it.

**Analogy.** Packing a suitcase: strict constraints = "total weight ≤ 23 kg, no liquids over 100 ml"; soft constraints = "I'd rather not check a bag"; optimisation = "maximise the number of useful items". The solver is the traveller who repacks.

<a id="2-2-three-csp-applications-that-the-exam-uses-over-and-over"></a>
### 2.2 Three CSP applications that the exam uses over and over

**(a) Class scheduling / timetabling (AI3 slide 4).**

Given finite sets $C$ (courses), $R$ (rooms), $T$ (time slots): find an **injective (one-to-one)** function

$$f : C \to R \times T .$$

- **Strict constraints:** certain courses must not take place at the same time; for some courses certain slots are forbidden; for some courses certain rooms are forbidden; room capacity must suffice.
- **Soft constraints:** some courses *should* not be at certain times; some should be successive; some should not be on the same day.
- **Optimisation:** fewest soft violations; fewest free periods for a study programme; most uniform distribution over the days.

**(b) Travelling Salesman Problem (TSP, AI3 slide 5).** Given a graph with node set $V$ and weighted edges: find a round trip that reaches **each node at least once**, using only graph edges. Strict: only graph edges. Optimise: **minimise total edge cost**. Logistics generalisation: capacity restrictions (→ CVRP), delivery **time windows**; soft: edges to avoid, unfavourable time windows.

**(c) Shortest path (AI3 slide 6).** Given a weighted graph and two nodes $S,T$: find a path from $S$ to $T$ using only graph edges, minimising total edge cost. Transport generalisation: costs depend on time of day; travellers have individual constraints (edges unusable or weighted differently); soft: avoid certain edges, unfavourable time windows.

**Why all three are AI problems.** TSP and timetabling are NP-hard; the transport variants have soft, non-formalisable criteria. Shortest path *is* polynomial (Dijkstra) — which is exactly why the lecture uses it as the **special case** where the worst case is good (§5), and contrasts it with the general case (§4.4).

<a id="2-3-worked-exam-question-formalise-a-timetable-ss-2024-task-3"></a>
### 2.3 Worked exam question: formalise a timetable (SS 2024, task 3)

*DE:* „Formulieren Sie die erforderlichen Nebenbedingungen mit Hilfe von Ungleichungen (≠) … Warum muss f als solches injektiv sein?"

**Given.** Courses $C=\{C1..C5\}$; P1 teaches C1,C2; P2 teaches C3,C4; P3 teaches C5. Programmes: S1,S2 attend C1,C3; S3,S4 attend C2,C5; S5 attends C4. Students: S1=30, S2=40, S3=50, S4=60, S5=70. Times $T=\{T1,T2,T3\}$, rooms $R=\{R1(120), R2(80)\}$. Functions $t:C\to T$, $r:C\to R$, $f(x)=(t(x),r(x))$.

**Hard constraints.**

1. *A teacher cannot be in two rooms at the same time:*
 $t(C1) \ne t(C2)$, $t(C3) \ne t(C4)$.
2. *Two courses attended by the same programme must not clash:*
 $t(C1) \ne t(C3)$ (S1,S2), $t(C2) \ne t(C5)$ (S3,S4). (C4 is only attended by S5, so nothing here.)
3. *Room capacity:* a course needs 70 seats (C1: 30+40), 70 (C3), 110 (C2: 50+60), 110 (C5), 70 (C4). Hence
 $\mathrm{cap}(r(C2)) \ge 110 \Rightarrow r(C2)=R1$, same for C5; for C1, C3, C4 both rooms suffice.
4. *At most one course per room per slot* — this is exactly what injectivity of $f$ says:
 for $x \ne y$: $t(x)\ne t(y) \lor r(x)\ne r(y)$.

**Soft constraint (any one).** Marked answer for SS 2024: "Prof. P1 does not want to teach at T1" → $t(C1)\ne T1$, $t(C2)\ne T2$. Other acceptable ones: "C1 and C3 should not be on the same day"; "C4 should follow C2"; "the courses of one programme should be spread over different days".

**Why $f$ must be injective; are $t,r$ injective?** Because each room can host only one course at a time: two different courses may not share the same (room, slot) pair. The **component functions need not be injective**: two courses may run in the *same slot in different rooms* ($t$ equal, $r$ different), and one room may host *different courses in different slots* ($r$ equal, $t$ different). Injectivity of $f$ is precisely "no pair repeats", not "no time and no room repeats".

**The SS 2021 variant** (5 classes DM, AI (Iw), SM (GB), DS, Rob (UH); rooms HS1, HS2; slots T1–T4) is the same construction: $t:C\to T$, $r:C\to R$, hard constraints $t(DM)\ne t(AI)$, $t(DS)\ne t(Rob)$ and $\forall x\ne y:\ t(x)\ne t(y) \lor r(x)\ne r(y)$.

<a id="2-4-why-timetabling-needs-ai-at-all-ss-2025-task-5"></a>
### 2.4 Why timetabling needs AI at all (SS 2025, task 5)

Give **at least two**:
1. It is a **combinatorial NP-hard** optimisation problem — exact methods explode for realistic sizes.
2. It has **soft criteria and preferences** that cannot be expressed in a closed mathematical objective (fairness, "nicer" slots).
3. Requirements are **incomplete and change dynamically** (new courses, rooms blocked) → a repair strategy is needed.
4. Many **heterogeneous constraints** (teachers, programmes, capacities, equipment) that are easier to state declaratively than to encode in an algorithm.

Which AI methods then? A **constraint solver** on the CSP: backtracking (systematic enumeration), **partial testing / forward checking** as pruning, **min-conflicts**, **tabu list**, **simulated annealing** — plus ant algorithms or evolutionary methods for the optimisation part.

---

<a id="3-search-graphs-and-search-trees-ai3-slides-89"></a>
## 3. Search graphs and search trees (AI3 slides 8–9)

<a id="3-1-the-first-search-method-partial-solutions"></a>
### 3.1 The first search method (partial solutions)

> **Definition (search graph, method 1).**
> - **Node** = state in the search domain; here a state is an **assignment of values to variables**, and every state has an **evaluation**.
> - **Edge** = transition into a **subsequent state**, usually feasible in one direction only; a subsequent state assigns a value to **one new variable** and keeps the values of the variables already assigned.
> - **Initial node** = the initial state, always unique: **no variable has a value**.
> - **Final node** = a wanted final state; a final node is one where **all specified variables have admissible values**. Several final nodes are admissible.

> **Definition (expansion).** Computing all subsequent (adjacent) nodes of a node.

**Search goals:** (1) find *some* solution or prove none exists; (2) find further solutions or prove there are none; (3) find *all* solutions; (4) find an *optimal* solution or at least a rather good one.

**Search strategies differ in exactly one decision: which node is expanded next.**

Special case: the search graph is a **search tree** — then the path from the initial node to each final node is unique.

**Intuition.** Each level of the tree fixes one more variable. A path from the root to a leaf is a complete candidate solution; a prefix is a partial solution.

![AI3Graph01.png](attachments/AI3Graph01.png)

*(Class example from `AI3GraphSlides.pdf`: find any path A→E, find the shortest path H→D — this is the graph of §5.2/§6.4 — and compute a TSP round trip. The homework graph in `AI3Graph02.png` is the same type.)*

**Analogy.** Filling a sudoku cell by cell: every pencil mark you commit to is a step down the tree; erasing is backtracking.

<a id="3-2-the-second-search-method-global-improvement"></a>
### 3.2 The second search method (global improvement)

> **Definition (search graph, method 2 — systematic improvement).**
> - **State** = an assignment of values to **all** variables (not all of them need be admissible).
> - **Edge** = transition to an **adjacent state**: new values for certain variables, all others unchanged; usually feasible in **both** directions.
> - **Initial node** = any assignment, or the result of a starting heuristic.
> - **Final node** = no adjacent state has a better evaluation (or some heuristic bound is reached).

**This distinction is exam material.** Method 1 builds a solution from scratch and *must backtrack*; method 2 starts from a complete (possibly bad) solution and *repairs* it. That is why the pruning techniques (§7) belong to method 1, while min-conflicts, tabu and annealing (§8) belong to method 2.

---

<a id="4-uninformed-blind-search-ai3-slides-1115"></a>
## 4. Uninformed (blind) search (AI3 slides 11–15)

> **Definition (uninformed search).** No information about promising directions exists; the target is recognised only on arrival.

**Systematic strategies:** breadth-first, depth-first, best-first.

<a id="4-1-breadth-first-search-bfs"></a>
### 4.1 Breadth-first search (BFS)

Expand level by level: all nodes at depth $d$ before any node at depth $d+1$.

- **Problem size** = depth of the search tree.
- **Exponential time and space** (the whole frontier is kept).
- Slide verdict: "for AI search procedures not relevant in most cases".
- **Guarantee:** finds a solution with the **fewest edges** (shallowest), if one exists.

<a id="4-2-depth-first-search-dfs"></a>
### 4.2 Depth-first search (DFS)

Always expand the most recently generated node; only when it is exhausted take the next sibling.

- **Exponential time**, **linear space** ($O(b\cdot d)$: only the current path plus siblings).
- Slide verdict: **"the normal case for standard AI procedures"**.
- No optimality, no shortest-path guarantee.

<a id="4-3-bounded-depth-first-search-iterative-deepening"></a>
### 4.3 Bounded depth-first search (iterative deepening)

DFS with a **depth limit**; if it fails, **increase the limit and restart** the DFS from the root.

**Why:** it keeps the linear memory of DFS but gains the completeness/shallowest guarantee of BFS. **This is the answer to "by which modification can the DFS disadvantage be removed?"**

<a id="4-4-best-first-search-bestensuche"></a>
### 4.4 Best-first search (bestensuche)

- Additional information: an **evaluation label** for each node.
- Strategy: always expand the node with the **best evaluation**.
- "Mixture of depth-first and breadth-first".
- **Worst case: exponential time and space** (no better than BFS).
- With good evaluation functions the **average case** is much better.
- For special problems even the worst case is much better: **shortest path → Dijkstra**, *quadratic time and linear space* in the number of nodes.

<a id="4-5-complexity-table-memorise-asked-4"></a>
### 4.5 Complexity table (memorise — asked 4×)

| Strategy | Time (worst case) | Space (worst case) | Measure of problem size |
|---|---|---|---|
| Breadth-first | $O(b^d)$, exponential | $O(b^d)$, **exponential** | depth $d$ of the search tree |
| Depth-first | $O(b^d)$, exponential | $O(b\cdot d)$, **linear** | depth $d$ |
| Bounded DFS | $O(b^d)$ (repeats levels) | $O(b\cdot d)$ | depth limit |
| Best-first | exponential | exponential | depth of the tree |
| Dijkstra (best-first special case) | $O(n^2)$, quadratic | $O(n)$, linear | **number of nodes** $n$ |

($b$ = branching factor; the exam accepts "exponential" / "linear" with the correct measure.)

**Which uses least memory?** DFS, linear in the depth.

<a id="4-6-infinite-search-spaces-the-dfs-trap-2017-2018-2021ws-2023ws"></a>
### 4.6 Infinite search spaces — the DFS trap (2017, 2018, 2021WS, 2023WS)

**Disadvantage of DFS vs. BFS:** in an **infinite** (or cyclic) search space DFS can descend forever down one branch and **never come back** to try a shallow solution — it does not terminate although a solution exists.

**Fix:** **bounded (iterative deepening) depth-first search** — limit the depth, and if nothing is found increase the limit and restart. (Cycle detection / a visited list also helps in graphs.)

**This is also the answer to "which method behaves worse with infinite search spaces":** DFS; the unfavourable case is an infinite branch, on which DFS runs forever (or until the stack overflows).

---

<a id="5-dijkstra-s-algorithm-ai3-slides-1617"></a>
## 5. Dijkstra's algorithm (AI3 slides 16–17)

<a id="5-1-formal-statement"></a>
### 5.1 Formal statement

**Input:** graph with node set $V$, edges with a **weight function** $\text{length}(u,v) \ge 0$, start $S$, target $T$.

> **Requirement:** all edge lengths are **nonnegative**.

**Sets:** `Done` (finally settled nodes) and `YetToCompute` (open set).

```
Put S into Done, distance(S) := 0.
Put all other nodes into YetToCompute.
For each neighbour N of S: distance(N) := length(S,N);  all others: distance(N) := ∞.
Repeat:
    choose V from YetToCompute with minimal distance(V) and move it to Done.
    for each neighbour N of V still in YetToCompute:
        distance(N) := min{ distance(N), distance(V) + length(V,N) }
until V = T.
```

> **Proposition.** The algorithm expands exactly all nodes whose path length to them is **shorter than the path length to $T$**.

Because all weights are nonnegative, once a node is in `Done` its distance is final — this is the correctness argument and the reason a negative edge would destroy the algorithm.

**Complexity:** quadratic time, linear space in the number of nodes $n$.

<a id="5-2-worked-class-example-ai3-slides-17-and-22-the-graph-is-the-exam-graph"></a>
### 5.2 Worked class example (AI3 slides 17 and 22 — the graph is the exam graph)

![AI3-slide17.png](attachments/AI3-slide17.png)

Edges: A–B 4, A–H 5, A–G 10, B–H 2, B–C 7, C–H 1, C–D 13, G–H 6, G–F 5, F–H 9, F–D 4, F–E 5, D–E 1. Start **H**, target **D**. *(In the class-example slide `AI3Graph01.png` the edge G–F is labelled 3 instead of 5; no result changes, because F is reached optimally via H–F = 9 either way.)*

| Step | `Done` after the step | distances (A, B, C, G, F, E, D) |
|---|---|---|
| init | H | 5, 2, 1, 6, 9, ∞, ∞ |
| 1 | H, **C** | 5, 2, 1, 6, 9, ∞, **14** (via C) |
| 2 | H, C, **B** | 5, 2, 1, 6, 9, ∞, 14 |
| 3 | H, C, B, **A** | 5, 2, 1, 6, 9, ∞, 14 |
| 4 | …, **G** | 5, 2, 1, 6, 9, ∞, 14 |
| 5 | …, **F** | 5, 2, 1, 6, 9, **14** (via F), **13** (via F) |
| 6 | …, **D** = target, stop | — |

Shortest path: **H → F → D = 13**. (C's 14 is never used, although C was settled first — this is the classic illustration that the *settling order* is not the path order.)

<a id="5-3-the-exam-sub-question-which-information-is-not-needed-for-dijkstra"></a>
### 5.3 The exam sub-question "which information is not needed for Dijkstra?"

**Answer:** the **heuristic estimates** $h$ at the nodes. Dijkstra needs only the edge lengths. That is also why Dijkstra is an **uninformed (blind)** strategy, while A* is informed; formally, Dijkstra is the special case of **best-first search** with evaluation $f=g$ (i.e. $h\equiv 0$).

<a id="5-4-how-much-worse-is-dijkstra-than-a-in-the-worst-case-for-general-graphs"></a>
### 5.4 "How much worse is Dijkstra than A* in the worst case for general graphs?"

**The expected answer is: not worse at all.** With $h \equiv 0$ A* *is* Dijkstra, so A*'s worst case cannot be better than Dijkstra's — in the search-tree measure both are exponential in the depth, in the node measure both are $O(n^2)$. A statement like "Dijkstra is worse by a factor $k$" is therefore impossible. The advantage of A* is not asymptotic but in the **number of expanded nodes**: A* only expands nodes with $g+h <$ optimal length, a subset of Dijkstra's set; with a good (admissible, monotone) heuristic this can be an enormous, in the best case exponential, saving.

**The HVV question (SS 2022).** Start either at Hamburg Hbf or at S Wedel; the ride takes 43 min both ways.
- **Fewer nodes expanded by Dijkstra:** starting at **S Wedel**. Dijkstra expands every node closer than 43 min to the start; the suburban surroundings of Wedel contain far fewer stations than the dense city centre around the Hbf.
- **Bigger A*/Dijkstra difference:** starting at the **Hbf**, because the heuristic (straight-line/remaining travel time) prunes almost the whole dense ball that Dijkstra would have to settle.

---

<a id="6-a-ai3-slides-1824"></a>
## 6. A* (AI3 slides 18–24)

<a id="6-1-the-heuristic"></a>
### 6.1 The heuristic

> **Definition (heuristic evaluation function).** $h(u)$ estimates the real remaining distance $d_T(u)$ from $u$ to the target $T$. It must be **easily computable** and **accurate enough not to lead the search to the wrong target**. $h(u) \ge 0$, and the **smaller the value the closer the target**.

<a id="6-2-two-variants-of-using-it-slides-1819"></a>
### 6.2 Two variants of using it (slides 18–19)

- **Hill climbing:** informed add-on to DFS or BFS — among the candidates expand the node with the best heuristic value; on backtracking take the next best. **Main problem: long stalls in local maxima.**
- **Optimistic hill climbing:** expand only the best-valued node and **omit backtracking** — if the heuristic was wrong, the best solution is never found. **Main problem: getting stuck in local maxima** (no way out at all).

<a id="6-3-a-the-algorithm"></a>
### 6.3 A* — the algorithm

> **A\*** = informed add-on to **best-first search**: expand the node with the minimal **estimated total**
>
> $$f(u) = g(u) + h(u),$$
>
> where $g(u)$ is the best path length found so far to $u$.

**Requirements:** edge lengths nonnegative, and for the heuristic $h_T$ estimating the distance to target $T$:

> **Admissibility:** $h_T(u) \le d_T(u)$ — never overestimates (optimistic).
> **Monotonicity (consistency):** $h_T(u) \le h_T(v) + \text{length}(u,v)$ — the estimate may not drop faster along an edge than the edge is long (triangle inequality).

```
Put S in Done, distance(S) := 0.
Neighbours N of S: distance(N) := length(S,N);
                   estimatedTotal(N) := distance(N) + hT(N);
all others: distance := ∞, estimatedTotal := ∞.
Repeat:
    choose V from YetToCompute with minimal estimatedTotal(V); move to Done.
    update neighbours N of V still in YetToCompute:
        distance(N) := min{distance(N), distance(V) + length(V,N)}
        estimatedTotal(N) := distance(N) + hT(N)   (if an update occurred)
until V = T.
```

> **Proposition.** A* expands all nodes whose estimated total is shorter than the optimal total to $T$.

**Why admissibility matters:** if $h$ overestimates, a node on the true shortest path can look worse than a node on a longer path and be expanded later (or never) → the found path need not be shortest.

**Why monotonicity matters:** with monotonicity, the $f$-values along any path are non-decreasing, so **the first time a node is taken into `Done` its distance is final** — no re-opening is needed. Without it, a shorter path to an already-`Done` node can be discovered later; the algorithm does not look back and **returns a non-optimal path**.

![AI3-slide23.png](attachments/AI3-slide23.png)

**Repair if monotonicity is dropped but admissibility kept (slide 24):** update neighbours **in `Done` as well** and, if an update occurs, **shift the node back from `Done` to `YetToCompute`**. Then A* remains correct, at the price of re-expansions.

<a id="6-4-worked-class-example-a-with-the-same-graph"></a>
### 6.4 Worked class example (A* with the same graph)

![AI3-slide22.png](attachments/AI3-slide22.png)

Heuristics: A(10), B(7), C(4), D(0), E(1), F(3), G(8). Start **H**, target **D**.

| Step | `Done` | labels (distance from H, estimated total) |
|---|---|---|
| init | H | A(5, 15), B(2, 9), C(1, 5), G(6, 14), F(9, 12) |
| 1 | H, **C** | D(14, 14) |
| 2 | …, **B** | (A stays 5, 15) |
| 3 | …, **F** | D(13, 13), E(14, 15) |
| 4 | …, **D** = target | stop |

Only **C, B, F, D** are expanded — G(6, 14) and A(5, 15) are **never** touched because their estimated total already exceeds 13. Dijkstra needed A and G as well. That difference is *the* answer to "demonstrate the difference between Dijkstra and A*": same shortest path (H→F→D = 13), different `Done` sets.

![AI3-slide21.png](attachments/AI3-slide21.png)

<a id="6-5-the-four-exam-manipulations-a-whole-family-of-questions"></a>
### 6.5 The four exam manipulations (a whole family of questions)

The papers almost always ask you to edit the **h values** (never the edge costs):

| Task | How to do it |
|---|---|
| Make $h$ **non-admissible** but still monotone | raise one $h$ above its true distance to $T$, but keep $h(u) \le h(v) + c(u,v)$ for every edge — easiest on a node whose true distance is large and whose neighbours' h are large too |
| Make $h$ **admissible but non-monotone** | lower the $h$ of a **successor** sharply, so that $h(u) > h(v) + c(u,v)$ for that edge, while still $h \le d$ everywhere |
| Make $h$ **neither** | combine both: raise $h$ of a node on the optimal path above its true distance |
| $h$ admissible but monotonicity violated → what does A* return? | a path that is **not** shortest; the node on the true shortest path was already in `Done` and never re-opened |

**Check recipe:** compute all true distances to $T$ (reverse Dijkstra). Admissibility: compare column by column. Monotonicity: test **every edge** $(u,v)$ with $h(u) \le h(v) + c(u,v)$ — one violated edge is enough.

**SS 2026 version:** A* returns a wrong "shortest" path, and you must state *which property is violated at which place* — the answer is monotonicity, at the edge where the inequality fails, which is exactly why the good node was closed too early.

<a id="6-6-a-and-dfs-bfs-in-one-line-each"></a>
### 6.6 A* and DFS/BFS in one line each

- **Best-first is not necessarily informed:** Dijkstra is a best-first search with $f=g$ and no heuristic.
- **An informed strategy need not be best-first:** hill climbing is informed but expands the best *local* candidate — with backtracking it is an add-on to DFS/BFS, and the optimistic variant does not even maintain an open set.
- **Hill climbing to fix BFS/DFS on a hop-count question (SS 2026):** attach heuristic values that decrease along the desired fewest-edges path; then the "other" procedure expands the right neighbours first. (The exam accepts any values that make the target path the locally best one.)

---

<a id="7-pruning-the-search-space-method-1"></a>
## 7. Pruning the search space (method 1)

![AI3-slide25.png](attachments/AI3-slide25.png)

Any such strategy must **backtrack** when no solution can be found with the current assignments — the point is to avoid backtracking only after **all** variables have been assigned.

<a id="7-1-complete-testing-no-pruning"></a>
### 7.1 Complete testing (no pruning)

Test validity only when **all** variables have a value. Correct, but explores the full tree — exponential in the number of variables, no early detection.

<a id="7-2-partial-testing"></a>
### 7.2 Partial testing

> **Definition.** Test only those constraints **all of whose variables already have values**. A state in which such a constraint is violated is not expanded but traced back.

**Intuition.** Detect a contradiction at the moment it becomes provable — not earlier, not later.

**Analogy.** Checking a shopping list item by item while you pack, instead of loading the car and driving to the checkout.

<a id="7-3-forward-checking"></a>
### 7.3 Forward checking

> **Definition.** After each assignment, **reduce the domains of the unassigned variables** so that a future assignment still has a chance to be feasible. **Trace back as soon as a domain becomes empty.**

**Intuition.** Partial testing only looks at the past (constraints already fully assigned); forward checking looks at the **future** (which values are still possible). It detects dead ends **earlier**, at the column where the last candidate disappears.

**Analogy.** Chess: before moving, check whether the move leaves your king with *any* legal square. You do not wait until the opponent actually checks you.

<a id="7-4-the-three-8-queens-programs-slides-2628-same-problem-three-levels-of-pruning"></a>
### 7.4 The three 8-queens programs (slides 26–28) — same problem, three levels of pruning

The problem: place 8 queens on an 8×8 board so that no two share a row, a column or a diagonal. In the Prolog programs the column is the list position, the row is the value.

**(1) No pruning at all (`queens2`, slide 26):** generate **all permutations** of the rows and test admissibility **afterwards** → $8! = 40320$ candidates. Testing only at the end is complete testing.

**(2) Partial testing (`queens1`, slide 27):** build the placement queen by queen and test each new queen against the already placed ones (`conflictFree`); violations are detected immediately.

**(3) Forward checking (`queens3`, slide 28):** carry three **domains** as lists — rows (`DomainY`), the difference $X-Y$ (`DomainU`), the sum $X+Y$ (`DomainV`) — and *delete* the value used by each new queen from every domain. An empty domain means dead end.

![AI3-slide28.png](attachments/AI3-slide28.png)

**Why the $X-Y$ and $X+Y$ domains encode the diagonals:** two queens $(X,Y)$ and $(X',Y')$ share a diagonal iff $X-Y = X'-Y'$ (anti-diagonal) or $X+Y = X'+Y'$ (main diagonal). Forbidding both values therefore forbids both diagonals — the entire forward check is a `del` on three lists.

<a id="7-5-the-recurring-n-queens-exam-question-2021ss-2023ws-2025ss-2025ws"></a>
### 7.5 The recurring N-queens exam question (2021SS, 2023WS, 2025SS, 2025WS)

Setup: columns are filled 1→8, one queen per column; a partial placement is conflict-free but **cannot be extended** because some later column has no feasible square.

1. **How does forward checking find out?** After the last placed queen it recomputes the candidate sets of all still-empty columns; the first one that becomes **empty** proves there is no completion. State the **column** in which that happens.
2. **What is different with partial testing?** It only checks constraints among queens **already placed**; the partial assignment stays "perfectly valid", so it continues and only discovers the dead end when it tries to **place a queen in the empty column** — i.e. **later**, after assigning the intermediate columns. The number of explored nodes is therefore larger.
3. **What is the next action after the dead end?** Backtrack to the most recent choice point (the last placed queen) and try its **next** value; if all are exhausted, go one column further back.

**Exam-answer template:** "Forward checking detects at column $k$ that the domain of column $k{+}1$ (or a later one) is empty, because every row is excluded by one of the placed queens (row, or diagonal $X\pm Y$). Partial testing would detect it only when it tries to fill column $k{+}1$ itself, after having assigned columns in between; thus FC prunes the subtree and saves exactly those intermediate assignments."

---

<a id="8-local-search-systematic-improvement-method-2"></a>
## 8. Local search / systematic improvement (method 2)

<a id="8-1-min-conflicts-slide-30"></a>
### 8.1 Min-conflicts (slide 30)

**Idea:**
1. Start with an **arbitrary assignment** of values (valid or not).
2. Assign new values for certain variables so that the new assignment has **fewer conflicts** than the old one.

**Advantages:** good runtime behaviour in practice; it is a **repair strategy**, so if the world changes dynamically you repair instead of re-planning from scratch.

**Disadvantages:** gets stuck in **local minima**; countermeasures: **random walk**, **tabu list**.

**Analogy.** Seating guests at a wedding: start with any plan, then keep moving the one guest who causes most trouble until nobody complains. Fast, but you can end in a seating that is locally optimal and globally bad.

<a id="8-2-tabu-list-slide-37"></a>
### 8.2 Tabu list (slide 37)

- Determine a **validity range** (e.g. a number of operations).
- **Protocol all edges** used in a transition from one state to the next.
- All edges used within the previous validity range **may not be used again, in either direction**.

**Why:** it prevents **cycling / oscillation** between the same two or three states (the classic failure of hill climbing and min-conflicts).

**Why is the number of iterations limited?** A permanent tabu would eventually **block all useful moves** (the neighbourhood becomes empty or the search is locked out of good regions), and the restriction is only meant to break short cycles. After the validity range expires, the edge becomes available again.

**Analogy.** A "no U-turn for 500 m" sign: it stops you from oscillating at a junction, but you may turn around later on.

<a id="8-3-simulated-annealing"></a>
### 8.3 Simulated annealing

Admit **temporary deteriorations**, and **diminish the tolerance bound gradually** in the course of the algorithm.

**Intuition.** Early on you accept bad moves to leave a local minimum; later you behave like plain hill climbing in order to converge.

**Analogy.** Annealing metal: heat, then cool slowly — fast cooling freezes the defects in.

**Where all of this is used:** mainly in the improvement of **global solutions**, and it gives good results in **logistics (TSP generalisations)**.

---

<a id="9-fully-worked-csp-exam-question-ws-2019-20-and-ss-2023-identical-task"></a>
## 9. Fully worked CSP exam question (WS 2019/20 and SS 2023 — identical task)

> **Task.** $x,y,z \in \mathbb{N}$; $x+y+z<9$; $x\cdot y>6$; $x\cdot z>6$. Search levels: level 1 assigns $x$, level 2 assigns $y$, level 3 assigns $z$, values ascending from 0. A node is **valid** iff each individual constraint can still be fulfilled with *some* value for the unassigned variables (common intersections are not considered). Invalid nodes are not expanded. Stop at the first valid node in level 3.
> a) all valid nodes in levels 1 and 2, and the first valid solution; b) the valid level-1/2 nodes DFS visits on the way; c) the same for BFS; d) which is better?

**Validity analysis.**
- Level 1, $x$: $x\cdot y>6$ and $x\cdot z>6$ need $x>0$; $x+y+z<9$ needs $x<9$. → valid: **(1)…(8)**; $x=0$ and $x\ge 9$ are invalid.
- Level 2, $(x,y)$: $x\cdot y>6$ must already hold (fully assigned), $x+y<9$ must be satisfiable (with $z=0$), $x>0$. → valid pairs:
 **(1,7)**
 **(2,4) (2,5) (2,6)**
 **(3,3) (3,4) (3,5)**
 **(4,2) (4,3) (4,4)**
 **(5,2) (5,3)**
 **(6,2)**
 **(7,1)**
 and nothing for $x=8$.
- Level 3: check $z=0,1,2,\dots$ against all three constraints. The first success is **(4,2,2)**: $4+2+2=8<9$, $4\cdot2=8>6$, $4\cdot2=8>6$.

**b) DFS.** It walks $x=1$ → its only valid child $(1,7)$ → level 3 fails ($z<1$ from the sum, but $1\cdot z>6$ impossible) → backtrack; then $x=2$ with $(2,4),(2,5),(2,6)$, all dead ends; $x=3$ with $(3,3),(3,4),(3,5)$, dead ends; $x=4$ with $(4,2)$ → $(4,2,2)$ succeeds. Valid level-1/2 nodes visited: **(1),(1,7),(2),(2,4),(2,5),(2,6),(3),(3,3),(3,4),(3,5),(4),(4,2)** — 12 nodes.

**c) BFS.** It generates the **entire** level 1 (8 valid nodes) and then the **entire** level 2 (all 14 valid pairs listed above) before it can reach level 3, where it finds $(4,2,2)$ from $(4,2)$. Valid level-1/2 nodes: all 22.

**d) Better here: depth-first search** — 12 valid intermediate nodes against 22, because the solution lies in the left/middle part of the tree and BFS has to complete both whole levels first. (In general BFS is better when solutions are shallow and branches are infinite, hence bounded DFS as the compromise.)

> **Why this question exists:** it separates *valid* from *complete*. Many valid level-2 nodes cannot be completed — that is exactly what forward checking finds and partial testing does not.

<a id="9-1-the-33-latin-square-variant-ss-2019-the-three-constraint-solvers-task"></a>
### 9.1 The 3×3 Latin-square variant (SS 2019 — the "three constraint solvers" task)

A 3×3 field, each row and column contains 1, 2, 3 exactly once; filled line by line, values tried 1, 2, 3; intermediate state row1 = 1 2 3, row2 = 2 1 _ . The three solvers are C1 (complete testing), C2 (partial testing after each assignment), C3 (forward checking with "smallest remaining domain next").

- **C1:** never prunes, so it tries every completion of the four free cells: $3^4 = \mathbf{81}$ complete grids (in one step each, according to the exam's counting convention) before it backtracks into (2,2). The marked solution settles for "far more than 20".
- **C2:** after (2,2)=1 it tries (2,3)=1 (row duplicate), 2 (row duplicate), 3 (column duplicate) → **3** steps, then backtracks.
- **C3:** after (2,2)=1 the domain of (2,3) is $\{1,2,3\}\setminus\{2,1\}$ (row) $\setminus\{3\}$ (column) $=\emptyset$ → detected immediately, **0** further assignment steps.
- **Part b (steps already done) — this is where the three differ:** the marked answers are **C1: "such an intermediate result does not exist"** (C1 never tests a partial state, so the state is not part of its run), **C2: 9** and **C3: 5**. Why 9? Every value tried and rejected on the way counts: $(1,1)=1$ · $(1,2)$: 1 ✗, 2 ✓ · $(1,3)$: 1 ✗, 2 ✗, 3 ✓ · $(2,1)$: 1 ✗, 2 ✓ · $(2,2)$: 1 ✓ → $1+2+3+2+1=9$. C3 never wastes a step, because forward checking/MRV only ever offers admissible values → $1+1+1+1+1=5$.

**Lesson:** the three strategies differ in *when* they notice a contradiction — and the difference is exponential.

---

<a id="10-recurring-exam-questions-with-model-answers"></a>
## 10. Recurring exam questions with model answers

> German originals quoted and translated. Graph-drawing tasks are summarised as recipes; the two numeric examples are worked out in §5.2 and §6.4.

!!! tip "Style of the marked solutions — copy it"
    Graph tasks: draw the tree **into the given graph**, write the computed `distance` (and for A* the `f` value) **behind each settled node**, cross out unsettled nodes, then write the path and its length in one line. Theory tasks: one keyword per point ("Tiefensuche: linear im Suchbaum"; "alle exponentiell"; "Dijkstra ist gar nicht schlechter"). N-queens: name the **column** where the domain empties, then one sentence why partial testing notices later. Never explain the algorithm — the marker only looks for the decision and the label that justifies it.

<a id="q1-compare-depth-first-breadth-first-and-best-first-search-which-uses-least-memory-how-large-is-the-memory-what-is-the-problem-size-measure-what-are-the-runtimes-and-which-behaves-worse-with-infinite-search-spaces-ws-2021-22-task-3-nearly-identical-in-2017-2018-ws-2023-24-task-4"></a>
### Q1. "Compare depth-first, breadth-first and best-first search: which uses least memory, how large is the memory, what is the problem-size measure, what are the runtimes, and which behaves worse with infinite search spaces?" (WS 2021/22 task 3; nearly identical in 2017, 2018, WS 2023/24 task 4)
*DE:* „Wie vergleichen sich die Komplexität von Tiefensuche, Breitensuche und Bestensuche bezüglich Laufzeit und Speicherplatz im schlechtesten Fall?"

**Answer.** Measure = **depth $d$ of the search tree** (branching factor $b$).
- **Memory:** DFS least — **linear**, $O(b\cdot d)$, because only the current path and its unexpanded siblings are stored. BFS stores the whole frontier: $O(b^d)$ **exponential**. Best-first stores the open set with labels: exponential in the worst case.
- **Runtime:** all three exponential, $O(b^d)$, in the worst case; best-first is no better than BFS in the worst case but much better on average with a good evaluation; Dijkstra as its special case is quadratic in the number of nodes instead of exponential in the depth.
- **Infinite search spaces:** DFS is the problem case — it follows one infinite branch and never returns, so it does not terminate even when a solution exists nearby. Remedy: **bounded/iterative-deepening DFS** (limit the depth, increase and restart), optionally with cycle detection.

<a id="q2-in-which-application-domains-does-depth-first-search-have-a-disadvantage-compared-with-breadth-first-search-which-one-and-by-which-modification-can-it-be-removed-2017-2018-2023ws"></a>
### Q2. "In which application domains does depth-first search have a disadvantage compared with breadth-first search, which one, and by which modification can it be removed?" (2017, 2018, 2023WS)
**Answer.** In **infinite or very deep search spaces** (planning, game trees, Prolog resolution with left recursion). The disadvantage: DFS is **not complete** there and finds no shallow solution; it may run forever. Modification: **bounded depth-first search** — search only to a level limit and increase the limit iteratively (iterative deepening), which restores completeness with linear memory.

<a id="q3-give-a-special-case-of-best-first-search-in-which-the-runtime-is-much-better-than-in-the-general-case-name-the-problem-and-the-method-2017-2018-2023ws"></a>
### Q3. "Give a special case of best-first search in which the runtime is much better than in the general case (name the problem and the method)." (2017, 2018, 2023WS)
**Answer.** The **shortest path problem** solved with **Dijkstra's algorithm** (best-first with $f=g$): $O(n^2)$ time and $O(n)$ space in the number of nodes, instead of exponential in the depth. (With an admissible heuristic, A* reduces the expanded set further.)

<a id="q4-explain-the-difference-between-informed-and-uninformed-search-in-general-does-best-first-search-have-to-be-informed-does-an-informed-strategy-have-to-use-best-first-search-ss-2019-task-3"></a>
### Q4. "Explain the difference between informed and uninformed search (in general). Does best-first search have to be informed? Does an informed strategy have to use best-first search?" (SS 2019, task 3)
**Answer.** **Informed** search uses a **heuristic evaluation** $h$ that estimates the remaining distance to the goal and thereby steers the expansion; **uninformed** (blind) search has no such information — the goal is recognised only on arrival, and the strategy is purely structural (depth, breadth).
- **Best-first need not be informed:** counterexample **Dijkstra** — it is best-first (expands the minimal $g$) but uses no heuristic at all. (Marked answer: "Nein, Dijkstra ist nicht informiert".)
- **Informed need not be best-first:** counterexample **optimistic hill climbing** — informed (uses $h$), but it is a *depth-first* strategy, not best-first. (Marked answer: "Nein, optimistisches Bergsteigen ist keine Bestensuche, sondern Tiefensuche".)

<a id="q5-which-information-of-the-task-is-not-necessary-for-dijkstra-to-which-class-does-dijkstra-belong-in-contrast-to-a-how-much-worse-is-dijkstra-than-a-for-general-graphs-in-the-worst-case-2018-2020-21-ss-2025-three-different-exams-the-last-in-both-language-versions"></a>
### Q5. "Which information of the task is not necessary for Dijkstra? To which class does Dijkstra belong, in contrast to A*? How much worse is Dijkstra than A* for general graphs in the worst case?" (2018, 2020/21, SS 2025 — three different exams, the last in both language versions)
**Answer.** (a) The **heuristic estimates** at the nodes; Dijkstra uses only edge lengths. (b) Dijkstra is an **uninformed / blind** strategy — the special case of **best-first search** with $f=g$ ($h\equiv0$); A* is the informed version. (c) In the **worst case it is not worse at all** — the marked solution says literally "Dijkstra ist gar nicht schlechter": with $h\equiv0$ A* degenerates exactly to Dijkstra, so both are exponential / $O(n^2)$. The gain of A* is in the *number of expanded nodes* (it only expands nodes with $g+h<$ optimum, a subset of Dijkstra's set) and can be dramatic — up to exponential — for good heuristics, never negative for admissible ones.

<a id="q6-draw-the-search-tree-of-a-from-g-to-e-change-a-heuristic-value-so-that-it-is-b-no-longer-admissible-but-still-monotone-c-admissible-but-no-longer-monotone-c-neither-2015-2019ss-2020ws-ws-2023-24-ws-2024-25-ss-2023-ss-2025-the-most-frequent-task-in-the-whole-exam"></a>
### Q6. "Draw the search tree of A* from G to E; change a heuristic value so that it is (b) no longer admissible but still monotone, (c) admissible but no longer monotone / (c) neither." (2015, 2019SS, 2020WS, WS 2023/24, WS 2024/25, SS 2023, SS 2025 — **the most frequent task in the whole exam**)
**Answer (recipe).**
1. Compute the true distances to the target with reverse Dijkstra and write them next to the $h$ values.
2. Run A*: maintain `distance` and `estimatedTotal = distance + h`; always move the minimal `estimatedTotal` from `YetToCompute` to `Done`; stop when the target enters `Done`. Write the final `distance` behind every settled node and cross out the unsettled ones.
3. Admissibility: raise one $h$ **above** its true distance (but keep every edge inequality $h(u)\le h(v)+c(u,v)$ intact if monotonicity must survive — best done on a node with large true distance whose successors have large $h$).
4. Non-monotone but admissible: **lower a successor's** $h$ so that $h(u) > h(v)+c(u,v)$ on some edge, while all $h$ stay $\le d$.
5. Neither: raise the $h$ of a node lying on the optimal path.
See §6.4 for the fully computed class example and §6.5 for the check recipe.

<a id="q7-what-is-the-admissibility-of-a-heuristic-is-it-granted-here-change-an-edge-length-so-that-admissibility-still-holds-but-monotonicity-fails-ws-2020-21-task-2cd"></a>
### Q7. "What is the admissibility of a heuristic? Is it granted here? Change an edge length so that admissibility still holds but monotonicity fails." (WS 2020/21 task 2c–d)
**Answer.** Admissible: $h(u) \le d_T(u)$ for all $u$ — the estimate never exceeds the true remaining distance, so the heuristic is "optimistic". Yes/no must be checked node by node against the true distances. To break monotonicity while keeping admissibility, **increase the length of an edge** $(u,v)$ so that $h(u) > h(v)+c(u,v)$ (with all $h$ unchanged, admissibility is untouched — true distances only grow). The complementary variant asks you to change an $h$ value instead: then **lower the $h$ of a successor** until the edge inequality fails. Read which of the two the task wants.

<a id="q8-demonstrate-the-difference-between-dijkstra-and-a-draw-the-search-trees-of-computed-shortest-paths-for-both-with-the-evaluation-costs-different-for-dijkstra-and-a-and-cross-out-nodes-not-yet-decided-ss-2024-task-4"></a>
### Q8. "Demonstrate the difference between Dijkstra and A*: draw the search trees of computed shortest paths for both, with the evaluation costs (different for Dijkstra and A*), and cross out nodes not yet decided." (SS 2024, task 4)
**Answer.** Same graph, two `Done` sequences: Dijkstra settles nodes in order of $g$ and therefore also settles nodes "to the side" and "behind" the start whose $g$ is smaller than the target distance; A* settles in order of $g+h$ and skips every node whose $f$ already exceeds the optimal total. Draw both sequences, write $g$ (and for A* additionally $f$, if asked) behind each settled node and cross out the rest. In the class example (§6.4) Dijkstra settles H, C, B, A, G, F, D while A* settles only H, C, B, F, D.

<a id="q9-a-finds-a-path-that-is-not-the-shortest-which-necessary-property-is-violated-and-where-change-a-heuristic-value-so-that-the-property-holds-again-ss-2026-task-4"></a>
### Q9. "A* finds a path that is not the shortest. Which necessary property is violated, and where? Change a heuristic value so that the property holds again." (SS 2026, task 4)
**Answer.** **Monotonicity (consistency)** is the property that fails: there is an edge $(u,v)$ with $h(u) > h(v) + c(u,v)$. In the SS 2026 graph the violation sits on the edge **C→G**: $h(C)=4 > h(G)+2 = 2$ — and $C$ is **also not admissible**, because the true distance is 3 ($C\to G\to E$), so $h(C)=4$ overestimates. Consequence: the good node is closed too early and never re-opened → suboptimal path. **Fix (marked answer):** give $C$ the heuristic value **2**; then every edge inequality holds and no $h$ exceeds its true distance, so A* again expands all nodes with $f<$ optimum and finds the shorter path via $C$. (Alternative correct fix: allow re-opening of `Done` nodes, slide 24 — but the exam asks for a heuristic change.)

<a id="q10-given-a-partial-conflict-free-but-non-extendable-5-queen-placement-how-does-forward-checking-detect-that-there-is-no-solution-in-which-column-and-what-changes-with-partial-testing-ws-2023-24-task-6-ws-2025-26-task-4-ss-2021-task-4-ss-2025-task-6"></a>
### Q10. "Given a partial, conflict-free but non-extendable 5-queen placement: how does forward checking detect that there is no solution, in which column, and what changes with partial testing?" (WS 2023/24 task 6, WS 2025/26 task 4, SS 2021 task 4, SS 2025 task 6)
**Answer.** Forward checking recomputes, after each new queen, the still possible rows of every empty column (excluding rows used, and the two diagonals $X-Y$ and $X+Y$). The **first column whose domain becomes empty** proves non-extendability — that is the column to name. The marked answers are **column 6** in the WS 2023/24 example and **column 5** in the WS 2025/26 example (different placements — always count on the given board). Partial testing checks only the queens already placed; the placement remains consistent, so it **continues placing queens** (WS 2025/26 marked: it would try to place one at (6,2) and then in column 7) and detects the failure only later. Next action in both cases: backtrack to the last choice point and take the next value.

<a id="q11-where-is-the-tabu-list-technique-applied-what-should-it-prevent-and-why-is-the-number-of-iterations-for-which-a-tabu-holds-limited-ws-2025-26-task-5"></a>
### Q11. "Where is the tabu-list technique applied, what should it prevent, and why is the number of iterations for which a tabu holds limited?" (WS 2025/26 task 5)
*DE:* „Wo wird sie angewendet? Was soll sie vermeiden? Warum wird die Anzahl der Iterationen … begrenzt?"

**Answer.** Applied in the **second search method**, the systematic improvement of **global** solutions (min-conflicts, local search on TSP/CSP/logistics); the tabu list records the edges used in recent transitions and forbids re-using them — **in both directions** — for a validity range. It prevents **cycling/oscillation** (immediately undoing the last move, or moving back and forth between two local states) and thereby helps to escape local minima. The range must be **limited**, because a permanent tabu would block the neighbourhood (no admissible move left) and lock the search out of regions that later become attractive; once expired, an edge may be used again.

<a id="q12-why-is-an-ai-method-used-for-university-timetabling-2-reasons-and-which-ai-methods-could-solve-the-resulting-constraint-problem-2-ss-2025-task-5"></a>
### Q12. "Why is an AI method used for university timetabling (≥2 reasons), and which AI methods could solve the resulting constraint problem (≥2)?" (SS 2025, task 5)
**Answer.** See §2.4: NP-hard combinatorial optimisation; soft, non-formalisable preferences; many heterogeneous constraints; dynamic changes. Methods: **backtracking with partial testing / forward checking**, **min-conflicts**, **tabu list**, **simulated annealing**, and (for the optimisation) ant colony optimisation or evolutionary algorithms.

<a id="q13-specify-the-functions-for-the-constraint-system-with-domain-and-range-and-give-all-hard-constraints-as-predicate-logic-formulas-ss-2021-task-3"></a>
### Q13. "Specify the functions for the constraint system with domain and range, and give all hard constraints as predicate-logic formulas." (SS 2021, task 3)
**Answer.** $C=\{\text{DM},\text{AI},\text{SM},\text{DS},\text{Rob}\}$, $R=\{\text{HS1},\text{HS2}\}$, $T=\{T1..T4\}$. Functions $t:C\to T$ and $r:C\to R$, i.e. $f:C\to R\times T$, $f(x)=(t(x),r(x))$. Hard constraints:

$$t(\text{DM})\ne t(\text{AI})\quad(\text{same teacher Iw}),\qquad t(\text{DS})\ne t(\text{Rob})\quad(\text{same teacher UH}),$$

$$\forall x\ne y\in C:\ t(x)\ne t(y)\ \lor\ r(x)\ne r(y)$$

(at most one class per room and slot; $f$ injective). Optionally capacity: $\text{cap}(r(x))\ge$ number of students. SS 2024 adds teacher P2, the programme cliques and the two room capacities (§2.3).

<a id="q14-a-33-latin-square-with-three-solvers-complete-testing-partial-testing-forward-checking-how-many-further-assignment-steps-until-the-solver-resets-2-2-and-how-many-steps-did-it-need-to-get-there-ss-2019-latin-square-task"></a>
### Q14. "A 3×3 Latin square with three solvers (complete testing, partial testing, forward checking): how many further assignment steps until the solver resets (2,2), and how many steps did it need to get there?" (SS 2019, Latin-square task)
**Answer.** See §9.1. a) **C1** far more than 20 (81 complete grids at one step each), **C2 = 3**, **C3 = 0**. b) **C1: no such intermediate state exists**, **C2 = 9**, **C3 = 5** — the marked solution counts every rejected try on the way, and forward checking never takes such a step.

<a id="q15-a-game-tree-is-given-each-edge-is-a-move-bold-circled-nodes-are-winning-positions-which-winning-position-is-found-first-by-dfs-which-by-bfs-list-the-moves-in-order-and-which-additional-information-is-needed-for-best-first-search-add-it-so-that-d-is-found-first-ws-2016-17-task-3"></a>
### Q15. "A game tree is given (each edge is a move, bold-circled nodes are winning positions). Which winning position is found first by DFS, which by BFS (list the moves in order), and which additional information is needed for best-first search — add it so that D is found first?" (WS 2016/17, task 3)
**Answer.**
- **DFS:** go down the **leftmost** child until a leaf; if no win, backtrack to the deepest choice point and take the next sibling, and so on. List the moves (edge labels) in exactly that order until the first winning node is reached — the path is long and often deep.
- **BFS:** examine all children of the root, then all grandchildren, level by level (left to right); the first winning node encountered **in level order** wins. BFS finds the winning position with the **fewest moves**, DFS finds the first one "on the left".
- **Best-first** needs an **evaluation label** per node — e.g. an estimated distance to a winning position (or a game-theoretic value from a minimax look-ahead). Attach smaller values along the branch leading to **D** (and larger ones on the competing branches); then best-first expands the minimal-valued node first and reaches D first. Without such labels best-first cannot be executed at all.

*(Game AI itself — minimax, alpha-beta — is excluded from this year's scope; only the search-strategy part is examinable.)*

---

<a id="11-traps-and-true-false-drills"></a>
## 11. Traps and true/false drills

| Statement | Verdict | Reason |
|---|---|---|
| Dijkstra works with negative edge weights | **False** | nonnegativity is what makes `Done` final |
| A* with an admissible heuristic always terminates with the optimum | **False** | needs **monotonicity** (or re-opening of `Done` nodes), otherwise a later shorter path to a settled node is ignored |
| A monotone (consistent) heuristic is automatically admissible | **True** (given $h(T)=0$: induction along the optimal path) — but **not** conversely | admissibility is pointwise, monotonicity is per edge |
| An admissible heuristic is automatically monotone | **False** | e.g. a heuristic that is exact at one node and very optimistic at its neighbour |
| An overestimating heuristic can make A* return a non-shortest path | **True** | nodes on the optimum look too expensive |
| BFS uses less memory than DFS | **False** | BFS stores the whole level |
| DFS always finds a solution if one exists | **False** | infinite/deep branches; needs bounded DFS |
| Best-first search is always better than BFS | **False** | worst case exponential like BFS |
| Dijkstra is a special case of best-first search | **True** | $f=g$ |
| Dijkstra is an informed strategy | **False** | no heuristic → uninformed |
| Forward checking only looks at already assigned variables | **False** | that is partial testing; FC filters the domains of the *unassigned* ones |
| Partial testing can detect a dead end before all variables are assigned | **True** | as soon as one constraint is fully assigned and violated |
| Min-conflicts needs a valid starting assignment | **False** | any assignment, valid or not |
| Tabu lists prevent local minima entirely | **False** | they prevent cycles; local minima remain possible |
| Simulated annealing accepts worse solutions at the beginning | **True** | tolerance decreases over time |
| In the CSP, a valid partial assignment always extends to a solution | **False** | that is the whole point of §9 — forward checking finds the difference |

---

<a id="12-one-page-recall-sheet"></a>
## 12. One-page recall sheet

- **CSP** = variables + domains + strict/soft constraints + optimisation criterion; **valid** = all strict constraints satisfied; **optimal** = valid + best criterion.
- **Scheduling:** $f:C\to R\times T$ **injective**; same teacher / same programme → $\ne$ times; capacity; soft criteria.
- **Search method 1:** partial solutions, node = partial assignment, edges assign **one** new variable, must backtrack. **Method 2:** complete assignments, repair by changing values.
- **Complexity:** BFS exp time + exp space; DFS exp time + **linear** space; best-first exp/exp but good on average; Dijkstra $O(n^2)$ time, $O(n)$ space. Measure: **depth** (Dijkstra/A*: nodes).
- **DFS trap:** infinite branches → bounded/iterative deepening.
- **Dijkstra:** settle minimal $g$, nonneg weights, expands all nodes closer than the target; uninformed; needs no $h$.
- **A*:** $f=g+h$; **admissible** ($h\le d$) + **monotone** ($h(u)\le h(v)+c$); expands only $f<$ optimum; without monotonicity re-open `Done` nodes; without admissibility no optimality.
- **Hill climbing:** greedy on $h$, stalls in local maxima; **optimistic** version omits backtracking.
- **Pruning:** complete testing → partial testing (past) → forward checking (future, empty domain = dead end).
- **8 queens:** permutation test (no pruning) / `conflictFree` (partial testing) / three domains `Y`, `X−Y`, `X+Y` (forward checking).
- **Method 2 tools:** min-conflicts (fewer conflicts per move), tabu list (no re-use of recent edges, time-limited), simulated annealing (temporary deterioration, decreasing tolerance).

---

<a id="sources"></a>
## Sources

- `WS25/class slides/AI3.pdf` — slides 1–37 (all content)
- `WS25/class slides/AI3GraphSlides.pdf` — class and homework graph, HVV network (the exam graphs)
- `WS25/class slides/WS2024/AAI3.pdf`, `AAI3GraphExamples.pdf` — WS 2024 variants (different CSP example on slide 10)
- `WS25/class slides/AISummary_1.pdf` — official summary of chapter 3
- Exams: `finalexamAAI2015WSeng` (A* + heuristic manipulations), `2016WSeng` (game tree DFS/BFS/best-first), `2017WSeng`, `2018WSeng` (complexity, A* with hop heuristic), `2019SSeng` (informed/uninformed, Latin square, A*), `2019WSeng` (x,y,z CSP, A*), `2020WSeng` (A*, hop heuristic), `2021SSeng` (scheduling formalisation, n-queens), `2021WSeng` (complexity, A* B→I), `2022SSeng` (HVV direction), `2023SSeng` (x,y,z CSP, A*), `2023WSeng` (DFS/BFS, complexity, A*, n-queens), `2024WSeng`, `2025SSeng` (A*, timetabling, n-queens), `FinalExamAI2025WS`, `KlausurAAI2023WS` (DFS/BFS, complexity, A*, n-queens), `KlausurAAI2024SS` (timetable formalisation, Dijkstra vs A*), `KlausurAKI2024WS`, `KlausurAKI2025SS` (A*, timetabling), `KlausurAI2025WS` (n-queens, tabu), `KlausurKI2026SS` (DFS/BFS + hill climbing, A* failure)
- Images: `attachments/AI3-slide17/21/22/23/25/28.png`, `attachments/AI3Graph01/02.png` (rendered from `AI3.pdf` and `AI3GraphSlides.pdf`)
- Answers cross-checked against the handwritten solution booklets `LsgKlausur*.pdf` (OCR): 2018WS (A* heuristic changes), 2019SS (informed/uninformed, Latin square), 2019WS (CSP, DFS/BFS), 2020WS (Dijkstra/A*, admissibility), 2021WS (complexity, A*), 2023WS (DFS/BFS, n-queens column 6), 2024SS (timetable, Dijkstra vs A*), 2025WS (n-queens column 5, tabu), 2026SS (A* failure at C→G)

> **Reading the task numbers:** the numbers in this note follow the **English** exam papers. In the German papers and in the handwritten solution booklets the numbering differs (the booklets number continuously across the whole exam, including Parts 2 and 3), so identify a task by its title, not only by its number.

Related: [AI Final Exam – Study Guide](exam-prep.md) · [02. Logic Programming and Prolog](02-logic-programming-and-prolog.md) · [04. Knowledge-Based Systems](04-knowledge-based-systems.md)
