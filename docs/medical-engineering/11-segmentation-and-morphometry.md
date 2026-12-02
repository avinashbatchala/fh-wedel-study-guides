> **Scope:** segmentation goal and binary masks; thresholding vs region growing (seed, similarity, connectivity); morphological operators (erosion, dilation, opening, closing, structuring element); the complete segmentation pipeline; contours and chain codes (4/8, differential); the Dice coefficient; inter-observer comparison.
>
> **Sources:** `09/ME-WS2025-10-handout.pdf` (22 pages, printed slides 249–270 = script 5.4a–d), `09/ME-WS2025-10-Exercises.pdf` + `…-Solutions.pdf` (5 questions), and the lab tasks in the same handout (Dice, Draw3D, chain code).
>
> **Exam weight:** Exercise 3 (10 pts) can ask for exactly this — a **dilation/erosion matrix** or a **Dice calculation**. Both are mechanical, both are in the sample solutions, so this is one of the most reliable 10-point tasks in the course.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| topic | slides (printed) |
|---|---|
| segmentation motivation, F_obj = n · F_pix | 251–252 |
| region growing: idea, seed point, neighbourhood | 253–255 |
| binary images, structuring element | 257 |
| dilation and erosion: OR/AND, MAX/MIN | 258 |
| opening and closing | 259 |
| full pipeline: preprocess → segment → correct → visualise | 262–263 |
| inter-observer difference, Dice | 264 |
| contours, Moore-neighbour tracing | 266–267 |
| chain codes: 4/8, lengths, start point, rotation, differential | 268 |
| chain-code lab task | 269 |

> **Numbering note, said once:** script **5.4a–d**, `ME-00` topic **11** ("Image Segmentation and AI"). Printed slide = **PDF page + 248** for p ≥ 2.

> **The one sentence this chapter is built on:** segmentation turns grey values into a binary decision, morphology repairs that decision, and Dice turns it into a number you can compare.

---

<a id="1-definitions"></a>
## 1. Definitions

<a id="1-1-segmentation-slide-252"></a>
### 1.1 Segmentation (slide 252)

> **Task:** find a definition for every point in the image — is it part of the structure or not? → **binary segmentation**. Then the size follows from the DICOM pixel size:

```
F_obj = n · F_pix          n = number of segmented object pixels
```

**Problem:** manual segmentation is time-consuming and **user-dependent** → automatic or semi-automatic methods are needed.

<a id="1-2-thresholding-slides-257-262"></a>
### 1.2 Thresholding (slides 257, 262)

Assign every pixel to the object if its intensity lies in a chosen range. Simple, but "binary regions produced by simple thresholding are **distorted by noise and texture**" (slide 257). The lab uses absolute values (bone = 4000, background = 0).

<a id="1-3-region-growing-slide-253"></a>
### 1.3 Region growing (slide 253)

> **Idea:** in an anatomical structure the pixel intensities in a local area are nearly the same. **Approach:** improve intensity-based segmentation by adding **location** information — an initial **seed point** — then check the intensities of all pixels in a neighbourhood against a given range. Sometimes more than one seed point is used.

**Difference from thresholding (sample solution):** in region growing a number of **seed points** add information about the **location** of the desired structure.

<a id="1-4-structuring-element-slide-257"></a>
### 1.4 Structuring element (slide 257)

> A **structuring element (SE)** is a small binary image — a small matrix of pixels, each 0 or 1. Two examples on the slide: a cross `[0 1 0; 1 1 1; 0 1 0]` and a 3×3 square of ones.

<a id="1-5-erosion-and-dilation-slide-258"></a>
### 1.5 Erosion and dilation (slide 258)

> Binary images contain only 0 and 1, so:
> - **erode** can be realised with the **AND** operator;
> - **dilate** can be realised with the **OR** operator.
>
> Second approach, for grey values: **erode = MIN**, **dilate = MAX**.

<a id="1-6-opening-and-closing-slide-259"></a>
### 1.6 Opening and closing (slide 259)

> **Opening = 1. erosion, 2. dilation.** Erosion shrinks white areas and loses small structures; the following dilation restores the larger areas to their original size, but the small ones **cannot be reconstructed**.
>
> **Closing = 1. dilation, 2. erosion.**

**Do not swap them:** opening = erode-then-dilate (removes small objects); closing = dilate-then-erode (fills small holes/gaps).

<a id="1-7-chain-code-slide-268"></a>
### 1.7 Chain code (slide 268)

> Store the position of the starting point, then only the **direction** of each following contour point: `C = (C0, C1, …, C(M−1))` — a **4-chain** or **8-chain** code.

**Direction conventions on the slide:**

| code | 4-chain | 8-chain |
|---|---|---|
| 0 | right (E) | right (E) |
| 1 | up (N) | up-right (NE) |
| 2 | left (W) | up (N) |
| 3 | down (S) | up-left (NW) |
| 4 | — | left (W) |
| 5 | — | down-left (SW) |
| 6 | — | down (S) |
| 7 | — | down-right (SE) |

<a id="1-8-contour-tracing-slide-267"></a>
### 1.8 Contour tracing (slide 267)

> **Moore-neighbour tracing:** define an 8-neighbourhood and a start point, visit the neighbours clockwise, and each time an object pixel is hit step back and go around it; stop when the start point is reached. The sequence of visited pixels is the contour.

<a id="1-9-dice-coefficient-slide-264"></a>
### 1.9 Dice coefficient (slide 264)

> The lab asks to calculate the **Dice coefficient** between your segmentation and each other student's, using **Sørensen's original formula** (the slide links to Wikipedia; the formula itself is not printed).

The standard formula `[general]`:

```
Dice = 2 · |A ∩ B| / (|A| + |B|)       1 = identical, 0 = no overlap
```

(The related Jaccard index is `|A ∩ B| / |A ∪ B|` — smaller than Dice for the same pair.)

---

<a id="2-intuition"></a>
## 2. Intuition

| concept | analogy |
|---|---|
| thresholding | cutting the image at one brightness level |
| region growing | a water leak that spreads only through connected, similar pixels |
| seed point | where you poke the hole for the leak |
| structuring element | the shape of the eraser or the brush |
| erosion | an eraser that shrinks the object from its border |
| dilation | a paint brush that grows the object outward |
| opening | erase first, then repaint: small specks are gone forever |
| closing | paint first, then erase: small gaps are filled |
| chain code | writing a contour as "right, right, down, left …" from a fixed start |
| Dice | how much two highlighted regions agree, on a 0–1 scale |

---

<a id="3-morphology-worked"></a>
## 3. Morphology, worked

**Conventions used here:** the structuring element is **3×3, all ones**, its **origin is the centre**; a pixel outside the image counts as **0** (no padding). The same conventions reproduce the sample solution exactly.

**Input (the exercise's 5×5 binary image):**

```
0 0 0 0 0
0 0 1 0 0
0 1 1 1 0
0 0 1 1 0
0 0 0 0 0
```

<a id="3-1-dilation-or-max"></a>
### 3.1 Dilation (OR / MAX)

A destination pixel becomes 1 if **any** 1 lies in its 3×3 neighbourhood:

```
0 1 1 1 0
1 1 1 1 1
1 1 1 1 1
1 1 1 1 1
0 1 1 1 1
```

**Verified by recomputation** (python, 3×3 all-ones SE, centre origin, outside = 0) — identical to the sample solution.

Cell by cell, the interesting ones:

- top row: only the pixel (2,3) reaches row 1 → columns 2–4 → `0 1 1 1 0`;
- last row: only (4,3) and (4,4) reach row 5 → columns 2–5 → `0 1 1 1 1`;
- everything between is covered by several source pixels, hence all ones.

<a id="3-2-erosion-and-min-on-the-same-input"></a>
### 3.2 Erosion (AND / MIN) on the same input

A destination pixel stays 1 only if **all nine** neighbours are 1. The object is one or two pixels thick, so the result is **empty**:

```
0 0 0 0 0
0 0 0 0 0
0 0 0 0 0
0 0 0 0 0
0 0 0 0 0
```

**Verified by recomputation.** This is the clearest demonstration of "erosion = eraser": a thin structure disappears.

<a id="3-3-why-erosion-can-be-implemented-with-and-exercise-t-f"></a>
### 3.3 Why "erosion can be implemented with AND" (exercise T/F)

For a binary image the AND of the nine pixels under the SE is 1 **only if every one of them is 1** — which is the definition of erosion. Likewise OR is 1 if any of them is 1 — dilation. The sample solution marks the statement **Right**. (For grey images the same idea becomes MIN and MAX, slide 258.)

![ME11-slide10.png](attachments/ME11-slide10.png)
*Printed slide 258 (PDF p. 10): OR/AND and MAX/MIN implementation, with a dilate and an erode worked on the slide's own small image.*

![ME11-slide11.png](attachments/ME11-slide11.png)
*Printed slide 259 (PDF p. 11): opening (erode then dilate) removes the thin spokes; closing (dilate then erode) fills the hub.*

---

<a id="4-the-dice-coefficient-worked"></a>
## 4. The Dice coefficient, worked

**Example (own, small enough to check by hand):** on a 5×5 grid,

- segmentation **A** = {(2,2), (2,3), (3,2), (3,3)} → |A| = 4
- segmentation **B** = {(3,3), (3,4), (4,3), (4,4)} → |B| = 4
- intersection A ∩ B = {(3,3)} → |A ∩ B| = 1

```
Dice = 2 · 1 / (4 + 4) = 2/8 = 0.25
Jaccard = 1 / |A ∪ B| = 1/7 ≈ 0.143
```

**Verified by recomputation** (python): Dice 0.25, Jaccard 0.1429.

**Reading the value:** 1.0 = perfect agreement, 0 = no overlap. For tumour segmentation a Dice of 0.7–0.9 is typical `[book]`. Dice penalises small overlaps less than Jaccard does; that is why the lab uses it.

---

<a id="5-chain-codes-worked"></a>
## 5. Chain codes, worked

**Convention (slide 268):** 4-chain 0=E, 1=N, 2=W, 3=S; 8-chain adds the diagonals 1=NE, 3=NW, 5=SW, 7=SE.

<a id="5-1-a-22-square-at-rows-12-columns-12"></a>
### 5.1 A 2×2 square at rows 1–2, columns 1–2

Starting at (1,1), clockwise:

| step | move | 4-chain | 8-chain |
|---|---|---|---|
| (1,1) → (1,2) | right | 0 | 0 |
| (1,2) → (2,2) | down | 3 | 6 |
| (2,2) → (2,1) | left | 2 | 4 |
| (2,1) → (1,1) | up | 1 | 2 |

4-chain `0,3,2,1` · 8-chain `0,6,4,2`.

<a id="5-2-a-diagonal-line-from-1-1-to-3-3"></a>
### 5.2 A diagonal line from (1,1) to (3,3)

- 8-chain: `7,7` (two SE steps) — **2 steps**, each of length √2 → **length 2√2 ≈ 2.83**
- 4-chain: `0,3,0,3` (E, S, E, S) — **4 steps**, each of length 1 → **length 4**

**Verified:** 2√2 = 2.8284. The two encodings describe the same contour but give **different lengths** — exactly the slide's warning that the 8-chain "can lead to a different length of the contour as well as a different length of the resulting code".

<a id="5-3-the-slide-s-own-example"></a>
### 5.3 The slide's own example

4-chain: sequence of 28 steps, **length 28**.
8-chain: 18 orthogonal + 5 diagonal steps → **18 + 5√2 ≈ 25.07** (the slide prints ≈ 25).

<a id="5-4-the-two-disadvantages-sample-solution"></a>
### 5.4 The two disadvantages (sample solution)

> The normal chain code is calculated from **absolute positions**, and so it is
> - **directly related to the selected start point**, and
> - **a rotation of the image by 90° leads to a different coding**.

That is why comparing two contours is difficult; the remedy on the slide is the **differential chain code**:

```
C'_i = (C_{i+1} − C_i) mod 8      for 0 ≤ i ≤ M−1
C'_i = (C_0 − C_i) mod 8          for i = M−1
```

The differential code removes the start-point dependence (differences of directions) and makes the code rotation-invariant in the sense the lab needs.

![ME11-slide20.png](attachments/ME11-slide20.png)
*Printed slide 268 (PDF p. 20): the 4-chain and 8-chain conventions, the two example codes with lengths, and the differential formula.*

---

<a id="6-all-5-week-10-exercises-with-the-sample-solutions"></a>
## 6. All 5 week-10 exercises with the sample solutions

**E1. "Name the difference of the Region-Growing approach compared to Thresholding!"**
> **Sample solution:** in region growing a number of **seed points** are used to add information about the **location** of the desired anatomical structure.

**E2. "Explain the requirements for an exact segmentation result using Region-Growing with only one seed point!"**
> **Sample solution:** there should be **no other structure with the same intensities connected** to it · there should be **no noise** in the image, to enable a clear cut for the intensity range · the desired structure has to be **connected/compact**.

**E3. "Right or Wrong? The morphological erosion can be implemented using a structure element and the AND operation."**
> **Sample solution:** **Right.**

**E4. "What is the result of the following morphological dilate filter process?"**
> **Sample solution:** (input as in §3)
> ```
> 0 1 1 1 0
> 1 1 1 1 1
> 1 1 1 1 1
> 1 1 1 1 1
> 0 1 1 1 1
> ```

**E5. "What is the disadvantage of using a normal 8-Chain Code?"**
> **Sample solution:** directly related to the selected start point · a rotation of the image by 90 degrees leads to a different coding.

**Lab tasks (no sample solutions):** 11 region growing on white matter; 12 opening/closing on vessels; 13 thresholding + Draw3D + View3D; 14 Dice between students; 15 chain code of the tumour at 1 mm pixel size. The Dice formula and the chain-code convention above are what those tasks need; the raster in task 15 is an image, so its code cannot be reproduced in text.

---

<a id="7-traps-and-true-false-drills"></a>
## 7. Traps and true/false drills

| statement | verdict | why |
|---|---|---|
| Region growing uses only intensity information. | **false** | it adds location through seed points (sample solution) |
| Thresholding is robust against noise. | **false** | binary regions are distorted by noise and texture (slide 257) |
| Region growing needs a connected, compact structure. | **true** | sample solution |
| Erosion grows the object. | **false** | it shrinks it; dilation grows it |
| Erosion can be implemented with OR. | **false** | AND (or MIN) |
| Dilation can be implemented with OR. | **true** | slide 258 |
| Opening = dilation then erosion. | **false** | opening = erosion then dilation |
| Closing = dilation then erosion. | **true** | slide 259 |
| Opening can restore small structures that erosion removed. | **false** | the slide says they cannot be reconstructed |
| Morphology works only on binary images. | **false** | techniques extend to greyscale (slide 257) |
| A thin object can vanish under erosion. | **true** | the worked example erodes to nothing |
| The 8-chain code always gives a longer physical contour length. | **false** | it can be shorter (diagonals count √2) |
| The 8-chain code is independent of the start point. | **false** | sample solution says the opposite |
| Rotating the image by 90° leaves the normal chain code unchanged. | **false** | the coding changes |
| The differential chain code removes the start-point dependence. | **true** | slide 268 |
| Dice = 1 means no overlap. | **false** | 1 means identical |
| Dice = 2·\|A∩B\|/(\|A\|+\|B\|). | **true** | standard formula (lab task) |

---

<a id="8-one-page-recall-sheet"></a>
## 8. One-page recall sheet

- **Segmentation:** binary decision per pixel; size = n · F_pix (slide 252); manual work is user-dependent.
- **Thresholding:** one range for all; noise-sensitive.
- **Region growing:** seed + neighbourhood + intensity range; needs connectivity and no connected look-alike (sample).
- **SE:** small binary matrix, odd size, centre origin (slide 257).
- **Morphology:** erode = AND/MIN (shrinks), dilate = OR/MAX (grows) (slide 258); opening = erode→dilate (removes specks), closing = dilate→erode (fills gaps) (slide 259).
- **Pipeline:** preprocess (filter) → segment (threshold/region growing) → correct (Draw3D, morphology) → visualise (View3D/mask) (slides 262–263).
- **Dice:** 2|A∩B|/(|A|+|B|); 1 identical, 0 disjoint; Jaccard smaller.
- **Contours:** Moore-neighbour tracing; 4-chain 0=E,1=N,2=W,3=S; 8-chain + diagonals; length = orthogonal steps + √2 · diagonal steps (slide 268).
- **Chain-code problems:** start-point dependence, 90° rotation changes the code; fix = differential code.
- **Exam:** Exercise 3 can ask the dilation matrix, the Dice value, or an opening/closing order.

---

<a id="9-sources"></a>
## 9. Sources

- Read in full: `09/ME-WS2025-10-handout.pdf` (22 pages; printed slides 249–270), `09/ME-WS2025-10-Exercises.pdf` (5 questions) and `…-Solutions.pdf` (2 pages).
- **Verified by recomputation:** dilation output matches the sample solution cell for cell; erosion of the same input is all zeros; Dice = 2·1/8 = **0.25**, Jaccard = **0.1429**; 2√2 = **2.828** versus 4; slide's 8-chain length 18 + 5√2 = **25.07**.
- **Conventions stated in the note:** SE 3×3 all ones, origin at the centre, pixels outside the image = 0. The slide's own figure uses the same rule; the sample solution's matrix is reproduced exactly.
- **`[general]`/`[book]` additions:** the Dice formula itself (the slide links to Wikipedia and does not print it), the Jaccard comparison, the "0.7–0.9 typical" range, and the square/diagonal chain-code examples (own, using the slide's stated direction convention).
- **Not reproducible:** lab task 15's chain code — the tumour raster is an image, not text; the convention and method are given instead.
- Embeds: `ME11-slide10.png` (printed 258, OR/AND and MAX/MIN), `ME11-slide11.png` (printed 259, opening/closing), `ME11-slide20.png` (printed 268, chain codes and differential formula).

**Related:** [ME Final Exam – Study Guide](exam-prep.md) · [10. Postprocessing, Transformation and Filters](10-postprocessing-transformation-and-filters.md)
