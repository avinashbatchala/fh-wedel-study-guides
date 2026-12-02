> **Scope:** loss landscapes, gradient descent (batch/stochastic/mini-batch), learning rate, momentum, local minima and saddle points, overfitting/underfitting, bias–variance, L2 regularization and weight decay, dropout, early stopping, batch normalisation.
>
> **Sources:** `WS2024/AAI4.4.pdf` slides 6, 15, 17, 24–26 (dropout, errors, learning rate); `Ref/deeplearningbook/07_regularization.pdf`, `08_sgd_and_cost_structure.pdf`, `08_batch_norm.pdf`, `08_dls_2016.pdf` (**all book**); exams 2019–2025.
> **No dedicated Part-2 slide deck exists in this vault** for optimization/regularization — content comes from the Deep Learning book decks plus the dropout/error slides of `AAI4.4`. Everything of that origin is marked **[book]**; standard practice that is in *neither* source is marked **[general]**.
>
> **Exam weight:** never a whole task of its own; appears as (a) a **dropout** question (2 EC), (b) the **learning rate** inside a backprop update task, (c) "is the minimised error training or test error".

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| Topic | Source | Exams |
|---|---|---|
| Loss landscape, local minima, saddle points | `08_dls_2016`, `08_sgd_and_cost_structure` **[book]** | — |
| GD / SGD / mini-batch, learning rate, momentum | **[general]** + AAI44 slide 15 (learning-rate note) | 2021SS, 2022SS, 2023SS, 2024SS, 2024WS |
| Over/underfitting, training vs. test error | AAI44 slide 6 | 2019SS |
| Bias–variance | **[general]** | — |
| L2 / weight decay | `07_regularization` **[book]** | — |
| Dropout | AAI44 slide 25 + `07_regularization` **[book]** | 2021SS, 2023SS |
| Early stopping | `07_regularization` **[book]** | — |
| Batch normalisation | `08_batch_norm` **[book]** | — |

---

<a id="1-definitions-and-equations"></a>
## 1. Definitions and equations

> **Definition (regularization).** "Regularization is any modification we make to a learning algorithm that is intended to **reduce its generalization error but not its training error**" (`07_regularization`, quoting Goodfellow 2016).

**Intuition.** Regularization is everything that stops the model from taking the training data too literally — a penalty, a constraint, noise, or simply stopping early.

<a id="1-1-gradient-descent-variants-general"></a>
### 1.1 Gradient descent variants **[general]**

With parameters $\theta$, loss $L$, learning rate $\alpha$:

| variant | update | one step uses |
|---|---|---|
| **batch GD** | $\theta \leftarrow \theta-\alpha\,\nabla_\theta L(\theta)$ | **all** $N$ training samples |
| **SGD** | $\theta \leftarrow \theta-\alpha\,\nabla_\theta L_i(\theta)$ | **one** sample $i$ (drawn at random) |
| **mini-batch** | $\theta \leftarrow \theta-\alpha\,\frac1B\sum_{i\in B}\nabla_\theta L_i(\theta)$ | a batch of $B$ samples |

**Notation.** $\nabla_\theta L$ is the vector of partial derivatives ("Nabla operator"; a **vector** of the same shape as $\theta$ — the course asks this in SS 2023: it is a vector whose length depends on the parameter count, not a matrix in general).

**Learning rate $\alpha$.** Too small ⇒ many steps, slow; too large ⇒ overshoot, oscillation or divergence. The FH slides make the related point for backpropagation: "the error should **not** be corrected to zero (danger of overfitting); this is compensated by a learning rate factor $\ll 1$" (AAI44 slide 15).

<a id="1-2-momentum-general-two-conventions-state-yours"></a>
### 1.2 Momentum **[general]** (two conventions — state yours)

$$v \leftarrow \beta v + \nabla_\theta L,\qquad \theta \leftarrow \theta-\alpha v \qquad (\text{used in this note})$$

$$\text{alternative: } v \leftarrow \beta v + (1-\beta)\nabla_\theta L, \text{ then } \theta\leftarrow\theta-\alpha v .$$

The first is an **unnormalised** velocity (effective step $\alpha/(1-\beta)$ in the steady state); the second averages the gradient (effective step $\alpha$). Both need $0\le\beta<1$ (typically 0.9). **Never mix the two** — the numbers differ by a factor $1/(1-\beta)$.

**Intuition.** The update becomes a heavy ball rolling downhill: it keeps direction through small bumps and flat stretches, but it **overshoots** if $\alpha$ is not reduced.

<a id="1-3-local-minima-and-saddle-points-book"></a>
### 1.3 Local minima and saddle points **[book]**

The `08_dls_2016` deck shows the classic picture: several local minima, only one of them "performs nearly as well as the global one, so it is an acceptable halting point"; another "performs poorly and should be avoided". The `08_sgd_and_cost_structure` deck argues that in high dimensions **most critical points are saddle points**, that "gradient descent flees saddle points", and asks whether SGD gets stuck in local minima, on saddle points, or wastes time navigating obstacles (the answer given there: visualisations show long stretches of monotone descent, with a "wrong side of the mountain" effect for some problems).

![DLB-opt-localmin.png](attachments/DLB-opt-localmin.png)

<a id="1-4-overfitting-underfitting-biasvariance"></a>
### 1.4 Overfitting, underfitting, bias–variance

> **From the FH slides** (AAI44 slide 6): fixing the function class makes a zero training error impossible → **training error**. A **too small** class ⇒ training error too high ⇒ **underfitting**; a **too large** class ⇒ test error too high ⇒ **overfitting**. Goal: small training error **and** a small gap to the test error.

**Bias–variance decomposition [general]:**

$$\mathbb{E}\big[(y-\hat f(x))^2\big]=\underbrace{\text{bias}^2}_{\text{too simple}}+\underbrace{\text{variance}}_{\text{too sensitive}}+\underbrace{\sigma^2}_{\text{noise}} .$$

| | high bias (underfitting) | high variance (overfitting) |
|---|---|---|
| training error | high | very low |
| test error | high | much higher than training |
| model | too simple / too few features / too little training | too complex / too many parameters / too little data |
| remedies | more capacity, better features, less regularization, train longer | more data, **L2**, **dropout**, **early stopping**, data augmentation, smaller model |

<a id="1-5-l2-regularization-and-weight-decay"></a>
### 1.5 L2 regularization and weight decay

$$J(\theta)=L(\theta)+\frac{\lambda}{2}\lVert w\rVert_2^2,\qquad \nabla_w J=\nabla_w L+\lambda w .$$

**Why it is called "weight decay".** For plain SGD on the same sample:

$$w \leftarrow w-\alpha(\nabla_w L+\lambda w)=(1-\alpha\lambda)\,w-\alpha\nabla_w L .$$

The weight is multiplied by $(1-\alpha\lambda)$ before the ordinary update — it **decays** toward zero every step. This is exactly a **constrained optimisation** picture: the penalty pulls the solution towards the origin (`07_regularization`, "Weight Decay as Constrained Optimization", "Squared L2: encourages small weights, equivalent to MAP with a Gaussian prior"; L1 encourages sparsity, Laplace prior).

**Intuition.** L2 is a **tax on large weights**: every connection must earn its size by reducing the loss more than the tax. Small weights make the function smoother and less sensitive to single inputs.

<a id="1-6-dropout"></a>
### 1.6 Dropout

> **From the FH slides** (AAI44 slide 25): dropout **avoids overfitting**. Input vectors are fed several times; each time a **different set of randomly chosen connections is cut**. If avoiding a connection does not increase the training error, the connection is **omitted in the future**.

**Marked answers** (2021 SS, 2023 SS): dropout "ignores certain connections", advantage: it reduces the influence of unimportant connections / drops unimportant features, so **no overfitting**; the network type named as having the same purpose: **convolutional network** (weight sharing reduces the number of free parameters).

**Formal version [book + general]:** in training each unit is kept with probability $p$ (drop probability $1-p$), independently; at test time **all** units are used with the weights scaled by $p$ (or — "inverted dropout", the standard implementation — training divides by $p$ so that the test-time network is unchanged):

$$\mathbb{E}_{\text{train}}[\text{activation}] = p\,a \;\Rightarrow\; \text{scale by } p \text{ at test, or } \tfrac1p \text{ at train.}$$

**Why the scaling is needed:** training sees an expected activation of $p\,a$, so without rescaling the test-time activations would be $1/p$ times too large, and the decision boundary would shift. The book presents dropout as training an **ensemble of subnetworks** shared weights.

![AI44-slide25.png](attachments/AI44-slide25.png)

<a id="1-7-early-stopping-book"></a>
### 1.7 Early stopping **[book]**

"Early stopping: terminate while validation set performance is better" (`07_regularization`, learning-curve figure). Stop when the **validation** loss starts to rise while the training loss still falls.

**Intuition.** Overfitting begins exactly at the turning point of the validation curve; early stopping is the cheapest regularizer because it needs no change to the model.

<a id="1-8-batch-normalisation-book"></a>
### 1.8 Batch normalisation **[book]**

The batch-norm deck (Ioffe & Szegedy 2015) gives, for a mini-batch of pre-activations $Z=XW$:

$$\tilde Z = Z-\frac1m\sum_i Z_{i,:},\qquad \hat Z=\frac{\tilde Z}{\sqrt{\epsilon+\frac1m\sum_i \tilde Z_{i,:}^2}},\qquad H=\max\{0,\hat Z+\beta\}.$$

Purpose shown there: **faster training** ("accelerating deep network training by reducing internal covariate shift") and less sensitivity to the learning rate.

---

<a id="2-analogies-one-per-concept"></a>
## 2. Analogies (one per concept)

| concept | analogy |
|---|---|
| batch GD | surveying **every** customer before changing the shop layout |
| SGD | changing one shelf after **each** customer — fast but noisy |
| mini-batch | asking a **focus group** of 32 |
| learning rate | stride length on a foggy mountain |
| momentum | a ball rolling: carries speed through small dips and flat parts |
| local minimum / saddle | a valley that is not the deepest / a mountain pass — flat in one direction, downhill in another |
| L2 | a tax on large weights |
| L1 | a tax that shuts small weights down completely (sparsity) |
| dropout | a team where a random player is benched every round, so nobody becomes indispensable |
| early stopping | leaving the gym when your form starts to break down |
| bias–variance | a too-simple map (bias) vs. memorising the route for one specific day (variance) |

---

<a id="3-worked-example-gd-momentum-l2-in-one-run-verified"></a>
## 3. Worked example — GD, momentum, L2 in one run (verified)

**Loss:** $J(w)=(w-4)^2+\lambda w^2$ with $\lambda=0.5$ ⇒ optimum $w^\*=\dfrac{4}{1+\lambda}=2.667$.
**Gradient:** $\nabla J = 2(w-4)+2\lambda w$ (penalty written **without** the $\tfrac12$, hence the factor 2 — the convention must match the formula). Start $w_0=0$.

**(a) Plain GD, $\alpha=0.05$:**

| step | $\nabla J$ | $w$ |
|---|---|---|
| 1 | −8.00 | 0.400 |
| 2 | −6.80 | 0.740 |
| 3 | −5.78 | **1.029** |

**(b) Momentum, $\alpha=0.05$, $\beta=0.9$** ($v\leftarrow\beta v+\nabla J$; $w\leftarrow w-\alpha v$):

| step | $\nabla J$ | $v$ | $w$ |
|---|---|---|---|
| 1 | −8.00 | −8.00 | 0.400 |
| 2 | −6.80 | −14.00 | 1.100 |
| 3 | −4.70 | −17.30 | **1.965** |

Momentum reaches 1.965 where plain GD is at 1.029 — **almost double the progress with the same $\alpha$** (and the same number of gradient evaluations).

**(c) Effect of L2, $\alpha=0.2$, three steps:**

| | $w$ after 3 steps |
|---|---|
| $\lambda=0$ | 3.136 |
| $\lambda=0.5$ | 2.496 |

L2 slows the approach to the unregularized target and pulls the solution towards the smaller optimum 2.667 — the "weight decay" is visible in the numbers.

*All values verified by recomputation (Python).*

**Exam relevance:** the same three lines — gradient, $w\leftarrow w-\alpha\nabla$, state $\alpha$ (and $\lambda$ if present) — are exactly what the backpropagation tasks of chapter 07 ask for. If a task says "with learning rate 0.01 and MSE", write the factor of the square explicitly (see ch. 07 Q2: the marked page and the correct gradient step disagree).

---

<a id="4-diagnosis-tables"></a>
## 4. Diagnosis tables

<a id="4-1-symptom-cause-remedy"></a>
### 4.1 Symptom → cause → remedy

| symptom | cause | remedy | chapter |
|---|---|---|---|
| training error high, test error also high | underfitting / high bias | bigger model, better features, train longer, **less** regularization | 06, 08 |
| training error tiny, test error large | overfitting / high variance | more data, augmentation, **L2**, **dropout**, **early stopping**, smaller model | 08 |
| training loss decreases, validation loss rises | overfitting has started | **early stopping**, restore best checkpoint | 08 |
| both losses plateau early, gradients tiny | vanishing gradient / bad activation / $\alpha$ too small | ReLU-family, batch norm, larger $\alpha$, better init | 07, 08 |
| loss explodes / NaN | $\alpha$ too large, exploding gradients | smaller $\alpha$, gradient clipping | 07, 08 |
| loss oscillates around a value | $\alpha$ too large for the curvature | lower $\alpha$, momentum, schedule | 08 |
| model sensitive to single inputs, weights huge | no regularization | **L2 / weight decay** | 08 |
| training very slow per epoch | batch too large / no BN | batch norm, smaller batch, better optimizer | 08 **[book]** |

<a id="4-2-which-regularizer-for-which-problem"></a>
### 4.2 Which regularizer for which problem

| regularizer | mechanism | cost | in the course? |
|---|---|---|---|
| **L2 / weight decay** | penalty $\lambda\lVert w\rVert^2$ shrinks weights | one hyper-parameter $\lambda$ | **[book]** |
| **dropout** | random units/connections removed during training | stochastic training; scaling at test | **slides** (AAI44 25) |
| **early stopping** | stop at the validation minimum | needs a validation set | **[book]** |
| **data augmentation** | more effective data | domain knowledge | **[book]** (07 deck) |
| **batch norm** | normalises activations per batch | extra parameters, batch dependence | **[book]** |

---

<a id="5-recurring-exam-questions-with-model-answers"></a>
## 5. Recurring exam questions with model answers

> German originals quoted and translated. No exam task in 2015–2026 is devoted to this chapter alone; the questions below are the ones that occur.

<a id="q1-what-is-a-dropout-in-a-neural-network-what-is-it-good-for-name-a-type-of-network-that-pursues-the-same-purpose-ss-2021-task-8c-ss-2023-task-11"></a>
### Q1. "What is a dropout in a neural network? What is it good for? Name a type of network that pursues the same purpose." (SS 2021, task 8c; SS 2023, task 11)
*DE:* „Was ist ein Dropout in einem neuronalen Netz? Welchen Vorteil hat es? Benennen Sie einen bestimmten Typ von neuronalen Netzen, der denselben Vorteil hat."

**Answer (marked).** During training, **randomly chosen connections are not considered** (the input is fed several times, each time a different set is cut). Purpose: **avoid overfitting** — unimportant connections/features lose influence; a connection whose removal does not increase the training error is dropped permanently. Network type with the same purpose: **convolutional network** (weight sharing ⇒ fewer free parameters). *(Marked pages: "Bestimmte Verbindungen werden nicht berücksichtigt … kein Overfitting … Convolutional Netze haben dasselbe Ziel".)*

<a id="q2-why-must-dropout-be-scaled-at-test-time-standard-follow-up-general"></a>
### Q2. "Why must dropout be scaled at test time?" (standard follow-up **[general]**)
**Answer.** In training a unit survives only with probability $p$, so its expected output is $p\,a$. At test time all units are active; without compensation the activations are on average $1/p$ too large and the learned thresholds are wrong. Two equivalent fixes: multiply weights by $p$ at test time, or divide by $p$ during training ("inverted dropout", the usual implementation).

<a id="q3-why-is-l2-regularization-called-weight-decay-book"></a>
### Q3. "Why is L2 regularization called weight decay?" **[book]**
**Answer.** With plain SGD the update becomes $w\leftarrow(1-\alpha\lambda)w-\alpha\nabla_wL$: every step multiplies all weights by $1-\alpha\lambda<1$ before the gradient step — the weights **decay** towards zero. Equivalently, the penalty solves a constrained optimisation problem (small-norm ball), and corresponds to a Gaussian prior (MAP).

<a id="q4-is-the-error-minimised-by-backpropagation-a-training-error-or-a-test-error-ss-2019-task-8b"></a>
### Q4. "Is the error minimised by backpropagation a training error or a test error?" (SS 2019, task 8b)
**Answer.** A **training error** — it is computed on the training samples whose targets are known; the test error is only estimated afterwards (cross-validation, validation set). This is exactly why a zero training error is not the goal: it would mean overfitting (AAI44 slide 15).

<a id="q5-update-the-weight-with-learning-rate-0-1-0-01-ss-2021-ss-2022-ss-2023-ss-2024-ws-2024-25-inside-backprop-tasks"></a>
### Q5. "Update the weight with learning rate 0.1 / 0.01." (SS 2021, SS 2022, SS 2023, SS 2024, WS 2024/25 — inside backprop tasks)
**Answer.** $w\leftarrow w-\alpha\,\partial L/\partial w$ with the $\alpha$ **given in the task**; state the loss convention ($\tfrac12\sum$, $\frac1m\sum$, $\frac13\sum$) because it scales the gradient. If the task also gives $\lambda$, add $\lambda w$ to the gradient (L2). Worked numbers: §3.

<a id="q6-what-does-the-nabla-operator-stand-for-vector-or-matrix-ss-2023-task-10a"></a>
### Q6. "What does the Nabla operator stand for? Vector or matrix?" (SS 2023, task 10a)
**Answer.** $\nabla_\theta$ collects the **partial derivatives** with respect to all parameters; the result is a **vector of the same dimension as the parameter vector** (not a matrix; whether it "depends on the network" only in the sense that its length equals the number of parameters).

<a id="q7-why-do-neural-networks-need-nonlinear-functions-when-derivatives-are-considered-give-3-justifications-ss-2023-task-10b"></a>
### Q7. "Why do neural networks need nonlinear functions when derivatives are considered? Give 3 justifications." (SS 2023, task 10b)
**Answer.** (1) With linear activations the composition is linear — depth adds no expressiveness; (2) the derivative of the activation is a factor in every $\delta$, so without nonlinearity all layers get the same constant factor; (3) only nonlinear activations allow non-linearly separable functions (XOR) and meaningful gradient flow (bounded derivatives).

<a id="q8-what-is-the-advantage-of-a-non-zero-training-error-ss-2024"></a>
### Q8. "What is the advantage of a non-zero training error?" (SS 2024)
**Answer.** A zero training error means the model has memorised the data → overfitting; keeping a small residual (learning rate $\ll1$, regularization) improves generalisation.

<a id="q9-are-local-minima-or-saddle-points-the-problem-in-deep-networks-book"></a>
### Q9. "Are local minima or saddle points the problem in deep networks?" **[book]**
**Answer.** In high dimensions most critical points are **saddle points**; gradient descent escapes them (negative curvature in some directions), and the practical obstacles are plateaus and "wrong side of the mountain" effects, not deep local minima with high loss.

---

<a id="6-traps-and-true-false-drills"></a>
## 6. Traps and true/false drills

| Statement | Verdict | Reason |
|---|---|---|
| Regularization reduces the training error | **False** | the definition says it reduces the **generalization** error, not the training error |
| L2 and weight decay are the same for plain SGD | **True** | $w\leftarrow(1-\alpha\lambda)w-\alpha\nabla L$ |
| L1 shrinks all weights smoothly to zero | **False** | L1 drives many weights exactly to zero (sparsity) |
| Dropout is applied at test time | **False** | test uses all units (with rescaling) |
| Dropout without rescaling keeps the expected activation | **False** | expected train activation is $p\,a$ |
| Early stopping needs a validation set | **True** | otherwise you cannot see the turning point |
| A larger learning rate always converges faster | **False** | may overshoot/diverge |
| Momentum with the unnormalised convention and the same $\alpha$ takes bigger steps | **True** | effective step $\alpha/(1-\beta)$ |
| SGD uses the full gradient | **False** | that is batch GD |
| Saddle points are rarer than local minima in high dimensions | **False** | the opposite |
| Batch norm changes the loss function | **False** | it changes the parameterisation/conditioning |
| Zero training error is always the goal | **False** | overfitting signal |
| L2 with $\lambda\to\infty$ drives all weights to 0 | **True** | the penalty dominates |

---

<a id="7-one-page-recall-sheet"></a>
## 7. One-page recall sheet

- **Regularization** = anything that lowers generalization error without lowering training error.
- **GD/SGD/mini-batch:** full gradient / one sample / batch of $B$; $\theta\leftarrow\theta-\alpha\nabla L$.
- **Momentum:** $v\leftarrow\beta v+\nabla L$, $\theta\leftarrow\theta-\alpha v$ (or the $(1-\beta)$ variant — state it).
- **Landscape:** many saddle points, plateaus; local minima often acceptable **[book]**.
- **Overfitting:** training ↓, validation ↑ ⇒ early stopping, L2, dropout, more data.
- **L2:** $J+\frac{\lambda}{2}\lVert w\rVert^2$; gradient $+\lambda w$; plain SGD ⇒ weight decay $(1-\alpha\lambda)$.
- **Dropout:** random connections cut in training, all active at test; scale by $p$ (test) or $1/p$ (train); same purpose: CNN.
- **Early stopping:** stop at the validation minimum.
- **Batch norm:** standardise per batch, then scale/shift; faster training **[book]**.

---

<a id="sources"></a>
## Sources

- `WS25/class slides/WS2024/AAI4.4.pdf` — slides 6 (training/test error, under/overfitting), 15 (learning rate $\ll1$, do not correct to zero), 17 (vanishing/exploding gradients), 24 (bias nodes), 25 (dropout), 26 (cross-validation)
- `Ref/deeplearningbook/07_regularization.pdf` — **[book]** definition of regularization, L1/L2 as priors, weight decay as constrained optimization, dataset augmentation, multi-task, early stopping, sparse representations, bagging, dropout as ensemble, adversarial examples
- `Ref/deeplearningbook/08_dls_2016.pdf` — **[book]** optimization tutorial: approximate minimization, local minima figure (image used above)
- `Ref/deeplearningbook/08_sgd_and_cost_structure.pdf` — **[book]** saddle points, visualisations, "gradient descent flees saddle points"
- `Ref/deeplearningbook/08_batch_norm.pdf` — **[book]** batch-norm formulas and speed-up figure
- Exams: `finalexamAAI2019SSeng` (training vs. test error), `2021SSeng` (dropout), `2022SSeng` (learning rate in update), `2023SSeng` (nabla, nonlinearity, dropout), `KlausurAAI2024SS`, `KlausurAKI2024WS` (learning rate in update tasks)
- Cross-check: dropout questions read in `LsgKlausurAKI2021SS.pdf` and `LsgKlausurAKI2023SS.pdf` ("certain connections are not considered … no overfitting … convolutional networks have the same goal")
- Numeric checks: the GD/momentum/L2 table was **recomputed** (Python; optimum $4/(1+\lambda)=2.667$, momentum 1.965 vs. GD 1.029 after three steps)
- Images: `attachments/AI44-slide25.png`, `attachments/DLB-opt-localmin.png`

> Task numbers follow the English papers; the German papers and the handwritten solution booklets number continuously across the whole exam.

Related: [AI Final Exam – Study Guide](exam-prep.md) · [07. Neural Networks and Backpropagation](07-neural-networks-and-backpropagation.md) · [09. Image Fundamentals and Processing](09-image-fundamentals-and-processing.md)
