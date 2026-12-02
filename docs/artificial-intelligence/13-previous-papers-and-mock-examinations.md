> **Scope:** an index and analysis of the exam material only — no new theory. 23 exam files = 18 distinct exams (16 English files, 7 German files, one byte-identical duplicate and four DE/EN pairs), 18 handwritten solution booklets, plus the Part-3 test exam and exercise sheets.
>
> **Sources:** every PDF in `Artificial Intelligence/FinalExams` (41 files), `WS25/KI-WS2025-Test-Exam(-Solution).pdf`, `WS25/part_3_ex_solutions.pdf`, `WS25/KI-WS2025-0x-Exercise.pdf`, and the chapter notes 01–12 for the topic mapping.
> **How the numbers were produced:** task headings were parsed from the PDF text layer (`Problem N` / `Assignment N` / `Aufgabe N`), then classified into chapters by keyword and spot-checked by hand. Points are quoted only where the paper prints them; `—` means "not verifiable from the file".
> **⚠ Honest limitation:** the 18 `Lsg*.pdf` booklets are **handwritten scans** (text layer < 20 bytes each). They were rendered at 150 dpi and read page by page, not OCR-parsed in bulk — so "marked answer" claims in chapters 01–12 refer to pages actually read, not to every page of every booklet.

---

<a id="0-material-at-a-glance"></a>
## 0. Material at a glance

| | count |
|---|---|
| exam PDFs in `FinalExams` | **41** = 23 papers + 18 solution booklets |
| distinct exams | **18** (23 files: 1 byte-identical duplicate + 4 DE/EN pairs) |
| German files | 7 (`KlausurAAI2023WS`, `KlausurAAI2024SS`, `KlausurAI2025WS`, `KlausurAKI2024SS`, `KlausurAKI2024WS`, `KlausurAKI2025SS`, `KlausurKI2026SS`) |
| English files | 16 |
| semesters covered | WS 2015/16 → SS 2026 (18 exams) |
| exams with a solution booklet | **17 of 18** (18 booklets — SS 2024 has two, `LsgKlausurAAI2024SS` and `LsgKlausurAKI2024SS`) |
| text-searchable solution booklets | **0 of 18** (all scans, < 20 bytes of text) |
| Part-3 material | `KI-WS2025-Test-Exam` (+solution), Exercise I/II/III sheets, `part_3_ex_solutions` |

**Which parts does a paper cover?**
- **WS 2025/26 and SS 2026** (`KlausurAI2025WS` = `FinalExamAI2025WS`, `KlausurKI2026SS`): **Part 1 only** (10 and 9 tasks, 50 BE, 50 % of the grade).
- **All others**: the full old course (50 EC/BE, 10–17 tasks) including topics that are **not** in chapters 01–12 (Ontology Management, Game AI, NLP) — marked `OT`, `GA`, `NLP` below.

---

<a id="1-master-table-of-all-papers"></a>
## 1. Master table of all papers

Sorted by semester. `01–07` = chapters; `OT`/`GA`/`NLP` = topics outside the 01–12 scheme.

| # | file | semester | lang | min | pts | tasks | parts | booklet (all scans) | topics per task (in order) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `finalexamAAI2015WSeng` | WS 2015/16 | EN | **125** | 50 | 10 | full | **none** | 01 02 03 04×4 05 OT GA |
| 2 | `finalexamAAI2016WSeng` | WS 2016/17 | EN | 120 | **45** | 12 | full | `LsgKlausurAKI2016WS` | 01 02 03×2 04×4 05 OT×2 GA |
| 3 | `finalexamAAI2017WSeng` | WS 2017/18 | EN | 120 | **45** | 11 | full | `LsgKlausurAKI2017WS` | 01 02 03×2 04×4 05×2 GA |
| 4 | `finalexamAAI2018WSeng` | WS 2018/19 | EN | 120 | 50 | 12 | full | `LsgKlausurAKI2018WS` | 01×2 02 03×2 04×2 06×2 05 OT GA |
| 5 | `finalexamAAI2019SSeng` | SS 2019 | EN | 120 | 50 | 12 | full | `LsgKlausurAKI2019SS` | 01 02 03×3 04 06×3 05 OT GA |
| 6 | `finalexamAAI2019WSeng` | WS 2019/20 | EN | 120 | 50 | 10 | full | `LsgKlausurAKI2019WS` | 01 02 03×2 04×2 07 05 OT GA |
| 7 | `finalexamAAI2020WSeng` | WS 2020/21 | EN | 120 | 50 | 11 | full | `LsgKlausurAKI2020WS` | 02 03 04×4 06×2 05 OT GA |
| 8 | `finalexamAAI2021SSeng` | SS 2021 | EN | 120 | **40** | 10 | full | `LsgKlausurAKI2021SS` | 01 02 03×2 04 06×2 05 OT GA |
| 9 | `finalexamAAI2021WSeng` | WS 2021/22 | EN | 120 | 50 | 11 | full | `LsgKlausurAKI2021WS` | 01 02 03×2 04×3 06 05 OT |
| 10 | `finalexamAI2022WSeng` | WS 2022/23 | EN | 120 | 50 | 13 | full | `LsgKlausurAKI2022WS` | 01 02 03×3 04×4 07 06 05 OT |
| 11 | `finalexamAAI2022SSeng` | SS 2022 | EN | 120 | **40** | 10 | full | `LsgKlausurAKI2022SS` | 01 02 03 04×2 06×3 05×2 |
| 12 | `finalexamAAI2023SSeng` | SS 2023 | EN | 120 | 50 | 13 | full | `LsgKlausurAKI2023SS` | 01 02 03×3 04×4 07×2 05 OT |
| 13 | `KlausurAAI2023WS` | WS 2023/24 | **DE** | 120 | 50 | 17 | full | `LsgKlausurAKI2023WS` | 01 02 03×4 04×4 07×2 06 05×2 OT×2 |
| 14 | `finalexamAAI2023WSeng` | WS 2023/24 | EN | 120 | 50 | 17 | full | ↑ same exam as #13 | same task list as #13 |
| 15 | `KlausurAAI2024SS` | SS 2024 | **DE** | 120 | 50 | 14 | full | `LsgKlausurAAI2024SS` | 01 02 03×2 04×5 07 06×2 05 OT |
| 16 | `KlausurAKI2024SS` | SS 2024 | **DE** | 120 | 50 | 14 | full | ↑ **byte-identical duplicate of #15** | same as #15 |
| 17 | `KlausurAKI2024WS` | WS 2024/25 | **DE** | 120 | 50 | 16 | full | `LsgKlausurAKI2024WS` | 01 02 03×2 04×4 07 06×2 NLP 06 05×2 OT |
| 18 | `finalexamAAI2024WSeng` | WS 2024/25 | EN | 120 | 50 | 16 | full | ↑ same exam as #17 | same task list as #17 |
| 19 | `KlausurAKI2025SS` | SS 2025 | **DE** | 120 | 50 | 15 | full | `LsgKlausurAKI2025SS` | 01 02 03×4 04×3 07 06 NLP 05×2 OT |
| 20 | `finalexamAAI2025SSeng` | SS 2025 | EN | 120 | 50 | 15 | full | ↑ same exam as #19 | same task list as #19 |
| 21 | `KlausurAI2025WS` | WS 2025/26 | **DE** | 120 | 50 (50 %) | 10 | **Part 1 only** | `LsgKlausurAI2025WS` | 01 02 03×3 04×4 05 |
| 22 | `FinalExamAI2025WS` | WS 2025/26 | EN | 120 | 50 (50 %) | 10 | **Part 1 only** | ↑ same exam as #21 | same task list as #21 |
| 23 | `KlausurKI2026SS` | SS 2026 | **DE** | 120 | 50 (50 %) | 9 | **Part 1 only** | `LsgKlausurKI2026SS` | 01 02 03×2 04×3 05×2 |

**Reading the table:** `04×4` = four tasks of chapter 04. `OT` = Ontology Management, `GA` = Game AI, `NLP` = Annuth's NLP chapter — all three are **outside** chapters 01–12. The DE/EN rows of one exam share the task list (verified for #13/14, #17/18, #19/20, #21/22).

---

<a id="2-topic-frequency-task-headings-18-exams"></a>
## 2. Topic frequency (task headings, 18 exams)

| chapter | tasks | exams (of 18) | must-know | note |
|---|---|---|---|---|
| **04** Knowledge-Based Systems | **59** | 18 | **high** | every paper, 1–5 tasks (classification, fault tree, preferred diagnoses, ATMS) |
| **03** Algorithmic Methods | **41** | 18 | **high** | every paper, 1–4 tasks (BFS/DFS, A*/Dijkstra, CSP, n-queens) |
| **05** Ant Algorithms | 24 | 18 | **high** | exactly 1–2 tasks in every paper |
| **06** ML / Data Mining / Feature Eng. | 21 | 11 | **high** | from 2018/19 on, 1–3 tasks |
| **01** Introduction & architectures | 18 | 17 | **high** | 1 task per paper (2020/21 has none) |
| **02** Logic Programming | 18 | 18 | **high** | exactly 1 task per paper |
| **07** Neural Networks | 9 | 7 | medium | 2019/20 onward; some NN content sits under a "Machine Learning" heading (2021SS A6, 2022SS A6) |
| **08** Optimization/Regularization | 0 standalone | — | **low as a task** | only as the learning rate inside 07 tasks; dropout asked in 2021SS A6c, 2023SS A11 |
| **09–12** CV, CNN, RNN, Attention | **0 in FinalExams** | — | **high for Part 3** | examined only via the Part-3 sheets (§3) |
| `OT` Ontology | 16 | 14 | **out of scope** | guide lists it under "Scope to verify" |
| `GA` Game AI | 8 | 8 | **out of scope** | 2015/16–2020/21 only |
| `NLP` | 2 | 2 | **out of scope** | Annuth chapter, WS 2024/25 and SS 2025 |

*Counts are **task headings at exam level** (DE/EN pair counted once). The question bank in §3 groups sub-tasks under one row, so a bank row may cover 2–3 headings.*

**Read this table as the revision order:** 04 → 03 → 05/02/01 → 06 → 07 → 08 → 09–12.

---

<a id="3-question-bank-by-chapter"></a>
## 3. Question bank by chapter

Points are printed where the paper states them; `—` = not extracted reliably.

<a id="chapter-01-introduction-18-tasks-in-17-exams"></a>
### Chapter 01 — Introduction (18 tasks in 17 exams)

| paper | task | what is asked | pts |
|---|---|---|---|
| 2015/16 | P1 | which of two routing apps is "more AI", 2 features | 3 |
| 2016/17 | P1 | XPS vs KBS relation, KBS design, 2 problems of 80s XPS | 4 |
| 2017/18 | P1 | 2 features of AI, KBS characteristics, XPS vs KBS | 4 |
| 2018/19 | P1, P2 | XPS disadvantages → MBR; KBS architecture + statistical non-KB method | 5+3 |
| 2019 SS | A1 | symbolic vs statistical: methods, advantages, disadvantages | 8 |
| 2019/20 | P1 | ML↔NN, KBS↔XPS, ML vs XPS | 3 |
| 2021 SS | A1 | MBR advantage, ML↔KBS↔AI, worst NN feature | 3 |
| 2021/22 | A1 | 2 properties of AI software, ML in medicine, XPS disadvantage | 3 |
| 2022/23 | A1 | AI vs OR: when to choose which | 2 |
| 2022 SS | A1 | techniques + one advantage/disadvantage each | 2 |
| 2023 SS | A1 | 2 properties + 2 architectures (symbolic/statistical) | 4 |
| 2023/24 | A1 | publicly criticised property: which tech has it / never has it | 2 |
| 2024 SS | A1 | 4 properties yes/no (fast, flexible, broad, provable) | 1 |
| 2024/25 | A1 | symbolic vs statistical advantages | 3 |
| 2025 SS | A1 | why "real algorithms" play no role (≥2 reasons) | 2 |
| 2025/26 | A1 | criticised property (DE) | 4 |
| 2026 SS | A1 | which architecture in symbolic AI + describe it | 7 |

<a id="chapter-02-logic-programming-18-tasks-in-18-exams"></a>
### Chapter 02 — Logic Programming (18 tasks in 18 exams)

| paper | task | what is asked | pts |
|---|---|---|---|
| 2015/16 | P2 | brother-in-law: explain rules, define brother, trace Klaus | 7 |
| 2016/17 | P2 | advantage/disadvantage of a general logic solver; Horn form; examples | 5 |
| 2017/18 | P2 | same as 2016 | 5 |
| 2018/19 | P3 | trace `uncle(egon,holger)` / `uncle(egon,klaus)` | 6 |
| 2019 SS | A2 | goal of logic solver, why not achievable, Prolog's compromise, KB = ∧/∨, non-Horn rule | 5 |
| 2019/20 | P2 | brother-in-law trace; does Prolog find Susi? | 8 |
| 2020/21 | A1 | 5 queries incl. a loop; which statement causes it; fix the code | 6 |
| 2021 SS | A2 | 6 formulas: directly / via transformation / not at all | 4 |
| 2021/22 | A2 | isFriend / jealous / female(knut) / non-terminating query | 8 |
| 2022 SS | A2 | 3 formulas (direct, transformed, impossible) | 2.5 |
| 2022/23 | A2 | goal of logic programming, Horn restriction, workaround | 5 |
| 2023 SS | A2 | contradiction ↔ which problem; property + example/counter-example | 3 |
| 2023/24 | A2 | why not all predicate formulas; one that cannot be rewritten | 2 |
| 2024 SS | A2 | `:-` vs `:=` | 3 |
| 2024/25 | A2 | original goal of logic programming, why unachievable, workaround | 3 |
| 2025 SS | A2 | trace `child(liv,ada)` and `mother(ada,liv)` | 4 |
| 2025/26 | A2 | which formula is Prolog-able (transformation?) / impossible | 5 |
| 2026 SS | A2 | `flies(glory)`; how to block `flies(tweety)` | 4 |

<a id="chapter-03-algorithmic-methods-41-tasks-in-18-exams"></a>
### Chapter 03 — Algorithmic Methods (41 tasks in 18 exams)

| paper | tasks | content | pts |
|---|---|---|---|
| 2015/16 | P3 | A* search tree; make h non-admissible-but-monotone; admissible-but-non-monotone | 6 |
| 2016/17 | P3 | game tree: DFS/BFS winner; what best-first needs | 4 |
| 2017/18 | P3, P4 | complexity comparison; DFS disadvantage; A* + heuristic changes | 5+6 |
| 2018/19 | P4, P5 | complexity + special case of best-first; A* with hop heuristic, Dijkstra class | 6+6 |
| 2019 SS | A3, A4, A5 | informed/uninformed; 3×3 Latin square with 3 solvers; A* + changes | 3+6+4 |
| 2019/20 | P3, P4 | x,y,z CSP with DFS/BFS; A* with hop heuristic | 9+8 |
| 2020/21 | A2 | A* order + Dijkstra info/class/worst case; admissibility; change edge | 9 |
| 2021 SS | A3, A4 | timetable formalisation; n-queens forward checking | 7+3 |
| 2021/22 | A3, A4 | depth/breadth/best complexity; A* B→I + Dijkstra extra nodes | 3+7 |
| 2022/23 | A3–A5 | three algorithmics tasks (search, A*, complexity) | — |
| 2022 SS | A3 | HVV: direction with fewer expanded nodes | 4 |
| 2023 SS | A3, A4 | x,y,z CSP + DFS/BFS; A* + heuristic changes | 7+5 |
| 2023/24 | A3–A6 | DFS/BFS paths; complexity; A* B→G + changes; n-queens FC vs PT | 5+5+6+2 |
| 2024 SS | A3, A4 | timetable constraints (injectivity); Dijkstra vs A* search trees | 5+7 |
| 2024/25 | A3, A4 | A* G→E + non-admissible change + Dijkstra list; informed vs uninformed | 6+3 |
| 2025 SS | A3–A6 | DFS/BFS; A* order + Dijkstra; timetabling why AI; n-queens FC | 4+5+3+3 |
| 2025/26 | A3–A5 | Dijkstra all shortest paths + A* heuristic values; 8-queens FC; tabu list | 8+6+3 |
| 2026 SS | A3, A4 | DFS vs BFS fewest edges + hill climbing; A* wrong path: which property fails | 6+7 |

<a id="chapter-04-knowledge-based-systems-59-tasks-in-18-exams-the-biggest-block"></a>
### Chapter 04 — Knowledge-Based Systems (59 tasks in 18 exams) — the biggest block

| paper | tasks | content | pts |
|---|---|---|---|
| 2015/16 | P4–P7 | knowledge representation; KBS set diagram + CBR applications; MBR circuit; MBR (8 EC) | 5,4,4,8 |
| 2016/17 | P1, P5–P8 | XPS/KBS; KBS techniques; NN vs CBR; knowledge types; MDS | 1–5 each |
| 2017/18 | P5–P8 | three KBS tasks + MBR | — |
| 2018/19 | P1, P2, P6, P7 | XPS disadvantages; KBS architecture; knowledge classification (judges); MDS conflicts | 2–4 |
| 2019 SS | A6 | MDS details | 4 |
| 2019/20 | P1, P5 | KBS techniques; rule-based reasoning | 3,5 |
| 2020/21 | A3–A6 | classification of knowledge (car); MDS; ATMS; KBS techniques | 4,3,4,3 |
| 2021 SS | A5 | MDS | 5 |
| 2021/22 | A5–A8 | rule-based reasoning; classification; MDS ×2 | 5,3,3,6 |
| 2022/23 | A6–A9 | KBS; MDS; candidate generation | 3–4 |
| 2022 SS | A4, A5 | MDS; candidate generation | 6,3.5 |
| 2023 SS | A6–A9 | KBS advantages; symptom rule; candidate generation; MDS details | 4,4,4,5 |
| 2023/24 | A7–A10 | pairwise advantages; symptom rule; conflicts → diagnoses; ATMS labels | 2,3,3,3 |
| 2024 SS | A5–A9 | KBS; fault tree; probability; relevance; preference web | 2,2,2,3,4 |
| 2024/25 | A5–A8 | pairwise advantages; conflicts; preference net; ATMS | 3,3,3,4 |
| 2025 SS | A7–A9 | knowledge classification (giraffe); fault tree; conflicts | 3,4,4 |
| 2025/26 | A6–A9 | fault model; conflicts; relevance/update; ATMS labels | 4,3,5,6 |
| 2026 SS | A5–A7 | fault tree vs decision tree; conflicts; GDE adders | 3,5,8 |

<a id="chapter-05-ant-algorithms-23-tasks-in-17-exams"></a>
### Chapter 05 — Ant Algorithms (23 tasks in 17 exams)

| paper | tasks | content | pts |
|---|---|---|---|
| 2015/16 | P8 | relevant part of the table; ABC update with ΔP = 2/t + 0.5 | 6 |
| 2016/17 | P9 | first ant's path; higher/lower pheromones; ρ-dependence | 4 |
| 2017/18 | P9, P10 | ABC update (7/t + 2); what pheromones store; why TSP > navigation | 5+3 |
| 2018/19 | P10 | initial table; ABC update (7/t + 2) | 5 |
| 2019 SS | A10 | TSP: evaporation with ρ=1, reinforcement 1/L | 4 |
| 2019/20 | P8 | routing table for A | 4 |
| 2020/21 | A9 | first ant; higher/lower after update | 3 |
| 2021 SS | A8 | ABC table update | 4 |
| 2021/22 | A10 | few ants disadvantage; TSP update differs | 3 |
| 2022 SS | A9, A10 | advantage condition vs Dijkstra/A*; probability formula with η=1/d | 3+7 |
| 2022/23 | A12 | ABC G→D→E (7/t + 2) | 5 |
| 2023 SS | A12 | order edges by initial probability; reinforcement; ρ=0.2 | 4 |
| 2023/24 | A14, A15 | advantage of probabilistic + evaporation; why TSP not navigation | 4+1 |
| 2024/25 | A14, A15 | ABC table; second ant task | 3+2 |
| 2025 SS | A13, A14 | 6 tours, new τ for AB/AC/AD; condition/disadvantages/why TSP | 4+3 |
| 2025/26 | A10 | ABC update A,D,E with c1=6, c2=1 | 6 |
| 2026 SS | A8, A9 | 2 differences TSP vs shortest path; good/bad tours & bounded growth | 6+4 |

<a id="chapter-06-ml-foundations-data-mining-feature-engineering-21-tasks-in-11-exams"></a>
### Chapter 06 — ML foundations / Data Mining / Feature Engineering (21 tasks in 11 exams)

| paper | tasks | content | pts |
|---|---|---|---|
| 2018/19 | P8, P9 | unsupervised goal + k-means; NN vs classical CBR | 3+3 |
| 2019 SS | A7–A9 | NN vs CBR feature; backprop phases; NN computation | 3+3+3 |
| 2020/21 | A7, A8 | ML tasks (NN/backprop) | — |
| 2021 SS | A6, A7 | ML tasks | 5+4 |
| 2021/22 | A9 | ML task | 5 |
| 2022/23 | A11 | data mining | 3 |
| 2022 SS | A6–A8 | ML tasks (incl. k-means criterion) | — |
| 2023/24 | A12, A13 | cross-validation; k-means disadvantage → x-means | 2+1 |
| 2024 SS | A11, A12 | ML written question; k-means variance | 3+5 |
| 2024/25 | A10, A11, A13 | supervised/unsupervised; permutation importance; 3-cluster deviation | 2+2+4 |
| 2025 SS | A11 | feature vectors + similarity | 3 |

<a id="chapter-07-neural-networks-9-tasks-in-7-exams-more-nn-content-hides-under-machine-learning-headings"></a>
### Chapter 07 — Neural Networks (9 tasks in 7 exams; more NN content hides under 'Machine Learning' headings)

| paper | task | content | pts |
|---|---|---|---|
| 2019/20 | P7 | matrices as weights; vector input | 4 |
| 2021 SS | A6 | update weights x1–x3 (MSE, α=0.01); 2 reasons for nonlinearity | 3+2 |
| 2022/23 | A10 | gradient descent weight change (w311, w312), α=0.1 | 6 |
| 2022 SS | A6 | changed output-layer weights | — |
| 2023 SS | A10, A11 | Nabla; 3 nonlinearity reasons; dropout purpose + network type | 3+2 |
| 2023/24 | A11 | node→edge weights, deep? | 5 |
| 2024 SS | A10 | forward, MSE, update w11 (α=0.1) | 6 |
| 2024/25 | A9 | forward, MSE, update w21 (α=0.01) | 5 |
| 2025 SS | A10 | node→edge weight transformation | 4 |

<a id="chapters-0812"></a>
### Chapters 08–12

| chapter | in `FinalExams`? | where it is examined |
|---|---|---|
| **08** Optimization/Regularization | 0 standalone tasks | learning rate inside 07 tasks; dropout in 2021SS A6c, 2023SS A11 |
| **09** Images/convolution | **0** | Part 3: Exercise I, test exam Ex1.1/Ex3.1 |
| **10** CNNs | **0** | Part 3: Exercise II, test exam Ex1.3–1.5, Ex2.1, Ex3.2 |
| **11** RNN/LSTM | **0** | Part 3: Exercise III, test exam Ex2.2 |
| **12** Attention/ViT | **0** | Part 3: Exercise III (attention/ViT items) |

**Part-3 question bank (from the sheets, not from `FinalExams`)**

| source | items | content | points |
|---|---|---|---|
| test exam Ex1 | 10 T/F | coordinate systems, k-NN, stride, max pooling, 3×3 vs 5×5 | 5 |
| test exam Ex2.1 | 3 | sigmoid disadvantages, filters↔biases, batch norm | 5 |
| test exam Ex2.2 | 2 | hidden-state formula; two training problems + fixes | 6 |
| test exam Ex3.1 | 1 | 3×3 box filter at three points | 2 |
| test exam Ex3.2 | 1 | conv parameters 64 filters 5×5 RGB | 2 |
| Exercise I | 16 | pixels/spacing/filters/LoG/k-NN/linear classifier/FC count | — |
| Exercise II | 13 | feature maps, padding, receptive field, pooling, VGG/GoogLeNet/ResNet | — |
| Exercise III | 20 | RNN, BPTT, LSTM, attention, ViT | — |

---

<a id="4-distinct-questions-topic-by-topic-with-exam-ready-solutions"></a>
## 4. Distinct questions, topic by topic, with exam-ready solutions

> **How to read this section.** Each entry has three parts:
> - a **bold question line** with its ID and, in italics, the papers/points it came from;
> - where the paper has a **diagram**, a screenshot of the original page is inserted right below the question (caption = file + page);
> - the indented **quote block** with the exam-ready **Answer**.
>
> Duplicates across years are merged into one entry with all papers listed. Where the paper is German, the German original is quoted first („…") on its own line, above the English question. Answers use the keyword style of the marked booklets — one line per point.
> Chapters 01–08 come from `FinalExams`; chapters 09–12 from the Part-3 sheets; §4.10 lists the old-syllabus topics (ontology, Game AI, NLP) that are outside chapters 01–12.

**Jump to:** [01 Introduction (21)](#4-1-chapter-01-introduction-and-architectures) · [02 Prolog (16)](#4-2-chapter-02-logic-programming) · [03 Algorithms (15)](#4-3-chapter-03-algorithmic-methods) · [04 KBS (18)](#4-4-chapter-04-knowledge-based-systems) · [05 Ants (12)](#4-5-chapter-05-ant-algorithms) · [06 ML (9)](#4-6-chapter-06-machine-learning-foundations) · [07–08 NN (10)](#4-7-chapters-0708-neural-networks-optimisation-regularisation) · [09–10 Images/CNN (14)](#4-8-chapters-0910-image-fundamentals-and-cnns-part-3) · [11–12 RNN/Attention (10)](#4-9-chapters-1112-rnn-lstm-and-attention-part-3) · [old syllabus (8)](#4-10-out-of-scope-questions-from-the-old-papers-not-in-chapters-0112)

<a id="4-1-chapter-01-introduction-and-architectures"></a>
### 4.1 Chapter 01 — Introduction and architectures

**01.1 — Which of two routing software solutions is more prone to the AI philosophy? Justify with at least two features typical for AI systems.** *— 2015/16 P1 (3 EC)*

> **Answer.** Software 2: it uses **knowledge about the individual user** (stored preferences) instead of one formal objective, and performs a **multi-criteria optimisation with soft criteria** returning three ranked alternatives. Software 1 is classical algorithmics (A\*, one hard criterion, complete formal input).

**01.2 — How is the concept of expert systems related to the concept of knowledge-based systems?** *— 2016/17 P1a; 2017/18 P1c; 2019/20 P1b (1 EC each)*

> **Answer.** **XPS ⊂ KBS.** A KBS is the general architecture (knowledge + problem-solving component); an XPS is the special case whose knowledge is a rule network elicited from an expert.

**01.3 — Show how a knowledge-based system is designed in general.** *— 2016/17 P1b; 2018/19 P2a (1–2 EC)*

> **Answer.** Dialog component (input) → **problem-solving component** → answer; **knowledge base**; **knowledge-acquisition component**; plus an **explanation component** for justifications.

**01.4 — Name two problems of 1980s expert systems that motivated model-based systems.** *— 2016/17 P1c; 2018/19 P1a (2–3 EC)*

> **Answer.** **The expert was often not available** (rare, expensive); **important rules were often forgotten** / the expert knowledge was incomplete or inconsistent. Consequences: brittle for unseen fault combinations, hard to maintain, not reusable.

<a id="q0105"></a>
**01.5 — Which two features should any AI application definitely show?** *— 2017/18 P1a (1 EC)*

> **Answer.** (1) The problem is **relevant in practice**; (2) it is **either not mathematically specifiable or NP-hard** if it is.

**01.6 — What are knowledge-based systems (most important characteristics)?** *— 2017/18 P1b (2 EC)*

> **Answer.** Separation of **declarative knowledge** (knowledge base) from **control** (problem solver); knowledge acquisition as its own component; justification of answers possible; knowledge can be changed without changing the program.

**01.7 — Denote two common and two different features between expert systems and model-based systems.** *— 2018/19 P1b (3 EC)*

> **Answer.** *Common:* both are KBS with the same four-component architecture; both can justify a diagnosis. *Different:* knowledge content (symptom→diagnosis vs. structure + component models); acquisition (expert interview vs. automatic); handling of unforeseen/combined faults; reusability.

**01.8 — Which information of the task is not needed for Dijkstra? To which class does Dijkstra belong, in contrast to A\*? How much worse is Dijkstra than A\* in the worst case?** *— 2018/19 P5b; 2020/21 A2b; SS 2025 A4b (3 EC)*

> **Answer.** The **heuristic h**; Dijkstra is **uninformed/blind** (best-first with f = g); in the worst case **not worse at all** (h ≡ 0 makes A\* = Dijkstra) — the gain of A\* is in the number of expanded nodes.

**01.9 — Which statistical AI method is not knowledge-based, and why?** *— 2018/19 P2b (1 EC)*

> **Answer.** **Ant systems** (marked answer): no knowledge base that a global inference component could query — only local probabilistic rules and pheromone tables. (A neural network *is* knowledge-based: net + trained parameters.)

**01.10 — Explain the difference between symbolic and statistical AI in a few words; give a typical method for each; name an advantage and a disadvantage of each.** *— SS 2019 A1 (8 EC)*

> **Answer.** Symbolic = knowledge as rules/logic, inference by derivation; statistical = experience from data, inference statistically. Methods: XPS/MBR/Prolog vs. neural networks/ant systems. Advantages: justified, general conclusions vs. correlations without causal laws. Disadvantages: cumbersome modelling, slow evaluation vs. easily wrong and unreliable.

**01.11 — How are Machine Learning and Neural Networks related? What is the difference between KBS and expert systems? What is the fundamental difference between ML and expert systems?** *— 2019/20 P1 (3 EC)*

> **Answer.** **NN ⊂ ML ⊂ AI**; **XPS ⊂ KBS**; **ML is case-based, XPS is rule-based** — knowledge enters inductively from data versus deductively from an expert.

**01.12 — Which advantage does technical diagnosis gain from MBR over XPS? What is the crucial difference? How is ML related to KBS and AI? Which feature of neural networks is worse than in all other AI approaches?** *— SS 2021 A1 (3 EC)*

> **Answer.** No expert acquisition, and unseen fault combinations are covered; the difference is the **content of the knowledge base** (structure + component behaviour vs. symptom→diagnosis). ML ⊂ AI, overlapping KBS via CBR. NN have **no justification** for their results.

**01.13 — Give two properties AI software should have that were not usual when AI arose. Why is ML popular in medical diagnosis? Which disadvantage of XPS can be countered by which other knowledge-based technology?** *— WS 2021/22 A1 (3 EC)*

> **Answer.** Handling of non-formalisable knowledge and of uncertain/incomplete data. ML: no closed-form specification, huge annotated image data, uncertain knowledge. XPS → **MBR** (knowledge from structure + component models instead of an incomplete symptom rule base).

**01.14 — You can solve a logistics problem with an OR method or an AI method — give a condition for each choice.** *— WS 2022/23 A1 (2 EC)*

> **Answer.** OR when the problem can be formalised exactly and the instance is small enough for an exact optimum; AI when it cannot be formalised or is NP-hard at the required size and a good solution in time suffices.

**01.15 — Name one typical technique of symbolic and one of statistical AI; give one advantage and one disadvantage each that the other does not have.** *— SS 2022 A1 (2 EC)*

> **Answer.** Symbolic: rule-based reasoning (advantage: justifies conclusions; disadvantage: needs domain knowledge). Statistical: ant systems/NN (advantage: no domain knowledge needed; disadvantage: can easily be wrong).

**01.16 — Name two properties of software that AI in particular requires, and sketch two typical AI architectures (one symbolic, one statistical).** *— SS 2023 A1 (4 EC)*

> **Answer.** Flexibility for non-formalised situations; handling uncertain/incomplete knowledge. Symbolic: KBS (KB + inference engine + dialog). Statistical: neural network (layers of weights) or ant system (pheromone tables + local rules).

<a id="q0117"></a>
**01.17 — Name a publicly criticised property, the technology that really has it, and the one that never has it.** *— WS 2023/24 A1 (2 BE); WS 2025/26 A1 (4 BE)*

*DE:* „Nennen Sie eine Eigenschaft, welche in der öffentlichen Kritik von KI-Systemen steht … Welche KI-Technologie weist diese Eigenschaft in der Tat auf … Welche … überhaupt nicht?"

> **Answer.** The **decisions are not traceable/justified** ("Die Lösung wird nicht begründet"). It holds for **neural networks / ML**; it never holds for **model-based reasoning** (every diagnosis follows from a causal model).

**01.18 — Are these typical AI goals: fast response time, flexible, broad application spectrum, provably correct?** *— SS 2024 A1 (1 BE)*

*DE:* „Geben Sie für folgende Eigenschaften an, ob sie ein typisches Ziel von KI-Systemen … sind: schnelle Antwortzeit, flexibel, sehr breites Anwendungsspektrum, mathematisch beweisbar korrekt."

> **Answer.** **No / Yes / Yes / No** (official nuance: fast response time is *No (Yes for NN)* — a practical requirement, not the defining goal).

**01.19 — Name one symbolic and one statistical technology and each one's advantage.** *— WS 2024/25 A1 (3 BE)*

*DE:* „Benennen Sie eine Technologie der symbolischen KI und eine der statistischen KI. Welchen Vorteil hat die symbolische KI …?"

> **Answer.** XPS (or MBR/CBR) vs. neural network (or ant system). Symbolic: **traceable, mathematically verifiable** results. Statistical: learns automatically from data without domain knowledge.

**01.20 — Why do real algorithms play no significant role in AI? Give at least two reasons.** *— SS 2025 A1 (2 BE)*

*DE:* „Warum spielen echte Algorithmen in der KI keine besondere Rolle? Geben Sie wenigstens 2 verschiedene Gründe an."

> **Answer.** The problems are **not exactly posed** (not mathematically specifiable), and for many of them **no efficient algorithm is known** (NP-hard). (Also: uncertain/incomplete knowledge; "good in time" instead of optimal.)

<a id="q0121"></a>
**01.21 — Which architecture is most used in symbolic AI? Describe it.** *— SS 2026 A1 (7 BE)*

*DE:* „Welche Architektur wird in symbolischer KI besonders häufig benutzt? Beschreiben Sie diese Architektur. Es geht auch mit einem Bild."

> **Answer.** The **KBS**: dialog component, **problem-solving component**, **knowledge base**, knowledge-acquisition component (+ explanation). The point of the design is the **separation of knowledge from control**.

<a id="4-2-chapter-02-logic-programming"></a>
### 4.2 Chapter 02 — Logic programming

**02.1 — Explain what a brother-in-law is according to each rule; define brother(X,Y); explain how Prolog finds all persons to whom Klaus is a brother-in-law.** *— 2015/16 P2 (7 EC)*

> **Answer.** Rule 1: brother of Y's spouse; rule 2: husband of Y's sibling. `brother(X,Y) :- male(X), sibling(X,Y).` Trace: male(klaus) ✓, married(klaus,erna) ✓, sibling(erna,Y) via child(erna,egon) & child(Y,egon) → **Y = bernd**.

**02.2 — Give one advantage and one disadvantage of a general logical problem solver as inference component; how must the formulae look for Prolog; one usable and one unusable formula; why not allow all formulae?** *— 2016/17 P2 (5 EC); 2017/18 P2 (5 EC); WS 2022/23 A2 (5 EC)*

> **Answer.** Advantage: solves problems generally, useful for rapid prototyping, mathematically secured. Disadvantage: poor runtime, formulae often not intuitive, some facts cannot be represented. Prolog needs **Horn clauses** (≤ 1 positive literal): `c :- a, b.` is fine, `a → b ∨ c` is not. All formulae impossible because satisfiability is **undecidable**.

<a id="q0203"></a>
**02.3 — Which answer does Prolog give for `?-uncle(egon,holger)` and `?-uncle(egon,klaus)`? Show in detail how it proceeds.** *— 2018/19 P3 (6 EC)*

> **Answer.** **No** and **Yes**. For holger: father(maria,holger) fails because `male(maria)` is not derivable; mother fails because `female(maria)` is missing → no. For klaus: father(erwin,klaus) via child(klaus,erwin) and male(erwin) → yes.

**02.4 — What is the goal of a logical problem solver? Why can it not always be achieved? What compromise does Prolog make? Are several rules a conjunction or a disjunction? Give a rule Prolog cannot express.** *— SS 2019 A2 (5 EC)*

> **Answer.** Automate derivability (theorem proving); undecidable in general; compromise = **Horn clauses**; the KB and each body are **conjunctions**, several clauses with the same head are a **disjunction**; impossible: `a ∨ b`.

<a id="q0205"></a>
**02.5 — Is Klaus a brother-in-law of Anna? Explain how Prolog proceeds. Does Prolog find out that Klaus is a brother-in-law of Susi?** *— WS 2019/20 P2 (8 EC)*

> **Answer.** Anna: **yes** — clause 1 → brother(klaus,Z) → male(klaus) + sibling(klaus,holger) via child(klaus,maria)/child(holger,maria) → married(holger,anna). Susi: **no** — clause 2 needs `married(klaus,Z)`, but the fact is `married(erna,klaus)` and there is no symmetry rule. `no` = not derivable, not false.

**02.6 — Which of these queries can be answered? State how Prolog behaves for the unanswerable one, name the guilty statement, and fix the code.** *— WS 2020/21 A1 (6 EC)*

> **Answer.** female(anna) **yes**, male(georg) **no**, female(georg) **loop**, mother(anna,georg) **yes**, uncle(holger,georg) **yes**. Guilty statement: `married(X,Y) :- married(Y,X).` Fix: two clauses `isMarried(X,Y) :- married(X,Y).` / `isMarried(X,Y) :- married(Y,X).` and use `isMarried` in mother/female.

**02.7 — Indicate for six formulae whether Prolog can express them directly, only after an equivalent transformation, or not at all.** *— SS 2021 A2 (4 EC)*

> **Answer.** (1) a∧b→c direct `c:-a,b.` (2) a∨b→c transform `c:-a. c:-b.` (3) a∨b **no** (4) a∧b direct as two facts (5) d∧b→a∧c transform into two rules (6) d∧b→a∨c **no**.

<a id="q0208"></a>
**02.8 — Which questions can be answered and what is the answer? For the unanswerable one: how does Prolog behave, which statement causes it, and how does the answer change after striking it?** *— WS 2021/22 A2 (8 EC)*

> **Answer.** isFriend(fridolin,knut) **yes**; jealous(knut,fridolin) **yes**; female(knut) **yes** (via clause 10 — logically absurd); jealous(erna,knut) **no answer** (infinite recursion through male↔jealous); strike clauses 9/10 → **no**.

**02.9 — Give one formula codable directly, one only after an equivalent transformation, and one not at all.** *— SS 2022 A2 (2.5 EC)*

> **Answer.** Direct: a∧b→c (`c:-a,b.`); transformed: a∨b→c ≡ (a→c)∧(b→c); impossible: a∨b (no unique minimal model).

**02.10 — Prolog tries to find a contradiction. To which problem is that equivalent? What property must the formulae have? Example and counter-example.** *— SS 2023 A2 (3 EC)*

> **Answer.** Equivalent to **derivability** ("does F follow?") / unsatisfiability of F ∪ {¬F}. Property: **Horn clauses**. Example `c:-a,b.`; counter-example `a∨b`.

**02.11 — Why can Prolog not describe all predicate-logic formulae? Give one that cannot be expressed even by rewriting.** *— WS 2023/24 A2 (2 BE)*

*DE:* „Warum bietet Prolog nicht die Möglichkeit, alle prädikatenlogischen Formeln zu beschreiben? Geben Sie eine … Formel an, welche nicht in Prolog ausgedrückt werden kann, auch nicht durch eine Umschreibung mit mehreren Formeln."

> **Answer.** Full predicate logic is **undecidable**, so an interpreter for all formulae could never terminate; Prolog restricts to Horn clauses. Counter-example: `a ∨ b` (two positive literals, no Horn-equivalent set).

**02.12 — Explain `:-` vs `:=`, including what may stand left and right.** *— SS 2024 A2 (3 BE)*

*DE:* „Erklären Sie den Unterschied zwischen dem Prologzeichen ‚:-' und dem Pascalzeichen ‚:=' …"

> **Answer.** `:-` is the rule operator: head :- body means body → head; left a predicate, right a conjunction of predicates; it declares knowledge and computes nothing. `:=` assigns the value of an evaluated expression to a variable.

**02.13 — Original goal, why unachievable, which workaround.** *— WS 2024/25 A2 (3 BE)*

*DE:* „Was war das ursprüngliche Ziel der logischen Programmierung? Warum konnte man dieses Ziel nicht erreichen? Welche Abhilfe …?"

> **Answer.** Derive all consequences from a formula set without writing an algorithm; undecidable (and NP-complete in the propositional case); workaround = restrict to **Horn clauses** with a fixed search strategy (top-down, left-to-right, backtracking, negation as failure).

**02.14 — Trace both queries.** *— SS 2025 A2 (4 BE)*

*DE:* „Welche Antwort gibt Prolog auf folgende Fragen: ?-child(liv,ada). ?-mother(ada,liv). Begründen Sie …"

> **Answer.** child(liv,ada): **no** (no matching fact, no clause with head child/2). mother(ada,liv): **yes** — clause 8 → parent(ada,liv) (fact 5) and female(ada) via sister(ada,egon).

**02.15 — (c∧d) ii) (a∧b)∨d. Welche … kann in Prolog dargestellt werden … und welche gar nicht?" → *Which of the two formulae can be represented in Prolog?*** *— WS 2025/26 A2 (5 BE)*

*DE:* „Betrachten Sie die folgenden logischen Formeln: i) (a∨b)

> **Answer.** (i) is Horn after splitting: `c:-a. d:-a. c:-b. d:-b.` (ii) is not: CNF (a∨d)∧(b∨d) has two positive literals per clause, and no equivalent Horn set exists.

**02.16 — Answer for glory and block Tweety.** *— SS 2026 A2 (4 BE)*

*DE:* „Welche Antwort gibt Prolog auf die Frage: ?-flies(glory) … Wie kann durch eine zusätzliche Regel verhindert werden, dass auf ?-flies(tweety) dieselbe Antwort gegeben wird?"

> **Answer.** glory: **yes** — bird(glory) via eagle and `not abnormal(glory)` succeeds by negation as failure. Block Tweety with the rule `abnormal(X) :- penguin(X).` (a fact `abnormal(tweety).` also works).

<a id="4-3-chapter-03-algorithmic-methods"></a>
### 4.3 Chapter 03 — Algorithmic methods

<a id="q0301"></a>
**03.1 — Draw the A\* search tree from G to E; then change a heuristic value so that it is (b) non-admissible but still monotone, (c) admissible but non-monotone / neither.** *— 2015/16 P3 (6 EC); SS 2019 A5 (4 EC); 2020/21 A2 (9 EC); SS 2023 A4 (5 EC); WS 2023/24 A5 (6 BE); WS 2024/25 A3 (6 BE); SS 2025 A4 (5 EC)*

![AI13-03_1.png](attachments/AI13-03_1.png)
*Source: `KlausurAAI2023WS.pdf` p.4*

> **Answer.** Compute true distances to the target by reverse Dijkstra, then run A\* (settle minimal f = g+h, write g behind each settled node, cross out the rest). Admissibility: h ≤ d. Monotonicity: h(u) ≤ h(v) + c(u,v) **on every edge**. Break admissibility by raising one h above its true distance; break monotonicity by lowering a successor's h (or increasing an edge) until one inequality fails.

<a id="q0302"></a>
**03.2 — Given a game tree with winning positions: which is found first by DFS, which by BFS, and what does best-first need?** *— 2016/17 P3 (4 EC)*

![AI13-03_2.png](attachments/AI13-03_2.png)
*Source: `finalexamAAI2016WSeng.pdf` p.4*

> **Answer.** DFS follows the leftmost child deepest (list the moves until a win); BFS finds the win with the **fewest moves** in level order; best-first needs an **evaluation label per node** (estimate of distance to a win) and then expands the minimal one — attach smaller values along the branch to D.

<a id="q0303"></a>
**03.3 — Compare DFS, BFS and best-first: memory, runtime, measure of problem size; which behaves worst with infinite spaces and how is that fixed?** *— 2017/18 P3 (5 EC); 2018/19 P4 (6 EC); WS 2021/22 A3 (3 EC); WS 2023/24 A4 (5 BE)*

> **Answer.** Measure = depth d. BFS exp time + exp space; DFS exp time + **linear** space O(b·d); best-first exp/exp, good on average; Dijkstra O(n²) time, O(n) space. Infinite spaces: DFS may follow an infinite branch forever → **bounded (iterative-deepening) DFS**. Special case of best-first with better worst case: shortest path with Dijkstra.

<a id="q0304"></a>
**03.4 — Explain informed vs uninformed search. Must best-first be informed? Must an informed strategy use best-first?** *— SS 2019 A3 (3 EC)*

> **Answer.** Informed uses a heuristic estimate of the remaining distance; uninformed has none. Best-first need not be informed (**Dijkstra**). An informed strategy need not be best-first (**optimistic hill climbing** is depth-first).

<a id="q0305"></a>
**03.5 — A 3×3 Latin square is filled by three solvers (complete testing, partial testing, forward checking). How many further assignment steps until each resets (2,2), and how many did it need to get there?** *— SS 2019 A8 (6 EC)*

![AI13-03_5.png](attachments/AI13-03_5.png)
*Source: `finalexamAAI2019SSeng.pdf` p.5*

> **Answer.** (a) C1 far more than 20 (81 complete grids), C2 = 3, C3 = 0. (b) C1: such an intermediate state does not exist; C2 = 9; C3 = 5 (every rejected try counts; FC never wastes a step).

<a id="q0306"></a>
**03.6 — CSP x+y+z<9, x·y>6, x·z>6: valid nodes per level, DFS/BFS paths, which is better.** *— WS 2019/20 P3 (9 EC); SS 2023 A3 (7 EC)*

*DE:* „Lösen Sie dieses Problem in einem Suchbaum mit 3 Suchebenen … Geben Sie alle gültigen Lösungen in Ebene 1 und 2 an sowie die erste gültige Lösung in Ebene 3 … Welches Verfahren ist hier besser?"

> **Answer.** Level 1: (1)…(8). Level 2: (1,7), (2,4), (2,5), (2,6), (3,3), (3,4), (3,5), (4,2), (4,3), (4,4), (5,2), (5,3), (6,2), (7,1). First level-3 solution: **(4,2,2)**. DFS visits 12 valid intermediate nodes, BFS all 22 → **DFS better** (fewer intermediate solutions before the first one).

**03.7 — Formalise the timetable constraints; why must f be injective, must t and r be?** *— SS 2021 A3 (7 EC); SS 2024 A3 (5 BE)*

*DE:* „Formulieren Sie die erforderlichen Nebenbedingungen mit Hilfe von Ungleichungen (≠) … Warum muss f als solches injektiv sein? Müssen auch die Komponentenfunktionen t und r injektiv sein?"

> **Answer.** t:C→T, r:C→R, f(x)=(t(x),r(x)). Same teacher: t(C1)≠t(C2), t(C3)≠t(C4). Same programme: t(C1)≠t(C3), t(C2)≠t(C5). Capacity: cap(r(C2))≥110 ⇒ r(C2)=R1, same for C5. One course per room and slot: ∀x≠y t(x)≠t(y) ∨ r(x)≠r(y) — exactly the injectivity of f. t and r need **not** be injective (same slot in different rooms; same room in different slots). Soft example: P1 does not teach at T1.

<a id="q0308"></a>
**03.8 — How does forward checking detect the dead end, in which column, and what changes with partial testing?** *— SS 2021 A4 (3 EC); WS 2023/24 A6 (2 BE); SS 2025 A6 (3 EC); WS 2025/26 A4 (6 BE)*

*DE:* „Erklären Sie, wie durch forward checking festgestellt werden kann, dass es keine Lösung gibt. Geben Sie an, in welcher Spalte … Was wäre anders, wenn Sie statt forward checking partial testing verwenden würden?"

![AI13-03_8.png](attachments/AI13-03_8.png)
*Source: `KlausurAI2025WS.pdf` p.2*

> **Answer.** FC recomputes the domains of all empty columns after every queen; the **first column whose domain becomes empty** (marked: column **6** in WS 2023/24, column **5** in WS 2025/26) proves non-extendability. Partial testing checks only placed queens, so it keeps placing and only fails when it tries that column (marked: tries (6,2), then column 7). Then backtrack to the last choice point.

<a id="q0309"></a>
**03.9 — In the HVV network from the main station to S Wedel: in which direction does Dijkstra expand fewer nodes, and where is the A\*/Dijkstra difference larger?** *— SS 2022 A3 (4 EC)*

![AI13-03_9.png](attachments/AI13-03_9.png)
*Source: `finalexamAAI2022SSeng.pdf` p.4*

> **Answer.** Dijkstra expands every node closer than 43 min to the start: **fewer when starting at S Wedel** (sparse suburb) than at the Hbf (dense centre). The A\* saving is **larger from the Hbf**, because the heuristic prunes the dense ball.

**03.10 — Which path does DFS find first, which BFS?** *— WS 2023/24 A3 (5 BE); SS 2025 A3 (4 EC); SS 2026 A3a (4 BE)*

*DE:* „Welcher Weg wird bei der Tiefensuche zuerst gefunden, wenn bei gleicher Priorität immer der kleinste Nachbarbuchstabe expandiert wird? Führen Sie dieselbe Aufgabe für die Breitensuche durch."

![AI13-03_10.png](attachments/AI13-03_10.png)
*Source: `KlausurKI2026SS.pdf` p.2*

> **Answer.** DFS: go to the alphabetically smallest neighbour and go deep (list the edges examined). BFS: expand level by level in alphabetical order; the first path found has the **fewest edges**. SS 2026 adds hill climbing: attach heuristic values decreasing along the fewest-edges path so the other procedure also finds it.

<a id="q0311"></a>
**03.11 — A\* returns a non-shortest path — which property fails where?** *— SS 2026 A4 (7 BE)*

*DE:* „Zeichnen Sie den Weg ein, den der A\*-Algorithmus … als ‚kürzesten Weg' findet, obwohl es nicht der kürzeste Weg ist. Welche notwendige Eigenschaft ist an welcher Stelle verletzt?"

![AI13-03_11.png](attachments/AI13-03_11.png)
*Source: `KlausurKI2026SS.pdf` p.3*

> **Answer.** **Monotonicity** fails on the edge C→G (h(C)=4 > h(G)+2=2), and h(C)=4 is also **not admissible** (true distance 3). Fix: set h(C)=2, then every edge inequality holds and the shorter path via C is found.

**03.12 — Tabu list: purpose, what it prevents, why the range is limited.** *— WS 2025/26 A5 (3 BE)*

*DE:* „Betrachten Sie die Technik der Tabuliste: Wo wird sie angewendet? Was soll sie vermeiden? Warum wird die Anzahl der Iterationen … begrenzt?"

> **Answer.** Used in the **second search method** (improving global solutions: min-conflicts/local search). It forbids re-using recently used edges (both directions) to prevent **cycles/oscillation** and to escape local minima. The range must end, otherwise all moves become tabu and good regions are locked out.

**03.13 — Why AI for timetabling, and which methods?** *— SS 2025 A5 (3 EC)*

*DE:* „Warum wird dafür ein KI-Verfahren genommen? Geben Sie wenigstens 2 verschiedene Gründe an. Wenn dafür ein Constraintverfahren eingesetzt wird, welche KI-Verfahren könnten dann verwendet werden?"

> **Answer.** NP-hard combinatorial optimisation; soft/preference criteria; heterogeneous constraints; dynamic changes. Methods: backtracking with partial testing/forward checking, min-conflicts, tabu list, simulated annealing (+ ant algorithms).

<a id="q0314"></a>
**03.14 — Contrast the Dijkstra and A\* search trees.** *— SS 2024 A4 (7 BE)*

*DE:* „Demonstrieren Sie den Unterschied zwischen den Algorithmen von Dijkstra und A\*: Zeichnen Sie den jeweils aufgebauten Suchbaum …"

![AI13-03_14.png](attachments/AI13-03_14.png)
*Source: `KlausurAAI2024SS.pdf` p.3*

> **Answer.** Dijkstra settles nodes in order of g and also settles nodes "to the side" whose g is smaller than the target distance; A\* settles in order of f = g+h and skips every node with f above the optimum. Class example: Dijkstra H,C,B,A,G,F,D vs. A\* H,C,B,F,D — same path H→F→D = 13.

<a id="q0315"></a>
**03.15 — What is admissibility? Is it granted here? Change an edge length so admissibility still holds but monotonicity fails.** *— WS 2020/21 A2c–d (3 EC)*

![AI13-03_15.png](attachments/AI13-03_15.png)
*Source: `finalexamAAI2020WSeng.pdf` p.2*

> **Answer.** h(u) ≤ d(u) for all u. Check node by node. Increase one edge (u,v) until h(u) > h(v)+c(u,v); true distances only grow, so admissibility remains.

<a id="4-4-chapter-04-knowledge-based-systems"></a>
### 4.4 Chapter 04 — Knowledge-based systems

<a id="q0401"></a>
**04.1 — Classify sentences by depth, accuracy and certainty (giraffe).** *— SS 2025 A7 (3 BE); also 2018/19 P6, 2020/21 A3*

*DE:* „Ordnen Sie jeder der folgenden Aussagen … jeweils 3 Charakterisierungen zu, jeweils eine für die Tiefe, eine für die Genauigkeit und eine für die Aussagesicherheit."

> **Answer.** Three independent dimensions: deep/shallow, exact/fuzzy, certain/uncertain. Marked: (a) flat, fuzzy, certain; (b) flat, fuzzy, uncertain; (c) deep, fuzzy, certain; (d) deep, fuzzy, certain ("usually/about/up to" ⇒ fuzzy; many sub-facts ⇒ deep).

<a id="q0402"></a>
**04.2 — Accuracy vs. probability, and why imprecise knowledge.** *— SS 2024 A11 (3 BE)*

*DE:* „Beschreiben Sie den Unterschied zwischen der Dimension Genauigkeit und der Dimension Wahrscheinlichkeit … Warum will man Wissen überhaupt unscharf beschreiben?"

> **Answer.** Accuracy summarises many values into a class ("hot"/"cold"); probability says how likely a statement is (0.9). Imprecise knowledge **limits the complexity of the rule base**; many rules do not hold absolutely.

**04.3 — Write a symptom rule, then contrast with model-based rules.** *— WS 2023/24 A8 (3 BE)*

*DE:* „Geben Sie eine Regel für ein symptombasiertes (nicht modellbasiertes) System an, die eine Situation beschreibt, in der Lampe 7 leuchtet und Lampe 6 nicht. Was ist der entscheidende Unterschied, wenn Sie stattdessen mit modellbasierten Regeln arbeiten?"

![AI13-04_3.png](attachments/AI13-04_3.png)
*Source: `KlausurAAI2023WS.pdf` p.6*

> **Answer.** Rule: `1 ok ∧ 2 ok ∧ 3 ok ∧ 4 ok ∧ 5 ok ∧ 6 def ∧ 7 ok ⇒ (6 leuchtet nicht ∧ 7 leuchtet)`. Model-based: rules are **local per component** and **per component type**, so there are far fewer and they are reusable (not object-specific).

**04.4 — Fault tree vs. decision tree; who builds/uses which; which technique.** *— SS 2025 A8 (4 EC); SS 2026 A5 (3 BE)*

*DE:* „Erklären Sie den Unterschied zwischen einem Fehlerbaum (fault tree) und einem Entscheidungsbaum (decision tree) … Zu welcher KI-Technik gehören diese beiden Bäume …?"

![AI13-04_4.png](attachments/AI13-04_4.png)
*Source: `KlausurAKI2025SS.pdf` p.5*

> **Answer.** Fault tree = causes ("possibly caused by"), easier for the expert to create; decision tree = questions, easier to use for a diagnosis. Both belong to **rule-based (heuristic) expert-system technology**. Marked advantages: fault tree "gives explanations, engineering-prone"; decision tree "faster to execute, software-prone".

**04.5 — In a fault tree, are several arrows leaving one node conjunctive or disjunctive? Give an example from the tree.** *— SS 2025 A8b*

> **Answer.** **Disjunctive**: "the battery may be discharged **or** have a loose wire" — any one cause suffices.

<a id="q0406"></a>
**04.6 — GDE adders/multipliers: why not all OK, why A2 alone is impossible, how conflicts narrow the faults.** *— SS 2026 A7 (8 BE)*

*DE:* „Begründen Sie, warum nicht alle Komponenten in Ordnung sein können. Begründen Sie, warum die Komponente A2 nicht als alleinige Fehlerquelle in Frage kommt. Geben Sie an, wie man durch Konfliktgenerierung erreicht, die fehlerhaften Komponenten einzugrenzen."

![AI13-04_6.png](attachments/AI13-04_6.png)
*Source: `KlausurKI2026SS.pdf` p.5*

> **Answer.** Normal propagation gives x=y=z=6 and g=12, but g=10 is observed ⇒ conflict {M1,M2,A1}; using g=10 gives y=4 and h=10≠12 ⇒ conflict {M1,M3,A1,A2}. A2 alone would leave all multipliers and A1 ok, hence g=12 — it does not hit the first conflict. Diagnoses are minimal hitting sets: M1, A1, {M2,M3}, {M2,A2}; each new measurement splits the set.

**04.7 — Misdiagnosis from modelling only normal behaviour; the missing fault constraint.** *— WS 2025/26 A6 (4 BE)*

*DE:* „Beschreiben Sie eine Situation, in der es zu einer Fehldiagnose kommen kann, wenn nur das normale Verhalten … beschrieben wird … Führen Sie … ein physikalisch sinnvolles Constraint für Fehlverhalten ein."

![AI13-04_7.png](attachments/AI13-04_7.png)
*Source: `KlausurAI2025WS.pdf` p.3*

> **Answer.** L1 dark, L2 lit: with normal-only models, "battery/wire faulty **and** L2 faulty (yet lit)" survives, although it is physically impossible. Constraint (marked): **"defective lamps do not light"** — a faulty lamp with no voltage difference is dark; battery faulty ⇒ minus = ground.

**04.8 — Most probable diagnosis with normal-only constraints, then with wire 2 known defective.** *— SS 2024 A7 (3 BE)*

*DE:* „Falls es nur Constraints für den Normalzustand gibt, welches ist die wahrscheinlichste Diagnose? … und es beobachtet werde, dass Leitung 2 defekt ist …"

![AI13-04_8.png](attachments/AI13-04_8.png)
*Source: `KlausurAAI2024SS.pdf` p.5*

> **Answer.** (a) **L6 defective, all others ok** — lamp failures (0.1) are more likely than wire failures (0.05). (b) With wire 2 certainly defective no lamp has supply, so "7 lit" forces **L7 defective** — exactly the physically impossible diagnosis that fault models must exclude.

<a id="q0409"></a>
**04.9 — Conflicts as tuples, then all preferred diagnoses.** *— WS 2023/24 A9 (3 BE); WS 2024/25 A6 (3 BE); WS 2025/26 A7 (3 BE); SS 2023 A9; SS 2024 A9; SS 2025 A9*

*DE:* „Gegeben sei ein System mit 4 Komponenten. Jede Komponente kann 3 Verhaltensmodi haben … Stellen Sie die Konflikte als Tupel dar. Geben Sie alle präferierten Diagnosen an."

> **Answer.** Translate each verbal condition into a vector (0 = irrelevant, 1 = ok, 2..k = faults). Consistency: the candidate contains no conflict. Preferred: no consistent candidate is component-wise better. Worked WS 2024/25: conflicts (1 3 1 1), (3 3 3 3) ⇒ (1 1 1 1). WS 2025/26: (2 1 1), (2 2 2) ⇒ (1 1 1).

<a id="q0410"></a>
**04.10 — Add a conflict and give the new preferred diagnoses.** *— 2018/19 P7; WS 2023/24 A9c; WS 2024/25 A6c; WS 2025/26 A8c*

*DE:* „Nehmen Sie jetzt noch die Schlussfolgerung hinzu … Geben Sie die neuen präferierten Diagnosen an."

> **Answer.** Check the old diagnoses against the new conflict, drop the inconsistent ones, and generate successors by raising **one** mode of a component **inside the new conflict**; keep those that are consistent and not preferred by another diagnosis. WS 2024/25: +(1 0 1 1) ⇒ (2 1 1 1), (1 1 2 1), (1 1 1 2).

<a id="q0411"></a>
**04.11 — Which conflict is still relevant for this set of preferred diagnoses?** *— SS 2024 A8 (3 BE); WS 2025/26 A8b,d (2 BE)*

*DE:* „Welcher Konflikt ist für diese Menge von präferierten Diagnosen noch relevant?"

> **Answer.** c is relevant for d iff **c_i = 0 or c_i ≥ d_i** for all components. WS 2025/26: before the new conflict **both** are relevant; afterwards only (2 2 2 2 2). SS 2024 drill: d1 both, d2 only c2, d3 neither.

**04.12 — Mark the preference network: consistent candidates and preferred diagnoses, then update.** *— WS 2023/24 A9/A10; WS 2024/25 A7 (3 BE)*

*DE:* „Streichen Sie im … Präferenznetz alle nicht konsistenten Kandidaten durch und umkreisen Sie die präferierten Diagnosen … Welche fallen jetzt weg, welche kommen hinzu?"

![AI13-04_12.png](attachments/AI13-04_12.png)
*Source: `KlausurAKI2024WS.pdf` p.4*

> **Answer.** A candidate is consistent if it contains no conflict; the preferred ones are the maximal consistent corners (no consistent successor). Example from the slides: conflicts 001, 110, 020 ⇒ **212 and 132**. For a new conflict, only successors obtained by raising a mode **inside** it can appear.

<a id="q0413"></a>
**04.13 — Compute ATMS labels and name the conflicts.** *— WS 2023/24 A10 (3 BE); WS 2024/25 A8 (4 BE); WS 2025/26 A9 (6 BE)*

*DE:* „Gegeben sei ein ATMS mit den folgenden Elementen … Berechnen Sie die Labels der Knoten D und E … Benennen Sie die Konflikte."

![AI13-04_13.png](attachments/AI13-04_13.png)
*Source: `KlausurAI2025WS.pdf` p.5*

> **Answer.** Justification A₁∧…∧Aₙ ⇒ C: label(C) = **cross product** of the antecedent labels, then remove contradictory and non-minimal environments. Label(⊥) = the **minimal conflicts**. A node with environment ∅ holds unconditionally (observation). Worked pattern in [04. Knowledge-Based Systems](04-knowledge-based-systems.md) §6.2.

<a id="q0414"></a>
**04.14 — One decisive advantage per pair: XPS vs. CBR, CBR vs. MBR, MBR vs. XPS.** *— WS 2023/24 A7 (2 BE); WS 2024/25 A5 (3 BE)*

*DE:* „Nennen Sie jeweils einen entscheidenden Vorteil für den Einsatz: a) Expertensystem-Technik gegenüber fallbasierter Technik …"

> **Answer.** CBR over XPS: little human effort (no expert interview). MBR over CBR: mathematically secured, justifiable result (and unseen faults). XPS over MBR: much better response time and generally applicable (2024/25: "nachvollziehbar"). 2024/25 also: CBR over MBR — generally applicable.

**04.15 — From which knowledge types does the knowledge base of a model-based system consist, and how does it differ from a general rule-based system?** *— 2016/17 P7 (1 EC)*

> **Answer.** **System model** (structure: which components of which type, connected how) + **component models** (normal and fault behaviour per type). A rule-based KB stores symptom→diagnosis associations for one object; the model-based one stores local behaviour per type, acquired automatically and reusable.

**04.16 — Which elements does component modelling consist of?** *— 2016/17 P8 (3 EC)*

> **Answer.** Behavioural modes (finite, 1 = ok), variables (≤ 10 values), **ports** (variables at connections; values must agree from both sides), constraints (per component, mode-dependent), control actions, observations. Internal variables ≠ port variables.

<a id="q0417"></a>
**04.17 — Describe the candidate generation: interface, preferred diagnoses, and the updating procedure when a new conflict occurs.** *— SS 2022 A5 (3.5 EC)*

> **Answer.** Input: old conflicts + old maximum preferred diagnoses, plus new conflicts. Output: preferred candidates consistent with all conflicts. Update: test old diagnoses → remove inconsistent → generate successors by raising one mode inside the new conflict → keep consistent, non-dominated ones (truncate at a successor already preferred by another diagnosis).

<a id="q0418"></a>
**04.18 — Name two advantages of the KBS techniques / explain rule-based reasoning.** *— 2019/20 P5; 2020/21 A6; WS 2021/22 A5 (3–5 EC)*

> **Answer.** Symptom-based: fast runtime, expert's own terminology; MBR: automatic acquisition, reusable, provable; CBR: no expert, learns from cases, very fast. Rule-based reasoning: knowledge as IF-THEN rules, inference by chaining (forward/backward), justifications from the rule chain.

<a id="4-5-chapter-05-ant-algorithms"></a>
### 4.5 Chapter 05 — Ant algorithms

<a id="q0501"></a>
**05.1 — ABC update for the ant's path, one destination only.** *— WS 2025/26 A10 (6 BE); also 2015/16 P8, 2017/18 P9, 2018/19 P10, SS 2021 A8, WS 2022/23 A12, WS 2024/25 A14*

*DE:* „Erklären Sie, wie die Routingtabelle nach dem ABC-Verfahren aktualisiert wird, wenn eine künstliche Ameise den Weg A,D,E nimmt … c1=6 und c2=1 … nur die Information zum Ziel E."

![AI13-05_1.png](attachments/AI13-05_1.png)
*Source: `KlausurAI2025WS.pdf` p.6*

> **Answer.** Only the row of the target and the column of the next hop used. t = **total time from that node to the destination along the ant's path**; ΔP = c1/t + c2; used entry (P+ΔP)/(1+ΔP), all others P/(1+ΔP). Marked example 2018/19: t = 3+4 = 7, ΔP = 3, D: 13/16, others 1/16.

<a id="q0502"></a>
**05.2 — Which part of the table is relevant for an ant from A to F? Give the starting table if all directions are equally likely.** *— 2015/16 P8a; WS 2017/18 P9a; 2018/19 P10a*

> **Answer.** The row of the destination and, at every node the ant passes, the column it actually used. Equal probabilities: every neighbour gets 1/deg(node) (4 neighbours ⇒ 0.25 each).

**05.3 — Which path does the first ant take in the TSP if all pheromones are equal and it always chooses the most probable edge?** *— 2016/17 P9a; 2020/21 A9a*

![AI13-05_3.png](attachments/AI13-05_3.png)
*Source: `finalexamAAI2016WSeng.pdf` p.10*

> **Answer.** With constant τ, p ∝ η^β = (1/d)^β, so it takes the **shortest available edge** at every node — the greedy nearest-neighbour tour.

**05.4 — After that one ant: which edges have higher/lower pheromone than average? Do any edges have more than before? On which parameter does that depend?** *— 2016/17 P9b–c; 2020/21 A9b*

> **Answer.** Tour edges are reinforced (+1/L), all others evaporate ⇒ tour edges above average, rest below. Compared with **before**, an edge gains iff 1/L > ρ·τ — i.e. it depends on the **evaporation rate ρ** (and on L, τ).

**05.5 — One advantage of probabilistic decisions and one of evaporation.** *— WS 2023/24 A14a (4 BE)*

*DE:* „Geben Sie jeweils einen Vorteil der in Ameisenalgorithmen praktizierten Probabilistik und Verdunstung an."

> **Answer.** Probabilism: alternatives stay reachable, the colony adapts to changes, no premature commitment. Evaporation: obsolete information disappears, so routes that became bad can be abandoned; pheromone values stay bounded.

**05.6 — Evaporation for shortest path vs. round trip.** *— WS 2023/24 A14b*

*DE:* „Skizzieren Sie …, wie die Verdunstung … praktiziert wird: Unterscheiden Sie zwischen Verfahren zur Bestimmung des kürzesten Weges und … der kürzesten Rundreise."

> **Answer.** Shortest path (ABC): **no separate phase** — renormalising by 1/(1+ΔP) implicitly evaporates the alternatives. TSP (ACO): an **explicit phase** τ ← (1−ρ)τ on all edges before reinforcement, because each ant only reinforces its own edges.

<a id="q0507"></a>
**05.7 — Why are ant algorithms used mainly for round trips and not for shortest paths, although nature uses them for the latter?** *— WS 2017/18 P10b; WS 2023/24 A15 (1 BE); SS 2022 A9c; SS 2025 A14c; SS 2026 A9b*

> **Answer.** For shortest paths exact fast algorithms exist (Dijkstra/A\*); ants pay off only when the graph is unknown/unstable or changes faster than recomputation. TSP/VRP is **NP-hard**, so a heuristic is justified even in the static case.

<a id="q0508"></a>
**05.8 — Two differences between the TSP and shortest-path ant methods.** *— SS 2026 A8a (6 BE); SS 2023 A12*

*DE:* „Nennen Sie 2 Merkmale, in denen sich ein Ameisenverfahren zur Bestimmung der kürzesten Rundreise von einem zur Bestimmung des kürzesten Weges unterscheidet."

> **Answer.** Any two: pheromones normalised as probabilities per destination (ABC) vs. separate edge pheromones; update per ant vs. per batch; implicit vs. explicit evaporation; per-destination tables vs. global tour values.

**05.9 — What is stored in the pheromones for tour planning? Characterise those relevant for a node.** *— WS 2017/18 P10a (3 EC)*

> **Answer.** τ_ij on each **edge**: how promising it was to go from i directly to j in earlier tours. For a node i one stores all incident edges plus η_ij = 1/d_ij; unlike ABC there is no per-destination table.

<a id="q0510"></a>
**05.10 — TSP: initial pheromone 2 (or 1), one ant's tour; apply evaporation ρ and reinforcement 1/L; give the new values.** *— SS 2019 A10 (4 EC); SS 2025 A13 (4 EC)*

![AI13-05_10.png](attachments/AI13-05_10.png)
*Source: `finalexamAAI2025SSeng.pdf` p.9*

> **Answer.** τ ← (1−ρ)τ on all edges, then add 1/L to every edge of the tour. SS 2025 (τ0=1, ρ=0.5, all six tours): τ(AB) = 1.0556, τ(AC) = 1.0152, τ(AD) = 0.9040.

**05.11 — How are good and bad tours distinguished, and why don't pheromones grow forever?** *— SS 2026 A8b*

*DE:* „Für jede Ameise … wird der Pheromonwert der ersten Kante … erhöht. Erklären Sie, wie dann zwischen guten und schlechten Rundreisen unterschieden wird. Und wie wird erreicht, dass die Pheromonwerte nicht ins Unendliche steigen?"

> **Answer.** The reinforcement is **proportional to quality (1/L)** — shorter tours deposit more. Evaporation (1−ρ) removes a fixed fraction each cycle, so values converge instead of growing.

<a id="q0512"></a>
**05.12 — Which property must hold for ants to beat Dijkstra/A\*? Which disadvantages do they have anyway?** *— SS 2022 A9 (3 EC); SS 2025 A14; SS 2026 A9a*

> **Answer.** Dynamic/unknown environment, decentralised, no time for full computation. Disadvantages: no optimality guarantee, slow convergence, parameter tuning, probabilistic results, continuous ant overhead.

<a id="4-6-chapter-06-machine-learning-foundations"></a>
### 4.6 Chapter 06 — Machine learning foundations

**06.1 — What is the goal of unsupervised learning? Name a feature it should determine and describe how k-means does it.** *— 2018/19 P8 (3 EC)*

> **Answer.** Find structure/categories without labels; the feature is the **cluster membership**; k-means alternates assigning points to the nearest centroid and recomputing centroids until stable.

<a id="q0602"></a>
**06.2 — Determine the value of the given clustering with the 2-means criterion; find a better division.** *— WS 2020/21 A8 (6 EC); SS 2024 A12 (5 BE); WS 2024/25 A13 (4 BE)*

> **Answer.** J = Σ over clusters Σ over points of the **squared** distance to the centroid. 2020/21: 8.5 → better {(1,1)} | {rest} = 1.333. SS 2024: 13 → {(1,2),(1,1)} | {(3,4),(4,4)} = 1. WS 2024/25: mean deviation 1.697 (variance 20) → 0.4 (variance 1).

<a id="q0603"></a>
**06.3 — What is the purpose of the k-means criterion? Does the problem belong to supervised or unsupervised learning?** *— SS 2022 A8*

> **Answer.** It measures the within-cluster variance; minimising it makes the clusters compact. **Unsupervised** (no labels).

**06.4 — Decisive k-means drawback that x-means removes.** *— WS 2023/24 A13 (1 BE)*

*DE:* „Wenn eine beliebige Punktemenge mit der k-means-Methode auf Cluster untersucht werden soll, welches ist ein entscheidender Nachteil, welcher durch die x-means-Methode behoben wird?"

> **Answer.** k must be **fixed in advance**; x-means determines an "optimum" k by splitting clusters while the criterion improves.

<a id="q0605"></a>
**06.5 — Explain cross-validation.** *— WS 2023/24 A12 (2 BE)*

*DE:* „Erklären Sie die Trainingsmethode Cross Validation."

> **Answer.** Split the training set into two (or more) parts, train on one and test on the other, then swap; k-fold = repeat over all parts. Purpose: estimate the test error without touching the real test set.

<a id="q0606"></a>
**06.6 — Supervised vs. unsupervised + typical application.** *— WS 2024/25 A10 (2 BE)*

*DE:* „Erklären Sie den Unterschied zwischen supervised und unsupervised learning. Geben Sie eine typische Anwendung von unsupervised learning an."

> **Answer.** Supervised: training data with labels, learn input→output. Unsupervised: no labels, find structure. Application: customer segmentation, anomaly detection, clustering of large data.

<a id="q0607"></a>
**06.7 — Permutation importance and its drawback.** *— WS 2024/25 A11 (2 BE)*

*DE:* „Wie kann man die Relevanz (Importance) eines Features nachprüfen durch Permutation? Was ist der Nachteil, wenn man nur die aktuellen Features bewertet?"

> **Answer.** Shuffle one feature's values, keep the model, measure the performance drop — a large drop = important. Drawback: it only ranks **existing** features; it cannot discover that a new or combined feature would be better.

<a id="q0608"></a>
**06.8 — Feature vectors, similarity, one-hot.** *— SS 2025 A11 (3 BE)*

*DE:* „Durch welche mathematische Struktur lassen sich Daten mit mehreren Features darstellen? Was ist … für zwei beliebige Daten mit ähnlichen Features obligatorisch? … Vorteil von one-hot encoding …?"

> **Answer.** Vectors of the **same dimension**; similar features must give a **small distance**. One-hot: all category pairs get the same distance (√2), no artificial order — a single numeric component would make Cat–Mouse twice as far as Cat–Dog.

**06.9 — In which feature does the knowledge base of a neural network differ fundamentally from classical case-based systems? Name an advantage of each.** *— 2018/19 P9; SS 2019 A7 (3 EC each)*

> **Answer.** NN stores **implicit weights**, CBR stores **explicit cases** and a similarity measure. Advantage NN: generalises to unseen inputs, compact, fast; advantage CBR: transparent (precedent), no training, easy to extend.

<a id="4-7-chapters-0708-neural-networks-optimisation-regularisation"></a>
### 4.7 Chapters 07–08 — Neural networks, optimisation, regularisation

<a id="q0701"></a>
**07.1 — Output, MSE, one weight update.** *— SS 2024 A10 (6 BE); WS 2024/25 A9 (5 BE); SS 2021 A6 (3 EC); SS 2022 A6; SS 2023 A10*

*DE:* „Berechnen Sie die Ausgabe … den gemittelten quadratischen Fehler … Aktualisieren Sie das Gewicht w11 bei einer Lernrate von 0.1."

![AI13-07_1.png](attachments/AI13-07_1.png)
*Source: `KlausurAAI2024SS.pdf` p.7*

> **Answer.** Forward with the given weights (identity activation unless stated); MSE = (1/m)Σ(o−t)² (state ½ or 1/m); ∂L/∂w = δ·(input of the edge), δ_out = (o−t)·g′(z) and δ_hidden = g′(z)·Σ w δ; w ← w − α·∂L/∂w. SS 2024 marked: outputs 18/18, MSE 36, but its w11 = 6.6 contradicts gradient descent (4.8) — state your convention.

<a id="q0702"></a>
**07.2 — Output, node→edge conversion, and when it is impossible.** *— WS 2023/24 A11 (5 BE); SS 2025 A10 (4 BE)*

*DE:* „Berechnen Sie den Output zum gegebenen Input. Formen Sie das in ein äquivalentes Netz um, in dem die Gewichte in den Kanten stehen … Beschreiben Sie eine Eigenschaft …, die es unmöglich macht, … umzuwandeln."

![AI13-07_2.png](attachments/AI13-07_2.png)
*Source: `KlausurAAI2023WS.pdf` p.8*

> **Answer.** A node computes W·(incoming vector) — multiply the matrices along the path. Each **row** of W becomes one outgoing edge, each column one incoming edge. Impossible (marked): **different values within one matrix row** (a row must collapse to one scalar), and **entries ≠ 1 in the output layer**.

<a id="q0703"></a>
**07.3 — The matrices contain the weights of the neurons; apply the vector … disregard the activation function.** *— WS 2019/20 P7 (4 EC)*

![AI13-07_3.png](attachments/AI13-07_3.png)
*Source: `finalexamAAI2019WSeng.pdf` p.8*

> **Answer.** Multiply successively: output = W₂·(W₁·x); with identity activation the network is a matrix product.

**07.4 — Classify the neurons into input, intermediate and output layer.** *— WS 2020/21 P7*

![AI13-07_4.png](attachments/AI13-07_4.png)
*Source: `finalexamAAI2020WSeng.pdf` p.6*

> **Answer.** Input neurons = one per input variable (pass-through); hidden = no direct contact with input or output; output = one per output variable. A bias node belongs to no layer and always feeds 1.

**07.5 — What is a dropout and what is it good for? Name a network type with the same purpose.** *— SS 2021 A6c (2 EC); SS 2023 A11 (2 EC)*

> **Answer.** Randomly chosen connections are ignored during training, so unimportant features lose influence and the net does not overfit. Same purpose: **convolutional networks** (weight sharing reduces the free parameters).

**07.6 — What does the Nabla operator stand for — vector or matrix? Give 3 reasons why nonlinear functions are needed for derivatives.** *— SS 2023 A10 (3 EC)*

> **Answer.** ∇ collects the partial derivatives; a **vector** with as many entries as parameters. Nonlinearity: (1) otherwise the composition is linear and depth is useless, (2) its derivative is a factor in every δ, (3) only nonlinear activations allow non-separable functions (XOR) and bounded gradients.

**07.7 — Characterise both phases of backpropagation. Is the minimised error a training or a test error?** *— SS 2019 A8 (3 EC)*

> **Answer.** Forward: compute layer by layer to the output and evaluate the loss. Backward: from the output, compute each neuron's contribution and adjust the weights proportionally (learning rate). It is the **training error**; the test error is only estimated afterwards.

**07.8 — Why is a non-zero training error an advantage?** *— SS 2024*

> **Answer.** Zero training error means memorising → overfitting; a small residual (learning rate ≪ 1, regularisation) improves generalisation.

**07.9 — What is L2 regularisation, and why is it called weight decay?** *— not asked in any paper (answered from the book; likely 30-min Part-2 style)*

> **Answer.** J + (λ/2)‖w‖², gradient +λw; with plain SGD w ← (1−αλ)w − α∇L, i.e. every step multiplies the weights by a factor < 1 — they decay.

**07.10 — Why must dropout be scaled at test time?** *— not asked in any paper*

> **Answer.** Training keeps a unit only with probability p, so the expected activation is p·a; at test all units are active. Either multiply the weights by p at test or divide by p during training (inverted dropout).

<a id="4-8-chapters-0910-image-fundamentals-and-cnns-part-3"></a>
### 4.8 Chapters 09–10 — Image fundamentals and CNNs (Part 3)

**09.1 — Describe the process of filtering an image with a 1×1 kernel; name the two problems of filtering.** *— Exercise I; test exam style*

> **Answer.** Sliding window; H and W unchanged; a 1×1 kernel can reduce dimensionality in z. Problems: **border** and **intensity range**.

<a id="q0902"></a>
**09.2 — Calculate the result of a 3×3 mean filter at the marked points.** *— Test exam Ex3.1 (2 pts)*

![AI13-09_2.png](attachments/AI13-09_2.png)
*Source: `KI-WS2025-Test-Exam.pdf` p.5 (printed p. 23) — the grid with the three marked points*

> **Answer.** Sum the nine neighbours and **divide by 9** (the marked sheet prints the sums 20/38/37 — read the wording; a "Mittelwertfilter" divides).

<a id="q0903"></a>
**09.3 — When does a filter give a high response? Is the Gaussian an edge detector? What is the idea of LoG?** *— Exercise I*

> **Answer.** High where the kernel's structure matches the image structure. Gaussian = smoothing, not an edge detector. LoG = Gaussian ∗ Laplacian (smooth, then differentiate), giving the Marr–Hildreth/Mexican-hat kernel.

<a id="q0904"></a>
**09.4 — T/F: image data has exactly one coordinate system; T/F: the Gaussian is an edge detector; T/F: HoG uses codebooks.** *— Exercise I*

> **Answer.** False (world/camera/image), False (smoothing), False (codebooks = Bag of Words).

<a id="q0905"></a>
**09.5 — Why can objects be measured in medical images? What does isotropic mean?** *— Exercise I*

> **Answer.** The spacing is stored in the header, so the physical extent of a pixel/voxel is known. Isotropic = equal spacing in x, y, z.

<a id="q1001"></a>
**10.1 — How many feature maps for 64×64×3, kernel 11, 32 filters? How many parameters?** *— Exercise II*

> **Answer.** **32** maps; parameters 32·(11·11·3+1) = **11 648**.

<a id="q1002"></a>
**10.2 — Explain zero padding; what is the output size?** *— Exercise II*

> **Answer.** Add zeros around the border so the kernel fits and the size is preserved: out = ⌊(in+2p−k)/s⌋+1; "same" with k=3, s=1 ⇒ p=1.

**10.3 — Calculate the receptive field of a 3×3 followed by a 5×5 conv layer.** *— Exercise II*

> **Answer.** **7×7** (r ← r + (k−1)·j, j unchanged for s=1). Two 3×3 also give 5×5; three 3×3 give 7×7.

<a id="q1004"></a>
**10.4 — Advantage of average pooling over max pooling? How many parameters does a 2×2 max pooling have?** *— Exercise II*

> **Answer.** Average keeps the context/background and gives smoother gradients; max keeps the strongest response (marked as noise-robust). Pooling has **0** parameters.

<a id="q1005"></a>
**10.5 — Name three advantages of batch normalisation; name three disadvantages of sigmoid; relation between filters and biases.** *— Exercise II; test exam 2.1 (5 pts)*

> **Answer.** BN: reduces internal covariate shift, allows higher learning rates, stabilises/regularises. Sigmoid: saturates (kills gradients), not zero-centred, exp() expensive. Biases: **one per filter** (= number of activation maps).

**10.6 — What did two 3×3 convs in VGG achieve vs. AlexNet? Name four GoogLeNet changes vs. VGG16.** *— Exercise II*

> **Answer.** Same 5×5 receptive field with fewer weights (18 vs 25 per channel pair) and an extra non-linearity. GoogLeNet: Inception modules, 1×1 dimension reduction, global average pooling instead of FC, no large FC stack (+ auxiliary classifiers).

**10.7 — Explain a residual block; Basic vs. Bottleneck; ResNeXt.** *— Exercise II*

> **Answer.** conv→BN→ReLU→conv→BN→**add identity**→ReLU. Basic = two 3×3; Bottleneck = 1×1↓ → 3×3 → 1×1↑ (ResNet-50+). ResNeXt: grouped convolutions (split–transform–merge), cardinality as new dimension.

**10.8 — T/F: stride tells how many layers per kernel; T/F: two 3×3 = one 5×5; T/F: max pooling is noise-robust.** *— Test exam Ex1*

> **Answer.** False, True, True (marked).

<a id="q1009"></a>
**10.9 — How many parameters for a conv layer with 64 filters, 5×5, RGB input?** *— Test exam Ex3.2 (2 pts)*

> **Answer.** 64·3·5·5 + 64 = **4864**.

<a id="4-9-chapters-1112-rnn-lstm-and-attention-part-3"></a>
### 4.9 Chapters 11–12 — RNN/LSTM and attention (Part 3)

<a id="q1101"></a>
**11.1 — State the hidden-state formula of a vanilla RNN and name the learnable components.** *— Test exam 2.2.1 (2 pts)*

> **Answer.** h_t = tanh(W_hh h_{t−1} + W_xh x_t + b_h); inputs h_{t−1} and x_t; the weights are the same at every step.

<a id="q1102"></a>
**11.2 — Describe the two problems when training a vanilla RNN and one fix each.** *— Test exam 2.2.2 (4 pts)*

> **Answer.** Many factors of W ⇒ largest singular value > 1 explodes (fix: **gradient clipping**), < 1 vanishes (fix: architecture change /**LSTM**).

**11.3 — T/F: RNNs have an internal state computed sequentially; T/F: a different weight matrix per time step; T/F: LSTMs solve vanishing gradients.** *— Exercise III*

> **Answer.** True; False (same matrix; encoder and decoder separate); True.

**11.4 — Explain truncated BPTT; name the three training phases of ChatGPT-3.** *— Exercise III*

> **Answer.** Cut the sequence into segments, backprop per segment, carry the hidden state on ("long forward, short backward"). Phases: unsupervised → supervised → RL with human feedback.

**11.5 — Two decoder inputs in seq2seq without attention; formula for the context vector.** *— Exercise III*

> **Answer.** Initial state s₀ and context vector c; c_t = Σ_i a_{t,i} h_i.

**11.6 — T/F: attention weights are computed directly from the hidden states; difference attention layer vs. self-attention.** *— Exercise III*

> **Answer.** False — first alignment scores e_{t,i}, then softmax. In self-attention the **queries** are also derived from the input vectors.

**11.7 — T/F: permuting the input vectors of a self-attention layer permutes the outputs; disadvantages of RNNs vs. self-attention; T/F: ViT needs little data.** *— Exercise III*

> **Answer.** True; RNNs compute hidden states sequentially → hard to parallelise; False ("needs massive data").

<a id="q1201"></a>
**12.1 — Why does seq2seq need attention?** *— handout 5.1 (no paper task)*

> **Answer.** The encoder squeezes everything into h_T — a bottleneck; attention gives a new context vector at every decoder step.

<a id="q1202"></a>
**12.2 — Describe the transformer block.** *— handout 5.4*

> **Answer.** Self-attention (only interaction between vectors) → residual → layer norm → MLP per vector → residual; 12 blocks, D_Q = 512, 6 heads (Vaswani 2017).

<a id="q1203"></a>
**12.3 — Describe the ViT pipeline.** *— handout 5.4*

> **Answer.** Split into N = HW/P² patches → flatten to P²C → project to D → prepend CLS → add positional embeddings → transformer encoder → CLS into the MLP head.

<a id="4-10-out-of-scope-questions-from-the-old-papers-not-in-chapters-0112"></a>
### 4.10 Out-of-scope questions from the old papers (not in chapters 01–12)

| topic | question | one-line answer |
|---|---|---|
| Ontology (14 exams) | What is the goal of the Semantic Web? Why are WWW standards insufficient? | machine-readable meaning; HTML only describes layout, not semantics |
| Ontology | Difference RDF vs. RDFS | RDF = triples (facts); RDFS adds classes, hierarchies, domain/range |
| Ontology | What is an added-value service? | a service composed from existing lower-level services |
| Ontology | How to connect a new category into an existing ontology? | attach it below the best-matching existing category (subclassOf) |
| Game AI (8 exams) | Why is Go harder than chess for computers? | branching factor and positional intuition; solved by ML (AlphaGo) |
| Game AI | What is minimax / alpha-beta? | evaluate the game tree assuming optimal play; beta cut-offs prune |
| NLP (2 exams) | Sapir–Whorf hypothesis | language shapes thought; motivates language models |
| NLP | language processing vs. language understanding | processing = manipulating strings; understanding = meaning/inference |

---

<a id="5-the-ten-recurring-question-templates"></a>
## 5. The ten recurring question templates

| # | template | how often | years | what changes | recipe |
|---|---|---|---|---|---|
| 1 | **Trace a Prolog query** | 8× | 2015, 2018, 2019/20, 2020/21, 2021/22, 2025, 2026 | the family/circuit KB; sometimes a looping rule | clause order → substitution → subgoal ✓/✗ → answer; say "no = not derivable"; if it loops, name the rule |
| 2 | **A\* search tree + heuristic surgery** | 10× | 2015–2026 | graph, start/target, which property to break | compute true distances, run A*, then violate admissibility (raise h) or monotonicity (lower a successor's h) |
| 3 | **Conflicts → preferred diagnoses** | 8× | 2018/19–2025/26 | #components, #modes, then "add a conflict" | vector per verbal condition; consistent = contains no conflict; preferred = component-wise minimal; update by raising one mode inside the new conflict |
| 4 | **ATMS labels** | 4× | 2023/24, 2024/25, 2025/26 | the DAG; whether a new observation arrives | label = cross product of antecedent labels, minus inconsistent/non-minimal; label(⊥) = minimal conflicts |
| 5 | **ABC pheromone-table update** | 7× | 2015, 2017, 2018, 2021SS, 2022/23, 2024/25, 2025/26 | c1, c2, the ant's path | t = time of the **whole remaining path**; ΔP = c1/t + c2; used entry (P+ΔP)/(1+ΔP), others P/(1+ΔP) |
| 6 | **CSP search tree + DFS/BFS count** | 4× | 2019/20, 2023SS | the constraint system | validity = each constraint individually still satisfiable; enumerate levels; count only valid nodes |
| 7 | **n-queens forward checking** | 4× | 2021SS, 2023/24, 2025SS, 2025/26 | the stuck placement | name the column whose domain empties; PT notices one column later |
| 8 | **k-means "value" + better partition** | 4× | 2020/21, 2024SS, 2024/25 | the points, k | centroid = mean; J = Σ squared distances; move the obvious outlier; recompute |
| 9 | **Parameter count (FC / conv)** | 3× | Exercise I, test exam 3.2 | input size, classes, filters | FC: in·out+out; conv: k·k·C_in·C_out + C_out |
| 10 | **"Which technology / which advantage"** | 12× | 2015–2026 | the pair asked about | one keyword per point: XPS traceable, MBR justified/reusable, CBR little effort; NN black box |

---

<a id="6-solution-quality-audit"></a>
## 6. Solution-quality audit

| status | papers |
|---|---|
| **marked solution booklet found** | 17 of 18 exams (all except 2015/16) — 18 booklets, all **scans** |
| booklet read page by page and quoted in chapters 01–12 | 2018WS, 2019SS, 2019WS, 2020WS, 2021SS, 2021WS, 2023SS, 2023WS, 2024SS, 2024WS, 2025SS, 2025WS, 2026SS |
| booklet exists but only spot-checked | 2016WS, 2017WS, 2022SS, 2022WS, 2024SS (partly) |
| **no booklet** | `finalexamAAI2015WSeng` |

**Answers in the notes that are NOT marked** (and are labelled as such):
- chapter 01: Q14 (2015 routing software) — no booklet exists.
- chapter 04: the ATMS label tasks of 2023/24, 2024/25, 2025/26 — the booklets were not deciphered for those figures; the note teaches a verified own example instead.
- chapter 06: all k-means exam values were **computed and brute-forced**, not read from a marked page.
- chapter 07: the SS 2024 booklet's $w_{11}$ update (6.6) **contradicts** gradient descent (4.8) — both are shown.
- chapter 09: the test exam's box-filter numbers (20/38/37) are **sums**, not means — flagged in the note.
- chapters 10–12: no marked solutions exist for Exercise II and for most Part-3 items; the answers are derived.
- chapter 12: the $\sqrt{d_k}$ variance argument and the LN/residual justifications are book/general, not slide text.

---

<a id="7-mock-exams-and-a-7-day-plan"></a>
## 7. Mock exams and a 7-day plan

<a id="mock-a-part-1-60-min-50-points-all-tasks-from-ws-2023-24-the-richest-paper"></a>
### Mock A — Part 1, 60 min, 50 points (all tasks from **WS 2023/24**, the richest paper)

| # | task | chapter | pts |
|---|---|---|---|
| 1 | A1 criticised property (a/b/c) | 01 | 2 |
| 2 | A2 why not all predicate formulas + counter-example | 02 | 2 |
| 3 | A3 DFS/BFS paths A→M | 03 | 5 |
| 4 | A4 complexity DFS/BFS/best-first + infinite spaces | 03 | 5 |
| 5 | A5 A* B→G + (b) non-admissible-but-monotone + (c) neither | 03 | 6 |
| 6 | A6 n-queens forward checking vs partial testing | 03 | 2 |
| 7 | A7 pairwise advantages XPS/CBR/MBR | 04 | 2 |
| 8 | A8 symptom rule for "7 lit, 6 dark" | 04 | 3 |
| 9 | A9 conflicts as tuples + preferred diagnoses | 04 | 3 |
| 10 | A10 ATMS labels D/E + conflicts | 04 | 3 |
| 11 | A11 node→edge weights + "is it deep?" | 07 | 5 |
| 12 | A12 cross-validation | 06 | 2 |
| 13 | A14 advantage of probabilistic + evaporation | 05 | 4 |
| 14 | A15 why TSP and not navigation | 05 | 1 |
| | **sum** | | **45** |
*(45 of the paper's 50 points; the remaining 5 are Ontology tasks A16/A17 — out of scope.)*

<a id="mock-b-part-1-60-min-50-points-mix-of-newer-part-1-only-style"></a>
### Mock B — Part 1, 60 min, 50 points (mix of newer Part-1-only style)

| # | task | chapter | pts |
|---|---|---|---|
| 1 | 2026SS A1 KBS architecture description | 01 | 7 |
| 2 | 2025SS A2 Prolog trace (ada) | 02 | 4 |
| 3 | 2026SS A3 DFS vs BFS + hill climbing | 03 | 6 |
| 4 | 2026SS A4 A* returns a non-shortest path | 03 | 7 |
| 5 | 2025/26 A4 8-queens forward checking | 03 | 6 |
| 6 | 2025/26 A6 fault model "defective lamps do not light" | 04 | 4 |
| 7 | 2025/26 A7 conflicts → preferred diagnoses | 04 | 3 |
| 8 | 2025/26 A8 update + relevance | 04 | 5 |
| 9 | 2025/26 A9 ATMS labels + conflicts | 04 | 6 |
| 10 | 2023/24 A1 criticised property (short) | 01 | 2 |
| | **sum** | | **50** |

<a id="mock-c-part-2-part-3-60-min-total-30-30"></a>
### Mock C — Part 2 + Part 3, 60 min total (30 + 30)

**Part 2 (30 min, 22 pts — the old papers weight ML tasks this way):**

| # | task | chapter | pts |
|---|---|---|---|
| 1 | 2024/25 A10 supervised vs unsupervised | 06 | 2 |
| 2 | 2024/25 A11 permutation importance | 06 | 2 |
| 3 | 2024/25 A13 3-cluster deviation vs a better partition | 06 | 4 |
| 4 | 2024SS A12 2-cluster variance + better system | 06 | 5 |
| 5 | 2023/24 A13 k-means disadvantage → x-means | 06 | 1 |
| 6 | 2023/24 A12 cross-validation | 06 | 2 |
| 7 | 2024SS A10 forward/MSE/update w11 (α=0.1) | 07 | 6 |
| | **sum** | | **22** |

**Part 3 (30 min, 15 pts):**

| # | task | chapter | pts |
|---|---|---|---|
| 1 | Test exam Ex1 (10 T/F) | 09–12 | 5 |
| 2 | Test exam Ex2.1.1–2.1.3 (sigmoid, biases, batch norm) | 10 | 5 |
| 3 | Test exam Ex3.1 box filter at three points | 09 | 2 |
| 4 | Test exam Ex3.2 conv parameters 64×5×5 RGB | 10 | 2 |
| 5 | Exercise III: hidden-state formula (1 pt) + the two training problems (as oral drill) | 11 | 1 |
| | **sum** | | **15** |

<a id="7-day-revision-plan-exam-day-per-exam-prep-tue-09-feb"></a>
### 7-day revision plan (exam day per `Exam Prep`: Tue 09 Feb)

| day | chapters | concrete past tasks |
|---|---|---|
| 1 | 01 + 02 | 2026SS A1; 2018/19 P3; 2025SS A2 |
| 2 | 03 | 2023/24 A3–A6; 2026SS A3/A4 |
| 3 | 04 | 2023/24 A7–A10; 2025/26 A6–A9 |
| 4 | 05 + Mock A | 2024/25 A14/A15; write Mock A under time |
| 5 | 06 + 07 | 2024/25 A10–A13; 2024SS A10/A12 |
| 6 | 09 + 10 | Exercise I + Exercise II + test exam Ex3 |
| 7 | 11 + 12 + Mock B/C | Exercise III; Mock B under time; skim formula sheets |

---

<a id="8-formula-definition-sheet-one-screen-per-part"></a>
## 8. Formula / definition sheet (one screen per part)

**Part 1**
- AI = practically relevant ∧ (not mathematically specifiable ∨ NP-hard); XPS ⊂ KBS; MBR = structure + component models; criticised property → MBR never.
- Prolog: Horn clause = ≤ 1 positive literal; `:-` = reversed →; if `a∨b→c` then `c:-a. c:-b.`; `no` = not derivable.
- BFS exp/exp, DFS exp/**linear**, best-first exp/exp, Dijkstra O(n²)/O(n); A*: f=g+h, admissible h≤d, monotone h(u)≤h(v)+c.
- CSP: out validity = each constraint individually satisfiable; forward checking = domains; tabu = no re-use.
- KBS vectors: 1 = ok, 2..k = faults, 0 = irrelevant; diagnosis = consistent candidate; preferred = component-wise minimal; relevance: c_i=0 ∨ c_i ≥ d_i.
- ATMS: label = set of environments (∧ inside, ∨ outside); label(⊥) = minimal conflicts.
- ABC: ΔP = c1/t + c2, t = whole remaining path; used (P+ΔP)/(1+ΔP), others P/(1+ΔP).
- ACO: p ∝ τ^α η^β; τ ← (1−ρ)τ; Δτ = 1/L.

**Part 2**
- k-means: J = Σ Σ ‖x−μ_c‖²; assign → recompute means → repeat; local optimum; x-means finds k.
- FC params = in·out + out; conv params = k·k·C_in·C_out + C_out.
- Backprop: δ_out = (o−t)g′(z); δ_hidden = g′(z)Σwδ; w ← w − α∂L/∂w; state the loss factor.
- L2: J + λ/2‖w‖²; SGD ⇒ w ← (1−αλ)w − α∇L; dropout: train with prob p, scale by p at test.
- ViT: N = HW/P², patch dim P²C, MHA params 4D².

**Part 3**
- Convolution: I′(u,v) = ΣΣ I(u+x,v+y)H(x,y); border + intensity range; Gaussian σ=1: 0.37/0.61/1.0 (sum 4.90); LoG = G∗L.
- CNN: out = ⌊(in+2p−k)/s⌋+1; RF: r ← r+(k−1)j, j ← js; 3×3 then 5×5 = 7.
- RNN: h_t = tanh(W_hh h_{t−1} + W_xh x_t + b_h); LSTM: i,f,o,g = σ,σ,σ,tanh(W[h,x]+b); c_t = f⊙c_{t−1}+i⊙g; h_t = o⊙tanh c_t.
- Attention: E = QKᵀ/√D_Q, A = softmax(E,dim1), Y = AV; transformer block = MHA → residual → LN → MLP → residual.

---

<a id="sources"></a>
## Sources

- **Exams:** `finalexamAAI2015WSeng` … `finalexamAAI2025SSeng`, `finalexamAI2022WSeng` (14 English files); `KlausurAAI2023WS`, `KlausurAAI2024SS` (= `KlausurAKI2024SS`), `KlausurAKI2024WS`, `KlausurAKI2025SS`, `KlausurAI2025WS`, `KlausurKI2026SS` (9 German files)
- **Booklets:** `LsgKlausurAKI2016WS` … `LsgKlausurKI2026SS` (18 scans)
- **Part 3:** `WS25/KI-WS2025-Test-Exam.pdf`, `-Solution.pdf`, `WS25/KI-WS2025-01/02/03-04-Exercise.pdf`, `WS25/part_3_ex_solutions.pdf`
- **Chapter notes 01–12** for the topic mapping and the per-task descriptions

**What could not be verified**
1. Per-task points for the older papers (2015–2019): the layout mixes points into the task text; only the totals (45/40/50) are reliable. Rows with `—` mean "not extracted".
2. The Part-2 / Part-3 point split of the new 120-minute exam: Part 1 states "50 BE = 50 %"; how the remaining 50 % is divided between Parts 2 and 3 is **not stated in any file**.
3. The 2024 SS booklet `LsgKlausurAAI2024SS` (14 pages) appears to contain **both** the German and the English version; it was only partly read.
4. No booklet exists for 2015; chapter 01's Q14 (routing software) is therefore unmarked.
5. `part_3_handouts.pdf` lacks the CNN section (chapter 10) and section 4 (chapter 11 lives in `KI-WS2025-04-Handout.pdf`) — noted in those chapters.

> Task numbers follow the English papers; the German papers and the handwritten booklets number continuously across the whole exam. When a paper exists in both languages, it is **one** exam — the frequency table counts it once.

Related: [AI Final Exam – Study Guide](exam-prep.md) · [12. Attention and Vision Transformers](12-attention-and-vision-transformers.md)
