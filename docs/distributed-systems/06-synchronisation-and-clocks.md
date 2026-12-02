> **Scope:** why a distributed system needs time (the `make` example); clock skew, drift and deviation rate; UTC and its sources; Cristian's algorithm and its ±RTT/2 bound; the Berkeley algorithm and its averaging; NTP briefly; Lamport logical clocks and the clock condition; vector clocks and causality.
>
> **Sources:** `DS_07_Synchronisation.pdf` (21 slides, all read), `Exercise_10.pdf` (Cristian in Erlang), exams WS 2019/20 Ex 5 and WS 2020/21 Ex 4, Tanenbaum & Van Steen ch. 6 for NTP details and vector-clock construction (marked `[book]`).
>
> **Exam weight:** **2 of 3** papers, **6 points each** — and both papers ask the *identical* task: Berkeley idea with drawing (4 pts) + which time values are exchanged and why (2 pts). WS 2021/22 has no synchronisation task. Berkeley is the guaranteed sub-question if this chapter appears.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| Topic | Slides | Exams |
|---|---|---|
| Why time matters: distributed `make` | 4–5 | — |
| Events, global time | 6 | — |
| Skew, drift, deviation rate | 7 | — |
| UTC, IAT, leap seconds, DCF77/GPS | 8 | — |
| Deviation bound, resync interval δ/2ρ | 9 | — |
| Cristian: request/reply, T1–T4, Tsync | 10–11 | — (Exercise 10) |
| Berkeley: daemon, mean, corrections | 12–14 | WS 2019/20 Ex 5 · WS 2020/21 Ex 4 |
| Decentralised variant, NTP | 15 | — |
| Lamport: happens-before, examples | 16–18 | — |
| Vector clocks | 19–21 | — |

> **The one sentence this chapter is built on:** physical clocks give you *when*, logical clocks give you *what happened before what* — and the exam only ever asks for the second half of Berkeley.

---

<a id="1-why-time-matters-slides-45"></a>
## 1. Why time matters (slides 4–5)

`make` recompiles a source file only if it is **younger** than its object file. The deck's two timelines:

**Single machine (works):** compiler creates `output.o` at 2146; editor modifies `output.c` at 2147; `make` sees source newer → recompiles.

**Two machines (fails):** the compiler's clock reads **2146** when it writes `output.o`, the editor's clock reads **2145** when it writes `output.c`. `make` compares the timestamps, sees the object file as newer, and **does nothing** — a stale binary survives. Nothing is broken except the clocks.

The lesson: a distributed system needs a **global time** (or at least a consistent order) because timestamps are used as evidence of causality.

**Formal frame (slide 6):** every process has a state; actions change the state or communicate; an **event** is the occurrence of an action; events within one process are ordered by occurrence, but across processes we need a shared order — hence clock synchronisation.

---

<a id="2-definitions"></a>
## 2. Definitions

<a id="2-1-clock-skew-drift-deviation-rate-slide-7"></a>
### 2.1 Clock skew, drift, deviation rate (slide 7)

> **Skew:** the difference between two clocks.
>
> **Drift:** computer clocks tend to differ, i.e. they count with different speed.

| term | meaning | unit | typical value (slide) |
|---|---|---|---|
| **skew** | offset between two clocks at one instant | seconds | — |
| **drift** | rate at which that offset grows | s/s | — |
| **deviation rate** ρ | difference per time unit relative to an ideal reference clock | s/s | quartz ≈ 10⁻⁶ (≈1 s in 10 days); high-precision quartz 10⁻⁷…10⁻⁸ |

**Careful:** the deck uses *drift* for the rate and *skew* for the offset. Many textbooks swap them — use the deck's wording in the exam.

<a id="2-2-utc-slide-8"></a>
### 2.2 UTC (slide 8)

- **IAT** (international atomic time) is built from a network of atomic clocks, deviation rate ~10⁻¹³.
- Problem: the atomic day is ~3 ms shorter than the solar day.
- **UTC** is based on atomic time and corrected by **leap seconds** when the deviation exceeds 800 ms.
- Distribution: terrestrial radio (DCF77, accuracy 0.1–10 ms), GPS (accuracy ~1 µs, but signal runtime matters).
- A computer with a receiver can synchronise to these signals.

<a id="2-3-deviation-bound-and-resynchronisation-slide-9"></a>
### 2.3 Deviation bound and resynchronisation (slide 9)

Ideal: `C_p(t) = t`, so `dC/dt = 1`. Reality:

```
1 − ρ  ≤  dC/dt  ≤  1 + ρ
```

To keep the deviation below an acceptable **δ**, clocks must be re-synchronised every **δ / 2ρ** seconds. This single formula explains why every algorithm below needs a *period*, not a one-off sync.

<a id="2-4-round-trip-time-book-for-the-term"></a>
### 2.4 Round-trip time `[book for the term]`

**RTT** = time from sending a request until receiving the reply = request delay + reply delay. Cristian's correction assumes the two half-delays are equal; the best you can do without that assumption is to bound the error by ±RTT/2.

<a id="2-5-logical-clock-happens-before-causal-order-slides-1620"></a>
### 2.5 Logical clock, happens-before, causal order (slides 16–20)

> **Happens-before (slide 16):**
> - let a and b be two events of the same process and a happens (chronologically) before b, then a → b holds;
> - let a be the event of sending a message in a process and b the event of receiving the very same message in another process, then a → b holds;
> - → is transitive: if a → b and b → c then a → c.

A **logical clock** assigns each event a number so that `a → b` implies `t(a) < t(b)` — no physical time needed. **Causal order** is exactly this partial order: `a → b` means a can have influenced b; events with neither `a → b` nor `b → a` are **concurrent**.

---

<a id="3-intuition-and-analogies"></a>
## 3. Intuition and analogies

| algorithm | analogy | what it really does |
|---|---|---|
| Cristian | asking someone the time and subtracting half the walk there and back | pulls every client to one authoritative clock |
| Berkeley | a meeting where everyone reads their watch and the chair announces each person's correction | computes an internal consensus, no UTC needed |
| NTP | a hierarchy of time servers, each trusting the one above | scales Cristian to the Internet |
| Lamport | numbering letters so that a reply always has a higher number than the letter it answers | orders events, does not measure time |
| vector clocks | each process keeps a row of counters, one per colleague | also detects *concurrency*, not just order |

---

<a id="4-cristian-s-algorithm-slides-1011"></a>
## 4. Cristian's algorithm (slides 10–11)

<a id="4-1-the-protocol"></a>
### 4.1 The protocol

A central **time server B** has a UTC receiver. Every other machine A asks at least every δ/2ρ seconds; B replies as fast as possible.

A records four timestamps:

| timestamp | taken by | meaning |
|---|---|---|
| T1 | A | local time when the request is sent |
| T2 | B | B's time when the request arrives (C_UTC) |
| T3 | B | B's time when the reply is sent |
| T4 | A | A's local time when the reply arrives |

Then

```
Tsync = C_UTC + ((T2 − T1) + (T4 − T3)) / 2
```

The numerator is the **total transport time** (request leg + reply leg); half of it is added to the server's timestamp. The deck's formula is on slide 11 — reproduce it, not a simplified version.

![DS6-slide11.png](attachments/DS6-slide11.png)
*Slide 11: the four timestamps and the correction formula.*

<a id="4-2-worked-example-numbers-invented-method-as-slide-11"></a>
### 4.2 Worked example (numbers invented, method as slide 11)

Client A's clock, server B's clock, all in ms:

- T1 = 0 (A sends)
- T2 = 150 (B receives; C_UTC = 150)
- T3 = 150 (B replies immediately)
- T4 = 400 (A receives)

**Arithmetic:**

```
request leg  = T2 − T1 = 150
reply leg    = T4 − T3 = 250
total        = 400 ms
half         = 200 ms
Tsync        = 150 + 200 = 350 ms
```

A's clock reads **400** at that moment, so A is **50 ms fast** and must be set to 350. Equivalently: offset = Tsync − T4 = **−50 ms**.

The simplified textbook form gives the same answer: RTT = T4 − T1 = 400, estimate = C_UTC + RTT/2 = 350.

**Error bound:** **±RTT/2 = ±200 ms** — the client cannot know how the total delay splits between the two legs. In this example the true legs differ by 100 ms, so the actual error is only 50 ms; that is luck, not knowledge. If the two legs are equal, the estimate is exact.

<a id="4-3-two-caveats"></a>
### 4.3 Two caveats

1. **Symmetric-delay assumption.** If the request takes 150 ms and the reply 250 ms, half of the total is wrong by 50 ms. Without an independent measurement you cannot do better than ±RTT/2.
2. **Never set the clock backwards.** A negative offset (here −50 ms, clock fast) must be introduced **gradually** — e.g. the timer adds 9 ms per tick instead of 10 until the correction is absorbed. Jumping backwards can make a compiled file look older than its source (the `make` problem again) `[book: the 9/11 ms trick is Tanenbaum's]`.

A third, practical caveat from slide 15: the server is a **single point of failure** and the algorithm is only good for intranets.

---

<a id="5-the-berkeley-algorithm-slides-1214"></a>
## 5. The Berkeley algorithm (slides 12–14)

<a id="5-1-the-idea"></a>
### 5.1 The idea

There is **no UTC receiver**. A **daemon** (time server) is active:

1. it **polls** every machine for its local time (or its deviation);
2. it computes a **mean**, optionally discarding the largest and smallest values (outlier rejection);
3. it sends each machine its **individual correction**;
4. every machine adjusts its clock.

![DS6-slide14.png](attachments/DS6-slide14.png)
*Slide 14: the daemon computes the mean and sends particular corrections (+5, +15, −20 — note they sum to zero).*

The result is an **internal consensus**, not absolute time: if the daemon's clock is wrong, all clocks become consistently wrong.

<a id="5-2-worked-example-4-clocks"></a>
### 5.2 Worked example — 4 clocks

Master **M** reads 10:00:00.000. The clients report:

| machine | local time | offset from M (ms) |
|---|---|---:|
| M (master) | 10:00:00.000 | 0 |
| A | 10:00:00.400 | +400 |
| B | 09:59:59.700 | −300 |
| C | 10:00:00.100 | +100 |

**Convention 1 — master included in the average** (the slide's picture is consistent with this: its three corrections sum to zero):

```
mean = (0 + 400 − 300 + 100) / 4 = 200 / 4 = +50 ms
```

| machine | correction | new time |
|---|---:|---|
| M | +50 | 10:00:00.050 |
| A | −350 | 10:00:00.050 |
| B | +350 | 10:00:00.050 |
| C | −50 | 10:00:00.050 |

The corrections sum to **0**, and all four clocks land on the same value. **Verified by recomputation.**

**Convention 2 — clients only** (master's own clock does not enter the average):

```
mean = (400 − 300 + 100) / 3 = 200 / 3 = +66.67 ms
```

| machine | correction | new time |
|---|---:|---|
| M | +66.67 | 10:00:00.067 |
| A | −333.33 | 10:00:00.067 |
| B | +366.67 | 10:00:00.067 |
| C | −33.33 | 10:00:00.067 |

Here the corrections sum to **+66.67 ms**, not zero — the residual is exactly the master's own correction. (Exact values are thirds: the mean is 200/3 ms; the table rounds to two decimals, so the rounded column adds to 66.68.) **Verified by recomputation.**

**The deck does not say which convention it uses.** In the exam, state your convention in one sentence ("I include the master in the average") and the arithmetic stays consistent; the marker checks the method, not the choice.

<a id="5-3-the-2-point-sub-question-which-values-are-exchanged-and-why"></a>
### 5.3 The 2-point sub-question: which values are exchanged, and why

> **Answer.** The daemon sends a **poll** (its own time, or a request for the local time). Each machine replies with **its local clock value** — or, equivalently, with **its current deviation from the daemon's time**. The daemon needs the individual values, not just "the time", because it must compute an **average** over all machines and then send each machine a **different correction**; the deviations are exactly the offsets from that average. Sending a single "correct time" would make the daemon a Cristian-style UTC server, which Berkeley deliberately is not.

Why the *times* rather than just the corrections: the correction for each machine is `mean − local_time`, so the daemon needs the local times (or the deviations from a common reference) before it can compute the mean.

<a id="5-4-the-decentralised-variant-slide-15"></a>
### 5.4 The decentralised variant (slide 15)

Problem with Cristian and Berkeley: a central server, only suitable for intranets.

Decentralised version, based on Berkeley:

- divide time into fixed **synchronisation intervals**;
- at the start of each interval every machine **broadcasts** its local time, **collects** the replies, and computes a new time: the **mean**, ignoring the largest and smallest values, and accounting for transmission time.

Broadcast is unrealistic in large systems, hence **NTP** on the Internet.

---

<a id="6-ntp-book-the-deck-only-names-it"></a>
## 6. NTP `[book — the deck only names it]`

The Network Time Protocol is Cristian's idea, hierarchical and symmetric:

- servers are organised in **strata** (stratum 0 = reference clock, stratum 1 = directly attached, …);
- a client computes the offset from the four timestamps (same formula as §4) and **also** an estimate of the delay;
- it keeps several samples and uses the **minimum delay** sample as the most reliable offset;
- it only adjusts to a server with a **lower stratum** (more accurate clock);
- gradual adjustment, never a backward jump;
- worldwide accuracy of roughly **1–50 ms**.

For the exam it is enough to say: NTP = scalable, hierarchical Cristian with delay filtering; the deck mentions it only as the Internet's answer to the decentralised variant.

---

<a id="7-lamport-s-logical-clocks-slides-1618"></a>
## 7. Lamport's logical clocks (slides 16–18)

<a id="7-1-the-three-rules-slide-16"></a>
### 7.1 The three rules (slide 16)

1. Same process, a before b → `a → b`.
2. a = send of a message, b = receive of the same message → `a → b`.
3. Transitive: `a → b` and `b → c` → `a → c`.

Events that are not related by → are **concurrent**; there is no "before" between them.

<a id="7-2-the-timestamp-rule-book-the-deck-shows-it-through-the-example"></a>
### 7.2 The timestamp rule `[book — the deck shows it through the example]`

Each process keeps a counter:

```
before any event:      C := C + 1
send message m:        attach C to m
receive message m:     C := max(C, m.timestamp) + 1
```

This guarantees the **clock condition**: `a → b ⇒ C(a) < C(b)`. The converse does **not** hold.

<a id="7-3-worked-example-own-numbers-same-rule"></a>
### 7.3 Worked example (own numbers, same rule)

Three processes, three events each:

```
P1:  a1(1) ──► send m1(2) ───────────────────────────────┐
                                                          │
P2:        b1(1) ──► recv m1(3) ──► b2(4) ──► send m2(5) ─┼──►
                                                          │
P3:                    c1(1) ──────────────────────────────┴──► recv m2(6) ──► c2(7)
```

| event | rule applied | timestamp |
|---|---|---:|
| a1 | first event of P1 | 1 |
| send m1 | increment | 2 |
| b1 | first event of P2 | 1 |
| recv m1 | max(1, 2) + 1 | 3 |
| b2 | increment | 4 |
| send m2 | increment | 5 |
| c1 | first event of P3 | 1 |
| recv m2 | max(1, 5) + 1 | 6 |
| c2 | increment | 7 |

Check the clock condition: m1 sent at 2, received at 3 (2 < 3 ✓); m2 sent at 5, received at 6 ✓.

**The deck's own example (slide 18)** does the same with clocks that already run at different speeds: a message arrives at a clock reading 56 but carries timestamp **60**, so P2 must adjust to **61** (`max(56, 60) + 1`); later a message carries **69** to P1, which therefore adjusts to **70**.

![DS6-slide18.png](attachments/DS6-slide18.png)
*Slide 18: three processes, four messages, two clock adjustments — the figure the lecture uses for the clock condition.*

<a id="7-4-why-lamport-order-is-not-causal-order"></a>
### 7.4 Why Lamport order is **not** causal order

Take `c1(1)` on P3 and `send m1(2)` on P1 from the example. The timestamps satisfy `1 < 2`, so Lamport would order **c1 before send m1** — but c1 can have no influence on m1's send: they are on different processes and no message connects them. They are **concurrent**.

So:

- `a → b` **implies** `t(a) < t(b)` (sound);
- `t(a) < t(b)` **does not imply** `a → b` (not complete).

Lamport timestamps give a **total order consistent with causality**, which is enough for mutual exclusion (chapter 07) but not for detecting concurrency — that needs vector clocks.

---

<a id="8-vector-clocks-slides-1921"></a>
## 8. Vector clocks (slides 19–21)

<a id="8-1-the-mechanism"></a>
### 8.1 The mechanism

Each process keeps a vector with one counter per process:

- own counter increments on every event;
- the whole vector is **sent with each message**;
- on receipt, the receiver takes the **element-wise maximum** of its own vector and the received one, then increments its own component.

<a id="8-2-comparison-rule-slide-20"></a>
### 8.2 Comparison rule (slide 20)

For vectors A = (A₁…Aₙ) and B = (B₁…Bₙ):

```
A → B   ⇔   ∀i: Aᵢ ≤ Bᵢ  and  ∃j: Aⱼ < Bⱼ
```

If neither `A → B` nor `B → A`, the events are **concurrent**.

<a id="8-3-worked-example"></a>
### 8.3 Worked example

```
P1: a(1,0,0) ──► send m1(2,0,0)
P2:      b(0,1,0) ──► recv m1 = max((0,1,0),(2,0,0)) + own = (2,2,0)
P3:                              c(0,0,1)
```

- `(2,0,0) → (2,2,0)` (all ≤, one <) — the send happens-before P2's receive ✓
- `(2,0,0)` vs `(0,0,1)`: 2 > 0 but 0 < 1 → **neither ≤** → concurrent ✓

That last comparison is the thing Lamport cannot do.

---

<a id="9-comparison"></a>
## 9. Comparison

| | Cristian | Berkeley | NTP | Lamport | vector clocks |
|---|---|---|---|---|---|
| what is synchronised | client clock to server | all clocks to the mean | Internet-wide physical time | event order | causality |
| reference | external UTC | internal consensus | external (stratum 0) | none | none |
| central component | yes (time server) | yes (daemon) | no (hierarchy) | no | no |
| assumptions | symmetric delays | master reachable, delays ≈ equal | filtering, strata | none | vector size = N |
| accuracy | ±RTT/2 | offset from mean, no absolute truth | ~1–50 ms | none (logical) | exact causality |
| cannot | scale, survive server loss | give absolute time | be simple | detect concurrency | order concurrent events |

The delay assumptions of Berkeley, the NTP figures and the "1–50 ms" accuracy are `[book]`; the deck only names NTP (slide 15).

---

<a id="10-recurring-exam-questions"></a>
## 10. Recurring exam questions

Both papers ask the **same** task; the wording is identical.

<a id="q1-please-explain-the-idea-of-the-berkeley-algorithm-for-clock-synchronization-incl-drawing-ws-2019-20-ex-5a-4-points-ws-2020-21-ex-4a-4-points"></a>
### Q1. "Please explain the idea of the Berkeley algorithm for clock synchronization (incl. drawing)." — WS 2019/20 Ex 5a (4 points), WS 2020/21 Ex 4a (4 points)

> **Answer.** A time daemon polls all machines for their local time, computes the **mean** (optionally discarding the largest and smallest values), and sends each machine its **individual correction**; each machine then adjusts its clock. No UTC receiver is needed — the result is an internal consensus. The daemon itself is corrected too (or, in the other convention, sets the mean).
>
> **Drawing:** daemon at the top with its clock; three machines below; arrows down labelled *poll*; arrows up labelled *local time*; arrows down labelled *correction +5 / +15 / −20*; all clocks showing the same time afterwards. The slide's own picture is the model.

<a id="q2-what-time-values-are-exactly-exchanged-in-the-messages-why-ws-2019-20-ex-5b-2-points-ws-2020-21-ex-4b-2-points"></a>
### Q2. "What time values are exactly exchanged in the messages? Why?" — WS 2019/20 Ex 5b (2 points), WS 2020/21 Ex 4b (2 points)

> **Answer.** The daemon sends a poll; each machine returns **its local clock reading** (equivalently, its deviation from the daemon's time). These individual values are needed because the daemon computes an **average** across all machines and derives a **different correction per machine** (`mean − local time`). A single broadcast "correct time" would be Cristian's algorithm, not Berkeley.

<a id="lamport-questions"></a>
### Lamport questions

**None found.** Neither WS 2019/20, WS 2020/21 nor WS 2021/22 contains a Lamport or vector-clock task. The chapter is still examinable in principle — the deck spends slides 16–21 on it — so learn the three happen-before rules and the clock condition, but do not expect a dedicated task based on these three papers.

---

<a id="11-traps-and-true-false-drills"></a>
## 11. Traps and true/false drills

| statement | verdict | why |
|---|---|---|
| Skew is the rate at which a clock drifts. | **false** | skew = offset; drift = rate (slide 7) |
| Two synchronised clocks stay synchronised. | **false** | they drift apart; resync every δ/2ρ (slide 9) |
| UTC is pure atomic time. | **false** | UTC = atomic time + leap seconds (slide 8) |
| Cristian's algorithm returns the exact time. | **false** | ±RTT/2 at best |
| Cristian assumes the request and reply delays are equal. | **true** | otherwise half the RTT is the wrong correction |
| A clock may be set backwards to correct it. | **false** | breaks `make` and every "later than" comparison; adjust gradually |
| Berkeley requires a UTC receiver. | **false** | it computes an internal mean |
| Berkeley needs the individual times, not just one "correct" time. | **true** | the correction is per machine |
| In Berkeley the corrections always sum to zero. | **depends** | true if the master is included in the average; otherwise the residual is the master's own correction |
| A Lamport timestamp measures physical time. | **false** | it is a logical counter |
| `a → b` implies `t(a) < t(b)`. | **true** | the clock condition |
| `t(a) < t(b)` implies `a → b`. | **false** | they may be concurrent (§7.4) |
| Vector clocks can detect concurrency. | **true** | neither vector ≤ the other |
| NTP is a single central server like Cristian. | **false** | hierarchical, strata, pairwise |
| A message's timestamp is set by the receiver. | **false** | the sender stamps it |

---

<a id="12-one-page-recall-sheet"></a>
## 12. One-page recall sheet

- **Why:** distributed `make` compares timestamps across machines with different clocks — stale binaries (slides 4–5).
- **Skew** = offset; **drift** = rate; ρ ≈ 10⁻⁶ s/s for quartz; resync every **δ/2ρ** (slides 7, 9).
- **UTC** = atomic time + leap seconds; DCF77 0.1–10 ms, GPS ~1 µs (slide 8).
- **Cristian:** T1 send, T2/T3 server, T4 receive; `Tsync = C_UTC + ((T2−T1)+(T4−T3))/2`; error ±RTT/2; symmetric-delay assumption; never go backwards (slide 11).
- **Berkeley:** daemon polls local times, computes mean (+outlier rejection), sends individual corrections; no UTC; internal consensus; corrections sum to zero iff the master is averaged in (slides 12–14).
- **Decentralised:** intervals + broadcast + mean ignoring extremes; NTP on the Internet (slide 15).
- **Lamport rules:** program order; send → receive; transitive. Counter rule: +1 per event, `max(local, msg)+1` on receive. `a→b ⇒ t(a)<t(b)`, not the converse (slides 16–18).
- **Vector clocks:** per-process counters, element-wise max on receive; `A→B ⇔ ∀i Aᵢ≤Bᵢ ∧ ∃j Aⱼ<Bⱼ`; concurrency detectable (slides 19–21).
- **Exam:** Berkeley (4) + exchanged values (2), identical in both papers.

---

<a id="13-sources"></a>
## 13. Sources

- Read in full: `DS_07_Synchronisation.pdf` (21 slides), `Exercise_10.pdf` (Cristian's algorithm as an Erlang exercise — its message is `{CUTC, t2, t3}`, exactly the three server values of §4).
- Exam tasks: WS 2019/20 Ex 5 (6 pts) and WS 2020/21 Ex 4 (6 pts) — **identical wording**; WS 2021/22 has no synchronisation task (checked all seven).
- **Numbers verified by recomputation:** Cristian RTT = 400 ms, Tsync = 350 ms, offset = −50 ms, bound ±200 ms; Berkeley incl. master mean = +50 ms with corrections (+50, −350, +350, −50) summing to 0; Berkeley clients-only mean = +66.67 ms with corrections (+66.67, −333.33, +366.67, −33.33) and residual +66.67; Lamport timestamps 1,2 / 1,3,4,5 / 1,6,7 satisfy max+1; vector clocks (2,0,0) vs (0,0,1) compare as concurrent.
- The Berkeley and Lamport numbers are **own examples** built with the slide's method — the deck gives no numeric example except the corrections +5/+15/−20 (slide 14) and the 60→61 / 69→70 adjustments (slide 18).
- `[book]`: NTP details (strata, minimum-delay filtering, 1–50 ms), the gradual 9/11 ms adjustment, the formal vector-clock construction, and the Lamport update rule.
- Slides embedded: 11 (Cristian timestamps), 14 (Berkeley corrections), 18 (Lamport example).
- **There are no official solutions for this course — all answers are model answers derived from the slides, with the arithmetic recomputed.**

---

**Related:** [DS Final Exam – Study Guide](exam-prep.md) · [05. Erlang](05-erlang.md) · [07. Coordination and Elections](07-coordination-and-elections.md)
