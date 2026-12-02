> **Scope:** DICOM as a standard and as a file (header + pixel data); why a DICOM series is not a photo; image size, spacing and measurement; data types, intensity ranges and overflow; window/level, the transfer function and the LUT; the int8 maximum.
>
> **Sources:** `07/ME-WS2025-08-handout.pdf` (12 pages, printed slides 213–224 = script 5.2b–5.2d), `07/ME-WS2025-08-Exercises.pdf` + `…-Solutions.pdf` (8 questions), and **test-exam question 2.2** with its solution (2 + 1 + 2 points).
>
> **Exam weight:** **test-exam question 2.2 is windowing, 5 points** (why window/level · what you need for a good level · max intensity of int8). This chapter is one of the two section questions printed in the test exam — high priority.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| topic | slides (printed) |
|---|---|
| DICOM definition, header vs image data | 214 |
| DirectDicomImport, why Photoshop fails | 215 |
| image properties: Info, memory, voxel size | 217–218 |
| int vs uint, overflow artefacts | 220–221 |
| level/windowing, IntervalThres + DisplayLUT | 223 |
| examples with three different windows | 224 |

> **Numbering note, said once:** script **5.2b–5.2d**, `ME-00` topic **8** (image analysis, lab part). Printed slide = **PDF page + 212** for p ≥ 2 (p. 1 is the section title).

> **The one sentence this chapter is built on:** a DICOM file is a photograph with a passport — the pixels are useless without the header that says how to read them and the window that says how to show them.

---

<a id="1-definitions"></a>
## 1. Definitions

<a id="1-1-dicom-slide-214"></a>
### 1.1 DICOM (slide 214)

> **DICOM** = **Digital Imaging and Communications in Medicine**, developed by the **National Electrical Manufacturers Association (NEMA)** together with the **American College of Radiology (ACR)**. It covers most image formats for all of medicine and is a **specification for messaging and communication between imaging machines**.

<a id="1-2-header-and-pixel-data-slide-214"></a>
### 1.2 Header and pixel data (slide 214)

> A single DICOM file contains:
> - a **header** — information about the patient's name, the type of scan, image dimensions, etc.;
> - **image data** — in compressed (bitmap) or uncompressed form (JPEG, GIF …).

**What the header actually holds** (the dump on slide 214): SOP instance UID, study/series/acquisition dates, study time, accession number, **modality (CT)**, manufacturer, institution, referring physician, study description, patient name/ID/birth date/sex, slice thickness, and many more tags.

<a id="1-3-spacing-slides-217-and-the-week-8-sample-solution"></a>
### 1.3 Spacing (slides 217, and the week-8 sample solution)

> The **voxel size** is the physical size of a voxel.

The week-8 solution is more precise: **the DICOM header includes the pixel size in [mm]** — which is exactly why distance and volume can be computed from a DICOM series at all.

<a id="1-4-window-width-and-window-level-slide-223-test-exam-2-2"></a>
### 1.4 Window width and window level (slide 223; test-exam 2.2)

The course defines them through the **transfer function**: the stored image covers a large intensity range (the test solution uses **[0–4095]**, i.e. 12 bit), but the monitor can show only **[0–255]**. A transfer function maps one to the other, and its two parameters are:

- **window level (centre)** — the intensity placed in the middle of the displayed range;
- **window width** — how many intensity units the displayed range covers.

<a id="1-5-lut-slide-223"></a>
### 1.5 LUT (slide 223)

> **LUT = lookup table**: the table that maps each stored intensity to a displayed grey value (or colour). `DisplayLUT` shows the table as a curve; `IntervalThres` sets the interval, i.e. window and level.

<a id="1-6-overflow-slides-220221"></a>
### 1.6 Overflow (slides 220–221)

> Using the wrong image type can lead to **overflow** artefacts; in medical data these artefacts can cause diagnostic errors.

Week-8 sample solution: overflow happens when the values of the image **exceed the range of the given data type** — e.g. the value **256 cannot be represented by 8 bit**.

---

<a id="2-intuition-and-analogies"></a>
## 2. Intuition and analogies

| concept | analogy |
|---|---|
| DICOM header | the passport of the image: who, when, with which device, in which geometry |
| pixel data | the photograph itself |
| spacing | the scale bar printed on a map |
| window level | brightness: which grey level is "middle grey" |
| window width | contrast: how many grey levels the screen can show |
| narrow window | looking through a keyhole — high contrast, but only a small range |
| LUT | the paint chart that turns numbers into shades |
| overflow | pouring 300 ml into a 255 ml cup |

---

<a id="3-the-dicom-file"></a>
## 3. The DICOM file

```
┌───────────────────────────────────────────────────────────────┐
│                        DICOM FILE                             │
├───────────────────────────────────────────────────────────────┤
│  HEADER (metadata, tag → value)                               │
│   • patient name / ID / birth date / sex                      │
│   • modality (CT, MR, …), manufacturer, institution           │
│   • rows × columns, number of frames                          │
│   • pixel spacing [mm], slice thickness [mm]                  │
│   • bits allocated / stored, pixel representation (int/uint)  │
│   • rescale slope / intercept (stored values → HU)            │
├───────────────────────────────────────────────────────────────┤
│  PIXEL DATA  (raw or compressed bitmap)                       │
└───────────────────────────────────────────────────────────────┘
                    │
                    ▼
        DICOM importer (MeVisLab: DirectDicomImport)
                    │  reads header + stacks slices
                    ▼
        viewer: View2D (slice) · LUT (window/level) · 3D
```

![ME09-slide2.png](attachments/ME09-slide2.png)
*Printed slide 214 (PDF p. 2): the definition and a real header dump — note `Modality: CT`, the patient name and `SliceThickness: 7.5 mm`.*

**Why a series cannot be opened like a photo (week-8 sample solution):**

- standard applications **cannot handle 3D datasets**;
- sorting and stacking the slices requires **reading the DICOM header** — the file name carries no reliable slice order.

That is why MeVisLab has a dedicated **`DirectDicomImport`** module (slide 215) instead of a generic image loader.

---

<a id="4-windowing-worked"></a>
## 4. Windowing, worked

<a id="4-1-the-mapping"></a>
### 4.1 The mapping

The slides describe a **step-wise linear transfer function** parameterised by level L and width W (slide 223). The standard formulation — and the one used below — is:

```
lower = L − W/2
upper = L + W/2

grey(HU) = 0                              if HU ≤ lower
         = 255                            if HU ≥ upper
         = 255 · (HU − lower) / W         otherwise
```

Everything below the window is **black**, everything above is **white**, and the window itself is stretched linearly over the 256 display levels. Narrowing W increases contrast; moving L shifts which tissue is mid-grey.

<a id="4-2-example-ct-volume-hu-1000-3000-soft-tissue-window"></a>
### 4.2 Example: CT volume, HU −1000 … +3000, soft-tissue window

Take a 16-bit CT volume (stored range −1000 … +3000 HU) and display it with **level L = 40 HU**, **width W = 400 HU**:

```
lower = 40 − 200 = −160 HU
upper = 40 + 200 =  240 HU

HU = 40   →  255 · (40 − (−160)) / 400 = 255 · 200/400 = 127.5  ≈ 128
HU = 0    →  255 · 160/400 = 102
HU = −1000 → below −160 → 0
HU = 3000 → above 240  → 255
```

**Verified by recomputation** (python): `255*(40-(-160))/400 = 127.5`; `255*160/400 = 102`; values outside `[−160, 240]` clamp to 0 and 255.

The slide-223 DisplayLUT curve is exactly this shape: a ramp with a flat top — the "step-wise linear" function of the test-exam solution.

<a id="4-3-why-the-test-solution-mentions-04095-and-not-hu"></a>
### 4.3 Why the test solution mentions [0–4095] and not HU

The test solution describes the **stored** intensity range of CT images as **[0–4095]** (12 bit unsigned), which the monitor reduces to **[0–255]**. In practice the stored values are converted to Hounsfield units by a rescale slope/intercept from the header `[book]`. Both descriptions are the same idea: a large range compressed onto 8-bit display; in an exam answer, quote the solution's numbers.

![ME09-slide11.png](attachments/ME09-slide11.png)
*Printed slide 223 (PDF p. 11): the level/windowing exercise and the DisplayLUT curve (ramp + plateau).*

![ME09-slide12.png](attachments/ME09-slide12.png)
*Printed slide 224 (PDF p. 12): the same slice with three different windows (lung, soft tissue, bone) and the corresponding transfer functions.*

---

<a id="5-the-int8-maximum-test-exam-2-2c"></a>
## 5. The int8 maximum (test-exam 2.2c)

> **Answer: 127.** `int8` is a **signed** 8-bit type, so it stores **−128 … +127**. 255 is the maximum of **`uint8`**, not of `int8`.

**Verified by recomputation:** the 8-bit two's-complement range is −128 … 127 (python: `max(range(-128, 128)) = 127`).

---

<a id="6-all-8-week-8-exercises-with-the-sample-solutions"></a>
## 6. All 8 week-8 exercises with the sample solutions

**E1. "Name the two components of a DICOM file!"**
> **Sample solution:** DICOM header · RAW image data.

**E2. "Why is it not possible to import a series of DICOM files in standard image processing applications (e.g. Photoshop)?"**
> **Sample solution:** standard applications are not able to handle 3D datasets · sorting and stacking require reading the DICOM header information.

**E3. "Calculate the size of an image with 40 slices and an in-slice resolution of 512 × 512 pixel stored as type UINT8."**
> **Sample solution:** 40 × 512 × 512 × 8 bit = 10 × 1024 × 1024 × 1 byte = **10 MB** (strictly 10 MiB).

**E4. "Why is it possible to calculate the distance and volume in medical image data?"**
> **Sample solution:** the DICOM header includes the information about the pixel size in [mm].

**E5. "Which datatype is needed if the intensity range of an image is 0 to 255?"**
> **Sample solution:** **uint8**.

**E6. "Right or Wrong? To represent negative values of an image you have to use a uint datatype."**
> **Sample solution:** **Wrong** — you need an **int** datatype.

**E7. "Explain the overflow artifact!"**
> **Sample solution:** it happens if the values of the image exceed the range of the given datatype · e.g. the value 256 cannot be represented by only 8 bit (uint8).

**E8. "Explain how to identify the correct settings for level-windowing if the intensity values of the structure of interest are unknown!"**
> **Sample solution:** draw a **region of interest (RoI)** around the structure · calculate the **mean** intensity of that RoI → **level** · calculate the **standard deviation** of the intensities in that RoI → **window** (±).

---

<a id="7-test-exam-question-2-2-answered"></a>
## 7. Test-exam question 2.2, answered

**(a) Why do we need window-leveling? [2 pts]**
> **Sample solution:** CT images can have an intensity range of **[0–4095]**, but the monitor hardware is only able to display **[0–255]**. Therefore a **transfer function** is needed. To adjust this step-wise linear function the two parameters **window and level** have to be adjusted.

**(b) Which information do we need for a good level value? [1 pt]**
> **Sample solution:** the adjustment is related to the intensities of the anatomical structure. To get a good level value the **mean intensity of the anatomical structure** should be measured or known.

**(c) What is the maximum intensity that can be stored in an int8 image? [2 pts]**
> **Sample solution:** an image of datatype int8 can store the intensities **[-128 to 127]** — maximum **127**.

**Full-mark version of (a):** add the mapping itself — below the window black, above it white, inside it a linear ramp of width W centred on L; narrowing W raises contrast, shifting L changes which tissue is mid-grey.

---

<a id="8-traps-and-true-false-drills"></a>
## 8. Traps and true/false drills

| statement | verdict | why |
|---|---|---|
| DICOM is only a pixel format. | **false** | it is a standard with header, pixel data and communication rules (slide 214) |
| A DICOM file contains a header and image data. | **true** | slide 214 |
| The patient's name is stored in the pixel data. | **false** | in the header |
| A DICOM series can be opened like a folder of JPEGs. | **false** | 3D stacking needs the header (sample solution) |
| Pixel spacing is needed to measure distance and volume. | **true** | header pixel size in mm |
| Window level and width change the stored pixel values. | **false** | they change the **display** mapping only |
| A larger window width increases contrast. | **false** | a **narrower** window gives higher contrast |
| Window level sets the centre of the displayed range. | **true** | level = centre, width = range |
| The monitor can display 4096 grey levels. | **false** | 8 bit = 0…255 (test solution) |
| int8 stores values up to 255. | **false** | up to **127**; 255 is uint8 |
| uint8 stores 0…255. | **true** | week-8 solution |
| Negative values require uint. | **false** | they require int |
| Overflow means values exceed the datatype's range. | **true** | 256 in uint8 |
| The LUT maps intensities to displayed grey values. | **true** | DisplayLUT |
| A region of interest gives the mean (level) and standard deviation (window). | **true** | week-8 solution |

---

<a id="9-one-page-recall-sheet"></a>
## 9. One-page recall sheet

- **DICOM:** Digital Imaging and Communications in Medicine; NEMA + ACR; header + image data; messaging standard (slide 214).
- **Header:** patient, modality, dimensions, **pixel spacing [mm]**, slice thickness, bit depth, rescale (slide 214; sample solution).
- **Why an importer:** standard software cannot stack 3D; ordering needs the header (slide 215).
- **Size:** slices × rows × columns × bytes/type; 40×512×512 uint8 = 10 MiB.
- **Spacing:** physical voxel size from the header → distance and volume.
- **Datatypes:** uint8 0…255 · int8 −128…**127** · int16/uint16 (overflow when values exceed the range).
- **Windowing:** lower = L − W/2, upper = L + W/2; black below, white above, linear inside; level = brightness centre, width = contrast (slide 223; test 2.2).
- **LUT:** intensity → grey table; `IntervalThres` sets window/level, `DisplayLUT` shows the curve.
- **Choosing a window:** RoI → mean = level, std = window (week-8 solution).
- **Exam:** 2.2 a (why, 2 pts) · b (mean intensity, 1 pt) · c (127, 2 pts).

---

<a id="10-sources"></a>
## 10. Sources

- Read in full: `07/ME-WS2025-08-handout.pdf` (12 pages; printed slides 213–224), `07/ME-WS2025-08-Exercises.pdf` (8 questions) and `…-Solutions.pdf` (2 pages), and test-exam question 2.2 with its solution.
- **Verified numbers:** `255 · (40 − (−160)) / 400 = 127.5` (≈ 128); `255 · 160/400 = 102`; clamping at 0/255 outside the window; int8 range −128…127.
- **The window/level formula is the standard linear mapping** — the slides describe the transfer function only qualitatively ("step-wise linear", slide 223) and the test solution gives the concept, not the formula. It is consistent with the DisplayLUT curve on slide 223.
- **`[book]`:** the rescale slope/intercept that converts stored values to Hounsfield units; the header field list beyond the dump shown on slide 214.
- **Not on these pages:** multi-planar reconstruction (MPR) — the handout does not cover it, so it is not included.
- Embeds: `ME09-slide2.png` (printed 214, DICOM definition + header), `ME09-slide11.png` (printed 223, level/windowing + LUT curve), `ME09-slide12.png` (printed 224, three windows on one slice).

**Related:** [ME Final Exam – Study Guide](exam-prep.md) · [08. MeVisLab and Medical Image Data](08-mevislab-and-medical-image-data.md) · [10. Postprocessing, Transformation and Filters](10-postprocessing-transformation-and-filters.md)
