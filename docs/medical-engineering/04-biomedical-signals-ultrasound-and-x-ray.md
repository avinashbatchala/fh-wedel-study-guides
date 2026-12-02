> **Scope:** biosignals and the four stages of biosignal analysis; analogue-to-digital conversion (sampling, sampling theorem, quantization); ultrasound (piezo effect, A/B scan, Doppler, safety); X-ray (production, attenuation, image quality, advantages/disadvantages, DSA).
>
> **Sources:** `04/ME-WS2025-04-handout.pdf` (30 pages, printed slides 96–125), `04/ME-WS2025-04-Exercises.pdf` + `…-Solutions.pdf` (7 questions), `ME-WS2025-TestExam-Solutions.pdf` (items 1.6–1.8; question 3.1).
>
> **Exam weight:** Exercise 1 items **1.6, 1.7, 1.8** come from this chapter (right/wrong), and **question 3.1** ("outline the four stages of the biosignal analysis") is an Exercise-3 outline task. A 25-point section on signals/US/X-ray is possible, but the test exam used DRG and windowing for section 2.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| script section | content | slides (printed) |
|---|---|---|
| 4.1 | biosignals, the four stages, signal types, ADC, categories of processing, medical imaging overview | 98–105 |
| 4.2 | ultrasound: bat example, piezo principle, A/B scan, Doppler, safety, 3D/4D debate | 107–114 |
| 4.3 | X-ray: history, imaging chain, photons, production, attenuation, film, quality, pros/cons, DSA | 116–125 |

> **Numbering note, said once:** the deck uses script **4.1–4.3**; `ME-00-handout.pdf` calls this **topic 4** ("Medical Imaging (Ultrasound and X-Ray)"). Printed slide = **PDF page + 95** (p. 1 is slide 96).

> **The one sentence this chapter is built on:** every medical image is a measurement — the signal chapter explains how a biological quantity becomes numbers, and the US/X-ray chapter explains what physical quantity is being measured.

---

<a id="1-definitions"></a>
## 1. Definitions

<a id="1-1-biosignal-slide-98"></a>
### 1.1 Biosignal (slide 98)

> Living cells and organisms deliver signals of **biological origin**: **electrical** (depolarisation of a nerve cell), **mechanical** (sound of the heart valves), **chemical** (blood parameters).

They are of interest for diagnosis, patient monitoring and biomedical research; they are usually hidden in other signals and noise. **Main goal of biosignal analysis:** filter the signal of interest, reduce the redundant data stream, find the relevant parameter.

> **The purpose of biosignal processing is the derivation of information from the data** (slide 98 — the week-4 true/false item).

<a id="1-2-signal-types-slide-101"></a>
### 1.2 Signal types (slide 101)

| class | meaning | examples |
|---|---|---|
| **deterministic** | repetitive character; periodic, quasi-periodic or transient | beating heart (quasi-periodic) |
| **stochastic** | non-deterministic, describable only statistically | EEG-like fluctuations |
| **stationary** | signal properties do not change over time | patient in a stable condition |

The slide's caution: **"pure periodic are not in living organisms"**.

<a id="1-3-sampling-slide-102"></a>
### 1.3 Sampling (slide 102)

> **Sampling:** the amplitudes are measured at **equidistant intervals** and are converted to discrete values.

<a id="1-4-sampling-theorem-slide-102"></a>
### 1.4 Sampling theorem (slide 102)

> **Sampling Theorem (Shannon & Nyquist):** "A signal must be sampled at a rate **at least twice** the rate of the highest frequency component present in the signal."

The slide's example: EEG fluctuations up to **30 Hz** → sample at **60 Hz** "to keep all signal properties".

The boundary **2 · f_max** is usually called the **Nyquist frequency** — the term is not printed on the slide, but the factor two is.

<a id="1-5-quantization-slide-102"></a>
### 1.5 Quantization (slide 102)

> **Quantization:** the expression of values as binary numbers (**number of bits**).

Sampling makes the time axis discrete; quantization makes the value axis discrete. Together they are the **analogue-to-digital conversion**.

<a id="1-6-a-scan-and-b-scan-slide-109"></a>
### 1.6 A-scan and B-scan (slide 109)

| | A-mode (A-scan) | B-mode (B-scan) |
|---|---|---|
| what is displayed | **amplitude** over time → distance | **brightness** of a spot on the screen |
| information | **one-dimensional** — "not useful for imaging" | **two-dimensional** cross-section |
| how the position is set | time of flight | voltages from potentiometers record the transducer position and orientation |

<a id="1-7-doppler-effect-slide-111"></a>
### 1.7 Doppler effect (slide 111)

> If a sound source moves towards the listener, the waves catch up, the wavelength gets shorter and the frequency (pitch) gets higher.

In ultrasound the reflector is a **blood cell**:

- stationary cell → same wavelength, **no Doppler shift**;
- cell moving **away** → longer wavelength;
- cell moving **towards** → shorter wavelength.

**Doppler imaging** combines normal B-mode imaging with the Doppler signal to visualise blood flow (slide 112).

<a id="1-8-attenuation-coefficient-slide-119"></a>
### 1.8 Attenuation coefficient (slide 119)

> The attenuation coefficient tells you the **"x-ray blocking power"** of a material. It depends on the material's properties: **density** (bone is dense compared to soft tissue) and **chemical make-up** (lead blocks X-rays).

<a id="1-9-contrast-slide-121-and-half-value-layer-book"></a>
### 1.9 Contrast (slide 121) and half-value layer `[book]`

**Contrast** is not defined formally on the slides; they use it in the disadvantage "not much contrast between different soft tissues" (slide 121). In imaging, contrast = the difference in signal between a structure and its surroundings.

**Half-value layer** is **not on the slides**. `[book]` HVL = ln 2 / μ — the thickness that halves the intensity. The related Beer–Lambert law `[book]` is I = I₀ · e^(−μx); the slides give the coefficient μ and its graph (slide 119) but not the exponential law.

---

<a id="2-intuition-and-analogies"></a>
## 2. Intuition and analogies

| concept | analogy |
|---|---|
| biosignal in noise | hearing a friend across a crowded room |
| sampling | taking a photograph every second: you see positions, not continuous motion |
| quantization | writing the height of a person in whole centimetres, not with infinite decimals |
| aliasing | a wagon wheel in a film appearing to turn backwards |
| A-scan | one echo-sounder ping straight down: a spike per reflector |
| B-scan | many pings side by side, brightness instead of spike height |
| Doppler | the pitch of an ambulance siren rising as it approaches |
| X-ray | a shadowgraph: everything between source and film is projected onto one plane |
| attenuation coefficient | how thick a curtain a material is for X-rays |
| DSA | photograph the room, photograph it again with a person in it, subtract — only the person remains |

---

<a id="3-the-signal-chain"></a>
## 3. The signal chain

```
   biological process
          │
          ▼
 ┌──────────────────┐   transducers: chemical/mechanical → electrical
 │  SENSOR /        │   electrodes: electrical signals picked up directly
 │  TRANSDUCER      │   goal: high signal-to-noise ratio (slide 99)
 └────────┬─────────┘
          ▼
 ┌──────────────────┐   amplifier + anti-aliasing low-pass filter
 │  CONDITIONING    │   [general engineering practice — not drawn on the slides]
 └────────┬─────────┘
          ▼
 ┌──────────────────┐   ADC:  ① SAMPLING  (equidistant time points, slide 102)
 │  ADC             │         ② QUANTIZATION (values → bits, slide 102)
 └────────┬─────────┘
          ▼
 ┌──────────────────┐   transformation → parameter selection → classification
 │  PROCESSING      │   (the four-stage model, slide 99)
 └──────────────────┘
```

![ME04-slide4.png](attachments/ME04-slide4.png)
*Printed slide 99 (PDF p. 4): the deck's four-stage diagram — acquisition → transformation → parameter selection → classification.*

**Where the two ADC steps sit:** sampling fixes **when** a value is taken, quantization fixes **how precisely** it is stored. Both happen inside the ADC block, after the anti-aliasing filter (the filter is why aliasing does not occur in a correctly designed chain).

---

<a id="4-adc-worked-example-verified-by-recomputation"></a>
## 4. ADC worked example (verified by recomputation)

![ME04-slide7.png](attachments/ME04-slide7.png)
*Printed slide 102 (PDF p. 7): sampling vs quantization, the sampling theorem and the EEG 30 → 60 Hz example.*

<a id="4-1-a-1-khz-signal-at-44-1-khz-safe"></a>
### 4.1 A 1 kHz signal at 44.1 kHz — safe

```
f_max = 1 000 Hz
Nyquist rate = 2 × 1 000 = 2 000 Hz
44 100 Hz ≥ 2 000 Hz  → sampling theorem satisfied (22× oversampling)
```

**Verified:** `2*1000 = 2000`; `44100 >= 2000` is true.

<a id="4-2-the-same-1-khz-signal-at-800-hz-aliasing"></a>
### 4.2 The same 1 kHz signal at 800 Hz — aliasing

```
800 Hz < 2 000 Hz  → theorem violated
alias frequency = |1 000 − 800| = 200 Hz
```

At the sample instants, a 1 000 Hz cosine sampled at 800 Hz is **indistinguishable** from a 200 Hz cosine. **Verified numerically:** sampling cos(2π·1000·t) at t = n/800 gives exactly the same values as cos(2π·200·t) for n = 0…7 (difference 0.0 at every point).

<a id="4-3-the-slide-s-own-numbers"></a>
### 4.3 The slide's own numbers

| example | arithmetic | result |
|---|---|---|
| EEG up to 30 Hz (slide 102) | 2 × 30 | sample at **60 Hz** |
| bat echo after 0.01 s, sound 330 m/s (slide 107) | 330 × 0.01 = 3.3 m round trip; ÷ 2 | object at **1.65 m** |

---

<a id="5-ultrasound-vs-x-ray"></a>
## 5. Ultrasound vs X-ray

| | ultrasound | X-ray |
|---|---|---|
| physical principle | pulsed sound waves, piezo-electric crystals (2–10 MHz), echoes | electromagnetic radiation (photons), attenuation |
| what is measured | echo **time of flight** (distance), amplitude, frequency shift (Doppler) | **absorption** of photons along the ray path |
| image type | A-scan (1D), B-scan (2D cross-section), Doppler (flow) | 2D **projection** ("shadowgram") |
| typical use | soft tissue, obstetrics, blood flow | chest, bone, mammography, dental |
| main limitation | one-dimensional A-mode is not an image; heating/cavitation at high energy | ionising radiation; poor soft-tissue contrast; no depth information |
| safety | energy absorbed → heating; FDA: only with medical need | harmful radiation, so dose matters |

![ME04-slide14.png](attachments/ME04-slide14.png)
*Printed slide 109 (PDF p. 14): A-mode (spikes, 1D) vs B-mode (brightness, 2D).*

**X-ray chain (slide 116):** X-ray source (tube) → collimator (small window focusing the beam) → object (patient) → film/fluoroscopic screen → processing (digitising) → 2D image representing the grade of absorption.

**What happens to a photon (slide 118):** it passes through, is absorbed completely, or is scattered.

**Image quality factors (slide 120):** source — photon energy, collimation; object — attenuation coefficient, source–object geometry; detector — object–detector geometry, efficiency.

**DSA (slides 122–125):** a **mask** image without contrast and a **live** image with contrast (iodine) are subtracted pixel by pixel, leaving the vessels. Problems: motion misalignment (corrected by pixel shifting, translational only), and **quantum noise that reinforces in subtraction** — averaged over N images, SNR improves with √N, at higher dose.

---

<a id="6-the-four-stages-test-exam-3-1"></a>
## 6. The four stages (test exam 3.1)

**Important:** the sample-solution PDF prints question 3.1 and its estimated time (5 min) but **no answer text**. The four stages below come from slides 99–100; no per-stage points are printed either (Exercise 3 is capped at 10 points in the blueprint).

| # | stage | what happens (slide 99–100) |
|---:|---|---|
| 1 | **signal acquisition** | transducers convert chemical/mechanical signals to electrical; electrodes pick up electrical signals; goal: high SNR; then digitisation |
| 2 | **signal transformation** | reshape the signal so semantic parameters can be derived; preprocessing to reduce redundancy or use it to remove noise; reduce disturbance and data volume |
| 3 | **parameter selection** | deliver the relevant parameters (features) with **discriminatory power** for the decision |
| 4 | **signal classification** | use the features for human or computer-assisted decision making; the support can be logical, heuristic, statistical, or a combination |

> **Answer to write:** "The four stages are signal acquisition, signal transformation, parameter selection and signal classification. Acquisition digitises the biological signal with a high SNR; transformation reshapes it and removes noise; parameter selection extracts features with discriminatory power; classification uses those features for the decision."

**Test-exam right/wrong items that touch this chapter:**

| item | statement | verdict (sample solution) | reason |
|---|---|---|---|
| 1.6 | Living cells and organisms deliver signals of biological origin; this can be electrical, mechanical or chemical. | **Right** | slide 98 lists exactly those three |
| 1.7 | Quantization is the expression of values as binary numbers (number of bits). | **Right** | slide 102, verbatim |
| 1.8 | A-scans give two-dimensional information and are therefore useful for imaging. | **Wrong** | A-scans are one-dimensional (slide 109) |

---

<a id="7-week-4-exercises-with-the-sample-solutions"></a>
## 7. Week-4 exercises with the sample solutions

**E1. "Right or wrong? The purpose of biosignal processing is the derivation of information from the data."**
> **Sample solution:** Right.

**E2. "Describe the first stage of the biosignal analysis!"**
> **Sample solution:** signal acquisition · transducers are used to obtain electric signals (chemical or mechanical signals are transduced into electrical form; electrical signals are picked up by electrodes) · main goal: maintain a high signal-to-noise ratio (SNR) · after transducing, the signals are digitised so that computers can process them.

**E3. "Name the two steps of the Analog-to-Digital Conversion!"**
> **Sample solution:** sampling · quantization.

**E4. "Right or wrong? The result of one A-scan is a 2D image projection of an object."**
> **Sample solution:** **Wrong** — A-scans only give one-dimensional information and are therefore not useful for imaging.

**E5. "Explain how the Doppler Effect is used in US imaging!"**
> **Sample solution:** combining normal ultrasound imaging and Doppler imaging enables visualisation of the movement of the object (e.g. blood flow) — a stationary object reflects the incoming wave with the same wavelength; an object moving away reflects it with a longer wavelength; an object moving towards reflects it with a shorter wavelength.

**E6. "What is the Attenuation Coefficient (AC) in X-ray imaging?"**
> **Sample solution:** the AC tells you the "x-ray blocking power" of a material and depends on its properties.

**E7. "Name the main disadvantages of using X-ray!"**
> **Sample solution:** exposure to harmful radiation · not much contrast between different soft tissues · the image is a shadowgram (projection image) with no depth information.

---

<a id="8-traps-and-true-false-drills"></a>
## 8. Traps and true/false drills

| statement | verdict | why |
|---|---|---|
| ADC consists of sampling only. | **false** | sampling **and** quantization (slide 102) |
| The sampling theorem requires f_s ≥ f_max. | **false** | f_s ≥ **2**·f_max |
| Quantization is the measurement of amplitudes at equidistant times. | **false** | that is sampling; quantization = bit depth |
| A 1 kHz signal sampled at 800 Hz is represented correctly. | **false** | aliasing; it appears as 200 Hz |
| A-scan gives a 2D projection. | **false** | 1D only (test item 1.8) |
| B-scan puts the echo amplitude on the Y-axis. | **false** | it controls **brightness**; position comes from the transducer |
| Doppler shift occurs for a stationary blood cell. | **false** | same wavelength → no shift |
| Blood moving towards the probe gives a longer wavelength. | **false** | shorter wavelength, higher frequency |
| Ultrasound uses ionising radiation. | **false** | mechanical waves; but it heats tissue |
| 3D/4D ultrasound is risk-free because 2D is safe. | **false** | more energy, more heating; the slide quotes the FDA caution |
| X-ray film turns dark where it was exposed. | **true** | slide 120 |
| Dense material attenuates X-rays less. | **false** | bone/lead attenuate more |
| An X-ray image contains depth information. | **false** | projection / shadowgram |
| DSA subtracts the mask image from the contrast image. | **true** | slides 122–123 |
| Subtraction improves the signal-to-noise ratio of a single pair. | **false** | noise reinforces; SNR improves only by averaging √N |
| Pure periodic signals are common in living organisms. | **false** | slide 101 says they are not |

---

<a id="9-one-page-recall-sheet"></a>
## 9. One-page recall sheet

- **Biosignal:** electrical / mechanical / chemical; hidden in noise; goal = filter, reduce, find the parameter (slide 98).
- **Four stages:** acquisition → transformation → parameter selection → classification (slide 99).
- **ADC:** sampling (time) + quantization (bits); theorem f_s ≥ 2f_max; EEG 30 Hz → 60 Hz (slide 102).
- **Aliasing:** f=1000, f_s=800 → alias 200 Hz.
- **US:** piezo crystals 2–10 MHz; pulse-echo; distance = speed × time / 2 (bat: 330 × 0.01 / 2 = 1.65 m) (slides 107–108).
- **A-scan:** amplitude, 1D. **B-scan:** brightness, 2D, transducer position (slide 109).
- **Doppler:** towards → shorter λ, away → longer λ; used for blood flow (slide 111).
- **X-ray:** Roentgen 1895; tube → collimator → object → film → processing; photon E = h·f; pass/absorb/scatter; attenuation coefficient depends on density and chemistry (slides 116–119).
- **X-ray cons:** radiation, poor soft-tissue contrast, no depth (slide 121). **DSA:** subtract mask from live.
- **Exam:** 1.6–1.8 (T/F) + 3.1 four stages.

---

<a id="10-sources"></a>
## 10. Sources

- Read in full: `04/ME-WS2025-04-handout.pdf` (30 pages; printed slides 96–125), `04/ME-WS2025-04-Exercises.pdf` (7 questions), `04/ME-WS2025-04-Solutions.pdf` (3 pages), `ME-WS2025-TestExam-Solutions.pdf` (items 1.6–1.8 and question 3.1).
- **Verified numbers:** 2 × 1 000 = 2 000 Hz Nyquist; 44 100 ≥ 2 000 (safe); 800 < 2 000 (alias 200 Hz, confirmed by sampling a 1 kHz cosine at 800 Hz and comparing with a 200 Hz cosine — identical values); 2 × 30 = 60 Hz; 330 × 0.01 / 2 = 1.65 m.
- **Correction to the brief:** the test-exam solutions do **not** print the answer to 3.1 (only the question and "estimated time 5 min"), and no per-stage points are printed. The four-stage answer above is written from slides 99–100.
- **`[book]` additions:** the anti-aliasing filter and amplifier in the signal chain, the term "Nyquist frequency", the Beer–Lambert law and the half-value layer — none of them is on the slides; Beer–Lambert and HVL are flagged in §1.9, the filter in §3.
- Embeds: `ME04-slide4.png` (printed 99, four stages), `ME04-slide7.png` (printed 102, sampling/quantization), `ME04-slide14.png` (printed 109, A vs B scan).

**Related:** [ME Final Exam – Study Guide](exam-prep.md) · [03. DRG and the Patient Record](03-drg-and-the-patient-record.md) · [05. Computed Tomography](05-computed-tomography.md)
