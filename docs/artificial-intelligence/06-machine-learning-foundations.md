> **Scope:** supervised vs. unsupervised learning; classification vs. regression; training/validation/test split; generalisation, under-/overfitting as concepts (details ch. 08); feature engineering, encoding (one-hot, dummy), scaling; clustering; k-means and x-means; cross-validation; data mining.
>
> **Sources:** `WS2024/AAI4.4.pdf` (38 slides, the FH source), `AAI4.4_Feature_Engineering.pdf` (46 slides, Prof. Annuth), `AAISummary.pdf` §4.4, `Ref/deeplearningbook/05_ml.pdf` (marked "book"), exams 2018–2025.
>
> **Exam weight:** Part 2 chapter, examined in the old Part-1 papers as **"Machine Learning" / "Data Mining" / "Feature Engineering"** tasks: 1–6 points, usually one k-means computation plus one concept question.
>
> **Note:** this folder has **no dedicated Part-2 slide deck** beyond `AAI4.4`; anything taken from the Deep Learning book or general practice is marked **[book]** or **[general]**.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| Topic | Slides | Exams |
|---|---|---|
| Supervised learning, training/test error, under/overfitting | AAI44 4–7 | 2024WS, 2018WS |
| Feature engineering, distances, encoding, scaling | FE 4–14, 36–42 | 2024WS, 2025SS |
| Cross-validation, feature selection | AAI44 26 | 2023WS |
| Data mining, clustering, k-means, x-means | AAI44 27–28 | 2018WS, 2020WS, 2022SS, 2023WS, 2024SS, 2024WS |
| Autoencoder (unsupervised NN) | AAI44 29 | — |

---

<a id="1-definitions-with-slide-numbers"></a>
## 1. Definitions (with slide numbers)

> **Definition (machine learning / supervised learning).** Given **cases as vectors** with known outputs ("complete symptom vectors"), these are "learnt" and build the knowledge base; for **new vectors with unknown parameters**, the system assigns values. The **inference engine** finds the closest learnt vector or interpolates between nearby ones (AAI44 slides 4–5). The slides call this "the principle (also called **supervised learning**)" — learning **with** known results.

> **Definition (training error / test error).** Fixing the function class makes it impossible for all training examples to be solved exactly → **training error**. After the function is chosen it is applied to **test** examples → **test error**. Optimisation goal: keep the training error small **and** keep the test error close to the training error (slide 6).

> **Definition (underfitting / overfitting).** A **too small** function class (e.g. low polynomial degree) ⇒ training error too high ⇒ **underfitting**. A **too large** class (too high degree) ⇒ test error too high ⇒ **overfitting** (slide 6, graphics from Goodfellow et al.).

![AI44-slide06.png](attachments/AI44-slide06.png)

> **Definition (classification / regression).** Classification predicts a **discrete** label, regression a **continuous** value. The slides treat both as *function fitting*: classification = a function separating classes; regression = finding weights $w_i$ of $f(x_1,\dots,x_n)=\sum_i w_i x_i$ (linear regression, slide 7).

> **Definition (unsupervised learning / data mining).** Given data **without known results**: "Is it possible to classify this input into different categories?" Classification methods: **cluster detection**, greatest-gap detection; common techniques: nearest neighbour, k-means. "Learning in this context means: continuous adaptation to changing data" (slides 27–28).

> **Definition (clustering).** Grouping samples so that samples in one group are more similar to each other than to samples of other groups; the similarity is measured by a **distance** in feature space (FE slides 4–9).

> **Definition (k-means criterion / variance).** For clusters $C_1,\dots,C_k$ with means $\mu_c$:
>
> $$J \;=\; \sum_{c=1}^{k}\sum_{x\in C_c}\lVert x-\mu_c\rVert^2 .$$
>
> The slides call this quantity the **variance** ("sum of the square distances to the mean") and the algorithm keeps the arrangement with the **minimum** (AAI44 slide 28).

> **Definition (x-means).** k-means does **not** determine $k$ (step 1 fixes it). Without fixing $k$, the method is generalised to find an "optimum" $k$ — that is **x-means** (slide 28; details in a seminar talk, not in the slides).

> **Definition (cross-validation).** Split the training set into two (or more) parts: train on one part and test on the other, then **do the same vice versa** (slide 26).

![AI44-slide26.png](attachments/AI44-slide26.png)

> **Definition (feature engineering).** Transform data into **same-sized vectors** such that their **distances express similarity** with respect to the dependent variable; machine learning builds models in a fixed space, so all observations must have the **same dimension** (FE slides 4–5).

> **Definition (one-hot encoding).** Replace one categorical component by $|C|$ binary components, exactly one of which is 1 (FE slide 37). **Dummy encoding** drops one of them and uses the origin for that category (slide 38).

> **Definition (normalisation / feature scaling).** Remove unintended differences in importance caused by different scales:
> - **Min-max (linear) scaling:** $x' = \dfrac{x-x_{\min}}{x_{\max}-x_{\min}} \in [0;1]$ (slide 41),
> - **z-scaling:** $x' = \dfrac{x-\mu}{\sigma}$ — "by far the most common scaling" (slide 42).

> **Definition (permutation feature importance).** Measure a feature's importance by **permuting** its values and observing how much the model's performance drops (FE slides 413–424).

---

<a id="2-intuition-analogy-real-world-example"></a>
## 2. Intuition, analogy, real-world example

| Concept | Intuition | Analogy | Real-world example (course/reference) |
|---|---|---|---|
| supervised learning | learn from cases **with** the answer | learning to drive with an instructor who corrects you | case-based diagnosis: symptom vector → fault |
| unsupervised learning | find structure **without** answers | sorting a pile of photos into groups without labels | customer segmentation, cluster detection in "big data" |
| training vs test error | exam training vs the real exam | practising past papers vs the actual exam | predicting delays in public transport (Tollmien, SS 2018) |
| underfitting | the model is too simple to capture the pattern | a straight line through a curve | a linear classifier for XOR-like data |
| overfitting | the model memorises the training cases | learning the answers of the practice exam by heart | too-high polynomial degree |
| feature engineering | make the data *speak the model's language* | translating a menu into the chef's units | 28×28 image flattened to a 784-vector (FE slide 30) |
| one-hot | one light switch per category | three switches, exactly one on | Cat/Dog/Mouse → (1,0,0)/(0,1,0)/(0,0,1) |
| scaling | make features comparable | comparing prices in € and ¥ without conversion | age ≈ 40 vs income ≈ 50 000 |
| k-means | alternate "who belongs to whom" and "where is the centre" | dividing a room of people by where they stand, then moving to the middle of each group | cluster detection in NXP data (Lützelberger talk, 2018) |
| local optimum of k-means | the first grouping shapes the result | seating guests by the first table they sat at | bad initial centroids |
| x-means | let the data decide how many groups | splitting a big group until it stops helping | finding the "optimum" k |
| cross-validation | swap the roles of train and test | two examiners marking each other's papers | model selection with small data |

---

<a id="3-k-means-derived"></a>
## 3. k-means derived

**Algorithm (classic assignment/update form — the one the exams use):**

1. Choose $k$ and **initial centroids** $\mu_1,\dots,\mu_k$ (often $k$ random points).
2. **Assignment step:** put every point into the cluster of its **nearest** centroid.
3. **Update step:** recompute each centroid as the **mean** of its points.
4. Repeat 2–3 until the assignment (or $J$) does not change.

**The slides' wording** (AAI44 slide 28) describes the same objective differently: fix $k$; select $k$ arbitrary clusters and compute their means; determine the variance; "reshuffle the $k$ clusters and repeat, store the minimum"; repeat until the minimum does not "considerably" improve.

**Why it terminates.** Both steps can only decrease (or keep) $J$: assignment decreases $J$ for fixed centroids, and the mean is the point minimising the sum of squared distances. $J\ge 0$ and there are finitely many assignments ⇒ the algorithm stops (typically after a handful of iterations).

**Why it can stop in a local optimum.** $J$ is **not convex** in the joint assignment; the result depends on the initial centroids. Different starts give different local minima, so one runs k-means several times and keeps the best $J$. **Finding the best arrangement is NP-hard** (slide 28, "Remark").

**Choosing $k$.** k-means cannot do it (step 1). Practical routes: run for several $k$ and compare $J$ (elbow), or use **x-means**, which starts from a k-means solution and **splits** clusters while the split improves the criterion (slide 28 + seminar talk).

![AI44-slide28.png](attachments/AI44-slide28.png)

**Exam consequence:** a task that gives you a clustering and asks for "the value" wants $J$ (sum of squared distances to the cluster means); "find a better division" wants a partition with a **smaller** $J$ — exactly what a manual improvement step does.

---

<a id="4-worked-example-a-k-means-on-6-points-k-2-all-iterations"></a>
## 4. Worked example A — k-means on 6 points, k=2, all iterations

**Data:** $P_1(1,1)$, $P_2(2,1)$, $P_3(3,1)$, $P_4(10,1)$, $P_5(11,1)$, $P_6(12,1)$. **Bad initialisation** (deliberately): $\mu_1=P_2=(2,1)$, $\mu_2=P_3=(3,1)$.

**Iteration 1** (assignment by Euclidean distance):

| point | distance to (2,1) | distance to (3,1) | cluster |
|---|---|---|---|
| P1 (1,1) | 1 | 2 | 1 |
| P2 (2,1) | 0 | 1 | 1 |
| P3 (3,1) | 1 | 0 | 2 |
| P4 (10,1) | 8 | 7 | 2 |
| P5 (11,1) | 9 | 8 | 2 |
| P6 (12,1) | 10 | 9 | 2 |

New means: $\mu_1 = (1.5,\,1)$ (from P1,P2), $\mu_2 = (9,\,1)$ (from P3,P4,P5,P6).

**Iteration 2:**

| point | to (1.5,1) | to (9,1) | cluster |
|---|---|---|---|
| P1 | 0.5 | 8 | 1 |
| P2 | 0.5 | 7 | 1 |
| P3 | **1.5** | 6 | **1** ← moves! |
| P4 | 8.5 | 1 | 2 |
| P5 | 9.5 | 2 | 2 |
| P6 | 10.5 | 3 | 2 |

New means: $\mu_1 = (2,\,1)$ (P1,P2,P3), $\mu_2 = (11,\,1)$ (P4,P5,P6).

**Iteration 3:** distances unchanged in sign (P3: 1 to $\mu_1$ vs 8 to $\mu_2$) ⇒ assignment stable ⇒ **converged**.

**Final $J$:** cluster 1: $(1-2)^2+(2-2)^2+(3-2)^2 = 2$; cluster 2: $(10-11)^2+(11-11)^2+(12-11)^2 = 2$ ⇒ **$J=4$**.

*Verified by recomputation (Python, all iterations and distances).* This is the global optimum here — the bad start cost two extra iterations but still found it.

**What the example teaches:** the assignment can change **after** the first update (P3), so "one pass" is never enough; and a bad initialisation changes the **path**, not necessarily the result.

---

<a id="5-worked-example-b-categorical-encoding-and-scaling"></a>
## 5. Worked example B — categorical encoding and scaling

**Data:** one row of a (toy) customer table — `age = 40`, `income = 50 000`, `pet = Dog`.

**(a) One categorical component does not work** (FE slide 37): Cat $\hat=0$, Dog $\hat=1$, Mouse $\hat=2$ gives distances Cat–Dog = 1, Dog–Mouse = 1, but Cat–Mouse = **2**, i.e. it invents a bigger difference. **One-hot** removes that:

$$\text{Cat}=(1,0,0),\quad \text{Dog}=(0,1,0),\quad \text{Mouse}=(0,0,1)
\;\Rightarrow\; d=\sqrt2 \text{ for every pair.}$$

**Vector for our row:** $(40,\ 50000,\ 0,\ 1,\ 0)$ — same length for every row, which is obligatory (FE slide 5).

**(b) Without scaling the distance is meaningless.** Compare with a second row `age = 41`, `income = 51 000`: the age difference is 1, the income difference is 1000, so the Euclidean distance is dominated by income. **Min-max** on age $[20;60]$ and income $[20\,000;80\,000]$:

$$x'_{\text{age}} = \frac{40-20}{60-20}=0.5,\qquad x'_{\text{income}}=\frac{50000-20000}{80000-20000}=0.5 .$$

**Z-scaling** with $\mu_{\text{age}}=40,\ \sigma_{\text{age}}=10$ and $\mu_{\text{inc}}=50\,000,\ \sigma_{\text{inc}}=15\,000$ gives $0$ and $0$ — both rows become comparable.

*Verified by recomputation.* **[general]** Standard practice detail not in the slides: fit the scaling parameters on the **training** set only and reuse them at prediction time (the FE deck makes the same point structurally: "The model was created on transformed samples, thus incoming samples need to be transformed before using them", slide 34).

![FE-slide37.png](attachments/FE-slide37.png)

---

<a id="6-exam-style-drills-with-known-optima-all-verified-by-enumeration"></a>
## 6. Exam-style drills with known optima (all verified by enumeration)

**(a) SS 2024, task 12.** $C_1=\{(1,2),(3,4)\}$, $C_2=\{(1,1),(4,4)\}$.
$J = [\underbrace{2+2}_{C_1:\ \mu=(2,3)}] + [\underbrace{4.5+4.5}_{C_2:\ \mu=(2.5,2.5)}] = \mathbf{13}$.
Better division: $\{(1,2),(1,1)\}$ and $\{(3,4),(4,4)\}$ ⇒ $J = (0.25+0.25)+(0.25+0.25) = \mathbf{1}$, which is the **optimum over all 2-partitions** (checked exhaustively).

**(b) WS 2020/21, task 8.** $C_1=\{(1,1),(1,5)\}$, $C_2=\{(2,4),(2,5)\}$: $J = (4+4)+(0.25+0.25) = \mathbf{8.5}$.
Better: $\{(1,1)\}$ and $\{(1,5),(2,4),(2,5)\}$ ⇒ $J = 0 + \mathbf{1.333}$ — the optimum (the hint says "draw the points and decide by eye": three points crowd in the upper right).

**(c) WS 2024/25, task 13.** Clusters $\{(1,2),(3,4)\}$, $\{(2,2),(6,6)\}$, $\{(4,4)\}$: **mean Euclidean deviation** per point $= \frac{\sqrt2+\sqrt2+\sqrt8+\sqrt8+0}{5} = \mathbf{1.697}$; the variance version is 20.
Better: $\{(1,2),(2,2)\}$, $\{(3,4),(4,4)\}$, $\{(6,6)\}$ ⇒ mean deviation $\mathbf{0.4}$ (variance 1).

> **Method for any such task:** compute the centroid of each given cluster, the squared distances of its points (or the plain distances if the task says "Abweichung"), add up / average; then move the obviously misplaced point and recompute. **State the criterion you use** — variance (squared) or mean distance.

---

<a id="7-tables"></a>
## 7. Tables

<a id="7-1-learning-paradigms"></a>
### 7.1 Learning paradigms

| | supervised | unsupervised | reinforcement **[general]** |
|---|---|---|---|
| data | inputs **with** labels/outputs | inputs only | states + rewards from interaction |
| goal | predict the label/value | find structure/clusters | maximise long-term reward |
| examples in course | regression, classification, NN training, CBR | data mining, clustering, k-means, autoencoder | not covered in the slides |
| typical exam phrase | "complete symptom vectors are learnt" | "machine learning without known results" | — |

<a id="7-2-classification-vs-regression"></a>
### 7.2 Classification vs. regression

| | classification | regression |
|---|---|---|
| output | discrete class | continuous value |
| loss (typical) | cross-entropy / misclassification | mean squared error |
| course example | diagnosis (fault class), image class | delay prediction, price prediction |

<a id="7-3-distance-measures-fe-slides-1214"></a>
### 7.3 Distance measures (FE slides 12–14)

| measure | formula | when |
|---|---|---|
| Euclidean ($L_2$) | $\sqrt{\sum_i (x_i-y_i)^2}$ | default in Euclidean space |
| Manhattan ($L_1$) | $\sum_i \lvert x_i-y_i\rvert$ | grid-like movement, closeness matters per feature |
| Canberra | $\sum_i \frac{\lvert x_i-y_i\rvert}{\lvert x_i\rvert+\lvert y_i\rvert}$ | outliers far from the origin weigh less |
| cosine | $1-\frac{x\cdot y}{\lVert x\rVert\lVert y\rVert}$ | direction/occurrence matters (text) |

<a id="7-4-which-metric-for-which-task-general"></a>
### 7.4 Which metric for which task **[general]**

| task | metric |
|---|---|
| balanced classification | accuracy |
| imbalanced classification | precision / recall / F1 |
| regression | MAE, MSE/RMSE |
| clustering quality | $J$ (within-cluster variance), silhouette |

---

<a id="8-recurring-exam-questions-with-model-answers"></a>
## 8. Recurring exam questions with model answers

> German originals quoted and translated. Task numbers follow the English papers; German papers and the solution booklets number differently.

<a id="q1-explain-the-difference-between-supervised-and-unsupervised-learning-give-a-typical-application-of-unsupervised-learning-ws-2024-25-task-10"></a>
### Q1. "Explain the difference between supervised and unsupervised learning. Give a typical application of unsupervised learning." (WS 2024/25, task 10)
*DE:* „Erklären Sie den Unterschied zwischen supervised und unsupervised learning. Geben Sie eine typische Anwendung von unsupervised learning an."

**Answer.** Supervised: the training data come **with** the correct outputs (labels), the model learns the mapping input → output and is evaluated on test data. Unsupervised: **no** outputs are given; the goal is to find structure — clusters, groups, anomalies. Typical application: **customer/market segmentation**, cluster detection in large data sets, anomaly detection.

<a id="q2-how-can-the-importance-of-a-feature-be-checked-by-permutation-what-is-the-disadvantage-if-only-the-current-features-are-evaluated-ws-2024-25-task-11"></a>
### Q2. "How can the importance of a feature be checked by permutation? What is the disadvantage if only the current features are evaluated?" (WS 2024/25, task 11)
*DE:* „Wie kann man die Relevanz (Importance) eines Features nachprüfen durch Permutation? Was ist der Nachteil, wenn man nur die aktuellen Features bewertet?"

**Answer.** Permute (randomly shuffle) the values of **one** feature, keep the model fixed, and measure how much the performance drops — a large drop means high importance; repeat over features (and over several permutations). Disadvantage: this only **ranks the features you already have**; it cannot discover that a **new or combined** feature would be much better (interactions, missing information).

<a id="q3-explain-the-training-technique-of-cross-validation-ws-2023-24-task-12"></a>
### Q3. "Explain the training technique of cross-validation." (WS 2023/24, task 12)
*DE:* „Erklären Sie die Trainingsmethode Cross Validation."

**Answer.** Split the training set into two (or more) parts; train on one part and test on the other, then **swap the roles** (train on the second, test on the first). With $k$ parts this is $k$-fold CV. Purpose: estimate the **test error** without touching the real test set, and detect overfitting.

<a id="q4-when-an-arbitrary-point-set-is-clustered-with-k-means-what-is-the-decisive-disadvantage-that-x-means-removes-ws-2023-24-task-13"></a>
### Q4. "When an arbitrary point set is clustered with k-means, what is the decisive disadvantage that x-means removes?" (WS 2023/24, task 13)
*DE:* „… welches ist ein entscheidender Nachteil, welcher durch die x-means-Methode behoben wird?"

**Answer.** k-means requires **k to be fixed in advance** and gives no hint whether k is right; x-means **determines an "optimum" k** by splitting clusters while the criterion improves.

<a id="q5-determine-the-value-of-the-clustering-with-the-2-means-criterion-find-a-better-division-ws-2020-21-task-8-ss-2024-task-12-ws-2024-25-task-13"></a>
### Q5. "Determine the value of the clustering with the 2-means criterion; find a better division." (WS 2020/21, task 8; SS 2024, task 12; WS 2024/25, task 13)
**Answer.** $J=\sum_c\sum_{x\in C_c}\lVert x-\mu_c\rVert^2$; compute means, squared distances, sum. Then improve by moving the obviously misplaced point and recompute. Worked numbers: §6 (8.5 → 1.333; 13 → 1; mean deviation 1.697 → 0.4).

<a id="q6-what-is-the-purpose-of-the-k-means-criterion-describe-the-problem-it-is-intended-to-solve-does-this-problem-belong-to-supervised-or-unsupervised-learning-ss-2022-task-8"></a>
### Q6. "What is the purpose of the k-means criterion? Describe the problem it is intended to solve. Does this problem belong to supervised or unsupervised learning?" (SS 2022, task 8)
**Answer.** The criterion measures the **within-cluster variance**; minimising it means making each cluster as **compact** as possible, i.e. grouping similar points. It is **unsupervised** learning (no labels; structure is discovered).

<a id="q7-what-is-the-goal-of-unsupervised-learning-name-a-typical-feature-it-should-determine-and-describe-how-k-means-determines-it-ws-2018-19-task-8"></a>
### Q7. "What is the goal of unsupervised learning? Name a typical feature it should determine, and describe how k-means determines it." (WS 2018/19, task 8)
**Answer.** Goal: find **structure/categories** in data without known results. The feature is the **cluster membership** of each point. k-means determines it by alternating: assign each point to the nearest centroid, recompute the centroids as cluster means, repeat until stable.

<a id="q8-by-which-mathematical-structure-are-data-with-several-features-represented-what-is-obligatory-for-two-data-items-with-similar-features-ss-2025-task-11"></a>
### Q8. "By which mathematical structure are data with several features represented? What is obligatory for two data items with similar features?" (SS 2025, task 11)
*DE:* „Durch welche mathematische Struktur lassen sich Daten mit mehreren Features darstellen? Was ist bei dieser Darstellung für zwei beliebige Daten mit ähnlichen Features obligatorisch?"

**Answer.** As **vectors of the same dimension** (points in $\mathbb{R}^n$). Obligatory: similar features ⇒ **small distance** between the vectors — that is exactly what feature engineering has to guarantee (FE slide 4).

<a id="q9-why-is-one-hot-encoding-needed-for-categories-in-euclidean-space-feature-engineering-question"></a>
### Q9. "Why is one-hot encoding needed for categories in Euclidean space?" (feature-engineering question)
**Answer.** One numeric component implies an **order and a metric** that do not exist (Cat=0, Dog=1, Mouse=2 ⇒ Cat–Mouse is twice as far as Cat–Dog). One-hot gives all pairs the same distance $\sqrt2$ and lets every category be scaled independently. **Dummy encoding** drops one component (the "origin" category) to save a dimension, at the cost of that category having different distances.

<a id="q10-what-is-underfitting-overfitting-and-which-error-do-you-look-at-concept-question-behind-every-ml-task"></a>
### Q10. "What is underfitting / overfitting, and which error do you look at?" (concept question behind every ML task)
**Answer.** Underfitting: the function class is too small ⇒ **training error** too high. Overfitting: too large ⇒ **test error** much larger than the training error. Optimise both: small training error **and** a small gap to the test error.

---

<a id="9-traps-and-true-false-drills"></a>
## 9. Traps and true/false drills

| Statement | Verdict | Reason |
|---|---|---|
| k-means finds the global optimum | **False** | depends on initialisation; NP-hard overall |
| k-means chooses k automatically | **False** | k is fixed in step 1; x-means generalises this |
| The k-means "value" is the sum of distances | **False** | it is the sum of **squared** distances (variance) |
| Doubling all distances changes the k-means optimum | **False** | the partition is the same (monotone transform of the objective) |
| A better clustering has a larger J | **False** | smaller J = better |
| Unsupervised learning needs labelled data | **False** | that is supervised |
| Cross-validation is used to train the final model | **Half true** | it estimates generalisation; the final model is trained afterwards on all data |
| One-hot encoding of 60 000 words is practical | **False** | too many dimensions — use embeddings (FE slide 39) |
| Dummy encoding keeps all category distances equal | **False** | the omitted category loses its symmetry |
| z-scaling requires normally distributed data to be *defined* | **False** | it is always defined; the slide says it is *usual* for normal data |
| Feature importance by permutation can discover new features | **False** | it only ranks existing ones |
| Overfitting shows up as a high training error | **False** | it shows up as a large **test** error |
| Euclidean distance is always the best measure | **False** | depends on the meaning; Manhattan/cosine are often better |
| Clustering is supervised learning | **False** | no labels |

---

<a id="10-one-page-recall-sheet"></a>
## 10. One-page recall sheet

- **Supervised** = cases with results; **unsupervised** = structure without results (clustering, data mining).
- **Errors:** training error (fit) vs test error (generalisation); too small class ⇒ underfitting, too large ⇒ overfitting; goal: small training error **and** small gap.
- **k-means:** fix $k$ → assign to nearest centroid → recompute means → repeat; objective $J=\sum\sum\lVert x-\mu_c\rVert^2$; monotone decreasing, finite ⇒ terminates; **local** optimum; NP-hard; **x-means** finds k.
- **Exam recipe for a clustering task:** centroid = arithmetic mean; value = Σ squared distances (or mean distance if asked); improve by moving one point; state the criterion.
- **Feature engineering:** same-sized vectors, distances = similarity; one-hot for categories (equal distances), dummy drops one; min-max to [0,1], z-score=(x−μ)/σ; permutation importance ranks features (no new ones).
- **Cross-validation:** train on one part, test on the other, swap; k-fold.

---

<a id="sources"></a>
## Sources

- `WS25/class slides/WS2024/AAI4.4.pdf` — slides 1–38 (CBR/ML, training and test error, regression, neural networks as context, cross-validation, data mining, k-means, x-means, autoencoder)
- `WS25/class slides/WS2024/AAI4.4_Feature_Engineering.pdf` — slides 1–46 (feature analysis, distances, cleaning, one-hot/dummy, scaling, augmentation, permutation importance)
- `WS25/class slides/WS2024/AAISummary.pdf` — section 4.4 (official scope: "Data Mining: cluster detection (definition), k-means method (with easy examples)")
- `Ref/deeplearningbook/05_ml.pdf` — **[book]** for the under/overfitting framing; the same graphics are used on AAI44 slide 6
- Exams: `finalexamAAI2018WSeng` (unsupervised goal + k-means), `2020WSeng` (2-means value), `2022SSeng` (k-means criterion, paradigm), `2023WSeng` (cross-validation, x-means), `2024WSeng` (supervised/unsupervised, permutation importance, 3-cluster deviation), `KlausurAAI2023WS`, `KlausurAAI2024SS` (variance task), `KlausurAKI2024WS`, `KlausurAKI2025SS` (feature vector)
- Cross-check: the clustering tasks were recomputed and, for three of them, the **global optimum over all partitions was enumerated by brute force** (2024SS: 13 → 1; 2020WS: 8.5 → 1.333; 2024WS: mean deviation 1.697 → 0.4). The corresponding pages of `LsgKlausurAAI2024SS.pdf` that I opened contained other tasks (diagnosis), so these values are labelled "verified by enumeration", **not** "marked answer".
- Images: `attachments/AI44-slide06.png`, `attachments/AI44-slide26.png`, `attachments/AI44-slide28.png`, `attachments/FE-slide37.png`

> Task numbers follow the English papers; the German papers and the handwritten solution booklets number continuously across the whole exam.

Related: [AI Final Exam – Study Guide](exam-prep.md) · [05. Ant Algorithms and Swarm Intelligence](05-ant-algorithms-and-swarm-intelligence.md) · [07. Neural Networks and Backpropagation](07-neural-networks-and-backpropagation.md)
