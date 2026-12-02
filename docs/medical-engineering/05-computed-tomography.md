> **Scope:** CT principle and components; projection and back projection; reconstruction (and why filtering is needed); pixel/voxel; Hounsfield units; image quality (high/low contrast); artefacts; advantages, disadvantages and dose; CT vs MRI.
>
> **Sources:** `05/ME-WS2025-05-handout.pdf` **pages 1–18 only** (printed slides 126–143, script 4.4 parts 1–2), the **CT block** of `05/ME-WS2025-05-Exercises.pdf` + `…-Solutions.pdf` (4 of the 17 questions), `ME-WS2025-TestExam-Solutions.pdf` items 1.9 and 1.10.
>
> **Exam weight:** Exercise 1 items (1.9 back projection, 1.10 CT vs MRI) plus four week-5 questions — components, back projection, Hounsfield units, artefacts. A 25-point section on imaging is possible; CT is the most likely imaging topic because it is in the test exam.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| topic | slides (printed) | in the deck |
|---|---|---|
| definition, history, idea | 127–128 | CT, CAT, tomography, Hounsfield, fan beam |
| scanning geometry | 129, 135 | rotation, helical sweep, couch, 70 cm opening |
| components | 131–132 | tube, detector array, slip ring, cooling |
| image computation and back projection | 136–137 | smearing, line integral, angles |
| pixel and voxel | 138 | 2D square vs 3D volume |
| Hounsfield units | 139 | formula, water = 0, tissue scale |
| image quality | 140 | contrast resolution, high/low contrast |
| artefacts | 141 | streaks, rings/bands, shading |
| advantages/disadvantages | 142–143 | detail, filters, exposure |

> **Numbering note, said once:** this is script **4.4** and `ME-00-handout.pdf` topic **5** ("Computer Tomographie (CT)"). The shared PDF holds CT (pp. 1–18), MRI (19–44) and nuclear medicine (45–72); this note uses **only pages 1–18**. Printed slide = **PDF page + 125**.

> **The one sentence this chapter is built on:** CT is a solved inverse problem — many X-ray shadows from many angles, each a line integral through the body, reconstructed into one slice and scaled into Hounsfield units.

---

<a id="1-definitions"></a>
## 1. Definitions

<a id="1-1-computed-tomography-slide-127"></a>
### 1.1 Computed tomography (slide 127)

> Computed Tomography (CT, also CAT for Computed Axial Tomography) uses X-ray technology and sophisticated computers to create images of **cross-sectional "slices"** through the body. **Tomography** is the ability to view an anatomic section; the common form is **transverse axial tomography**.

History (slide 128): developed by **Godfrey Hounsfield in the late 1960s**; the tube produces a **fan-shaped beam** about as wide as the body; attenuation is measured over a large region for each tube position, and the process repeats at many angles.

<a id="1-2-projection-slide-137"></a>
### 1.2 Projection (slide 137)

> The detectors see the forward-projected X-rays and measure the intensity N_i, given that the intensity without the body N₀ is known. The intensity is written as the **sum of attenuation coefficients along the ray path**:

```
X_i = ln(N₀ / N_i) = μ₁w₁ + μ₂w₂ + … + μₙwₙ
```

Each detector reading is therefore **one equation in many unknowns** — the attenuation of every voxel along that line.

<a id="1-3-back-projection-slides-136137"></a>
### 1.3 Back projection (slides 136–137)

> The images are reconstructed by a method called **back projection**: tracing backwards along the X-rays' forward path and calculating the absorption due to a localised region.

The slide's own explanation (136): a horizontal scan tells you *where* a bright region is horizontally but not vertically, so you "stretch it out" over all vertical positions; a vertical scan does the same over all horizontal positions; where the bright bands **cross**, the image gets brighter; adding more angles makes the medium-grey streaks disappear.

**The honest caveat:** plain back projection alone produces a **blurred** image (bright spots smear along every ray). Practical CT therefore uses **filtered** back projection `[book — the deck says only "filters may sharpen or smooth reconstructed images", slide 142]`. The exam answer for the exercise is nevertheless "back projection is used", because that is the sample solution (§7).

<a id="1-4-pixel-and-voxel-slide-138"></a>
### 1.4 Pixel and voxel (slide 138)

| term | definition on the slide |
|---|---|
| **pixel** (picture element) | a 2D square shade of grey |
| **voxel** (volume element) | a 3D volume of grey; result of averaging attenuation coefficients over a small volume — this gives **depth information** |

Voxel size: about **1 mm on a side** and **2–10 mm thick**, depending on the depth of the scanning beam (not isotropic).

<a id="1-5-hounsfield-units-slide-139"></a>
### 1.5 Hounsfield units (slide 139)

> CT numbers (Hounsfield units) represent the **percent difference** between the X-ray attenuation coefficient of a voxel and that of water, multiplied by **1000**. Water has CT number **zero**; values can be positive or negative. 1000 is a scaling factor set by the manufacturer.

```
CT# = (μ_tissue − μ_water) / μ_water × 1000
```

<a id="1-6-window-level-and-width-preview-full-treatment-in-note-09"></a>
### 1.6 Window level and width (preview — full treatment in note 09)

`[book/preview]` The CT image stores HU; the **display** maps a chosen HU range onto the grey scale. The **window level (centre)** is the middle of that range, the **window width** is its size. The slide-139 figure already shows the two arrows ("window centre", "window width") next to the grey ramp. In this deck the topic is developed in the DICOM/lab part (5.2d), not here.

<a id="1-7-artefact-slide-141"></a>
### 1.7 Artefact (slide 141)

> Artefacts degrade image quality and affect the perceptibility of detail.

The slide's three classes: **streaks**, **rings and bands**, **shading** (table in §6).

---

<a id="2-intuition-and-analogies"></a>
## 2. Intuition and analogies

| concept | analogy |
|---|---|
| CT | slicing a loaf and looking at one slice, without cutting the loaf |
| projection | weighing a box from one side: you get the total, not the distribution |
| back projection | smearing each shadow back across the image; where shadows cross, the object appears |
| filtered back projection | un-smearing the smear with a mathematical stencil before adding the shadows |
| voxel | a small brick of tissue with one average density |
| Hounsfield unit | a temperature scale for X-ray absorption, with water as the zero |
| windowing | adjusting contrast/brightness so that one HU range fills the screen |
| streak artefact | a bright line across the image, like a scratch on a negative |

---

<a id="3-the-ct-system"></a>
## 3. The CT system

```
   ┌─────────────────────────────────────────────────────────────┐
   │                       GANTRY (ring)                         │
   │                                                             │
   │   X-RAY TUBE  ──►  fan beam  ──►  PATIENT  ──►  DETECTOR     │
   │   (rotates,      (~body width)     on couch     ARRAY        │
   │    heavy duty)                                   (opposite,  │
   │                                                   solid state│
   │   ◄──────────  rotation + couch movement  ──────────►       │
   │                  = helical sweep                            │
   └─────────────────────────────────────────────────────────────┘
                              │
                              ▼
                 RECONSTRUCTION (back projection,
                 line integrals from many angles)
                              │
                              ▼
                 SLICE IMAGE (pixels)  →  stack slices = 3D
```

Components the exercise asks for (sample solution): **X-ray tube · detector array · slip ring**. The slides add: the tube is **heavy duty** because it rotates; the detector array sits opposite the patient and measures intensity laterally; modern detectors are **solid state** with high efficiency at the low energies used; the ring is **internally cooled** to reduce electronic noise and cool the anode; the patient is moved by a **high-speed couch** (slides 131–132).

Geometry: the patient opening is about **70 cm** in diameter; after a full orbit the couch moves forward incrementally, producing a **helical** sweep (slide 135).

![ME05-slide12.png](attachments/ME05-slide12.png)
*Printed slide 137 (PDF p. 12): the line integral X_i = ln(N₀/N_i) = Σ μⱼwⱼ and the back-projection idea.*

---

<a id="4-hounsfield-units"></a>
## 4. Hounsfield units

<a id="4-1-the-formula-and-the-anchors"></a>
### 4.1 The formula and the anchors

```
CT# = (μ_tissue − μ_water) / μ_water × 1000
```

| material | approximate HU | source |
|---|---:|---|
| air / lung | about **−1000** | slide 139 scale (lowest bar, axis −1000) |
| fat | about **−100** | slide 139 scale |
| water | **0** | slide 139 (definition) |
| soft tissue (liver, spleen, blood) | about +20 … +60 | slide 139 scale |
| bone | about **+1000** | slide 139 scale |

The exact value of a tissue depends on the beam energy; the anchors water = 0 and the sign convention are the examinable facts.

<a id="4-2-worked-conversion-verified-by-recomputation"></a>
### 4.2 Worked conversion (verified by recomputation)

A voxel has μ = 0.19 cm⁻¹; water at the same energy has μ = 0.20 cm⁻¹:

```
CT# = (0.19 − 0.20) / 0.20 × 1000
    = (−0.01 / 0.20) × 1000
    = −0.05 × 1000
    = −50
```

**−50 HU** — a fat-like value.

**Verified by recomputation** (python): `(0.19-0.20)/0.20*1000 = -50.0`. Cross-checks with the same water value: air μ = 0 → **−1000**; bone μ = 0.40 → **+1000**. The formula reproduces the two ends of the slide's scale exactly.

![ME05-slide14.png](attachments/ME05-slide14.png)
*Printed slide 139 (PDF p. 14): the HU formula and the tissue scale from air to bone, with window centre and width sketched on the right.*

---

<a id="5-reconstruction-why-one-shadow-is-not-enough"></a>
## 5. Reconstruction: why one shadow is not enough

1. **One projection gives one equation.** Each detector measures the sum of attenuations along its ray (slide 137). A slice with n×n voxels has n² unknowns; one angle gives only n equations. Many angles are needed — that is why the tube and detector rotate.
2. **Back projection alone blurs.** Smearing each shadow back over the whole image makes every bright point a star of streaks; where many streaks cross, the object appears, but so does a haze around it.
3. **Filtering removes the haze.** A high-pass ("ramp") filter is applied to each projection before back projection — **filtered** back projection `[book]`. The deck states the practical consequence without the name: "filters may sharpen or smooth reconstructed images" and raw data can be re-reconstructed with different filters (slide 142).
4. **The result is a slice of voxels** (slide 138); stacking slices gives the 3D volume (slide 135).

---

<a id="6-artefacts"></a>
## 6. Artefacts

| artefact | cause (slide 141) | how it looks |
|---|---|---|
| **streaks** | patient motion, metal, noise, mechanical failure | bright/dark lines radiating across the slice |
| **rings and bands** | bad detector channels | concentric rings or band-like arcs |
| **shading** | incomplete projections | broad, gradual grey-level shifts across the image |
| beam hardening `[book]` | polychromatic beam: low energies absorbed first, so the beam hardens as it passes | dark bands between dense structures (e.g. between bones) |
| partial volume `[book]` | a voxel contains several tissues and averages them | blurred edges, small objects lose contrast |

![ME05-slide16.png](attachments/ME05-slide16.png)
*Printed slide 141 (PDF p. 16): the three artefact classes with clinical examples.*

**Dose (slide 143):** the deck's disadvantages include **X-ray exposure** and devotes a slide to it; no dose numbers are given.

---

<a id="7-the-ct-questions-from-week-5"></a>
## 7. The CT questions from week 5

**CT-1. "Name three of the main components of a CT scanner!"**
> **Sample solution:** X-ray tube · detector array · slip ring.

**CT-2. "Right or Wrong? In CT imaging the backprojection algorithm is used to reconstruct the intensity of a single pixel."**
> **Sample solution:** Right.

**CT-3. "Explain the Hounsfield units!"**
> **Sample solution:** the units represent the percent difference between the X-ray attenuation coefficient for a voxel and that of water, multiplied by 1000.

**CT-4. "Name three typical CT artifacts that can degrade the image quality!"**
> **Sample solution:** streaks · rings · shading.

These four are the CT block of the 17-question week-5 sheet; MRI and nuclear medicine are chapters 06 and 07.

---

<a id="8-test-exam-items"></a>
## 8. Test-exam items

| item | statement | verdict | reason |
|---|---|---|---|
| 1.9 | The back projection algorithm is used for image reconstruction in CT imaging. | **Right** | slide 137; the sample solution for CT-2 says the same |
| 1.10 | CT gives higher detail in soft tissues in comparison to MRI. | **Wrong** | MRI has the better soft-tissue contrast; CT's strength is bone and high-contrast structures (slides 140 and 142) |

---

<a id="9-traps-and-true-false-drills"></a>
## 9. Traps and true/false drills

| statement | verdict | why |
|---|---|---|
| CT uses ultrasound to image slices. | **false** | X-rays and computer reconstruction (slide 127) |
| A single projection is enough to reconstruct a slice. | **false** | one line integral per detector, many unknowns |
| Back projection alone gives a sharp image. | **false** | it blurs; filtering is needed in practice `[book]` |
| The back projection algorithm is used in CT reconstruction. | **true** | slide 137 and the sample solution |
| Water has 0 HU. | **true** | definition, slide 139 |
| Air has 0 HU. | **false** | about −1000 |
| Bone has negative HU. | **false** | about +1000 |
| HU can be negative. | **true** | fat and lung are negative |
| A pixel is a 3D volume element. | **false** | pixel = 2D; voxel = 3D (slide 138) |
| Voxels are isotropic 1 mm cubes. | **false** | ~1 mm in plane, 2–10 mm slice thickness |
| Window level and width change the stored HU values. | **false** | they change the **display** mapping, not the data |
| Ring artefacts come from patient motion. | **false** | bad detector channels; motion causes streaks |
| Shading can come from incomplete projections. | **true** | slide 141 |
| Metal implants typically cause streaks. | **true** | slide 141 |
| CT has better soft-tissue contrast than MRI. | **false** | the reverse (test item 1.10) |
| CT exposes the patient to ionising radiation. | **true** | slide 142/143 |

---

<a id="10-one-page-recall-sheet"></a>
## 10. One-page recall sheet

- **CT:** X-ray tube + detector array rotate around the patient; fan beam; helical sweep with couch; ~70 cm opening; slices stacked to 3D (slides 127–135).
- **History:** Hounsfield, late 1960s (slide 128).
- **Components:** X-ray tube (heavy duty) · detector array (solid state, opposite) · slip ring · cooled ring · couch (slides 131–132, sample solution).
- **Projection:** X_i = ln(N₀/N_i) = Σ μⱼwⱼ (slide 137).
- **Back projection:** smear each shadow back; crossings brighter; many angles needed; mathematically tedious (slides 136–137).
- **Pixel:** 2D. **Voxel:** 3D, ~1 mm × 1 mm × 2–10 mm (slide 138).
- **HU:** (μ_tissue − μ_water)/μ_water × 1000; water 0, air ≈ −1000, fat ≈ −100, bone ≈ +1000 (slide 139).
- **Image quality:** high contrast (bone vs soft tissue, dense lesions) vs low contrast (liver lesions, grey/white matter) (slide 140).
- **Artefacts:** streaks (motion, metal, noise, failure) · rings/bands (detector) · shading (incomplete projections) (slide 141).
- **Pros/cons:** detail, fast rendering, filters, re-reconstruction; multiple reconstructions, detector/software cost, radiation (slide 142).
- **Exam:** 1.9 Right, 1.10 Wrong; components, back projection, HU, artefacts.

---

<a id="11-sources"></a>
## 11. Sources

- Read: `05/ME-WS2025-05-handout.pdf` **pages 1–18 only** (printed slides 126–143). Pages 19–44 (MRI) and 45–72 (nuclear medicine) were deliberately not used.
- CT block of `05/ME-WS2025-05-Exercises.pdf` + `…-Solutions.pdf`: 4 questions, all quoted above.
- `ME-WS2025-TestExam-Solutions.pdf`: items 1.9 and 1.10.
- **Verified numbers:** (0.19 − 0.20)/0.20 × 1000 = **−50 HU**; (0 − 0.20)/0.20 × 1000 = −1000; (0.40 − 0.20)/0.20 × 1000 = +1000.
- **Not on these pages, marked accordingly:** "filtered back projection" as a term (the deck says only "filters" on slide 142), window level/width as a topic (slip-139 figure + note 09), beam hardening and partial volume (slides list only streaks/rings/shading), and any dose numbers.
- Embeds: `ME05-slide12.png` (printed 137, line integral/back projection), `ME05-slide14.png` (printed 139, HU formula and scale), `ME05-slide16.png` (printed 141, artefacts).

**Related:** [ME Final Exam – Study Guide](exam-prep.md) · [04. Biomedical Signals, Ultrasound and X-ray](04-biomedical-signals-ultrasound-and-x-ray.md) · [06. Magnetic Resonance Imaging](06-magnetic-resonance-imaging.md)
