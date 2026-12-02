---
title: Artificial Intelligence Exam Prep
tags:
  - exams
  - ai
exam-date: 2026-02-09
exam-time: "16:00"
---

<a id="artificial-intelligence-exam-prep"></a>
# Artificial Intelligence — Exam Prep

!!! info "Exam"
    📅 09 Feb (Tue) · 🕐 16:00
    Schedule: [Exam Schedule](../exam-schedule.md)

<a id="exam-structure"></a>
## Exam Structure

| Part | Domain                            | Duration |
| ---- | --------------------------------- | -------: |
| 1    | Symbolic and Algorithmic AI       |   60 min |
| 2    | Statistical Machine Learning      |   30 min |
| 3    | Computer Vision and Deep Learning |   30 min |

<a id="exam-logistics"></a>
## Exam Logistics

- [ ] Room and registration
- [ ] Allowed materials (calculator? formula sheet? notes?)

---

<a id="pass-strategy-where-the-points-are"></a>
## Pass strategy — where the points are

!!! warning "What 'passing' means"
    Part 1 is **50 BE in 60 min and 50 % of the grade** → you need ≈ **25 BE** there. In the two newest papers (the format you will sit) the points split like this:

| chapter | WS 2025/26 | SS 2026 | why it matters |
|---|---:|---:|---|
| 03 Algorithmic methods | 17 | 13 | search + A\* + CSP recipes |
| 04 Knowledge-based systems | 18 | 16 | conflicts, ATMS, fault trees |
| 01 Introduction | 4 | 7 | formulaic, 1 task |
| 02 Prolog | 5 | 4 | 1 trace or formula task |
| 05 Ants | 6 | 10 | one formula + one "when to use" |
| **03 + 04 together** | **35 / 50** | **29 / 50** | **this alone can pass Part 1** |

Everything below is a drill list, not new theory: each bullet links to the exact section that teaches it.

<a id="tier-1-must-know-this-is-the-pass"></a>
### Tier 1 — must know (this is the pass)

- **KBS conflicts → preferred diagnoses** (3–8 BE, 8 papers) — vector notation, consistency, minimality, "add a conflict" update
    - Learn: [5. Candidate generation (AI4Details 5–14)](04-knowledge-based-systems.md#5-candidate-generation-ai4details-514)
    - Drill: [04.9 conflicts → diagnoses](13-previous-papers-and-mock-examinations.md#q0409) · [04.10 add a conflict](13-previous-papers-and-mock-examinations.md#q0410) · [04.17 candidate generation](13-previous-papers-and-mock-examinations.md#q0417) · [04.6 GDE conflicts](13-previous-papers-and-mock-examinations.md#q0406)
- **ATMS labels** (3–6 BE, every recent paper) — cross product, minimality removal, label(⊥) = conflicts
    - Learn: [6. Conflict generation and ATMS (AI4Details 15–26)](04-knowledge-based-systems.md#6-conflict-generation-and-atms-ai4details-1526)
    - Drill: [04.13 compute labels](13-previous-papers-and-mock-examinations.md#q0413) · [04.11 relevance](13-previous-papers-and-mock-examinations.md#q0411)
- **A\* + heuristic surgery** (5–8 BE, 10 papers) — run A\*, then break admissibility / monotonicity on purpose
    - Learn: [6. A* (AI3 slides 18–24)](03-algorithmic-methods-of-ai.md#6-a-ai3-slides-1824)
    - Drill: [03.1 draw the tree + break h](13-previous-papers-and-mock-examinations.md#q0301) · [03.11 which property fails](13-previous-papers-and-mock-examinations.md#q0311) · [03.15 admissibility](13-previous-papers-and-mock-examinations.md#q0315)
- **Complexity table + DFS trap** (2–5 BE) — BFS exp/exp, DFS exp/**linear**, infinite branch → bounded DFS
    - Learn: [4. Uninformed (blind) search (AI3 slides 11–15)](03-algorithmic-methods-of-ai.md#4-uninformed-blind-search-ai3-slides-1115)
    - Drill: [03.3 compare DFS/BFS/best-first](13-previous-papers-and-mock-examinations.md#q0303) · [03.2 game tree](13-previous-papers-and-mock-examinations.md#q0302) · [03.4 informed vs uninformed](13-previous-papers-and-mock-examinations.md#q0304)
- **n-queens forward checking** (2–6 BE, 4 papers) — name the column whose domain empties
    - Learn: [7. Pruning the search space (method 1)](03-algorithmic-methods-of-ai.md#7-pruning-the-search-space-method-1)
    - Drill: [03.8 n-queens FC](13-previous-papers-and-mock-examinations.md#q0308) · [03.5 Latin square C1/C2/C3](13-previous-papers-and-mock-examinations.md#q0305)
- **Criticised-property question + KBS architecture** (2–7 BE, every paper)
    - Learn: [4. Symbolic vs. Statistical AI](01-introduction-and-ai-architectures.md#4-symbolic-vs-statistical-ai) and [5. The four base architectures](01-introduction-and-ai-architectures.md#5-the-four-base-architectures)
    - Drill: [01.17 criticised property](13-previous-papers-and-mock-examinations.md#q0117) · [01.21 most-used architecture](13-previous-papers-and-mock-examinations.md#q0121) · [01.5 two features](13-previous-papers-and-mock-examinations.md#q0105)
- **Prolog trace** (5–8 BE, every paper) — clause order, substitution, `no = not derivable`
    - Learn: [9. Worked traces (the exam format)](02-logic-programming-and-prolog.md#9-worked-traces-the-exam-format)
    - Drill: [02.3 uncle trace](13-previous-papers-and-mock-examinations.md#q0203) · [02.5 brother-in-law](13-previous-papers-and-mock-examinations.md#q0205) · [02.8 six formulae](13-previous-papers-and-mock-examinations.md#q0208)

<a id="tier-2-high-value-for-little-effort"></a>
### Tier 2 — high value for little effort

- **ABC pheromone-table update** (7 papers, one formula)
    - Learn: [3. Formulas (all symbols defined)](05-ant-algorithms-and-swarm-intelligence.md#3-formulas-all-symbols-defined) and the marked example [4. Worked example A — ABC update, the marked exam task (WS 2018/19)](05-ant-algorithms-and-swarm-intelligence.md#4-worked-example-a-abc-update-the-marked-exam-task-ws-2018-19)
    - Drill: [05.1 ABC update](13-previous-papers-and-mock-examinations.md#q0501) · [05.2 relevant table part](13-previous-papers-and-mock-examinations.md#q0502) · [05.10 TSP evaporation + 1/L](13-previous-papers-and-mock-examinations.md#q0510)
- **"When to use ants / TSP vs shortest path"** (1–4 BE, pure talking points)
    - Learn: [7. Recurring exam questions with model answers](05-ant-algorithms-and-swarm-intelligence.md#7-recurring-exam-questions-with-model-answers)
    - Drill: [05.7 why tours not paths](13-previous-papers-and-mock-examinations.md#q0507) · [05.8 two differences](13-previous-papers-and-mock-examinations.md#q0508) · [05.12 when ants beat Dijkstra](13-previous-papers-and-mock-examinations.md#q0512)
- **Forward pass + MSE + one weight update** (5–6 BE)
    - Learn: [3. THE fully worked class example (reproduced number by number)](07-neural-networks-and-backpropagation.md#3-the-fully-worked-class-example-reproduced-number-by-number)
    - Drill: [07.1 output + update](13-previous-papers-and-mock-examinations.md#q0701) · [07.2 node→edge weights](13-previous-papers-and-mock-examinations.md#q0702) · [07.3 matrix form](13-previous-papers-and-mock-examinations.md#q0703)
- **k-means value + supervised/unsupervised** (2–5 BE)
    - Learn: [6. Exam-style drills with known optima (all verified by enumeration)](06-machine-learning-foundations.md#6-exam-style-drills-with-known-optima-all-verified-by-enumeration)
    - Drill: [06.2 clustering value](13-previous-papers-and-mock-examinations.md#q0602) · [06.3 purpose of the criterion](13-previous-papers-and-mock-examinations.md#q0603) · [06.6 supervised vs unsupervised](13-previous-papers-and-mock-examinations.md#q0606)

<a id="tier-3-only-if-the-tiers-above-are-solid"></a>
### Tier 3 — only if the tiers above are solid

- **CSP enumeration** (x,y,z / Latin square, 6–9 BE but slow)
    - Learn: [9. Fully worked CSP exam question (WS 2019/20 and SS 2023 — identical task)](03-algorithmic-methods-of-ai.md#9-fully-worked-csp-exam-question-ws-2019-20-and-ss-2023-identical-task)
    - Drill: [03.6 x,y,z CSP](13-previous-papers-and-mock-examinations.md#q0306) · [03.5 Latin square](13-previous-papers-and-mock-examinations.md#q0305)
- **Knowledge classification** (giraffe/car, 3 BE)
    - Learn + drill: [8. Recurring exam questions with model answers](04-knowledge-based-systems.md#8-recurring-exam-questions-with-model-answers) (Q2) → [04.1 giraffe](13-previous-papers-and-mock-examinations.md#q0401) · [04.2 accuracy vs probability](13-previous-papers-and-mock-examinations.md#q0402)
- **Pairwise advantages XPS/CBR/MBR** (2–3 BE, six phrases)
    - Learn: [7. Comparison tables](04-knowledge-based-systems.md#7-comparison-tables)
    - Drill: [04.14 one advantage per pair](13-previous-papers-and-mock-examinations.md#q0414) · [04.18 KBS techniques](13-previous-papers-and-mock-examinations.md#q0418)
- **Dijkstra vs A\*** (dedicated task in SS 2024)
    - Learn: [5. Dijkstra's algorithm (AI3 slides 16–17)](03-algorithmic-methods-of-ai.md#5-dijkstra-s-algorithm-ai3-slides-1617)
    - Drill: [03.14 contrast the trees](13-previous-papers-and-mock-examinations.md#q0314) · [03.9 HVV expansion order](13-previous-papers-and-mock-examinations.md#q0309)

<a id="safe-to-deprioritise"></a>
### Safe to deprioritise

- **Ontology, Game AI, NLP** — out of the current syllabus and absent from the two new Part-1 papers.
- **Chapter 08 theory** (momentum, L2, bias–variance) — never a standalone task; only the learning rate inside NN tasks and dropout → [1.6 Dropout](08-optimization-and-regularization.md#1-6-dropout).
- **CNN architecture trivia** — Part 3, 1–2 points each.

<a id="part-2-minimum-30-min"></a>
### Part 2 minimum (30 min)

k-means value + better partition, supervised vs unsupervised, cross-validation, permutation importance, one-hot/scaling, one backprop update with a stated loss convention → [3. k-means derived](06-machine-learning-foundations.md#3-k-means-derived) · [1. Definitions and equations](07-neural-networks-and-backpropagation.md#1-definitions-and-equations)

Drill: [06.2 clustering value](13-previous-papers-and-mock-examinations.md#q0602) · [06.6 supervised vs unsupervised](13-previous-papers-and-mock-examinations.md#q0606) · [06.5 cross-validation](13-previous-papers-and-mock-examinations.md#q0605) · [06.7 permutation importance](13-previous-papers-and-mock-examinations.md#q0607) · [06.8 one-hot](13-previous-papers-and-mock-examinations.md#q0608) · [07.1 output + update](13-previous-papers-and-mock-examinations.md#q0701)

<a id="part-3-minimum-30-min"></a>
### Part 3 minimum (30 min)

Coordinate systems + isotropic spacing, **manual 3×3 filter (divide by 9!)**, Gaussian/LoG idea, k-NN vs NN, output-size formula, **conv parameters = k·k·C_in·C_out + C_out**, pooling = 0 parameters → [4. Fully worked arithmetic (all verified by recomputation)](09-image-fundamentals-and-processing.md#4-fully-worked-arithmetic-all-verified-by-recomputation) · [3. Worked numerics (all verified by code)](10-cnns-and-cnn-architectures.md#3-worked-numerics-all-verified-by-code)

RNN hidden formula + two training problems, LSTM gates → [1. Definitions and equations (exactly as the handout)](11-recurrent-neural-networks-and-lstm.md#1-definitions-and-equations-exactly-as-the-handout)

Attention `softmax(QKᵀ/√d_k)V`, self-attention, ViT patch count → [1. Definitions and equations (with every dimension)](12-attention-and-vision-transformers.md#1-definitions-and-equations-with-every-dimension)

Drill — vision: [09.2 mean filter](13-previous-papers-and-mock-examinations.md#q0902) · [09.3 filter response / LoG](13-previous-papers-and-mock-examinations.md#q0903) · [09.4 T/F image basics](13-previous-papers-and-mock-examinations.md#q0904) · [09.5 isotropic](13-previous-papers-and-mock-examinations.md#q0905) · [10.1 params](13-previous-papers-and-mock-examinations.md#q1001) · [10.9 conv params](13-previous-papers-and-mock-examinations.md#q1009) · [10.2 output size](13-previous-papers-and-mock-examinations.md#q1002) · [10.4 pooling](13-previous-papers-and-mock-examinations.md#q1004) · [10.5 batch norm / sigmoid](13-previous-papers-and-mock-examinations.md#q1005)

Drill — sequence: [11.1 RNN formula](13-previous-papers-and-mock-examinations.md#q1101) · [11.2 two training problems](13-previous-papers-and-mock-examinations.md#q1102) · [12.1 why attention](13-previous-papers-and-mock-examinations.md#q1201) · [12.2 transformer block](13-previous-papers-and-mock-examinations.md#q1202) · [12.3 ViT pipeline](13-previous-papers-and-mock-examinations.md#q1203)

<a id="three-traps-that-cost-easy-points"></a>
### Three traps that cost easy points

1. **State the loss convention** — SS 2024's marked page says $w_{11}=6.6$; gradient descent gives **4.8**. Write "$E=\frac12\sum$, $w\leftarrow w-\alpha\partial E/\partial w$".
2. **"Mittelwertfilter" divides by 9** — the marked test exam prints only the sums 20/38/37.
3. **Task numbers differ** between English paper, German paper and booklet — answer by topic, not by number.

<a id="if-you-only-have-a-week"></a>
### If you only have a week

| day | chapters | drill |
|---|---|---|
| 1 | 04 | conflicts → update → ATMS (Tier 1) |
| 2 | 03 | A\*, complexity table, n-queens FC |
| 3 | 03 + 04 mixed | redo the worked examples without notes |
| 4 | 01, 02, 05 | formulas + Prolog traces |
| 5 | 06, 07 | k-means + backprop recipe |
| 6 | 09–12 | Part-3 checklist, Exercise I/II/III |
| 7 | all | **Mock A and Mock B under time**, then reread only your errors |

All 125 distinct questions with answers, the ten recurring templates and the three mock exams live in [4. Distinct questions, topic by topic, with exam-ready solutions](13-previous-papers-and-mock-examinations.md#4-distinct-questions-topic-by-topic-with-exam-ready-solutions) · [5. The ten recurring question templates](13-previous-papers-and-mock-examinations.md#5-the-ten-recurring-question-templates) · [7. Mock exams and a 7-day plan](13-previous-papers-and-mock-examinations.md#7-mock-exams-and-a-7-day-plan).

**Question-bank shortcuts** — drill the block for the chapter you are revising (every entry has the marked answer, and the ones with a diagram show the exam page):

[01 Introduction (21)](13-previous-papers-and-mock-examinations.md#4-1-chapter-01-introduction-and-architectures) · [02 Prolog (16)](13-previous-papers-and-mock-examinations.md#4-2-chapter-02-logic-programming) · [03 Algorithms (15)](13-previous-papers-and-mock-examinations.md#4-3-chapter-03-algorithmic-methods) · [04 KBS (18)](13-previous-papers-and-mock-examinations.md#4-4-chapter-04-knowledge-based-systems) · [05 Ants (12)](13-previous-papers-and-mock-examinations.md#4-5-chapter-05-ant-algorithms) · [06 ML (9)](13-previous-papers-and-mock-examinations.md#4-6-chapter-06-machine-learning-foundations) · [07–08 NN (10)](13-previous-papers-and-mock-examinations.md#4-7-chapters-0708-neural-networks-optimisation-regularisation) · [09–10 Images/CNN (14)](13-previous-papers-and-mock-examinations.md#4-8-chapters-0910-image-fundamentals-and-cnns-part-3) · [11–12 RNN/Attention (10)](13-previous-papers-and-mock-examinations.md#4-9-chapters-1112-rnn-lstm-and-attention-part-3) · [old syllabus (8)](13-previous-papers-and-mock-examinations.md#4-10-out-of-scope-questions-from-the-old-papers-not-in-chapters-0112)

---

<a id="part-1-symbolic-and-algorithmic-ai"></a>
# Part 1 – Symbolic and Algorithmic AI

<a id="01-introduction-and-ai-architectures"></a>
## [01. Introduction and AI Architectures](01-introduction-and-ai-architectures.md)

- [ ] Definition and goals of AI
- [ ] Turing Test
- [ ] Applications of AI
- [ ] Symbolic vs. Statistical AI
- [ ] Expert Systems (XPS)
- [ ] Model-Based Reasoning (MBR)
- [ ] Case-Based Reasoning (CBR)
- [ ] Knowledge-Based Systems (KBS)
- [ ] Architecture diagrams
- [ ] Classification of AI techniques
- [ ] Advantages and disadvantages

Sources: AI1.pdf, AI1KBS.pdf

<a id="02-logic-programming-and-prolog"></a>
## [02. Logic Programming and Prolog](02-logic-programming-and-prolog.md)

- [ ] Propositional logic
- [ ] Predicate logic
- [ ] Automatic theorem proving
- [ ] Goals and limitations of logic programming
- [ ] Horn clauses
- [ ] Prolog syntax and operators
- [ ] Facts, rules and queries
- [ ] Unification
- [ ] Resolution
- [ ] Backtracking
- [ ] Recursive rules and infinite loops
- [ ] Logical formula conversion
- [ ] Prolog query tracing

Source: AI2.pdf

<a id="03-algorithmic-methods-of-ai"></a>
## [03. Algorithmic Methods of AI](03-algorithmic-methods-of-ai.md)

<a id="constraint-satisfaction-problems"></a>
### Constraint Satisfaction Problems
- [ ] Variables and domains
- [ ] Strict and soft constraints
- [ ] Optimization criteria
- [ ] Valid and optimal solutions
- [ ] University scheduling
- [ ] Travelling Salesman Problem
- [ ] Shortest path problems
- [ ] Partial and global solutions

<a id="search-strategies"></a>
### Search Strategies
- [ ] Search graphs and trees
- [ ] Breadth-first search (BFS)
- [ ] Depth-first search (DFS)
- [ ] Best-first search
- [ ] Informed and uninformed search
- [ ] Runtime complexity
- [ ] Memory complexity
- [ ] Infinite search spaces

<a id="shortest-path-algorithms"></a>
### Shortest Path Algorithms
- [ ] Dijkstra's algorithm
- [ ] A* algorithm
- [ ] Open and Done sets
- [ ] Heuristic evaluation functions
- [ ] Admissibility
- [ ] Monotonicity
- [ ] A* vs. Dijkstra

<a id="csp-optimization"></a>
### CSP Optimization
- [ ] Complete testing
- [ ] Partial testing
- [ ] Backtracking
- [ ] Forward checking
- [ ] N-Queens problem
- [ ] Min-conflicts
- [ ] Tabu list
- [ ] Simulated annealing

Sources: AI3.pdf, AI3GraphSlides.pdf

<a id="04-knowledge-based-systems"></a>
## [04. Knowledge-Based Systems](04-knowledge-based-systems.md)

<a id="knowledge-classification"></a>
### Knowledge Classification
- [ ] Deep vs. shallow
- [ ] Certain vs. uncertain
- [ ] Exact vs. fuzzy

<a id="symptom-based-diagnosis"></a>
### Symptom-Based Diagnosis
- [ ] Technical diagnosis
- [ ] Semantic networks
- [ ] Fault trees
- [ ] Decision trees
- [ ] Conjunctive and disjunctive relationships
- [ ] Advantages and disadvantages

<a id="model-based-diagnosis"></a>
### Model-Based Diagnosis
- [ ] System structure
- [ ] Component models
- [ ] Normal and faulty behaviour
- [ ] General Diagnostic Engine (GDE)
- [ ] Adders and multipliers example
- [ ] Three-bulb example
- [ ] Diagnostic cycle

<a id="candidate-generation"></a>
### Candidate Generation
- [ ] Behavioural modes
- [ ] Candidate vectors
- [ ] Conflict vectors
- [ ] Consistency
- [ ] Maximum preferred diagnoses
- [ ] Preference networks
- [ ] Candidate generation algorithm
- [ ] Updating diagnoses
- [ ] Elimination of irrelevant conflicts

<a id="conflict-generation-and-atms"></a>
### Conflict Generation and ATMS
- [ ] Truth Maintenance Systems (TMS)
- [ ] Assumption-Based TMS (ATMS)
- [ ] Assumptions and assertions
- [ ] Environments
- [ ] Labels
- [ ] Justifications
- [ ] Label calculations
- [ ] Label updates
- [ ] Minimal conflicts
- [ ] New observations
- [ ] ATMS application in diagnosis

<a id="reasoning-technique-comparison"></a>
### Reasoning Technique Comparison
- [ ] Heuristic reasoning
- [ ] Causal reasoning
- [ ] Case-based reasoning
- [ ] Data mining
- [ ] XPS vs. MBR vs. CBR

Sources: AI4.pdf, AI4Details.pdf (slides 1–26)

<a id="05-ant-algorithms-and-swarm-intelligence"></a>
## [05. Ant Algorithms and Swarm Intelligence](05-ant-algorithms-and-swarm-intelligence.md)

<a id="natural-ant-systems"></a>
### Natural Ant Systems
- [ ] Swarm intelligence
- [ ] Natural ant behaviour
- [ ] Probabilistic decisions
- [ ] Pheromones
- [ ] Reinforcement and evaporation
- [ ] Dynamic routing

<a id="ant-based-control-abc"></a>
### Ant-Based Control (ABC)
- [ ] Pheromone tables
- [ ] Probability distributions
- [ ] Forward and backward ants
- [ ] Routing table updates
- [ ] Numerical exercises

<a id="ant-colony-optimization-aco"></a>
### Ant Colony Optimization (ACO)
- [ ] Travelling Salesman Problem
- [ ] Initialization
- [ ] Heuristic visibility
- [ ] Movement probabilities
- [ ] Pheromone evaporation
- [ ] Pheromone reinforcement
- [ ] Multi-ant cycle calculations
- [ ] Elite ants
- [ ] Nearest-neighbour lists
- [ ] ABC vs. ACO

<a id="logistic-applications"></a>
### Logistic Applications
- [ ] Vehicle Routing Problem (VRP)
- [ ] Capacitated VRP (CVRP)
- [ ] Time windows
- [ ] Optimization criteria
- [ ] Advantages and limitations

Sources: AI5.1.pdf, AI5.2.pdf

---

<a id="part-2-statistical-machine-learning"></a>
# Part 2 – Statistical Machine Learning

<a id="06-machine-learning-foundations"></a>
## [06. Machine Learning Foundations](06-machine-learning-foundations.md)

- [ ] Supervised learning
- [ ] Unsupervised learning
- [ ] Classification
- [ ] Regression
- [ ] Training, validation and test datasets
- [ ] Generalization
- [ ] Feature engineering
- [ ] Feature encoding
- [ ] One-hot encoding
- [ ] Clustering
- [ ] K-means
- [ ] X-means
- [ ] Cross-validation

<a id="07-neural-networks-and-backpropagation"></a>
## [07. Neural Networks and Backpropagation](07-neural-networks-and-backpropagation.md)

- [ ] Artificial neurons
- [ ] Weights and biases
- [ ] Input, hidden and output layers
- [ ] Activation functions
- [ ] Sigmoid
- [ ] Tanh
- [ ] ReLU
- [ ] Forward propagation
- [ ] Loss functions
- [ ] Mean squared error (MSE)
- [ ] Computational graphs
- [ ] Chain rule
- [ ] Backpropagation
- [ ] Gradient calculations
- [ ] Weight updates
- [ ] Node-based vs. edge-based weights
- [ ] Deep neural networks

<a id="08-optimization-and-regularization"></a>
## [08. Optimization and Regularization](08-optimization-and-regularization.md)

- [ ] Loss landscapes
- [ ] Gradient descent
- [ ] Stochastic gradient descent
- [ ] Mini-batch gradient descent
- [ ] Learning rate
- [ ] Momentum
- [ ] Local minima and saddle points
- [ ] Overfitting and underfitting
- [ ] Bias-variance trade-off
- [ ] L2 regularization
- [ ] Weight decay
- [ ] Dropout
- [ ] Early stopping

---

<a id="part-3-computer-vision-and-deep-learning"></a>
# Part 3 – Computer Vision and Deep Learning

<a id="09-image-fundamentals-and-processing"></a>
## [09. Image Fundamentals and Processing](09-image-fundamentals-and-processing.md)

- [ ] Digital image representation
- [ ] Pixels and voxels
- [ ] Grayscale and RGB images
- [ ] Image coordinate systems
- [ ] World and camera coordinates
- [ ] Isotropic and anisotropic spacing
- [ ] Image classification
- [ ] Nearest-neighbour classification
- [ ] K-nearest neighbour classification
- [ ] Spatial filtering
- [ ] Convolution
- [ ] Box filters
- [ ] Mean filters
- [ ] Manual convolution calculations

<a id="10-cnns-and-cnn-architectures"></a>
## [10. CNNs and CNN Architectures](10-cnns-and-cnn-architectures.md)

<a id="cnn-fundamentals"></a>
### CNN Fundamentals
- [ ] Convolutional layers
- [ ] Filters and kernels
- [ ] Feature maps
- [ ] Stride
- [ ] Padding
- [ ] Output dimensions
- [ ] Receptive fields
- [ ] Parameter sharing
- [ ] Max pooling
- [ ] Average pooling
- [ ] Activation functions
- [ ] Sigmoid limitations
- [ ] Batch normalization
- [ ] Convolutional parameter counting
- [ ] Fully connected parameter counting

<a id="cnn-architectures"></a>
### CNN Architectures
- [ ] AlexNet
- [ ] ZFNet
- [ ] VGG
- [ ] Stacked 3 × 3 convolutions
- [ ] GoogLeNet
- [ ] Inception modules
- [ ] 1 × 1 convolutions
- [ ] ResNet
- [ ] Residual blocks
- [ ] Skip connections
- [ ] Efficient CNNs
- [ ] MobileNet
- [ ] ShuffleNet

<a id="11-recurrent-neural-networks-and-lstm"></a>
## [11. Recurrent Neural Networks and LSTM](11-recurrent-neural-networks-and-lstm.md)

<a id="recurrent-neural-networks"></a>
### Recurrent Neural Networks
- [ ] Sequential data
- [ ] RNN architecture
- [ ] Input-output configurations
- [ ] Hidden states
- [ ] Learnable weight matrices
- [ ] Hidden state equations
- [ ] Parameter sharing
- [ ] RNN unrolling

<a id="language-modeling"></a>
### Language Modeling
- [ ] Sequence prediction
- [ ] Character-level language models
- [ ] Sequence-to-sequence models

<a id="rnn-training"></a>
### RNN Training
- [ ] Backpropagation Through Time (BPTT)
- [ ] Vanishing gradients
- [ ] Exploding gradients
- [ ] Gradient clipping

<a id="long-short-term-memory"></a>
### Long Short-Term Memory
- [ ] LSTM architecture
- [ ] Cell state
- [ ] Hidden state
- [ ] Forget gate
- [ ] Input gate
- [ ] Output gate
- [ ] Candidate cell state
- [ ] State update equations
- [ ] Gradient flow
- [ ] RNN vs. LSTM

<a id="12-attention-and-vision-transformers"></a>
## [12. Attention and Vision Transformers](12-attention-and-vision-transformers.md)

<a id="attention"></a>
### Attention
- [ ] Encoder-decoder architecture
- [ ] Limitations of sequence-to-sequence RNNs
- [ ] Attention mechanism
- [ ] Queries, keys and values
- [ ] Attention scores
- [ ] Scaled dot-product attention
- [ ] Self-attention
- [ ] Multi-head attention

<a id="transformers"></a>
### Transformers
- [ ] Transformer architecture
- [ ] Positional encoding
- [ ] Encoder blocks
- [ ] Decoder blocks
- [ ] Feed-forward networks
- [ ] Residual connections
- [ ] Layer normalization
- [ ] Transformers vs. RNNs

<a id="vision-transformers"></a>
### Vision Transformers
- [ ] Image patch extraction
- [ ] Patch embeddings
- [ ] Positional embeddings
- [ ] Classification token
- [ ] Transformer encoder
- [ ] Classification head
- [ ] ViT architecture
- [ ] ViT vs. CNN

Sources: part_3_handouts.pdf, part_3_ex_solutions.pdf

---

<a id="final-exam-preparation"></a>
# Final Exam Preparation

<a id="13-previous-papers-and-mock-examinations"></a>
## [13. Previous Papers and Mock Examinations](13-previous-papers-and-mock-examinations.md)

<a id="previous-question-papers"></a>
### Previous Question Papers
- [ ] SS 2019
- [ ] WS 2019/20
- [ ] WS 2020/21
- [ ] SS 2021
- [ ] WS 2021/22
- [ ] SS 2022
- [ ] SS 2023
- [ ] WS 2023/24
- [ ] WS 2024/25
- [ ] SS 2025

<a id="numerical-revision"></a>
### Numerical Revision
- [ ] Prolog query tracing
- [ ] BFS and DFS
- [ ] Dijkstra and A*
- [ ] CSP and forward checking
- [ ] Preferred diagnoses
- [ ] ATMS label updates
- [ ] ABC and ACO calculations
- [ ] K-means clustering
- [ ] Forward propagation
- [ ] Backpropagation
- [ ] Convolution
- [ ] CNN output dimensions
- [ ] Parameter counting
- [ ] RNN and LSTM calculations

<a id="final-revision"></a>
### Final Revision
- [ ] Formula sheet
- [ ] Architecture diagrams
- [ ] Comparison tables
- [ ] True/False questions
- [ ] Recurring theory questions
- [ ] Part 3 test examination
- [ ] Timed mock examination 1
- [ ] Timed mock examination 2
- [ ] Timed mock examination 3
- [ ] Error log and weak-topic revision

---

<a id="excluded-topics"></a>
## Excluded Topics

- AI5.1ext
- AI4Details after slide 26
- Extended diagnostic repair functionality

<a id="scope-to-verify"></a>
## Scope to Verify

- Complete Part 2 syllabus
- Ontology Management
- Game AI

---

<a id="resources"></a>
## Resources

- [13. Previous Papers and Mock Examinations](13-previous-papers-and-mock-examinations.md)
- Previous papers: `FinalExams/`
