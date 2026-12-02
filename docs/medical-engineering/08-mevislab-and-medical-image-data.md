> **Scope:** MeVisLab as a modular framework; ML vs Macro vs Inventor modules; data vs parameter connections; fields and listeners; the minimal 2D network (LocalImage + View2D); Info/Scale/ImageSave; SoCalculator and viewer synchronisation; world coordinates; voxel size; data types, intensity ranges and overflow; memory calculation for a volume; why DICOM needs its own importer.
>
> **Sources:** `06/ME-WS2025-07-handout.pdf` (14 pages, printed slides 199–212 = script 5.1 + 5.2a); `06/ME-WS2025-07-Exercises.pdf` + `…-Solutions.pdf` (7 questions); **only the data-type and memory parts** of `07/ME-WS2025-08-handout.pdf` (slides 217–221) and its solutions (week 8). DICOM itself is note 09.
>
> **Exam weight:** Exercise-1 true/false material (module colours, connection types, datatypes) and the **10-point Exercise 3**, which can ask exactly this: "outline a scheme …" — a MeVisLab network is a scheme.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| topic | slides (printed) |
|---|---|
| lab organisation, MeVisLab features | 201–203 |
| module types, connectors, connection types | 205 |
| fields, listeners, networks, *.mlab | 206 |
| GUI, searching and adding modules | 208 |
| LocalImage + View2D, liver exercise | 210 |
| SoCalculator, SynchroView2D | 211 |
| summary | 212 |
| image properties: Info, memory, voxel size | 217–218 (in the `07` handout) |
| int vs uint, overflow | 220–221 (in the `07` handout) |

> **Numbering note, said once:** two files are involved — the lab handout `ME-WS2025-07` (script **5.1/5.2a**, printed slides 199–212) and the image-properties part of `ME-WS2025-08` (script **5.2c**, printed slides 217–221). Printed slide in the lab handout = **PDF page + 198**.

> **The one sentence this chapter is built on:** a MeVisLab network is a pipeline — data flows along blue lines, numbers flow along black arrows, and every module is a box that transforms one into the other.

---

<a id="1-definitions"></a>
## 1. Definitions

<a id="1-1-module-and-the-three-module-types-slide-205"></a>
### 1.1 Module and the three module types (slide 205)

> **Modules** are the basic entities with specific functions for image processing, image visualisation and image interaction.

| colour | type | what it is |
|---|---|---|
| **blue** | **ML module** | a basic module with **no further internal network** (sample solution) |
| green | Inventor module | visualisation/Open Inventor scene (slide 205) |
| **brown** | **Macro module** | an **instance of a MeVisLab network** with optional inputs and outputs (sample solution) |

Most modules have **connectors**: inputs at the **bottom**, outputs at the **top** (slide 205).

![ME08-slide7.png](attachments/ME08-slide7.png)
*Printed slide 205 (PDF p. 7): the three module colours, the connector shapes and the two connection types.*

<a id="1-2-data-connection-and-parameter-connection-slides-205206"></a>
### 1.2 Data connection and parameter connection (slides 205–206)

> **Data connection:** transports image data or Open Inventor information from one module to one or more others (blue line).

> **Parameter connection:** connects **parameter fields** (black arrow).

The two are visually and semantically different: data connections carry *objects* (images, scenes), parameter connections carry *values* (a slice number, a scale factor).

<a id="1-3-field-slide-206"></a>
### 1.3 Field (slide 206)

> **Fields** define the interface of a module. Two types exist: **in/out fields** (connected by data connections) and **parameter fields** (connected by parameter connections).

> **Important:** field changes trigger **events** handled by field listeners.

The slide names exactly these two types; trigger/button fields exist in the UI but are not part of the distinction the exam asks for.

<a id="1-4-network-slide-206"></a>
### 1.4 Network (slide 206)

> **Networks** are connections between modules with which you can implement complex processing tasks from sets of ML, Inventor, WEM, CSO, ITK or VTK modules. They are edited and saved as **`*.mlab`** files.

<a id="1-5-voxel-and-voxel-size-slide-217"></a>
### 1.5 Voxel and voxel size (slide 217)

> The smallest element of an image is the picture element (**pixel**) or volume element (**voxel**). The memory a dataset needs depends on the number of elements and other additional information.

The **voxel size** is the physical size of one voxel, derived from the DICOM pixel spacing in millimetres (week-8 solution: the header carries the pixel size in mm). The physical size is what allows distance and volume measurements.

<a id="1-6-world-coordinates-week-7-sample-solution"></a>
### 1.6 World coordinates (week-7 sample solution)

> The position of an image is given in **real-world coordinates [mm or cm] with respect to the patient position during the imaging process**.

Not pixel indices — a patient-centred coordinate system, so that different scans of the same patient can be compared.

<a id="1-7-image-data-type-slides-217-220"></a>
### 1.7 Image data type (slides 217, 220)

The **Image Data Type** tells the viewer how many bytes each voxel occupies and which range it can hold. MeVisLab distinguishes **`int`** (signed) and **`uint`** (unsigned) types (slide 220).

---

<a id="2-intuition-and-analogies"></a>
## 2. Intuition and analogies

| concept | analogy |
|---|---|
| ML module | a single machine on a production line — it does one thing |
| macro module | a whole production line packed into one crate with plug sockets |
| data connection | a **pipe** carrying an image |
| parameter connection | a **wire** carrying a single number |
| field listener | a doorbell: changing the field rings, and the module reacts |
| network | the factory layout |
| world coordinates | the hospital's own coordinate system, fixed to the patient, not to the screen |
| voxel size | the physical size of one brick in a 3D grid |
| data type | the size of the measuring cup: a small cup overflows sooner |
| overflow | pouring 300 ml into a 255 ml cup — the excess wraps around or saturates |

---

<a id="3-networks"></a>
## 3. Networks

<a id="3-1-the-minimal-2d-network"></a>
### 3.1 The minimal 2D network

```
   ┌────────────┐   data (blue line)   ┌──────────┐
   │ LocalImage │ ───────────────────► │  View2D  │
   │ (load DCM) │                      │ (display)│
   └────────────┘                      └──────────┘
        ▲
        │ file path is a parameter field (typed in the panel)
```

![ME08-slide12.png](attachments/ME08-slide12.png)
*Printed slide 210 (PDF p. 12): the liver exercise — LocalImage + View2D, with the DICOM header details visible in the viewer.*

**What each module does:** `LocalImage` reads one image file and exposes it at its output; `View2D` displays the slice; the **slice number** is a parameter field of the viewer, changed in the automatic panel or with the mouse (exercise 1.4: "show the 30th slice").

<a id="3-2-the-outline-a-scheme-variant-two-images-one-calculator"></a>
### 3.2 The "outline a scheme" variant — two images, one calculator

The exercise asks to **synchronise two viewers** with `SoCalculator`: the slice index of viewer 1 is fed into a parameter field of viewer 2.

```
   ┌────────────┐                    ┌──────────┐
   │ LocalImage │ ──data───────────► │ View2D 1 │── slice index (parameter)
   └────────────┘                    └──────────┘        │
                                                         ▼
                                                  ┌─────────────┐
                                                  │ SoCalculator│ (pass-through)
                                                  └──────┬──────┘
                                                         │ parameter (black arrow)
                                                         ▼
   ┌────────────┐                    ┌──────────┐  ┌──────────────┐
   │ LocalImage │ ──data───────────► │ View2D 2 │◄─┤ slice index  │
   └────────────┘                    └──────────┘  └──────────────┘
```

The same pattern with arithmetic is what the slide-206 screenshot shows: `Arithmetic1` (Sub) and `Arithmetic2` (Add) between two `TestPattern` sources and three viewers.

![ME08-slide8.png](attachments/ME08-slide8.png)
*Printed slide 206 (PDF p. 8): fields (in/out vs parameter), listeners, and a network using Sub and Add modules.*

**Alternative:** replacing both viewers with **`SynchroView2D`** gives the same synchronisation without the calculator (exercise 1.7).

<a id="3-3-why-not-just-click"></a>
### 3.3 Why not just click?

Every field change raises an event; listeners update the dependent modules. That is why a parameter connection "just works": the UI writes the field, the connection propagates the value, the next module re-computes.

---

<a id="4-data-types-and-the-overflow-trap"></a>
## 4. Data types and the overflow trap

| type | bits | range | typical use |
|---|---:|---|---|
| **int8** | 8 | −128 … **127** | small signed data; the maximum is 127, **not** 255 |
| **uint8** | 8 | **0 … 255** | positive-only data; the memory-saving choice |
| **int16** | 16 | −32 768 … 32 767 | signed medical data (e.g. CT Hounsfield values) |
| **uint16** | 16 | 0 … 65 535 | common DICOM storage |
| int32 / uint32 | 32 | ±2.1·10⁹ / 0 … 4.3·10⁹ | large ranges, rarely needed |
| float32 / float64 | 32 / 64 | — | computation, not storage |

The **ranges** are the standard two's-complement values; the slides give only the **concept** ("int/uint", slide 220) and the 8-bit example ("256 cannot be represented by 8 bit", week-8 solution). Treat the table as `[book]` except the uint8 range and the overflow example.

**Overflow (week-8 sample solution):** it happens when the values of an image exceed the range of the given data type — e.g. 256 in a uint8 image. In the lab the `Scale` module is used to reduce the maximum intensity; done wrongly, the result shows overflow artefacts (slide 221).

---

<a id="5-memory-calculation-verified-by-recomputation"></a>
## 5. Memory calculation (verified by recomputation)

The number of voxels is the product of the dimensions; the memory is the number of voxels times the bytes per voxel:

```
voxels = 512 × 512 × 40 = 10 485 760
uint8  (1 byte/voxel)  = 10 485 760 B = 10 × 1024 × 1024 B = 10 MiB
uint16 (2 bytes/voxel) = 20 971 520 B = 20 × 1024 × 1024 B = 20 MiB
```

**Verified by recomputation** (python): `40*512*512 = 10485760`; `10485760/1024/1024 = 10.0`; `2*10485760/1024/1024 = 20.0`.

The week-8 sample solution writes the same calculation as "40 × 512 × 512 × 8 Bit = 10 × 1024 × 1024 × 1 Byte = 10 MB". It calls the unit MB; strictly it is **MiB** (1 MB = 10⁶ B would be 10.49 MB). Use the sample's number in the exam, but know the difference.

**How to halve the memory without losing information (exercise 2.7):** reduce the data type if the range allows it (uint16 → uint8 only if all values fit), or crop/downsample — but downsampling loses information, so the honest answer is "change the type to the smallest one that still covers the intensity range" (reasoning — the sheet gives no sample solution for 2.7). The lab's `Scale` module is for limiting the intensity range, not for lossless compression.

---

<a id="6-all-7-week-7-exercises-with-the-sample-solutions"></a>
## 6. All 7 week-7 exercises with the sample solutions

**E1. "Describe the difference between an ML module (blue) and a Macro module (brown)!"**
> **Sample solution:** ML modules are basic modules with no further internal networks · a Macro module is an instance of a MeVisLab network with optional inputs and outputs.

**E2. "Name the two different connection types!"**
> **Sample solution:** data connection (blue line) · parameter connection (black arrow).

**E3. "Right or Wrong? Fields can be connected using a parameter connection."**
> **Sample solution:** **Right.**

**E4. "Name two modules that are needed to visualize a 2D image!"**
> **Sample solution:** LocalImage · View2D.

**E5. "Explain how to use the mouse interaction for Zooming and Shifting."**
> **Sample solution:** zoom — CTRL + mouse wheel, or middle mouse button pressed and mouse moving up/down · shifting — Shift + mouse wheel, or middle mouse button pressed and mouse moving up/down and left/right.

**E6. "Build a SoCalculator setting to calculate (i) the difference and (ii) the sum of two parameters."**
> **Sample solution:** `oa = a + b;` · `ob = c + d;`

> ⚠️ **Flag:** the printed sample solution shows two **additions**, not a difference. For part (i) the expression would be `oa = a - b;` (or use the `Arithmetic` module in "Sub" mode, as the slide-206 network does). The sample answer appears to contain a typo — quote it if the exam matches, but know the correct operator.

**E7. "Explain the term 'world coordinates' in medical images!"**
> **Sample solution:** the position of an image is given in real-world coordinates [mm or cm] with regard to the patient position during the imaging process.

---

<a id="7-traps-and-true-false-drills"></a>
## 7. Traps and true/false drills

| statement | verdict | why |
|---|---|---|
| ML modules are brown. | **false** | blue; brown = macro, green = Inventor (slide 205) |
| A macro module is a basic module without an internal network. | **false** | that is an ML module; a macro is an instance of a network |
| Data connections transport parameter values. | **false** | they transport images/scenes; values use parameter connections |
| Parameter connections are drawn as blue lines. | **false** | black arrows |
| Module inputs are at the top. | **false** | inputs bottom, outputs top |
| Changing a field has no effect until the network is reloaded. | **false** | field changes trigger events via listeners (slide 206) |
| Networks are saved as `.mlab` files. | **true** | slide 206 |
| LocalImage displays the image by itself. | **false** | it loads; View2D displays |
| View2D reads the DICOM file from disk. | **false** | LocalImage/DirectDicomImport does the reading |
| uint8 covers 0 … 255. | **true** | week-8 solution |
| The maximum of int8 is 255. | **false** | 127 (signed); 255 is uint8 |
| Negative intensities require an unsigned type. | **false** | they require `int` (week-8 sample solution) |
| Overflow occurs when values exceed the data type's range. | **true** | 256 in uint8 is the example |
| A 512×512×40 uint8 volume needs about 10 MiB. | **true** | 10 485 760 B |
| The same volume in uint16 needs 40 MiB. | **false** | 20 MiB (twice, not four times) |
| World coordinates are the pixel indices in the slice. | **false** | they are patient-related mm/cm coordinates |

---

<a id="8-one-page-recall-sheet"></a>
## 8. One-page recall sheet

- **Modules:** blue ML (basic) · green Inventor · brown Macro (network instance); inputs bottom, outputs top (slide 205).
- **Connections:** data (blue line, images/scenes) · parameter (black arrow, values) (slides 205–206).
- **Fields:** in/out vs parameter; changes fire listeners; networks saved as `*.mlab` (slide 206).
- **Minimal 2D network:** LocalImage → View2D; slice number is a parameter field (slide 210).
- **Sync:** SoCalculator or SynchroView2D feeding the slice parameter (slide 211).
- **Info / Scale / ImageSave:** number of voxels and type / limit intensity range / save (slides 217–218).
- **Data types:** int8 −128…127 · uint8 0…255 · int16 ±32 768 · uint16 0…65 535; overflow when values exceed the range (slides 220–221).
- **Memory:** voxels × bytes per voxel; 512×512×40 uint8 = 10 MiB, uint16 = 20 MiB.
- **World coordinates:** patient-related mm/cm, not pixel indices.
- **Exam:** Exercise 1 T/F (colours, connections, types) and a possible Exercise-3 network sketch.

---

<a id="9-sources"></a>
## 9. Sources

- Read in full: `06/ME-WS2025-07-handout.pdf` (14 pages, printed 199–212), `06/ME-WS2025-07-Exercises.pdf` + `…-Solutions.pdf` (7 questions), and **only** the image-properties/overflow part of `07/ME-WS2025-08-handout.pdf` (printed 217–221) with its week-8 solutions for the memory and datatype items.
- **Verified numbers:** 512 × 512 × 40 = 10 485 760 voxels; ×1 B = 10 MiB; ×2 B = 20 MiB. The week-8 sample solution's "10 MB" uses 1024², i.e. MiB.
- **Sample-solution issue, flagged in §6:** exercise E6 asks for a difference **and** a sum, but the printed solution shows `oa = a + b; ob = c + d;` — two sums. The correct difference is `oa = a - b;`.
- **`[book]` additions:** the numeric ranges of int16/uint16/int32/float (the slides give only the int/uint concept and the 8-bit overflow example).
- **What the lab shows vs what the handout states:** the mouse gestures, the liver dataset names and the SoCalculator expressions come from the **exercise sheet/solutions**; the module colours, connector positions, field/listener rules and `*.mlab` fact come from the **handout** slides 205–206.
- Embeds: `ME08-slide7.png` (printed 205, module types + connectors), `ME08-slide8.png` (printed 206, fields and a Sub/Add network), `ME08-slide12.png` (printed 210, LocalImage/View2D liver exercise).

**Related:** [ME Final Exam – Study Guide](exam-prep.md) · [07. Nuclear Medicine](07-nuclear-medicine.md) · [09. DICOM and Image Visualization](09-dicom-and-image-visualization.md)
