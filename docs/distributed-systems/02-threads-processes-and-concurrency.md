> **Scope:** process = program in execution; process states and their transitions; context switch and PCB; threads — what is shared and what is private; user-level vs kernel-level threads; Java threads; the happens-before relation; data conflicts and `synchronized`; liveness (deadlock, livelock, starvation); server threading architectures; the Exercise-1 counter experiment.
>
> **Sources:** `DS_02_Threads_Processes.pdf` (slides 1–27, all read), `Ch1.md` (draft, content only), `Exercise_01.pdf`, `distributed-sys-lab/` (`Counter.java`, `SynchronizedCounter.java`, `Exercise1.java`, `HttpServer.java`), `Java Threads` 3rd ed. for Java API details marked `[book]`, and the three papers (WS 2019/20 Ex 2, WS 2020/21 Ex 2, WS 2021/22 Ex 3).
>
> **Exam weight:** asked in **3/3** papers — 3, 10 and 8 points. The process/thread difference is the cheapest point in the whole exam; the five process states with a diagram is the 6–8 point version.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| Topic | Slides | Exams |
|---|---|---|
| Process definition, resources, PCB | 3–4, 7 | WS 2019/20, WS 2020/21, WS 2021/22 (definition) |
| Process states and the transition diagram | 5–6 | WS 2020/21 (8 pts), WS 2021/22 (6 pts) |
| Scheduling, queues | 8–9 | — |
| Context switch (process vs thread) | 10–11 | WS 2019/20 (advantages), WS 2021/22 (2 pts) |
| Threads: shared vs private, why threads | 11–13 | all three |
| User-level vs kernel-level threads | 14 | — |
| Threads in distributed systems, server architectures | 15–16 | — |
| Happens-before | 19–22 | not yet asked |
| `synchronized`, data conflict, atomic access | 23–25 | — |
| Liveness: deadlock, livelock, starvation | 26–27 | — |

> **The one sentence this chapter is built on:** a process is a program with its own address space; a thread is a control flow inside that address space — so threads are cheap and dangerous at the same time, and everything else in the chapter is about controlling that danger.

---

<a id="1-definitions"></a>
## 1. Definitions

<a id="1-1-process-slide-3-quote-this"></a>
### 1.1 Process (slide 3 — quote this)

> **Definition (Process).** A Process is a program in execution.
> - Its excution is strictly sequential. [sic]
> - Often many — user processes in applications and kernel processes in the operating system kernel — exist.
> - Every process has its own address space.
> - Processes run independently of each other.

A process uses resources (slide 4): disk space, CPU time, input/output, co-processors. "Access to the same resource by several processes has to be coordinated."

<a id="1-2-process-states-slides-56-the-68-point-answer"></a>
### 1.2 Process states (slides 5–6 — the 6–8 point answer)

| state | meaning (slide wording) |
|---|---|
| created (new) | process has just been created |
| ready (waiting, runnable) | ready to be executed but waits until a processor becomes available |
| running (executing, active) | commands of the process execute |
| blocked (sleeping) | process waits for a resource that is used by another process |
| terminated | process has ended after it executed all its commands |

Slide 5 adds the sentence that makes the diagram make sense: "At any time a (single-core-)processor can execute at most one process."

![DS2-slide5.png](attachments/DS2-slide5.png)
*Slide 5: the five states with the deck's own definitions — this is the table to reproduce in the exam.*

<a id="1-3-context-switch-and-pcb"></a>
### 1.3 Context switch and PCB

- **Context switch** (slide 10): the kernel saves the state of the running process and restores the state of the next one, so that execution can resume later. The slide shows the three-step cost: user→kernel transition, switch P1→P2, kernel→user transition. Definition of "state" is standard `[book]`: program counter, registers, stack pointer, memory-management information.
- **PCB** (slide 7): the operating system "represents a process by a Process Control Block (PCB)". The deck does not list its fields; the standard contents are `[book]`: identifier, state, program counter, registers, scheduling information, memory limits, open resources.

**Why the distinction matters for the exam:** a process switch changes the address space (expensive); a thread switch inside the same process does not (slide 11: "Changing threads happens in user space; small effort as no context switch is necessary").

<a id="1-4-thread-slide-11"></a>
### 1.4 Thread (slide 11)

> Every process has its own address space and **several (sequential) control flows, in so called threads**. Every thread **shares memory/address space with all other threads of the same process** and **has a control flow of its own**.

So the split is:

| shared by all threads of a process | private to each thread |
|---|---|
| address space / heap | stack |
| open files and resources | program counter |
| process-wide state (static variables) | registers |
| | thread state (Java `Thread.State`) |

The "private" column is `[book]` — the deck states only "shares memory" and "own control flow". But it is the standard answer and the reason a thread switch is cheap.

<a id="1-5-happens-before-slides-1922"></a>
### 1.5 Happens-before (slides 19–22)

The deck's argument, in order:

1. On a single core only one thread runs at a time; interleaving creates the *illusion* of concurrency (19).
2. Threads release the CPU when they access resources or when their time slice ends (preemptive scheduling) (19).
3. On multicore threads really run in parallel, and caches are not synchronised permanently — so "sooner/later in time" is too strong a condition (20).
4. Therefore: **make no explicit assumption about the order of thread execution**; a change made by one thread is visible to another **only** if a happens-before relation is established (21).
5. A happens-before relation is established **only by synchronisation and certain operations** (such as `start`, `join`, …) (21).

The formal definition is quoted from the Java Language Specification on slide 22:

> **Definition (Happens-before Order).** Two actions can be ordered by a happens-before relationship. If one action happens-before another, then the first is visible to and ordered before the second. If we have two actions x and y, we write hb(x,y) to indicate that x happens-before y.
> - If x and y are actions of the same thread and x comes before y in program order, then hb(x,y).
> - There is a happens-before edge from the end of a constructor of an object to the start of a finalizer (§12.6) for that object.
> - If an action x synchronizes-with a following action y, then we also have hb(x,y).
> - If hb(x,y) and hb(y,z), then hb(x,z).

And the sentence that examiners like: the presence of a happens-before relationship does not force the implementation to execute in that order — reordering is legal if the result is consistent with a legal execution.

**Intuition.** Happens-before is not "earlier on the clock"; it is "guaranteed visible and ordered". Two events without the relation may be seen in either order by different threads.

**Analogy.** Two people writing in separate notebooks: unless one hands the notebook over (synchronisation), nobody can claim which entry was written first.

<a id="1-6-data-conflict-critical-section-monitor"></a>
### 1.6 Data conflict, critical section, monitor

> **Definition (data conflict / data race, slide 24).** A (sequential) program execution has a data conflict (data race), if two conflicting accesses are executed that are not in a happens-before relation.
>
> **Definition (correctly synchronized, slide 24).** A program is correctly synchronized, if and only if all possible sequential executions of its threads do not have data conflicts.

- **Critical section** `[book, not on the slides]`: the piece of code that accesses a shared resource and must not be executed by two threads at the same time. The deck's mechanism for it is the `synchronized` method (slide 23), not the term.
- **Monitor** `[book]`: the locking construct behind `synchronized` — every Java object has an implicit monitor; `synchronized` methods lock `this`, static ones lock the class object. The deck says only: "At most one thread is allowed to execute commands in a synchronized method" and that synchronized methods "establish a happens-before relation with all later calls of the method" (slide 23).

Slide 25 (atomic access) gives the trap: an atomic action happens conceptually in a single step, is not dividable and cannot overlap. **`c++` is not atomic.** Atomic are reads and writes of references and simple data (`int`, `bool` — but **not** `long`, `double`), and even those do not create happens-before relations, so synchronisation is still required.

<a id="1-7-liveness-slides-2627"></a>
### 1.7 Liveness (slides 26–27)

> **Definition (alive, slide 26).** A program that makes progress in its calculations, is alive. [sic]

Affected by three failures (slide 27):

| failure | definition (slide wording) | are the threads blocked? |
|---|---|---|
| **deadlock** | two or more threads wait for each other | yes — they are "no longer alive" |
| **livelock** | threads are not blocked but make no progress, e.g. they repeatedly react to one another | no — they run, but uselessly |
| **starvation** | a thread is not executed any longer, e.g. because another thread occupies a resource permanently | not necessarily — it is simply never scheduled |

**The exam-safe distinction:** deadlock = waiting; livelock = running but stuck; starvation = runnable but never chosen.

---

<a id="2-intuition-and-analogies"></a>
## 2. Intuition and analogies

| concept | analogy | real-world example |
|---|---|---|
| process | a flat with its own kitchen and its own front door | a JVM running one application |
| thread | several cooks in that one kitchen, sharing the same fridge | a web server handling requests |
| context switch | handing over the kitchen: write down where you were, the next cook reads their notes | OS switching between two JVMs |
| race condition | two people editing the same line of a document, both saving | two threads incrementing a counter |
| critical section | the only key to the pantry | `synchronized` method |
| deadlock | two people each holding the key the other needs | two threads locking A then B / B then A |
| livelock | two people stepping aside for each other forever in a corridor | retry loops that keep colliding |
| starvation | one cook never gets the stove because another never leaves it | low-priority thread never scheduled |
| happens-before | a signed receipt: only then is the delivery provable | `join()` before reading a result |

---

<a id="3-process-vs-thread-the-table-the-exam-asks-for"></a>
## 3. Process vs thread — the table the exam asks for

<a id="3-1-the-comparison"></a>
### 3.1 The comparison

| property | process | thread |
|---|---|---|
| memory | own memory | shares the process memory (heap); own stack |
| address space | own | shared with all threads of the process |
| creation cost | high — new address space, kernel structures | low — created in user space (slide 11) |
| context switch | expensive — address space changes (slide 10) | cheap — no address-space change (slide 11) |
| communication | IPC: sockets, pipes, shared-memory segments | direct through shared memory |
| fault isolation | strong — a crash stays in the process | weak — a bad write can corrupt the whole process |
| crash impact | other processes keep running | an uncaught exception kills the thread; a JVM crash kills all threads |
| distribution | can be placed on another machine | confined to its process (and machine) |

**Advantages of threads over processes** (slide 13, verbatim):

- application run faster by parallel processing of subtasks [sic]
- creation is simpler than process creation
- context switch is faster than for processes
- shared use of process resources

**Drawbacks of threads** (slide 13):

- difficult to divide tasks into subtasks and assign them to threads
- coordination of resource access is required
- new concepts: communication, synchronisation

**Advantages of processes over threads** — the exam asks it in this direction (WS 2019/20, WS 2021/22), so invert the table; this inversion is a derivation, not a slide sentence:

- **fault isolation**: a crashing process does not corrupt another process's memory; a crashing thread can take the whole process with it;
- **no accidental shared state**: communication is explicit (IPC), so there are no data races on a shared heap;
- **independent placement**: a process can run on another machine, a thread cannot;
- **independent lifecycle and security**: separate credentials, separate restart.

**Disadvantages of processes over threads:** expensive creation and context switch, more memory, and IPC instead of a simple shared variable.

<a id="3-2-the-state-diagram-draw-this"></a>
### 3.2 The state diagram (draw this)

```
                 admitted             dispatch
   created ────────────────► ready ────────────────► running ──────► terminated
                               ▲   ◄────────────────   │
                               │      preempted        │ wait for resource / event
                               │                       ▼
                               └──── blocked ◄─────────┘
                                  event occurs
```

Read it as five states and six transitions:

| transition | trigger |
|---|---|
| created → ready | admitted by the long-term scheduler |
| ready → running | dispatcher assigns the CPU (short-term scheduler) |
| running → ready | time slice ends / preemption |
| running → blocked | waits for a resource or an event (I/O, lock, message) |
| blocked → ready | the event occurs / the resource becomes free |
| running → terminated | process finishes or is killed |

**Common exam mistake:** drawing "blocked → running". A blocked process must first become **ready** and wait for the dispatcher — that is what makes the diagram a cycle and not a shortcut.

<a id="3-3-scheduling-and-queues-slides-89-context-for-the-diagram"></a>
### 3.3 Scheduling and queues (slides 8–9, context for the diagram)

| scheduler | question it answers |
|---|---|
| long-term (admission) | which processes are considered to run at all? |
| mid-term | which processes are swapped out to virtual memory? |
| short-term | which process gets CPU time on a processor? |

Queues: **job queue** (all processes of the system), **ready queue** (in memory, state ready), **device queue** (waiting for I/O). This is the machinery behind the arrows in the diagram above.

<a id="3-4-threads-in-distributed-systems-slides-12-1516"></a>
### 3.4 Threads in distributed systems (slides 12, 15–16)

A node must communicate with other nodes **and** process several requests in parallel — concurrency is required, therefore threads (slide 12). Two places where they appear:

**Client (slide 15):** one thread per request, so a waiting request does not block the UI thread ("Thread 1 is not blocked while thread 2 waits for a result"; example: web browser).

**Server — four architectures** (slides 15–16):

| architecture | thread created per … | advantage | drawback |
|---|---|---|---|
| thread-per-request | request | simplest, maximum parallelism | creation/destruction overhead; memory shortage can deny service |
| thread-per-connection | client connection | fewer threads than requests | one connection with many requests can overload its thread |
| thread-per-object | remote object | overhead reduced further | response times can go up |
| worker pool | fixed N workers + dispatcher | bounded resources | pool can be too small; context changes between dispatcher and workers |

![DS2-slide16.png](attachments/DS2-slide16.png)
*Slide 16: the three thread-per-* architectures (the worker pool is on slide 15).*

![DS2-slide11.png](attachments/DS2-slide11.png)
*Slide 11: threads share the address space of their process; only the control flow is private.*

---

<a id="4-worked-interleaving-the-lost-update"></a>
## 4. Worked interleaving — the lost update

<a id="4-1-two-threads-one-increment-each"></a>
### 4.1 Two threads, one increment each

Counter `c = 0`, two threads `T1` and `T2`, each executes the body of `increment()` once:

```java
int b = c;     // read
b = b + 1;     // modify (a register operation)
c = b;         // write
```

| step | thread | action | value read | `c` in memory after the step |
|---:|---|---|---:|---:|
| 1 | T1 | `b1 = c` | 0 | 0 |
| 2 | T2 | `b2 = c` | 0 | 0 |
| 3 | T1 | `b1 = b1 + 1` | — | 0 |
| 4 | T2 | `b2 = b2 + 1` | — | 0 |
| 5 | T1 | `c = b1` | — | **1** |
| 6 | T2 | `c = b2` | — | **1** |

The final value is **1**, but two increments happened, so the correct value is **2**. T2's write overwrote T1's write: **one lost update**.

Generalise: if each of two threads increments `N` times, the correct value is `2N`; an execution that loses `k` updates ends at `2N − k`. The result is not "random garbage" — it is a value between `N` and `2N`.

**Why step 2 can happen at all:** nothing orders the read of T2 after the write of T1 — there is no happens-before edge between them (slide 21).

<a id="4-2-the-same-table-with-a-lock"></a>
### 4.2 The same table with a lock

`synchronized void increment()` locks the counter object for the whole method body:

| step | thread | action | `c` after |
|---:|---|---|---:|
| 1 | T1 | **acquires the monitor**, `b1 = c` → 0 | 0 |
| 2 | T2 | tries to enter `increment()` → **blocks** | 0 |
| 3 | T1 | `b1 = b1 + 1`, `c = b1` | 1 |
| 4 | T1 | **releases the monitor** | 1 |
| 5 | T2 | **acquires the monitor**, `b2 = c` → 1 | 1 |
| 6 | T2 | `c = b2 + 1` → writes 2 | **2** |

The lock does not make the update atomic by itself — it removes the interleaving, because T2 cannot read between T1's read and write. The `synchronized` method also establishes the happens-before edge that makes T1's write visible to T2 (slide 23).

<a id="4-3-the-experiment-executed"></a>
### 4.3 The experiment, executed

I ran the two-thread experiment on OpenJDK 26 with a deliberate 60 ms sleep between read and write, to force the window:

```
unsynchronized final value = 1
synchronized   final value = 2
```

And the same pattern without the artificial sleep, 100 000 increments per thread (one run):

```
(a) unsynchronized = 106928 (expected 200000)
(b) synchronized   = 200000 (expected 200000)
```

The exact number in (a) changes between runs — that is the point: an unsynchronized result is **not reproducible**. The 93 072 missing increments in that run are lost updates (and, on a multicore JVM, stale reads).

---

<a id="5-java-code-three-minimal-programs"></a>
## 5. Java code — three minimal programs

All three compile and run (verified on OpenJDK 26). (a) and (b) are the Exercise-1 pattern; (c) is `[book API]`, not on the slides.

<a id="a-unsynchronized-counter-the-bug"></a>
### (a) Unsynchronized counter — the bug

```java
class Counter {
    private int c = 0;

    void increment() {          // read-modify-write, not atomic
        c = c + 1;
    }
    int value() { return c; }
}

Counter counter = new Counter();
Runnable task = () -> { for (int i = 0; i < 100_000; i++) counter.increment(); };

Thread t1 = new Thread(task);
Thread t2 = new Thread(task);
t1.start();
t2.start();
t1.join();
t2.join();
System.out.println(counter.value());   // often < 200000
```

Note `start()` versus `run()`: `start()` creates a new thread that executes `run()`; calling `run()` directly executes the body **on the calling thread** and produces no concurrency at all — a classic exam trap.

<a id="b-the-same-counter-with-synchronized"></a>
### (b) The same counter with `synchronized`

```java
class SynchronizedCounter {
    private int c = 0;

    synchronized void increment() { c = c + 1; }
    synchronized int value()     { return c; }
}
```

Both methods must be synchronized — otherwise the reader can see a stale value, because reading without the monitor has no happens-before edge to the writer (slide 25: atomic reads do not establish happens-before).

<a id="c-a-blocking-queue-hand-off-producer-consumer-book-api"></a>
### (c) A blocking-queue hand-off (producer/consumer) `[book API]`

```java
import java.util.concurrent.*;

BlockingQueue<Integer> queue = new ArrayBlockingQueue<>(10);

Thread producer = new Thread(() -> {
    try {
        for (int i = 0; i < 100; i++) queue.put(i);
        queue.put(-1);                       // end-of-stream marker
    } catch (InterruptedException e) {
        Thread.currentThread().interrupt();
    }
});

Thread consumer = new Thread(() -> {
    int sum = 0, n = 0;
    try {
        while (true) {
            int item = queue.take();         // blocks while the queue is empty
            if (item < 0) break;
            sum += item;
            n++;
        }
    } catch (InterruptedException e) {
        Thread.currentThread().interrupt();
    }
    System.out.println("consumed " + n + " items, sum = " + sum);
});

producer.start();
consumer.start();
producer.join();
consumer.join();
```

Verified output: `consumed 100 items, sum = 4950` (the sum of 0…99). `put` blocks when the queue is full, `take` blocks when it is empty — the queue does the synchronisation, so no explicit lock appears in the application code.

**Where the code comes from:** the counter class and the two-thread driver are exactly the lab's `Counter.java` / `SynchronizedCounter.java` / `Exercise1.java` (the lab runs increments and decrements concurrently, expecting **0**; the unsynchronized counter can print a non-zero value). The `BlockingQueue` version is standard Java API, marked `[book]`; the slides do not cover `java.util.concurrent`.

---

<a id="6-recurring-exam-questions"></a>
## 6. Recurring exam questions

<a id="q1-please-explain-the-difference-between-processes-and-threads-ws-2019-20-ex-2a-1-point-ws-2020-21-ex-2a-2-points"></a>
### Q1. "Please explain the difference between processes and threads." — WS 2019/20 Ex 2a (1 point), WS 2020/21 Ex 2a (2 points)

> **Answer.** A process is a program in execution with its **own address space** and a single sequential control flow; processes run independently of each other. A thread is a **control flow inside a process**: several threads of the same process share the address space and memory, but each has its own control flow and its own stack. Consequently a thread switch does not change the address space and is cheaper than a process switch.

For 2 points add the consequence sentence: shared memory makes communication simple, but requires synchronisation.

<a id="q2-which-advantages-and-disadvantages-do-processes-have-over-threads-sic-ws-2019-20-ex-2b-2-points-ws-2021-22-ex-3a-2-points"></a>
### Q2. "Which advantages and disadvantages do processes have over threads?" [sic] — WS 2019/20 Ex 2b (2 points), WS 2021/22 Ex 3a (2 points)

> **Answer.** Advantages: processes are isolated — a crash or a bad memory access cannot corrupt another process, whereas one thread can destroy the shared address space of all threads; communication is explicit (IPC), so there are no accidental data races; a process can be placed on another machine; each process has its own lifecycle and credentials. Disadvantages: creating a process and switching between processes is more expensive than for threads (new address space, kernel involvement), memory consumption is higher, and communication requires IPC instead of a shared variable.

<a id="q3-please-name-and-explain-the-different-states-a-process-thread-can-be-in-during-its-life-cycle-how-do-they-interrelate-diagram-ws-2020-21-ex-2b-8-points-ws-2021-22-ex-3b-6-points"></a>
### Q3. "Please name and explain the different states a process/thread can be in during its life cycle. How do they interrelate (diagram)?" — WS 2020/21 Ex 2b (8 points), WS 2021/22 Ex 3b (6 points)

> **Answer.** Five states: **created** (just created), **ready** (runnable, waiting for a processor), **running** (executing commands), **blocked** (waiting for a resource or event), **terminated** (finished). Transitions: created → ready (admitted); ready → running (dispatched); running → ready (preempted / time slice over); running → blocked (waits for a resource or event); blocked → ready (event occurs — **not** directly to running); running → terminated (exit). Draw the cycle with the five boxes and these six arrows; add that on a single-core processor at most one process runs at any moment.

The 8-point version also expects the observation that **thread states correspond to process states** (slide 12) — say it in one line.

---

<a id="7-traps-and-true-false-drills"></a>
## 7. Traps and true/false drills

| statement | verdict | why |
|---|---|---|
| Threads of one process have their own address space. | **false** | they share the process address space (slide 11) |
| A thread switch is cheaper than a process switch. | **true** | no address-space change (slide 11) |
| `c++` is an atomic operation. | **false** | it is read-modify-write (slide 25) |
| Reads and writes of `int` are atomic, of `long` and `double` are not guaranteed to be. | **true** | slide 25 |
| Atomic reads and writes automatically establish happens-before. | **false** | slide 25: "Happens-before relations are not automatically established" |
| A data race means two conflicting accesses without a happens-before relation. | **true** | slide 24 |
| A correctly synchronized program can still have data races in some execution. | **false** | by definition, no sequential execution has a data conflict (slide 24) |
| In a deadlock the threads are blocked. | **true** | slide 27 |
| In a livelock the threads are blocked. | **false** | they run and react to each other, but make no progress |
| Starvation means a thread never gets the resource it needs. | **true** | e.g. another thread holds it permanently |
| A blocked process is waiting for the CPU. | **false** | it waits for a resource/event; **ready** means waiting for the CPU |
| User-level threads: one blocking thread blocks the whole process. | **true** | slide 14 |
| Calling `run()` instead of `start()` creates a new thread. | **false** | it executes on the calling thread — no concurrency |
| `synchronized` guarantees fairness (no starvation). | **false** | it guarantees mutual exclusion, not a scheduling order `[book]` |

---

<a id="8-one-page-recall-sheet"></a>
## 8. One-page recall sheet

- **Process** = program in execution; own address space; strictly sequential; independent (slide 3).
- **States:** created · ready · running · blocked · terminated. Transitions: admitted, dispatch, preempt, wait, event, exit (slides 5–6).
- **Blocked → ready → running**, never blocked → running.
- **PCB** represents a process (slide 7).
- **Schedulers:** long-term (admission), mid-term (swap), short-term (CPU) (slide 8).
- **Thread** = control flow in a process; shares address space/memory, own stack and control flow (slide 11).
- **Thread advantages:** faster, cheaper creation, cheaper switch, shared resources; **drawbacks:** difficult decomposition, coordination, new concepts (slide 13).
- **User-level threads:** fast, but one blocking thread blocks the process; **kernel-level:** as expensive as processes (slide 14).
- **Server architectures:** per request, per connection, per object, worker pool (slides 15–16).
- **Happens-before:** only synchronisation and `start`/`join` create it; otherwise assume nothing (slides 21–22).
- **Data conflict** = conflicting accesses without happens-before (slide 24); `synchronized` = at most one thread in the method + happens-before edge (slide 23).
- **Liveness:** deadlock = waiting for each other; livelock = running but no progress; starvation = never scheduled (slides 26–27).
- **Exam shape:** 1–2 points for the difference, 2 points for process advantages, 6–8 points for states + diagram.

---

<a id="9-sources"></a>
## 9. Sources

- Read in full: `DS_02_Threads_Processes.pdf` (27 slides), `Ch1.md` (sections on processes, threads, concurrency — content only), `Exercise_01.pdf`, the lab sources `ex1/Counter.java`, `ex1/SynchronizedCounter.java`, `ex1/Exercise1.java`, `ex2/HttpServer.java`.
- All three papers for the "Processes and Threads" tasks: WS 2019/20 Ex 2 (3 pts), WS 2020/21 Ex 2 (10 pts), WS 2021/22 Ex 3 (8 pts).
- `[book]` content, marked in place: thread-private stack/registers, PCB fields, critical section and monitor terminology, the fairness limitation of `synchronized`, `java.util.concurrent`.
- Code executed: OpenJDK 26 on this machine — the deterministic lost-update demo (1 vs 2), the 100 000-increment comparison (106 928 vs 200 000, one run), and the blocking-queue hand-off (100 items, sum 4950). The lab project itself was read, not executed.
- **There are no official solutions for this course — all answers are model answers derived from the slides.**
- Slide numbering: the PDF repeats page 9 as page 10, so from slide 10 onwards PDF page = slide number + 1.

---

**Related:** [DS Final Exam – Study Guide](exam-prep.md) · [01. Introduction, Transparency and Middleware](01-introduction-transparency-and-middleware.md) · [03. Communication, RPC and Serialization](03-communication-rpc-and-serialization.md)
