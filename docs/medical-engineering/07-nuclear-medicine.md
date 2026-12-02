> **Scope:** functional vs morphological imaging; radionuclides, radiotracers and their requirements; the three radionuclide techniques (static/dynamic planar scintigraphy, SPECT, PET); the gamma camera (collimator → scintillator → photomultiplier → computer); annihilation and 511 keV coincidence detection; PET problems and applications; PET/CT; limitations.
>
> **Sources:** `05/ME-WS2025-05-handout.pdf` **pages 45–72 only** (printed slides 170–197, script 4.6 parts 1–2); the **nuclear-medicine block** of `05/ME-WS2025-05-Exercises.pdf` + `…-Solutions.pdf` (6 questions, week 5).
>
> **Exam weight:** the week-5 questions (three techniques, gamma-ray T/F, radiotracer requirements, camera components, scintillator, annihilation). **No test-exam item covers nuclear medicine** — the test exam's 1.10 is CT vs MRI, and the "gamma rays" T/F is week-5 exercise 13, not a test-exam item.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| topic | slides (printed) |
|---|---|
| history 1946 → 1990s | 171 |
| definition, the three techniques | 172 |
| radiotracers: ideal properties, iodine, 99mTc | 174–175 |
| gamma camera and its four components | 176–178 |
| collimators, line of response | 179–181 |
| detectors, NaI(Tl) | 182 |
| PET vs SPECT | 184 |
| PET history, how it works, annihilation, image generation | 185–189 |
| PET problems, applications, limitations | 190–194 |
| PET/CT, challenges | 195–196 |

> **Numbering note, said once:** script **4.6**, `ME-00` topic **7** ("Nuclear Medicine"). The shared PDF is CT (1–18), MRI (19–44), nuclear medicine (45–72); this note uses **only 45–72**. Printed slide = **PDF page + 125**.

> **The one sentence this chapter is built on:** in nuclear medicine the patient *is* the source — a radioactive tracer emits the signal from inside, and the camera's job is to find out where it came from.

---

<a id="1-definitions"></a>
## 1. Definitions

<a id="1-1-nuclear-medicine-slide-172"></a>
### 1.1 Nuclear medicine (slide 172)

> A branch of medicine that uses **radiation** to provide information about a person's **anatomy and the functioning of specific organs** — cancer, heart disease, thyroid disorders, bone fractures; in some cases radiation is used to treat the condition.

That double purpose is the functional-vs-morphological distinction: CT and X-ray show structure; nuclear medicine shows **where a biochemical process happens**.

<a id="1-2-radionuclide-radiopharmaceutical-tracer-slides-172175"></a>
### 1.2 Radionuclide, radiopharmaceutical, tracer (slides 172–175)

| term | meaning on the slides |
|---|---|
| **radionuclide** | an unstable atomic nucleus that decays and emits radiation |
| **radiopharmaceutical** | the radioactive substance administered to the patient; e.g. **99mTc** (technetium-99m), the most commonly used isotope |
| **tracer** | the radiopharmaceutical chemically incorporated into a biologically active molecule, so that it concentrates where that molecule is used; **iodine** is taken up by the thyroid (slide 174) |

**99mTc (slide 175):** ideal **~6 h half-life**, **no beta emission**; its parent **99Mo** comes from a nuclear reactor with **~66 h** half-life; 99mTc can be produced locally from a radionuclide **generator**.

**Ideal radiotracer (slide 174):** no secondary emissions (minimise dose) · half-life matched to the scan time (minimise dose) · non-toxic · **Eγ ≈ 100–550 keV** (penetrating enough to leave the body, low enough to be stopped by the detector) · producible locally or semi-locally.

<a id="1-3-gamma-rays-and-the-energy-gate-slides-174-178"></a>
### 1.3 Gamma rays and the energy gate (slides 174, 178)

Gamma rays arise from the radioactive decay of atomic nuclei (slide 174). The camera sets an **energy gate**: if the detected γ-ray energy lies inside the gate range, one count is binned into the 2D pixel at that position (slide 178).

<a id="1-4-collimator-slides-179181"></a>
### 1.4 Collimator (slides 179–181)

> The **collimator** attenuates γ-rays by absorption or scatter and thereby defines their direction.

- A **parallel-hole** collimator gives a **direct projection** of the activity distribution onto the crystal, with no magnification or reduction (slide 179).
- Other geometries magnify or reduce the image so that small or large organs can be imaged; magnification and sensitivity change with distance.
- **Large hole diameters and short hole lengths give the best sensitivity** (slide 179) — a trade-off against resolution.
- The accepted cylinder defines the **line of response (LoR)** (slide 181).

<a id="1-5-scintillator-slide-182"></a>
### 1.5 Scintillator (slide 182)

> Inorganic scintillators (**NaI(Tl)**) are the most common. **Scintillators are materials that emit visible or UV light following ionisation or excitation.**

The sample solution adds: it absorbs the incoming gamma energy and re-emits it as visible photons.

<a id="1-6-spect-and-pet-slides-172-184"></a>
### 1.6 SPECT and PET (slides 172, 184)

| | SPECT | PET |
|---|---|---|
| full name | Single Photon Emission Computed Tomography | Positron Emission Tomography |
| isotope type | **gamma-ray emitting** isotopes | **positron emitting** isotopes (**β⁺ decay**) |
| detection | single photons through a collimator | **coincidence** of two back-to-back photons |
| tomographic? | yes — projections acquired around the patient `[general]` | yes, plus planar images (slide 189) |

<a id="1-7-annihilation-and-511-kev-slide-188"></a>
### 1.7 Annihilation and 511 keV (slide 188)

> PET radionuclides decay by **positron emission (β⁺)**. The positron is emitted with initial kinetic energy and slows down in the medium; when it comes into close contact with a free or weakly bound **electron**, they **annihilate**. The energy is released as **two back-to-back 511 keV photons**, to conserve momentum.

**511 keV** is the rest-mass energy of the electron/positron pair, split equally between the two photons — a fixed number, not a measured one.

---

<a id="2-intuition-and-analogies"></a>
## 2. Intuition and analogies

| concept | analogy |
|---|---|
| tracer | a lit torch carried by the molecule: wherever the molecule goes, you see the light |
| gamma camera | a pinhole camera with a scintillating screen instead of film |
| collimator | blinkers on a horse: only light from straight ahead reaches the eye |
| scintillator | a screen that flashes when a particle hits it |
| photomultiplier | a whisper amplifier: one photon → a measurable electrical pulse |
| annihilation | two billiard balls that vanish and send two balls flying in opposite directions |
| coincidence detection | two detectors that only count when they flash at the same instant |
| PET/CT | a map with a functional overlay: structure from CT, metabolism from PET |

---

<a id="3-the-gamma-camera"></a>
## 3. The gamma camera

```
        γ-rays from the patient (the patient is the source)
                    │
                    ▼
        ┌───────────────────────┐
        │      COLLIMATOR       │  lead septa; absorbs/scatters all rays
        │  (parallel holes)     │  except those along the accepted cylinder
        └───────────┬───────────┘  → defines the Line of Response
                    ▼
        ┌───────────────────────┐
        │      SCINTILLATOR     │  NaI(Tl): γ energy → flash of visible/UV light
        └───────────┬───────────┘
                    ▼
        ┌───────────────────────┐
        │  PHOTOMULTIPLIER      │  light → electrical pulse; an array gives the
        │  TUBES (array)        │  position (which tubes fired, and how strongly)
        └───────────┬───────────┘
                    ▼
        ┌───────────────────────┐
        │  ELECTRONICS/COMPUTER │  energy gate: inside the window → one count
        │                       │  binned into the 2D pixel; image displayed
        └───────────────────────┘
```

![ME07-slide52.png](attachments/ME07-slide52.png)
*Printed slide 177 (PDF p. 52): the four components — collimator, scintillator, photomultiplier tubes, computer.*

**Why the collimator matters (slide 180):** without it, a point source becomes a broad, blurred disc; with it, the image is a sharp point — at the cost of rejecting most photons, which is why sensitivity and resolution trade off.

![ME07-slide55.png](attachments/ME07-slide55.png)
*Printed slide 180 (PDF p. 55): the same source imaged with and without a collimator.*

---

<a id="4-planar-vs-spect-vs-pet"></a>
## 4. Planar vs SPECT vs PET

| | planar scintigraphy | SPECT | PET |
|---|---|---|---|
| image | 2D **projection** | 3D **tomographic** (camera rotates) | 3D tomographic (coincidence lines) |
| isotope | gamma emitter | gamma emitter (e.g. 99mTc) | positron emitter (e.g. 18F-FDG) |
| collimator | yes | yes | **no** — the coincidence defines the LoR (slide 189) |
| what it measures | activity distribution, static or dynamic | activity distribution in slices | metabolic activity (glucose uptake) |
| typical use | thyroid, bone scan, lung perfusion | bone, cardiac, brain perfusion | oncology, brain (Alzheimer's, epilepsy), cardiac viability |
| resolution `[book]` | lowest | intermediate (~7–10 mm) | best of the three (~4–5 mm) |

The slide-level statement about resolution is qualitative: nuclear medicine images "may not be as clear as with other imaging techniques, such as CT or MRI" (slide 194). The millimetre figures are `[book]`. Typical-use examples beyond the thyroid (slide 174) and the PET applications (slide 191) are `[general]`.

---

<a id="5-annihilation-in-pet-the-2-step-answer"></a>
## 5. Annihilation in PET (the 2-step answer)

**Step 1 — the positron is emitted and travels.** The radionuclide decays by **β⁺ emission**: a positron leaves the nucleus with kinetic energy, slows down in the surrounding medium, and travels **up to a few millimetres** (slides 186, 188).

**Step 2 — annihilation and coincidence.** The slowed positron meets a free or weakly bound electron; both annihilate and their mass is released as **two 511 keV photons emitted back-to-back (~180°)** to conserve momentum. Two detectors that fire within a very short time window define a **line of response** through the annihilation point — no collimator is needed, and the image is built from coincidence events seen at many angles (slides 188–189).

![ME07-slide63.png](attachments/ME07-slide63.png)
*Printed slide 188 (PDF p. 63): β⁺ decay, the annihilation into two 511 keV photons, and the line of response through the tumour.*

**Why this is better than a collimator:** electronic collimation accepts both photons of the pair instead of rejecting all but one direction, so PET has a much higher sensitivity than SPECT `[book]`.

---

<a id="6-the-nuclear-medicine-questions-from-week-5"></a>
## 6. The nuclear-medicine questions from week 5

**NM-1. "Name the three types of radionuclide imaging techniques!"**
> **Sample solution:** static planar scintigraphy · dynamic planar scintigraphy · emission tomography (ECT) — PET and SPECT.

**NM-2. "Right or wrong? Gamma rays have a higher frequency compared to Alpha rays."**
> **Sample solution:** **Right.**

**NM-3. "Name three requirements for an ideal radiotracer in nuclear medicine!"**
> **Sample solution:** no secondary emissions · half-life in respect to scan time · non-toxic, Eγ ~100–550 keV (penetrating enough to escape the body, low enough to be stopped by the detector) · possible to produce locally or semi-locally.

**NM-4. "Name the four main components of a Gamma camera!"**
> **Sample solution:** collimator · scintillator · photomultiplier tubes · computer.

**NM-5. "What is the Scintillator?"**
> **Sample solution:** a material (e.g. inorganic scintillators, NaI(Tl)) that emits visible or UV light following ionisation or excitation; it absorbs the incoming gamma energy and transfers it by re-emitting visible photons.

**NM-6. "Describe the process to start the 'annihilation event' during PET scanning!"**
> **Sample solution:** radionuclides decay by positron emission (beta rays) · the positron is emitted with initial kinetic energy and slows down in the medium · the slowed-down positron comes into close contact with a free or weakly bound electron and they annihilate · the energy of each particle is released as two back-to-back photons to conserve momentum.

The sample solution omits the 511 keV value; the slide (188) states it, so add it in the exam answer.

These six are the nuclear-medicine block of the 17-question week-5 sheet. CT is chapter 05, MRI chapter 06.

---

<a id="7-traps-and-true-false-drills"></a>
## 7. Traps and true/false drills

| statement | verdict | why |
|---|---|---|
| Nuclear medicine shows only anatomy. | **false** | it shows anatomy **and** organ function (slide 172) |
| PET uses gamma-emitting isotopes. | **false** | PET uses **positron** emitters; SPECT uses gamma emitters |
| SPECT uses positron emitters. | **false** | the reverse |
| PET needs a collimator to define the line of response. | **false** | coincidence of the two photons defines it (slide 189) |
| Each annihilation produces one 511 keV photon. | **false** | two photons, back-to-back, 511 keV each |
| The two annihilation photons leave in the same direction. | **false** | ~180° apart, to conserve momentum |
| Gamma rays have a lower frequency than alpha rays. | **false** | gamma has the higher frequency (sample solution) |
| 99mTc has a half-life of about 6 hours. | **true** | slide 175 |
| 99mTc emits beta radiation. | **false** | "no beta emission" |
| A scintillator converts gamma energy into visible light. | **true** | slide 182 |
| A collimator improves sensitivity. | **false** | it defines direction at the cost of rejecting photons; large holes/short length improve sensitivity |
| The collimator defines the line of response. | **true** | slide 181 |
| A random coincidence uses two photons from the same annihilation. | **false** | one photon from each of two annihilations within 4–12 ns (slide 190) |
| About half of PET events are affected by scatter. | **true** | slide 190 |
| PET/CT combines function and structure. | **true** | slide 195 |
| PET has better spatial resolution than CT. | **false** | nuclear medicine resolution is lower than CT/MRI (slide 194) |

---

<a id="8-one-page-recall-sheet"></a>
## 8. One-page recall sheet

- **Nuclear medicine:** radiation for anatomy **and** function; sometimes therapy (slide 172).
- **Techniques:** static planar · dynamic planar · ECT → SPECT (gamma) and PET (positron) (slide 172).
- **Radiotracer:** no secondary emissions · half-life matched to scan · non-toxic · 100–550 keV · local production (slide 174). **99mTc:** ~6 h, no beta; parent 99Mo ~66 h; generator (slide 175).
- **Gamma camera:** collimator → scintillator (NaI(Tl)) → photomultiplier array → electronics/computer; energy gate bins counts into pixels (slides 177–178).
- **Collimator:** parallel-hole = direct projection; geometry defines the LoR; large holes + short length = best sensitivity (slides 179–181).
- **PET:** β⁺ emitter → positron slows → annihilates with an electron → two back-to-back **511 keV** photons → coincidence → LoR without collimator (slides 188–189).
- **Problems:** random coincidences (window 4–12 ns), scatter (~50 % of events) (slide 190).
- **Applications:** Alzheimer's, Parkinson's, epilepsy; malignant vs scar; attenuation correction (slide 191).
- **Limitations:** time-consuming, lower resolution, chemical-balance false results, short-lived tracer, obesity (slide 194). **PET/CT:** structure + function (slide 195).
- **Exam:** six week-5 questions; no test-exam item on this chapter.

---

<a id="9-sources"></a>
## 9. Sources

- Read: `05/ME-WS2025-05-handout.pdf` **pages 45–72 only** (printed slides 170–197). CT (pp. 1–18) and MRI (pp. 19–44) were not used.
- Nuclear-medicine block of `05/ME-WS2025-05-Exercises.pdf` + `…-Solutions.pdf`: **6 questions**, all quoted above.
- **Correction to the brief:** there is **no test-exam item on nuclear medicine**. The test exam's T/F items 1.1–1.10 cover EBM, Bemmel, coding, SNOMED, SOAP, biosignals, quantization, A-scan, back projection and CT-vs-MRI; "gamma rays vs alpha rays" is **week-5 exercise 13**, not a test-exam item.
- **`[book]` additions, flagged:** the millimetre resolution figures in the planar/SPECT/PET table and the statement that coincidence detection gives PET a higher sensitivity than collimated SPECT. Everything else is on a slide or in a sample solution.
- **Not on these pages:** SPECT reconstruction details (the deck defines SPECT and uses the gamma camera for it, but does not explain its reconstruction), dose numbers, and any formula for activity or half-life decay.
- Embeds: `ME07-slide52.png` (printed 177, gamma camera components), `ME07-slide55.png` (printed 180, with/without collimator), `ME07-slide63.png` (printed 188, annihilation and 511 keV).

**Related:** [ME Final Exam – Study Guide](exam-prep.md) · [06. Magnetic Resonance Imaging](06-magnetic-resonance-imaging.md) · [08. MeVisLab and Medical Image Data](08-mevislab-and-medical-image-data.md)
