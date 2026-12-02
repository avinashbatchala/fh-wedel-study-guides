> **Scope:** what medical informatics is (Shortliffe), evidence-based medicine, the diagnostic-therapeutic cycle, Bemmel's six-level systematization, data → information → knowledge, accuracy vs precision, coding, free text, and the rules for handling data in computers.
>
> **Sources:** `01/ME-WS2025-01-Handout.pdf` (27 pages, printed slides 11–37), `01/ME-WS2025-01-Exercises.pdf` + `…-Solutions.pdf` (8 questions with sample solutions), `ME-00-handout.pdf` pp. 4–6 (topics and calendar).
>
> **Exam weight:** this chapter feeds **Exercise 1 "Across the lecture"** — right/wrong items (0.5 pt) and 1-point free-text items. It will not carry a 25-point section question on its own; the section questions in the test exam are DRG and windowing.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| script section | topic | slides (printed) |
|---|---|---|
| 2.1 | medical informatics, EBM, why IT in healthcare | 13–19 |
| 2.2 | diagnostic-therapeutic cycle | 21–22 |
| 2.3 | Bemmel's systematization, levels 1–6 | 26–30 |
| 2.4 | data in computers: accuracy, precision, coding, free text, rules | 32–37 |

> **Numbering note, said once:** the deck uses the lecturer's script numbering **2.1–2.4**; `ME-00-handout.pdf` calls this **topic 1** of 11. The two numbering systems never agree — cite sections, not "chapter 1".

> **The one sentence this chapter is built on:** medical informatics is the discipline that turns raw patient data into usable information, and its six-level model measures how much of the decision is left to the clinician.

---

<a id="1-definitions"></a>
## 1. Definitions

<a id="1-1-medical-informatics-slide-13"></a>
### 1.1 Medical informatics (slide 13)

> "Medical Informatics (MI) is the science of using system-analytic tools … to develop procedures (algorithms) for management, process control, decision making and scientific analysis of medical knowledge." [Shortlife 1984] [sic — the slide spells the name with one "f"]

- Other names: medical computer science, health informatics, medical information science (slide 13).
- Located at the intersection of information technology and the medical disciplines; it incorporates knowledge from natural science **and** clinical experience (slide 13).

**The challenge (slide 14):** develop applications to *acquire, process, organize, interpret, store, use and communicate* medical data, and make the information usable for education, clinical practice, research, patient care and health management.

**The benefits the slide lists:** prompts to improve documentation · better patient identification, decision support and tracking · better communication and access · support for work processes · improved records · decreased redundancy · convenience · improved data collection.

<a id="1-2-evidence-based-medicine-slide-19"></a>
### 1.2 Evidence-based medicine (slide 19)

> Evidence-based Medicine … **integrates clinical experience and patient values with the best available research information** · use of high quality clinical research in clinical decision making · requires new skills of the clinician · is a process of lifelong, self-directed, problem-based learning, in which caring for one's own patients creates the need for clinically important information.

**Why it appears in an informatics lecture:** the "best available research information" has to be found, appraised and delivered — that is a data and knowledge-management problem.

<a id="1-3-diagnostic-therapeutic-cycle-slides-2122"></a>
### 1.3 Diagnostic-therapeutic cycle (slides 21–22)

Three stages of human activity:

| stage | what happens | where the computer helps |
|---|---|---|
| **1 Observation** | decrease uncertainty: anamnesis, physiological/biochemical data, blood samples, biosignals (ECG), invasive and non-invasive imaging | collect and store the data to get a complete view of the patient |
| **2 Diagnosis** | clinical experience (human thinking) plus scientific, structured methods | knowledge can be partly structured and made operational, **but** the computer supports and never takes over the responsibility of diagnosing |
| **3 Therapy** | different knowledge from diagnosis; decision analysis based on diagnosis and prognosis | preparation and monitoring: drug-interaction checks, data mining/epidemiology, OP planning to avoid sensitive structures |

![ME01-slide11.png](attachments/ME01-slide11.png)
*Printed slide 21 (PDF p. 11): stages 1 and 2, with the deck's own cartoon about "asking the computer".*

<a id="1-4-systematization-of-computer-applications-slides-2630"></a>
### 1.4 Systematization of computer applications (slides 26–30)

> Bemmel et al. presented a **6-level systematization depending on the need of clinician involvement** (slide 26).

Purpose (slide 26): to make the field teachable, to show possibilities and limits, and to advance the scientific basis — the guiding question is *"how to balance the interaction between clinician and computer"*.

<a id="1-5-data-information-knowledge-slides-2324-summary-slide-37"></a>
### 1.5 Data, information, knowledge (slides 23–24, summary slide 37)

- Healthcare informatics is the study of how healthcare **data, information, knowledge and wisdom** are collected, stored, processed, communicated and used (slide 23).
- "Informatics: the art and science of **turning data into information**" (slide 24).
- The week-1 sample solution gives the operational chain: data is acquired → **information is the result of the interpretation of the data influenced by knowledge** → **knowledge is the result of analysing and processing the information**, generally by human thinking.

<a id="1-6-accuracy-and-precision-slide-33"></a>
### 1.6 Accuracy and precision (slide 33)

| term | definition on the slide |
|---|---|
| **accuracy** | ability to perform a task without making mistakes or errors; also the degree of conformity of a measure to a certain standard or to a true value. **Two meanings: correctness and conformity** |
| **precision** | the degree of refinement or granularity by which a measurement is expressed |

- **Correctness** = error rate of the data, systematic and statistical error.
- **Conformity** = using standards or classification systems, wrong assignment, data not conform to the classification's instructions.
- **"The accuracy limits the precision"** and "the need limits the precision" (slide 33) — a measurement cannot be more precise than it is accurate, and you only store as much precision as you need.

<a id="1-7-coding-and-free-text-slides-3334"></a>
### 1.7 Coding and free text (slides 33–34)

> **Coding:** first interpret the data, then assign a code. Interpretation errors are inherent to coding. **Coding limits the way of expressing, but it enforces standardization of terminology.**

> **Free text:** greatest liberty to express details — personal interpretation of observed facts; not standardised, so computer processing is difficult; semantically it has insufficient structure and allows multiple interpretations, therefore **free text is less reliable than the information contained in integer or real numbers**.

<a id="1-8-nomenclature"></a>
### 1.8 Nomenclature

Not defined in 2.1–2.4. It belongs to **script section 3.3** (week 2, note 02); for the Exercise-1 item: a **classification** has predefined codes (good for retrieving records), a **nomenclature** lets the user combine codes (good for producing reports) — from the test-exam sample solution, see §5.

<a id="1-9-data-forms-not-binary-encodings"></a>
### 1.9 Data forms, not binary encodings

Section 2.4 treats data by **form** — free text, codes, integer and real numbers — and by its quality (accuracy, precision). It does **not** discuss bit-level types; `int8`/`uint16`, intensity ranges and the overflow artefact belong to the DICOM chapter (note 09). Slide 35 is an image-only pyramid on the data → information → knowledge → wisdom chain and carries no text.

<a id="1-10-what-medical-engineering-adds-to-informatics"></a>
### 1.10 What "medical engineering" adds to informatics

**Not defined in this deck** — the handout defines medical informatics only. `ME-00-handout.pdf` states the course outcome: students understand the importance of engineering and computer science for medicine, and the physical working principles of the imaging devices. The working distinction the course implies: **informatics** supplies the data and knowledge layer (records, coding, classification, decision support), **medical engineering** supplies the device and signal layer (US, X-ray, CT, MRI, nuclear medicine) plus the image-processing methods. Treat this paragraph as an inference from the course description, not as a slide.

---

<a id="2-intuition-and-analogies"></a>
## 2. Intuition and analogies

| concept | analogy |
|---|---|
| medical informatics | an interpreter between two languages: medicine speaks in findings, IT speaks in data structures |
| EBM | a recipe that says "use the best ingredients available today", not "cook as your grandmother did" |
| diagnostic-therapeutic cycle | a feedback loop: observe → explain → act → observe again |
| data / information / knowledge | flour → bread → a recipe that tells you how to bake the next loaf |
| accuracy | hitting the target at all (correctness) and hitting it the way the rules say (conformity) |
| precision | how many decimal places you write down — more digits do not make a bad measurement good |
| coding | a fixed menu of dishes: you say less, but the kitchen understands you |
| free text | a handwritten note to the chef: expressive, but no two cooks read it the same way |

---

<a id="3-bemmel-s-six-levels-the-table-to-memorise"></a>
## 3. Bemmel's six levels (the table to memorise)

| level | name (slide wording) | what the computer does | hospital example from the slides |
|---:|---|---|---|
| 1 | **communication and telematics** | acquires and transmits data, codes/decodes | transmission of radiological images between hospitals; clinical LAN; electronic patient-data exchange |
| 2 | **storage and retrieval** | stores large datasets and finds them again | PACS; clinical database for primary care; MEDLINE, ICD, SNOMED |
| 3 | **processing and automation** | standardised, repetitive computation with more knowledge than levels 1–2 | automated blood analysis; radiation-dosage computation for radiotherapy; CT/MRI/US reconstruction |
| 4 | **diagnosis and decision making** | recognises patterns, formalises knowledge, proposes diagnoses | ECG interpretation with classification; decision-support systems listing differential diagnoses |
| 5 | **therapy and control** | acts on the patient, controls a process | fluid balance in intensive care; radiotherapy equipment adjusted from level-3 plans; pacemakers; Da Vinci surgical system |
| 6 | **research and development** | models, develops and evaluates methods — the most creative level | brain-connectivity models; image/signal/pattern-recognition models; VR models for surgical training |

![ME01-slide16.png](attachments/ME01-slide16.png)
*Printed slide 26 (PDF p. 16): the six levels and the deck's "human vs computer" gradient — the higher the level, the more clinician involvement.*

**The gradient is the exam point:** level 1 is almost pure computer work, level 6 is almost pure human work. That is why "research" is level 6 and not level 1.

![ME01-slide23.png](attachments/ME01-slide23.png)
*Printed slide 33 (PDF p. 23): accuracy with its two meanings, precision, and the coding statement — the source of two exercise questions.*

---

<a id="4-week-1-exercises-with-the-sample-solutions"></a>
## 4. Week-1 exercises with the sample solutions

All eight questions, with the lecturer's sample solution quoted (these are authoritative for the exercises; they are **not** exam answers).

**E1. "Right or wrong? Evidence-based Medicine integrates clinical experience and patient values with the best available research information."**
> **Sample solution:** Right.

**E2. "Name the three stages of the Diagnosis-Therapeutic Cycle!"**
> **Sample solution:** Observation · Diagnosis · Therapy.

**E3. "What is the relation between data, information and knowledge in a clinical context?"**
> **Sample solution:** data is acquired from a patient or by a process · information is the result of the interpretation of the data, influenced by the knowledge · knowledge is the result of analysing and processing the information (generally a result of human thinking).

**E4. "Sort the following examples regarding the dependency on human involvement (lvl 1 – lvl 3): computation of radiation dosage for radiotherapy based on manually generated plans; PACS; transmission of radiological images (inter- and intra-hospital)."**
> **Sample solution:** (lvl 1) transmission of radiological images · (lvl 2) PACS · (lvl 3) computation of radiation dosage.

**E5. "Name Level 6 of the systematization of computer applications."**
> **Sample solution:** Level 6: Research and Development.

**E6. "Name the two meanings of Accuracy!"**
> **Sample solution:** **Correctness** — correct entry of the data, taking care of systematic and statistical error · **Conformity** — conform entry of the data, fulfilling standards, e.g. based on a specific classification system for data recording.

**E7. "Right or wrong? 'Coding limits the way of expressing, but it enforces standardization of terminology.'"**
> **Sample solution:** Right.

**E8. "Name the main problem of using free text in a patient record!"**
> **Sample solution:** no standardisation → computer processing is difficult.

---

<a id="5-recurring-exam-questions"></a>
## 5. Recurring exam questions

<a id="5-1-test-exam-right-wrong-items-that-touch-this-chapter"></a>
### 5.1 Test-exam right/wrong items that touch this chapter

| item | statement (test exam) | verdict (sample solution) | one-line reason |
|---|---|---|---|
| 1.1 | Evidence-based Medicine integrates clinical experience and patient values with the best available research information. | **Right** | it is the definition on slide 19 |
| 1.2 | Research is NOT part of Bemmel's 6-level systematization … | **Wrong** | research **is** level 6 ("research and development") |
| 1.3 | The data entry "weight: 80 kg and age: 6 month" is a syntactic error. | **Wrong** | the values are well-formed but the attribute/unit pairing is wrong — a **semantic** error. (The sample solution prints only the verdict; the explanation is mine.) |

> Items 1.4 (SNOMED), 1.5 (SOAP in time-oriented records), 1.6–1.8 (biosignals, quantification, A-scan) belong to chapters 02–04 and are treated there.

<a id="5-2-free-text-items-in-exercise-1"></a>
### 5.2 Free-text items in Exercise 1

**1.11 "Name the three stages of the Diagnostic-Therapeutic Cycle!"**
> **Sample solution:** Observation · Diagnosis · Therapy.

**1.12 "Name all parts of the environment of an information processing system (IPS)!"** — *chapter 02 material*
> **Sample solution:** the user · data entry · the user interface · data-processing software · data presentation.

**1.13 "Describe the difference between classification and nomenclature!"** — *chapter 02 material*
> **Sample solution:** classification — codes are predefined, useful for retrieval of records for patients; nomenclature — the user is free to combine codes, useful for producing standard reports.

<a id="5-3-how-this-chapter-is-likely-to-be-examined"></a>
### 5.3 How this chapter is likely to be examined

- **Exercise 1 (15 pts):** several of the 20 right/wrong items (expect EBM, Bemmel levels, accuracy, coding, free text), plus 1–2 free-text items from 1.11–1.13.
- **Exercise 3 (10 pts):** possible "outline the diagnostic-therapeutic cycle" or "outline Bemmel's levels" sketch — the six boxes are the drawing.
- **Exercise 2 (25 pts):** unlikely to be the *specific section*, but the test exam's 2.1 (DRG) and 2.2 (windowing) show that section questions are chosen from *applied* topics.

---

<a id="6-traps-and-true-false-drills"></a>
## 6. Traps and true/false drills

| statement | verdict | why |
|---|---|---|
| Research is not part of Bemmel's six levels. | **false** | level 6 is research and development (slide 26) |
| PACS belongs to level 1 (communication). | **false** | level 2, storage and retrieval (sample solution) |
| Computing a radiation dosage from manual plans is level 4. | **false** | level 3, processing/automation (sample solution) |
| The computer may take over the diagnosis. | **false** | it supports; responsibility stays with the clinician (slide 21) |
| The cycle runs diagnosis → observation → therapy. | **false** | observation → diagnosis → therapy |
| EBM ignores patient values. | **false** | it integrates them (slide 19) |
| Accuracy has exactly one meaning. | **false** | correctness **and** conformity (slide 33) |
| Accuracy and precision are synonyms. | **false** | accuracy = closeness to truth/standard; precision = granularity |
| Accuracy limits the precision. | **true** | slide 33, literally |
| Coding increases the freedom of expression. | **false** | it limits expression but standardises terminology |
| Free text is easier to process by computer than coded data. | **false** | no standardisation → processing is difficult (slide 34) |
| Free text is less reliable than integers or real numbers. | **true** | slide 34 |
| Only the interpreted finding needs to be stored, not the raw data. | **false** | rule: store the original data; interpretations only in addition to it (slide 36) |
| Coding should be done by the person who made the observation. | **true** | slide 36 |
| Data should be acquired as far from the source as possible. | **false** | as **close** to the source as possible (slide 36) |

---

<a id="7-one-page-recall-sheet"></a>
## 7. One-page recall sheet

- **MI:** Shortliffe 1984 — system-analytic tools → algorithms for management, process control, decision making, analysis of medical knowledge (slide 13).
- **EBM:** clinical experience + patient values + best research information (slide 19).
- **DTC:** Observation → Diagnosis → Therapy; computer supports, never diagnoses (slides 21–22).
- **Bemmel 6 levels:** 1 communication/telematics · 2 storage/retrieval · 3 processing/automation · 4 diagnosis/decision · 5 therapy/control · 6 research/development — clinician involvement increases with the level (slide 26).
- **Chain:** data → information (interpretation, influenced by knowledge) → knowledge (analysis by human thinking).
- **Accuracy:** correctness (error rate) + conformity (standards/classification). **Precision:** granularity; accuracy limits precision.
- **Coding:** interpret first, then code; limits expression, standardises terminology.
- **Free text:** expressive, unstructured, hard to process, less reliable than numbers.
- **Rules:** close to source · strict rules · store raw data · code by the observer · the enterer benefits · authenticate and timestamp.
- **Exam:** Exercise 1 only — 0.5-point right/wrong and 1-point free text.

---

<a id="8-sources"></a>
## 8. Sources

- Read in full: `01/ME-WS2025-01-Handout.pdf` (27 pages; printed slide numbers 11–37), `01/ME-WS2025-01-Exercises.pdf` (1 page, 8 questions), `01/ME-WS2025-01-Solutions.pdf` (3 pages), `ME-00-handout.pdf` pp. 4–6.
- **Printed slide number = PDF page + 10** in this deck (it is an excerpt starting at slide 11). Image file names use the PDF page; captions give both.
- The deck's first page (printed slide 11) shows an **older 8-topic lecture structure** that does not match the 11 topics in `ME-00-handout.pdf`. This note follows ME-00 for the course map and the script sections for the content.
- **Sample solutions are the lecturer's**, labelled "sample solution" throughout. There is no final-exam answer key for this course.
- Embeds: `ME01-slide11.png` (printed 21, DTC), `ME01-slide16.png` (printed 26, Bemmel), `ME01-slide23.png` (printed 33, accuracy/precision/coding).

**Related:** [ME Final Exam – Study Guide](exam-prep.md) · [02. Hospital Information Systems and Medical Classification](02-hospital-information-systems-and-medical-classification.md)
