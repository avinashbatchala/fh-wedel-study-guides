---
title: Distributed Systems Exam Prep
tags:
  - exams
  - distributed-systems
exam-date: 2026-02-12
exam-time: "13:00"
---

!!! info "Exam"
    📅 12 Feb · 🕐 13:00 · 60 minutes · written answers · no aids
    42–44 points, pass at half (21–22). English questions, answers in English or German.
    Schedule: [Exam Schedule](../exam-schedule.md)

<a id="exam-shape"></a>
## Exam shape

| part | value |
|---|---|
| duration | 60 min |
| points | 44 (2019/20) · 42 (2020/21) · 42 (2021/22) |
| pass mark | half the points |
| tasks | 6–7, each split into a–f sub-questions |
| answers | written on the sheet; drawings are explicitly requested |
| sources of truth | 3 papers only — 2019/20, 2020/21, 2021/22 |

<a id="points-table-from-the-three-papers"></a>
## Points table (from the three papers)

| chapter | WS 2019/20 | WS 2020/21 | WS 2021/22 | comment |
|---|---:|---:|---:|---|
| 01 Introduction, transparency, middleware, SOA | 2 | 2 | 14 | transparency every year; SOA only 2021/22 |
| 02 Threads and processes | 3 | 10 | 8 | never absent |
| 03 Communication, RPC, XML-RPC, Protocol Buffers | 13 | 12 | 14 | **largest block** |
| 04 Naming | 2 | 0 | 0 | one question, once |
| 05 Erlang | 14 | 6 | 6 | essay once, MCQ twice |
| 06 Synchronisation / clocks | 6 | 6 | 0 | Berkeley only |
| 07 Coordination / elections | 4 | 6 | 0 | bully only |
| 08 Replication and consistency | 0 | 0 | 0 | lecture topic, never examined |
| **total** | **44** | **42** | **42** | sums verified |

<a id="pass-strategy-where-the-points-are"></a>
## Pass strategy — where the points are

<a id="tier-1-must-know-this-is-the-pass"></a>
### Tier 1 — must know (this is the pass)

**The arithmetic:** communication + Erlang are **27 / 18 / 20** points — on average about **half of every paper**. Transparency (2/2/2) and threads (3/10/8) add **5 / 12 / 10**. Get these four chapters right and Part 1 of the grade is secured.

- **Communication: error semantics + RPC** (13 / 12 / 14 pts — 3/3 papers)
    - Learn: [5. Error semantics — the guaranteed 4-point question](03-communication-rpc-and-serialization.md#5-error-semantics-the-guaranteed-4-point-question) and [4. RPC](03-communication-rpc-and-serialization.md#4-rpc)
    - Drill: [03.1 four error semantics](09-previous-papers-and-mock-examinations.md#q0301) · [03.3 at-least-once diagram](09-previous-papers-and-mock-examinations.md#q0303) · [03.4 lost request/reply](09-previous-papers-and-mock-examinations.md#q0304)
- **XML-RPC: structure, types, binary, JSON-RPC** (8–10 pts in two papers)
    - Learn: [6. XML-RPC](03-communication-rpc-and-serialization.md#6-xml-rpc)
    - Drill: [03.9 request/response structure](09-previous-papers-and-mock-examinations.md#q0309) · [03.6 data types](09-previous-papers-and-mock-examinations.md#q0306) · [03.10 binary via base64](09-previous-papers-and-mock-examinations.md#q0310) · [03.11 vs JSON-RPC](09-previous-papers-and-mock-examinations.md#q0311)
- **Protocol Buffers** (9 pts, once — but a whole sub-task)
    - Learn: [8. Protocol Buffers](03-communication-rpc-and-serialization.md#8-protocol-buffers)
    - Drill: [03.2 PB tasks/types/usage/evolution](09-previous-papers-and-mock-examinations.md#q0302)
- **Erlang: server pattern + supervision** (14 / 6 / 6 — 3/3 papers)
    - Learn: [5. The canonical server pattern — the 5-point answer](05-erlang.md#5-the-canonical-server-pattern-the-5-point-answer) and [7. Supervision and fault tolerance (DS_05 18–19, DS_06 12–17)](05-erlang.md#7-supervision-and-fault-tolerance-ds05-1819-ds06-1217)
    - Drill: [05.1 message exchange](09-previous-papers-and-mock-examinations.md#q0501) · [05.2 server structure](09-previous-papers-and-mock-examinations.md#q0502) · [05.4 supervision](09-previous-papers-and-mock-examinations.md#q0504)
- **Erlang MCQ block** (6 pts in two papers; the 12 statements repeat)
    - Learn: [11. The multiple-choice bank (12 statements)](05-erlang.md#11-the-multiple-choice-bank-12-statements)
    - Drill: [05.5 characterisation](09-previous-papers-and-mock-examinations.md#q0505) · [05.7 send semantics](09-previous-papers-and-mock-examinations.md#q0507) · [05.9 supervision](09-previous-papers-and-mock-examinations.md#q0509)
- **Transparency types** (2 pts every year, 3/3)
    - Learn: [5. Distribution transparency — the exam item (slide 16)](01-introduction-transparency-and-middleware.md#5-distribution-transparency-the-exam-item-slide-16)
    - Drill: [01.2 fault](09-previous-papers-and-mock-examinations.md#q0102) · [01.3 access](09-previous-papers-and-mock-examinations.md#q0103) · [01.4 replication](09-previous-papers-and-mock-examinations.md#q0104) · [01.5 relocation](09-previous-papers-and-mock-examinations.md#q0105)
- **Processes vs threads + states** (3 / 10 / 8 — 3/3)
    - Learn: [3. Process vs thread — the table the exam asks for](02-threads-processes-and-concurrency.md#3-process-vs-thread-the-table-the-exam-asks-for)
    - Drill: [02.1 difference](09-previous-papers-and-mock-examinations.md#q0201) · [02.2 advantages](09-previous-papers-and-mock-examinations.md#q0202) · [02.3 states + diagram](09-previous-papers-and-mock-examinations.md#q0203)

<a id="tier-2-high-value-for-little-effort"></a>
### Tier 2 — high value for little effort

- **Berkeley algorithm** (6 pts in 2019/20 and 2020/21)
    - Learn: [5. The Berkeley algorithm (slides 12–14)](06-synchronisation-and-clocks.md#5-the-berkeley-algorithm-slides-1214)
    - Drill: [06.1 Berkeley idea + drawing](09-previous-papers-and-mock-examinations.md#q0601) · [06.2 which values are exchanged](09-previous-papers-and-mock-examinations.md#q0602)
- **Bully algorithm** (4 pts and 4+2 pts in two papers)
    - Learn: [3. The bully algorithm, traced](07-coordination-and-elections.md#3-the-bully-algorithm-traced)
    - Drill: [07.1 bully + drawings](09-previous-papers-and-mock-examinations.md#q0701) · [07.2 simultaneous elections](09-previous-papers-and-mock-examinations.md#q0702)

<a id="tier-3-only-after-the-tiers-above"></a>
### Tier 3 — only after the tiers above

- **Naming service** (2 pts, once)
    - Learn: [5. Resolution walkthroughs](04-naming-and-naming-services.md#5-resolution-walkthroughs)
    - Drill: [04.1 purpose + how it works](09-previous-papers-and-mock-examinations.md#q0401)
- **Middleware + SOA** (4 + 8 pts, only 2021/22)
    - Learn: [6. Middleware (slides 17–19)](01-introduction-transparency-and-middleware.md#6-middleware-slides-1719) and [7. Architectures](01-introduction-transparency-and-middleware.md#7-architectures)
    - Drill: [01.6 middleware](09-previous-papers-and-mock-examinations.md#q0106) · [01.7 approaches](09-previous-papers-and-mock-examinations.md#q0107) · [01.8 SOA basic service](09-previous-papers-and-mock-examinations.md#q0108) · [01.9 fundamental SOA](09-previous-papers-and-mock-examinations.md#q0109)

<a id="deprioritise-but-do-not-skip-blindly"></a>
### Deprioritise — but do not skip blindly

- **Replication and consistency (chapter 08): 0 of 3 papers.** It is a full lecture chapter (22 slides), never examined in 2019–2022. Read the ladder (strict ⊃ linearizable ⊃ sequential ⊃ causal ⊃ eventual) once and leave it; if the next paper changes style, this is the most likely "new" task.
    - Learn: [4. The consistency models, each with a violating timeline](08-replication-and-consistency.md#4-the-consistency-models-each-with-a-violating-timeline)

<a id="three-traps-that-cost-easy-points"></a>
### Three traps that cost easy points

1. **No official solutions exist.** No booklets, no key, no German version — for this course or for your own older notes. Every "marked answer" you see is someone's derivation, including mine.
2. **The SOA gap.** WS 2021/22 asks for 8 points on basic services and fundamental SOA, and none of the ten decks contains that material. Learn the exam's own wording (atomic, stateless, data-centric vs logic-centric; frontends + basic services + backends, no orchestration) and label it as derived.
3. **The twelve Erlang MCQ statements.** Ten of them test the same facts in 2020/21 and 2021/22 — characterisation, PID, send-and-pray, mailbox pattern matching, `link`/`spawn_link`. Memorise all twelve; they are 6 free points.

<a id="7-day-plan"></a>
### 7-day plan

| day | chapters | drill |
|---|---|---|
| 1 | 03 error semantics + RPC | `^q0301` · `^q0303` · `^q0304` |
| 2 | 03 XML-RPC | `^q0305`–`^q0311` |
| 3 | 03 Protocol Buffers + 05 server pattern | `^q0302` · `^q0501` · `^q0502` · `^q0504` |
| 4 | 05 MCQ + 02 threads | `^q0505`–`^q0511` · `^q0201`–`^q0203` |
| 5 | 01 transparency, middleware, SOA | `^q0101`–`^q0109` |
| 6 | 06 Berkeley + 07 bully + 04 naming | `^q0601` · `^q0602` · `^q0701` · `^q0702` · `^q0401` |
| 7 | all | **Mock A or B under 60 min**, then only the wrong tasks |

Mocks A, B and C live in §6 of the question-bank note; each sums to 44 / 42 / 42.

<a id="question-bank-shortcuts"></a>
## Question-bank shortcuts

The 40 distinct questions with model answers are grouped by chapter in [3. Question bank](09-previous-papers-and-mock-examinations.md#3-question-bank):

[01 Introduction (9)](09-previous-papers-and-mock-examinations.md#3-1-chapter-01-introduction-transparency-middleware-soa) · [02 Threads (3)](09-previous-papers-and-mock-examinations.md#3-2-chapter-02-threads-and-processes) · [03 Communication (12)](09-previous-papers-and-mock-examinations.md#3-3-chapter-03-communication-rpc-serialization) · [04 Naming (1)](09-previous-papers-and-mock-examinations.md#3-4-chapter-04-naming) · [05 Erlang (11)](09-previous-papers-and-mock-examinations.md#3-5-chapter-05-erlang) · [06 Sync (2)](09-previous-papers-and-mock-examinations.md#3-6-chapter-06-synchronisation-and-clocks) · [07 Coordination (2)](09-previous-papers-and-mock-examinations.md#3-7-chapter-07-coordination-and-elections) · [08 Replication (0)](09-previous-papers-and-mock-examinations.md#3-8-chapter-08-replication-and-consistency)

<a id="resources"></a>
## Resources

- **Slides:** `Distributed Systems/WS25/All/` (ten decks, DS_01–DS_09 incl. 03a) — identical copies in `WS25/Class Slides/`
- **Exams:** `Distributed Systems/WS25/Final Exams/` — three PDFs, no solutions
- **Exercises:** `Distributed Systems/WS25/All/Exercise_01.pdf` … `Exercise_10.pdf` (sockets, PB, gRPC, XML-RPC, RMI, Erlang)
- **Lab:** `Distributed Systems/distributed-sys-lab/` (Java/Maven: counter, HTTP server, gRPC, RPC)
- **Books:** Tanenbaum & Van Steen, *Distributed Systems* (2nd ed.) · Oaks & Wong, *Java Threads* (3rd ed.) — the PDFs are no longer in this folder; re-download if you need them

<a id="chapter-notes"></a>
## Chapter notes

[01. Introduction, Transparency and Middleware](01-introduction-transparency-and-middleware.md) · [02. Threads, Processes and Concurrency](02-threads-processes-and-concurrency.md) · [03. Communication, RPC and Serialization](03-communication-rpc-and-serialization.md) · [04. Naming and Naming Services](04-naming-and-naming-services.md) · [05. Erlang](05-erlang.md) · [06. Synchronisation and Clocks](06-synchronisation-and-clocks.md) · [07. Coordination and Elections](07-coordination-and-elections.md) · [08. Replication and Consistency](08-replication-and-consistency.md) · [09. Previous Papers and Mock Examinations](09-previous-papers-and-mock-examinations.md)

**Related:** [09. Previous Papers and Mock Examinations](09-previous-papers-and-mock-examinations.md) · [08. Replication and Consistency](08-replication-and-consistency.md)
