> **Scope:** an index and analysis of the three DS papers only — master table, topic frequency, question bank with model answers, recurring templates, audit, three mocks, a 7-day plan, a formula sheet.
>
> **Sources:** `Distributed-Systems-Exam-WS201920.pdf`, `Distributed-Systems-Exam-WS202021.pdf`, `Distributed-Systems-Exam-WS202122.pdf` (all in `Distributed Systems/WS25/Final Exams/`), the ten exercise sheets, and the chapter notes [01](01-introduction-transparency-and-middleware.md)–[08](08-replication-and-consistency.md).
>
> **Hard fact:** this course has **no solution booklets, no German versions and no answer keys**. Every answer below is a **model answer derived from the slides**, cross-checked against the chapter notes — never a "marked solution".

---

<a id="0-how-to-read-this-note"></a>
## 0. How to read this note

- **Master table** → which paper, how many points, which chapters.
- **Frequency table** → what to study first; every count is `x/3`, never "often".
- **Question bank** → one bold question line with a block ID (`^qNNNN`), followed by the answer as a quote. Merged duplicates list every paper.
- **Templates** → the ten shapes the questions take, with a recipe.
- **Mocks** → three 60-minute papers assembled only from real tasks; A and B are the original papers, C is a recombination that sums to 42.

---

<a id="1-master-table"></a>
## 1. Master table

| file | semester | duration | points | pass | tasks | topics per task (chapter) | official solutions |
|---|---|---|---:|---:|---:|---|---|
| `Distributed-Systems-Exam-WS201920.pdf` | WS 2019/20 | 60 min | 44 | 22 | 7 | 01 (2) · 02 (3) · 03 (13) · 04 (2) · 06 (6) · 07 (4) · 05 (14) | **no** |
| `Distributed-Systems-Exam-WS202021.pdf` | WS 2020/21 | 60 min | 42 | 21 | 6 | 01 (2) · 02 (10) · 03 (12) · 06 (6) · 07 (6) · 05 (6) | **no** |
| `Distributed-Systems-Exam-WS202122.pdf` | WS 2021/22 | 60 min | 42 | 21 | 7 | 01 (14) · 02 (8) · 03 (4+10) · 05 (6) | **no** |

All three: English questions, answers may be written in English or German, no aids, written answers on the sheets. Verified: 2+3+13+2+6+4+14 = **44**; 2+10+12+6+6+6 = **42**; 14+8+14+6 = **42**.

---

<a id="2-topic-frequency-recomputed-from-the-question-bank"></a>
## 2. Topic frequency (recomputed from the question bank)

| chapter | papers | 2019/20 | 2020/21 | 2021/22 | must-know |
|---|---|---:|---:|---:|---|
| 03 Communication, RPC, serialization | **3/3** | 13 | 12 | 14 | **critical** — largest block (39 of 128 points) |
| 05 Erlang | **3/3** | 14 | 6 | 6 | **critical** — MCQ is free points |
| 02 Threads and processes | **3/3** | 3 | 10 | 8 | **high** — 1–8 points, recitable |
| 01 Introduction, transparency, middleware, SOA | **3/3** | 2 | 2 | 14 | **high** — transparency every year |
| 06 Synchronisation / clocks | 2/3 | 6 | 6 | 0 | medium — Berkeley only |
| 07 Coordination / elections | 2/3 | 4 | 6 | 0 | medium — bully only |
| 04 Naming | 1/3 | 2 | 0 | 0 | low weight, cheap |
| 08 Replication and consistency | **0/3** | 0 | 0 | 0 | lecture topic, never examined |

**Totals:** 44 + 42 + 42 = 128 points over three papers. Chapters 01 + 02 + 03 + 05 = **104 of 128** points; chapters 06 and 07 contribute 4 tasks in two papers; chapter 04 appears once.

**Read this table as a strategy:** communication (39) and Erlang (26) alone are 65 points — more than half of everything ever asked.

---

<a id="3-question-bank"></a>
## 3. Question bank

<a id="3-1-chapter-01-introduction-transparency-middleware-soa"></a>
### 3.1 Chapter 01 — Introduction, transparency, middleware, SOA

<a id="q0101"></a>
**01.1 — "In the context of distributed systems, what does the term distribution transparency mean?"** *— WS 2019/20 Ex 1a (1 pt)*

> **Answer.** Distribution transparency hides the complexity of distribution so that the distributed system behaves like a single computer: the user and the application do not see where a resource is, how it is accessed, whether it is replicated, or whether it moved. It makes use, administration and maintenance easier.

<a id="q0102"></a>
**01.2 — "Please explain also the term fault transparency."** *— WS 2019/20 Ex 1b (1 pt)*

> **Answer.** Fault transparency hides that a resource has a temporary error and recovers from it: the middleware retries, redirects to a replica or masks the failure, so the application sees a successful operation instead of the fault.

<a id="q0103"></a>
**01.3 — "… what does the term access transparency mean?"** *— WS 2020/21 Ex 1a (1 pt)*

> **Answer.** Access transparency hides **how** a resource is represented and accessed: local and remote resources are used through the same interface and the same operations, so the application does not encode the access mechanism.

<a id="q0104"></a>
**01.4 — "… replication transparency."** *— WS 2020/21 Ex 1b (1 pt); WS 2021/22 Ex 2b (1 pt)*

> **Answer.** Replication transparency hides that a resource has been duplicated: the client sees and uses one logical resource although several replicas exist, and does not learn which replica answered.

<a id="q0105"></a>
**01.5 — "… what does the term relocation transparency mean?"** *— WS 2021/22 Ex 2a (1 pt)*

> **Answer.** Relocation transparency hides that a resource can move **while it is in use**: an open session survives the migration, and the client keeps using the same reference. (Migration = moving between uses; relocation = moving during use.)

<a id="q0106"></a>
**01.6 — "Please explain the term Middleware in the context of distributed systems."** *— WS 2021/22 Ex 1a (2 pts)*

> **Answer.** Middleware is the distribution platform between the distributed application and the network operating systems. It solves the general problems of distribution once — communication, marshalling, location, access — and offers them to applications, with the aim of the best possible transparency.

<a id="q0107"></a>
**01.7 — "… name at least two different approaches that realize a Middleware."** *— WS 2021/22 Ex 1b (2 pts)*

> **Answer.** Two of: distributed file systems (NFS, SMB) · distributed documents (WWW, URLs) · remote procedure calls · message-based systems · distributed objects (CORBA, SOAP, EJB).

<a id="q0108"></a>
**01.8 — "Please explain what a SOA Basic Service is? What different kinds of Basic Services exist?"** *— WS 2021/22 Ex 6a (4 pts)*

> **Answer.** A basic service is the atomic, stateless service of an SOA: it encapsulates exactly one business entity or one business rule, is called synchronously, and accesses one backend. Kinds: **data-centric** (CRUD on one entity in one backend) and **logic-centric** (a calculation or business rule). *Exam-only topic — not in the current slides; from general SOA literature.*

<a id="q0109"></a>
**01.9 — "A service oriented architecture that just has Basic Services is called Fundamental SOA. How does its architecture look like?"** *— WS 2021/22 Ex 6b (4 pts)*

> **Answer.** Three layers: application frontends on top, the layer of basic services in the middle, the backend systems below. Each basic service encapsulates one backend and one entity/rule; the frontend calls the basic services directly, so there is **no orchestration or composition layer**. Draw the three boxes and label them. *Exam-only topic.*

<a id="3-2-chapter-02-threads-and-processes"></a>
### 3.2 Chapter 02 — Threads and processes

<a id="q0201"></a>
**02.1 — "Please explain the difference between processes and threads."** *— WS 2019/20 Ex 2a (1 pt); WS 2020/21 Ex 2a (2 pts)*

> **Answer.** A process is a program in execution with its **own address space** and one sequential control flow; processes run independently. A thread is a **control flow inside a process**: threads of one process share its address space and memory but have their own stack and control flow. A thread switch does not change the address space and is therefore cheaper than a process switch.

<a id="q0202"></a>
**02.2 — "Which advantages and disadvantages do processes have over threads?"** *— WS 2019/20 Ex 2b (2 pts); WS 2021/22 Ex 3a (2 pts)*

> **Answer.** **Advantages:** fault isolation (a crash cannot corrupt another process's memory), no accidental shared-state races, explicit IPC, independent placement on another machine, own lifecycle. **Disadvantages:** expensive creation and context switch, more memory, communication requires IPC instead of a shared variable.

<a id="q0203"></a>
**02.3 — "Please explain the different states a process can be in during its life cycle. How do they interrelate (diagram)?"** *— WS 2020/21 Ex 2b (8 pts); WS 2021/22 Ex 3b (6 pts)*

> **Answer.** Five states: **created** (just created), **ready** (runnable, waiting for a processor), **running** (executing), **blocked** (waiting for a resource or event), **terminated** (finished). Transitions: created → ready (admitted); ready → running (dispatched); running → ready (preempted); running → blocked (waits); blocked → **ready** (event occurs — never directly to running); running → terminated. On a single-core processor at most one process runs at a time; thread states correspond to process states.

<a id="3-3-chapter-03-communication-rpc-serialization"></a>
### 3.3 Chapter 03 — Communication, RPC, serialization

<a id="q0301"></a>
**03.1 — "Please name and explain the four different kinds of error semantics that can be distinguished with remote procedure calls."** *— WS 2019/20 Ex 3a (4 pts)*

> **Answer.** **Maybe:** sent once, not repeated — no guarantee whether it executed; fine for retrieval. **At least once:** retry until a reply — executed at least once, possibly several times (no duplicate detection); needs idempotent operations. **At most once:** server detects duplicates (sequence numbers, log) and only retransmits the stored reply — usable for non-idempotent operations, but no result if the server crashes. **Exactly once:** possible only with a non-crashing server and a persistent log/transactions — otherwise "wishful thinking".

<a id="q0302"></a>
**03.2 — "One of the communication protocols … is Protocol Buffers" (4 sub-questions: tasks · data structures · usage + drawing · evolution)** *— WS 2019/20 Ex 3b (9 pts)*

> **Answer.** (1) **Tasks:** serialisation/deserialisation of structured messages — define the schema in a `.proto` IDL, generate encoder/decoder, produce a compact binary format that is language- and platform-independent. It does not transport, address, or implement call semantics.
> (2) **Data structures:** scalars (`double`, `float`, `int32/64`, `uint32/64`, `sint32/64`, `fixed32/64`, `sfixed32/64`, `bool`, `string`, `bytes`), enums, nested messages, `repeated` fields, optional fields with defaults, packages.
> (3) **Usage:** write the `.proto`; run `protoc --java_out=…` to generate classes (builder, getters, `writeTo`, `parseFrom`); your code builds/serialises and parses. You program the application logic and the transport, not the encoding. Drawing: `.proto` → `protoc` → generated classes → your client/server code.
> (4) **Evolution:** **field numbers** are the identity — never reuse or renumber; adding optional fields is compatible in both directions; unknown fields are preserved and transmitted; wire-compatible between proto2 and proto3; do not change a field's type incompatibly.

<a id="q0303"></a>
**03.3 — "Please draw a sequence diagram showing a successful RPC under at least once semantics."** *— WS 2020/21 Ex 3a (2 pts)*

> **Answer.** Client sends `request(n)`; server executes; server returns `reply(n)`; client continues. In the *successful* case no timeout occurs, so exactly one request and one reply appear — the retransmission path is only taken on timeout.

<a id="q0304"></a>
**03.4 — "What happens if the request or the response message gets lost? (at least once semantics)"** *— WS 2020/21 Ex 3b (2 pts)*

> **Answer.** Lost **request:** client times out, retransmits; the server never saw the first, executes once — correct. Lost **reply:** the server already executed; the client retransmits; the server executes **again** → duplicate execution. At-least-once therefore needs idempotent operations or duplicate suppression at the application level.

<a id="q0305"></a>
**03.5 — "Please describe how XML/RPC encodes a remote procedure call, especially the procedure to be called and the parameters."** *— WS 2020/21 Ex 3c (2 pts)*

> **Answer.** A single `<methodCall>` document sent as HTTP POST with `Content-Type: text/xml`. `<methodName>` holds the procedure name; each parameter is `<param><value>` inside `<params>`, and the tag inside `<value>` gives the type (`<i4>`, `<string>`, `<double>`, …); without a type tag the value is a string.

<a id="q0306"></a>
**03.6 — "What data types does XML/RPC support?"** *— WS 2020/21 Ex 3d (2 pts); WS 2021/22 Ex 5b (2 pts)*

> **Answer.** `i4`/`int` (4-byte signed), `boolean` (0/1), `string`, `double`, `dateTime.iso8601`, `base64`, plus `array` (a `<data>` of unnamed values) and `struct` (named members). **No null type.**

<a id="q0307"></a>
**03.7 — "Please characterise XML/RPC's advantages and its drawbacks."** *— WS 2020/21 Ex 3e (2 pts)*

> **Answer.** **Advantages:** very simple (6-page spec), human-readable, cross-platform, easy to implement and test, runs over HTTP (proxies/firewalls). **Drawbacks:** verbose XML, slower to parse than binary, limited types (no null, no references), only request/response (no notifications or batches).

<a id="q0308"></a>
**03.8 — "What kind of error semantics does XML-RPC provide?"** *— WS 2020/21 Ex 3f (2 pts)*

> **Answer.** **Maybe semantics.** The protocol specifies no retransmission and no duplicate detection: one HTTP POST, then either a response or an error; whether the procedure executed when the reply is lost is unknown, and any retry is the application's decision. *(Derived — the slides do not state it.)*

<a id="q0309"></a>
**03.9 — "Please characterize the structure of XML-RPC request and of XML-RPC response messages."** *— WS 2021/22 Ex 5a (4 pts)*

> **Answer.** Request: `<methodCall>` with `<methodName>` and optional `<params>`, each `<param>` containing a `<value>` whose inner tag gives the type. Response: `<methodResponse>` containing **either** `<params><param><value>` (success, exactly one value) **or** `<fault><value><struct>` with `faultCode` and `faultString` — never both. Transport: HTTP POST, `text/xml`; the response is normally `200 OK` even for a fault.

<a id="q0310"></a>
**03.10 — "Can XML-RPC communicate arbitrary binary data? If yes how?"** *— WS 2021/22 Ex 5c (2 pts)*

> **Answer.** Yes — base64-encoded inside `<base64>`. Example: `you can't read this!` → `eW91IGNhbid0IHJlYWQgdGhpcyE=`. Cost: about 33 % more bytes and encode/decode on both sides.

<a id="q0311"></a>
**03.11 — "What is the difference between XML-RPC and JSON-RPC?"** *— WS 2021/22 Ex 5d (2 pts)*

> **Answer.** Encoding XML vs JSON. XML-RPC is tied to HTTP POST; JSON-RPC 2.0 is transport-agnostic. XML-RPC has explicit type tags and no null; JSON-RPC uses JSON types including null. JSON-RPC has `jsonrpc/method/params/id`, a `result` XOR `error` object, named or positional parameters, notifications (no `id`) and batches — XML-RPC has none of these. JSON is more compact and parses faster.

<a id="q0312"></a>
**03.12 — "Please describe the communication behavior of client and server … for the Publish and Subscribe communication pattern."** *— WS 2021/22 Ex 4a (4 pts)*

> **Answer.** The subscriber registers once with `subscribe` (topic or filter) and is acknowledged. The publisher sends events to the broker (or directly), without waiting for processing. The broker matches each event against the subscriptions and delivers `notify` to all matching subscribers, which may acknowledge. The pattern decouples publisher and subscriber **in space** (no identities) and **in time** (the broker buffers), and is asynchronous/one-to-many.

<a id="3-4-chapter-04-naming"></a>
### 3.4 Chapter 04 — Naming

<a id="q0401"></a>
**04.1 — "Please explain the purpose of a naming service and how it works."** *— WS 2019/20 Ex 4a (2 pts)*

> **Answer.** **Purpose:** map logical names to resource addresses (objects, files, services, computers), so a client uses a stable name instead of a changeable address — decoupling client and server (location transparency). **Stored:** bindings name → value (DNS: name → IP/type/TTL; CORBA: name → IOR; RMI: name → stub). **Resolution:** the client asks the service (`lookup(name)`), gets the current binding and contacts the resource directly; a resolver may query a hierarchy and cache. **Maintenance:** servers register at start (`bind`, `rebind` overwrites); DNS entries expire after their TTL.

<a id="3-5-chapter-05-erlang"></a>
### 3.5 Chapter 05 — Erlang

<a id="q0501"></a>
**05.1 — "Please characterize the method how messages are exchanged between Erlang processes."** *— WS 2019/20 Ex 7a (4 pts)*

> **Answer.** Sending is **asynchronous**: `Pid ! Msg` copies the message into the receiver's **mailbox** and returns immediately — "send and pray", no delivery guarantee, no shared memory. The receiver is identified by its **pid**, which the sender must know. Receiving is **selective**: `receive` scans the mailbox in arrival order and runs the first clause whose **pattern** matches; non-matching messages stay queued. A receive can have a timeout (`after`); an empty mailbox blocks. Replies are correlated by the sender's pid or a `make_ref()` tag.

<a id="q0502"></a>
**05.2 — "Please describe the typical program structure used to define a server in Erlang" (four sub-questions)** *— WS 2019/20 Ex 7b (5 pts)*

> **Answer.** (1) **Structure:** a module with `start/N` and `loop/N`; the loop is one `receive` with one clause per message type, each clause ending in `loop(NewState)` (tail recursion) or `ok` for stop. (2) **Reactions:** pattern matching in `receive`, guards where needed; unmatched messages stay in the mailbox. (3) **State changes:** the state is a parameter of the loop — changing it means calling `loop(NewState)`; no mutable variables. (4) **Initialisation:** `start/N` calls `spawn(?MODULE, loop, [InitialState])`, optionally `register(Name, Pid)`.

<a id="q0503"></a>
**05.3 — "Erlang … supports numerous data types. Please name at least three of them."** *— WS 2019/20 Ex 7c (3 pts)*

> **Answer.** Atoms (`ok`, `stop`), integers and floats, tuples (`{ok, 42}`), lists (`[1,2,3]`), strings (lists of character codes: `"hello"` = `[104,101,108,108,111]`), binaries (`<<1,2,3>>`), pids, funs, records (tagged tuples), maps.

<a id="q0504"></a>
**05.4 — "Please describe how fault tolerant programs can be produced by supervising processes."** *— WS 2019/20 Ex 7d (2 pts)*

> **Answer.** Link the worker to a supervisor (`spawn_link`/`link`). When it dies, an exit signal reaches the supervisor; with `process_flag(trap_exit, true)` it arrives as `{'EXIT', Pid, Why}` instead of killing the supervisor. The supervisor restarts the worker with its initial state (`on_exit`, `keep_alive`). Errors are isolated and the system recovers without shared-state corruption — "let it crash".

<a id="q0505"></a>
**05.5 — "How can the Erlang programming language be characterized?"** *— WS 2020/21 Ex 6a (1 pt); WS 2021/22 Ex 7a (1 pt)*

> **Answer.** As a **functional, dynamically typed** language. (Not imperative, not a query language, not statically typed.)

<a id="q0506"></a>
**05.6 — "How is an Erlang process identified?" / "What is an Erlang PID?"** *— WS 2020/21 Ex 6b (1 pt); WS 2021/22 Ex 7c (1 pt)*

> **Answer.** By a **process identifier (PID)** — the value returned by `spawn`, used as the address for `!`.

<a id="q0507"></a>
**05.7 — "Erlang processes send messages …"** *— WS 2020/21 Ex 6c (1 pt); WS 2021/22 Ex 7d (1 pt)*

> **Answer.** "… asynchronously with **send and pray** semantics." (Not synchronous, not shared memory.)

<a id="q0508"></a>
**05.8 — "Erlang processes receive messages …"** *— WS 2020/21 Ex 6d (1 pt); WS 2021/22 Ex 7e (1 pt)*

> **Answer.** "… through their **mailbox using pattern matching**." (Not a rendezvous, not topic channels, not shared memory.)

<a id="q0509"></a>
**05.9 — Supervision multiple choice** *— WS 2020/21 Ex 6e (1 pt); WS 2021/22 Ex 7f (1 pt)*

> **Answer.** Supervision is established **by linking the process with `link` or `spawn_link`** (2020/21 e), and system processes exercise it by **receiving messages when a linked process dies** (2021/22 f) — the `{'EXIT', Pid, Why}` message. (Not heartbeats, not polling children.)

<a id="q0510"></a>
**05.10 — "What is the Erlang data type atom?"** *— WS 2020/21 Ex 6f (1 pt)*

> **Answer.** The set of **symbolic values** typically used to identify message types (e.g. `ok`, `stop`, `'EXIT'`). (Not atomic transactions, not a nuclear-control type, not the ATOM editor.)

<a id="q0511"></a>
**05.11 — "Erlang function definitions …"** *— WS 2021/22 Ex 7b (1 pt)*

> **Answer.** "… **may have several function headers with patterns**." (No `while` loops; not necessarily recursive — e.g. `double(X) -> 2*X`; they *can* have side effects such as `!` and `io:format`.)

<a id="3-6-chapter-06-synchronisation-and-clocks"></a>
### 3.6 Chapter 06 — Synchronisation and clocks

<a id="q0601"></a>
**06.1 — "Please explain the idea of the Berkeley algorithm for clock synchronization (incl. drawing)."** *— WS 2019/20 Ex 5a (4 pts); WS 2020/21 Ex 4a (4 pts)*

> **Answer.** A time **daemon** polls all machines for their local time, computes a **mean** (optionally discarding the largest and smallest values), and sends each machine its **individual correction**; each machine adjusts its clock. No UTC receiver is needed — the result is an internal consensus. Drawing: daemon on top, machines below, arrows *poll* down, *local time* up, *correction +5 / +15 / −20* down, all clocks equal afterwards.

<a id="q0602"></a>
**06.2 — "What time values are exactly exchanged in the messages? Why?"** *— WS 2019/20 Ex 5b (2 pts); WS 2020/21 Ex 4b (2 pts)*

> **Answer.** The daemon sends a poll; each machine returns **its local clock reading** (equivalently its deviation from the daemon's time). The individual values are needed because the daemon computes an **average** and derives a **different correction per machine** (`mean − local time`). A single broadcast "correct time" would be Cristian's algorithm, not Berkeley.

<a id="3-7-chapter-07-coordination-and-elections"></a>
### 3.7 Chapter 07 — Coordination and elections

<a id="q0701"></a>
**07.1 — "Please explain the bully algorithm for coordinator election … How do the different nodes behave? Please illustrate with drawings."** *— WS 2019/20 Ex 6a (4 pts); WS 2020/21 Ex 5a (4 pts)*

> **Answer.** A process P that detects the coordinator's failure sends **ELECTION** to all processes with a **higher** id. Every such process replies **OK** and, if not already in an election, starts its own (ELECTION to the processes above it). If P receives no OK, it declares itself coordinator and sends **COORDINATOR** to all. Lower processes always defer, so the **highest active** process wins; crashed processes never answer; a restarted node starts a new election. Drawing: sequence of ELECTION/OK arrows from P upwards, ending in a COORDINATOR broadcast.

<a id="q0702"></a>
**07.2 — "… what happens in the bully algorithm, if two nodes initiate an election at the same time? What is the eventual outcome?"** *— WS 2020/21 Ex 5b (2 pts)*

> **Answer.** Both send ELECTION to all higher processes. Every recipient replies OK and joins the election, so the lower initiator drops out on the first OK, and the higher one drops out too if a still higher live process answers. Only the **highest active process** ends up with no OK and wins. **Outcome: exactly one coordinator, the highest active process** — no deadlock, no split brain.

<a id="3-8-chapter-08-replication-and-consistency"></a>
### 3.8 Chapter 08 — Replication and consistency

**No entries.** WS 2019/20, WS 2020/21 and WS 2021/22 contain no replication or consistency task; the only matches in the PDFs are "replication transparency" (chapter 01) and "eventual outcome" (chapter 07). Chapter 08 stays a study chapter, not an exam chapter.

---

<a id="4-recurring-patterns-and-their-recipes"></a>
## 4. Recurring patterns and their recipes

| # | template | frequency | papers | what changes | recipe |
|---|---|---|---|---|---|
| 1 | explain one transparency type | **5 questions, 3/3 papers** | 19/20 (distribution, fault), 20/21 (access, replication), 21/22 (relocation, replication) | only the type | "hides X" in one sentence + one concrete example; add what it makes easier |
| 2 | process vs thread, advantages, states | **3 questions, 3/3 papers** | 19/20, 20/21, 21/22 | 1–10 pts, sometimes only advantages | address space + cost + isolation; invert for "processes over threads" |
| 3 | four error semantics | **1 question, 1/3** | 19/20 (4 pts) | — | name, define, state duplicate handling and crash behaviour; 4 sentences |
| 4 | lost request/reply + sequence diagram | **2 questions, 1/3** | 20/21 (4 pts) | — | draw two vertical lines; duplicate only on lost reply |
| 5 | XML-RPC: structure / types / binary / JSON-RPC | **7 questions, 2/3 papers** | 20/21, 21/22 | point split (8–10) | `<methodCall>`/`<methodResponse>`, 6 scalars, base64, result XOR error |
| 6 | Protocol Buffers: tasks, types, usage, evolution | **1 question, 1/3** | 19/20 (9 pts) | — | `.proto` → `protoc` → classes → your code; field numbers never change |
| 7 | Berkeley algorithm + exchanged values | **2 questions, 2/3 papers** | 19/20, 20/21 (6 pts each) | nothing — identical | daemon polls, mean, per-machine correction; values = local times, why = average |
| 8 | bully algorithm + simultaneous election | **2 questions, 2/3 papers** | 19/20 (4), 20/21 (4+2) | 2020/21 adds concurrency | ELECTION up, OK back, no OK → win, COORDINATOR to all; concurrency ends with the highest active |
| 9 | Erlang server structure + supervision | **2 essay + 7 MCQ entries (12 statements), 3/3 papers** | all three | essay 14 pts vs MCQ 6 pts | `start/N` → `spawn(loop, [Init])`; `receive` clauses; state as argument; links + trap_exit |
| 10 | SOA basic services + fundamental SOA | **2 questions, 1/3** | 21/22 (4+4) | — | atomic stateless service, data- vs logic-centric; frontends + basic services + backends |

---

<a id="5-solution-quality-audit"></a>
## 5. Solution-quality audit

Every answer above is a **model answer**, not a key. Where it comes from:

| chapter | answers | source note | relies on book/general |
|---|---|---|---|
| 01 | 01.1–01.9 | [01. Introduction, Transparency and Middleware](01-introduction-transparency-and-middleware.md) | **01.8 and 01.9** (SOA) are exam-only/general — no such slides exist |
| 02 | 02.1–02.3 | [02. Threads, Processes and Concurrency](02-threads-processes-and-concurrency.md) | none (thread-private stack detail is standard) |
| 03 | 03.1–03.12 | [03. Communication, RPC and Serialization](03-communication-rpc-and-serialization.md) | 03.8 (XML-RPC error semantics) is derived; 03.11 uses the JSON-RPC spec |
| 04 | 04.1 | [04. Naming and Naming Services](04-naming-and-naming-services.md) | resolution/closure details are book; the exam answer stays on the deck's level |
| 05 | 05.1–05.11 | [05. Erlang](05-erlang.md) | none (code was executed) |
| 06 | 06.1–06.2 | [06. Synchronisation and Clocks](06-synchronisation-and-clocks.md) | none (Berkeley numbers recomputed) |
| 07 | 07.1–07.2 | [07. Coordination and Elections](07-coordination-and-elections.md) | none (traces verified against the rules) |
| 08 | — | [08. Replication and Consistency](08-replication-and-consistency.md) | whole chapter is unexamined |

**The three weakest points**, in order: SOA (01.8/01.9 — invented slide coverage), XML-RPC error semantics (03.8 — derived), and any naming detail beyond "name → address" (04.1). Everything else is traceable to a slide or to executed code.

---

<a id="6-mock-exams"></a>
## 6. Mock exams

All tasks are reused **verbatim** from the papers; no invented questions or points.

<a id="mock-a-44-points-60-minutes-the-ws-2019-20-paper"></a>
### Mock A — 44 points, 60 minutes (the WS 2019/20 paper)

| task | source | points |
|---|---|---:|
| transparency: distribution + fault | WS 2019/20 Ex 1 | 2 |
| processes vs threads | WS 2019/20 Ex 2 | 3 |
| error semantics + Protocol Buffers | WS 2019/20 Ex 3 | 13 |
| naming service | WS 2019/20 Ex 4 | 2 |
| Berkeley | WS 2019/20 Ex 5 | 6 |
| bully | WS 2019/20 Ex 6 | 4 |
| Erlang essay | WS 2019/20 Ex 7 | 14 |
| **total** | | **44** |

Marking guide: full points per sub-question as printed; partial credit for a correct definition without example, and for a correct diagram without labels.

<a id="mock-b-42-points-60-minutes-the-ws-2020-21-paper"></a>
### Mock B — 42 points, 60 minutes (the WS 2020/21 paper)

| task | source | points |
|---|---|---:|
| access + replication transparency | WS 2020/21 Ex 1 | 2 |
| threads + states | WS 2020/21 Ex 2 | 10 |
| RPC sequence/loss + XML-RPC | WS 2020/21 Ex 3 | 12 |
| Berkeley | WS 2020/21 Ex 4 | 6 |
| bully + simultaneous | WS 2020/21 Ex 5 | 6 |
| Erlang MCQ | WS 2020/21 Ex 6 | 6 |
| **total** | | **42** |

<a id="mock-c-42-points-60-minutes-recombination-the-ws-2021-22-structure-with-one-2019-20-task"></a>
### Mock C — 42 points, 60 minutes (recombination; the WS 2021/22 structure with one 2019/20 task)

| task | source | points |
|---|---|---:|
| relocation + replication transparency | WS 2021/22 Ex 2 | 2 |
| threads: advantages + states | WS 2020/21 Ex 2 | 10 |
| pub/sub behaviour | WS 2021/22 Ex 4 | 4 |
| XML-RPC structure/types/binary/JSON-RPC | WS 2021/22 Ex 5 | 10 |
| SOA basic services + fundamental SOA | WS 2021/22 Ex 6 | 8 |
| naming service | WS 2019/20 Ex 4 | 2 |
| Erlang MCQ | WS 2021/22 Ex 7 | 6 |
| **total** | | **42** |

Mock C is deliberately the "SOA + JSON-RPC + naming" paper: it tests the three weakest points of the audit.

---

<a id="7-seven-day-plan"></a>
## 7. Seven-day plan

| day | chapters | tasks to write from memory |
|---|---|---|
| 1 | 03 (error semantics, RPC) | `^q0301`, `^q0303`, `^q0304` |
| 2 | 03 (XML-RPC) | `^q0305`–`^q0311` |
| 3 | 03 (PB) + 05 (server pattern) | `^q0302`, `^q0501`–`^q0504` |
| 4 | 05 (MCQ) + 02 | `^q0505`–`^q0511`, `^q0201`–`^q0203` |
| 5 | 01 (transparency, middleware, SOA) | `^q0101`–`^q0109` |
| 6 | 06 + 07 + 04 | `^q0601`, `^q0602`, `^q0701`, `^q0702`, `^q0401` |
| 7 | all | Mock A under time (60 min), then only the wrong tasks |

If only three days are left: day 1 = `^q0301` + `^q0305`–`^q0311` + `^q0302`; day 2 = `^q0501`–`^q0511`; day 3 = `^q0101`–`^q0109` + `^q0201`–`^q0203`, then Mock C.

---

<a id="8-formula-and-definition-sheet"></a>
## 8. Formula and definition sheet

**Transparency (01):** access · location · migration · relocation · replication · concurrency · fault — each "hides …".

**Middleware approaches (01):** DFS · distributed documents · RPC · message-based · distributed objects.

**Error semantics (03):** maybe · at least once · at most once · exactly once. At-most-once needs duplicate detection; only exactly-once needs a persistent log.

**RPC chain (03):** stub → marshal → transport → skeleton → unmarshal → server method → reply.

**XML-RPC (03):**

```
request:  <methodCall><methodName>m</methodName><params><param>
          <value><i4>1</i4></value></param></params></methodCall>
response: <methodResponse><params><param><value><string>v</string>
          </value></param></params></methodResponse>
error:    <methodResponse><fault><value><struct>
          <member><name>faultCode</name><value><int>4</int></value></member>
          <member><name>faultString</name><value><string>…</string></value></member>
          </struct></value></fault></methodResponse>
```

**Protocol Buffers (03):** `tag = (field << 3) | wire type`; varint; zigzag for `sint*`; strings length-delimited; field numbers never reused; unknown fields preserved.

**Process states (02):** created → ready → running → blocked → terminated; blocked → ready, never blocked → running.

**Erlang server pattern (05):**

```erlang
start() -> spawn(?MODULE, loop, [Init]).
loop(S) -> receive Msg -> loop(NewS); stop -> ok end.
```

**Supervision (05):** `link`/`spawn_link` → exit signal → `trap_exit` → `{'EXIT', Pid, Why}` → restart.

**Cristian (06):** `Tsync = C_UTC + ((T2−T1)+(T4−T3))/2`; error ±RTT/2; never set clocks back.

**Berkeley (06):** mean of reported times (± outlier rejection) → per-machine correction = mean − local.

**Bully (07):** ELECTION to higher → OK back → no OK ⇒ win + COORDINATOR; highest active wins.

**Mutual exclusion (07):** central 3 messages · distributed 2(n−1) · token ring 1…∞; `N_R + N_W > N`, `N_W > N/2` `[book]`.

**Consistency ladder (08, unexamined):** strict ⊃ linearizable ⊃ sequential ⊃ causal ⊃ eventual.

---

<a id="9-sources-and-what-could-not-be-verified"></a>
## 9. Sources and what could not be verified

- Read in full: the three exam PDFs (points, task headings and sub-questions extracted with `pdftotext -layout`), all ten exercise sheets, and chapter notes 01–08.
- **Verified:** every point value in the master table and the mocks (sums recomputed); every task's chapter mapping; the 0/3 result for chapter 08 (`grep` for `replica|consisten|quorum|eventual`); every block ID is unique and every question has an answer.
- **Could not verify:** whether the 2026 paper keeps this structure — the three available papers are 2019–2022, and WS 2025/26 / SS 2026 AI papers suggest the DS course may have changed. Treat the frequency table as evidence from three papers, not a forecast.
- **No exam key exists** for any of the three papers; the answers in §3 are derived from the slides and cross-checked against the chapter notes. The weakest derived answers are listed in §5.
- **Related chapter notes:** [01. Introduction, Transparency and Middleware](01-introduction-transparency-and-middleware.md) · [02. Threads, Processes and Concurrency](02-threads-processes-and-concurrency.md) · [03. Communication, RPC and Serialization](03-communication-rpc-and-serialization.md) · [04. Naming and Naming Services](04-naming-and-naming-services.md) · [05. Erlang](05-erlang.md) · [06. Synchronisation and Clocks](06-synchronisation-and-clocks.md) · [07. Coordination and Elections](07-coordination-and-elections.md) · [08. Replication and Consistency](08-replication-and-consistency.md)

---

**Related:** [DS Final Exam – Study Guide](exam-prep.md) · [08. Replication and Consistency](08-replication-and-consistency.md)
