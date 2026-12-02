> **Scope:** nuclear spin and precession; the Larmor frequency; B0 and the superconducting magnet; gradient coils and spatial encoding; RF coils and resonance; T1 and T2 relaxation; signal acquisition and Fourier reconstruction; components; advantages and disadvantages vs CT; safety.
>
> **Sources:** `05/ME-WS2025-05-handout.pdf` **pages 19–44 only** (printed slides 144–169, script 4.5 parts 1–2); the **MRI block** of `05/ME-WS2025-05-Exercises.pdf` + `…-Solutions.pdf` (7 of 17 questions); `ME-WS2025-TestExam-Solutions.pdf` item 1.10.
>
> **Exam weight:** Exercise 1 item **1.10** (CT vs MRI soft tissue) and seven week-5 questions — oxygen myth, precession, T1, components, gradient-coil temperature, spatial resolution, disadvantages. MRI is also a likely source for a 25-point imaging section.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| topic | slides (printed) |
|---|---|
| definition, history, Nobel prizes | 145–147 |
| slices, voxels, pixels | 148 |
| hydrogen, spin, alignment, 1.5 T | 149 |
| precession, Larmor frequency, components of the magnetization | 150 |
| resonance, RF pulse, the three post-pulse processes | 151 |
| RF emission, exponential recovery, T1 as contrast source | 152 |
| T1 vs T2 definitions | 153–157 |
| components of a scanner, magnet, gradient coils, RF coils | 159–164 |
| spatial resolution, gradients, slice selection, Fourier | 165–167 |
| disadvantages, advantages over CT | 168–169 |

> **Numbering note, said once:** script **4.5**, `ME-00` topic **6** ("Magnetic Resonance Imaging"). The shared PDF is CT (pp. 1–18), MRI (19–44), nuclear medicine (45–72); this note uses **only 19–44**. Printed slide = **PDF page + 125**.

> **The one sentence this chapter is built on:** MRI measures how hydrogen protons *relax* after being excited — and the only reason that becomes an image is that a magnetic field gradient turns position into frequency.

---

<a id="1-definitions"></a>
## 1. Definitions

<a id="1-1-spin-slide-149"></a>
### 1.1 Spin (slide 149)

> The hydrogen atom's proton possesses a property called **spin** — a small magnetic field; the spinning proton acts like a small weak magnet and aligns with an external field B0.

Why hydrogen: it has **only one proton**, so it aligns easily; the body is mostly fat and water, **63 % hydrogen atoms**; at 1.5 T there is a slight excess aligned of about **6 million billion protons per voxel**, enough to ignore quantum mechanics and use classical mechanics.

<a id="1-2-precession-slide-150"></a>
### 1.2 Precession (slide 150)

> The spinning protons **wobble or "precess"** about the axis of the external B field at the **precessional, Larmor or resonance frequency**.

**Careful distinction:** the proton *spins* around its own axis; it *precesses* around **B0**. The sample solution for the exercise describes both: "a wobbling motion that occurs when a spinning object is the subject of an external force. In MRI the proton of a hydrogen nucleus spins around its axis giving it an angular moment."

<a id="1-3-larmor-frequency-slide-150"></a>
### 1.3 Larmor frequency (slide 150)

```
ν = γ · B0
```

> where γ is the **gyromagnetic ratio**. The Larmor frequency ν of a spin is **proportional to the strength of the magnetic field B0**.

This proportionality is the whole basis of spatial encoding (§5).

<a id="1-4-b0-slides-149-161"></a>
### 1.4 B0 (slides 149, 161)

**B0** is the strong static magnetic field of the scanner. Most magnets are **superconducting**: a coil of superconducting wire cooled to **−273.15 °C (0 K) by liquid helium**; its resistance is close to zero, so once current flows it keeps flowing. The magnet is the **most expensive component** (slide 161).

<a id="1-5-gradient-coil-slide-162"></a>
### 1.5 Gradient coil (slide 162)

> **Gradient coils are room-temperature coils.** A gradient in B0 along **Z** is produced by an **anti-Helmholtz** pair (currents in opposite directions); the **X** and **Y** gradients by **figure-8 coils**.

<a id="1-6-rf-pulse-and-rf-coil-slides-151-163"></a>
### 1.6 RF pulse and RF coil (slides 151, 163)

> If an **RF pulse** is applied at the **resonance frequency**, the protons absorb the energy and jump to a higher energy state; at the macro level the magnetization vector **spirals down towards the XY plane**.

> **RF coils create the B1 field** which rotates the net magnetization in a pulse sequence. Categories: transmit-and-receive · receive-only · transmit-only.

<a id="1-7-relaxation-t1-and-t2-slides-151153"></a>
### 1.7 Relaxation, T1 and T2 (slides 151–153)

After the RF transmitter is switched off, three things happen **simultaneously** (slide 151):

1. the absorbed RF energy is **retransmitted** at the resonance frequency;
2. the excited spins return to the original **Mz** orientation — **T1 recovery to thermal equilibrium**;
3. the initially in-phase protons **de-phase** — **T2 and T2\*** relaxation.

| term | definition on the slide |
|---|---|
| **T1** | the duration in which the magnetization vector reverts to the natural **longitudinal** direction in the B0 field; measures how strongly the spins are disturbed by the surrounding tissue (**spin–lattice** relaxation) |
| **T2** | the duration in which the magnetization vector **decays in the transverse** direction because the spins interact with each other and get out of phase (**spin–spin** relaxation) |

**Why T1 gives contrast (slide 152):** the recovery follows an exponential curve with the time constant T1, which is **unique to every tissue** — "this uniqueness in Mz recovery rates is what enables MRI to differentiate between different types of tissue."

<a id="1-8-spatial-resolution-slides-165166"></a>
### 1.8 Spatial resolution (slides 165–166)

> Without a magnetic field gradient the image would be "one big blob" without anatomical information — **free induction decay**. The gradient **imparts spatial resolution**; a slice is excited by superimposing a spatially varying **Gz** during the RF pulse.

---

<a id="2-intuition-and-analogies"></a>
## 2. Intuition and analogies

| concept | analogy |
|---|---|
| spin + B0 | tiny compass needles lining up in a strong field |
| precession | a spinning top wobbling around the vertical while it spins |
| Larmor frequency | the natural wobble rate of that top — faster in a stronger field |
| RF pulse | pushing the top at exactly its wobble rate so it tips over |
| T1 recovery | how fast the tipped top stands back up (tissue-dependent) |
| T2 decay | how fast the tops fall out of step with each other |
| gradient coil | a coordinate system made of field strength — position becomes frequency |
| slice selection | tuning the RF to one frequency band = exciting one plane |
| Fourier transform | decomposing the received mixture into the frequencies that built it |

---

<a id="3-the-mri-system"></a>
## 3. The MRI system

```
        ┌──────────────────────────────────────────────────────────┐
        │                    MAGNET (B0)                           │
        │      superconducting coil, liquid helium, most expensive │
        │   ┌──────────────────────────────────────────────────┐   │
        │   │            GRADIENT COILS (Gx, Gy, Gz)            │   │
        │   │        room temperature; anti-Helmholtz (Z),      │   │
        │   │        figure-8 pairs (X, Y) — spatial encoding   │   │
        │   │   ┌──────────────────────────────────────────┐   │   │
        │   │   │        RF COILS (B1, transmit/receive)    │   │   │
        │   │   │   ┌──────────────────────────────────┐    │   │   │
        │   │   │   │        PATIENT on the table       │    │   │   │
        │   │   │   └──────────────────────────────────┘    │   │   │
        │   │   └──────────────────────────────────────────┘   │   │
        │   └──────────────────────────────────────────────────┘   │
        └──────────────────────────────────────────────────────────┘
                 │ RF + gradients          ▲ signal
                 ▼                         │
        ┌─────────────────────────────────────────────┐
        │ control computer · reconstruction (Fourier) │
        │ data storage · physiological monitoring     │
        └─────────────────────────────────────────────┘
```

![ME06-slide35.png](attachments/ME06-slide35.png)
*Printed slide 160 (PDF p. 35): the three hardware layers — magnet, gradient coil, RF coil — with the scanner schematic.*

**Components the exercise asks for** (sample solution): **static magnetic field coils · gradient magnetic field coils · radiofrequency coil** (plus the subsystem control computer). The slide also lists shim coils, data transfer/storage computers, and physiological monitoring/stimulus hardware (slide 159).

---

<a id="4-t1-vs-t2"></a>
## 4. T1 vs T2

| | T1 | T2 |
|---|---|---|
| what is measured | recovery of the **longitudinal** magnetization (Mz → M0) | decay of the **transverse** magnetization (dephasing) |
| other name | spin–lattice relaxation | spin–spin relaxation |
| what it reflects | energy exchange with the surrounding tissue | interaction between the spins themselves |
| time course | exponential, time constant **T1**, unique per tissue (slide 152) | exponential, time constant **T2** |
| typical values | `[book]` roughly 300–2000 ms at 1.5 T, tissue-dependent | `[book]` roughly 30–150 ms |
| what appears bright | `[book]` fat bright, fluid dark on T1-weighted images | `[book]` fluid bright on T2-weighted images |

The deck gives **no numeric values and no weighting terminology** — the two rows marked `[book]` are standard MRI knowledge added for orientation only.

---

<a id="5-why-gradient-coils-give-spatial-resolution-the-2-point-answer"></a>
## 5. Why gradient coils give spatial resolution (the 2-point answer)

> **Answer.** The Larmor frequency is proportional to the local magnetic field (ν = γ·B0). A gradient coil superimposes a small **spatially varying** field on B0, so the resonance frequency becomes **different at every position**. The received signal therefore contains different frequencies for different locations, and the Fourier transform separates them — **position has been encoded as frequency**. Without the gradient all protons would resonate at the same frequency and the image would be a single "blob" (free induction decay, slide 165). Slice selection uses the same trick: a **Gz** gradient during the RF pulse excites only the plane whose frequency matches the pulse (slide 166).

![ME06-slide25.png](attachments/ME06-slide25.png)
*Printed slide 150 (PDF p. 25): precession and the Larmor relation ν = γ·B0 — the fact the spatial-encoding argument rests on.*

---

<a id="6-the-mri-questions-from-week-5"></a>
## 6. The MRI questions from week 5

**MRI-1. "Right or wrong? MRI uses oxygen for image acquisition."**
> **Sample solution:** **Wrong!** MRI uses **hydrogen**, because it has only one proton and it aligns easily with the MRI magnet.

**MRI-2. "Explain the 'precessing' phenomenon in MRI!"**
> **Sample solution:** precession is a **wobbling motion** that occurs when a spinning object is the subject of an external force. In MRI the proton of a hydrogen nucleus spins around its axis, giving it an angular moment (quantum mechanics).

**MRI-3. "What does the T1 Relaxation measure?"**
> **Sample solution:** T1 measures the duration by which the magnetization vector reverts to the natural **longitudinal** direction in a B0 magnetic field.

**MRI-4. "Name three of the main components of an MRI scanner!"**
> **Sample solution:** static magnetic field coils · gradient magnetic field coils · radiofrequency coil · subsystem control computer.

**MRI-5. "Right or wrong? Gradient coils are working at normal room temperature."**
> **Sample solution:** **Right.**

**MRI-6. "Which component of the MRI system is used for the spatial resolution?"**
> **Sample solution:** the **gradient coils** are used for superimposing a small spatially varying magnetic field in x, y and z direction.

**MRI-7. "Name three disadvantages of MRI!"**
> **Sample solution:** extreme precautions against metallic objects · people with pacemakers cannot safely be scanned · claustrophobia · very loud hammering noise · some people are too big for the magnet · patients must hold still for long periods (up to 90 minutes) · expensive to buy and run.

**MRI vs CT (slide 168 — the source of test item 1.10):** MRI has **no known radiation side effects**, gives **higher detail in soft tissues**, can change contrast and imaging plane without moving the patient, and is superior for tumour detection; CT is more widely available, faster, much cheaper, and less likely to need sedation. The disadvantages of MRI are metal objects, pacemakers, claustrophobia, noise, patient size, long still scans and cost.

![ME06-slide43.png](attachments/ME06-slide43.png)
*Printed slide 168 (PDF p. 43): disadvantages of MRI (left) and advantages over CT (right).*

These seven are the MRI block of the 17-question week-5 sheet. CT is chapter 05; nuclear medicine is chapter 07.

---

<a id="7-traps-and-true-false-drills"></a>
## 7. Traps and true/false drills

| statement | verdict | why |
|---|---|---|
| MRI uses oxygen as the signal source. | **false** | hydrogen, one proton per atom (sample solution) |
| MRI uses ionising radiation. | **false** | magnetic field and RF (slide 168) |
| Hydrogen is used because it has a single proton. | **true** | slide 149 |
| The Larmor frequency is independent of B0. | **false** | ν = γ·B0, proportional (slide 150) |
| Precession means the proton spins around its own axis. | **false** | that is spin; precession is the wobble about B0 |
| Gradient coils are superconducting. | **false** | they are room-temperature coils (slide 162) |
| Gradient coils create the main magnetic field B0. | **false** | the magnet does; gradients superimpose a small varying field |
| RF coils create the B1 field. | **true** | slide 163 |
| T1 is the transverse decay time. | **false** | T1 = longitudinal recovery; T2 = transverse decay |
| T2 is also called spin–lattice relaxation. | **false** | T2 = spin–spin; T1 = spin–lattice |
| T1 differs between tissues, which is what gives contrast. | **true** | slide 152 |
| Gradient coils give spatial resolution. | **true** | slide 165; sample solution |
| Without gradients the image would be a blob (FID). | **true** | slide 165 |
| A pacemaker patient can be scanned if the device is switched off. | **false** | slide 168 says cannot safely be scanned |
| MRI is cheaper and faster than CT. | **false** | the slides say the opposite (slide 168) |
| CT gives higher soft-tissue detail than MRI. | **false** | test item 1.10; MRI is superior for soft tissue |

---

<a id="8-one-page-recall-sheet"></a>
## 8. One-page recall sheet

- **Signal source:** hydrogen (one proton, 63 % of the body), aligns with B0; ~6·10¹⁵ protons/voxel at 1.5 T (slide 149).
- **Precession:** wobble about B0; **ν = γ·B0** (Larmor), proportional to field strength (slide 150).
- **RF pulse at the Larmor frequency** → absorption → magnetization spirals to XY; after switch-off: RF re-emission, T1 recovery, T2 dephasing (slide 151).
- **T1:** longitudinal recovery, spin–lattice; unique per tissue → contrast. **T2:** transverse decay, spin–spin (slide 153).
- **Magnet:** superconducting, liquid helium, 0 K, most expensive (slide 161).
- **Gradients:** room-temperature; Z anti-Helmholtz, X/Y figure-8; encode position as frequency (slide 162).
- **RF coils:** create B1; transmit/receive, receive-only, transmit-only; RF burns are a real hazard (slides 163–164).
- **Reconstruction:** gradients → slice selection (Gz during RF) → matrix of voxels → Fourier transform (slides 165–166).
- **Advantages over CT:** no ionising radiation, better soft tissue, adjustable contrast, any plane without moving the patient (slide 168).
- **Disadvantages:** metal, pacemakers, claustrophobia, noise, size, long still scans, cost (slide 168).
- **Exam:** 1.10 Wrong (CT vs MRI); seven MRI questions above.

---

<a id="9-sources"></a>
## 9. Sources

- Read: `05/ME-WS2025-05-handout.pdf` **pages 19–44 only** (printed slides 144–169). Pages 1–18 (CT) and 45–72 (nuclear medicine) were not used.
- MRI block of `05/ME-WS2025-05-Exercises.pdf` + `…-Solutions.pdf`: **7 questions**, all quoted.
- `ME-WS2025-TestExam-Solutions.pdf`: item 1.10.
- **`[book]` additions, all flagged:** numerical T1/T2 ranges and the T1-/T2-weighted brightness rules only. The names "spin–lattice" (T1) and "spin–spin" (T2) **are** on slide 153, so they are not marked as book. Everything else is traceable to a slide or a sample solution.
- **No formulas beyond ν = γ·B0** were invented; the deck does not give the Bloch equations, flip angles or echo times.
- Embeds: `ME06-slide25.png` (printed 150, precession + Larmor), `ME06-slide35.png` (printed 160, magnet/gradient/RF hardware), `ME06-slide43.png` (printed 168, disadvantages and advantages vs CT).

**Related:** [ME Final Exam – Study Guide](exam-prep.md) · [05. Computed Tomography](05-computed-tomography.md) · [07. Nuclear Medicine](07-nuclear-medicine.md)
