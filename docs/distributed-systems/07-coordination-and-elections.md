> **Scope:** why a coordinator is needed; assumptions of election algorithms; the bully algorithm (ELECTION / OK / COORDINATOR, the three cases, simultaneous elections, restart); ring election; mutual exclusion — central server, Ricart–Agrawala, token ring — with messages, delay, fairness and failure behaviour.
>
> **Sources:** `DS_08_Coordination.pdf` (18 slides, all read), exams WS 2019/20 Ex 6 and WS 2020/21 Ex 5, Tanenbaum & Van Steen ch. 6 for background where the deck is thin (marked `[book]`).
>
> **Exam weight:** **2 of 3** papers — WS 2019/20 Ex 6a (4 pts) and WS 2020/21 Ex 5a (4 pts) ask the *same* bully question; WS 2020/21 adds Ex 5b on simultaneous elections (2 pts). WS 2021/22 has no coordination task.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| Topic | Slides | Exams |
|---|---|---|
| Coordinator, election problem, assumptions | 3–4 | — |
| Bully: rules for the initiator | 5 | WS 2019/20 Ex 6a · WS 2020/21 Ex 5a |
| Bully: rules for the other processes | 6 | same |
| Bully: worked examples (4→5,6,7; 5 and 6 concurrent) | 7–9 | WS 2020/21 Ex 5b |
| Ring election | 10 | — |
| Mutual exclusion: assumptions, critical region | 11 | — |
| Central server algorithm | 12–13 | — |
| Ricart–Agrawala (distributed) | 14–15 | — |
| Token ring | 16 | — |
| Comparison table | 17 | — |

> **The one sentence this chapter is built on:** an election is a distributed agreement on "who is in charge", and every algorithm in this chapter is judged by what it does when the obvious answer (the highest id) is dead.

---

<a id="1-definitions"></a>
## 1. Definitions

<a id="1-1-coordinator-and-election-slides-34"></a>
### 1.1 Coordinator and election (slides 3–4)

> Many distributed systems require a **coordinator/initiator**, a node with a special role. Which node takes that role might be irrelevant — the coordinator should be **elected**.

**General problem (slide 3):** determine the process with the best voting result (often the **largest process id / network address**); every process may initiate an election; the result is **independent of the initiator**.

**Objective (slide 4):** assure that all processes agree on the **same** process being coordinator.

**Assumption (slide 4):** every process knows the voting values (process numbers) of all other processes, **but it is unknown whether they are active**. That single assumption is what makes elections non-trivial: the set of candidates is known, the set of live candidates is not.

<a id="1-2-bully-algorithm-slides-56"></a>
### 1.2 Bully algorithm (slides 5–6)

Three rules for the **initiator P**:

1. P sends an **ELECTION** message to all processes with a **higher** number.
2. If no process reacts, P wins and becomes coordinator — it sends a **COORDINATOR** message to all.
3. If one of the higher processes answers, that process takes over and P's task is finished.

Three rules for **every other process Q**:

1. Q may receive ELECTION messages from processes with a lower number at any time.
2. Q sends back an **OK** to show that it takes over the election (P is done).
3. If Q is not already running an election, it **initiates one**.

> The process with the highest number ("the strongest bull in town") eventually wins and becomes coordinator (slide 6).

<a id="1-3-ring-election-slide-10"></a>
### 1.3 Ring election (slide 10)

Processes are arranged in a **logical ring** (no token). Every process knows its **successor**.

1. A process that determines the coordinator is inactive sends an **ELECTION** message **with its process number** to its successor.
2. If the receiver is inactive, it is **skipped** and the message goes to its successor.
3. Every process that receives the message **adds its process number** to it.
4. When a process receives a message containing **its own number**, the election ends. The coordinator is the process with the **largest** number; all numbers in the message are the **active members** of the ring.
5. The message is changed into a **COORDINATOR** message and sent around again.

The deck's note: this also works for **several concurrent elections**.

<a id="1-4-mutual-exclusion-and-critical-section-slide-11"></a>
### 1.4 Mutual exclusion and critical section (slide 11)

Processes that manage shared data must coordinate access to avoid parallel access (data consistency) — **critical regions**. Single-processor mechanisms (semaphore, mutex, monitor, `synchronized`) do not work across machines.

**Assumptions of the algorithms (slide 11):** message transfer is **reliable**, processes **do not crash**, and for simplicity there is only **one** critical region. The failure behaviour in §5.4 is what happens when these assumptions break.

---

<a id="2-intuition-and-analogies"></a>
## 2. Intuition and analogies

| concept | analogy |
|---|---|
| election | a group agreeing who is in charge — the answer must be the same for everyone |
| bully | the strongest kid in the playground declares themselves captain; anyone weaker who is challenged simply defers |
| OK message in bully | "I'll take it from here" — not "you may go ahead" |
| ring election | passing a sheet of paper around; everyone signs it, and the highest number on it wins |
| central mutual exclusion | one doorman with a waiting list |
| Ricart–Agrawala | everyone asks everyone; you enter when nobody objects, objections are ordered by timestamp |
| token ring mutual exclusion | one talking stick circulating — only the holder may speak |

---

<a id="3-the-bully-algorithm-traced"></a>
## 3. The bully algorithm, traced

<a id="3-1-assumptions-for-the-traces"></a>
### 3.1 Assumptions for the traces

- ids are 1…5; **higher id wins**;
- ELECTION goes only to **higher** ids; **OK** is the reply that stops the sender;
- a crashed process is **fail-stop**: it sends nothing and never answers;
- messages are not lost or reordered, and an OK arrives **well before** the initiator's timeout (otherwise an initiator would wrongly declare itself winner);
- a timeout without any OK means "no higher process is alive".

<a id="3-2-trace-1-the-coordinator-5-has-crashed-process-2-notices"></a>
### 3.2 Trace 1 — the coordinator (5) has crashed, process 2 notices

| # | sender | receiver(s) | message | reaction |
|---:|---|---|---|---|
| 1 | 2 | 3, 4, 5 | ELECTION | 3 and 4 are higher → they will answer and take over; 5 is dead |
| 2 | 3 | 2 | OK | 2 stops its election — a higher process is alive |
| 3 | 4 | 2 | OK | 2 stops (it may receive both OKs; the first is enough) |
| 4 | 3 | 4, 5 | ELECTION | 4 answers OK; 5 silent |
| 5 | 4 | 3 | OK | 3 stops |
| 6 | 4 | 5 | ELECTION | **no reply** — 5 is crashed |
| 7 | 4 | — | (timeout) | no higher process answered → **4 wins** |
| 8 | 4 | 1, 2, 3, 5 | COORDINATOR(4) | 1–3 update their coordinator; 5 is unreachable |

**Final coordinator: 4** — the highest **active** process. Note that 2 and 3 never "lose" an election in a conflict; they simply stop when a higher process answers.

![DS7-slide7.png](attachments/DS7-slide7.png)
*Slide 7: the deck's version — process 4 sends ELECTION to 5, 6 and 7; 7 (the previous coordinator) has crashed; only 5 and 6 reply OK, so 4 is done.*

<a id="3-3-trace-2-two-nodes-start-at-the-same-time-ws-2020-21-ex-5b"></a>
### 3.3 Trace 2 — two nodes start at the same time (WS 2020/21 Ex 5b)

Ids 1–5, all alive, coordinator 5 is alive. Processes **2** and **4** both time out and start simultaneously (a lost COORDINATOR message, a slow coordinator, a restart — any trigger):

| # | sender | receiver(s) | message | reaction |
|---:|---|---|---|---|
| 1 | 2 | 3, 4, 5 | ELECTION | 3 and 4 answer OK and — being lower than 5 — start elections themselves |
| 2 | 4 | 5 | ELECTION | 4's own election, started at the same moment as 2's |
| 3 | 3 | 2 | OK | 2 learns a higher process is in the election |
| 4 | 3 | 4, 5 | ELECTION | 3 now runs its own election |
| 5 | 4 | 2 | OK | 2 is out — 4 is higher |
| 6 | 4 | 3 | OK | 3 is out — 4 is higher; 4 already has an election, so it starts no second one |
| 7 | 5 | 2 | OK | 5 is higher than 2 |
| 8 | 5 | 4 | OK | 5 is higher than 4 → 4 is out |
| 9 | 5 | 3 | OK | 5 is higher than 3 → 3 is out |
| 10 | 5 | — | (no higher process) | 5 wins without sending an ELECTION |
| 11 | 5 | 1, 2, 3, 4 | COORDINATOR(5) | everyone accepts 5 |

**Eventual outcome: exactly one coordinator, the highest active process (5).** The two elections do not conflict: every lower initiator is silenced by the OK of a higher one, so at most the highest process survives to declare victory. If 5 had been crashed, the same trace would end with **4** winning (step 7–11 disappear and 4's timeout decides).

The deck's own example (slides 7–9) is the same mechanism with ids 5, 6, 7:

- 5 sends ELECTION to 6 and 7; 6 sends ELECTION to 7; 7 is crashed;
- 6 replies OK to 5 → 5 is out;
- 6 gets no reply at all → **6 wins**, announces COORDINATOR(6).

<a id="3-4-what-happens-when-a-process-restarts-slide-9"></a>
### 3.4 What happens when a process restarts (slide 9)

A restarted node **does not know the current coordinator**, so it immediately initiates an election. Consequence worth remembering: if the restarted node has the **highest** id, it will win and displace a perfectly good coordinator — the bully algorithm has no notion of "the current coordinator is fine".

---

<a id="4-ring-election-traced"></a>
## 4. Ring election, traced

Same five processes, arranged as the logical ring **1 → 2 → 3 → 4 → 5 → 1**. Process **5** (the coordinator) has crashed; process **4** notices and starts.

| # | holder | sends to | message content | what happens |
|---:|---|---|---|---|
| 1 | 4 | 5 | `[4]` | 5 is dead → skipped, forwarded to 1 |
| 2 | 1 | 2 | `[4, 1]` | 1 adds itself |
| 3 | 2 | 3 | `[4, 1, 2]` | 2 adds itself |
| 4 | 3 | 4 | `[4, 1, 2, 3]` | 3 adds itself |
| 5 | 4 | — | `[4, 1, 2, 3, 4]` | 4 sees **its own number** → election ends |
| 6 | 4 | 1, 2, 3 | COORDINATOR(4) | max of the collected numbers = 4; active set = {1,2,3,4} |

**Final coordinator: 4**, the highest active process — the same result as bully, but with every live process learning the full **active membership** as a side effect. That is the practical advantage of the ring: after the election, everyone knows who is still there.

![DS7-slide10.png](attachments/DS7-slide10.png)
*Slide 10: the deck's ring — the ELECTION message accumulates process numbers, crashed nodes are skipped, and the message returns to its originator.*

**Concurrent elections:** if two processes start at the same time, two messages circulate; each collects numbers and each returns to its own originator. Both compute the same **maximum**, so both announce the same coordinator — that is why the slide says it is also valid for several concurrent elections.

---

<a id="5-mutual-exclusion"></a>
## 5. Mutual exclusion

<a id="5-1-central-server-slides-1213"></a>
### 5.1 Central server (slides 12–13)

One process **K** is the coordinator for the resource and keeps a **FIFO queue** of waiting processes.

1. P asks K for permission.
2. If nobody is in the critical region, K sends **OK**.
3. Otherwise P is queued; when the current holder leaves, it notifies K, which sends OK to the **oldest** entry.

| advantages | disadvantages |
|---|---|
| guaranteed exclusive access | coordinator is a **single point of failure** |
| fair (request order), no starvation | coordinator can become a **bottleneck** |
| easy to implement | hard to tell whether the coordinator crashed or denies access |
| **3 messages** per access | |

<a id="5-2-ricartagrawala-distributed-slides-1415"></a>
### 5.2 Ricart–Agrawala (distributed, slides 14–15)

Assumption: a **total order** of all events exists (e.g. Lamport timestamps, chapter 06).

- P wants to enter: sends `(process number, timestamp)` to **all** other processes.
- Receiver Q decides:
  - not in the critical region and not interested → reply **OK**;
  - in the critical region → **record** P's request until it leaves;
  - interested too → compare timestamps, the **smaller (earlier)** wins → OK or record.
- P enters when it has **OK from all** processes.
- On leaving, P sends OK to all **recorded** processes.

| advantages | disadvantages |
|---|---|
| no deadlock, no starvation | **2(n−1)** messages per entry |
| no single point of failure | many failure points: no answer = access denied |
| | overloaded processes slow everyone down |
| | needs group membership (or manage it yourself) |
| | slower and more complicated than the central version |

<a id="5-3-token-ring-slide-16"></a>
### 5.3 Token ring (slide 16)

A **logical ring** is built; the first process gets a **token** that circulates.

- a process that **holds the token** may enter the critical region;
- after leaving, it **passes the token on**.

| advantages | disadvantages |
|---|---|
| no synchronisation delay | **token loss**, **token duplication** |
| no starvation | crash of any process breaks the ring |
| no deadlock | ring reconfiguration needed |
| | no proper order of events (whoever holds the token goes) |

<a id="5-4-the-comparison-the-deck-prints-slide-17"></a>
### 5.4 The comparison the deck prints (slide 17)

| algorithm | messages for enter/leave | delay before enter (in messages) | problems |
|---|---|---|---|
| centralized | 3 | 2 | crash of coordinator |
| distributed | 2(n−1) | 2(n−1) | crash of any process |
| token ring | 1 to ∞ | 0 to n−1 | lost token, crash of processes |

The deck's verdict: **"The centralized algorithm seems to be the best."** Fewest messages, shortest delay, easiest to implement — the price is the single point of failure.

![DS7-slide17.png](attachments/DS7-slide17.png)
*Slide 17: the numbers to quote in a comparison question.*

<a id="5-5-failure-behaviour-in-one-table"></a>
### 5.5 Failure behaviour in one table

| | coordinator/master dies | an ordinary participant dies | recovery |
|---|---|---|---|
| central server | nobody gets permission (queue frozen) | its queued request stays, harmless | elect a new coordinator (this chapter!) |
| Ricart–Agrawala | no special role | its OK never comes → requesters block forever unless timeouts/membership are used | remove the process from the group |
| token ring | if the holder dies, the **token is lost** | the ring is broken, the token cannot circulate | rebuild the ring, regenerate the token |

That table is the honest bridge between §5 and §3: mutual exclusion assumes no crashes (slide 11), and the moment that assumption fails you need an election to repair the coordinator or the ring.

---

<a id="6-recurring-exam-questions"></a>
## 6. Recurring exam questions

<a id="q1-please-explain-the-bully-algorithm-for-coordinator-election-in-a-distributed-system-how-do-the-different-nodes-in-the-distributed-system-behave-please-illustrate-your-answer-with-drawings-ws-2019-20-ex-6a-4-points-ws-2020-21-ex-5a-4-points"></a>
### Q1. "Please explain the bully algorithm for coordinator election in a distributed system. How do the different nodes in the distributed system behave? Please illustrate your answer with drawings." — WS 2019/20 Ex 6a (4 points), WS 2020/21 Ex 5a (4 points)

> **Answer.** Assumption: every process knows all process numbers, but not which processes are alive. A process P that detects the coordinator's failure sends an **ELECTION** message to all processes with a **higher** number. Every such process answers **OK** and, if it is not already running an election, starts its own election (sending ELECTION to the processes above it). If P receives no OK, it declares itself coordinator and sends **COORDINATOR** to all. Since every lower process defers to any higher one, the process with the highest number that is actually alive wins, and all processes converge on it. Crashed processes simply never answer; a restarted process does not know the coordinator and starts a new election.
>
> **Drawing (sequence):**
>
> ```
>  2                3                4                5 (crashed)
>  ├─ELECTION──────►│                │                │
>  ├─ELECTION───────────────────────►│                │
>  ├─ELECTION────────────────────────────────────────►│  no answer
>  │◄────OK─────────┤                │                │
>  │◄─────────────────OK─────────────┤                │
>  │                ├─ELECTION──────►│                │
>  │                ├─ELECTION───────────────────────►│  no answer
>  │                │◄────OK─────────┤                │
>  │                │                ├─ELECTION───────►│  no answer
>  │                │                │  timeout → 4 wins
>  │◄─────────────────COORDINATOR(4)─┤                │
>  │◄────COORD(4)───┤                │                │
> ```

<a id="q2-please-describe-what-happens-in-the-bully-algorithm-if-two-nodes-initiate-an-election-at-the-same-time-what-is-the-eventual-outcome-ws-2020-21-ex-5b-2-points"></a>
### Q2. "Please describe what happens in the bully algorithm, if two nodes initiate an election at the same time. What is the eventual outcome?" — WS 2020/21 Ex 5b (2 points)

> **Answer.** Both send ELECTION to all higher processes. Every process that receives such a message replies OK and joins the election itself, so each of the two initiators is silenced by any **higher** process that answers. The lower of the two drops out as soon as it gets an OK; the higher one also drops out if there is a still higher live process. In the end only the **highest active process** runs an election without receiving any OK, and it wins. **Eventual outcome: exactly one coordinator — the highest active process — with no deadlock and no split brain**, because the OK rule makes every lower candidacy terminate.

---

<a id="7-traps-and-true-false-drills"></a>
## 7. Traps and true/false drills

| statement | verdict | why |
|---|---|---|
| The bully initiator sends ELECTION to all processes. | **false** | only to processes with a **higher** id (slide 5) |
| An OK in the bully algorithm means "you may enter the critical region". | **false** | it means "I take over the election" |
| A lower-numbered process can win if the higher ones are merely slow. | **false** | only if they do not answer at all (crash); the timeout must be generous |
| Two simultaneous elections produce two coordinators. | **false** | lower candidacies are silenced by OK; one winner remains |
| A restarted process automatically learns the current coordinator. | **false** | it starts a new election immediately (slide 9) |
| Ring election needs a token. | **false** | the slide says explicitly "no token" |
| In ring election the initiator becomes coordinator. | **false** | the largest number in the collected list wins |
| Ring election cannot handle concurrent elections. | **false** | both messages compute the same maximum |
| Ring election also tells everyone who is still alive. | **true** | the collected numbers are the active members |
| Central mutual exclusion needs 3 messages per access. | **true** | request, OK, release (slide 13) |
| Ricart–Agrawala needs 2(n−1) messages per entry. | **true** | slide 15 |
| Ricart–Agrawala can deadlock. | **false** | slide 15: no deadlock, no starvation |
| In a token ring, no process starves. | **true** | everyone eventually gets the token — but token loss/duplication breaks it |
| The deck recommends the distributed algorithm. | **false** | "the centralized algorithm seems to be the best" (slide 17) |

---

<a id="8-one-page-recall-sheet"></a>
## 8. One-page recall sheet

- **Election:** agree on one coordinator; candidates known, liveness unknown (slides 3–4).
- **Bully:** ELECTION to higher ids → OK means "I take over" → no OK means "I win" → COORDINATOR broadcast. Highest active wins (slides 5–6).
- **Bully restart:** new node starts an election, even if the current coordinator is fine (slide 9).
- **Simultaneous elections:** lower initiators drop out on the first OK; one winner — the highest active (WS 2020/21 Ex 5b).
- **Ring:** ELECTION with numbers around the ring, skip dead nodes, add your number, stop at your own number; max wins; then COORDINATOR (slide 10).
- **Central ME:** 3 messages, FIFO queue, fair, single point of failure (slides 12–13).
- **Ricart–Agrawala:** request(ts, pid) to all, OK when nobody objects, smaller timestamp wins, 2(n−1) messages, no deadlock (slides 14–15).
- **Token ring:** token = permission; no starvation; loss/duplication/crash are the problems (slide 16).
- **Comparison:** 3 / 2(n−1) / 1…∞ messages; delay 2 / 2(n−1) / 0…n−1; central looks best (slide 17).
- **Exam:** bully 4 pts with drawings; +2 pts for simultaneous elections.

---

<a id="9-sources"></a>
## 9. Sources

- Read in full: `DS_08_Coordination.pdf` (18 slides), `Distributed-Systems-Exam-WS201920.pdf` Ex 6, `Distributed-Systems-Exam-WS202021.pdf` Ex 5.
- Exam tasks found: WS 2019/20 Ex 6a (4 pts) and WS 2020/21 Ex 5a (4 pts) — identical wording; WS 2020/21 Ex 5b (2 pts) simultaneous elections. WS 2021/22 contains no coordination task (checked all seven exercises).
- **Traces verified by hand against the algorithm's rules:** in trace 1 no process ever receives an OK from a lower id, 4 is the highest active id, and every step respects "only higher ids are addressed"; trace 2 ends with the highest active id (5) and, if 5 were dead, with 4.
- The five-process traces are **own examples** built with the slide rules; the deck's own examples use ids 0–7 (bully, slide 7) and 0–6 (ring, slide 10) and are quoted where they differ.
- `[book]`: Tanenbaum & Van Steen ch. 6 for the wider context of elections and mutual exclusion; the deck itself covers all three mutual-exclusion algorithms, so nothing in §5 is book-only except the failure-behaviour table in §5.5.
- Slides embedded: 7 (bully example), 10 (ring election), 17 (comparison table).
- **There are no official solutions for this course — all answers are model answers derived from the slides.**

---

**Related:** [DS Final Exam – Study Guide](exam-prep.md) · [06. Synchronisation and Clocks](06-synchronisation-and-clocks.md) · [08. Replication and Consistency](08-replication-and-consistency.md)
