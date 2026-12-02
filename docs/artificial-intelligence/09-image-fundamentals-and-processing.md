> **Scope:** image representation (pixel/voxel, RGB, coordinate systems, spacing), pre-processing, spatial filtering and convolution (box, Gaussian, Sobel, Laplacian, LoG), border and intensity-range problems, and image classification (nearest neighbour, k-NN, linear classifier, features).
>
> **Sources:** `WS25/part_3_handouts.pdf` §1 (Prof. Säring, printed pages 6–34; PDF pages 31–68), `WS25/part_3_ex_solutions.pdf`, `WS25/KI-WS2025-01-Exercise.pdf` + `-Solution.pdf`, `WS25/KI-WS2025-Test-Exam.pdf` + `-Solution.pdf`, `Ref/deeplearningbook/09_conv.pdf` (first pages, **[book]**).
>
> **Exam weight:** Part 3 (30 min) — Exercise 1 has ~10 True/False items, Exercise 2 has 2–3 in-depth questions, Exercise 3 is a **sketch/calculation** (typical: a box-filter computation or a parameter count). Everything here is Säring's material; the old Part-1 papers do **not** contain it.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| Topic | Handout | Test-exam / exercise |
|---|---|---|
| Image definition, pixel/voxel, RGB, coordinates, spacing | 1.1 (pp. 8–13) | True/False 1.1 |
| Pre-processing, point processes | 1.1 (pp. 11–12) | — |
| Filtering, convolution, border, intensity range | 1.2 (pp. 15–17) | Exercise 3.1 |
| Gaussian, Sobel, Laplacian, LoG | 1.2 (pp. 18–22) | Exercise I |
| Classification: NN, k-NN, linear classifier, features | 1.3 (pp. 26–34) | True/False 1.2 |
| Parameter counting (FC layer) | 1.3 / CNN part | Exercise I, test exam 3.2 |

---

<a id="1-definitions-handout-wording-1-11-3"></a>
## 1. Definitions (handout wording, §1.1–1.3)

> **Definition (image).** An image is defined by a **regular grid** plus a **coordinate system**. A **pixel** (2D) is a *picture element*, a **voxel** (3D) a *volume element*. Each pixel has a value: a **scalar** for black-and-white, a **3D vector** for an RGB image (§1.1, slide 9).

> **Definition (metadata of an image).** `Size`, `Origin`, **`Spacing`**, `Direction`. Spacing is **isotropic** when it is *equal in all directions*, otherwise **anisotropic** (typical for clinical 3D data, e.g. SimpleITK) (§1.1, slide 10).

**Why spacing matters for measurement.** If the spacing is known from the header, the physical extent of a pixel/voxel is known — that is why objects can be measured in medical images (Exercise I).

> **Definition (filter / kernel).** A filter operation changes a pixel's value depending on a **filter kernel** and the intensities in a local neighbourhood; the neighbourhood size is the kernel size (3×3, 5×5, …) (§1.2, slide 15).

> **Definition (convolution, discrete 2D).** For image $I$ and kernel $H$ of size $(2a{+}1)\times(2b{+}1)$:
>
> $$I'(u,v)=\sum_{x=-a}^{a}\sum_{y=-b}^{b} I(u+x,\,v+y)\,H(x,y).$$
>
> Handout wording: "**weighted sum of input pixel values within a small neighbourhood**" (slide 17), executed as: overlay the kernel centred on the pixel, multiply, sum, **normalise if necessary**, write into a new image $I'$ (slide 16).

> **Definition (border problem).** "Centering the kernel on the first pixel, no values outside the image exist" (slide 16) — the neighbourhood is incomplete at the border.

> **Definition (intensity-range problem).** The computed value may lie outside the range of the image type (e.g. int8: −128…127), so it must be clipped/scaled (slide 16).

> **Definition (linear classifier).** $f(x,W)=Wx+b$: the image (as a vector) is multiplied by a weight matrix and a bias vector is added; the result is one score per class (§1.3, slide 29).

> **Definition (hyperparameters).** "Choices about our learning algorithm that we **don't learn** from the training data" — for k-NN: $k$ and the distance metric; they must be fixed **before** learning and are problem-dependent (§1.3, slide 28).

**Note on flip:** the handout writes the sum as a *weighted sum with the kernel centred*, i.e. it computes the **correlation** (no 180° rotation). The book (`09_conv`, **[book]**) defines the true convolution with a flipped kernel. **State which one you compute** — for symmetric kernels (box, Gaussian, Laplacian) it makes no difference; for Sobel it flips the sign.

---

<a id="2-intuition-and-analogies"></a>
## 2. Intuition and analogies

| concept | intuition | analogy |
|---|---|---|
| pixel / voxel | sample of a continuous scene on a grid | tiles of a mosaic / bricks of a 3-D block |
| isotropic vs. anisotropic spacing | equal vs. unequal physical size of a voxel in x, y, z | a grid of **square** tiles vs. a grid of **stretched bricks** |
| coordinate systems | the same image described in world, camera and image coordinates | GPS, the camera's own frame, and the photo's pixel grid |
| filter | a small stencil that asks "how much does this neighbourhood look like me?" | a cookie cutter pressed on every position |
| convolution | slide the stencil, multiply, add | summing a shopping list weighted by how much you care about each item |
| smoothing | average out the noise | squinting at a noisy picture |
| edge filter | react where intensity changes | a metal detector that beeps at boundaries |
| high response | the local pattern **matches** the kernel | the stencil fits the shape exactly |
| border problem | at the rim the stencil hangs over the edge | painting a wall and running out of wall at the corner |
| intensity range | the result can leave the representable interval | a speedometer that cannot show 270 km/h |
| k-NN | majority vote of the k nearest labelled points | asking the k nearest neighbours how they voted |
| linear classifier | one weighted sum per class | a scoring sheet where every pixel contributes points |

---

<a id="3-filter-catalogue"></a>
## 3. Filter catalogue

| filter | kernel (3×3) | effect | when used | high response means |
|---|---|---|---|---|
| **box / mean** | $\frac19\begin{bmatrix}1&1&1\\1&1&1\\1&1&1\end{bmatrix}$ | averaging, smoothing | noise reduction, quick blur | the neighbourhood is homogeneous and bright |
| **Gaussian** | $G_\sigma(x,y)=e^{-\frac{x^2+y^2}{2\sigma^2}}$, normalised | weighted smoothing, centre dominates | pre-smoothing before edge detection | a bright blob of the kernel's size |
| **Sobel** (x) | $\begin{bmatrix}-1&0&1\\-2&0&2\\-1&0&1\end{bmatrix}$ (y: transpose) | first derivative in one direction | edge detection, gradient magnitude $\sqrt{G_x^2+G_y^2}$ | a **vertical** edge (x-Sobel), sign gives the direction |
| **Laplacian** | $\begin{bmatrix}0&1&0\\1&-4&1\\0&1&0\end{bmatrix}$ | second derivative, isotropic | edge/spot detection, sharpening | a local intensity extremum / edge |
| **LoG / Marr–Hildreth** | Gaussian ∗ Laplacian ($5\times5$, see §4.3) | smooth **then** differentiate | edge detection robust to noise | an edge at the scale $\sigma$ |
| **line detectors** | 4 oriented kernels | respond to lines | find thin structures | a line in the kernel's orientation |
| **edge detector from lines** | sum of all line detectors | orientation-independent edges | simple edge maps | any oriented line/edge |

**Why smooth before differentiating.** Differentiation amplifies noise; a derivative of a smoothed image (LoG) reacts to real edges instead of pixel noise (slide 19 "smoothing before sobel", slide 22).

---

<a id="4-fully-worked-arithmetic-all-verified-by-recomputation"></a>
## 4. Fully worked arithmetic (all verified by recomputation)

<a id="4-1-manual-33-convolution-on-a-55-image"></a>
### 4.1 Manual 3×3 convolution on a 5×5 image

$$I=\begin{bmatrix}2&2&2&2&2\\2&8&8&8&2\\2&8&8&8&2\\2&8&8&8&2\\2&2&2&2&2\end{bmatrix},
\qquad H=\tfrac19\begin{bmatrix}1&1&1\\1&1&1\\1&1&1\end{bmatrix}$$

**Valid convolution** (no padding, output 3×3). For each output pixel the 9 values of the window are summed and divided by 9:

![AI9-fig41.png](attachments/AI9-fig41.png)

| output | window values | sum | result |
|---|---|---|---|
| (0,0) | 2,2,2 / 2,8,8 / 2,8,8 | 42 | **4.667** |
| (0,1) | 2,2,2 / 8,8,8 / 8,8,8 | 54 | **6.000** |
| (0,2) | 2,2,2 / 8,8,8 / 8,8,8 | 54 | **6.000** |
| (1,0) | 2,8,8 / 2,8,8 / 2,8,8 | 54 | **6.000** |
| (1,1) | 8×9 | 72 | **8.000** |
| (1,2) | 8,8,2 / 8,8,2 / 8,8,2 | 54 | **6.000** |
| (2,0) | 2,8,8 / 2,8,8 / 2,2,2 | 54 | **6.000** |
| (2,1) | 8,8,8 / 8,8,8 / 2,2,2 | 54 | **6.000** |
| (2,2) | 8,8,2 / 8,8,2 / 2,2,2 | 42 | **4.667** |

$$I'=\begin{bmatrix}4.667&6&4.667\\6&8&6\\4.667&6&4.667\end{bmatrix}$$

**What it shows:** the sharp 2→8 transition is smeared into a ramp; the centre stays 8 because its whole neighbourhood is 8.

**Same-size ("same") convolution — the border problem.** With **zero padding**, the top-left pixel gets the window $\begin{bmatrix}0&0&0\\0&2&2\\0&2&8\end{bmatrix}$ = sum 12 → **12/9 = 1.556** (too dark). With **replicate padding** (border value repeated) it is $\begin{bmatrix}2&2&2\\2&2&2\\2&2&8\end{bmatrix}$ = 24 → **2.667**. The valid version avoids the problem by cropping.

**Intensity-range problem.** Adding a constant to an image can overflow the type: for `int8`, $250+20=270$ wraps to **14** — the classic "bright becomes dark" artefact.

<a id="4-2-sobel-response-on-the-same-image"></a>
### 4.2 Sobel response on the same image

$$G_x=\begin{bmatrix}-1&0&1\\-2&0&2\\-1&0&1\end{bmatrix}\;\Rightarrow\;
G_x*I=\begin{bmatrix}18&0&-18\\24&0&-24\\18&0&-18\end{bmatrix}$$

Window (1,0) explicitly: $(-1)(2)+1(8)+(-2)(2)+2(8)+(-1)(2)+1(8)=6+12+6=24$. The **middle column is 0** (no horizontal change inside the bright block); the strong ±24 marks the vertical edges, and the sign gives the direction.

![AI9-fig44.png](attachments/AI9-fig44.png)

<a id="4-3-gaussian-kernel-and-log-construction"></a>
### 4.3 Gaussian kernel and LoG construction

**Gaussian, $\sigma=1$, 3×3** — values $e^{-(x^2+y^2)/2}$:

$$G=\begin{bmatrix}0.3679&0.6065&0.3679\\0.6065&1.0000&0.6065\\0.3679&0.6065&0.3679\end{bmatrix},\qquad \sum G=4.8976$$

The handout rounds to 0.37 / 0.61 / 1.00. **Normalising** gives the usable kernel

$$G/4.8976=\begin{bmatrix}0.0751&0.1238&0.0751\\0.1238&0.2042&0.1238\\0.0751&0.1238&0.0751\end{bmatrix}.$$

**The handout's integer 5×5 approximation** (slide 18, right): $\begin{bmatrix}0&1&2&1&0\\1&3&5&3&1\\2&5&9&5&2\\1&3&5&3&1\\0&1&2&1&0\end{bmatrix}$ — sum **57**, so divide by 57.

**LoG = Gaussian ∗ Laplacian.** With

$$H_G=\tfrac1{16}\begin{bmatrix}1&2&1\\2&4&2\\1&2&1\end{bmatrix},\qquad H_L=\begin{bmatrix}0&1&0\\1&-4&1\\0&1&0\end{bmatrix},$$

the full convolution is

$$H_G*H_L=\tfrac1{16}\begin{bmatrix}0&1&2&1&0\\1&0&-2&0&1\\2&-2&-8&-2&2\\1&0&-2&0&1\\0&1&2&1&0\end{bmatrix}$$

(exactly the matrix printed on slide 21 — verified term by term; the outer ring is the Gaussian, the negative cross is the second derivative, and the total sum is 0 because a derivative kernel must not change the mean).

![AI9-fig43.png](attachments/AI9-fig43.png)

![AI9-fig46.png](attachments/AI9-fig46.png)

---

<a id="5-exercise-i-questions-and-marked-answers-exercise-not-exam"></a>
## 5. Exercise I — questions and marked answers ("exercise, not exam")

Source: `KI-WS2025-01-Exercise.pdf` / `-Solution.pdf`. These are the exact style of Part-3 Exercise-1 and Exercise-2 questions.

| question | marked answer |
|---|---|
| T/F: in medical image processing, image data can have different dimensions | **True** (2D, 3D, 4D) |
| How is a pixel stored in an RGB image? | 3 channels ⇒ size $H\times W\times C$ |
| What does *isotropic* mean? | voxel spacing is **equal** in x, y, z |
| T/F: image data has exactly one coordinate system | **False** — world, camera and image coordinates |
| Why can objects be measured in medical images? | spacing is in the header, so the physical extent of a pixel/voxel is known |
| Describe filtering with a **1×1** kernel | sliding window; H and W unchanged; can reduce dimensionality in z |
| Two problems of filtering? | **border**, **intensity range** |
| T/F: Gaussian is an edge detector | **False** — smoothing filter |
| Idea of LoG? | combination of a smoothing filter (Gaussian) and an edge filter (Laplace) |
| When does a filter give a high response? | where the kernel's structure **matches** the image structure |
| One disadvantage of k-NN with $k=1$ | decision boundaries are noisy (outliers) |
| Function of a linear classifier? | $f(x,W)=Wx+b$; $W$ weights, $b$ bias, $x$ image vector |
| T/F: HoG is based on codebooks | **False** — codebooks belong to **Bag of Words** |
| Parameters of a fully connected layer, input 16×16 RGB, 5 classes | $W=16\cdot16\cdot3\cdot5=3840$, $b=5$ ⇒ **3845** |
| T/F: activation functions add nonlinearity | **True** |
| Three advantages of ReLU | no saturation in $z>0$; very cheap; converges much faster than sigmoid/tanh |

**Test-exam Exercise 3 (same style, marked):**
- **Box filter at three marked points:** the solution computes the **sum** of the nine neighbours and gets **20, 38 and 37**. *Trap:* a "Mittelwertfilter" (= mean filter) divides by 9, so the corresponding means would be 2.22, 4.22 and 4.11 — **read the wording**: if the task says "mean", divide; if the marked sheet only sums, show the sum and note the convention.
- **Conv layer, 64 filters, 5×5, RGB:** $64\times3\times5\times5+64=\mathbf{4864}$ (one bias per filter).

---

<a id="6-recurring-exam-questions"></a>
## 6. "Recurring exam questions"

> The Part-3 material appears only in Säring's exercises and test exam; the old Part-1 papers contain none of it. German originals are quoted from the bilingual sheets.

<a id="q1-different-coordinate-systems-can-exist-for-a-single-image-true-or-false-test-exam-1-1"></a>
### Q1. "Different coordinate systems can exist for a single image — true or false?" (Test exam 1.1)
*DE:* „Ein Bild kann unterschiedliche Koordinatensysteme besitzen."
**Answer.** **True** — world, camera and image coordinates (§1.1); the metadata also carries origin, spacing and direction.

<a id="q2-using-k-nn-instead-of-nearest-neighbour-can-lead-to-smoother-decision-boundaries-true-or-false-test-exam-1-2"></a>
### Q2. "Using k-NN instead of nearest neighbour can lead to smoother decision boundaries — true or false?" (Test exam 1.2)
**Answer.** **True** — the majority vote of $k$ points removes single-point "holes" and reduces the effect of outliers (slide 27).

<a id="q3-calculate-the-result-of-a-33-mean-filter-for-the-marked-points-test-exam-3-1"></a>
### Q3. "Calculate the result of a 3×3 mean filter for the marked points." (Test exam 3.1)
**Answer.** Sum the nine values of the window around the point and **divide by 9** (state the border convention; interior points need none). Worked examples: §4.1.

<a id="q4-how-many-parameters-must-be-trained-for-a-conv-layer-with-64-filters-of-size-55-on-an-rgb-image-test-exam-3-2"></a>
### Q4. "How many parameters must be trained for a conv layer with 64 filters of size 5×5 on an RGB image?" (Test exam 3.2)
**Answer.** $64\cdot(3\cdot5\cdot5)+64=\mathbf{4864}$ — the factor 3 for the channels, one bias per filter. **Not exam material yet but worth knowing:** a fully connected layer with 16×16 RGB input and 5 classes has 3845 parameters (Exercise I).

<a id="q5-name-three-disadvantages-of-the-sigmoid-activation-test-exam-2-1-1"></a>
### Q5. "Name three disadvantages of the sigmoid activation." (Test exam 2.1.1)
**Answer (marked).** Saturated neurons "kill" the gradients; outputs are **not zero-centred**; `exp()` is a bit compute-expensive. (Full treatment: chapter 10.)

<a id="q6-what-is-the-relationship-between-the-number-of-filters-of-a-layer-and-the-number-of-bias-values-test-exam-2-1-2"></a>
### Q6. "What is the relationship between the number of filters of a layer and the number of bias values?" (Test exam 2.1.2)
**Answer (marked).** The number of **activation maps equals the number of bias values** — one bias per filter.

<a id="q7-describe-the-advantage-of-batch-normalisation-test-exam-2-1-3"></a>
### Q7. "Describe the advantage of batch normalisation." (Test exam 2.1.3)
**Answer (marked).** Reduces internal covariate shift → better optimisation; balances differences between batches; prevents exploding/vanishing gradients, numerically more stable; provides stable input statistics for the next layer.

<a id="q8-when-does-a-filter-give-a-high-response-is-the-gaussian-an-edge-detector-exercise-i"></a>
### Q8. "When does a filter give a high response? Is the Gaussian an edge detector?" (Exercise I)
**Answer.** A high value appears where the **kernel's structure matches** the image structure. The Gaussian is a **smoothing** filter, not an edge detector; edge detection needs a derivative kernel (Sobel, Laplace) or a combination (LoG).

<a id="q9-explain-the-log-filter-exercise-i"></a>
### Q9. "Explain the LoG filter." (Exercise I)
**Answer.** LoG = **Gaussian ∗ Laplacian**: first smooth (suppress noise), then take the second derivative; the 5×5 kernel in §4.3 is the explicit result. It is also called Marr–Hildreth or "Mexican hat".

<a id="q10-what-are-the-two-problems-of-the-filtering-process-exercise-i"></a>
### Q10. "What are the two problems of the filtering process?" (Exercise I)
**Answer.** **Border** (kernel hangs over the edge) and **intensity range** (result leaves the type's range).

---

<a id="7-traps-and-true-false-drills"></a>
## 7. Traps and true/false drills

| Statement | Verdict | Reason |
|---|---|---|
| A mean filter with a 3×3 kernel divides by 3 | **False** | divides by 9 (one per coefficient) |
| A Gaussian filter detects edges | **False** | smoothing; LoG/Sobel/Laplace do |
| The kernel sum of an edge detector is 0 | **True** (Sobel, Laplace, LoG) | a derivative must vanish on constant regions |
| A box filter preserves a constant image | **True** | if normalised |
| The result of a convolution can leave the image's intensity range | **True** | clip/scale, e.g. int8 wrap 250+20 → 14 |
| "Valid" convolution produces the same size as the input | **False** | "same" does (with padding) |
| Zero padding at the border darkens the result | **True** | outside values count as 0 |
| Correlation and convolution always give the same result | **False** | only for symmetric kernels; Sobel flips sign |
| Anisotropic spacing means the voxels are cubes | **False** | cubes = isotropic |
| A 1×1 filter cannot change an image | **False** | it scales channels (and can reduce z) |
| k-NN with $k=1$ is robust to outliers | **False** | noisy boundaries |
| Hyperparameters are learned from the training data | **False** | they are fixed before learning (slide 28) |
| The number of biases of a conv layer equals the number of filters | **True** | one per filter |
| HoG uses codebooks | **False** | that is Bag of Words |

---

<a id="8-one-page-recall-sheet"></a>
## 8. One-page recall sheet

- **Image:** regular grid + coordinate system; pixel (2D) / voxel (3D); RGB = 3 channels; metadata: size, origin, **spacing** (isotropic/anisotropic), direction.
- **Pre-processing:** orientation, intensity, noise → realign, normalise, filter; point processes: offset, gain, gamma, histogram equalisation.
- **Filtering:** $I'(u,v)=\sum\sum I(u{+}x,v{+}y)H(x,y)$; weighted sum in a neighbourhood; **border** and **intensity range** are the two problems.
- **Kernels:** box 1/9; Gaussian $e^{-(x^2+y^2)/2\sigma^2}$ normalised (3×3 σ=1: 0.37/0.61/1.00, sum 4.90; 5×5 integer /57); Sobel ±1/±2; Laplace 0/1/−4; **LoG = G ∗ L** (5×5 /16).
- **Response:** high where the kernel matches the local structure; edge kernels sum to 0.
- **Classification:** NN → noisy boundaries; k-NN (majority) → smoother; $L_1$/$L_2$ metrics are hyperparameters; linear classifier $f(x,W)=Wx+b$; features: colour histogram, HoG, Bag of Words.
- **Parameter counts:** FC = inputs·outputs + outputs (3845); conv = filters·(k·k·C_in + 1) (4864).

---

<a id="sources"></a>
## Sources

- `WS25/part_3_handouts.pdf` — §1.1 (pp. 8–13), §1.2 (pp. 15–22), §1.3 (pp. 26–34); PDF pages 31–68
- `WS25/part_3_ex_solutions.pdf` — worked solutions with the same numbering
- `WS25/KI-WS2025-01-Exercise.pdf`, `WS25/KI-WS2025-01-Solution.pdf` — Exercise I (quoted in §5)
- `WS25/KI-WS2025-Test-Exam.pdf`, `WS25/KI-WS2025-Test-Exam-Solution.pdf` — True/False block, Exercise 2 and Exercise 3 (box filter sums 20/38/37, conv parameters 4864)
- `Ref/deeplearningbook/09_conv.pdf` — **[book]** for the textbook convolution definition (kernel flip)
- Arithmetic: every window sum, the Sobel response, the Gaussian values and normalisation, and the LoG 5×5 kernel were **recomputed** (Python); the LoG matrix matches slide 21 exactly
- Images: `attachments/AI9-fig43.png`, `attachments/AI9-fig46.png` (rendered from `part_3_handouts.pdf`)

> Task numbers follow the English papers; German sheets are quoted bilingually. The Part-3 material is examined by Prof. Säring, not in the Part-1 papers.

Related: [AI Final Exam – Study Guide](exam-prep.md) · [08. Optimization and Regularization](08-optimization-and-regularization.md) · [10. CNNs and CNN Architectures](10-cnns-and-cnn-architectures.md)
