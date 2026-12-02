> **Scope:** an index and question bank of **the only exam artefact** plus every weekly exercise question, with the lecturer's sample answers.
>
> **Sources:** `ME-WS2025-TestExam.pdf` (3 pp) + `ME-WS2025-TestExam-Solutions.pdf` (5 pp), the nine exercise sheets in `01`–`09` and their nine solution PDFs, `ME-00-handout.pdf`, and the chapter notes [01](01-introduction-to-medical-engineering-and-informatics.md)–[11](11-segmentation-and-morphometry.md).
>
> **Hard fact:** there is **exactly ONE test exam and NO past final exam**. The weekly exercises and the test exam come with **sample solutions from the lecturer** — those are the only authoritative answers in this course. Everything else in this note is derived and marked as such.

---

<a id="0-how-to-read-this-note"></a>
## 0. How to read this note

- **Master table** → what exam material exists (very little).
- **Blueprint** → the fixed 50-point structure, with the timing hints printed in the solutions.
- **Coverage** → which chapter each exercise and test item belongs to.
- **Question bank** → 79 exercise questions, one bold line each with a block ID, then the sample answer as a quote.
- **Walkthrough** → all 21 test-exam items with their points.
- **Mocks / plan / formulas** → practice and last-week revision.

---

<a id="1-master-table-of-the-exam-artefacts"></a>
## 1. Master table of the exam artefacts

| file | what it contains | points | sample solutions |
|---|---|---:|---|
| `ME-WS2025-TestExam.pdf` | 3 pages: blueprint, 10 right/wrong, 4 free text, 2.1 (DRG, 3 sub-questions), 2.2 (windowing, 3 sub-questions), 3.1 (outline) | printed per item (5 + 4 + 5 + 5 = 19 + 3.1) | **yes** |
| `ME-WS2025-TestExam-Solutions.pdf` | the same items with verdicts, answers, points **and timing hints** | 2.1 = 2+2+1 · 2.2 = 2+1+2 | — |
| `01/…-01-Exercises.pdf` … `09/…-10-Exercises.pdf` | 9 weekly sheets, **79 questions** | none printed | **yes** (9 solution PDFs) |
| `ME-00-handout.pdf` | 11-topic list and the 11-week calendar | — | — |

**There is no `Final` folder, no exam from a previous semester and no answer key for the final.** Do not expect one; the final is not published.

---

<a id="2-the-exam-blueprint-from-me-ws2025-testexam-pdf-p-1"></a>
## 2. The exam blueprint (from `ME-WS2025-TestExam.pdf` p. 1)

| exercise | structure | points |
|---|---|---:|
| 1 "Across the lecture" | 25 questions: **20 right/wrong × 0.5** + **5 free text × 1** | **15** |
| 2 "Questions about a specific section" | 5–7 questions, each with sub-questions | **25** |
| 3 "Outline a scheme …" | outline a scheme/filter **or** make a calculation | **10** |
| **total** | | **50** |

**Timing hints printed in the solution PDF** (use them to budget the 60 minutes `[assumed 60 min — the test exam prints no duration]`):

| part | hint |
|---|---|
| Exercise 1, first 10 T/F | **5–6 min** |
| Exercise 1, free text (4 items) | **ca. 5 min** |
| Exercise 2, 2 questions | **10 min** |
| Exercise 3, 1 outline | **5 min** |

The hints cover about 25–26 minutes for ~21 items — the real paper is longer, so expect roughly double.

---

<a id="3-topic-coverage"></a>
## 3. Topic coverage

| chapter | exercise questions | test-exam items | likely weight in the final | must-know |
|---|---:|---|---|---|
| 01 Introduction and informatics | 8 | 1.1, 1.2, 1.11 | Exercise 1 | **high** |
| 02 HIS and classification | 10 | 1.3, 1.4, 1.12, 1.13 | Exercise 1 + possible Ex 2 | **high** |
| 03 DRG and patient record | 10 | 1.5, 1.14, 2.1a–c | **Exercise 2 (printed!)** | **critical** |
| 04 Signals, US, X-ray | 7 | 1.6, 1.7, 1.8, 3.1 | **Exercise 3 (printed!)** | **critical** |
| 05 CT | 4 | 1.9 | Exercise 1 + possible Ex 2 | high |
| 06 MRI | 7 | 1.10 | Exercise 1 + possible Ex 2 | high |
| 07 Nuclear medicine | 6 | — | Exercise 1 only (possible) | medium |
| 08 MeVisLab | 7 | — | Exercise 1 only (possible) | medium |
| 09 DICOM and windowing | 8 | 2.2a–c | **Exercise 2 (printed!)** | **critical** |
| 10 Postprocessing and filters | 7 | — | **Exercise 3 candidate** | high |
| 11 Segmentation and morphometry | 5 | — | **Exercise 3 candidate** | high |

**Read this as evidence, not as a forecast:** the test exam is one example. It shows the *shape* (Ex 2 = DRG + windowing, Ex 3 = biosignals) but every chapter is examinable in Exercise 1.

---

<a id="4-question-bank-79-exercise-questions"></a>
## 4. Question bank (79 exercise questions)

Answers are the lecturer's **sample solutions**, quoted; where the PDF gives no answer, that is stated.

<a id="4-1-chapter-01-introduction-week-1-8-questions"></a>
### 4.1 Chapter 01 — Introduction (week 1, 8 questions)

<a id="q0101"></a>
**01.1 — Right or wrong? Evidence-based Medicine integrates clinical experience and patient values with the best available research information.** *— week 1*

> **Answer.** Right.

<a id="q0102"></a>
**01.2 — Name the three stages of the Diagnosis-Therapeutic Cycle.** *— week 1*

> **Answer.** Observation · Diagnosis · Therapy.

<a id="q0103"></a>
**01.3 — What is the relation between data, information and knowledge in a clinical context?** *— week 1*

> **Answer.** Data is acquired from a patient or by a process · information is the result of the interpretation of the data, influenced by the knowledge · knowledge is the result of analysing and processing the information (generally a result of human thinking).

<a id="q0104"></a>
**01.4 — Sort the examples by dependency on human involvement (levels 1–3): radiation dosage from manual plans; PACS; transmission of radiological images.** *— week 1*

> **Answer.** (lvl 1) transmission of radiological images · (lvl 2) PACS · (lvl 3) computation of radiation dosage.

<a id="q0105"></a>
**01.5 — Name level 6 of the systematization of computer applications.** *— week 1*

> **Answer.** Level 6: Research and Development.

<a id="q0106"></a>
**01.6 — Name the two meanings of accuracy.** *— week 1*

> **Answer.** Correctness (correct entry, systematic and statistical error) · Conformity (conform entry, standards/classification systems).

<a id="q0107"></a>
**01.7 — Right or wrong? "Coding limits the way of expressing, but it enforces standardization of terminology."** *— week 1*

> **Answer.** Right.

<a id="q0108"></a>
**01.8 — Name the main problem of using free text in a patient record.** *— week 1*

> **Answer.** No standardisation → computer processing is difficult.

<a id="4-2-chapter-02-his-and-classification-week-2-10-questions"></a>
### 4.2 Chapter 02 — HIS and classification (week 2, 10 questions)

<a id="q0201"></a>
**02.1 — Describe the difference between an Information Processing System and a Process Control System.** *— week 2*

> **Answer.** IPS: provides the clinician with data for decision making · PCS: automatically controls activities by using senses and adjusting process parameters.

<a id="q0202"></a>
**02.2 — Name the two types of error checking in an IPS.** *— week 2*

> **Answer.** Syntactic error checking · semantic error checking.

<a id="q0203"></a>
**02.3 — Name three typical examples for data processing in an IPS.** *— week 2*

> **Answer.** Data sorting · data storage and retrieval · computations · data transformation · data presentation (any three).

<a id="q0204"></a>
**02.4 — Describe the aspect "integrity and consistency control" of the DBMS in a hospital.** *— week 2*

> **Answer.** Data has to be stored correctly (by formalisms), e.g. codes with syntactic error checking; a number of rules are defined that should be fulfilled.

<a id="q0205"></a>
**02.5 — Right or Wrong? In the semantic triangle the "Term" is a concrete description of the object.** *— week 2*

> **Answer.** **Wrong** — the term (symbol) is a designation by a linguistic expression of a concept or an object (e.g. D-O-G).

<a id="q0206"></a>
**02.6 — Name three requirements for a classification.** *— week 2*

> **Answer.** Domain completeness · non-overlapping classes (mutual exclusiveness) · suitable for its purpose · homogeneous ordering (one principle per level) · clear criteria for class boundaries.

<a id="q0207"></a>
**02.7 — Right or Wrong? In a nomenclature the user is free to combine codes.** *— week 2*

> **Answer.** **Right** — but sometimes according to specific rules to form complex concepts.

<a id="q0208"></a>
**02.8 — Describe the two solutions for the coding problem.** *— week 2*

> **Answer.** Morpho-semantic analysis of the input (decompose words, group similar stems, find the index) · thesaurus analysis of the input (find synonyms in the classification).

<a id="q0209"></a>
**02.9 — What is the ICD-10?** *— week 2*

> **Answer.** International Classification of Diseases, revision 10; a classification system maintained by the World Health Organization (WHO).

<a id="q0210"></a>
**02.10 — Where can we find Medical Subject Headings (MeSH)?** *— week 2*

> **Answer.** Keywords in scientific papers (maintained by the NLM, used to index MEDLINE — added from the slides).

<a id="4-3-chapter-03-drg-and-the-patient-record-week-3-10-questions"></a>
### 4.3 Chapter 03 — DRG and the patient record (week 3, 10 questions)

<a id="q0301"></a>
**03.1 — What is the main idea of Diagnosis Related Groups?** *— week 3*

> **Answer.** Patients within each group (category) are clinically similar and are expected to use the same level of hospital resources.

<a id="q0302"></a>
**03.2 — What are the main goals of introducing a DRG system?** *— week 3*

> **Answer.** Increasing the transparency of the performance of each unit · quality management · containing the costs in the health system.

<a id="q0303"></a>
**03.3 — Right or wrong? The Case Mix of a hospital is the average DRG relative weight for all treated patients.** *— week 3*

> **Answer.** **Wrong** — CMI is the average; CM is the sum of all weights.

<a id="q0304"></a>
**03.4 — Name the two classification systems used for DRG grouping in Germany.** *— week 3*

> **Answer.** ICD-10 (International Classification of Diseases) and OPS (Operation and Procedures).

<a id="q0305"></a>
**03.5 — A patient is classified as G23C with relative weight 1.5. Calculate the costs with a base rate of 3 000.00 EUR.** *— week 3*

> **Answer.** 1.5 × 3 000.00 = **4 500.00 EUR**.

<a id="q0306"></a>
**03.6 — Right or wrong: between the lower and upper LOS bound the hospital gets the same money irrespective of the actual LOS.** *— week 3*

> **Answer.** Right — only outside the bounds does the hospital earn more or less.

<a id="q0307"></a>
**03.7 — Radiology has real costs of 200 000.00 EUR for 50 patients and a CMI of 2.0. Calculate the profit (base rate 3 000.00 EUR).** *— week 3*

> **Answer.** 50 × 2.0 × 3 000.00 = 300 000.00 EUR revenue; profit = 300 000.00 − 200 000.00 = **100 000.00 EUR**.

<a id="q0308"></a>
**03.8 — Name the three structures of medical records.** *— week 3*

> **Answer.** Time-oriented · source-oriented · problem-oriented.

<a id="q0309"></a>
**03.9 — Name the four parts of SOAP.** *— week 3*

> **Answer.** Subjective · Objective · Assessment · Plan.

<a id="q0310"></a>
**03.10 — Name three ways of using the patient record today.** *— week 3*

> **Answer.** Supporting patient care · a legal report of medical actions · supporting research · educating clinicians · healthcare management and services (any three).

<a id="4-4-chapter-04-signals-ultrasound-x-ray-week-4-7-questions"></a>
### 4.4 Chapter 04 — Signals, ultrasound, X-ray (week 4, 7 questions)

<a id="q0401"></a>
**04.1 — Right or wrong? The purpose of biosignal processing is the derivation of information from the data.** *— week 4*

> **Answer.** Right.

<a id="q0402"></a>
**04.2 — Describe the first stage of the biosignal analysis.** *— week 4*

> **Answer.** Signal acquisition — transducers convert chemical/mechanical signals to electrical, electrodes pick up electrical signals; goal: high SNR; then digitisation.

<a id="q0403"></a>
**04.3 — Name the two steps of the Analog-to-Digital Conversion.** *— week 4*

> **Answer.** Sampling · quantization.

<a id="q0404"></a>
**04.4 — Right or wrong? The result of one A-scan is a 2D image projection of an object.** *— week 4*

> **Answer.** **Wrong** — A-scans give one-dimensional information and are not useful for imaging.

<a id="q0405"></a>
**04.5 — Explain how the Doppler effect is used in US imaging.** *— week 4*

> **Answer.** Combining normal ultrasound imaging and Doppler imaging visualises movement (blood flow): stationary → same wavelength; moving away → longer; moving towards → shorter.

<a id="q0406"></a>
**04.6 — What is the Attenuation Coefficient (AC) in X-ray imaging?** *— week 4*

> **Answer.** It tells you the "X-ray blocking power" of a material and depends on its properties.

<a id="q0407"></a>
**04.7 — Name the main disadvantages of using X-ray.** *— week 4*

> **Answer.** Exposure to harmful radiation · not much contrast between soft tissues · the image is a shadowgram with no depth information.

<a id="4-5-chapter-05-ct-week-5-ct-block-4-questions"></a>
### 4.5 Chapter 05 — CT (week 5, CT block, 4 questions)

<a id="q0501"></a>
**05.1 — Name three of the main components of a CT scanner.** *— week 5*

> **Answer.** X-ray tube · detector array · slip ring.

<a id="q0502"></a>
**05.2 — Right or Wrong? In CT imaging the backprojection algorithm is used to reconstruct the intensity of a single pixel.** *— week 5*

> **Answer.** Right.

<a id="q0503"></a>
**05.3 — Explain the Hounsfield units.** *— week 5*

> **Answer.** The units represent the percent difference between the X-ray attenuation coefficient for a voxel and that of water, multiplied by 1000.

<a id="q0504"></a>
**05.4 — Name three typical CT artifacts that degrade image quality.** *— week 5*

> **Answer.** Streaks · rings · shading.

<a id="4-6-chapter-06-mri-week-5-mri-block-7-questions"></a>
### 4.6 Chapter 06 — MRI (week 5, MRI block, 7 questions)

<a id="q0601"></a>
**06.1 — Right or wrong? MRI uses oxygen for image acquisition.** *— week 5*

> **Answer.** **Wrong** — MRI uses hydrogen, because it has only one proton and aligns easily with the magnet.

<a id="q0602"></a>
**06.2 — Explain the "precessing" phenomenon in MRI.** *— week 5*

> **Answer.** Precession is a wobbling motion that occurs when a spinning object is subject to an external force; the hydrogen proton spins around its axis giving it an angular moment.

<a id="q0603"></a>
**06.3 — What does the T1 relaxation measure?** *— week 5*

> **Answer.** The duration by which the magnetisation vector reverts to the natural longitudinal direction in a B0 field.

<a id="q0604"></a>
**06.4 — Name three of the main components of an MRI scanner.** *— week 5*

> **Answer.** Static magnetic field coils · gradient magnetic field coils · radiofrequency coil · subsystem control computer.

<a id="q0605"></a>
**06.5 — Right or wrong? Gradient coils work at normal room temperature.** *— week 5*

> **Answer.** Right.

<a id="q0606"></a>
**06.6 — Which component of the MRI system is used for the spatial resolution?** *— week 5*

> **Answer.** Gradient coils — they superimpose a small spatially varying field in x, y and z direction.

<a id="q0607"></a>
**06.7 — Name three disadvantages of MRI.** *— week 5*

> **Answer.** Metal objects must be kept out · pacemaker patients cannot be scanned · claustrophobia · loud hammering noise · patient size · long still scans (up to 90 min) · expensive.

<a id="4-7-chapter-07-nuclear-medicine-week-5-nm-block-6-questions"></a>
### 4.7 Chapter 07 — Nuclear medicine (week 5, NM block, 6 questions)

<a id="q0701"></a>
**07.1 — Name the three types of radionuclide imaging techniques.** *— week 5*

> **Answer.** Static planar scintigraphy · dynamic planar scintigraphy · emission tomography (ECT) — PET and SPECT.

<a id="q0702"></a>
**07.2 — Right or wrong? Gamma rays have a higher frequency compared to alpha rays.** *— week 5*

> **Answer.** Right.

<a id="q0703"></a>
**07.3 — Name three requirements for an ideal radiotracer.** *— week 5*

> **Answer.** No secondary emissions · half-life in respect to the scan time · non-toxic, Eγ ~100–550 keV · possible to produce locally or semi-locally.

<a id="q0704"></a>
**07.4 — Name the four main components of a gamma camera.** *— week 5*

> **Answer.** Collimator · scintillator · photomultiplier tubes · computer.

<a id="q0705"></a>
**07.5 — What is the scintillator?** *— week 5*

> **Answer.** A material (e.g. NaI(Tl)) that emits visible or UV light following ionisation or excitation; it absorbs gamma energy and re-emits visible photons.

<a id="q0706"></a>
**07.6 — Describe the process that starts the "annihilation event" in PET.** *— week 5*

> **Answer.** Radionuclide decays by positron emission · the positron slows down · it meets a free/weakly bound electron and they annihilate · the energy is released as two back-to-back photons to conserve momentum (511 keV each, slide 188).

<a id="4-8-chapter-08-mevislab-week-7-7-questions"></a>
### 4.8 Chapter 08 — MeVisLab (week 7, 7 questions)

<a id="q0801"></a>
**08.1 — Describe the difference between an ML module (blue) and a macro module (brown).** *— week 7*

> **Answer.** ML modules are basic modules with no further internal networks; a macro module is an instance of a MeVisLab network with optional inputs and outputs.

<a id="q0802"></a>
**08.2 — Name the two different connection types.** *— week 7*

> **Answer.** Data connection (blue line) · parameter connection (black arrow).

<a id="q0803"></a>
**08.3 — Right or Wrong? Fields can be connected using a parameter connection.** *— week 7*

> **Answer.** Right.

<a id="q0804"></a>
**08.4 — Name two modules that are needed to visualise a 2D image.** *— week 7*

> **Answer.** LocalImage · View2D.

<a id="q0805"></a>
**08.5 — Explain the mouse interaction for zooming and shifting.** *— week 7*

> **Answer.** Zoom: CTRL + mouse wheel, or middle button pressed while moving up/down · shift: Shift + mouse wheel, or middle button while moving up/down and left/right.

<a id="q0806"></a>
**08.6 — Build a SoCalculator setting to calculate the difference and the sum of two parameters.** *— week 7*

> **Answer.** `oa = a + b;` · `ob = c + d;` *(as printed — note that the difference would be `oa = a - b;`; the sample solution appears to contain a typo).*

<a id="q0807"></a>
**08.7 — Explain the term "world coordinates" in medical images.** *— week 7*

> **Answer.** The position of an image in real-world coordinates [mm or cm] with respect to the patient position during the imaging process.

<a id="4-9-chapter-09-dicom-and-windowing-week-8-8-questions"></a>
### 4.9 Chapter 09 — DICOM and windowing (week 8, 8 questions)

<a id="q0901"></a>
**09.1 — Name the two components of a DICOM file.** *— week 8*

> **Answer.** DICOM header · RAW image data.

<a id="q0902"></a>
**09.2 — Why is it not possible to import a series of DICOM files in standard image processing applications (e.g. Photoshop)?** *— week 8*

> **Answer.** Standard applications cannot handle 3D datasets · sorting and stacking require reading the DICOM header.

<a id="q0903"></a>
**09.3 — Calculate the size of an image with 40 slices and 512×512 pixels stored as UINT8.** *— week 8*

> **Answer.** 40 × 512 × 512 × 8 bit = 10 × 1024 × 1024 × 1 byte = **10 MB** (strictly 10 MiB).

<a id="q0904"></a>
**09.4 — Why is it possible to calculate the distance and volume in medical image data?** *— week 8*

> **Answer.** The DICOM header includes the pixel size in [mm].

<a id="q0905"></a>
**09.5 — Which datatype is needed if the intensity range is 0 to 255?** *— week 8*

> **Answer.** uint8.

<a id="q0906"></a>
**09.6 — Right or Wrong? To represent negative values you have to use a uint datatype.** *— week 8*

> **Answer.** **Wrong** — you need an int datatype.

<a id="q0907"></a>
**09.7 — Explain the overflow artifact.** *— week 8*

> **Answer.** It happens if the values exceed the range of the given datatype; e.g. the value 256 cannot be represented by 8 bit (uint8).

<a id="q0908"></a>
**09.8 — How to find the correct level/window settings if the intensities of the structure are unknown?** *— week 8*

> **Answer.** Draw a region of interest (RoI) around the structure · mean intensity → level · standard deviation → window (±).

<a id="4-10-chapter-10-postprocessing-and-filters-week-9-7-questions"></a>
### 4.10 Chapter 10 — Postprocessing and filters (week 9, 7 questions)

<a id="q1001"></a>
**10.1 — Name three methods related to pre-processing.** *— week 9*

> **Answer.** Analysis of the intensities (histogram) · realignment · intensity normalization · filtering.

<a id="q1002"></a>
**10.2 — Right or Wrong? The histograms of the following image are different?** *— week 9*

> **Answer.** **Wrong** — all images have the same number of white and black pixels.

<a id="q1003"></a>
**10.3 — What is required for "Reverse Mapping" in image transformation?** *— week 9*

> **Answer.** The inverse transformation.

<a id="q1004"></a>
**10.4 — Name the transformation matrix for scaling sx = 2.0 and sy = 1.5 in the homogeneous coordinate system.** *— week 9*

> **Answer.** `[[2.0, 0, 0], [0, 1.5, 0], [0, 0, 1]]` — *the sample solution leaves this blank; the matrix is derived and verified by applying it to (2, 2) → (4, 3).*

<a id="q1005"></a>
**10.5 — Right or Wrong? The kernel of a Gaussian filter has the highest value in the centre.** *— week 9*

> **Answer.** Right — the centre gets a higher weight to reduce the influence of the surrounding pixels.

<a id="q1006"></a>
**10.6 — Name the two problems of the filtering process.** *— week 9*

> **Answer.** Border · intensity range.

<a id="q1007"></a>
**10.7 — Right or Wrong? The Sobel filter is an example of a smoothing filter.** *— week 9*

> **Answer.** **Wrong** — it is used for edge detection.

<a id="4-11-chapter-11-segmentation-week-10-5-questions"></a>
### 4.11 Chapter 11 — Segmentation (week 10, 5 questions)

<a id="q1101"></a>
**11.1 — Name the difference of the Region-Growing approach compared to thresholding.** *— week 10*

> **Answer.** Seed points add information about the location of the desired anatomical structure.

<a id="q1102"></a>
**11.2 — Explain the requirements for an exact segmentation with Region Growing and only one seed point.** *— week 10*

> **Answer.** No other structure with the same intensities connected to it · no noise, for a clear intensity cut · the structure must be connected/compact.

<a id="q1103"></a>
**11.3 — Right or Wrong? Morphological erosion can be implemented using a structure element and the AND operation.** *— week 10*

> **Answer.** Right.

<a id="q1104"></a>
**11.4 — What is the result of the morphological dilation process?** *— week 10*

> **Answer.**
> ```
> 0 1 1 1 0
> 1 1 1 1 1
> 1 1 1 1 1
> 1 1 1 1 1
> 0 1 1 1 1
> ```
> *(verified: 3×3 all-ones SE, centre origin, outside = 0).*

<a id="q1105"></a>
**11.5 — What is the disadvantage of the normal 8-chain code?** *— week 10*

> **Answer.** It is directly related to the selected start point · a 90° rotation of the image leads to a different coding.

---

<a id="5-test-exam-walkthrough-21-items"></a>
## 5. Test-exam walkthrough (21 items)

| item | statement / question | answer (sample solution) | points |
|---|---|---|---:|
| 1.1 | Evidence-based Medicine integrates clinical experience and patient values with the best research information. | **Right** | 0.5 |
| 1.2 | Research is NOT part of Bemmel's 6-level systematization. | **Wrong** (it is level 6) | 0.5 |
| 1.3 | "weight: 80 kg and age: 6 month" is a syntactic error. | **Wrong** (semantic/plausibility) | 0.5 |
| 1.4 | SNOMED is a multiaxial system with 11 axes, each a complete hierarchical classification. | **Right** | 0.5 |
| 1.5 | In time-oriented records the SOAP structure is used. | **Wrong** (problem-oriented) | 0.5 |
| 1.6 | Living cells deliver signals of biological origin: electrical, mechanical or chemical. | **Right** | 0.5 |
| 1.7 | Quantization is the expression of values as binary numbers (number of bits). | **Right** | 0.5 |
| 1.8 | A-scans give two-dimensional information and are useful for imaging. | **Wrong** (1D) | 0.5 |
| 1.9 | The back projection algorithm is used for CT image reconstruction. | **Right** | 0.5 |
| 1.10 | CT gives higher detail in soft tissues than MRI. | **Wrong** (MRI is better) | 0.5 |
| 1.11 | Name the three stages of the Diagnostic-Therapeutic Cycle. | Observation · Diagnosis · Therapy | 1 |
| 1.12 | Name all parts of the environment of an IPS. | user · data entry · user interface · data-processing software · data presentation | 1 |
| 1.13 | Describe the difference between classification and nomenclature. | classification: codes predefined → retrieval of records; nomenclature: user combines codes → standard reports | 1 |
| 1.14 | What is the main idea of DRG? | clinically similar patients, same level of hospital resources | 1 |
| 2.1a | Problems without DRG. | bill paid without cost-effectiveness · no performance-oriented payment · no hospital comparison | 2 |
| 2.1b | Case mix and CMI. | CM = sum of all relative weights; CMI = average = CM/#patients | 2 |
| 2.1c | German DRG classification systems. | ICD (diagnoses) and OPS (procedures) | 1 |
| 2.2a | Why do we need window-leveling? | CT range [0–4095], monitor [0–255]; transfer function; window and level adjust it | 2 |
| 2.2b | Information for a good level value. | mean intensity of the anatomical structure must be measured/known | 1 |
| 2.2c | Maximum intensity of an int8 image. | [−128 … 127] → **127** | 2 |
| 3.1 | Outline the four stages of biosignal analysis. | acquisition · transformation · parameter selection · classification *(answer not printed in the solutions — written from slide 99)* | max 10 |

**Duplicates between the test exam and the exercises:** 1.1 = week-1 Q1; 1.13 and 2.1a–c = week-2/week-3 DRG questions; 1.11 = week-1 Q2; 1.14 = week-3 Q1; 1.9 and 1.10 = week-5 CT/MRI items; 2.2a–c = week-8 windowing. The test exam is essentially a **selection of exercise questions** — which is why the 79-item bank is the best preparation.

---

<a id="6-recurring-question-patterns"></a>
## 6. Recurring question patterns

| pattern | how it is phrased | how to answer | example |
|---|---|---|---|
| **right/wrong** | "Right or Wrong? …" (0.5 pt) | verdict first, then one clause of reason; never leave it blank | 1.2 "Research is NOT part of Bemmel's levels" → Wrong, level 6 |
| **name three** | "Name three components / types / requirements …" | a bulleted list of exactly three; no prose | 07.4 gamma camera: collimator, scintillator, PMTs, computer |
| **explain the difference** | "Describe the difference between X and Y" | one sentence per side, then the consequence | 02.1 IPS vs PCS |
| **calculate** | "Calculate the costs / profit / size / Dice" | formula → substitution → result with unit | 03.5: 1.5 × 3 000 = 4 500 € |
| **outline a scheme** | "Outline a scheme / a filter / a calculation" (10 pts) | boxes and arrows + labels for kernel/LUT parameters | filter pipeline: source → convolution → threshold → display |
| **free text definition** | "What is the main idea of …" (1 pt) | one sentence, the slide's wording | 1.14 DRG idea |

---

<a id="7-solution-quality-audit"></a>
## 7. Solution-quality audit

| source | status |
|---|---|
| 79 exercise answers | **quoted from the lecturer's sample solutions** (9 PDFs) |
| 21 test-exam items | **quoted from the test-exam solutions**, except 3.1 (question printed, **answer not printed** — written from slide 99) |
| 10.4 scaling matrix | sample solution **blank**; matrix derived and verified |
| 08.6 SoCalculator | sample solution prints two sums; the difference is a likely typo (flagged) |
| chapter notes 01–11 | answers derived from the slides, cross-checked against the sample solutions |
| `[book]` additions | T1/T2 ranges, MIP/ray casting, Beer–Lambert/HVL, datatype ranges beyond uint8, Dice typical values |

**Nothing in this note is a "marked final exam".** There is no final exam to mark.

---

<a id="8-mock-exams-50-points-each-15-25-10"></a>
## 8. Mock exams (50 points each: 15 + 25 + 10)

Points for test-exam items are the printed ones; exercise-based items use a stated allocation (2 = "name three", 3 = "explain", 5 = "calculate/compare", 10 = "outline").

<a id="mock-a-the-test-exam-shape"></a>
### Mock A — the test-exam shape

| part | items | points |
|---|---|---:|
| Ex 1 | 10 T/F from the test exam (1.1–1.10) + 10 T/F from the bank (01.1, 01.7, 02.5, 02.7, 03.3, 03.6, 04.1, 04.4, 05.2, 06.1) = 20 × 0.5 | 10 |
| Ex 1 | free text: 1.11, 1.12, 1.13, 1.14 + 03.1 (main idea of DRG) = 5 × 1 | 5 |
| Ex 2 | 2.1 DRG (5) + 2.2 wind. (5) + 03.5 (5) + 05.3 (5) + 11.1 (5) | 25 |
| Ex 3 | 3.1 outline the four stages of biosignal analysis | 10 |
| **total** | | **50** |

<a id="mock-b-the-imaging-paper"></a>
### Mock B — the imaging paper

| part | items | points |
|---|---|---:|
| Ex 1 | 10 T/F from the bank (06.1, 06.5, 07.2, 08.3, 09.6, 10.2, 10.5, 10.7, 11.3, 01.7) + 10 T/F from the test exam = 20 × 0.5 | 10 |
| Ex 1 | free text: 01.2, 02.9, 06.3, 07.5, 09.7 | 5 |
| Ex 2 | 06.4 (5) + 06.7 (5) + 07.4 (5) + 09.3 (5) + 04.5 (5) | 25 |
| Ex 3 | 10.4: write the scaling matrix and apply it to (2, 2) | 10 |
| **total** | | **50** |

<a id="mock-c-the-processing-paper"></a>
### Mock C — the processing paper

| part | items | points |
|---|---|---:|
| Ex 1 | 18 T/F from the bank (all of them) + 2 from the test exam = 20 × 0.5 | 10 |
| Ex 1 | free text: 01.3, 02.1, 04.6, 08.7, 09.4 | 5 |
| Ex 2 | 02.6 (5) + 03.10 (5) + 08.1 (5) + 09.8 (5) + 11.2 (5) | 25 |
| Ex 3 | 11.4: dilate the 5×5 matrix with the 3×3 SE (10) | 10 |
| **total** | | **50** |

**Marking guide:** T/F all-or-nothing (0.5); free text one point for the keyword, no half points; Ex 2 sub-questions as printed (2/2/1, 2/1/2) or 5 per exercise item; Ex 3 = 10 for a labelled scheme or a correct calculation with units.

---

<a id="9-seven-day-plan"></a>
## 9. Seven-day plan

| day | chapters | questions |
|---|---|---|
| 1 | 01, 02 | `^q0101`–`^q0108`, `^q0201`–`^q0210` |
| 2 | 03 (DRG + record) | `^q0301`–`^q0310` (both calculations written out) |
| 3 | 04, 05 | `^q0401`–`^q0407`, `^q0501`–`^q0504` |
| 4 | 06, 07 | `^q0601`–`^q0607`, `^q0701`–`^q0706` |
| 5 | 08, 09 | `^q0801`–`^q0807`, `^q0901`–`^q0908` (windowing) |
| 6 | 10, 11 | `^q1001`–`^q1007`, `^q1101`–`^q1105` (dilation + Dice) |
| 7 | all | **Mock A** under time, then the wrong items only; evening: 21 test-exam items |

---

<a id="10-formula-sheet"></a>
## 10. Formula sheet

```
DRG cost          = relative weight × base rate
revenue           = CMI × base rate × number of cases
CM                = Σ relative weights
CMI               = CM / number of patients
profit            = revenue − real cost

Hounsfield        CT# = (μ_tissue − μ_water) / μ_water × 1000
                  water 0 · air ≈ −1000 · fat ≈ −100 · bone ≈ +1000

windowing         lower = level − width/2 · upper = level + width/2
                  grey = 0 (below) · 255 (above) · 255·(HU−lower)/width

memory            bytes = slices × rows × cols × bytes per voxel
                  40×512×512 uint8 = 10 MiB · uint16 = 20 MiB
                  int8 −128…127 · uint8 0…255

Dice              Dice = 2·|A∩B| / (|A|+|B|)      Jaccard = |A∩B|/|A∪B|

convolution       out(u,v) = ΣΣ H(i,j) · I(u+i, v+j)   (normalise by the kernel sum)
                  Laplace [0 1 0; 1 −4 1; 0 1 0]
                  Sobel-x [−1 0 1; −2 0 2; −1 0 1]

morphology        dilate = OR / MAX · erode = AND / MIN
                  opening = erode → dilate · closing = dilate → erode

chain code        4-chain 0=E 1=N 2=W 3=S
                  8-chain adds 1=NE 3=NW 5=SW 7=SE; length = orth. + √2·diag.
```

---

<a id="11-sources-and-what-could-not-be-verified"></a>
## 11. Sources and what could not be verified

- Read in full: `ME-WS2025-TestExam.pdf`, `ME-WS2025-TestExam-Solutions.pdf`, all nine exercise sheets and all nine solution PDFs, `ME-00-handout.pdf`, and chapter notes 01–11.
- **Counts:** 79 exercise questions (8/10/10/7/17/7/8/7/5), 21 test-exam items, **79 bank entries** with unique block IDs.
- **Points:** the only printed values are in the test-exam solutions (1.1–1.10 = 0.5 each, 1.11–1.14 = 1 each, 2.1 = 2+2+1, 2.2 = 2+1+2). Exercise questions carry **no printed points**; the mocks use a stated allocation and are not the real exam.
- **Not printed / not verifiable:** the answer to 3.1 (question only), the 10.4 matrix (blank in the solution), the exam duration (the test exam does not state one; 60 minutes is assumed from the timetable), and any point value for exercise items.
- **No past final exam exists** — the test exam is the only artefact, and it is a sample, not a graded paper.
- **Related notes:** [01. Introduction to Medical Engineering and Informatics](01-introduction-to-medical-engineering-and-informatics.md) · [02. Hospital Information Systems and Medical Classification](02-hospital-information-systems-and-medical-classification.md) · [03. DRG and the Patient Record](03-drg-and-the-patient-record.md) · [04. Biomedical Signals, Ultrasound and X-ray](04-biomedical-signals-ultrasound-and-x-ray.md) · [05. Computed Tomography](05-computed-tomography.md) · [06. Magnetic Resonance Imaging](06-magnetic-resonance-imaging.md) · [07. Nuclear Medicine](07-nuclear-medicine.md) · [08. MeVisLab and Medical Image Data](08-mevislab-and-medical-image-data.md) · [09. DICOM and Image Visualization](09-dicom-and-image-visualization.md) · [10. Postprocessing, Transformation and Filters](10-postprocessing-transformation-and-filters.md) · [11. Segmentation and Morphometry](11-segmentation-and-morphometry.md)
