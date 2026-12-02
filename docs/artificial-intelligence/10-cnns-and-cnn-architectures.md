> **Scope:** convolutional layers, kernels and feature maps, stride, padding, output sizes, receptive fields, parameter sharing, pooling, activations/batch norm, parameter counting, and the architecture line AlexNet → ZFNet → VGG → GoogLeNet → ResNet → efficient CNNs.
>
> **Sources:** `WS25/KI-WS2025-02-Exercise.pdf` (Exercise II — the only CNN question set in the vault), `WS25/part_3_ex_solutions.pdf` (Exercise I/III solutions and the test exam; Exercise II has **no** solution page), `WS25/KI-WS2025-00-Handout.pdf` (5-page part-3 summary), `Ref/deeplearningbook/09_conv.pdf` (**[book]**), `WS25/KI-WS2025-Test-Exam(-Solution).pdf`.
> **⚠ Missing source:** the CNN lecture slides themselves (sections 2 and 3 of `part_3_handouts.pdf`) are **not in this vault** — the deck jumps from 1.3 Classification straight to 5.1 Attention. Everything below therefore comes from the **exercise sheet**, the 5-page summary, and the **Deep Learning book**; book-derived content is marked **[book]**, standard practice **[general]**. Nothing is attributed to a slide that does not exist.
>
> **Exam weight:** Part 3 — True/False items (stride, max pooling, receptive field), Exercise 2 (sigmoid limits, filters↔biases, batch norm) and Exercise 3 (parameter counts).

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| Topic | Source | Exam evidence |
|---|---|---|
| Convolution, kernel, feature map | `09_conv` **[book]**, Exercise II | — |
| Stride, padding, output size | **[general]**, Exercise II | Test exam 1.3 (stride), 1.5 (receptive field) |
| Receptive field | **[general]**, Exercise II | Test exam 1.5; Exercise II 1/2 |
| Pooling | Exercise II | Test exam 1.4 (max pooling robust to noise) |
| Activations (sigmoid, ReLU), batch norm | Test exam 2.1.1–2.1.3 (marked) | ✔ |
| Parameter counting | Exercise II, test exam 3.2 | ✔ |
| Architectures (AlexNet … ShuffleNet) | 00-Handout summary, `09_conv` **[book]**, **[general]** | Exercise II 2/2 |

---

<a id="1-definitions-and-formulas"></a>
## 1. Definitions and formulas

> **Definition (convolutional layer [book]).** Instead of a full matrix multiplication, a convolutional layer applies a small **kernel** (a learned filter) at every position of the input. The output of one kernel over the whole input is one **feature map**; $C_{out}$ kernels of size $k\times k$ over an input with $C_{in}$ channels produce $C_{out}$ feature maps:
>
> $$y_{i,j,o}=\sum_{c=1}^{C_{in}}\sum_{u=0}^{k-1}\sum_{v=0}^{k-1} x_{i+u,\,j+v,\,c}\;w_{u,v,c,o}+b_o .$$

![AI10-fig-book-conv2d.png](attachments/AI10-fig-book-conv2d.png)

> **Definition (receptive field).** The region of the **input** that influences one unit of a given layer. Growing with depth: with kernel $k$ and stride $s$,
>
> $$r_{out}=r_{in}+(k-1)\,j_{in},\qquad j_{out}=j_{in}\cdot s$$
>
> where $j$ is the jump (distance between two neighbouring units in input pixels), starting with $r=1,\ j=1$.

> **Definition (stride / padding).** *Stride* $s$ = step between kernel positions (spatial down-sampling). *Padding* $p$ = extra border pixels (usually zeros). Output size (floor convention):
>
> $$\text{out}=\left\lfloor\frac{\text{in}+2p-k}{s}\right\rfloor+1 .$$
>
> **valid** = no padding; **same** = padding chosen so that out = in (for $s=1$: $p=(k-1)/2$).

> **Definition (parameter sharing).** The same kernel weights are used at **every** position — that is why a conv layer has $k\cdot k\cdot C_{in}\cdot C_{out}+C_{out}$ parameters **independent of the image size** [book: "parameter sharing"].

> **Definition (pooling).** A fixed, parameter-free operation over a small window: **max** (strongest response) or **average** (mean response); typical 2×2 window with stride 2 halves the resolution. **Parameters: 0.**

> **Definition (batch normalisation).** Standardise each channel over the mini-batch, then scale and shift with learned $\gamma,\beta$:
>
> $$\hat z=\frac{z-\mu_B}{\sqrt{\sigma_B^2+\epsilon}},\qquad y=\gamma\hat z+\beta .$$

<a id="1-1-parameter-counting-state-which-biases-you-count"></a>
### 1.1 Parameter counting (state which biases you count)

| layer | parameters |
|---|---|
| convolution | $k\cdot k\cdot C_{in}\cdot C_{out}\;+\;C_{out}$ (one bias per filter) |
| fully connected | $in\cdot out\;+\;out$ |
| pooling (max/avg) | **0** |
| batch norm (per channel) | $2\cdot C$ ($\gamma,\beta$) **[general]** |

---

<a id="2-intuition-and-analogies"></a>
## 2. Intuition and analogies

| concept | intuition | analogy |
|---|---|---|
| kernel / filter | a small pattern detector reused everywhere | a cookie cutter stamped over the whole picture |
| feature map | where in the image the pattern occurs | a heat map of "how much this looks like an eye" |
| stride | how far the stencil jumps | reading every second line |
| padding | pixels added at the rim so the stencil fits | adding a frame around a picture |
| valid vs same | crop vs keep the size | cutting the crust vs. filling it |
| parameter sharing | one detector, many positions | one key that opens every door of the same lock type |
| receptive field | how much of the input a unit "sees" | the field of view of one guard |
| max pooling | keep the strongest response | the loudest voice in the room |
| average pooling | keep the typical response | the mood of the room |
| 1×1 convolution | a per-pixel fully connected layer over channels | a **channel mixer** at every pixel |
| skip connection | identity path around the block | an **express lane** so the gradient does not have to pass every floor |
| depthwise separable conv | one filter per channel + a 1×1 mixer | each specialist looks alone, then the team meets |
| batch norm | keeps activation statistics stable | recalibrating the instruments after every batch |

---

<a id="3-worked-numerics-all-verified-by-code"></a>
## 3. Worked numerics (all verified by code)

**Conventions used everywhere below:** stride 1, zero padding, floor in the output formula, one bias per filter.

<a id="3-1-a-small-vgg-style-stack-on-a-2242243-input"></a>
### 3.1 A small VGG-style stack on a 224×224×3 input

| layer | output | parameters |
|---|---|---|
| conv3-64 | 224×224×64 | $3\cdot3\cdot3\cdot64+64=1792$ |
| conv3-64 | 224×224×64 | $3\cdot3\cdot64\cdot64+64=36928$ |
| maxpool 2×2, s=2 | 112×112×64 | 0 |
| conv3-128 | 112×112×128 | $3\cdot3\cdot64\cdot128+128=73856$ |
| conv3-128 | 112×112×128 | $3\cdot3\cdot128\cdot128+128=147584$ |
| maxpool 2×2, s=2 | 56×56×128 | 0 |

Total in this stack: **260 160** parameters — and note that the **first** conv layer is cheap only because $C_{in}=3$; the expensive layers are the ones with many channels on both sides.

<a id="3-2-receptive-field-three-33-vs-one-77"></a>
### 3.2 Receptive field: three 3×3 vs. one 7×7

| stack | receptive field | parameters per channel pair |
|---|---|---|
| 3×3 then 5×5 | $3+(5-1)=7$ | — |
| three 3×3 | $1+2+2+2=7$ | $3\cdot(9\,C^2)=27C^2$ |
| one 7×7 | 7 | $49C^2$ |

**Same receptive field, 27 vs 49 weights per channel pair** — with an extra non-linearity in between. That is exactly the VGG argument (Exercise II, part 2/2).

<a id="3-3-residual-blocks-64-256-channels"></a>
### 3.3 Residual blocks (64 / 256 channels)

| block | computation | parameters |
|---|---|---|
| **Basic** (two 3×3, 64→64) | $2\cdot(3\cdot3\cdot64\cdot64+64)$ | **73 856** |
| **Bottleneck** (1×1 256→64, 3×3 64→64, 1×1 64→256) | $256\cdot64+64\;+\;9\cdot64\cdot64+64\;+\;64\cdot256+256$ | **70 016** |
| Basic at 256 channels (for comparison) | $2\cdot(9\cdot256\cdot256+256)$ | 1 180 160 |
| **Projection shortcut** 256→256 (1×1) | $256\cdot256+256$ | 65 792 |

The bottleneck does the same 256→256 job with **≈17× fewer parameters** than a plain basic block at that width — that is why ResNet-50/101/152 use it (Exercise II, part 2/2).

<a id="3-4-the-exercise-ii-numbers"></a>
### 3.4 The Exercise-II numbers

- input 64×64×3, kernel 11, **32 filters** ⇒ **32 feature maps**; parameters $32\cdot(11\cdot11\cdot3+1)=\mathbf{11\,648}$; output size (valid) $(64-11)+1=\mathbf{54}$, with "same" padding $p=5$: **64**.
- 2×2 max pooling: **0** parameters.
- FC layer 16×16 RGB → 5 classes: $16\cdot16\cdot3\cdot5+5=\mathbf{3845}$ (Exercise I, marked).

---

<a id="4-architecture-table"></a>
## 4. Architecture table

> Only the 5-page summary in the vault names these networks; the depth/parameter columns are **[general]** textbook knowledge and are given for orientation, not as exam-quotable numbers.

![AI10-fig-summary.png](attachments/AI10-fig-summary.png)

| network | year | depth | key idea | what it fixed |
|---|---|---|---|---|
| **AlexNet** | 2012 | 8 | first deep CNN on GPU; ReLU; dropout | proved "bigger networks work better" (summary) |
| **ZFNet** | 2013 | 8 | tuned AlexNet (smaller stride/filters, visualisation) | better features, showed what the layers learn |
| **VGG** | 2014 | 16/19 | only **3×3** convs stacked | same receptive field with fewer weights + more nonlinearity; simple uniform design |
| **GoogLeNet / Inception** | 2014 | 22 | **multi-scale Inception modules**, **1×1** dimension reduction, global average pooling | accuracy at far lower cost — "one of the first to focus on efficiency" (summary) |
| **ResNet** | 2015 | 18–152 | **residual blocks with skip connections** | made **very deep** networks trainable (degradation problem) |
| **MobileNet** | 2017 | — | **depthwise separable convolutions** | tiny models for mobile devices |
| **ShuffleNet** | 2017 | — | group convolutions + **channel shuffle** | efficiency at very low compute |

**The 1×1 convolution** (Inception, ResNet bottlenecks): a per-pixel linear map across channels — it changes $C$ without touching $H,W$; used to reduce/expand channels cheaply.

**The residual idea.** Learn $F(x)=H(x)-x$ instead of $H(x)$; the block outputs $F(x)+x$. The identity path gives the gradient a short route to earlier layers, so depth no longer hurts optimisation.

---

<a id="5-exercise-ii-questions-and-derived-answers-exercise-not-exam"></a>
## 5. Exercise II — questions and derived answers ("exercise, not exam")

> `part_3_ex_solutions.pdf` contains solutions for Exercise I and III and for the test exam, but **not** for Exercise II. The answers below are derived and numerically verified; treat them as "correct by the formulas", not as "marked".

| # | question | answer |
|---|---|---|
| 1 | how many feature maps for 64×64×3, k=11, 32 filters? | **32** (one per filter) |
| 2 | T/F: two conv3 filters should *always* be stacked for high nonlinearity | **False** — stacking is for receptive field/parameter efficiency, not a rule |
| 3 | idea of zero padding | pad the border with zeros so the kernel fits and the size is preserved; border pixels get a full neighbourhood |
| 4 | receptive field of 3×3 then 5×5 | **7×7** |
| 5 | T/F: stride is a hyperparameter for spatial down-sampling | **True** |
| 6 | advantage of average over max pooling | keeps the **average/context** (background information, smoother gradients); max only keeps the strongest response |
| 7 | parameters of 2×2 max pooling | **0** |
| 8 | three advantages of batch normalisation | reduces internal covariate shift → faster/stable training; allows higher learning rates; mild regularisation |
| 9 | what did two 3×3 in VGG achieve vs AlexNet? | same 5×5 receptive field with fewer parameters **and** an extra non-linearity |
| 10 | four GoogLeNet changes vs VGG16 | Inception modules; 1×1 convolutions; global average pooling instead of FC; no large FC stack (plus auxiliary classifiers for deep supervision) |
| 11 | structure of a residual block | conv → BN → ReLU → conv → BN → **add identity** → ReLU |
| 12 | Basic vs Bottleneck | Basic = two 3×3; Bottleneck = 1×1 ↓ → 3×3 → 1×1 ↑ (used from ResNet-50 on) |
| 13 | ResNeXt development | **grouped** convolutions ("split–transform–merge"); the number of groups is the new dimension (cardinality) |

---

<a id="6-recurring-exam-questions"></a>
## 6. Recurring exam questions

> The Part-1 papers contain **no** CNN questions (checked: no stride/pooling/ResNet task in 2015–2026). The exam style is the Part-3 True/False block and Exercise 2/3, all quoted below with the **marked** answers from the test-exam solution.

<a id="q1-the-stride-value-in-cnns-indicates-how-many-layers-are-used-per-kernel-true-or-false-test-exam-1-3"></a>
### Q1. "The 'stride' value in CNNs indicates how many layers are used per kernel — true or false?" (Test exam 1.3)
*DE:* „Der Hyperparameter ‚Stride' in CNNs gibt an, wie viele Schichten pro Kernel verwendet werden."
**Answer.** **False** — stride is the step size of the kernel over the image (spatial down-sampling).

<a id="q2-max-pooling-is-robust-against-noise-in-the-image-true-or-false-test-exam-1-4"></a>
### Q2. "Max pooling is robust against noise in the image — true or false?" (Test exam 1.4)
**Answer.** **True** (marked) — the maximum ignores small perturbations as long as the strongest response stays the maximum.

<a id="q3-two-consecutive-33-conv-layers-have-the-same-receptive-field-as-a-single-55-conv-layer-true-or-false-test-exam-1-5"></a>
### Q3. "Two consecutive 3×3 conv layers have the same receptive field as a single 5×5 conv layer — true or false?" (Test exam 1.5)
**Answer.** **True** (marked) — $1+2+2=5$; with fewer parameters (18 vs 25 per channel pair).

<a id="q4-name-three-disadvantages-of-the-sigmoid-activation-test-exam-2-1-1"></a>
### Q4. "Name three disadvantages of the sigmoid activation." (Test exam 2.1.1)
**Answer (marked).** Saturated neurons "kill" the gradients; outputs are **not zero-centred**; `exp()` is compute-expensive. (Use ReLU instead: no saturation for $z>0$, cheap, faster convergence — Exercise I.)

<a id="q5-what-is-the-relationship-between-the-number-of-filters-in-a-layer-and-the-number-of-biases-test-exam-2-1-2"></a>
### Q5. "What is the relationship between the number of filters in a layer and the number of biases?" (Test exam 2.1.2)
**Answer (marked).** The number of **activation maps equals the number of bias values** — one bias per filter.

<a id="q6-describe-the-advantage-of-batch-normalisation-test-exam-2-1-3"></a>
### Q6. "Describe the advantage of batch normalisation." (Test exam 2.1.3)
**Answer (marked).** Reduces internal covariate shift → better optimisation; balances differences between batches; prevents exploding/vanishing gradients (numerically more stable); gives stable input statistics to the next layer.

<a id="q7-how-many-parameters-for-a-conv-layer-with-64-filters-55-rgb-input-test-exam-3-2"></a>
### Q7. "How many parameters for a conv layer with 64 filters, 5×5, RGB input?" (Test exam 3.2)
**Answer (marked).** $64\times3\times5\times5+64=\mathbf{4864}$.

<a id="q8-explain-the-structure-of-a-residual-block-basic-vs-bottleneck-resnext-exercise-ii"></a>
### Q8. "Explain the structure of a residual block / Basic vs Bottleneck / ResNeXt." (Exercise II)
**Answer.** See §4 and Exercise II #11–13.

---

<a id="7-traps-and-true-false-drills"></a>
## 7. Traps and true/false drills

| Statement | Verdict | Reason |
|---|---|---|
| Number of feature maps = number of filters | **True** | one map per filter |
| Conv parameters depend on the image size | **False** | $k\cdot k\cdot C_{in}\cdot C_{out}+C_{out}$ |
| A 2×2 max pooling has 4 parameters | **False** | 0 |
| Stride 2 halves the output size (with k=2, p=0) | **True** | floor formula |
| "Same" padding with k=3 keeps the size | **True** | $p=1$ |
| Receptive field of two 3×3 equals 5×5 | **True** | $1+2+2=5$ |
| Three 3×3 have a 9×9 receptive field | **False** | 7×7 |
| A 1×1 conv changes H and W | **False** | it mixes channels only |
| 1×1 convs are used to reduce channels before an expensive 3×3 | **True** | bottleneck design |
| Skip connections add parameters | **False** | identity path adds none (projection shortcuts do) |
| Batch norm has trainable parameters | **True** | $\gamma,\beta$ per channel |
| Average pooling is more robust to noise than max pooling | **Debatable** — the course marks *max* as noise-robust | max keeps the strongest response |
| AlexNet first showed that deeper nets work better | **True** | summary handout |
| GoogLeNet focused on efficiency | **True** | summary handout |

---

<a id="8-one-page-recall-sheet"></a>
## 8. One-page recall sheet

- **Conv:** kernel slides over the image; $C_{out}$ filters → $C_{out}$ feature maps; parameters $k^2C_{in}C_{out}+C_{out}$; weight sharing.
- **Sizes:** $\text{out}=\lfloor(\text{in}+2p-k)/s\rfloor+1$; valid (no pad) vs same ($p=(k-1)/2$ for $s=1$).
- **Receptive field:** $r\leftarrow r+(k-1)j$, $j\leftarrow js$; 3×3 then 5×5 ⇒ 7; 3×3,3×3,3×3 ⇒ 7.
- **Pooling:** max (strongest, noise-robust) / average (context); 0 parameters; typical 2×2, s=2.
- **Activations:** ReLU (no saturation, cheap, fast) vs sigmoid (saturates, not zero-centred, expensive).
- **Batch norm:** standardise per batch, then $\gamma,\beta$; stabilises and accelerates training.
- **Architectures:** AlexNet (bigger works) → ZFNet (tuning) → VGG (3×3 stacks) → GoogLeNet (Inception, 1×1, no FC) → ResNet (skip connections) → MobileNet/ShuffleNet (efficient).
- **Counts:** 64 filters 5×5 RGB = 4864; FC 16×16×3→5 = 3845; 2×2 max pooling = 0.

---

<a id="sources"></a>
## Sources

- `WS25/KI-WS2025-02-Exercise.pdf` — Exercise II (13 questions; **no** official solution in the vault)
- `WS25/part_3_ex_solutions.pdf` — Exercise I and III solutions, test exam; Exercise II questions only
- `WS25/KI-WS2025-00-Handout.pdf` — the 5-page part-3 summary (architecture bullet list, image used above)
- `WS25/KI-WS2025-Test-Exam.pdf` / `-Solution.pdf` — True/False items 1.3–1.5 and Exercise 2.1.1–2.1.3 (marked)
- `Ref/deeplearningbook/09_conv.pdf` — **[book]** convolution definition, Figure 9.1, sparse connectivity/parameter sharing, receptive field
- **Missing:** sections 2–3 of `part_3_handouts.pdf` (CNN + architectures) are not in the vault — stated once at the top, and no claim is attributed to them
- Arithmetic: every output size, parameter count, receptive field and residual-block count was **recomputed** (Python); the Exercise-II answers are derived, not marked
- Images: `attachments/AI10-fig-book-conv2d.png` (book Fig. 9.1), `attachments/AI10-fig-summary.png` (part-3 summary page)

> Task numbers follow the English papers; German sheets are quoted bilingually. The CNN material is examined by Prof. Säring (Part 3), not in the Part-1 papers.

Related: [AI Final Exam – Study Guide](exam-prep.md) · [09. Image Fundamentals and Processing](09-image-fundamentals-and-processing.md) · [11. Recurrent Neural Networks and LSTM](11-recurrent-neural-networks-and-lstm.md)
