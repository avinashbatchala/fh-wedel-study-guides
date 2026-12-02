> **Scope:** why DRGs exist; the DRG idea and the German system; relative weight, case mix, case-mix index, base rate; the DRG payment formula; length-of-stay bounds; the patient record and its three structures; SOAP; uses of the record; computer-based records.
>
> **Sources:** `03/ME-WS2025-03-handout.pdf` (26 pages, printed slides 70–95), `03/ME-WS2025-03-Exercises.pdf` + `…-Solutions.pdf` (10 questions, incl. two calculations), `ME-WS2025-TestExam.pdf` p. 3 and `…-Solutions.pdf` (question 2.1, **5 pts**).
>
> **Exam weight:** **test-exam question 2.1 is DRG (2 + 2 + 1 = 5 points)** — this is one of the two most likely 25-point section questions (the other is windowing, chapter 09). Treat the DRG block as high priority.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| script section | content | slides (printed) |
|---|---|---|
| 3.5 [1/3] | DRG history, problems without DRG, goals, aim, results, uses | 71–77 |
| 3.5 [2/3] | G-DRG exercise (K35.8, OPS 5-470.1x, G23B), payment terms, case mix, base rate, LOS | 79–83 |
| 3.5 [3/3] | hospital comparison, UKE report, quality/efficiency effects | 85–90 |
| 3.6 | patient record: history, three structures, SOAP, uses, computer-based record | 92–95 |

> **Numbering note, said once:** the deck uses script **3.5–3.6**; `ME-00-handout.pdf` calls this **topic 3** (DRG). Printed slide = **PDF page + 69** (PDF p. 2 is slide 71; p. 1 is the untitled section divider).

> **The one sentence this chapter is built on:** a DRG turns a patient into a fixed-price product — the relative weight is the price tag, the base rate is the currency, and everything else in the chapter is bookkeeping around those two numbers.

---

<a id="1-definitions"></a>
## 1. Definitions

<a id="1-1-drg-slide-71"></a>
### 1.1 DRG (slide 71)

> **Diagnosis Related Groups:** a system that classifies hospital cases into groups. A "grouper" program assigns the group from **ICD diagnoses, procedures, age, gender, discharge status, and complications/comorbidities**. **Idea:** patients within a group are **clinically similar** and are expected to **use the same level of hospital resources**.

History (slide 71): created in the early 1970s at Yale University to define the "product" in medical healthcare; today used for budgeting.

<a id="1-2-relative-weight-and-base-rate-slides-8182"></a>
### 1.2 Relative weight and base rate (slides 81–82)

> Each DRG is assigned a **relative weight**; the higher the weight, the higher the payment (the result of cost accounting). The weights are **recalculated every year** by a consortium of hospitals and payers after reviewing the previous year's data.

> The **base rate** is a **statewide** cost-setting value defined by the *Institut für das Entgeltsystem im Krankenhaus* (InEK).

Deck values: base rate 2019 = **3544.97 €** (slide 82); the G23B example pays **3225.92 €** (slide 80); E05C with weight 2.107 pays 2.107 × 3544.97 = **7469.25 €** (slide 82).

![ME03-slide12.png](attachments/ME03-slide12.png)
*Printed slide 81 (PDF p. 12): relative weight, case mix, CMI and base rate — the definitions the formulas use.*

<a id="1-3-case-mix-and-case-mix-index-slide-81"></a>
### 1.3 Case mix and case-mix index (slide 81)

> **Case mix (patient mix, CM)** is the **sum of all relative weights** of all patients → the mix of patients.
>
> **Case Mix Index (CMI)** is the **average DRG relative weight** for all treated patients of a hospital or unit: **CMI = CM / #patients**.

<a id="1-4-length-of-stay-bounds-slide-83"></a>
### 1.4 Length-of-stay bounds (slide 83)

Each DRG has an **average LOS**, a **lower bound** and an **upper bound**. In the deck's G23C example: actual LOS 5 days, average 3.0, lower bound 2, upper bound 6.

The payment graph on the same slide shows the rule:

- below the lower bound: payment is **reduced** (1 day → 2257.14 € instead of 3225.92 €);
- **between** the bounds: payment is **constant** (3225.92 € at 2, 3, 5 and 6 days);
- above the upper bound: payment **increases per day** (7 days → 3544.97 €, 8 → 3864.02 €, 9 → 4183.06 €, 10 → 4502.11 €).

![ME03-slide14.png](attachments/ME03-slide14.png)
*Printed slide 83 (PDF p. 14): the payment curve — flat between the bounds, falling below, rising above.*

<a id="1-5-patient-record-slide-92"></a>
### 1.5 Patient record (slide 92)

> The **patient record** is the ordered set of documents that contain all medical, patient-related data — findings, considerations, test results and treatment information, written by nurses and clinicians.

Hippocrates' two goals (slide 92): it should accurately reflect the **course of the disease** and indicate its **possible causes**.

<a id="1-6-the-three-record-structures-slides-9293"></a>
### 1.6 The three record structures (slides 92–93)

| structure | ordering principle | example on the slide |
|---|---|---|
| **time-oriented** | strictly chronological | a day-by-day diary; good for narrative, but **trend analysis is difficult** (following one blood parameter means reading everything) |
| **source-oriented** | by **method/source** (visits, laboratory, X-ray), chronological within each section | "Visits: Feb 21 …, Mar 4 …; Laboratory: Feb 21 …, Mar 4 …" |
| **problem-oriented** | by **problem**, each entry in SOAP form | "Problem 1: Acute bronchitis — S: …, O: …, A: …, P: …" |

**Today (slide 93):** records are generally **source-oriented**, ordered by methods with chronological order inside each section; inside the "clinical notes" section the entries are **problem-oriented (SOAP)**.

<a id="1-7-soap-slide-93-four-labelled-parts"></a>
### 1.7 SOAP (slide 93 — four labelled parts)

| letter | part | definition on the slide |
|---|---|---|
| **S** | Subjective | the complaints **as phrased by the patient** |
| **O** | Objective | the findings of clinician and nurses |
| **A** | Assessment | the test results and conclusions, such as a diagnosis |
| **P** | Plan | the medical plan, e.g. treatment |

---

<a id="2-intuition-and-analogies"></a>
## 2. Intuition and analogies

| concept | analogy |
|---|---|
| DRG | a fixed-price menu: the dish (diagnosis group) has one price, however long you sit at the table (within limits) |
| relative weight | the price multiplier of the dish — lobster costs more than soup |
| base rate | the currency exchange rate that turns multipliers into euros |
| case mix | the total "value" of all dishes sold |
| case-mix index | the average price per dish — a measure of how expensive the hospital's menu is |
| LOS bounds | a parking ticket: 2 hours included, less costs less, more costs extra |
| source-oriented record | a filing cabinet by department (labs here, X-rays there) |
| problem-oriented record | one folder per diagnosis, with everything about it inside |
| SOAP | a structured doctor's note: what the patient says, what I measure, what I conclude, what I do |

---

<a id="3-formulas-one-line-each"></a>
## 3. Formulas (one line each)

```
cost of one case        = relative weight × base rate
revenue of a department = CMI × base rate × number of cases
case mix (CM)           = Σ relative weights of all patients
case-mix index (CMI)    = CM / number of patients
profit                  = revenue − real cost
```

All of them use the same two ingredients — a **weight** and the **base rate** — which is why confusing CM with CMI is the classic error: CM is a **sum**, CMI is an **average**.

---

<a id="4-the-two-worked-calculations-verified-by-recomputation"></a>
## 4. The two worked calculations (verified by recomputation)

<a id="4-1-exercise-5-one-patient-g23c-weight-1-5-base-rate-3-000"></a>
### 4.1 Exercise 5 — one patient, G23C, weight 1.5, base rate 3 000 €

```
cost = relative weight × base rate
     = 1.5 × 3 000.00 €
     = 4 500.00 €
```

> **Sample solution:** 1.5 × 3 000,00 EUR = 4 500,00 EUR. **Matches.**
>
> **Verified by recomputation** with python: `1.5 * 3000 = 4500.0`.

<a id="4-2-exercise-7-radiology-50-patients-cmi-2-0-real-cost-200-000-base-rate-3-000"></a>
### 4.2 Exercise 7 — radiology, 50 patients, CMI 2.0, real cost 200 000 €, base rate 3 000 €

```
revenue = CMI × base rate × patients
        = 2.0 × 3 000.00 € × 50
        = 300 000.00 €

profit  = revenue − real cost
        = 300 000.00 € − 200 000.00 €
        = 100 000.00 €
```

> **Sample solution:** 50 × 2.0 × 3 000,00 EUR = 300 000,00 EUR; profit = 300 000,00 − 200 000,00 = **100 000,00 EUR**. **Matches.**
>
> **Verified by recomputation** with python: `50*2.0*3000 = 300000.0`, `−200000 = 100000.0`.

<a id="4-3-cross-checks-against-the-deck-s-own-numbers"></a>
### 4.3 Cross-checks against the deck's own numbers

| slide | arithmetic | result |
|---|---|---|
| 82 | 2.107 × 3544.97 € | 7 469.25 € — matches the slide |
| 85 | hospital A: 500 × 2 000 € | 1 000 000 € — matches |
| 85 | hospital B: 3 000 × 2 000 € | 6 000 000 € — matches |
| 85 | unit A: 200 × 2 000 € | 400 000 € — matches |
| 85 | unit B: 160 × 2 000 € | 320 000 € — matches |

---

<a id="5-the-drg-section-answer-test-exam-2-1-5-points"></a>
## 5. The DRG section answer (test exam 2.1, 5 points)

The test exam asks exactly this, with the points printed:

**(a) What are the problems without DRG? [2 pts]**
> **Sample solution:** "The bill was paid" without the need of increasing the cost effectiveness · performance-oriented payment was not possible · comparison between different hospitals was not possible.

**(b) Describe the terms Case-Mix and Case-Mix-Index? [2 pts]**
> **Sample solution:** Case mix (patient mix, CM): **sum of all relative weights of all patients**. Case Mix Index (CMI) is the **average DRG relative weight** for all treated patients of a hospital/unit → **CMI = CM / #patients**.

**(c) Which classification systems are used for the German DRG grouping? [1 pt]**
> **Sample solution:** **ICD** (International Classification of Disease) and **OPS** (Operation Procedure Code).

**Full-mark version, with the context the slide gives (slides 71–74):** the DRG system replaces procedure-based payment by **diagnosis-based** payment, because paying per procedure rewards doing more procedures; it groups cases so that they are resource-homogeneous and comparable, uses the diagnosis plus procedures, age, gender, discharge status and complications to group, and pays a fixed price per group (weight × base rate) — which makes cost transparency, quality management and cost containment possible.

---

<a id="6-the-patient-record-in-one-page"></a>
## 6. The patient record in one page

| structure | order | strength | weakness |
|---|---|---|---|
| time-oriented | chronological | natural narrative, good for the course of a disease | **trend analysis is difficult** (slide 93) |
| source-oriented | by method/source, then chronological | easy to file and to find a department's data | the patient's problems are scattered across sections |
| problem-oriented | by problem, each in SOAP | one problem, one place; supports reasoning | needs discipline; duplicates data across problems |

- **Today:** source-oriented overall, problem-oriented inside "clinical notes" (slide 93).
- **SOAP:** Subjective (patient's words) · Objective (clinician's findings) · Assessment (results and conclusions, e.g. diagnosis) · Plan (treatment).
- **Five uses (slide 94):** (i) supporting patient care — evaluation/decision making and shared information; (ii) a **legal report** of medical actions; (iii) supporting **research** — clinical research, epidemiology, quality of care, post-marketing surveillance; (iv) **educating clinicians**; (v) **healthcare management and services** — billing and reimbursement, pre-authorisation, organisational issues, cost management.
- **Paper vs computer (slides 93–95):** paper is at one place only, free text, variable order, possibly illegible/incomplete/ambiguous, must be transcribed for analysis, cannot give reminders. The computer-based record enables all of that, but is still used on a small scale and needs easy-to-use systems and devices.

![ME03-slide24.png](attachments/ME03-slide24.png)
*Printed slide 93 (PDF p. 24): SOAP definitions and the source-oriented vs problem-oriented examples.*

---

<a id="7-all-10-week-3-exercises-with-the-sample-solutions"></a>
## 7. All 10 week-3 exercises with the sample solutions

**E1. "What is the main idea of Diagnosis Related Groups?"**
> **Sample solution:** patients within each group (category) are clinically similar and are expected to use the same level of hospital resources.

**E2. "What are the main goals of introducing a DRG system?"**
> **Sample solution:** increasing the transparency of the performance of each unit · quality management · containing the costs in the health system.

**E3. "Right or wrong? The Case Mix of a hospital is the average DRG relative weight for all treated patients."**
> **Sample solution:** **Wrong** — CMI is the average; CM is the sum of all weights.

**E4. "Name the two classification systems that are used for DRG grouping in Germany!"**
> **Sample solution:** ICD-10 (International Classification of Diseases) and OPS (Operation and Procedures).

**E5. "A patient is classified as G23C with a relative weight of 1.5. Please calculate the costs using a base rate of 3 000.00 EUR."**
> **Sample solution:** 1.5 × 3 000.00 EUR = **4 500.00 EUR**.

**E6. "Right or wrong: Between the lower and upper bound of the LOS the hospital will get the same money irrespective of the actual LOS."**
> **Sample solution:** **Right** — only if the actual LOS is out of bounds will the hospital earn more or less money.

**E7. "The department of radiology has real costs of 200 000.00 EUR for 50 patients and a CMI of 2.0. Calculate the profit (base rate 3 000.00 EUR)."**
> **Sample solution:** 50 × 2.0 × 3 000.00 = **300 000.00 EUR** revenue; profit = 300 000.00 − 200 000.00 = **100 000.00 EUR**.

**E8. "Name the three structures of medical records!"**
> **Sample solution:** time-oriented · source-oriented · problem-oriented.

**E9. "Name the four parts of SOAP!"**
> **Sample solution:** Subjective · Objective · Assessment · Plan.

**E10. "Name three ways of using the patient record today!"**
> **Sample solution:** supporting patient care · a legal report of medical actions · supporting research · educating clinicians · healthcare management and services (any three).

---

<a id="8-traps-and-true-false-drills"></a>
## 8. Traps and true/false drills

| statement | verdict | why |
|---|---|---|
| Case mix is the average relative weight. | **false** | CM is the **sum**; CMI is the average (slide 81) |
| CMI = CM × number of patients. | **false** | CMI = CM / #patients |
| A hospital with a high CMI necessarily treats more patients. | **false** | CMI is an average weight, not a count |
| DRG payment uses the procedure as the main criterion. | **false** | the **diagnosis** is the main criterion; procedures are one grouping input (slide 74) |
| Paying per procedure creates an incentive to do more procedures. | **true** | that is the deck's argument for diagnosis-based payment (slide 74) |
| Between the LOS bounds the payment is constant. | **true** | slide 83 graph, flat line 2–6 days |
| Below the lower bound the payment is reduced. | **true** | 1 day → 2257.14 € instead of 3225.92 € |
| Above the upper bound the payment rises per day. | **true** | 7 → 3544.97 € … 10 → 4502.11 € |
| Relative weights are fixed and never recalculated. | **false** | recalculated yearly by hospitals and payers (slide 81) |
| The base rate is negotiated by each hospital. | **false** | statewide value defined by InEK (slide 81) |
| ICD-10 codes procedures; OPS codes diagnoses. | **false** | the reverse: ICD = diagnoses, OPS = procedures |
| SOAP is used in time-oriented records. | **false** | SOAP belongs to problem-oriented records (slide 93; test-exam 1.5) |
| Source-oriented records are ordered by problem. | **false** | by method/source |
| Time-oriented records make trend analysis easy. | **false** | the slide says difficult |
| The patient record is used only for patient care. | **false** | five uses, from legal report to cost management (slide 94) |

---

<a id="9-one-page-recall-sheet"></a>
## 9. One-page recall sheet

- **DRG:** groups clinically similar patients with similar resource use; grouper uses ICD diagnoses, procedures, age, gender, discharge status, complications (slide 71).
- **Problems without DRG:** bill paid regardless of cost-effectiveness · no performance-based payment · no hospital comparison (slide 72).
- **Goals:** transparency · quality management · cost containment (slide 74).
- **Payment:** cost = **relative weight × base rate**; weights recalculated yearly; base rate statewide (InEK), 3544.97 € in 2019 (slides 81–82).
- **CM = Σ weights**; **CMI = CM / #patients**; revenue = CMI × base rate × cases (slide 81).
- **LOS:** below lower bound → less; between → constant; above upper → more per day (slide 83).
- **Record structures:** time- (chronological, trend analysis hard) · source- (by method) · problem-oriented (by problem, SOAP) (slides 92–93).
- **SOAP:** Subjective · Objective · Assessment · Plan (slide 93).
- **Uses:** care · legal · research · education · management/billing (slide 94).
- **Exam:** test 2.1 (2+2+1) — problems, CM/CMI, ICD-10 + OPS.

---

<a id="10-sources"></a>
## 10. Sources

- Read in full: `03/ME-WS2025-03-handout.pdf` (26 pages; printed slides 70–95), `03/ME-WS2025-03-Exercises.pdf` (10 questions), `03/ME-WS2025-03-Solutions.pdf` (3 pages), `ME-WS2025-TestExam.pdf` p. 3 and `…-Solutions.pdf` (question 2.1 with its 2+2+1 points).
- **All numbers verified by recomputation** (python): 1.5 × 3000 = 4500 · 50 × 2.0 × 3000 = 300 000, profit 100 000 · 2.107 × 3544.97 = 7469.25 · 500 × 2000 = 1 000 000 · 3000 × 2000 = 6 000 000 · 200 × 2000 = 400 000 · 160 × 2000 = 320 000.
- **Slide arithmetic that does not check out:** the UKE example (slide 86) prints "127.468 × 4.146,49 EUR = 528.544.472 EUR"; the product is **528 544 787.32**. The note does not use that figure. It does not affect any exam answer.
- **Sample solutions are the lecturer's**, labelled as such; there is no final-exam answer key.
- Embeds: `ME03-slide12.png` (printed 81, payment terms), `ME03-slide14.png` (printed 83, LOS graph), `ME03-slide24.png` (printed 93, SOAP and the three record structures).

**Related:** [ME Final Exam – Study Guide](exam-prep.md) · [02. Hospital Information Systems and Medical Classification](02-hospital-information-systems-and-medical-classification.md) · [04. Biomedical Signals, Ultrasound and X-ray](04-biomedical-signals-ultrasound-and-x-ray.md)
