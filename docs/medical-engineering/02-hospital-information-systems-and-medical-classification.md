> **Scope:** information processing system vs process control system; the IPS environment and error checking; data processing; database management in a hospital (concurrency, access, integrity, transactions, backup); the semantic triangle; classification vs nomenclature; coding problems and their two solutions; ICD-10, MeSH, SNOMED and the DRG context.
>
> **Sources:** `02/ME-WS2025-02-handout.pdf` (32 pages, printed slides 38–69), `02/ME-WS2025-02-Exercises.pdf` + `…-Solutions.pdf` (10 questions), `ME-WS2025-TestExam-Solutions.pdf` (items 1.4, 1.12, 1.13).
>
> **Exam weight:** Exercise 1 material (right/wrong + 1-point free text) — items 1.4, 1.12 and 1.13 of the test exam come from this chapter. Classification vs nomenclature is also a plausible 4–5-point sub-question inside Exercise 2, because it is easy to mark and appears in the sample solutions.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| script section | content | slides (printed) |
|---|---|---|
| 3.1 | IPS vs PCS, environment, data entry, error checking, user interface, data processing | 40–45 |
| 3.2 | DBMS, paper vs computer record, data control (concurrency, access, integrity, transactions, security) | 47–51 |
| 3.3 | coding and classification, semantic triangle, requirements, nomenclature, code types, coding problems | 53–60 |
| 3.4 | ICD-10, ICHI, SNOMED / SNOMED CT, MeSH, DRG | 62–69 |

> **Numbering note, said once:** the deck uses the script numbering **3.1–3.4**; `ME-00-handout.pdf` puts this material under **topic 2** ("Hospital Information Systems and Medical Classification"). Printed slide number = **PDF page + 37** in this deck.

> **The one sentence this chapter is built on:** a hospital information system is only as good as its data entry, and coding is the compromise that makes that data machine-readable at the price of expressiveness.

---

<a id="1-definitions"></a>
## 1. Definitions

<a id="1-1-information-processing-system-and-process-control-system-slide-41"></a>
### 1.1 Information processing system and process control system (slide 41)

> **Information Processing System (IPS):** systems used to provide the clinician with data for decision making.
>
> **Process Control System (PCS):** a system that automatically controls activities by using senses and adjusting process parameters.

Hardware + software = the computer system (slide 41). The purpose of patient data collection is to give the clinician **information**; combined with knowledge, data is the basis for decision making (slide 40). The computer is better at acquisition, storage and processing than at decision making and treatment (slide 40).

<a id="1-2-the-environment-of-an-ips-slide-41-five-parts"></a>
### 1.2 The environment of an IPS (slide 41 — five parts)

> the user · data entry · the user interface · data-processing software · data presentation

This list is the answer to test-exam item 1.12 (see §6).

<a id="1-3-syntactic-and-semantic-errors-slide-42"></a>
### 1.3 Syntactic and semantic errors (slide 42)

| type | what is checked | example |
|---|---|---|
| **syntactic** | format/standard compliance — the computer can detect it automatically | a calendar date written as `17/03/2016` |
| **semantic** | plausibility: min/max ranges, and values in relation to other values | `weight: 75 kg and age: 10 month` |

Error reduction measures on the slide: **on-line feedback**, and **asking the patient directly** if present.

<a id="1-4-database-management-system-slide-47"></a>
### 1.4 Database management system (slide 47)

> A **DBMS** supports the storage and retrieval of data, the control of data access, and the logging of all transactions (log file).

Related terms: mass storage device · database · file · record. The **patient record** is "an ordered set of documents that contain all medical, patient-related data" with subgroups: patient history, physical examination, laboratory results, images, biological signals.

**Paper vs computer-based record (slide 47):** paper is static, exists in one place only, has a fixed order, and searching means browsing every page.

<a id="1-5-the-five-aspects-of-data-control-slides-5051"></a>
### 1.5 The five aspects of data control (slides 50–51)

| aspect | what it solves |
|---|---|
| **concurrency control** | simultaneous use: the DBMS blocks a record while one user edits it (e.g. radiology appointments) |
| **access control** | unauthorised use: log-on with password, roles decide which parts (financial, drugs, medical actions) a user sees |
| **integrity and consistency control** | data must be stored correctly: rules/constraints must be fulfilled |
| **transaction processing** | an operation is only committed if **all** its instructions succeed; partial execution leaves an inconsistent state (surgery planning: surgeon, OP room, anaesthetist) |
| **data security** | corruption by external causes: backup plus a log entry per transaction for restore |

**Redundancy** — not defined in 3.1–3.4. The course mentions it only as a benefit of informatics ("decreased redundancy", slide 14): the same fact stored once instead of in several unlinked places. Treat this definition as derived.

<a id="1-6-semantic-triangle-slide-54"></a>
### 1.6 Semantic triangle (slide 54)

| corner | meaning on the slide |
|---|---|
| **object (referent)** | a particular thing in reality; concrete |
| **concept (thought)** | formed by using common properties |
| **term (symbol)** | a designation of a concept or an object by a linguistic expression |

The exam-relevant point: the **term** is a linguistic designation, not the object itself (test-exam week-2 exercise 5 → *Wrong*).

<a id="1-7-classification-nomenclature-thesaurus-slides-5657"></a>
### 1.7 Classification, nomenclature, thesaurus (slides 56–57)

> **Classification:** an ordered system of concepts within a domain, with implicit or explicit ordering principles. The word has two meanings: *designing* a classification, and *coding/describing an object* by using its codes or terms.

> **Nomenclature:** "codes are assigned to medical concepts, and medical concepts can be combined according to specific rules to form complex concepts …"

> **Thesaurus:** a list of terms for an application area (diagnostic terms, laboratory tests) that also contains **synonyms** — a controlled vocabulary.

**Classification vs nomenclature, in the deck's own words (slide 57):**

- classification: codes are **predefined** → useful in **retrieval of records for patients**;
- nomenclature: the user is **free to combine** codes → useful in **producing standard reports**.

<a id="1-8-code-systems-named-in-this-chapter"></a>
### 1.8 Code systems named in this chapter

| system | issuer / maintenance | structure | purpose |
|---|---|---|---|
| **ICD-10** (slide 62) | WHO (international); DIMDI for ICD-10-GM | three digits minimum, optional fourth digit (0–7 detail, 8 "other", 9 "unspecified"), grouped into chapters | classification of diseases; in Germany a parameter of DRG grouping |
| **MeSH** (slide 67) | National Library of Medicine (NLM) | 13-level hierarchy, alphabetic + hierarchical; 2016: 27,883 descriptors, >87,000 entry terms | indexing and cataloguing biomedical literature (MEDLINE) |
| **SNOMED** (slide 65) | first published 1975 | **multiaxial, 11 axes**, each a complete hierarchical classification | clinical terminology |
| **SNOMED CT** (slide 65) | IHTSDO since 2007 | concept codes (>311,000 in 2011), descriptions, relationships (>1,360,000 is-a), reference sets | **terminology**, no longer a classification |
| **OPS** (slide 53) | — | operation/procedure codes | the procedure side of German DRG grouping (detailed in chapter 03) |

![ME02-slide28.png](attachments/ME02-slide28.png)
*Printed slide 65 (PDF p. 28): SNOMED's 11 axes on the left, the four SNOMED CT components on the right.*

---

<a id="2-intuition-and-analogies"></a>
## 2. Intuition and analogies

| concept | analogy |
|---|---|
| IPS vs PCS | IPS = a librarian who finds the facts; PCS = a thermostat that acts on them |
| syntactic vs semantic error | `31/02/2020` is impossible by the calendar (semantic); `2020-02-31` is the wrong format (syntactic) |
| semantic triangle | word / thought / thing — the map, the idea, the territory |
| classification | a fixed menu: you may order only what is printed |
| nomenclature | à la carte: you combine components by the rules of the kitchen |
| thesaurus | a menu with "also known as" lines for every dish |
| DBMS transaction | a surgical checklist: either the whole operation is prepared or it does not start |

---

<a id="3-the-ips-drawn"></a>
## 3. The IPS, drawn

```
        ┌───────────────────────────────┐
        │            USER               │  (domain expert, occasional user, routine user)
        └───────────────┬───────────────┘
                        │  input
                        ▼
                 ┌─────────────┐
                 │  DATA ENTRY │ ◄── manual (form) or automatic (ECG, monitor, barcode, OCR, voice)
                 └──────┬──────┘
                        │   ← syntactic check (format) and semantic check (range, cross-value)
                        ▼
   ┌───────────────────────────────────────────────┐
   │              COMPUTER SYSTEM                  │
   │   hardware  +  software  +  data              │
   │   data processing: sort · store/retrieve ·    │
   │   compute · transform                         │
   └───────────────────────┬───────────────────────┘
                           │
                           ▼
                  ┌─────────────────┐
                  │ DATA PRESENTATION│
                  └────────┬────────┘
                           │  output
                           ▼
        ┌───────────────────────────────┐
        │      USER INTERFACE           │  (character-based or GUI; must be consistent)
        └───────────────────────────────┘
```

![ME02-slide4.png](attachments/ME02-slide4.png)
*Printed slide 41 (PDF p. 4): the deck's own figure — user, user interface, computer system with hardware/software/data, and the surrounding procedures (log-in, backup).*

**Where error checking sits:** at **data entry**, before the data reaches the database — syntactic checks are automatic (format masks), semantic checks need ranges and relations to other values (slide 42).

---

<a id="4-classification-vs-nomenclature"></a>
## 4. Classification vs nomenclature

| | classification | nomenclature |
|---|---|---|
| who assigns the code | the classification's authors; codes are **predefined** | the user; concepts are combined **by rules** |
| can the user combine | no — the class already exists | yes — that is the point |
| typical use (slide 57) | **retrieval of records for patients** | **producing standard reports** |
| examples | ICD-10, DRG, age classes, ECG abnormality classes | SNOMED (classic); MeSH is a *thesaurus* — a related but different construct |
| risk | not every combination is reasonable or unambiguous → mutual exclusiveness is violated | combination rules must be followed or the concept becomes meaningless |

**Requirements for a classification (slide 56, three of them are enough for the exercise):** domain completeness · non-overlapping classes (mutual exclusiveness) · suitable for its purpose · homogeneous ordering (one principle per level) · clear criteria for class boundaries · unambiguous and complete application guidelines · appropriate level of detail. For computer-assisted coding additionally: synonyms and lexical variations, and insensitivity to spelling errors.

![ME02-slide20.png](attachments/ME02-slide20.png)
*Printed slide 57 (PDF p. 20): the classification/nomenclature contrast and the thesaurus definition.*

**Why classifications break (slide 59):** combination codes produce combinations that are neither reasonable nor unambiguous (the slide's example: *larynx, removal, tube* — which structure was removed?). Remedies: semantic/syntactic categories (etiology, location, pathology) and **exclusion statements** when ordering principles overlap. Classifications are also dynamic — research results must be integrable.

**The coding problem (slide 59):** the language in the patient record differs from the language of the classification, so a generated code may not fully represent the patient's data. Two solutions:

1. **morpho-semantic analysis** — decompose words into their parts, group similar stems, and find the corresponding index in the classification;
2. **thesaurus analysis** — find synonym expressions in the classification.

---

<a id="5-week-2-exercises-with-the-sample-solutions"></a>
## 5. Week-2 exercises with the sample solutions

Ten questions, sample solutions quoted (these are the lecturer's answers for the exercises, not exam answers).

**E1. "Describe the difference between an Information Processing System and a Process Control System!"**
> **Sample solution:** IPS — used to provide the clinician with data for decision making; PCS — automatically controls activities by using senses and adjusting process parameters.

**E2. "Name the two types of error checking in an IPS!"**
> **Sample solution:** syntactic error checking · semantic error checking.

**E3. "Name three typical examples for data processing in an IPS!"**
> **Sample solution:** data sorting · data storage and retrieval · computations · data transformation · data presentation (any three).

**E4. "Describe the aspect 'integrity and consistency control' of the DBMS in a hospital."**
> **Sample solution:** data has to be stored correctly (by formalisms), e.g. codes with syntactic error checking; a number of rules are defined that should be fulfilled.

**E5. "Right or Wrong? In the Semantic Triangle the 'Term' is a concrete description of the object."**
> **Sample solution:** **Wrong.** Term (symbol) is a designation by a linguistic expression of a concept or an object (e.g. D-O-G).

**E6. "Name three requirements for a classification!"**
> **Sample solution:** domain completeness · non-overlapping classes (mutual exclusiveness) · suitable for its purpose · homogeneous ordering (one principle per level) · clear criteria for class boundaries …

**E7. "Right or Wrong? In a nomenclature the user is free to combine codes."**
> **Sample solution:** **Right** … but sometimes according to specific rules to form complex concepts.

**E8. "Describe the two solutions for the coding problem."**
> **Sample solution:** morpho-semantic analysis of the input (decompose words into parts, group similar stems, find the corresponding index) · thesaurus analysis of the input (find synonym expressions in the classification).

**E9. "What is the ICD-10?"**
> **Sample solution:** International Classification of Diseases (Revision 10); classification system maintained by the World Health Organization (WHO).

**E10. "Where can we find Medical Subject Headings (MeSH)?"**
> **Sample solution:** keywords in scientific papers. *(The slides add: MeSH is maintained by the NLM and used for indexing MEDLINE, slide 67.)*

---

<a id="6-recurring-exam-questions"></a>
## 6. Recurring exam questions

<a id="6-1-test-exam-items-from-this-chapter"></a>
### 6.1 Test-exam items from this chapter

| item | statement | verdict (sample solution) | reason |
|---|---|---|---|
| 1.4 | SNOMED is a multiaxial system with 11 axes, each axis forms a complete hierarchical classification system. | **Right** | slide 65: classic SNOMED, 11 axes |
| 1.12 | Name all parts of the environment of an IPS! | free text (1 pt) | user · data entry · user interface · data-processing software · data presentation |
| 1.13 | Describe the difference between classification and nomenclature! | free text (1 pt) | classification codes are predefined → retrieval of records; nomenclature codes are combinable → standard reports |

<a id="6-2-week-2-right-wrong-items"></a>
### 6.2 Week-2 right/wrong items

The only two in the week-2 sheet are E5 (semantic triangle → Wrong) and E7 (nomenclature → Right); both are quoted with their sample solutions in §5.

<a id="6-3-how-this-chapter-is-likely-to-be-examined"></a>
### 6.3 How this chapter is likely to be examined

- **Exercise 1:** the T/F items above plus 1.12/1.13; expect "which is the IPS environment" or "which is a syntactic error" to reappear in another wording.
- **Exercise 2:** classification vs nomenclature, the five data-control aspects, or the ICD/MeSH/SNOMED table are all plausible 4–6-point sub-questions — they are short to mark, which is why the test exam uses DRG and windowing instead.

---

<a id="7-traps-and-true-false-drills"></a>
## 7. Traps and true/false drills

| statement | verdict | why |
|---|---|---|
| An IPS controls a process automatically. | **false** | that is a process control system (slide 41) |
| The IPS environment has five parts. | **true** | user, data entry, user interface, processing software, presentation (slide 41) |
| Checking a value against a min/max range is syntactic checking. | **false** | that is semantic checking (slide 42) |
| "weight: 75 kg and age: 10 month" is a syntactic error. | **false** | plausible-looking format, implausible relation → semantic |
| In the semantic triangle, the term is the object itself. | **false** | the term is a linguistic designation (slide 54) |
| A classification's codes can be freely combined by the user. | **false** | that is a nomenclature (slide 57) |
| Classification is useful for standard reports; nomenclature for record retrieval. | **false** | the slide says the opposite: classification → retrieval, nomenclature → reports |
| SNOMED CT is still a classification system. | **false** | slide 65: "now a terminology system and no classification system" |
| Classic SNOMED had 11 axes. | **true** | slide 65 (the NIH screenshot on slide 57 says seven — see §9) |
| ICD-10 is maintained by the NLM. | **false** | WHO (DIMDI for ICD-10-GM) |
| MeSH is used for DRG grouping. | **false** | MeSH indexes literature; DRG uses ICD-10 + OPS |
| A thesaurus contains synonyms for an application area. | **true** | slide 57 |
| Integrity control and access control are the same DBMS aspect. | **false** | slides 50–51 list them separately |
| A transaction may be partially committed. | **false** | partial execution leaves an inconsistent state (slide 51) |
| Backup plus a transaction log restores data after a disk crash. | **true** | slide 51 (data security) |

---

<a id="8-one-page-recall-sheet"></a>
## 8. One-page recall sheet

- **IPS:** provides data for decision making. **PCS:** controls processes automatically (slide 41).
- **IPS environment (5):** user · data entry · user interface · data-processing software · data presentation.
- **Errors:** syntactic = format (date mask) · semantic = range and cross-value plausibility (`75 kg, 10 months`).
- **DBMS:** storage/retrieval · access control · transaction log. **Data control (5):** concurrency · access · integrity & consistency · transactions · security (backup + log).
- **Semantic triangle:** object (concrete) — concept (common properties) — term (linguistic designation).
- **Classification:** predefined codes, ordered concepts, mutual exclusiveness → retrieval.
- **Nomenclature:** concepts + combination rules → standard reports.
- **Thesaurus:** terms + synonyms = controlled vocabulary.
- **Codes:** numeric · mnemonic (CAR) · hierarchical (ICD) · combination (DRG).
- **ICD-10:** WHO; 3 digits + optional 4th; DRG parameter. **MeSH:** NLM; 13 levels; indexes MEDLINE. **SNOMED:** 11 axes (1975). **SNOMED CT:** terminology, 4 components (concepts, descriptions, relationships, reference sets).
- **Exam:** Exercise 1 items 1.4, 1.12, 1.13; classification vs nomenclature is the most quotable answer in the chapter.

---

<a id="9-sources"></a>
## 9. Sources

- Read in full: `02/ME-WS2025-02-handout.pdf` (32 pages; printed slides 38–69), `02/ME-WS2025-02-Exercises.pdf` (1 page, 10 questions), `02/ME-WS2025-02-Solutions.pdf` (3 pages), `ME-WS2025-TestExam-Solutions.pdf` (items 1.4, 1.12, 1.13).
- **Printed slide = PDF page + 37** in this deck; image files are named by PDF page and captioned with both.
- **Material conflict, flagged:** the slide-57 screenshot (NIH/UMLS) describes SNOMED as having **seven** axes, while slide 65 states **11 axes** for classic SNOMED. The test exam marks "11 axes" as **Right**, so 11 is the exam answer; the screenshot refers to a different SNOMED edition.
- **Derived, not on the slides:** the definition of redundancy (only "decreased redundancy" appears, slide 14).
- Embeds: `ME02-slide4.png` (printed 41, IPS/PCS + environment), `ME02-slide20.png` (printed 57, classification/nomenclature), `ME02-slide28.png` (printed 65, SNOMED axes and SNOMED CT).

**Related:** [ME Final Exam – Study Guide](exam-prep.md) · [01. Introduction to Medical Engineering and Informatics](01-introduction-to-medical-engineering-and-informatics.md) · [03. DRG and the Patient Record](03-drg-and-the-patient-record.md)
