---
title: Medical Engineering Exam Prep
tags:
  - exams
  - medical-engineering
exam-date: 2026-02-04
exam-time: "16:00"
---

!!! info "Exam"
    📅 04 Feb · 🕐 16:00 · **50 points** · pass at half (**25** — the test exam prints **no pass mark**, so this is the usual convention, not a course statement)
    Three exercises: **15 + 25 + 10**, written answers.
    Schedule: [Exam Schedule](../exam-schedule.md)

<a id="exam-shape"></a>
## Exam shape

| exercise | what it is | points |
|---|---|---:|
| 1 "Across the lecture" | 20 right/wrong × 0.5 + 5 free text × 1 | **15** |
| 2 "Questions about a specific section" | 5–7 questions with sub-questions | **25** |
| 3 "Outline a scheme …" | a scheme, a filter, or a calculation | **10** |
| **total** | | **50** |

Printed timing hints in the solutions: 10 T/F ≈ 5–6 min · 4 free text ≈ 5 min · 2 section questions ≈ 10 min · 1 outline ≈ 5 min.

<a id="points-by-chapter-evidence-not-a-forecast"></a>
## Points by chapter — evidence, not a forecast

| chapter | test-exam items | printed points in the sample |
|---|---|---:|
| 01 Introduction and informatics | 1.1, 1.2, 1.11 | 2 |
| 02 HIS and classification | 1.3, 1.4, 1.12, 1.13 | 3 |
| 03 DRG and patient record | 1.5, 1.14, 2.1a–c | **6.5** |
| 04 Signals, US, X-ray | 1.6, 1.7, 1.8, 3.1 | 1.5 + 3.1 (≤10) |
| 05 CT | 1.9 | 0.5 |
| 06 MRI | 1.10 | 0.5 |
| 07 Nuclear medicine | — | 0 |
| 08 MeVisLab | — | 0 |
| 09 DICOM and windowing | 2.2a–c | **5** |
| 10 Postprocessing and filters | — | 0 |
| 11 Segmentation and morphometry | — | 0 |
| **sum of printed** | 19 | **19** + 3.1 |

The sample prints 19 points plus 3.1; the real paper is 50. **There is only one test exam and no past final** — do not read this table as a frequency analysis.

<a id="pass-strategy"></a>
## Pass strategy

<a id="tier-1-must-know-this-is-the-pass"></a>
### Tier 1 — must know (this is the pass)

- **Exercise 1 recall — 15 points across the whole course** (20 T/F + 5 free text): the cheapest points in the paper, because they come from every chapter and need one sentence each.
    - Learn: [3. Bemmel's six levels (the table to memorise)](01-introduction-to-medical-engineering-and-informatics.md#3-bemmel-s-six-levels-the-table-to-memorise) and [4. Classification vs nomenclature](02-hospital-information-systems-and-medical-classification.md#4-classification-vs-nomenclature)
    - Drill: [01.2 DTC stages](12-test-exam-and-question-bank.md#q0102) · [01.5 level 6](12-test-exam-and-question-bank.md#q0105) · [02.5 semantic triangle](12-test-exam-and-question-bank.md#q0205) · [02.7 nomenclature](12-test-exam-and-question-bank.md#q0207)
- **DRG** — the test exam's 5-point section question (2+2+1).
    - Learn: [5. The DRG section answer (test exam 2.1, 5 points)](03-drg-and-the-patient-record.md#5-the-drg-section-answer-test-exam-2-1-5-points) and [4. The two worked calculations (verified by recomputation)](03-drg-and-the-patient-record.md#4-the-two-worked-calculations-verified-by-recomputation)
    - Drill: [03.1 main idea](12-test-exam-and-question-bank.md#q0301) · [03.3 CM vs CMI](12-test-exam-and-question-bank.md#q0303) · [03.5 cost 4 500 €](12-test-exam-and-question-bank.md#q0305) · [03.7 profit 100 000 €](12-test-exam-and-question-bank.md#q0307)
- **Windowing and DICOM** — the other printed section question (2+1+2).
    - Learn: [4. Windowing, worked](09-dicom-and-image-visualization.md#4-windowing-worked) and [5. The int8 maximum (test-exam 2.2c)](09-dicom-and-image-visualization.md#5-the-int8-maximum-test-exam-2-2c)
    - Drill: [09.5 uint8](12-test-exam-and-question-bank.md#q0905) · [09.6 negative needs int](12-test-exam-and-question-bank.md#q0906) · [09.8 RoI → level/window](12-test-exam-and-question-bank.md#q0908)

<a id="tier-2-the-imaging-block-fills-exercise-2"></a>
### Tier 2 — the imaging block (fills Exercise 2)

- **CT** — components, Hounsfield units, artefacts.
    - Learn: [4. Hounsfield units](05-computed-tomography.md#4-hounsfield-units)
    - Drill: [05.1 components](12-test-exam-and-question-bank.md#q0501) · [05.2 back projection (Right)](12-test-exam-and-question-bank.md#q0502) · [05.3 Hounsfield](12-test-exam-and-question-bank.md#q0503)
- **MRI** — the "why gradients give resolution" answer is the examinable core.
    - Learn: [5. Why gradient coils give spatial resolution (the 2-point answer)](06-magnetic-resonance-imaging.md#5-why-gradient-coils-give-spatial-resolution-the-2-point-answer)
    - Drill: [06.1 oxygen myth (Wrong)](12-test-exam-and-question-bank.md#q0601) · [06.4 components](12-test-exam-and-question-bank.md#q0604) · [06.6 spatial resolution](12-test-exam-and-question-bank.md#q0606)
- **Biosignals** — the 10-point outline (test 3.1).
    - Learn: [6. The four stages (test exam 3.1)](04-biomedical-signals-ultrasound-and-x-ray.md#6-the-four-stages-test-exam-3-1) and [4. ADC worked example (verified by recomputation)](04-biomedical-signals-ultrasound-and-x-ray.md#4-adc-worked-example-verified-by-recomputation)
    - Drill: [04.2 first stage](12-test-exam-and-question-bank.md#q0402) · [04.3 ADC steps](12-test-exam-and-question-bank.md#q0403) · [04.4 A-scan (Wrong)](12-test-exam-and-question-bank.md#q0404)

<a id="tier-3-the-long-tail-exercise-3-candidates"></a>
### Tier 3 — the long tail (Exercise 3 candidates)

- **Nuclear medicine** — gamma camera and annihilation.
    - Learn: [5. Annihilation in PET (the 2-step answer)](07-nuclear-medicine.md#5-annihilation-in-pet-the-2-step-answer)
    - Drill: [07.1 three techniques](12-test-exam-and-question-bank.md#q0701) · [07.4 camera components](12-test-exam-and-question-bank.md#q0704) · [07.6 annihilation](12-test-exam-and-question-bank.md#q0706)
- **MeVisLab** — module colours and connection types.
    - Learn: [3. Networks](08-mevislab-and-medical-image-data.md#3-networks)
    - Drill: [08.1 ML vs macro](12-test-exam-and-question-bank.md#q0801) · [08.2 connection types](12-test-exam-and-question-bank.md#q0802) · [08.6 SoCalculator](12-test-exam-and-question-bank.md#q0806)
- **Filters and transformations** — the most likely 10-point calculation.
    - Learn: [4. Filter table](10-postprocessing-transformation-and-filters.md#4-filter-table) and [5. Worked convolution (Exercise-3 style)](10-postprocessing-transformation-and-filters.md#5-worked-convolution-exercise-3-style)
    - Drill: [10.3 reverse mapping](12-test-exam-and-question-bank.md#q1003) · [10.4 scaling matrix](12-test-exam-and-question-bank.md#q1004) · [10.7 Sobel is not smoothing](12-test-exam-and-question-bank.md#q1007)
- **Segmentation** — dilation matrix and Dice.
    - Learn: [3. Morphology, worked](11-segmentation-and-morphometry.md#3-morphology-worked) and [4. The Dice coefficient, worked](11-segmentation-and-morphometry.md#4-the-dice-coefficient-worked)
    - Drill: [11.3 erosion = AND](12-test-exam-and-question-bank.md#q1103) · [11.4 dilation result](12-test-exam-and-question-bank.md#q1104) · [11.5 8-chain disadvantage](12-test-exam-and-question-bank.md#q1105)

<a id="deprioritise-nothing-entirely"></a>
### Deprioritise — nothing entirely

Every chapter carries Exercise-1 items. The ones with the **fewest exercises and no test-exam item** are **11 Segmentation (5 questions)**, **05 CT (4)**, **07 Nuclear medicine (6)** and **08 MeVisLab (7)** — they are still the best candidates for the 10-point Exercise 3 (morphology, Hounsfield, annihilation, a network sketch), so learn their one calculation each rather than skipping them.

<a id="three-traps-that-cost-easy-points"></a>
### Three traps that cost easy points

1. **Numbering.** Folder numbers, script sections (2.x–5.x) and the ME-00 topic list (1–11) disagree: folder `06` holds week-07 files, and topic 1 is script §2. Always navigate by file and page, never by "chapter 7".
2. **"Sample solution" is not "exam answer".** The exercise sheets and the test exam have lecturer solutions; there is **no final-exam key**, no past final and no marked paper. Anything else — including these notes — is derived.
3. **Windowing and int8.** Window/level change the **display only** (never the stored values), and the maximum of **int8 is 127**, not 255 (255 is uint8). Both were test-exam points.

<a id="7-day-plan"></a>
### 7-day plan

| day | chapters | drill |
|---|---|---|
| 1 | 01, 02 | `^q0101`–`^q0108`, `^q0201`–`^q0210` |
| 2 | 03 DRG (both calculations) | `^q0301`–`^q0310` |
| 3 | 04, 05 | `^q0401`–`^q0407`, `^q0501`–`^q0504` |
| 4 | 06, 07 | `^q0601`–`^q0607`, `^q0701`–`^q0706` |
| 5 | 08, 09 | `^q0801`–`^q0807`, `^q0901`–`^q0908` |
| 6 | 10, 11 | `^q1001`–`^q1007`, `^q1101`–`^q1105` |
| 7 | all | **Mock A under time**, then the wrong items + the 21 test-exam items |

Mocks A, B and C live in §8 of the question bank; each sums to 50 (15 + 25 + 10).

<a id="question-bank-shortcuts"></a>
## Question-bank shortcuts

The 79 distinct exercise questions with the lecturer's sample answers are in [4. Question bank (79 exercise questions)](12-test-exam-and-question-bank.md#4-question-bank-79-exercise-questions):

[01 Introduction (8)](12-test-exam-and-question-bank.md#4-1-chapter-01-introduction-week-1-8-questions) · [02 HIS (10)](12-test-exam-and-question-bank.md#4-2-chapter-02-his-and-classification-week-2-10-questions) · [03 DRG (10)](12-test-exam-and-question-bank.md#4-3-chapter-03-drg-and-the-patient-record-week-3-10-questions) · [04 Signals (7)](12-test-exam-and-question-bank.md#4-4-chapter-04-signals-ultrasound-x-ray-week-4-7-questions) · [05 CT (4)](12-test-exam-and-question-bank.md#4-5-chapter-05-ct-week-5-ct-block-4-questions) · [06 MRI (7)](12-test-exam-and-question-bank.md#4-6-chapter-06-mri-week-5-mri-block-7-questions) · [07 Nuclear (6)](12-test-exam-and-question-bank.md#4-7-chapter-07-nuclear-medicine-week-5-nm-block-6-questions) · [08 MeVisLab (7)](12-test-exam-and-question-bank.md#4-8-chapter-08-mevislab-week-7-7-questions) · [09 DICOM (8)](12-test-exam-and-question-bank.md#4-9-chapter-09-dicom-and-windowing-week-8-8-questions) · [10 Filters (7)](12-test-exam-and-question-bank.md#4-10-chapter-10-postprocessing-and-filters-week-9-7-questions) · [11 Segmentation (5)](12-test-exam-and-question-bank.md#4-11-chapter-11-segmentation-week-10-5-questions)

<a id="resources"></a>
## Resources

- **Handouts:** one per folder — `01/ME-WS2025-01-Handout.pdf` · `02/…-02-handout.pdf` · `03/…-03-handout.pdf` · `04/…-04-handout.pdf` · `05/…-05-handout.pdf` (CT pp. 1–18, MRI 19–44, nuclear 45–72) · `06/…-07-handout.pdf` · `07/…-08-handout.pdf` · `08/…-09-handout.pdf` · `09/…-10-handout.pdf`
- **Exercises + sample solutions:** the same nine folders, `…-Exercises.pdf` and `…-Solutions.pdf`
- **Exam material:** `ME-WS2025-TestExam.pdf` (3 pp) and `ME-WS2025-TestExam-Solutions.pdf` (5 pp) — the only exam artefact
- **Organisation:** `ME-00-handout.pdf` (11 topics, 11-week calendar)
- **Legacy drafts:** none present in this folder (no `Ch1.md`), so none is linked

<a id="chapter-notes"></a>
## Chapter notes

[01. Introduction to Medical Engineering and Informatics](01-introduction-to-medical-engineering-and-informatics.md) · [02. Hospital Information Systems and Medical Classification](02-hospital-information-systems-and-medical-classification.md) · [03. DRG and the Patient Record](03-drg-and-the-patient-record.md) · [04. Biomedical Signals, Ultrasound and X-ray](04-biomedical-signals-ultrasound-and-x-ray.md) · [05. Computed Tomography](05-computed-tomography.md) · [06. Magnetic Resonance Imaging](06-magnetic-resonance-imaging.md) · [07. Nuclear Medicine](07-nuclear-medicine.md) · [08. MeVisLab and Medical Image Data](08-mevislab-and-medical-image-data.md) · [09. DICOM and Image Visualization](09-dicom-and-image-visualization.md) · [10. Postprocessing, Transformation and Filters](10-postprocessing-transformation-and-filters.md) · [11. Segmentation and Morphometry](11-segmentation-and-morphometry.md) · [12. Test Exam and Question Bank](12-test-exam-and-question-bank.md)

**Related:** [12. Test Exam and Question Bank](12-test-exam-and-question-bank.md)
