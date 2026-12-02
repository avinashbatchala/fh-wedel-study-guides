> **Scope:** volume rendering (LUT, alpha, clipping planes); histograms; geometric transformation (forward vs reverse mapping, homogeneous coordinates, translation/rotation/scaling/shear); interpolation; filtering (box, Gaussian, Laplace, Sobel), convolution arithmetic, border and intensity-range problems.
>
> **Sources:** `08/ME-WS2025-09-handout.pdf` (24 pages, printed slides 225–248 = script 5.2e + 5.3a–c), `08/ME-WS2025-09-Exercises.pdf` + `…-Solutions.pdf` (7 questions), and `ME-WS2025-TestExam.pdf` p. 1 (Exercise-3 blueprint).
>
> **Exam weight:** Exercise 3 is **10 points** and asks to "outline a scheme … a filter … or make a calculation". This chapter is the main source for that task: the filter workflow, the kernel arithmetic and the transformation matrices are exactly the shapes it can take.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| topic | slides (printed) |
|---|---|
| volume rendering: LUT, alpha, clipping planes | 226 |
| pre-processing overview | 229 |
| histogram: peaks ↔ anatomy, thresholds | 230 |
| transformation: pixel movement, interpolation | 233 |
| forward vs reverse mapping | 234 |
| linear vs affine transformation | 235 |
| scaling matrix, rotation, translation, homogeneous coordinates | 236–239 |
| filter definition, workflow, problems | 242–243 |
| 2D convolution, kernel structure | 244–245 |
| box, Gaussian, Laplace | 246 |
| Sobel | 247 |
| smoothing before segmentation, edge detection | 248 |

> **Numbering note, said once:** script **5.2e + 5.3a–c**; `ME-00` topics **9** (postprocessing/rendering) and **10** (transformation/filter). Printed slide = **PDF page + 224** for p ≥ 2.

> **The one sentence this chapter is built on:** every preprocessing step in this chapter is either a **coordinate change** (transformation) or a **value change** (filter) — and both are written as a small matrix or kernel you can put on paper.

---

<a id="1-definitions"></a>
## 1. Definitions

<a id="1-1-volume-rendering-slide-226"></a>
### 1.1 Volume rendering (slide 226)

> The basis of medical image analysis is 2D slices acquired as a stack representing 3D objects; using the slices alone, the clinician needs a lot of experience to identify boundaries of complex structures.

Volume rendering displays the whole stack at once through a **LUT**: the lab's `View3D` exposes **centre, width and alpha** sliders, a **LUT type** (colour table) and **clipping planes** to cut away part of the volume (slide 226).

- **transfer function / LUT** `[book for the term]`: maps each voxel intensity to a colour and an **opacity (alpha)**; alpha 0 = transparent, alpha 1 = opaque.
- **MIP** and **ray casting / isosurface** are **not on these slides** `[book]`; the handout only shows LUT-based rendering.

<a id="1-2-histogram-slide-230"></a>
### 1.2 Histogram (slide 230)

The handout introduces the histogram only through the lab: plot the intensity distribution, assign the **peaks to anatomical structures**, then use `IntervalThresh` min/max to segment a structure (blood of the heart).

A histogram counts **how often each intensity occurs** — it contains **no spatial information**: two different images can have identical histograms (which is exactly week-9 exercise 2).

<a id="1-3-forward-and-reverse-mapping-slide-234"></a>
### 1.3 Forward and reverse mapping (slide 234)

> **Forward mapping** `S(s)`: take each source pixel, transform its coordinate, write the intensity at the destination — with simple interpolation of the surrounding pixels.
>
> **Reverse (inverse) mapping** `D(t)`: for each legal coordinate in the **destination** image, compute the related coordinate in the source and read the intensity there.

Formally: `S(s) = D(T(s))` and `D(t) = S(T⁻¹(t))` — if the transformation is invertible, both directions can be computed.

**Why the inverse matters (week-9 exercise 3):** reverse mapping **requires the inverse transformation** — without it you cannot ask "where did this destination pixel come from?".

<a id="1-4-homogeneous-coordinates-slide-239"></a>
### 1.4 Homogeneous coordinates (slide 239)

> Transfer the Cartesian coordinate system into a **homogeneous** one by adding an additional component **w = 1**, so that rotation, shear, scaling **and translation** all become 3×3 matrix multiplications.

<a id="1-5-convolution-kernel-slides-242-245"></a>
### 1.5 Convolution kernel (slides 242, 245)

> **Filtering:** a function that changes the value of a pixel according to a **filter kernel** and the intensities in a local area; the area size is the kernel size (3×3, 5×5 …).

> The kernel has an **odd** number of rows and columns with a **central** value; its coordinate system is related to the centre. A smoothing 3×3 kernel is `1/9 · [1 1 1; 1 1 1; 1 1 1]`.

<a id="1-6-smoothing-and-edge-filters-slides-246247"></a>
### 1.6 Smoothing and edge filters (slides 246–247)

| filter | kind |
|---|---|
| box (mean) | **smoothing** |
| Gaussian | **smoothing** (weighted towards the centre) |
| Laplace | **edge/high-pass** (second derivative) |
| Sobel | **edge detection** (first derivative, horizontal/vertical/diagonal) |

---

<a id="2-intuition"></a>
## 2. Intuition

| concept | analogy |
|---|---|
| histogram | a census of brightness: how many people earn each salary — not where they live |
| forward mapping | painting the source pixels onto the destination canvas — some destination cells stay empty |
| reverse mapping | walking through the destination canvas and asking each cell "who painted you?" |
| homogeneous coordinates | adding a third number so that "shift" can be written as a multiplication |
| convolution | laying a stencil over the image, multiplying and summing under it |
| Gaussian | a weighted average that trusts the centre pixel most |
| Laplace | "how different am I from my neighbours?" |
| Sobel | "how fast is the brightness changing left-to-right?" |
| alpha | how opaque a voxel is when the volume is projected |

---

<a id="3-transformation-matrices"></a>
## 3. Transformation matrices

All three are 3×3 so that they compose; the third component of a point is always **w = 1**.

**Scaling** (slide 236):

```
        ┌ sx   0   0 ┐
Tscale =│  0  sy   0 │        (x, y, 1) → (sx·x, sy·y, 1)
        └  0   0   1 ┘
```

**Rotation** (slide 237):

```
          ┌ cos φ  −sin φ  0 ┐
Trotate = │ sin φ   cos φ  0 │
          └   0       0    1 ┘
```

**Translation** (slides 238–239):

```
            ┌ 1  0  tx ┐
Ttranslate =│ 0  1  ty │
            └ 0  0   1 ┘
```

**Shear** (slide 239): `[1 a 0; 0 1 0; 0 0 1]`.

![ME10-slide15.png](attachments/ME10-slide15.png)
*Printed slide 239 (PDF p. 15): the four homogeneous matrices — rotation, shear, scaling, translation.*

<a id="3-1-the-exercise-s-scaling-sx-2-0-sy-1-5"></a>
### 3.1 The exercise's scaling (sx = 2.0, sy = 1.5)

```
     ┌ 2.0   0   0 ┐   ┌ 2.0 ┐   ┌ 4.0 ┐
S =  │  0  1.5   0 │ · │ 2.0 │ = │ 3.0 │
     └  0    0   1 ┘   └ 1.0 ┘   └ 1.0 ┘
```

**Verified by recomputation:** `2.0 × 2.0 = 4.0`, `1.5 × 2.0 = 3.0` → the point (2, 2) maps to **(4, 3)**.

> **Note on the sample solution:** the week-9 solution leaves the matrix answer **blank** (the question is printed, the answer is missing). The matrix above is the correct answer; do not expect to find it in the PDF.

**Rotation by 45°** of the point (1, 0): `cos 45° = sin 45° = 0.7071` → **(0.7071, 0.7071)**, verified numerically.

**Translation by (−0.2, 0.4)** of the origin → **(−0.2, 0.4)**; with w = 1 the translation is a pure addition.

<a id="3-2-why-interpolation-is-unavoidable-slide-233"></a>
### 3.2 Why interpolation is unavoidable (slide 233)

Source and destination coordinates are **integers**; a rotation or translation generally lands **between** pixels → the intensity there must be interpolated. `[book]` nearest-neighbour takes the closest pixel (blocky), bilinear takes the weighted average of the four neighbours (smooth). The deck names interpolation but not the methods.

---

<a id="4-filter-table"></a>
## 4. Filter table

| kernel | matrix (3×3 unless noted) | type | effect | typical use |
|---|---|---|---|---|
| **box / mean** | `1/9 · [1 1 1; 1 1 1; 1 1 1]` | smoothing | averages noise away, blurs edges | noise reduction before segmentation |
| **Gaussian** | e.g. `1/273 · [0 1 2 1 0; 1 3 5 3 1; 2 5 9 5 2; 1 3 5 3 1; 0 1 2 1 0]` (slide 246, 5×5) | smoothing | centre-weighted average; preserves structure better than box | denoising, scale-space |
| **Laplace** | `[0 1 0; 1 −4 1; 0 1 0]` | edge / high-pass | responds to intensity curvature; zero on flat areas | edge enhancement, sharpening |
| **Sobel** | x: `[−1 0 1; −2 0 2; −1 0 1]`, y: transposed; diagonals rotated | edge detection | gradient magnitude/direction | edge maps, contour finding |

![ME10-slide22.png](attachments/ME10-slide22.png)
*Printed slide 246 (PDF p. 22): box, Gaussian and Laplace kernels with their profiles — note the box is flat, the Gaussian peaks smoothly, the Laplace has a negative surround.*

**Sobel detail (slide 247):** four directional kernels (`−`, `|`, `/`, `\`); the result is often `max{…}` of the four; the slide explicitly recommends **smoothing before Sobel**.

---

<a id="5-worked-convolution-exercise-3-style"></a>
## 5. Worked convolution (Exercise-3 style)

**Convention:** "valid" convolution — the kernel must lie **entirely inside** the image, so a 5×5 image with a 3×3 kernel gives a 3×3 output; no padding, no border values. (The deck's border problem, slide 243; the lab's `Convolution` module typically zero-pads `[book]`.)

**Image (5×5):**

```
10  10  10  10  10
10  50  50  50  10
10  50  90  50  10
10  50  50  50  10
10  10  10  10  10
```

<a id="5-1-laplace-kernel-0-1-0-1-4-1-0-1-0"></a>
### 5.1 Laplace kernel `[0 1 0; 1 −4 1; 0 1 0]`

The centre output (kernel centred on the voxel 90): `50 + 50 + 50 + 50 − 4·90 = 200 − 360 = −160`.
The top-left output (kernel centred on the voxel 50 at row 1, col 1): neighbours 10 (up), 10 (left), 50 (right), 50 (down) → `120 − 4·50 = −80`.

```
   −80     0   −80
     0  −160     0
   −80     0   −80
```

**Verified by recomputation** (pure-python convolution): the nine values above are exact. Zero responses on the flat mid-lines, negative at the bright centre — the Laplace is a **high-pass**, not a smoothing filter.

<a id="5-2-sobel-x-1-0-1-2-0-2-1-0-1-on-the-same-image"></a>
### 5.2 Sobel-x `[−1 0 1; −2 0 2; −1 0 1]` on the same image

```
   160     0   −160
   240     0   −240
   160     0   −160
```

**Verified by recomputation.** Large positive response on the left edge, negative on the right, zero in the middle — the filter answers "how fast does brightness change in x?", which is edge detection. (Sanity check by hand for the top-left output: `−10 + 10 − 20 + 100 − 10 + 90 = 160`.)

![ME10-slide19.png](attachments/ME10-slide19.png)
*Printed slide 243 (PDF p. 19): the four-step filter workflow and the two problems — border and intensity range.*

---

<a id="6-all-7-week-9-exercises-with-the-sample-solutions"></a>
## 6. All 7 week-9 exercises with the sample solutions

**E1. "Name three methods that are related to pre-processing!"**
> **Sample solution:** analysis of the intensities (histogram analysis) · realignment · intensity normalization (e.g. to compare MRI images) · filtering.

**E2. "Right or Wrong? The histograms of the following image are different?"**
> **Sample solution:** **Wrong** — all images have the same number of white and black pixels.

**E3. "What is required for 'Reverse Mapping' in the field of image transformation?"**
> **Sample solution:** the **inverse transformation**.

**E4. "Name the transformation matrix for the scaling parameters sx = 2.0 and sy = 1.5 in the homogeneous coordinate system!"**
> **Sample solution: not printed** (the answer line is empty). The matrix is
> `[[2.0, 0, 0], [0, 1.5, 0], [0, 0, 1]]` — verified by applying it to (2, 2) → (4, 3).

**E5. "Right or Wrong? The kernel of a Gauss filter has the highest value in the centre of the mask."**
> **Sample solution:** **Right** — to reduce the influence of the surrounding pixels compared to the original pixel value, this value gets a higher weight.

**E6. "Name the two problems of the filtering process!"**
> **Sample solution:** border · intensity range.

**E7. "Right or Wrong? Sobel filter is an example of a smoothing image filter."**
> **Sample solution:** **Wrong** — the Sobel filter can be used for **edge detection**.

---

<a id="7-outline-a-scheme-recipes-exercise-3-10-points"></a>
## 7. "Outline a scheme" recipes (Exercise 3, 10 points)

<a id="7-1-a-filtering-pipeline-smoothing-before-segmentation"></a>
### 7.1 A filtering pipeline (smoothing before segmentation)

1. **Source** — `LocalImage` (noisy volume) →
2. **Filter** — `Convolution`, Gaussian 5×5, normalised (sum = 1), border handling stated →
3. **Segmentation** — `IntervalThresh` with min/max chosen from the histogram →
4. **Display** — `View2D` (and `SoRenderArea` for the profile).

**What earns the points:** label the kernel and its normalisation, state the border convention, state why smoothing comes before thresholding (noise creates spurious regions).

<a id="7-2-a-volume-rendering-pipeline"></a>
### 7.2 A volume-rendering pipeline

1. **Slices** → volume (stack, spacing) →
2. **Transfer function** — LUT with centre, width and alpha →
3. **Renderer** — `View3D`, ray cast along the viewing direction `[book for "ray casting"]` →
4. **Clipping planes** → image.

**What earns the points:** name the LUT parameters and what alpha does (opacity), and say that the LUT is the difference between "showing one slice" and "showing the volume".

<a id="7-3-a-calculation-task-the-other-exercise-3-form"></a>
### 7.3 A calculation task (the other Exercise-3 form)

Given: a 5×5 image and a 3×3 kernel → write the stencil, show one complete computation (like §5), state the border convention, give the 3×3 result. If the task is a transformation, give the 3×3 homogeneous matrix and one mapped point.

---

<a id="8-traps-and-true-false-drills"></a>
## 8. Traps and true/false drills

| statement | verdict | why |
|---|---|---|
| A histogram shows where structures are located. | **false** | it counts intensities, no spatial information |
| Two different images can have the same histogram. | **true** | week-9 exercise 2 |
| Reverse mapping needs the forward matrix. | **false** | it needs the **inverse** transformation |
| Forward mapping can leave destination pixels empty. | **true** `[general]` | that is why reverse mapping is preferred |
| Translation is a 2×2 matrix. | **false** | it needs homogeneous 3×3 coordinates |
| Scaling (2.0, 1.5) maps (2, 2) to (4, 3). | **true** | verified above |
| The Gaussian kernel is flat. | **false** | it peaks at the centre (sample solution) |
| A box filter is a smoothing filter. | **true** | slide 246 |
| The Laplace filter is a smoothing filter. | **false** | it is a high-pass/edge filter |
| The Sobel filter smooths an image. | **false** | it detects edges (sample solution) |
| Smoothing before Sobel improves the result. | **true** | slide 247 |
| A 3×3 mean kernel is normalised by 1/9. | **true** | slide 245 |
| The border problem is that the kernel extends outside the image. | **true** | slide 243 |
| The intensity-range problem is that results can exceed the data type's range. | **true** | slide 243 |
| Alpha in a volume-rendering LUT controls opacity. | **true** `[general]` | the LUT tab's alpha slider |

---

<a id="9-one-page-recall-sheet"></a>
## 9. One-page recall sheet

- **Pre-processing:** intensity analysis · realignment/co-registration · intensity normalization · filtering (slide 229).
- **Histogram:** intensity frequency; peaks ↔ anatomy; min/max thresholds to segment (slide 230).
- **Transformation:** forward `S(s)=D(T(s))` vs reverse `D(t)=S(T⁻¹(t))`; reverse needs the **inverse** (slide 234); interpolation because coordinates are integers (233).
- **Matrices (3×3, w=1):** scale `diag(sx, sy, 1)` · rotate `[c −s 0; s c 0; 0 0 1]` · translate `[1 0 tx; 0 1 ty; 0 0 1]` · shear `[1 a 0; 0 1 0; 0 0 1]` (slides 236–239).
- **Filter workflow:** overlay · multiply · sum · (normalise) · write (slide 243).
- **Problems:** border · intensity range (slide 243).
- **Kernels:** box 1/9 · Gaussian centre-weighted · Laplace `[0 1 0; 1 −4 1; 0 1 0]` · Sobel `[−1 0 1; −2 0 2; −1 0 1]` + 3 rotations (slides 245–247).
- **Volume rendering:** LUT with centre/width/alpha, colour table, clipping planes (slide 226).
- **Exam Exercise 3:** outline a filter pipeline, a volume-rendering pipeline, or compute a convolution / a transformation.

---

<a id="10-sources"></a>
## 10. Sources

- Read in full: `08/ME-WS2025-09-handout.pdf` (24 pages; printed slides 225–248), `08/ME-WS2025-09-Exercises.pdf` (7 questions), `08/ME-WS2025-09-Solutions.pdf` (3 pages), and `ME-WS2025-TestExam.pdf` p. 1 for the Exercise-3 blueprint.
- **Verified by recomputation:** Laplace outputs −80/0/−80, 0/−160/0, −80/0/−80; Sobel-x outputs 160/0/−160, 240/0/−240, 160/0/−160; scaling (2.0, 1.5) on (2, 2) → (4, 3); rotation 45° on (1, 0) → (0.7071, 0.7071); translation (−0.2, 0.4) on the origin → (−0.2, 0.4).
- **Sample-solution gaps, flagged:** the scaling-matrix answer (E4) is **missing** in the PDF — the matrix supplied above is derived and verified; the inverse-transformation question in the lab (8.1c) has no sample answer, so the "holes/overlap" reasoning is `[general]`.
- **`[book]` additions:** MIP, ray casting and isosurface (not on these pages), bilinear/nearest-neighbour interpolation, the histogram definition, and zero-padding in the lab module.
- Embeds: `ME10-slide15.png` (printed 239, homogeneous matrices), `ME10-slide19.png` (printed 243, filter workflow/problems), `ME10-slide22.png` (printed 246, box/Gaussian/Laplace).

**Related:** [ME Final Exam – Study Guide](exam-prep.md) · [09. DICOM and Image Visualization](09-dicom-and-image-visualization.md) · [11. Segmentation and Morphometry](11-segmentation-and-morphometry.md)
