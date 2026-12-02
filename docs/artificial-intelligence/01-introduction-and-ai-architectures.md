> **Scope:** definition and goals of AI, Turing test, application domains, symbolic vs. statistical AI, the four base architectures (XPS, MBR, CBR, KBS), classification of AI techniques, advantages and disadvantages.
>
> **Sources:** `AI1.pdf` (30 slides), `AI1KBS.pdf` (5 slides), `AAI1.pdf` (WS 2024 variant, identical content), `AISummary_1.pdf`, exam papers 2015–2026.
>
> **Exam weight:** Part 1 question 1 ("KI allgemein" / "AI in general") is this chapter, and it appeared in nearly every exam from 2015 to 2026 — worth 1–7 points, sometimes half of them for the KBS architecture alone.

---

<a id="0-chapter-map-what-belongs-where"></a>
## 0. Chapter map (what belongs where)

| Topic | Where it comes from | Exams |
|---|---|---|
| What is AI, Turing test | AI1 slides 2–3 | 2017, 2025SS |
| Applications | AI1 slides 4–26 | 2015, 2021WS |
| Symbolic vs. statistical AI | AI1 slides 10, 29 | 2019SS, 2022SS, 2023WS, 2024WS, 2025WS |
| XPS / MBR / CBR / KBS architectures | AI1 slides 5–13, AI1KBS.pdf | 2016, 2017, 2018, 2026SS |
| Classification (set diagram) | AI1 slide 29 | 2015, 2018, 2019SS, 2022SS |
| Advantages / disadvantages | AI1 slide 10 + slide 29 | 2018, 2019SS, 2023WS, 2024WS, 2024SS |

---

<a id="1-what-is-ai"></a>
## 1. What is AI?

The course deliberately gives **three** definitions, and the exam expects you to know *which* one is being asked for.

<a id="1-1-turing-s-operational-definition-1950"></a>
### 1.1 Turing's operational definition (1950)

> **Definition (Turing test).** A software is intelligent if a human cannot distinguish its behaviour from the behaviour of a human.

Formally: a system $S$ passes the test if, for a human interrogator $H$ communicating only via a text channel, $H$'s ability to tell $S$ from a human $H'$ is no better than chance.

**Intuition.** Turing replaces the unanswerable question "can machines *think*?" with the answerable question "can a human *tell the difference*?". Intelligence becomes an *observable, behavioural* property instead of a metaphysical one.

**Analogy.** A driving test: nobody checks whether you "really understand" combustion engines — the examiner only observes whether the car behaves like a competent driver's car. Turing's test is a driving test for conversation.

**Real-world examples (from the lecture).**
- **ELIZA** (Weizenbaum, MIT, 1966): a psychoanalysis chatbot built only from pattern-matching response rules plus a language assembler/composer. It passed the Turing test with many people.
- **Modern medical chatbot** (UK, 2024): a large language model used for symptom triage — same interface, completely different technology.

**Weaknesses worth one sentence in an exam** (not in the slides, but is the standard follow-up): the test measures *mimicry*, not understanding — ELIZA proves that. It also tests nothing about learning, robustness or correctness of the answers.

<a id="1-2-the-popular-definition-how-the-2020s-public-defines-ai"></a>
### 1.2 The popular definition (how the 2020s public defines AI)

> **AI deals with problems which humans do not know how to solve.**

**Why it is popular:** it matches the press narrative ("AI can now do X, which humans couldn't program").
**Why it is bad:** it is relative to the current state of the art, so the same system is "AI" in 1990 and "just software" in 2010. It also says nothing about *how* the problem is solved.

<a id="1-3-iwanowski-s-precise-definition-since-1990-still-valid-learn-this-verbatim"></a>
### 1.3 Iwanowski's precise definition (since 1990, still valid — learn this verbatim)

> **Definition.** AI deals with problems which
> 1. are **relevant in practical applications**, and
> 2. **either cannot be specified in a mathematical way, or are NP-hard if they can be specified mathematically.**

**Intuition.** AI is defined by the *nature of the problem*, not by the technique. If you can write down the problem as a polynomial-time-solvable formal model, do that — that is "Algorithmics", not AI. AI starts where the formal model breaks or explodes.

**Analogy.** Classical algorithmics is a recipe with exact quantities for a known dish. AI is cooking for a guest whose tastes you cannot fully formalise, with ingredients that vary — you need heuristics, experience and judgement, and you accept "very good" instead of "provably optimal".

**Consequences (these are exactly the exam answers):**
- AI solutions are typically **heuristic** → no guarantee of optimality or even correctness.
- AI often must handle **uncertain / incomplete / fuzzy knowledge**.
- AI solutions are usually **not provably correct**; conversely, a provably correct fast algorithm is *not* AI.

<a id="1-4-typical-goals-of-ai-vs-classical-algorithmics"></a>
### 1.4 Typical goals of AI vs. classical algorithmics

| Property                            | Typical goal of AI? | Why                                                                                         |
| ----------------------------------- | ------------------- | ------------------------------------------------------------------------------------------- |
| Fast response time                  | **No**              | Efficiency is the core goal of classical algorithmics; AI accepts expensive search/learning |
| Flexible                            | **Yes**             | Must cope with variation, noise, new situations                                             |
| Very broad spectrum of applications | **Yes**             | One method (e.g. a NN) serves vision, speech, text                                          |
| Mathematically provably correct     | **No**              | Heuristics, statistics, no causal justification                                             |

*(This exact table is exam question 2024 SS, task 1 — "Es reicht ein Ja oder Nein")*

<a id="1-5-why-real-classical-algorithms-play-no-big-role-in-ai"></a>
### 1.5 Why "real" (classical) algorithms play no big role in AI

Four reasons — give **at least two** in the exam:

1. **Not mathematically specifiable.** Perception ("is this a pedestrian?"), natural language, diagnosis from symptoms have no closed formal specification.
2. **NP-hard when specifiable.** TSP, class scheduling, general CSPs — no efficient exact algorithm is known, and none is expected.
3. **Knowledge is uncertain / incomplete / fuzzy.** Classical algorithms need exact input; AI must still produce an answer.
4. **"Good enough, in time" is the requirement.** A 3 % worse route computed in 40 ms beats the optimal route in 3 days.
5. *(bonus)* **The problem is dynamic** — traffic, new faults, new data. Classical algorithms assume a fixed formal input.

---

<a id="2-turing-test-one-glance-summary"></a>
## 2. Turing test — one-glance summary

![AI1-slide03.png](attachments/AI1-slide03.png)

| Aspect             | Content                                                                            |
| ------------------ | ---------------------------------------------------------------------------------- |
| Year / author      | 1950, Alan Turing                                                                  |
| Statement          | Software is intelligent if a human cannot distinguish its behaviour from a human's |
| Type of criterion  | Behavioural, operational, black-box                                                |
| Passed by          | ELIZA (1966), modern chatbots                                                      |
| Fails to test      | Understanding, learning, truthfulness, robustness                                  |
| Role in the course | The *intuitive* entry point; the *precise* working definition is 1.3               |

---

<a id="3-application-landscape-ai1-slides-426"></a>
## 3. Application landscape (AI1 slides 4–26)

The exam likes: *"Name an application and the technique that fits it."* Learn the mapping, not the story.

| Application | Technique | Why AI (not plain algorithmics) |
|---|---|---|
| Psychoanalysis dialogue (ELIZA) | Pattern-matching rules (early NLP) | Language cannot be formalised |
| Medical diagnosis (MYCIN, 1972, Stanford) | XPS with **probabilistic** rules | Incomplete/uncertain knowledge; high hit rate but low acceptance among physicians (distrust of computers) |
| Technical diagnosis (cars, trains) | XPS (1980s) → MBR (1990s) | Fault→symptom mapping is incomplete; model-based reasoning avoids expert bottleneck |
| Image recognition (faces, signs, forensics) | NN / deep learning, nearest-neighbour | Perception has no formal specification |
| Passenger information (A→B shortest path) | Dijkstra, A*, heuristics (Geofox), preprocessing (HAFAS) | Exact algorithmics *does* solve it — but at continental scale, heuristics/preprocessing are needed |
| Road navigation | Swarm intelligence, pheromone-based (ant) routing | Dense network, no timetables, travel time depends on traffic, no central control |
| TSP and logistics (VRP, CVRP, time windows) | Ant colony optimization, heuristics | NP-hard |
| Game AI | Search + evaluation (Deep Blue 1997), ML/self-play (AlphaGo 2015, AlphaGo Zero 2017), case-based/game AI thesis | Huge search spaces, no closed-form optimal strategy |
| Class scheduling at FH Wedel | CSP with strict + soft constraints | NP-hard, multi-criteria |

<a id="3-1-two-named-case-studies-you-should-be-able-to-quote"></a>
### 3.1 Two named case studies you should be able to quote

**(a) MYCIN vs. the doctors.** MYCIN diagnosed blood infections better than average physicians, yet was never used: the obstacle was **acceptance**, not accuracy. Lesson: an AI system also has to be *trusted* — which is exactly the criticism question of §4.4.

**(b) AlphaGo → AlphaGo Zero.** 2015: AlphaGo (trained on human games) beat world-class players. 2017: AlphaGo Zero learned **only by self-play**, reached in 3 days a level that humans need years for, and beat AlphaGo 100–0. Later AlphaZero generalised to chess. Lesson: **knowledge acquisition can be automated** — the same theme as MBR vs. XPS.

<a id="3-2-class-scheduling-the-running-csp-example"></a>
### 3.2 Class scheduling (the running CSP example)

Task: find an injective (one-to-one) function $C \to R \times T$ from courses to room–time slots.

- **Strict constraints** (must hold): courses that must not clash, forbidden slots, forbidden rooms.
- **Soft constraints** (may be violated): courses that *should* not be at certain times, should be successive, should not be on the same day.
- **Optimisation:** fewest soft violations, fewest free periods per programme, most uniform distribution over days.

This is the bridge to chapter 03: it is a CSP with an optimisation criterion. (Bachelor thesis T. Hoffmann, WS 2013/14.)

<a id="3-3-the-medical-imaging-example-from-the-reference-folder"></a>
### 3.3 The medical-imaging example from the reference folder

`Ref/Rise of Robot Radiologists - Scientific American - 02_20.pdf`: radiologists themselves disagree on ambiguous mammograms — Regina Barzilay had three tests with three different results before her cancer was found. Her MIT group therefore trained deep networks to detect patterns the eye misses.

Use it as the *real-world* illustration of three chapter-1 points:
1. **Why AI:** the task (visual pattern recognition) cannot be specified mathematically — the definition from §1.3 applies directly.
2. **Why not only algorithmic:** statistical decision-making beats any hand-written rule for the same reason MYCIN's probabilistic rules beat crisp logic.
3. **The criticism is not academic:** the article's subtitle is "…but who is to blame when they make a mistake?" — exactly the missing-justification problem of §4.4, in a domain where a wrong answer has legal consequences.

`Ref/KIZukunftderRadiologie - Spektrum - 09_20.pdf` is the German companion piece on the same topic (scanned, no text layer).

---

<a id="4-symbolic-vs-statistical-ai"></a>
## 4. Symbolic vs. Statistical AI

<a id="4-1-the-distinction"></a>
### 4.1 The distinction

> **Symbolic AI** represents knowledge **explicitly** as symbols and rules (logic, rule networks, cases), and derives answers by **deduction / inference** that can be traced and justified.
> **Statistical AI** represents knowledge **implicitly** in numbers (weights, probabilities, pheromone tables) obtained from **data or simulation**, and derives answers by **evaluation/optimisation** that is not causally justified.

**Intuition.** Symbolic AI is a lawyer with a code of law: every conclusion cites a paragraph. Statistical AI is an experienced craftsman: usually right, but cannot tell you *why*.

**Analogy.** Symbolic = cooking from a written recipe (you can inspect and correct every step). Statistical = a neural "gut feeling" trained by tasting thousands of dishes.

**The one-sentence killer line from the slides (AI1 slide 10):**
> Neural-network algorithms are **purely statistical and have no causal justification**, whereas algorithms investigated in Algorithmics **always have a causal justification which can be proven**.

<a id="4-2-methods-per-branch"></a>
### 4.2 Methods per branch

| Symbolic AI | Statistical AI |
|---|---|
| XPS (rule-based) | Neural networks / deep learning |
| MBR (model-based) | Ant systems / swarm intelligence |
| CBR (case-based, vector similarity) | *(CBR with trained NN weights sits on the boundary)* |
| Theorem provers, Prolog, CSP solvers | SVM, k-means, k-NN, regression |

Note from the set diagram: **CBR belongs to both** — it is symbolic (explicit stored cases) *and* machine learning (learning from examples). **NN belongs to statistical AI only.**

<a id="4-3-advantages-and-disadvantages"></a>
### 4.3 Advantages and disadvantages

| | Symbolic AI | Statistical AI |
|---|---|---|
| **Advantage** | Results are **justifiable / explainable** (rule chain, proof, cited case; "kann Schlüsse begründen"); reproducible; general conclusions that can be verified; no training data needed | **Learns automatically** from data — no expert interview (no knowledge-acquisition bottleneck); needs **no domain knowledge** of its own ("immer anwendbar"); robust on noisy, high-dimensional, perceptual data; improves with more data |
| **Disadvantage** | **Modelling is cumbersome and evaluation slow** (official wording); **knowledge-acquisition bottleneck** — an expert must formulate all rules; **brittle** — fails on situations not covered by the rules; cannot learn from experience | **Black box** — no causal justification, cannot explain a decision; **can easily be wrong and unreliable**; data hungry; no correctness guarantee; sensitive to distribution shift |
| Typical question it answers well | "Why?" and "What if?" (diagnosis, compliance, configuration) | "What is it?" (vision, speech, text) |

<a id="4-4-the-publicly-criticised-property-the-most-recycled-exam-question"></a>
### 4.4 The "publicly criticised property" (the most recycled exam question)

**Property:** the **decisions are not traceable / not justifiable** ("Die Entscheidungen sind nicht nachvollziehbar"; "Die Lösung wird nicht begründet") — you cannot justify *why* the system produced that answer ("black box", no causal justification, possibly not provably correct).

- **Criticism is justified for:** Machine Learning / neural networks (and statistical AI in general) — the weights encode knowledge that nobody can read.
- **Criticism is never justified for:** **model-based reasoning** — that is the answer marked in the solution booklets (WS 2023/24, WS 2025/26): every diagnosis is derived from a causal model, so each step can be justified. Symbolic AI in general (rule-based XPS, Prolog) also always delivers its derivation, so "symbolic AI" is a defensible broader answer — but if the task asks for *one* technology, write **MBR**.

**Why this matters in practice:** MYCIN's accuracy was fine, but physicians could not verify its reasoning and therefore rejected it. Explainability is a *deployment* requirement, not a luxury.

---

<a id="5-the-four-base-architectures"></a>
## 5. The four base architectures

All four share one idea, and the exam repeatedly asks you to draw or describe it.

<a id="5-1-xps-expert-system-1970s"></a>
### 5.1 XPS — Expert System (1970s)

![AI1-slide05.png](attachments/AI1-slide05.png)

**Formal description.** An XPS is a knowledge-based system whose knowledge base is a **network of rules** (mostly `IF symptom THEN diagnosis`, possibly probabilistic), elicited from a human expert.

**Components**
1. **Dialog component** (input): user supplies request/measurements.
2. **Problem-solving (inference) component**: applies the rules — forward chaining (data → conclusion) or backward chaining (goal → subgoals).
3. **Knowledge base**: the rule network.
4. **Explanation component**: returns justifications for the solution.
5. **Knowledge-acquisition component**: the expert's rules are entered here.

**Intuition.** Compress a human specialist into `IF … THEN …` lines. The system is only as good as the completeness of that rule network.

**Analogy.** A printed troubleshooting booklet for a washing machine: "If it does not spin and the door light blinks, the door switch is defective." Excellent for the cases in the booklet, helpless outside it.

**Real-world example.** MYCIN (infections, probabilistic rules, high hit rate, rejected by physicians); 1980s car/train diagnosis: `specific symptom ⇒ specific diagnosis`.

**Strengths.** Cheap if the domain is small and well understood; no model of the device required; fast; encodes genuine expert experience that no physical model contains; justifications available.

**Weaknesses.** Knowledge-acquisition bottleneck (experts are expensive, rare, inconsistent); rule base explodes and becomes inconsistent; **brittle** — no answer for unforeseen fault combinations; no learning; not reusable for another device.

<a id="5-2-mbr-model-based-reasoning-1990s"></a>
### 5.2 MBR — Model-Based Reasoning (1990s)

![AI1-slide08.png](attachments/AI1-slide08.png)

**Formal description.** An MBR system diagnoses from an explicit **model** of the system: its **structure** (which components are connected to which) plus **component models** describing each component's **normal behaviour** and its **fault behaviours**. Knowledge is acquired **automatically, without experts**, from the structure and the component models.

**Intuition.** Instead of memorising symptom→fault pairs, simulate the device. A discrepancy between simulation and observation can only come from a violated component model, so the set of violated models *is* the diagnosis.

**Analogy.** A good car mechanic with a wiring diagram versus a mechanic with a list of "if it rattles, change the alternator". The diagram mechanic can handle a fault nobody has ever seen.

**Real-world example.** The **adder–multiplier circuit** (GDE, chapter 04): given inputs and observed outputs, "3 + 2 = 6" is impossible if both adders and both multipliers work → at least one component is faulty. The same machinery diagnoses circuits, engines, HVAC, satellites.

**Strengths.** No expert interview → no acquisition bottleneck; handles **unforeseen** faults; reusable (model of a component library); can *predict* behaviour, not only classify symptoms; precise, minimal diagnoses with formal guarantees.

**Weaknesses.** A correct model is expensive to build and must be maintained; needs observables (sensors); **only modelling normal behaviour is not enough** — physically impossible faulty behaviour produces misdiagnoses (the "three bulbs" problem, chapter 04), so fault models/constraints are needed; computationally harder.

<a id="5-3-cbr-case-based-reasoning"></a>
### 5.3 CBR — Case-Based Reasoning

Two variants are shown in the lecture; know both.

![AI1-slide11.png](attachments/AI1-slide11.png)

**Formal description (variant 1 — vector-based).** The knowledge base contains **training sets** (past cases as vectors) plus a **similarity measure**. For a new data set with unknown parameters, the system retrieves the most similar stored cases and transfers their parameter values.

**Formal description (variant 2 — neural networks).** The knowledge base is a **neural network with trained weights**, and a **weight-adjusting algorithm** extracts the knowledge from the same training sets.

**Intuition.** "Have I seen something like this before, and what happened then?" Knowledge is *examples*, reasoning is *analogy*.

**Analogy.** A doctor in a rural practice: "Last winter three patients with exactly this rash turned out to have measles." No theory needed — just a good memory and a sense of similarity.

**Real-world example.** Insurance claim triage, help-desk ticket routing, legal judgement prediction (2018 exam: one judge cites a commentary → rule-based; another compares recent verdicts → case-based), k-NN image classification, recommendation systems.

**Strengths.** No expert rules needed — knowledge grows with every solved case; handles domains with no theory; explains by citing a concrete precedent; easy to update (add a case).

**Weaknesses.** Needs a **similar** past case — fails on novel situations (sparse case base); similarity measure and case representation are design decisions with huge impact; naive k=1 retrieval is noisy/outlier-sensitive; storage and retrieval cost grow with the case base.

<a id="5-4-kbs-knowledge-based-system"></a>
### 5.4 KBS — Knowledge-Based System

![AI1-slide13.png](attachments/AI1-slide13.png)

**Formal description.** $\text{knowledge} + \text{problem-solving component} = \text{KBS}$, i.e. **data + processing rules**. Architecturally: dialog component, problem-solving component, **knowledge base**, knowledge-acquisition component. It is the **joint generalisation of XPS, MBR and CBR**.

**Intuition.** Separate *what is known* (declarative knowledge base) from *how it is used* (control/inference). That separation is the whole point: you can swap the knowledge without rewriting the program.

**Analogy.** A company: the knowledge base is the filing cabinet of procedures, the problem-solving component is the employee who reads them. Replace the cabinet's contents and the employee can handle a new business area without retraining.

**Real-world example.** Configuration systems (SAP variant configurator), clinical decision support, credit-risk rule engines, tax-advice systems.

**Why the distinction matters (exam!):** XPS ⊂ KBS. Every expert system is knowledge-based, but not every knowledge-based system is an expert system — MBR and CBR are knowledge-based without being expert systems (no rule network elicited from an expert).

<a id="5-5-xps-vs-mbr-the-1980s-crisis-memorise-the-story"></a>
### 5.5 XPS vs. MBR — the 1980s crisis (memorise the story)

Expert systems of the 1980s failed for technical reasons, not marketing reasons:

1. **Knowledge acquisition** from experts was slow, expensive and incomplete.
2. **Brittleness**: a rule network only covers the enumerated cases; combinations of two faults were usually not covered → no answer or a wrong one.
3. **Maintenance**: every new rule could contradict existing ones; consistency was unmanageable.
4. **No reuse**: the knowledge was tied to one device; a new device meant a new rule base.

Model-based reasoning answers each: automatic acquisition from structure + component models (1), compositional behaviour for arbitrary fault combinations (2), local model changes instead of global rule surgery (3), reusable component libraries (4).

---

<a id="6-classification-of-ai-techniques-ai1-slide-29-learn-the-diagram"></a>
## 6. Classification of AI techniques (AI1 slide 29 — learn the diagram)

![AI1-slide29.png](attachments/AI1-slide29.png)

Read it as nested sets:

| Relation | Meaning |
|---|---|
| XPS ⊂ KBS | Expert systems are a special case of knowledge-based systems |
| MBR ⊂ KBS | Model-based reasoning is knowledge-based |
| CBR ⊂ KBS | Case-based reasoning is knowledge-based |
| KBS ⊂ Symbolic AI | KBS is the core of symbolic AI |
| Theorem provers, CSP solvers ⊂ Symbolic AI | partly inside KBS, partly outside |
| Ant systems ⊂ Swarm AI ⊂ Statistical AI | swarm intelligence is statistical |
| Neural networks ⊂ Statistical AI | NN is statistical; **not** an XPS and outside the KBS bubble, yet it *is* knowledge-based in the exam's sense (see §7.3) |
| Machine Learning = (CBR ∩ Symbolic) ∪ (NN ∩ Statistical) | ML straddles both worlds |

**Three sentences that answer half of the old exam questions:**
1. Machine Learning **is a subset of AI**; neural networks **are a subset of Machine Learning**.
2. Machine Learning and expert systems differ fundamentally in **how knowledge enters the system**: ML extracts it automatically from data (inductive, statistical), XPS receives it from an expert as rules (deductive, causal).
3. **CBR is the bridge**: it is knowledge-based *and* machine learning.

> Slide footnote: *"Good applications share several techniques."* — e.g. a modern diagnosis system: MBR for the physics, CBR for the case archive, NN for sensor preprocessing.

---

<a id="7-comparison-tables-the-ones-the-exam-actually-grades"></a>
## 7. Comparison tables (the ones the exam actually grades)

<a id="7-1-pairwise-decisive-advantage-asked-in-ws-2023-24-and-ws-2024-25-two-wording-variants"></a>
### 7.1 Pairwise "decisive advantage" (asked in WS 2023/24 and WS 2024/25 — two wording variants)

The two solution booklets mark overlapping but not identical points, so give one marked point and, if there is room, a second:

| Pair | Decisive advantage (marked answers in **bold**) |
|---|---|
| **CBR over XPS / rule-based** | **Little human effort — no expert interview is needed**; the knowledge grows with every stored case; handles situations the rule author never thought of |
| **MBR over CBR** | **The result is mathematically secured and justifiable**; also works for faults that were never observed (no similar case required); reusable component library |
| **XPS / rule-based over MBR** | **Much better response time and generally applicable** (no model must be built); 2024/25 wording: **"nachvollziehbar" — traceable/justifiable** |
| **CBR over MBR** | **Generally applicable** — no model of the device is required, only cases |
| **MBR over XPS** | **Mathematically exact knowledge** from structure + component models, acquired automatically and covering all fault combinations |

<a id="7-2-xps-vs-mbr-in-detail-asked-2016-2018"></a>
### 7.2 XPS vs. MBR in detail (asked 2016, 2018)

| Aspect | XPS | MBR |
|---|---|---|
| Knowledge content | symptom → diagnosis associations | system structure + component normal/fault behaviour |
| Acquisition | interview with expert | automatic from model, no expert |
| Unforeseen faults | not handled (brittle) | handled (compositional) |
| Reuse | device-specific | component library reusable |
| Cost | low for small domains | high (model must be built) |
| Common | both are KBS; same architecture; both give justifications | |

<a id="7-3-is-it-knowledge-based-cheat-sheet"></a>
### 7.3 "Is it knowledge-based?" cheat sheet

| Technique | Knowledge-based? | Why |
|---|---|---|
| XPS, MBR, CBR (vector variant) | **Yes** | explicit, inspectable knowledge base |
| Neural network | **Yes** (marked answer, WS 2016/17) — but **not an XPS** | knowledge base = the network plus the trained parameters; it was trained with cases, no expert rules |
| Ant system | **No** (marked answer, WS 2018/19) | no knowledge base that a global inference component could query — only local probabilistic rules + pheromone tables |
| Prolog program | **Yes** | facts + rules = declarative knowledge base |

---

<a id="8-recurring-exam-questions-with-model-answers"></a>
## 8. Recurring exam questions with model answers

> German papers are translated; the German original is quoted so you can find the question in the PDF.

!!! tip "Style of the marked solutions — copy it"
    Points are awarded per **keyword**, not per sentence: **name the thing, then one line of justification** ("a) Die Lösung wird nicht begründet. b) Neuronale Netze. c) Modellbasierte Schließtechnik."). Two-point sub-questions expect **two distinct keywords** (e.g. "Experte war schwer verfügbar" / "Wissen häufig unvollständig"). Use the lecture's vocabulary (nachvollziehbar, begründbar, wissensbasiert, regelbasiert, fallbasiert, modellbasiert) and, when a diagram is asked for, draw the four-box KBS architecture instead of describing it.

<a id="q1-which-ai-architecture-is-most-frequently-used-in-symbolic-ai-describe-it-ss-2026-task-1-7-ec"></a>
### Q1. "Which AI architecture is most frequently used in symbolic AI? Describe it." (SS 2026, task 1, 7 EC)
*DE:* „Welche Architektur wird in symbolischer KI besonders häufig benutzt? Beschreiben Sie diese Architektur."

**Answer.** The **knowledge-based system (KBS)**. Its architecture has four parts:
1. **Dialog component (interface)** — takes the request/input (e.g. measurements) and returns the answer/solution.
2. **Problem-solving component (inference engine)** — applies the knowledge to the input; this is where the reasoning happens.
3. **Knowledge base** — the declarative knowledge: a rule network (XPS), a system + component model (MBR) or a case base with a similarity measure (CBR).
4. **Knowledge-acquisition component** — how knowledge gets in (expert interview, automatic model acquisition, storing new cases).
Plus, for XPS-style systems, an **explanation component** that justifies the solution.
Key design principle: **separation of knowledge from control** — that is what makes XPS, MBR and CBR instances of the same architecture.

<a id="q2-there-is-one-feature-of-ai-solutions-that-is-particularly-criticised-publicly-a-name-it-b-which-technology-shows-it-clearly-c-in-which-technology-will-you-never-encounter-it-ws-2023-24-and-ws-2025-26-the-latter-in-both-language-versions-expect-it-again"></a>
### Q2. "There is one feature of AI solutions that is particularly criticised publicly. (a) Name it. (b) Which technology shows it clearly? (c) In which technology will you never encounter it?" (WS 2023/24 and WS 2025/26 — the latter in both language versions — **expect it again**)
*DE:* „Es gibt bei KI-Lösungen eine Eigenschaft, welche in der öffentlichen Wahrnehmung besonders kritisiert wird …"

**Answer.**
(a) **Missing transparency / explainability**: the result cannot be traced or justified, i.e. there is no causal justification — a "black box". (Equivalently acceptable: the system is not provably correct.)
(b) **Machine learning / neural networks** (statistical AI): the knowledge sits in millions of weights, nobody can read the reason for an output; this is why the criticism is *justified* here.
(c) **Model-based reasoning** — this is the answer marked in the solutions (WS 2023/24, WS 2025/26): every diagnosis follows from a causal model, so the result is fully justifiable. "Symbolic AI (rule-based systems, Prolog)" is acceptable as a broader statement, but the expected single technology is **MBR**.

<a id="q3-why-do-real-algorithms-not-play-a-significant-role-in-ai-give-at-least-two-distinct-reasons-ss-2025-2-ec"></a>
### Q3. "Why do real algorithms not play a significant role in AI? Give at least two distinct reasons." (SS 2025, 2 EC)
*DE:* „Warum spielen echte Algorithmen in der KI keine besondere Rolle?"

**Answer.** (1) The problems are **not mathematically specifiable** (perception, language, diagnosis from symptoms); (2) if they are specifiable they are **NP-hard** (TSP, scheduling), so no efficient exact algorithm exists; (3) the knowledge is **uncertain/incomplete**, which exact algorithms cannot digest; (4) the requirement is a **good solution in acceptable time**, not provable optimality. Hence AI uses heuristics, search with evaluation functions, learning and probabilistic reasoning.

<a id="q4-state-one-technology-of-symbolic-and-one-of-statistical-ai-which-advantage-does-each-have-over-the-other-ws-2024-25-task-1-same-in-ss-2022"></a>
### Q4. "State one technology of symbolic and one of statistical AI. Which advantage does each have over the other?" (WS 2024/25 task 1; same in SS 2022)
*DE:* „Benennen Sie eine Technologie der symbolischen KI und eine der statistischen KI …"

**Answer.** Symbolic: **XPS / KBS** (alternatively MBR, CBR, Prolog). Statistical: **neural network** (alternatively ant systems).
- Symbolic advantage: **conclusions can be justified** ("kann Schlüsse begründen"), results are reproducible and, in logic, provable; no training data needed.
- Statistical advantage: **needs no domain knowledge of its own — always applicable** (the marked answer in SS 2022) and learns the regularities automatically; good on noisy, high-dimensional perceptual data where no rules can be written.
- Corresponding disadvantages: symbolic **needs domain knowledge and modelling** (cumbersome, slow evaluation); statistical **can easily be wrong/unreliable** and gives no justification.

<a id="q5-explain-the-difference-between-symbolic-and-statistical-ai-give-a-typical-method-for-each-for-each-branch-name-one-generally-expected-advantage-that-is-not-achieved-without-it-and-one-disadvantage-that-obstructs-practical-use-ss-2019-task-1-8-ec"></a>
### Q5. "Explain the difference between symbolic and statistical AI. Give a typical method for each. For each branch name one generally expected advantage that is not achieved without it, and one disadvantage that obstructs practical use." (SS 2019, task 1, 8 EC)
**Answer.** See §4.1 and §4.3. The marked solution phrases it as: symbolic → *general, mathematically secured conclusions can be derived*; statistical → *correlations can be found for which no obvious causal laws exist*. Disadvantages: symbolic → *modelling is cumbersome and evaluation slow* (plus the knowledge-acquisition bottleneck); statistical → *results can easily be wrong and unreliable* (plus no justification and data hunger).

<a id="q6-how-are-machine-learning-and-neural-networks-related-what-is-the-difference-between-knowledge-based-systems-and-expert-systems-what-is-the-fundamental-difference-between-machine-learning-and-expert-systems-ws-2019-20-task-1"></a>
### Q6. "How are Machine Learning and Neural Networks related? What is the difference between knowledge-based systems and expert systems? What is the fundamental difference between Machine Learning and expert systems?" (WS 2019/20 task 1)
**Answer.**
- **ML ⊂ AI, NN ⊂ ML**: neural networks are one (currently dominant) family of machine-learning methods; ML also covers k-NN, SVM, k-means, CBR.
- **XPS ⊂ KBS**: KBS is the general architecture (knowledge + problem-solving component); an XPS is the special case whose knowledge is a rule network elicited from an expert.
- **ML vs. XPS**: **ML is case-based, XPS is rule-based** (exact words of the marked answer). Knowledge enters *inductively from data* (parameters are adjusted automatically, statistically, without causal justification) versus *deductively from an expert* (rules are stated explicitly, causal justification available).

<a id="q7-how-is-the-concept-of-expert-systems-related-to-knowledge-based-systems-show-how-a-kbs-is-designed-name-two-problems-of-1980s-expert-systems-that-motivated-model-based-systems-ws-2016-17-task-1-4-ec"></a>
### Q7. "How is the concept of expert systems related to knowledge-based systems? Show how a KBS is designed. Name two problems of 1980s expert systems that motivated model-based systems." (WS 2016/17 task 1, 4 EC)
**Answer.** (a) XPS is a **special case** of KBS (KBS = joint generalisation of XPS, MBR, CBR). (b) dialog component, problem-solving component, knowledge base, knowledge-acquisition component (+ explanation component). (c) The two problems as marked in the solutions: **the expert was often not available** (experts are rare, expensive, and their time is scarce) and **important rules were often forgotten / the expert knowledge was frequently faulty or incomplete**. Consequences that follow from this: the rule base is brittle for unforeseen fault combinations, hard to maintain consistently, and not reusable for another device.

<a id="q8-which-two-features-should-any-ai-application-definitely-show-ws-2017-18-task-1a"></a>
### Q8. "Which two features should any AI application definitely show?" (WS 2017/18 task 1a)
**Answer.** (1) It solves a problem that is **relevant in practice**; (2) the problem is **either not mathematically specifiable or NP-hard** if it is. *(This is Iwanowski's definition — do not answer "it must learn" or "it must be intelligent".)*

<a id="q9-give-two-properties-ai-software-should-have-that-were-not-usually-present-in-software-when-ai-arose-why-is-ml-popular-in-medical-diagnosis-which-disadvantage-does-xps-technology-have-for-technical-diagnosis-and-with-which-other-knowledge-based-technology-can-it-be-countered-ws-2021-22-task-1"></a>
### Q9. "Give two properties AI software should have that were not usually present in software when AI arose. Why is ML popular in medical diagnosis? Which disadvantage does XPS technology have for technical diagnosis, and with which other knowledge-based technology can it be countered?" (WS 2021/22 task 1)
**Answer.** (a) Handling of **knowledge that cannot be formalised** (heuristics) and of **uncertain/incomplete data**; alternatively adaptivity/learning, or the ability to justify an answer. (b) Medical diagnosis has **no closed-form specification**, the knowledge is uncertain, and huge annotated image databases exist — ML turns exactly that data into knowledge without interviewing physicians. (c) XPS disadvantage: the symptom→diagnosis rule base is incomplete and device-specific, so unforeseen faults are missed (brittleness) and acquisition needs experts; the counter is **model-based reasoning (MBR)** — knowledge comes from the system structure + component models, so new fault combinations are covered.

<a id="q10-which-advantage-does-technical-diagnosis-gain-from-the-model-based-approach-compared-to-expert-systems-what-is-the-crucial-difference-how-is-ml-related-to-kbs-and-to-ai-which-feature-of-neural-networks-is-worse-than-in-all-other-ai-approaches-ss-2021-task-1"></a>
### Q10. "Which advantage does technical diagnosis gain from the model-based approach compared to expert systems? What is the crucial difference? How is ML related to KBS and to AI? Which feature of neural networks is worse than in all other AI approaches?" (SS 2021 task 1)
**Answer.** (a) MBR needs **no expert knowledge acquisition** (the physical behaviour is computed automatically and built into the model) and covers **fault combinations never seen before**; the crucial difference is the *content* of the knowledge base: structure + component behaviour instead of symptom→diagnosis associations. (b) ML is a **subset of AI** and overlaps KBS through CBR; a neural network is statistical and is knowledge-based only in the weak sense that its knowledge base is the trained net with its parameters. (c) Neural networks have **no justification/explanation** for their results ("Ergebnisse werden nicht begründet") — worse than XPS, MBR, CBR and Prolog.

<a id="q11-you-must-solve-a-logistics-problem-and-can-choose-between-a-mathematical-algorithmic-operations-research-procedure-and-an-ai-procedure-give-a-condition-for-each-choice-ws-2022-23-task-1"></a>
### Q11. "You must solve a logistics problem, and can choose between a mathematical-algorithmic (operations-research) procedure and an AI procedure. Give a condition for each choice." (WS 2022/23 task 1)
**Answer.** Choose the **algorithmic/OR** procedure if the problem can be formalised exactly and the instances are small enough for an exact method within the time limit (e.g. Dijkstra on a city graph, LP for a fixed fleet) — you then get a provable optimum. Choose the **AI** procedure if the problem **cannot be formalised** (driver preferences, fuzzy time windows, unmodelled constraints) or is **NP-hard at the required instance size** (large CVRP, dynamic re-planning) and a *good* solution in time is enough.

<a id="q12-characteristic-publicly-criticised-in-ai-which-technology-really-has-it-which-never-has-it-see-q2-ws-2023-24-task-1-additionally-do-the-following-count-as-typical-goals-of-ai-compared-to-traditional-algorithmics-fast-response-time-flexible-very-broad-application-spectrum-mathematically-provably-correct-ss-2024-task-1-1-ec"></a>
### Q12. "Characteristic publicly criticised in AI, which technology really has it, which never has it." — see Q2 (WS 2023/24 task 1). Additionally: "Do the following count as typical goals of AI compared to traditional algorithmics: fast response time / flexible / very broad application spectrum / mathematically provably correct?" (SS 2024 task 1, 1 EC)
**Answer.** **No / Yes / Yes / No** — see §1.4. Official nuance for (a): fast response time is *not* an AI-specific goal, "Nein (Ja für NN)" — for neural networks it is again a practical requirement, because inference must be fast, but it is not what distinguishes AI from classical algorithmics.

<a id="q13-name-a-decisive-advantage-of-a-case-based-over-expert-system-technology-b-model-based-over-case-based-c-expert-system-over-model-based-ws-2023-24-ws-2024-25-wording-differs-slightly"></a>
### Q13. "Name a decisive advantage of (a) case-based over expert-system technology, (b) model-based over case-based, (c) expert-system over model-based." (WS 2023/24, WS 2024/25 — wording differs slightly)
*DE:* „Nennen Sie jeweils einen entscheidenden Vorteil für den Einsatz …"

**Answer (marked).** (a) CBR needs **little human effort** — no expert interview; knowledge comes free with every stored case. (b) MBR gives **mathematically secured, justifiable results** and also handles faults for which no similar case exists. (c) XPS/rule-based has a **much better response time and is generally applicable** without building a model (2024/25 wording: "nachvollziehbar" — traceable). 2024/25 also asked CBR vs. MBR: **generally applicable** (no model needed).

<a id="q14-which-of-the-two-routing-software-solutions-is-more-prone-to-the-ai-philosophy-justify-with-at-least-two-features-typical-for-ai-systems-ws-2015-16-task-1"></a>
### Q14. "Which of the two routing software solutions is more prone to the AI philosophy? Justify with at least two features typical for AI systems." (WS 2015/16 task 1)
**Answer.** **Software 2** (server solution). It (1) uses **knowledge about the individual user** — stored preferences for transport means and interchanges — instead of a fixed formal objective, and (2) performs a **multi-criteria optimisation with soft criteria**, returning **three ranked alternatives** with time, cost and interchanges. Both are typical AI features: no single provable optimum, preference-based evaluation, decision support. Software 1 is classical algorithmics: user supplies a formally complete input and A* returns exactly one optimal route by one hard criterion.

<a id="q15-how-is-ml-related-to-kbs-ai-are-neural-networks-expert-systems-are-they-knowledge-based-justify-ws-2016-17-task-6"></a>
### Q15. "How is ML related to KBS/AI … are neural networks expert systems? Are they knowledge-based? Justify." (WS 2016/17 task 6)
**Answer.** NN share with classical CBR that they **learn from examples** (training data); they differ in that CBR keeps the cases **explicitly** and reasons by similarity (transparent, explains by precedent), while an NN **does not store the training cases** — only the net and its trained parameters. NN are **not expert systems** (no expert-supplied rule base, no expert knowledge needed; they are trained with cases), but they **are knowledge-based**: the knowledge base is the network together with the trained parameters. (Marked answer WS 2016/17: "NN sind keine XPS-Systeme …, aber wissensbasiert".)

<a id="q16-sketch-the-general-kbs-architecture-name-one-type-from-symbolic-and-one-from-statistical-ai-name-a-statistical-ai-method-that-is-not-knowledge-based-and-explain-why-ws-2018-19-task-2"></a>
### Q16. "Sketch the general KBS architecture; name one type from symbolic and one from statistical AI. Name a statistical AI method that is not knowledge-based, and explain why." (WS 2018/19 task 2)
**Answer.** Architecture as in §5.4. Symbolic type: **XPS** (or MBR/CBR). Statistical type: **neural network** (or ant systems). Not knowledge-based: **ant systems** (marked answer) — there is no knowledge base that a global inference component could query; only local probabilistic rules and pheromone tables. (A neural network, by contrast, is knowledge-based: its knowledge base is the net plus the trained parameters — see Q15.)

<a id="q17-two-general-disadvantages-of-expert-systems-that-motivated-model-based-systems-two-common-and-two-different-features-of-xps-and-mbr-ws-2018-19-task-1"></a>
### Q17. "Two general disadvantages of expert systems that motivated model-based systems; two common and two different features of XPS and MBR." (WS 2018/19 task 1)
**Answer.** Disadvantages (marked answer): **experts were often not available**, and **rules were often forgotten** (respectively the expert knowledge was often faulty/incomplete). Common: both are KBS with the same 4-component architecture; both use a knowledge base plus an inference component and both can justify a diagnosis. Different: knowledge content (symptom→diagnosis vs. structure + component models); acquisition (expert interview vs. automatic); handling of unforeseen/combined faults; reusability.

> **Cross-check with the trap table below:** "a neural network is not knowledge-based" is **False** in this course — the marked answers say NN *are* knowledge-based (net + parameters), just not expert systems. The statistical technique that is *not* knowledge-based is the **ant system**.

<a id="q18-name-one-disadvantage-of-which-ai-technique-fits-this-application-application-mapping-question"></a>
### Q18. "Name one disadvantage of … / which AI technique fits this application?" — application-mapping question
Any exam paper can ask "which technique would you choose for X?" Use the table in §3: no formal specification + numeric experience → CBR/ML; explicit expert rules + justification needed → XPS; device with a known structure and unforeseen faults → MBR; combinatorial optimisation → ant algorithms/CSP methods; perception → NN.

---

<a id="9-traps-and-true-false-drills"></a>
## 9. Traps and true/false drills

| Statement | Verdict | Reason |
|---|---|---|
| An AI system must be provably correct | **False** | heuristics, no guarantee — provable correctness is a goal of algorithmics |
| Neural networks are a subset of machine learning | **True** | NN ⊂ ML ⊂ AI |
| Every knowledge-based system is an expert system | **False** | XPS ⊂ KBS, not the other way round (MBR, CBR are KBS but not XPS) |
| Case-based reasoning is not machine learning | **False** | CBR learns from examples → it is in the ML set |
| Model-based reasoning needs an expert to formulate the rules | **False** | knowledge is acquired automatically from structure + component models |
| A rule-based system can explain its answer, a neural network cannot | **True** | derivation vs. weights |
| AI is defined by the technique used | **False** | it is defined by the problem class (relevant in practice + non-formalisable or NP-hard) |
| ELIZA passed the Turing test with many users | **True** | pattern-matching rules only, 1966 |
| More training data always fixes a brittle expert system | **False** | XPS does not learn; that is CBR/ML territory |
| MBR can diagnose a fault that never occurred before | **True** | compositional reasoning over component models |
| A neural network is not knowledge-based | **False** | marked answers (WS 2016/17, WS 2018/19): its knowledge base is the net plus the trained parameters — but it is not an XPS |
| Ant systems are knowledge-based | **False** | no knowledge base that a global inference component could query |
| The "not justifiable" criticism applies to model-based reasoning | **False** | MBR derives everything from a causal model — it is the technology named in the solutions as never showing that flaw |

---

<a id="10-one-page-recall-sheet"></a>
## 10. One-page recall sheet

- **Turing (1950):** intelligent ⇔ a human cannot distinguish the behaviour from a human's. ELIZA 1966 passes it with rules only.
- **Iw's definition:** AI = practically relevant problems that are *not mathematically specifiable* **or** *NP-hard*. → heuristics, uncertainty, no proof.
- **Architectures:** XPS = rule network from an expert; MBR = structure + component models, automatic acquisition; CBR = cases + similarity measure (or trained NN); KBS = knowledge + problem-solving component = generalisation of all three.
- **Set diagram:** KBS ⊃ {XPS, MBR, CBR}; Symbolic ⊃ KBS, theorem provers, CSP solvers; Statistical ⊃ Swarm (⊃ Ant) and NN; ML = (CBR ∩ Symbolic) ∪ (NN ∩ Statistical).
- **Killer trade-off:** symbolic = explainable but brittle and expert-dependent; statistical = learns from data but is a black box.
- **80s crisis:** acquisition bottleneck + brittleness + maintenance + no reuse → MBR.
- **Applications:** MYCIN, technical diagnosis, image recognition, routing (Dijkstra/A*), swarm road navigation, TSP/VRP, game AI (Deep Blue 1997, AlphaGo 2015, AlphaGo Zero 2017), class scheduling (CSP).

---

<a id="sources"></a>
## Sources

- `WS25/class slides/AI1.pdf` — slides 2–30 (all content of this chapter)
- `WS25/class slides/AI1KBS.pdf` — the four architecture slides
- `WS25/class slides/WS2024/AAI1.pdf` — identical content, older numbering
- `WS25/class slides/AISummary_1.pdf` — official summary of chapter 1
- Exams used: `finalexamAAI2015WSeng`, `2016WSeng`, `2017WSeng`, `2018WSeng`, `2019SSeng`, `2019WSeng`, `2021SSeng`, `2021WSeng`, `2022SSeng`, `AI2022WSeng`, `2023WSeng`, `2024WSeng`, `2025SSeng`, `FinalExamAI2025WS`, `KlausurAAI2023WS`, `KlausurAAI2024SS`, `KlausurAI2025WS`, `KlausurAKI2024WS`, `KlausurAKI2025SS`, `KlausurKI2026SS`
- Images: `attachments/AI1-slide03/05/08/11/13/29.png` (rendered from `AI1.pdf`)
- Answers cross-checked against the handwritten solution booklets `LsgKlausur*.pdf` (OCR): 2016WS (NN vs. XPS, 1980s problems), 2018WS (XPS/MBR common+different, ant systems), 2019SS (symbolic vs. statistical), 2019WS (ML/NN/XPS relations), 2021SS (MBR advantage, NN flaw), 2022SS (advantages/disadvantages), 2023WS & 2025WS (criticised property → MBR), 2024WS (pairwise advantages), 2024SS (AI goals yes/no), 2025SS (why no algorithms), 2026SS (KBS architecture)

> **Reading the task numbers:** the numbers in this note follow the **English** exam papers. In the German papers and in the handwritten solution booklets the numbering differs (the booklets number continuously across the whole exam, including Parts 2 and 3) — identify a task by its title.

Related: [AI Final Exam – Study Guide](exam-prep.md) · [02. Logic Programming and Prolog](02-logic-programming-and-prolog.md) · [04. Knowledge-Based Systems](04-knowledge-based-systems.md)
