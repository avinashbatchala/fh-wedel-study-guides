> **Scope:** knowledge representation and the three dimensions of knowledge quality; the technical-diagnosis interface; symptom-based diagnosis (fault tree vs. decision tree); model-based diagnosis (GDE, component models, fault models); candidate generation (vectors, preference, updates, relevance); conflict generation and ATMS (environments, labels, minimal conflicts); the comparison of the reasoning techniques.
>
> **Sources:** `AI4.pdf` (43 slides), `AI4Details.pdf` **slides 1–26 only**, WS 2024 variants `AAI4.1/4.2/4.3/4.3Details/4.4/4.5`, `AAISummary` §4.1–4.5, exams 2015–2026.
>
> **Exam weight:** together with chapter 03 this is the largest block of Part 1 — **2 to 9 points per exam**, usually 2–4 separate tasks (classification, fault tree, preferred diagnoses, ATMS labels, pairwise advantages).
> **Excluded:** `AI4Details.pdf` after slide 26 (value propagation architecture) and the extended diagnostic repair functionality.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| Topic | Slides | Exams |
|---|---|---|
| Representation + 3 dimensions of knowledge | AI4 2–5 | 2018, 2020WS, 2021WS, 2024SS, 2025SS |
| Diagnosis interface (base functionality) | AI4 6–7 | 2016, 2018 |
| Symptom-based reasoning, fault/decision tree | AI4 8–14 | 2019SS, 2023WS, 2024SS, 2025SS, 2026SS |
| Model-based reasoning, GDE, three bulbs | AI4 15–28 | 2015, 2016, 2021SS, 2024SS, 2025WS, 2026SS |
| Component modelling (modes, ports, variables) | AI4 29–35 | 2016, 2021SS |
| Candidate generation, preference, relevance | AI4Details 1–14 | 2018, 2020WS, 2022SS, 2023SS, 2023WS, 2024SS, 2024WS, 2025WS |
| Conflict generation, TMS/ATMS, labels | AI4Details 15–26 | 2020WS, 2023WS, 2024WS, 2025WS |
| Comparison of techniques | AI4 36–43, AAI4.5 | 2015, 2023WS, 2024WS |

---

<a id="1-definitions"></a>
## 1. Definitions

<a id="1-1-knowledge-representation-and-classification-ai4-slides-25"></a>
### 1.1 Knowledge representation and classification (AI4 slides 2–5)

> **Definition (KBS, recap of ch. 01).** $\text{data} + \text{processing rules} = \text{knowledge} + \text{problem solver} = \text{KBS}$.

Three **representations** (the "How?"):

| Form | Knowledge is … | Inference by |
|---|---|---|
| **Logic** | atoms/facts + if-then rules | resolution, unification |
| **Functional** | data + functions, constraints | function evaluation |
| **Object-oriented** | objects + methods, frames, semantic networks | compiler / interpreter |

> **Definition (three dimensions of knowledge quality, the "What?").** The dimensions are **mutually independent**:
> 1. **deep vs. shallow** — is the statement composed of smaller units / does it explain the reasons? (model-based vs. universally valid)
> 2. **certain vs. uncertain** — what is the probability of the statement? (deterministic vs. probabilistic)
> 3. **exact vs. fuzzy** — how accurate is the statement? (quantitative vs. qualitative)

**The train example (slide 4) — the distinction certainty/accuracy in one table:**

| Sentence | certain/uncertain | exact/fuzzy |
|---|---|---|
| The train comes in 10 minutes | certain | exact |
| The train comes in **about** 10 minutes | certain | **fuzzy** |
| The train comes **probably** in 10 minutes | **uncertain** | exact |
| The train comes probably in about 10 minutes | uncertain | fuzzy |
| P(train in 10 min) = 0.9 | uncertain | exact |
| Plausibility range (0.05; 0.95) | uncertain | exact |

**Marked exam sentences (SS 2025, task 7 — giraffe):**
a) "A giraffe is a big animal" → **flat, fuzzy, certain** (one number/class, no reasoning).
b) "The giraffe is presumably between 10 and 12 years old" → **flat, fuzzy, uncertain**.
c) "A giraffe has a rather high blood pressure. It needs it to supply the brain with oxygen over the long neck" → **deep, fuzzy, certain**.
d) "…usually only 1 calf, after more than 14 months, up to 6 m high, about 2.50 m long neck with 7 vertebrae" → **deep, fuzzy, certain** (deep because it decomposes into many sub-facts; fuzzy because of *usually / about / up to*).

**Marked exam sentences (WS 2020/21, task 9 — car):** "maximum speed 170 km/h" → flat, exact, certain; "many cylinders, each ≥ 4 valves" → deep, qualitative, certain; "quite long and wide, weighs a lot, consumes a lot" → deep, qualitative, certain; "I suppose it was extremely expensive" → flat, qualitative, **probabilistic**; "cost 40 761 EUR" → flat, exact, certain. *Which could be a fuzzy system's answer?* b), c), d) — because they are qualitative.

**Why fuzzy/uncertain knowledge at all (SS 2024 marked answer):** precision **limits the complexity of the rule base**; many rules simply do not hold absolutely or for exact values. Accuracy summarises many values into a class ("hot"/"cold" instead of 37.2 °C); probability states how likely a value is ("50 % the patient has measles").

<a id="1-2-the-diagnosis-interface-ai4-slides-67"></a>
### 1.2 The diagnosis interface (AI4 slides 6–7)

> **Definition (technical diagnosis).**
> **Input:** set certain control inputs, observe the values that depend on them.
> **Output:** a **unique instruction which component to repair how**.
> This is where all diagnostic systems are **identical** — they differ only in knowledge acquisition, knowledge structure and knowledge processing.

<a id="1-3-terminology-of-the-gde-approach-ai4details-slides-24-learn-verbatim"></a>
### 1.3 Terminology of the GDE approach (AI4Details slides 2–4 — learn verbatim)

> **Definition (component / component type).** A component is the unit whose behaviour is classified ("diagnosed"), usually numbered 1…n. A component type collects components of the same behaviour.

> **Definition (behavioural mode).** A specific behaviour of all components of a type, usually numbered 1…k, where **1 = ok** and 2…k are fault modes (ordered by probability).

> **Definition (candidate).** An assignment of **exactly one** behavioural mode to **each** component: `(2 1 3 1 1 2 1)`.

> **Definition (conflict).** An assignment of exactly one behavioural mode to **some** components, written with 0 = "no statement": `(0 1 0 0 0 2 0)` means "it is inconsistent that component 2 is in mode 1 **and** component 6 is in mode 2".

> **Definition (diagnosis).** A candidate that contains **no** conflict.

> **Definition (preference).** Candidate A is preferred to B iff A's mode is **≤** B's mode for **every** component (component-wise, mode 1 "best"). Example: (1 1 1 1 1 1 1) is preferred to (1 2 1 1 1 1 1).

> **Definition (maximum preferred diagnosis).** A diagnosis for which **every preferred candidate contains a conflict** — i.e. it is maximal w.r.t. the preference relation. This is what "the best diagnosis" means in the course.

> **Definition (minimal conflict).** A conflict is minimal if **no other conflict is contained in it** (componentwise: wherever the smaller conflict has a non-zero entry, the larger one has the same entry). Example: `(0 1 0 0)` is contained in `(1 1 0 1)`, so the latter is not minimal — and only minimal conflicts are handed to the candidate generator.

<a id="1-4-tms-atms-terminology-ai4details-1723"></a>
### 1.4 TMS/ATMS terminology (AI4Details 17–23)

> **Definition (propositional node / justification).** A node represents an arbitrary proposition. A **justification** $A_1\land A_2\land\dots\land A_n \Rightarrow C$ makes a new proposition from antecedents; the antecedents are a **conjunction**.

> **Definition (contradiction node $\bot$).** A proposition that holds by no means; if it must hold, the underlying assumptions are contradictory.

> **Definition (ATMS assumption).** A special propositional node, here "component *i* is in behavioural mode *m*".

> **Definition (environment).** A **conjunction of assumptions** under which a proposition holds; it need not be complete (it is an arbitrary candidate, like a conflict).

> **Definition (label).** The **set of environments** of a node. Different environments need **not** be consistent with each other; the proposition already holds under the **disjunction** of the environments.

> **Definition (conflict / nogood).** An environment of the label of the contradiction node — i.e. a set of behavioural-mode assignments of which **at least one must be faulty**. This is exactly the GDE notion of a conflict, which is why both use the same vector notation.

**Reading the label notation.** A label $\{\{a_1,a_2\},\{a_3\}\}$ means: the proposition holds if $a_1\land a_2$, **or** if $a_3$ — i.e. **inside** an environment it is a conjunction, **between** environments a disjunction.

---

<a id="2-intuition-and-analogies"></a>
## 2. Intuition and analogies

| Concept | Intuition | Analogy |
|---|---|---|
| deep vs. shallow knowledge | shallow = the association only; deep = the mechanism behind it | "the fuse blows when the kettle is on" vs. "the current exceeds the rating because the element shorted" |
| symptom-based diagnosis | store the expert's associations fault ↔ symptom and navigate them | a printed troubleshooting booklet |
| fault tree | expert writes *possible causes* under a fault, top-down | a fishbone diagram of causes |
| decision tree | expert writes *questions* whose answers lead to the cause | the call-centre script ("is the lamp lit? → yes → …") |
| model-based diagnosis | simulate the device; a violated model *is* the fault | a mechanic with a wiring diagram instead of a list of symptoms |
| conflict | a set of assumptions that cannot all be true at once | several suspects with a proven alibi together |
| candidate / diagnosis | one complete "who is faulty" table | a betting slip with one prediction per match |
| preference | "as healthy as possible": fewer and less severe faults first | triage: treat the mildest explanation that fits |
| maximum preferred diagnosis | no healthier consistent explanation exists | the first diagnosis the doctor would defend |
| ATMS environment | one parallel world of assumptions | one whiteboard per hypothesis |
| label | all worlds in which the proposition holds | the list of scenarios that would explain the reading |
| minimal conflict | drop every redundant assumption | the smallest alibi that breaks |

---

<a id="3-symptom-based-diagnosis-ai4-slides-814"></a>
## 3. Symptom-based diagnosis (AI4 slides 8–14)

**Input to the knowledge base:** causing and manifest faults of the overall system, possible symptoms (measurements), and **relations between faults and symptoms** (rules). Symptoms may **confirm**, **explain** or **exclude** a fault.

**Structure:** a **semantic network**; feasible special cases are **fault trees** and **decision trees**. The inference engine navigates the network, starting either from a suspected fault or from an observed symptom, and evaluates/fires rules (including probabilities and fuzzy rules).

![AI4-slide10.png](attachments/AI4-slide10.png)

**Fault tree** (picture above): the root is the observed fault ("engine does not start"), edges are "possibly caused by", leaves are elementary causes (battery discharged, loose wire, ignition flaw); symptoms hang off causes with "explains"/"excludes".

**Decision tree** (slide 11): internal nodes are **questions** ("Does the starter try to start the engine?"), edges are the answers, leaves are diagnoses.

**Marked comparison (SS 2026, task 5):** the **fault tree is easier for the expert to create** (he knows causes, not questions); the **decision tree is easier to use for a diagnosis** (follow the answers). Both belong to **rule-based (heuristic) expert-system technology** — the precise answer, not just "knowledge-based reasoning".

**Conjunctive or disjunctive? (SS 2025, task 8).** Several "possibly caused by" arrows leaving the **same node of a fault tree** are **disjunctive**: "the battery may be discharged **or** have a loose wire". (In a decision tree the branches are alternatives that **exclude** each other, because the answer to a question is unique.) Marked advantages of the two trees: fault tree "gives explanations, **engineering-prone**"; decision tree "**faster to execute, software-prone**".

<a id="3-1-advantages-and-disadvantages-slides-1314"></a>
### 3.1 Advantages and disadvantages (slides 13–14)

| Property | + / − | Reason |
|---|---|---|
| Structure follows the expert's terminology | **+** | the expert can maintain the acquisition component himself |
| | **−** | acquisition costs a lot of time |
| Knowledge is stored goal-oriented | **+** | fast runtime diagnosis |
| | **−** | the knowledge base is hard to alter, reusability is a fundamental problem (partial reuse methods exist) |
| No deep knowledge | **+** | in principle every domain is feasible |
| | **−** | the base is often incomplete, confusing and hard to verify — "a lot of knowledge bases contain faults" |

<a id="3-2-the-recurring-exam-task-write-a-symptom-rule-ws-2023-24-task-8"></a>
### 3.2 The recurring exam task: write a symptom rule (WS 2023/24, task 8)

*DE:* „Geben Sie eine Regel für ein symptombasiertes (nicht modellbasiertes) System an, die eine Situation beschreibt, in der Lampe 7 leuchtet und Lampe 6 nicht."

**Marked answer:**

$$\text{1 ok} \land \text{2 ok} \land \text{3 ok} \land \text{4 ok} \land \text{5 ok} \land \text{6 def} \land \text{7 ok} \;\Rightarrow\; (\text{6 leuchtet nicht}) \land (\text{7 leuchtet})$$

i.e. the rule enumerates the **mode of every component** and concludes the whole symptom pattern. Note that "6 def" must appear in the premise, otherwise the rule would predict 6 lit.

**Part b) — the model-based alternative:** "Die Regeln werden für jede Komponente **lokal** modelliert. Der Vorteil ist, dass es deutlich **weniger Regeln** gibt und diese **komponententyp-spezifisch** (nicht objekt-spezifisch) modelliert werden können."

---

<a id="4-model-based-diagnosis-ai4-slides-1528"></a>
## 4. Model-based diagnosis (AI4 slides 15–28)

**Goal:** fast knowledge acquisition **and** an exact, provable solution; the challenge is a reasonable runtime response.

**Two knowledge components:**
1. **System model** — which components of which type are connected how (available from CAD data).
2. **Component models** — how the values at the ports depend on each other, for **normal** and for **fault** behaviour; modelled **once per component type** and therefore reusable in every system that contains this type.

**Structure of the knowledge base:** a **constraint network** assembled automatically, structured by assigning constraints to components and ports and variables to components and ports.

**Base functionality = conflict-driven search (slide 18):** assume a fault mode → simulate → is the result consistent with the measurements? If yes, the fault assumption is the diagnosis; if no, **revise the fault assumption**.

![AI4-slide21.png](attachments/AI4-slide21.png)

<a id="4-1-the-gde-addermultiplier-example-worked-completely"></a>
### 4.1 The GDE adder–multiplier example — worked completely

**System:** three multipliers $M_1(a,b)$, $M_2(c,d)$, $M_3(e,f)$ feed adders $A_1(x,y)=g$, $A_2(y,z)=h$; inputs $a,b,c,d,e,f = 2,3,2,3,2,3$; observations $g=10$, $h=12$.

**Step 1 — propagate the normal behaviour:**
$x=6\ \{M_1\}$, $y=6\ \{M_2\}$, $z=6\ \{M_3\}$, then $g = x+y = 12\ \{M_1,M_2,A_1\}$ — but $g=10$ is observed ⇒ **conflict $C_1=(1\ 1\ 0\ 1\ 0)$** in the order $(M_1,M_2,M_3,A_1,A_2)$.

**Step 2 — use the observation to derive new values:** from $g=10$ and $x=6$: $y = g-x = 4\ \{M_1,A_1\}$. Then $h = y+z = 4+6 = 10\ \{M_1,M_3,A_1,A_2\}$ — but $h=12$ ⇒ **conflict $C_2=(1\ 0\ 1\ 1\ 1)$**.

**Step 3 — diagnoses = minimal hitting sets** of $\{C_1,C_2\}$:

| Diagnosis | Which conflict it hits | Faults |
|---|---|---|
| **(2 1 1 1 1)** | $C_1$ | single fault $M_1$ |
| **(1 1 1 2 1)** | $C_1$ (and $C_2$) | single fault $A_1$ |
| **(1 2 2 1 1)** | $C_1$ via $M_2$, $C_2$ via $M_3$ | double fault $M_2,M_3$ |
| **(1 2 1 1 2)** | $C_1$ via $M_2$, $C_2$ via $A_2$ | double fault $M_2,A_2$ |

*Verified by recomputation* (exhaustive enumeration of all $2^5$ candidates with the preference relation). The slide prints the first three and ":" for the rest.

**Step 4 — what the extended functionality does with it:** the four diagnoses are not distinguishable yet; the system proposes a **measurement** (e.g. measure $x$) that splits the set best, and only then gives the unique repair instruction.

**Intuition.** The GDE never simulates all $k^n$ candidates: each conflict prunes a whole region of the assumption space, which is why the diagnostic cycle is "hypothesise → propagate → conflict → regenerate".

<a id="4-2-why-only-normal-behaviour-is-not-enough-the-three-bulb-here-three-lamp-problem"></a>
### 4.2 Why only normal behaviour is not enough — the three-bulb (here: three-lamp) problem

![AI4-slide26.png](attachments/AI4-slide26.png)

Observation: $L_1,L_2$ dark, $L_3$ lit. GDE finds three diagnoses:
1. $(B\ ok, L_1\ faulty, L_2\ faulty, L_3\ ok)$ — plausible;
2. $(B\ faulty, L_1\ ok, L_2\ ok, L_3\ faulty)$ — **physically impossible**, but not contradictory;
3. $(B\ faulty, L_1\ ok, L_2\ ok, L_3\ ok)$ — even worse.

**Reason:** the model only says what a component does *when ok*. A faulty lamp "may do anything", including **lighting without voltage** — so diagnosis 2 cannot be excluded. If rules are only evaluated when their antecedents have actual values, diagnosis 3 cannot be excluded either (no voltage value is computed anywhere — "incomplete inference ability of the problem solver").

![AI4-slide28.png](attachments/AI4-slide28.png)

**Fix — fault models:** add physical constraints for the fault modes, e.g.

$$\text{Battery faulty} \Rightarrow (\text{minus} = \text{ground}),\qquad \text{Lamp faulty} \land (a_1 = \text{supply}) \land (a_2 = \text{supply}) \Rightarrow (z = \text{dark}).$$

Then "a faulty lamp cannot be lit" and "a faulty battery cannot supply voltage" — diagnoses 2 and 3 disappear.

**Marked exam version (WS 2025/26, task 6), two lamps $L_1,L_2$:**
a) $L_1$ dark, $L_2$ lit: the only explanation that suggests itself is that the battery or $W_1/W_3$ is faulty — but then $L_2$ would be dark too, so the "normal-behaviour-only" model would also accept "battery faulty **and** $L_2$ faulty (and lit anyway)".
b) Physically meaningful constraint: **"Defekte Lampen leuchten nicht"** (a defective lamp does not light) — equivalently the rule above: a faulty lamp with equal port values is dark.

<a id="4-3-component-modelling-vocabulary-slide-31-a-classic-2-point-question"></a>
### 4.3 Component modelling vocabulary (slide 31 — a classic 2-point question)

| Element | Meaning | Pitfall |
|---|---|---|
| **Behavioural modes** | the modes searched in diagnosis; **finite** domain (< 10 values) | mode 1 must be "ok" |
| **Variables** | carry values; used in the constraints; constraints compute new values | internal variables ≠ port variables |
| **Ports** | the variables at the connection to an adjacent component | values at a connection must agree from both sides |
| **Constraints** | behavioural rules inside one component, usually valid only under one mode | |
| **Control actions** | variables/values to be set + how hard it is to set them | |
| **Observations** | variables that can be measured + accessibility | |

---

<a id="5-candidate-generation-ai4details-514"></a>
## 5. Candidate generation (AI4Details 5–14)

**Task.** Given old conflicts (and the maximum preferred diagnoses for them) plus new conflicts, compute the **maximum preferred candidates consistent with all conflicts**.

**Diagnostic cycle (slide 6):** update focus → value propagation → conflict generation → candidate generation → focus test. Focus holds only the best maximum preferred diagnoses; the rest are **pending**, ordered by probability, and are dragged in later ("**lazy evaluation**").

![AI4Details-slide09.png](attachments/AI4Details-slide09.png)

**Reading the preference web (slides 8–10).** Every candidate is a corner of an $n$-dimensional grid; arrows point from a candidate to its **preference successors** (one component one mode worse). `111` is the minimum preferred, `333` the maximum. Conflicts (`001, 110, 020` in the picture) delete whole regions; the remaining **maximal** consistent corners are the maximum preferred diagnoses — for that picture **212 and 132** (independently enumerated: 10 consistent candidates, exactly these two maximal — the slide's own update section confirms `{212, 132}`).

<a id="5-1-worked-example-a-4-components-3-modes-with-an-update-ws-2024-25-task-6"></a>
### 5.1 Worked example A — 4 components, 3 modes, with an update (WS 2024/25, task 6)

**Given.** 4 components, modes 1 = ok, 2 = repairable defect, 3 = completely defective. "It is impossible that the other components are ok when component 2 is completely defective" → **conflict (1 3 1 1)**; "it is impossible that all components are completely defective" → **conflict (3 3 3 3)**.

**a) The conflicts as tuples:** $(1\ 3\ 1\ 1)$ and $(3\ 3\ 3\ 3)$.

**b) Preferred diagnoses:** only $(1\ 1\ 1\ 1)$ — it avoids both conflicts and is the absolute minimum. *Verified by enumeration of all $3^4=81$ candidates.*

**c) Additional conclusion:** "components 1, 3 and 4 cannot all be ok" → new conflict $(1\ 0\ 1\ 1)$. Now $(1\ 1\ 1\ 1)$ is inconsistent, and its preference successors are generated **by raising exactly one mode of a component that occurs in the new conflict**:

$$(2\ 1\ 1\ 1),\quad (1\ 1\ 2\ 1),\quad (1\ 1\ 1\ 2)$$

All three are consistent with the old conflicts, so all three are the new maximum preferred diagnoses. *Verified by recomputation.*

![AI4Details-slide10.png](attachments/AI4Details-slide10.png)

> **Why only these three?** The algorithm (slide 12) forbids generating successors that are already preferred by another consistent diagnosis, and only raises modes of components **inside the conflict just found** — here components 1, 3, 4.

<a id="5-2-worked-example-b-5-components-2-modes-plus-relevance-ws-2025-26-tasks-7-8"></a>
### 5.2 Worked example B — 5 components, 2 modes, plus relevance (WS 2025/26, tasks 7 & 8)

**Given.** 5 components, 2 modes; conflicts $(1\ 2\ 1\ 1\ 1)$ and $(2\ 2\ 2\ 2\ 2)$.

**a) Preferred diagnoses:** only $(1\ 1\ 1\ 1\ 1)$ — the all-ok candidate contains neither conflict. *Verified.*

**b) Which conflict is still relevant for this set?** **Both** — a conflict is relevant for a diagnosis $d$ iff for every component it either assigns 0 or a mode **at least as high** as $d$'s mode (slide 13). For $d=(1\ 1\ 1\ 1\ 1)$ both do.

**c) Add the conflict $(1\ 0\ 1\ 1\ 1)$:** the new maximum preferred diagnoses are

$$(2\ 1\ 1\ 1\ 1),\ (1\ 1\ 2\ 1\ 1),\ (1\ 1\ 1\ 2\ 1),\ (1\ 1\ 1\ 1\ 2).$$

**d) Which conflict is relevant now?** Only $(2\ 2\ 2\ 2\ 2)$: for $d=(2\ 1\ 1\ 1\ 1)$ the old conflict $(1\ 2\ 1\ 1\ 1)$ is **not** relevant, because its first entry 1 is smaller than $d$'s 2. *Verified by the criterion and by enumeration.*

> **What the relevance rule buys you:** "This means that `001` and `110` will never be checked again!" (slide 14) — an irrelevant conflict cannot eliminate any successor of the current diagnoses, so it is dropped from the check list of that diagnosis. This is the main optimisation of the candidate generator.

**Drill (SS 2024, task 8).** Conflicts $c_1=(1\ 0\ 2\ 1\ 1)$, $c_2=(2\ 1\ 0\ 0\ 0)$; which conflict is still relevant for
$d_1=(1\ 1\ 1\ 1\ 1)$ → **both**; $d_2=(1\ 1\ 2\ 1\ 2)$ → **only $c_2$** ($c_1$ fails at component 5: $1 < 2$); $d_3=(2\ 2\ 1\ 2\ 1)$ → **neither** ($c_1$ fails at 1, $c_2$ fails at 2). *Verified with the criterion.*

---

<a id="6-conflict-generation-and-atms-ai4details-1526"></a>
## 6. Conflict generation and ATMS (AI4Details 15–26)

**The reduction.** Candidate generation answers "given the conflicts, what are the best diagnoses?" — so the whole problem reduces to **finding the conflicts**. A conflict arises when **values contradict each other** and the contradicting values are backed by **different assumptions**; then at least one assumption must be false.

**Logically:** a conflict is a **disjunction of negative literals** (¬a ∨ ¬b ∨ …), a diagnosis is a **conjunction of positive literals**.

<a id="6-1-tms-atms"></a>
### 6.1 TMS → ATMS

| | TMS | ATMS |
|---|---|---|
| Assumptions | one set of beliefs | **many assumption sets in parallel** |
| Output | which propositions hold | for each proposition the **set of environments** in which it holds |
| Contradiction | the beliefs are inconsistent | the **label of $\bot$** gives all contradictory environments (= conflicts) |

![AI4Details-slide24.png](attachments/AI4Details-slide24.png)

**The label rule (memorise the picture):** for a justification $p\land q \Rightarrow r$,

$$\text{label}(r) \;=\; \{\, E_p \cup E_q \;\mid\; E_p \in \text{label}(p),\; E_q \in \text{label}(q) \,\}$$

— the **cross product**, followed by elimination of (a) contradictory environments, (b) environments containing a conflict, and (c) environments that imply another environment of the same label.

<a id="6-2-worked-atms-example-own-construction-verified"></a>
### 6.2 Worked ATMS example (own construction, verified)

Two components $C_1,C_2$ feeding two redundant adders $A_1,A_2$; assumptions $a_1$ = "C1 ok", $a_2$ = "C2 ok", $a_3$ = "A1 ok", $a_4$ = "A2 ok".

**Justifications:** $a_1\Rightarrow v_1$, $a_2\Rightarrow v_2$, $(a_3\land v_1\land v_2)\Rightarrow s$, $(a_4\land v_1\land v_2)\Rightarrow s$, premise $o$ (sum = 10), $(s\land o)\Rightarrow \bot$.

| Node | Label |
|---|---|
| $v_1$ | $\{a_1\}$ |
| $v_2$ | $\{a_2\}$ |
| $s$ | $\{a_1,a_2,a_3\},\ \{a_1,a_2,a_4\}$ ← cross product of the two justifications |
| $\bot$ | $\{a_1,a_2,a_3\},\ \{a_1,a_2,a_4\}$ |

**Conflicts:** $(1\ 1\ 1\ 0)$ and $(1\ 1\ 0\ 1)$ — either the first adder or the second must be faulty. *Verified by enumerating all 16 assumption sets and propagating.*

**New observation** $v_2'$ = "C2 gives 5" (environment $\emptyset$), with the justification $(v_2\land v_2')\Rightarrow\bot$:

$$\text{label}(\bot) \;=\; \{\{a_2\}\}$$

because the environment $\{a_2\}$ makes $v_2$ and $v_2'$ true simultaneously, and every older environment contained $a_2$ and is therefore **non-minimal** and removed. **New conflict:** $(0\ 1\ 0\ 0)$ — C2 must be faulty; the preferred diagnosis becomes $(1\ 2\ 1\ 1)$.

> **What this demonstrates:** (1) the cross product, (2) the disjunctive reading of a label, (3) minimality elimination, (4) that a *new observation* shrinks the label of $\bot$ to the minimal conflict — the ATMS does all of this automatically.

<a id="6-3-atms-in-the-diagnosis-system-slides-2026"></a>
### 6.3 ATMS in the diagnosis system (slides 20–26)

- **Assumption nodes** = behavioural-mode assignments; **normal nodes** = value assignments; **justifications** = the component rules applied to actual values.
- The **value propagator (VP)** generates the value nodes and justifications from the focused candidates; the **ATMS** propagates the environments and returns the **minimal conflicts** to the candidate generator.
- Separation into VP + ATMS is a **modularisation benefit**: values are few (observations, control actions), environments are many ($\ge$ number of components even for single faults), and environment updates happen much more often.

---

<a id="7-comparison-tables"></a>
## 7. Comparison tables

<a id="7-1-fault-tree-vs-decision-tree"></a>
### 7.1 Fault tree vs. decision tree

| | Fault tree | Decision tree |
|---|---|---|
| Nodes | faults/causes, "possibly caused by" | **questions** |
| Built by | expert (easy: he knows causes) | harder (needs the right diagnostic questions) |
| Used for | structuring causes | running a diagnosis (easy: follow answers) |
| Both belong to | rule-based / heuristic XPS technology | |

<a id="7-2-symptom-based-vs-model-based-vs-case-based"></a>
### 7.2 Symptom-based vs. model-based vs. case-based

| Aspect | Symptom-based (XPS) | Model-based (MBR) | Case-based (CBR) |
|---|---|---|---|
| Knowledge | fault ↔ symptom rules | structure + component models | cases / trained network |
| Acquisition | expert interview (slow, incomplete) | automatic from CAD + component library | automatic from stored cases |
| Runtime | very fast | medium (simulation, search) | very fast |
| Unknown faults | not handled | handled | not handled (no similar case) |
| Reusability | poor (object-specific) | high (component types) | low (system-specific) |
| Provable reliability | medium | high | low (no justification) |
| Complex components | **+** (feasible) | **−−** (must model them) | **++** |

**Marked pairwise advantages (WS 2023/24 and WS 2024/25):**
- CBR over XPS: **little human effort** — no expert interview.
- MBR over CBR: result is **mathematically secured and justifiable**.
- XPS over MBR: **much better response time and generally applicable** (no model needed); 2024/25 wording: **traceable ("nachvollziehbar")**.
- CBR over MBR: **generally applicable** (no model of the device needed).

<a id="7-3-heuristic-vs-causal-vs-case-based-vs-data-mining-slides-4042"></a>
### 7.3 Heuristic vs. causal vs. case-based vs. data mining (slides 40–42)

| Technique | Rule form | Knowledge depth |
|---|---|---|
| **heuristic** | if \<features\> then \<solution\> (solution usually disjunctive, maybe probabilistic) | flat |
| **causal — overlapping classification** | if \<solution\> then \<features\> | flat **and** deep |
| **causal — structural** | local behavioural model ⇒ system function (search for consistent models) | deep |
| **case-based** | given cases (features, solution): regression/interpolation | very flat |
| **data mining** | unsupervised: features ⇒ **new correlations**, then apply one of the other methods | very flat |

---

<a id="8-recurring-exam-questions-with-model-answers"></a>
## 8. Recurring exam questions with model answers

> German originals quoted and translated. Task numbers follow the English papers; the German papers and the booklets number differently.

!!! tip "Style of the marked solutions — copy it"
    One keyword per point, in the course's vocabulary. For a conflict/diagnosis task: write the **tuples** first, then the diagnoses, one per line. For a label task: write the **label as a set of tuples**, then name the conflicts. For a "why" task: one sentence with the mechanism ("weil …"), not a story.

<a id="q1-which-ai-architecture-is-most-often-used-in-symbolic-ai-describe-it-that-is-chapter-01-here-the-sequel-matters-the-same-architecture-with-model-based-knowledge-see-q4"></a>
### Q1. "Which AI architecture is most often used in symbolic AI? Describe it." — that is chapter 01; here the sequel matters: **the same architecture with model-based knowledge**. See Q4.

<a id="q2-classify-these-sentences-by-depth-accuracy-and-certainty-ss-2025-task-7-giraffe-ws-2020-21-task-9-car"></a>
### Q2. "Classify these sentences by depth, accuracy and certainty." (SS 2025, task 7 — giraffe; WS 2020/21, task 9 — car)
**Answer.** Use the three independent dimensions; the marked assignments are in §1.1. The trap: **"deep" is not "detailed"** — it means the statement is composed of smaller units / explains reasons (sentence c: blood pressure *because* of the long neck = deep; sentence d: many sub-facts = deep). "Certain" vs. "uncertain" is about probability words (*vermutlich*), "exact" vs. "fuzzy" about precision words (*ziemlich, ungefähr, bis zu*).

<a id="q3-explain-the-difference-between-the-dimension-of-accuracy-and-that-of-probability-with-an-example-why-do-we-want-imprecise-knowledge-at-all-ss-2024-task-11"></a>
### Q3. "Explain the difference between the dimension of accuracy and that of probability, with an example. Why do we want imprecise knowledge at all?" (SS 2024, task 11)
**Answer.** Accuracy summarises many values into one class ("hot"/"cold", "0.9"), probability states how likely a value/statement is ("50 % measles"). Imprecise knowledge **limits the complexity of the rule base**; some rules simply do not hold absolutely or for exact values.

<a id="q4-give-a-rule-for-a-symptom-based-not-model-based-system-that-describes-the-situation-lamp-7-lights-lamp-6-does-not-what-is-the-decisive-difference-if-you-use-model-based-rules-instead-and-what-is-their-advantage-ws-2023-24-task-8"></a>
### Q4. "Give a rule for a symptom-based (not model-based) system that describes the situation 'lamp 7 lights, lamp 6 does not'. What is the decisive difference if you use model-based rules instead, and what is their advantage?" (WS 2023/24, task 8)
**Answer.** See §3.2: the symptom rule enumerates **all** component modes and concludes the symptom pattern. Model-based rules are **local per component**, hence far fewer rules, modelled **per component type** (not per object) and reusable.

<a id="q5-explain-the-difference-between-a-fault-tree-and-a-decision-tree-which-is-easier-for-the-expert-to-create-which-is-easier-to-use-for-a-diagnosis-and-to-which-ai-technique-do-both-belong-give-a-more-precise-answer-than-knowledge-based-reasoning-ss-2026-task-5-ss-2025-task-8"></a>
### Q5. "Explain the difference between a fault tree and a decision tree: which is easier for the expert to create, which is easier to use for a diagnosis, and to which AI technique do both belong? (Give a more precise answer than 'knowledge-based reasoning'.)" (SS 2026, task 5; SS 2025, task 8)
**Answer.** Fault tree = causes ("possibly caused by"), easy for the expert; decision tree = questions, easy to evaluate. Both belong to **rule-based (heuristic) expert-system technology**. The SS 2025 variant adds: branches of a fault-tree node are **disjunctive** ("discharged **or** loose wire"); the decision tree can be derived from the fault tree by asking the discriminating questions; marked advantages: fault tree "gives explanations, engineering-prone", decision tree "faster to execute, software-prone".

<a id="q6-why-is-all-components-ok-inconsistent-with-the-observations-g-10-h-12-in-the-addermultiplier-circuit-which-conflicts-arise-and-which-are-the-diagnoses-ss-2026-task-7-classic-gde-task"></a>
### Q6. "Why is 'all components ok' inconsistent with the observations g=10, h=12 in the adder–multiplier circuit? Which conflicts arise, and which are the diagnoses?" (SS 2026, task 7; classic GDE task)
**Answer.** See §4.1: normal propagation gives $x=y=z=6$ and $g=12\ne10$ ⇒ conflict $(1\ 1\ 0\ 1\ 0)$; using $g=10$ gives $y=4$ and $h=10\ne12$ ⇒ conflict $(1\ 0\ 1\ 1\ 1)$. Diagnoses: $M_1$, $A_1$, $\{M_2,M_3\}$, $\{M_2,A_2\}$. For the SS 2026 sub-questions: **A2 alone cannot be the only faulty component**, because then all multipliers and $A_1$ would be ok, giving $g=12$ although $g=10$ is observed — a single fault must hit **every** conflict, and only $M_1$ and $A_1$ occur in both conflicts. Conflict generation narrows the set exactly by demanding such a hitting set.

<a id="q7-describe-a-situation-in-which-a-misdiagnosis-occurs-if-only-normal-behaviour-is-modelled-and-introduce-a-physically-meaningful-constraint-for-fault-behaviour-that-prevents-it-ws-2025-26-task-6-the-three-bulb-problem"></a>
### Q7. "Describe a situation in which a misdiagnosis occurs if only normal behaviour is modelled, and introduce a physically meaningful constraint for fault behaviour that prevents it." (WS 2025/26, task 6; the three-bulb problem)
**Answer.** See §4.2: a faulty lamp may be "lit without voltage", so the diagnosis "battery faulty, lamp 3 faulty" (or "battery faulty, all lamps ok") survives. Constraint: **defective lamps do not light** (or: faulty ∧ both ports equal ⇒ dark; battery faulty ⇒ minus = ground).

<a id="q8-represent-the-conflicts-as-tuples-give-all-preferred-diagnoses-ws-2023-24-task-9-ws-2024-25-task-6-ws-2025-26-task-7-ss-2023-task-9-ss-2024-task-9-ss-2025-task-9-every-year"></a>
### Q8. "Represent the conflicts as tuples. Give all preferred diagnoses." (WS 2023/24 task 9, WS 2024/25 task 6, WS 2025/26 task 7, SS 2023 task 9, SS 2024 task 9, SS 2025 task 9 — **every year**)
**Answer.** Translate each verbal condition into a conflict vector: "the others are ok although component $i$ is completely defective" → vector with $i$ = fault mode and all others = 1; "all completely defective is impossible" → all = 3 (or 2). Then compute the minimum preferred consistent candidates — the worked examples in §5 are exactly these tasks.

<a id="q9-add-a-new-conflict-which-preferred-diagnoses-disappear-which-appear-ws-2024-25-task-6c-ws-2025-26-task-8c"></a>
### Q9. "Add a new conflict: which preferred diagnoses disappear, which appear?" (WS 2024/25 task 6c, WS 2025/26 task 8c)
**Answer.** Check the old diagnoses against the new conflict; remove the inconsistent ones; for each removed diagnosis generate the successors that raise **one** mode of a component **inside the new conflict**; keep those that are consistent and not preferred by another diagnosis. Examples: §5.1 c) and §5.2 c).

<a id="q10-which-conflict-is-still-relevant-for-this-set-of-preferred-diagnoses-ws-2025-26-task-8b-d-ss-2024-task-8"></a>
### Q10. "Which conflict is still relevant for this set of preferred diagnoses?" (WS 2025/26 task 8b/d, SS 2024 task 8)
**Answer.** Conflict $c$ is relevant for diagnosis $d$ iff $\forall i:\ c_i=0 \lor c_i \ge d_i$. Apply it line by line — the drill in §5.2.

<a id="q11-compute-the-labels-of-the-nodes-d-and-e-name-the-conflicts-ws-2023-24-task-10-ws-2024-25-task-8-ws-2025-26-task-9"></a>
### Q11. "Compute the labels of the nodes D and E / name the conflicts." (WS 2023/24 task 10, WS 2024/25 task 8, WS 2025/26 task 9)
**Answer.** Method: (1) write the justification for each node; (2) take the **cross product** of the antecedent labels; (3) drop environments containing a conflict and non-minimal environments; (4) a node whose label contains the empty environment $()$ holds unconditionally (observation); (5) the label of $\bot$ gives the minimal conflicts. Worked pattern: §6.2.

<a id="q12-which-is-the-most-probable-diagnosis-if-only-normal-behaviour-constraints-exist-and-if-wire-2-is-known-to-be-defective-ss-2024-task-7"></a>
### Q12. "Which is the most probable diagnosis if only normal-behaviour constraints exist? And if wire 2 is known to be defective?" (SS 2024, task 7)
**Answer.** With mode-1 probabilities 0.9 (lamps, battery) and 0.95 (wires), a diagnosis' probability is the product of its modes' probabilities, so **fewer faults win, and among equal-size diagnoses the more reliable component type wins**. (a) Only "lamp 6 faulty, everything else ok" explains 6 dark while 7 lights → most probable, because **lamp failures (0.1) are more likely than wire failures (0.05)**. (b) If wire 2 is certainly defective, no lamp has supply, so "7 lit" can only survive in the model if **lamp 7 is also faulty** — indeed "L7 defective, because it lights although it gets no current"; this is exactly the physically impossible diagnosis that fault models must exclude. *(Marked answers read from the SS 2024 booklet: "L6 ist defekt, alles andere o.k. — Lampenausfälle sind wahrscheinlicher als Leitungsausfälle" / "Dann ist L7 defekt, denn sie leuchtet, obwohl sie keinen Strom bekommt".)*

<a id="q13-name-one-decisive-advantage-of-a-cbr-over-xps-b-mbr-over-cbr-c-xps-over-mbr-ws-2023-24-task-7-ws-2024-25-task-5"></a>
### Q13. "Name one decisive advantage of (a) CBR over XPS, (b) MBR over CBR, (c) XPS over MBR." (WS 2023/24 task 7, WS 2024/25 task 5)
**Answer.** See §7.2, marked points: little human effort / mathematically secured and justifiable / better response time and generally applicable (plus traceable).

<a id="q14-from-which-knowledge-types-does-the-knowledge-base-of-a-model-based-system-consist-how-does-it-differ-from-a-general-rule-based-system-ws-2016-17"></a>
### Q14. "From which knowledge types does the knowledge base of a model-based system consist? How does it differ from a general rule-based system?" (WS 2016/17)
**Answer.** System model (structure: which components of which type, connected how) + component models (normal and fault behaviour per type). A rule-based system stores **symptom→diagnosis associations**; the model-based base stores **local behaviour per component type**, is acquired automatically and is reusable.

<a id="q15-give-a-rule-for-a-symptom-based-system-explain-the-difference-between-a-model-based-and-a-symptom-based-rule-see-q4-which-knowledge-is-deep-see-q2"></a>
### Q15. "Give a rule for a symptom-based system / explain the difference between a model-based and a symptom-based rule" — see Q4; "Which knowledge is deep?" — see Q2.

---

<a id="9-traps-and-true-false-drills"></a>
## 9. Traps and true/false drills

| Statement | Verdict | Reason |
|---|---|---|
| A diagnosis may contain a conflict | **False** | a diagnosis is a consistent candidate |
| A conflict is a complete mode assignment | **False** | it assigns modes to *some* components; 0 = no statement |
| (1 2 1 1) is preferred to (1 1 1 1) | **False** | higher mode = worse; preference is component-wise ≤ |
| A maximum preferred diagnosis is the one with the fewest faults | **Not in general** | it is maximal w.r.t. preference, which coincides with "fewest/least severe faults" per component |
| Several minimum-cardinality diagnoses are always all maximum preferred | **False** | only if none is preferred by another consistent candidate |
| A conflict irrelevant for one diagnosis is irrelevant for all | **False** | relevance is per diagnosis |
| Label of a node is a set of environments; the environments are ANDed | **False** | inside an environment AND, between environments **OR** |
| An environment containing a conflict can stay in a label | **False** | it must be removed (it is contradictory) |
| A non-minimal conflict may still be reported | **False** | only minimal conflicts are returned |
| Fault models are optional | **False** | without them physically impossible diagnoses survive |
| Model-based diagnosis needs an expert interview for each device | **False** | component models are per type, acquired automatically |
| Symptom-based knowledge is deep | **False** | it is the association only |
| "Deep" means "contains many details" | **Half true, misleading** | deep = composed of smaller units / explains reasons |
| An ATMS works with one set of assumptions | **False** | that is a TMS; ATMS works with many in parallel |
| If a new observation appears, the ATMS recomputes labels | **True** | and the new conflict shrinks the label of $\bot$ |

---

<a id="10-one-page-recall-sheet"></a>
## 10. One-page recall sheet

- **Knowledge:** 3 **independent** dimensions — deep/shallow, certain/uncertain, exact/fuzzy; representations: logic, functional, object-oriented.
- **Interface:** input = control actions + observations; output = repair instruction; all systems identical here.
- **Symptom-based:** fault tree (causes, easy for expert) vs. decision tree (questions, easy to use); advantages: terminology, fast runtime, any domain; disadvantages: acquisition time, not alterable, incomplete, not reusable.
- **Model-based:** system model + component models (per type!); conflict-driven cycle; GDE 1987; diagnoses = minimal hitting sets of conflicts; adder/multiplier; three bulbs → **fault models** ("defective lamps do not light").
- **Vectors:** mode 1 = ok, 2…k = faults (by probability); 0 = irrelevant in a conflict; diagnosis = consistent candidate; preferred = component-wise ≤; maximum preferred = no better consistent candidate.
- **Update:** new conflict → check old diagnoses → drop inconsistent → generate successors by raising one mode of a component **in the conflict** → keep consistent, non-dominated ones.
- **Relevance:** $c$ relevant for $d$ iff every entry is 0 or $\ge d$'s entry; irrelevant conflicts are dropped from the check list.
- **ATMS:** assumption nodes = behavioural modes; label = set of environments (AND inside, OR outside); label of a child = cross product of the parents' labels, minus inconsistent/non-minimal; label of $\bot$ = minimal conflicts.
- **Comparison:** CBR = flat, fast, cheap, not justifiable; MBR = deep, reusable, slower, provable; XPS = flat, fastest, object-specific, brittle.

---

<a id="sources"></a>
## Sources

- `WS25/class slides/AI4.pdf` — slides 1–43 (all content of the chapter)
- `WS25/class slides/AI4Details.pdf` — **slides 1–26** (terminology, candidate generation, TMS/ATMS, label update, ATMS interface); slides 27+ (value propagation architecture) excluded
- `WS25/class slides/WS2024/AAI4.1.pdf`, `AAI4.2.pdf`, `AAI4.3.pdf`, `AAI4.3Details.pdf`, `AAI4.5.pdf` — content-identical older variants (chapter split 4.1–4.5)
- `WS25/class slides/AAISummary.pdf` — sections 4.1–4.5 (official scope)
- Exams used: `finalexamAAI2015WSeng`, `2016WSeng`, `2017WSeng`, `2018WSeng`, `2019SSeng`, `2019WSeng`, `2020WSeng`, `2021SSeng`, `2021WSeng`, `2022SSeng`, `AI2022WSeng`, `2023SSeng`, `2023WSeng`, `2024WSeng`, `2025SSeng`, `FinalExamAI2025WS`, `KlausurAAI2023WS`, `KlausurAAI2024SS`, `KlausurAKI2024WS`, `KlausurAKI2025SS`, `KlausurKI2026SS`
- Answers cross-checked against the handwritten solution booklets `LsgKlausur*.pdf` (OCR + page reading): 2016WS (NN/CBR, knowledge types), 2018WS (XPS disadvantages, KBS architecture, judge classification), 2019SS (symbolic/statistical, MDS), 2019WS (KBS techniques), 2020WS (knowledge classification, MDS, ATMS), 2021SS (MDS), 2021WS (classification, MDS), 2023SS (KBS advantages, candidate generation), 2023WS (pairwise advantages, symptom rule, conflicts, ATMS), 2024SS (fault tree, probability, relevance, preference web), 2024WS (pairwise advantages, conflicts, preference web, ATMS), 2025SS (giraffe classification, fault tree), 2025WS (fault model, conflicts, relevance, ATMS), 2026SS (fault tree vs. decision tree)
- Numeric checks: GDE conflicts/diagnoses, candidate generation (4 components/3 modes, 5 components/2 modes), relevance criterion and the ATMS labels were **recomputed by exhaustive enumeration** and match the marked solutions
- Images: `attachments/AI4-slide10/21/26/28.png`, `attachments/AI4Details-slide09/10/24.png`

Related: [AI Final Exam – Study Guide](exam-prep.md) · [01. Introduction and AI Architectures](01-introduction-and-ai-architectures.md) · [05. Ant Algorithms and Swarm Intelligence](05-ant-algorithms-and-swarm-intelligence.md)
