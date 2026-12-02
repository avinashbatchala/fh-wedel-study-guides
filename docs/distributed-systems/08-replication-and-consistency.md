> **Scope:** why replicate; the consistency problem; the data store model and the course's notation; data-centric models (strict, linearizable, sequential, causal, FIFO); eventual consistency; client-centric models (monotonic reads, monotonic writes, read-your-writes, writes-follow-reads); the Usenet case; replica placement and quorums.
>
> **Sources:** `DS_09_Replication.pdf` (22 slides, all read), `Distributed-Systems-Exam-WS201920/202021/202122.pdf` (searched for replication and consistency tasks), Tanenbaum & Van Steen ch. 7 for the models the deck only names (marked `[book]`).
> **Exam weight: 0 of 3 papers.** WS 2019/20, WS 2020/21 and WS 2021/22 contain **no** replication or consistency task — the only matches are the phrase *replication transparency* in chapter 01 and *eventual outcome* in the election question. This is nevertheless a full lecture chapter (22 slides) and an obvious candidate for the next exam, so it is written to exam standard.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| Topic | Slides | Exam |
|---|---|---|
| Why replicate: availability, reliability, performance | 3–4 | none |
| The consistency problem, the scalability dilemma | 5 | none |
| Usenet example | 6 | none |
| System model: objects, replicas, middleware | 7–8 | none |
| Consistency model as a contract | 9 | none |
| Notation: R/W/WS | 10 | none |
| Strict consistency | 11 | none |
| Sequential consistency | 12 | none |
| Linearizability | 13 | none |
| Causal consistency | 14–15 | none |
| Comparison of the four | 16 | none |
| Eventual consistency and its problem | 17–19 | none |
| Monotonic reads (client-centric) | 20 | none |
| FIFO, weak, release, entry, monotonic writes, read-your-writes, writes-follow-reads | 21 | none |

> **The one sentence this chapter is built on:** every consistency model is an answer to "what counts as the last write when there is no global clock" — and the models differ only in how much of that question they refuse to answer.

---

<a id="1-definitions"></a>
## 1. Definitions

<a id="1-1-replica-and-replication-slides-3-7"></a>
### 1.1 Replica and replication (slides 3, 7)

> Replication means storing one or several copies of data. A process P that accesses data can access any replica. We strive to achieve transparency. In an ideal situation P always gets the same result. So we need to achieve consistency between copies.

**System model (slide 7):**

- the data in the system is a collection of **objects** (a file, a Java object, …);
- every **logical object** is represented by a set of **physical replicas**;
- replicas need **not** have identical values at all times — they can differ;
- the replication logic can live **inside the objects** or **outside, in middleware** (advantage: the programmer does not need to think about replication).

<a id="1-2-consistency-model-slide-9"></a>
### 1.2 Consistency model (slide 9)

> **Consistency model:** a **contract between a data store and the processes that access it** — "if the processes follow certain rules, then the data store will work in a correct way."

The assumption behind every model: a read is expected to return the value of the **last write**. The problem: **there is no global clock**, so "last" is undefined. Each model resolves it differently.

| | data-centric | client-centric |
|---|---|---|
| viewpoint | the **data store** (all processes) | **one client** |
| question | which global ordering of operations is allowed? | which guarantees does *this* client get when it moves between replicas? |
| typical use | shared data with concurrent writers | mobile users, caches, mailboxes |
| examples | strict, linearizable, sequential, causal, FIFO, weak, release, entry | monotonic reads/writes, read-your-writes, writes-follow-reads |

<a id="1-3-the-models"></a>
### 1.3 The models

| model | definition | slide |
|---|---|---|
| **strict** | every read returns the value of the **latest** write operation; requires **absolute global time** | 11 |
| **linearizable** | all processes see concurrent accesses in the same order, **and** that order respects global timestamps | 13 |
| **sequential** | all processes see all concurrent accesses in the **same order**; no timestamps, any interleaving is fine | 12 |
| **causal** | writes that are **causally related** are seen by all processes in the same order; unrelated writes may be ordered differently | 14–15 |
| **FIFO** `[book]` | writes **by the same process** are seen everywhere in the order that process issued them; writes by different processes may be seen in different orders | named on 21 |
| **eventual** | if there are no updates for a long time, all replicas become consistent | 17 |
| **monotonic reads** | once a process has read a value of x, every later read returns that value or a **newer** one | 20 |
| **monotonic writes** `[book]` | a process's write on x completes before any later write by the same process on x | named on 21 |
| **read-your-writes** `[book]` | a read by a process after its own write sees that write (or a newer value) | named on 21 |
| **writes-follow-reads** `[book]` | a write following a read by the same process is applied to the same or a newer value than was read | named on 21 |

<a id="1-4-notation-slide-10-use-exactly-this"></a>
### 1.4 Notation (slide 10 — use exactly this)

```
Pn: R(x)a      process Pn reads variable x and gets value a
Pn: W(x)b      process Pn overwrites x with value b
Ln: R(x)a      value a is read from the local copy Ln
Ln: W(x)b      x is overwritten with b in the local copy Ln
Ln: WS(x)      a sequence of writes is executed on x in the local copy Ln
```

---

<a id="2-intuition-and-analogies"></a>
## 2. Intuition and analogies

| concept | analogy |
|---|---|
| replication | several copies of a shared document on different laptops |
| consistency model | the rule the team agrees on for "when is a copy up to date enough" |
| strict | every reader sees the very last keystroke instantly — impossible without a single shared brain |
| sequential | everybody sees the same edit history, but it need not be the real-time one |
| linearizable | the same history, plus "the edit that happened later in real time must also appear later" |
| causal | a reply never appears before the message it answers; unrelated messages may cross |
| eventual | everyone will agree by tomorrow if nobody edits anything today |
| monotonic reads | your inbox never loses mail that you already saw |
| read-your-writes | after you post, you can see your own post |
| writes-follow-reads | you cannot answer a message you have not seen |

---

<a id="3-why-replicate-and-what-it-costs-slides-35"></a>
## 3. Why replicate — and what it costs (slides 3–5)

<a id="3-1-the-two-goals-slide-4"></a>
### 3.1 The two goals (slide 4)

| goal | mechanism |
|---|---|
| **reliability / availability** | if a replica is unavailable, others can be used; for damaged or forged data, access several replicas and use the **majority** result |
| **efficiency** | place replicas in different network regions, or simply duplicate servers at one location |

<a id="3-2-the-cost-slide-5"></a>
### 3.2 The cost (slide 5)

- different copies must be kept **consistent**;
- the problem grows with the **number of copies** and their **geographic spread**;
- strict-consistency mechanisms exist but hurt **performance**;
- the deck's dilemma: "we want better scalability for improved performance, but the mechanisms to achieve this reduce performance";
- the deck's conclusion: **"only solution: no strict consistency."** Read that as "the solution is to choose a weaker model", not "consistency is optional".

<a id="3-3-the-usenet-example-slide-6"></a>
### 3.3 The Usenet example (slide 6)

Two views of the same newsgroup on two sites show **different messages in different order**, or **missing messages**. The deck's verdict: "for news OK, but what about other applications?"

Why it happens: updates are **propagated lazily**; each site applies them in the order they arrive, and some never arrive. The model that describes this is **eventual consistency**; the models that would repair specific symptoms are in §4.

---

<a id="4-the-consistency-models-each-with-a-violating-timeline"></a>
## 4. The consistency models, each with a violating timeline

<a id="4-1-strict-consistency-slide-11"></a>
### 4.1 Strict consistency (slide 11)

> Every read has the value of the **latest** write operation as its result. Necessary for this: **absolute global time**. Impossible to achieve in distributed systems, therefore not possible to implement.

![DS8-slide11.png](attachments/DS8-slide11.png)
*Slide 11: left — correct (P2 reads a after P1's write); right — not correct (P2 reads NIL after the write completed).*

**Violating timeline (slide 11, right):**

| time | P1 | P2 |
|---|---|---|
| t1 | `W(x)a` | |
| t2 | | `R(x)NIL` |
| t3 | | `R(x)a` |

The read at t2 returns a value that never existed after t1 — strict consistency forbids it.

<a id="4-2-sequential-consistency-slide-12"></a>
### 4.2 Sequential consistency (slide 12)

> If several concurrent processes access the same data, then **every combination of read and write operations is acceptable as long as all processes see the same sequence**. Time is not important — only order.

**Violating timeline:** two writes, two readers, opposite orders.

| time | P1 | P2 | P3 | P4 |
|---|---|---|---|---|
| t1 | `W(x)a` | | | |
| t2 | | `W(x)b` | | |
| t3 | | | `R(x)b` | `R(x)a` |
| t4 | | | `R(x)a` | `R(x)b` |

P3 sees **b then a**, P4 sees **a then b** — the two readers disagree on the order, so the store is not sequentially consistent. Note the interleaving itself is *not* the problem: any single order would be acceptable.

<a id="4-3-linearizability-slide-13"></a>
### 4.3 Linearizability (slide 13)

> Between strict and sequential: use **synchronised clocks** and assign **timestamps** to operations; the order is no longer arbitrary but follows the timestamps.

**Violating timeline:** `W(x)a` is timestamped 10 and completes before `W(x)b` at timestamp 20, but a reader sees **b** first and **a** afterwards. That is allowed by sequential consistency (if everyone agrees) but forbidden here, because the timestamps contradict the observed order.

<a id="4-4-causal-consistency-slides-1415"></a>
### 4.4 Causal consistency (slides 14–15)

> Comparable to Lamport's happens-before. Write operations that have a **potential causal relation** must be seen by all processes in the same order. For operations that are not in this relation, the order does not matter.

The canonical causal chain: `W(x)a → R(x)a → W(x)b`, where **a is used to calculate b**.

![DS8-slide15.png](attachments/DS8-slide15.png)
*Slide 15: (a) W(x)a → R(x)a → W(x)b makes b causally dependent on a; P3 and P4 see b before a → not causally consistent. (b) no causal link between the two writes, so both orders are fine.*

**Violating timeline (slide 15a):**

| time | P1 | P2 | P3 | P4 |
|---|---|---|---|---|
| t1 | `W(x)a` | | | |
| t2 | | `R(x)a` | | |
| t3 | | `W(x)b` | | |
| t4 | | | `R(x)b` | `R(x)a` |
| t5 | | | `R(x)a` | `R(x)b` |

Because b was computed from a, everyone must see a before b; P3 and P4 see b first → violation. In slide 15b the same picture **without** the read at t2 is causally consistent: the two writes are concurrent.

<a id="4-5-fifo-consistency-book"></a>
### 4.5 FIFO consistency `[book]`

> Writes **by the same process** are performed in the correct order everywhere; writes by different processes may be seen in different orders.

**Violating timeline:** P1 writes `W(x)a` then `W(x)b`; P2 sees **b before a**. Only same-process order is protected — that is exactly what makes FIFO cheaper than sequential and what makes it "almost" monotonic writes, but for all processes.

<a id="4-6-eventual-consistency-slide-17"></a>
### 4.6 Eventual consistency (slide 17)

> If there are no updates for a long time span, then all replicas become consistent over time. Typical applications: **DNS**, **web caching**. Advantage: easy to implement, because write-write conflicts are infrequent.

**Violating timeline** is not a timeline but a state: updates stop at t, and at t + Δ the replicas still differ — then the model is violated.

**The known problem (slides 18–19):** a client that **switches replicas** can see inconsistent behaviour — a mobile user updates at one location, moves, and the new location has not received the update. The fix is the client-centric models.

<a id="4-7-client-centric-models-slide-20-names-on-21"></a>
### 4.7 Client-centric models (slide 20, names on 21)

**Monotonic reads (slide 20, defined there):**

> If a process reads the value of a variable x, then every additional read operation will result in the same or a **newer** value of x — once seen, never older.

![DS8-slide20.png](attachments/DS8-slide20.png)
*Slide 20: left — R(x₂) includes WS(x₁), correct; right — the client reads x₂ that does not include x₁, not correct.*

| time | client P at L1 | client P at L2 |
|---|---|---|
| t1 | `R(x₁)` | |
| t2 | | `R(x₂)` — with x₂ **not** including x₁ |

Violation: the second read is older than the first (the slide's "not correct" case).

**Monotonic writes `[book]`:** a write is only performed on a copy that already reflects all previous writes by the same process. Violation: P writes x₁ at L1, then x₂ at L2 where x₁ has not yet been applied.

**Read-your-writes `[book]`:** after a write, the same process always sees that write. Violation: P writes x₁ at L1, then reads at L2 and gets a value **without** x₁ (the classic "I edited my web page but the browser shows the old one").

**Writes-follow-reads `[book]`:** a write that follows a read is applied to the same or a newer value than was read. Violation: P reads article A at L1, posts a reply B at L2 where A has not arrived — other readers then see the reply before the article. (Tanenbaum's own example is exactly a newsgroup.)

---

<a id="5-the-comparison-the-deck-prints-slide-16"></a>
## 5. The comparison the deck prints (slide 16)

| model | description (slide wording) |
|---|---|
| **strict** | absolute timed order of concurrent access is relevant |
| **linearizable** | all processes must see all concurrent accesses in the same order; **in addition** accesses are ordered by global time stamps |
| **sequential** | all processes see all concurrent accesses in the same order; accesses need **not** be timely ordered |
| **causal** | all processes see **causally connected** accesses in the same order |

Read it as a ladder: strict ⊃ linearizable ⊃ sequential ⊃ causal, each one dropping one requirement. The deck then introduces **eventual consistency** as the practical weaker model beyond that ladder.

---

<a id="6-replica-placement-propagation-and-quorums-book-not-in-the-deck"></a>
## 6. Replica placement, propagation and quorums `[book — not in the deck]`

The deck gives only the data-store picture (slide 8). The standard vocabulary:

- **replica placement:** where copies live (per node, per region, per continent);
- **update propagation:** how a write reaches the other copies — push (eager) or pull (lazy, as in Usenet);
- **quorums:** with N replicas, a read contacts N_R servers, a write N_W, subject to

```
N_R + N_W > N      (prevents read-write conflicts)
N_W > N/2          (prevents write-write conflicts)
```

- **ROWA** (read-one, write-all): fastest reads, most expensive writes.

Quorums are the usual way to get something close to sequential consistency without a single primary. None of this is on the slides; use it only to answer "how would you implement it".

**CAP** `[general knowledge — not in this deck, and not in this edition of the book]`: under a network partition you can keep consistency or availability, not both. It is useful for the decision section below, but do not present it as course material.

---

<a id="7-when-to-use-which-model"></a>
## 7. When to use which model

| application | requirement | suitable model |
|---|---|---|
| bank transfer / account balance | a read must never return a value older than the last committed write | strict/linearizable (or a single primary with synchronous replication) |
| ticket booking / inventory | no double sale under concurrency | quorum with `N_W > N/2`, or sequential consistency |
| discussion forum, Usenet, news feed | replies should not appear before the article; order within a thread | **causal** (eventual is acceptable for the feed itself) |
| web cache / CDN | stale for seconds is fine | **eventual** |
| mobile mailbox, user profile across sites | the same user must never see older data after moving | **monotonic reads** |
| "I edited my page, why is it old?" | the author must see their own update | **read-your-writes** |
| reply to a post | the reply must be stored where the original is | **writes-follow-reads** |
| collaborative text editing | everyone converges | eventual + conflict resolution (CRDT/OT) `[book]` |

**The rule of thumb:** replicate for availability and latency, then pick the **weakest** model the application can tolerate — the weaker the model, the cheaper and faster the replication.

---

<a id="8-likely-exam-questions-derived-no-past-paper-occurrence"></a>
## 8. Likely exam questions — DERIVED, no past-paper occurrence

> **Read this first:** none of these questions appears in WS 2019/20, WS 2020/21 or WS 2021/22. They are written in the style of the papers (4–6 point explanation tasks) because the chapter is examinable, and they are labelled as derived so that nothing here is mistaken for a real citation.

<a id="d1-explain-the-difference-between-strict-and-sequential-consistency-4-points-derived"></a>
### D1. Explain the difference between strict and sequential consistency. (4 points, derived)

> **Answer.** **Strict** requires an absolute global time: every read returns the value of the **latest** write, so the order of operations is the real-time order. **Sequential** drops the time requirement: any interleaving of the concurrent operations is acceptable **provided all processes see the same one**. Strict is therefore impossible in a distributed system (no global clock), while sequential is implementable; linearizability sits between them by adding global timestamps to the sequential order.

<a id="d2-which-client-centric-consistency-model-does-this-timeline-violate-24-points-derived"></a>
### D2. Which client-centric consistency model does this timeline violate? (2–4 points, derived)

> Timeline: a user writes a record at replica L1; later the same user reads the record at replica L2 and does not see the write.
>
> **Answer.** **Read-your-writes** consistency. It guarantees that a write by a process is visible to any later read by **the same process**, independent of the replica. (If the user had *read* a value and later read an older one, the violated model would be **monotonic reads**; if the user had written twice and the second write had been applied before the first, it would be **monotonic writes**.)

<a id="d3-why-can-strict-consistency-not-be-implemented-in-a-distributed-system-and-what-is-the-practical-alternative-4-points-derived"></a>
### D3. Why can strict consistency not be implemented in a distributed system, and what is the practical alternative? (4 points, derived)

> **Answer.** Strict consistency needs a single absolute order of all operations, i.e. a **global clock**; clocks drift and messages are delayed, so two nodes cannot agree on which of two concurrent operations was "last". The practical alternatives are weaker models: **sequential** (same order everywhere, no time), **causal** (order only where causality exists), **eventual** (converge when updates stop), or **client-centric** guarantees for a single user. In practice strictness is bought with a single primary and synchronous replication, at the cost of availability and latency.

<a id="d4-why-does-replication-make-consistency-harder-and-why-is-eventual-consistency-often-the-only-scalable-answer-4-points-derived"></a>
### D4. Why does replication make consistency harder, and why is eventual consistency often the only scalable answer? (4 points, derived)

> **Answer.** Every additional replica adds a copy that must be updated; the wider the distribution and the more copies, the longer the propagation and the more likely concurrent writes. Mechanisms that enforce strict consistency (locking, synchronous update everywhere) reduce throughput and availability — the deck's dilemma. Eventual consistency accepts temporary divergence and converges when updates stop, which scales because write-write conflicts are rare in the applications that use it (DNS, caches) — at the price that a client switching replicas may observe stale or reordered data, which the client-centric models then repair.

---

<a id="9-traps-and-true-false-drills"></a>
## 9. Traps and true/false drills

| statement | verdict | why |
|---|---|---|
| Replication improves availability and consistency at the same time. | **false** | it improves availability and performance, and makes consistency harder (slide 5) |
| Replicas must always hold identical values. | **false** | they may differ; the model says how much (slide 7) |
| Strict consistency can be implemented with synchronised clocks. | **false** | it needs an absolute global order; NTP accuracy is not enough (slide 11) |
| Sequential consistency requires global timestamps. | **false** | only the same order for everyone; time is irrelevant (slide 12) |
| Linearizability is weaker than sequential consistency. | **false** | it is stronger — sequential plus timestamp order (slide 13) |
| Causal consistency orders every pair of writes. | **false** | only causally related ones (slide 14) |
| In causal consistency, `W(x)a → R(x)a → W(x)b` forces everyone to see a before b. | **true** | b depends on a (slide 15) |
| FIFO consistency orders all writes globally. | **false** | only writes by the same process `[book]` |
| Eventual consistency means replicas are always equal. | **false** | they converge only when updates stop (slide 17) |
| Eventual consistency is a good fit for DNS and web caches. | **true** | slide 17 |
| A client that switches replicas can see inconsistency even under eventual consistency. | **true** | the mobile-user problem (slide 18) |
| Monotonic reads forbid reading an older value after a newer one. | **true** | slide 20 |
| Read-your-writes guarantees that **other** clients see your write. | **false** | only the writing process |
| Writes-follow-reads is the model behind "a reply must not appear before the article". | **true** | Tanenbaum's newsgroup example `[book]` |
| Quorums require `N_R + N_W > N`. | **true** | otherwise read-write conflicts are possible `[book]` |

---

<a id="10-one-page-recall-sheet"></a>
## 10. One-page recall sheet

- **Why replicate:** availability/reliability (failover, majority vote against damaged data) + efficiency (regional copies) (slide 4).
- **Problem:** consistency; more copies and wider spread make it worse; strict mechanisms cost performance; "only solution: no strict consistency" (slide 5).
- **Model:** logical object = set of physical replicas; replicas may differ; replication logic in objects or middleware (slide 7).
- **Contract:** "if processes follow the rules, the store is correct"; "last write" needs a definition because there is no global clock (slide 9).
- **Notation:** `Pn: R(x)a`, `Pn: W(x)b`, `Ln: R(x)a`, `Ln: W(x)b`, `Ln: WS(x)` (slide 10).
- **Ladder:** strict (global time) ⊃ linearizable (timestamps) ⊃ sequential (same order, no time) ⊃ causal (only causally related) ⊃ eventual (converge when idle).
- **Client-centric:** monotonic reads (never older), monotonic writes (own writes in order), read-your-writes (see your own write), writes-follow-reads (build on what you read).
- **Usenet:** lazy propagation → different order, missing messages → eventual consistency; causal / writes-follow-reads fix the reply-before-article symptom.
- **Quorums `[book]`:** `N_R + N_W > N`, `N_W > N/2`, ROWA.
- **Exam:** **0/3 papers** — no question exists; the likely forms are D1–D4 above.

---

<a id="11-sources"></a>
## 11. Sources

- Read in full: `DS_09_Replication.pdf` (22 slides).
- **Search result (verified):** all three papers were searched for `replica`, `consisten`, `quorum`, `eventual`. The only hits are "replication transparency" (WS 2020/21 Ex 1b, WS 2021/22 Ex 2b — chapter 01) and "eventual outcome" (WS 2020/21 Ex 5b — chapter 07). **There is no replication or consistency task in WS 2019/20, WS 2020/21 or WS 2021/22.**
- `[book]` content: FIFO consistency, monotonic writes, read-your-writes, writes-follow-reads (the deck only **names** them on slide 21), replica placement, update propagation and quorums (Tanenbaum & Van Steen ch. 7).
- `[general]`: CAP — not on the slides and not in this edition of the book.
- Slides embedded: 11 (strict consistency timelines), 15 (causal consistency timelines), 20 (monotonic reads).
- **No exam citation in §8 is real** — every question there is labelled derived; the model answers are written from the slides and the book.
- **There are no official solutions for this course — all answers are model answers derived from the slides.**

---

**Related:** [DS Final Exam – Study Guide](exam-prep.md) · [07. Coordination and Elections](07-coordination-and-elections.md) · [09. Previous Papers and Mock Examinations](09-previous-papers-and-mock-examinations.md)
