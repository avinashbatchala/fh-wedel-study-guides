> **Scope:** what a distributed system is and why we build one; why it is hard; classification by hardware and software coupling; requirements; distribution transparency (the most repeated exam item); middleware and its five approaches; CORBA as the worked example; client/server and SOA.
>
> **Sources:** `DS_01_Introduction.pdf` (29 slides, all read), `Ch1.md` (earlier prose draft, content only), `Distributed-Systems-Exam-WS201920.pdf` (Ex 1 and Ex 4), `Distributed-Systems-Exam-WS202021.pdf` (Ex 1), `Distributed-Systems-Exam-WS202122.pdf` (Ex 1, Ex 2, Ex 6), Tanenbaum & Van Steen, *Distributed Systems*, 2nd ed. for items marked `[book]`.
>
> **Exam weight:** transparency is asked in **3/3** papers (2 points each) — the single most reliable question of the course. Middleware 1/3 (4 points), architecture/SOA 1/3 (8 points), naming service 1/3 (2 points).

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| Topic | Slides | Exams |
|---|---|---|
| Definition, three textbook views | 8–9 | — |
| Why build one / why it is hard | 13–14 | — |
| Classification: hardware vs software coupling | 10–11 | — |
| Requirements | 15 | — |
| Distribution transparency (7 types) | 16 | WS 2019/20, WS 2020/21, WS 2021/22 |
| Middleware, five approaches | 17–18 | WS 2021/22 Ex 1 |
| Client/server | 19 | — |
| CORBA: objects, ORB, IOR, IDL | 20–28 | — |
| Naming service (interface to ch. 04) | 23 | WS 2019/20 Ex 4 |
| SOA: basic services, fundamental SOA | **not in the deck** | WS 2021/22 Ex 6 |

> **The one sentence this chapter is built on:** a distributed system is many independent computers pretending to be one — transparency is the promise, middleware is the machinery, and every exam question asks you to name which part of the promise is being kept.

---

<a id="1-definitions-learn-the-wording"></a>
## 1. Definitions (learn the wording)

<a id="1-1-distributed-system-the-course-definition-slide-8"></a>
### 1.1 Distributed system — the course definition (slide 8)

> **Definition (Distributed System).** A Distributed System is a system or spacial separated components. They
> - in general do not have shared memory
> - are managed in a decentralized way and
> - work together to reach a common goal. [sic]

Three properties, three marks if the question is worth three: **spatially separated**, **no shared memory / decentralized management**, **common goal**.

**Intuition.** A team in different buildings, with no shared whiteboard, deciding by messages, working on one product.

**Analogy.** A company with branch offices: nobody shares a desk, each branch decides locally, but all follow the same product plan.

**Real-world example.** The HEIDELBERG Prinect system on slide 7: management information system, job preparation, imposition, rendering and presses from different vendors are connected through one **Prinect Integration Layer** (JDF/JMF, XML, master data service) — heterogeneous components cooperating on the same print job.

<a id="1-2-the-three-textbook-definitions-on-the-same-slide-9"></a>
### 1.2 The three textbook definitions on the same slide (9)

| author | definition as printed | what it emphasises |
|---|---|---|
| Coulouris | "hardware or software components located at networked computers communicate and coordinate their actions only by passing messages" | **no shared memory** — messages are the only channel |
| Tanenbaum | "a collection of independent computers that appears to its users as a single coherent system" | **transparency** — the user sees one system |
| Lamport | "the failure of a computer you didn't even know existed can render your own computer unusable" | **partial failure** is the defining difficulty |

These three are the exam-safe way to show you understand the definition from more than one angle. They are on the slide, so they may be quoted as course content.

<a id="1-3-transparency-slide-16"></a>
### 1.3 Transparency (slide 16)

> **Transparency** hide realization details. Especially *distribution transparency*: hide complexity of distribution (distributed system acts like a single computer) ⇒ easier use, administration, maintenance. [sic]

**Intuition.** You use a bank app; you do not know which server holds your balance, whether there are three replicas, or whether the service moved to another host last night.

**Analogy.** A phone book that keeps working when someone changes number — you still dial the name.

**Real-world example.** A URL: `https://www.fh-wedel.de` keeps working after the web server is replaced or moved.

<a id="1-4-middleware-slide-17"></a>
### 1.4 Middleware (slide 17)

> The problems of distribution are solved in general and are provided in a distribution platform (**middleware**). Its aim is to achieve best possible transparency.

**Analogy.** An interpreter sitting between two people who do not share a language: neither has to learn the other's language, and neither sees the interpreter's work.

**Real-world example.** CORBA, Java RMI, .NET remoting, gRPC — the application calls a method, the middleware serialises, transports and dispatches it.

<a id="1-5-corba-and-orb-slides-2028"></a>
### 1.5 CORBA and ORB (slides 20–28)

- **CORBA** = Common Object Request Broker Architecture, a manufacturer-independent, system-crossing standard for object-oriented middleware, language-independent, developed by the OMG since 1989 (slide 22).
- **ORB** = Object Request Broker: the component that receives a request from a client's **stub**, transports it, and delivers it to the server's **skeleton** (slide 25).
- Remote method calls "look like local method calls (except their exception handling and timing)" (slide 21) — that parenthetical is the honest limit of transparency and worth quoting.

<a id="1-6-client-server-and-tier-slide-19-tier-is-book"></a>
### 1.6 Client/server and tier (slide 19; tier is `[book]`)

- **Server** offers a service; **client** uses it by sending a **request**; the server processes it and returns a **response** (slide 19).
- **Tier** `[book, not slides]`: a layer of this architecture that can be placed on a separate machine — 2-tier (client + server/database), 3-tier (client + application server + database). The deck draws only the two-party request/response model.

<a id="1-7-soa-basic-service-exam-only-topic-not-in-the-current-slides"></a>
### 1.7 SOA basic service — `[exam-only topic — not in the current slides]`

> **Warning, stated once:** the WS 2021/22 paper asks about SOA basic services (8 points), but a full-text search of all ten current decks finds **no SOA chapter** (only one passing mention of SOAP/REST on slide 5). The definition below is the standard SOA literature meaning, marked `[general SOA literature, not course material]`; it is what the exam's wording ("a SOA that just has Basic Services is called Fundamental SOA") refers to.

- **Basic service** `[general]`: the smallest useful service — stateless, short-running, called synchronously, encapsulates **one** business entity or **one** business rule, and talks to **one** backend system.
- **Kinds of basic services** `[general]`: **data-centric** (create/read/update/delete one entity in one backend) and **logic-centric** (a calculation or business rule, e.g. "is this a leap year", "compute the commission").
- **Fundamental SOA** `[general]`: application frontends + a layer of basic services + the backend systems; no orchestration and no composition layer. The frontend still drives the process. Adding intermediary/composed services gives a *networked* SOA; adding process services gives a *process-enabled* SOA.

Treat the exact taxonomy as uncertain: it is not in the material we have, so in the exam write the definition, name the two kinds, and describe the two-layer picture — that covers the 8 points' intent.

---

<a id="2-why-build-one-and-why-it-is-hard"></a>
## 2. Why build one — and why it is hard

<a id="2-1-advantages-slide-13"></a>
### 2.1 Advantages (slide 13)

| advantage | one line | example |
|---|---|---|
| Extensibility / scalability | size and structure adapt to actual demand | add another application server under load |
| Integration | interfaces let legacy applications participate | a 1990s inventory system behind a service interface |
| Fault tolerance | faults of single components can be tolerated | one of three replicas fails, the service continues |

<a id="2-2-disadvantages-slide-14"></a>
### 2.2 Disadvantages (slide 14)

| disadvantage | what it means in practice |
|---|---|
| Complicated technology | distributed systems are harder to handle than a single program |
| Heterogeneity | components built with different techniques must interoperate |
| Security | data privacy and integrity must be protected on every hop and every node |
| Concurrency | the order of events in different components is not under your control |
| Consistency | consistent access to distributed data is not simple |
| New failure modes | new components can induce new faults |

<a id="2-3-the-five-difficulties-the-conceptual-list-book-general"></a>
### 2.3 The five difficulties (the conceptual list) `[book/general]`

The deck's disadvantages can be restated as the five classic problems — use whichever wording the question suggests:

1. **No shared memory** — everything is message passing (Coulouris).
2. **No global clock** — you cannot order events by wall-clock time across machines (chapter 06).
3. **Partial failure** — one component dies while others keep running; the failure may be invisible until a timeout (Lamport).
4. **Concurrency** — several flows of execution act at the same time and interleave (chapter 02).
5. **Heterogeneity and consistency** — different platforms, and copies of data that must agree (chapter 08).

**Intuition.** A single machine fails as a whole; a distributed system fails **in parts**, and the parts that are still alive must decide what to do.

**Analogy.** A choir without a conductor: nobody has the full score in view, and a single singer dropping out is not immediately audible.

---

<a id="3-classification-slides-1011"></a>
## 3. Classification (slides 10–11)

The deck classifies by **coupling**: strong coupling at the hardware side, loose coupling at the software side.

| | hardware coupling | software coupling |
|---|---|---|
| **strong** | multiprocessor system (shared memory, one operating system) | distributed operating system — acts as one computer |
| **loose** | independent computers with their own programs, common server for resource management | network operating system — each machine has its own OS, services are shared over the network |

![DS1-slide11.png](attachments/DS1-slide11.png)
*Slide 11: distributed operating system (left) vs network operating system (right).*

The slide's one-line distinction, which is the exam-safe sentence: in a **distributed OS** the operating-system services are provided once for the cluster ("acts as one computer"); in a **network OS** every machine runs its own OS services and they cooperate over the network.

**Analogy.** Distributed OS = one company with one IT department. Network OS = independent firms that share a printer.

**Real-world example.** A workstation cluster with a single system image (distributed OS) vs. the Internet, where each host runs its own OS (network OS).

---

<a id="4-requirements-slide-15"></a>
## 4. Requirements (slide 15)

The deck lists eight requirements. Learn them as a list of nouns, because the exam may ask for "requirements" in one line:

| requirement | meaning |
|---|---|
| openness | cooperation with other systems, portability |
| integration | connecting different components |
| maintainability | adaptation to new requirements |
| manageability | mastering complicated systems |
| modularity | improves maintainability and manageability |
| quality of service | guarantee that requirements such as reachability or availability are met |
| security | protection against unauthorised access |
| transparency | hide details of realisation |

**Memory hook.** *Open, integrate, maintain, manage, modularise, guarantee, protect, hide.*

---

<a id="5-distribution-transparency-the-exam-item-slide-16"></a>
## 5. Distribution transparency — the exam item (slide 16)

<a id="5-1-the-table-learn-all-seven-rows"></a>
### 5.1 The table (learn all seven rows)

| transparency | what is hidden (slide wording) | one-sentence example |
|---|---|---|
| **access** | how a resource is represented | the same API reads a local file and a remote file |
| **location** | where a resource is located | you use a service name, not an IP address |
| **migration** | that a resource can move to a different location | a virtual machine is moved to another host between two calls |
| **relocation** | that a resource can move **while in use** | live migration during an open session |
| **replication** | that a resource has been duplicated | the client sees one logical database, not three replicas |
| **concurrency** | that a resource is/can be used by many | two users update the same record; isolation hides the interleaving |
| **fault** | that a resource has a temporary error and recovers | a retry succeeds and the application never sees the error |

![DS1-slide16.png](attachments/DS1-slide16.png)
*Slide 16: the seven transparency types with the deck's own "what is hidden" column.*

> **Do not add persistence to this table.** The deck lists seven types; *persistence transparency* (hiding whether a resource is in memory or on disk) appears in Tanenbaum `[book, not slides]` and was **never asked** in the three papers. If you write it, label it as book knowledge.

<a id="5-2-the-exam-wording-exactly"></a>
### 5.2 The exam wording, exactly

- WS 2019/20 Ex 1a: "In the context of distributed systems, what does the term distribution transparency mean?" (1 point)
- WS 2019/20 Ex 1b: "Please explain also the term fault transparency." (1 point)
- WS 2020/21 Ex 1a: "… what does the term access transparency mean?" (1 point)
- WS 2020/21 Ex 1b: "… replication transparency." (1 point)
- WS 2021/22 Ex 2a: "… relocation transparency." (1 point)
- WS 2021/22 Ex 2b: "… replication transparency." (1 point)

Note the pattern: one general definition (2019/20) or one specific type, plus a second type — always 2 points, always "explain", never "list". One sentence of definition plus one clause of *what it hides* is a full answer.

<a id="5-3-why-transparency-is-not-always-desirable-book-general"></a>
### 5.3 Why transparency is not always desirable `[book/general]`

The deck only says middleware aims at the *best possible* transparency — it does not discuss limits. The standard argument (`[book]`, Tanenbaum & Van Steen, and general practice):

- A local-looking call can be **slow and can fail**: hiding distance invites designs that ignore latency and timeouts.
- Hiding **replication** can hide stale reads: the client believes it reads the current value.
- Hiding **failure** can hide that a retry is unsafe: a non-idempotent operation may have succeeded before the timeout.
- Hiding **relocation** can break session state that was never designed to move.

So the correct exam sentence is: transparency should hide *irrelevant implementation detail*, not *operational reality* — latency, partial failure, and consistency are things the developer must be allowed to see.

---

<a id="6-middleware-slides-1719"></a>
## 6. Middleware (slides 17–19)

<a id="6-1-definition-and-purpose"></a>
### 6.1 Definition and purpose

Middleware is the layer between the distributed application and the network operating systems (slide 17). It solves the general problems of distribution once, in a platform, instead of in every application, and aims at the best possible transparency.

**What it hides:** location, access mechanism, transport, marshalling, sometimes replication and failure handling.

**What it does not hide:** latency, partial failure, and the need for idempotency — which is exactly why the "transparency is not always desirable" argument exists.

<a id="6-2-the-five-approaches-slide-18-learn-the-list-with-one-example-each"></a>
### 6.2 The five approaches (slide 18) — learn the list with one example each

| approach | example | what it gives you |
|---|---|---|
| Distributed file system | NFS, SMB | distribution transparency for files; scales well, widely used |
| Distributed documents | World Wide Web | information stored in documents, addressed by URLs |
| Remote procedure call (RPC) | — | hides the details of communication |
| Message-based systems | — | components communicate asynchronously via messages |
| Distributed objects | CORBA, SOAP, EJB | RPC extended to remote objects; objects react only through their interface |

This table is the direct answer to WS 2021/22 Ex 1b ("name at least two different approaches that realize a Middleware", 2 points) — two rows are enough, but write the list.

<a id="6-3-client-server-slide-19"></a>
### 6.3 Client/server (slide 19)

Client sends a **request**; server processes it and returns a **response**. The server offers the service; the client only knows the interface. This is the base pattern that RPC, RMI and CORBA all extend.

<a id="6-4-corba-walkthrough-slides-2028"></a>
### 6.4 CORBA walkthrough (slides 20–28)

The chain, exactly as slide 25 draws it:

```
Client  →  Stub  →  ORB  ───── network ─────  ORB  →  Skeleton  →  Server object
```

1. The client calls a method on a **proxy** (stub) that has the same interface as the remote object.
2. The **stub** marshals the parameters and hands the request to the local **ORB**.
3. The ORB transports it to the server's ORB (IIOP in real CORBA; the deck does not name the protocol).
4. The server-side ORB passes it to the **skeleton**, which unmarshals and calls the real object.
5. The result travels back the same way.

![DS1-slide25.png](attachments/DS1-slide25.png)
*Slide 25: the CORBA stub/skeleton/ORB chain.*

**Object references.** Objects stay on their machine and are addressed by object references, which can be parameters or results of method calls, can be persistent, and have a standardised string form — the **IOR** shown on slide 27.

**IDL.** Interfaces are declared in a programming-language-independent Interface Definition Language; IDL specifies only the interface, not the implementation, and supports interface inheritance (slide 28). The deck's example:

```idl
module MyAnimals {
  interface Dog : Pet, Animal {
    attribute integer age;
    exception NotInterested(string explanation);
    void bark(in short how_long) raises(NotInterested);
    void sit(in string where) raises(NotInterested);
  }
  interface Cat : Animal {
    void eat();
    boolean hunt(in Animal prey);
  }
}
```

Slides 23–24 also name two CORBA services worth remembering: **naming service** (name → object reference) and **event service** (delivery of notifications). The naming service is the bridge to chapter 04 and to WS 2019/20 Ex 4.

---

<a id="7-architectures"></a>
## 7. Architectures

<a id="7-1-client-server-and-multi-tier"></a>
### 7.1 Client/server and multi-tier

The two-party model of slide 19. Multi-tier `[book]` splits the server side: 3-tier = client (presentation) + application server (logic) + database (data). The exam has not asked for tiers in these three papers; it asked for **architecture in the SOA sense** (WS 2021/22 Ex 6).

<a id="7-2-soa-the-8-point-question"></a>
### 7.2 SOA — the 8-point question

The paper's own framing: "Servers in a distributed system provide services. This leads to the concept of Service Oriented Architecture (SOA)."

**(a) What is a SOA basic service, and which kinds exist?** `[general SOA literature — not in the current slides]`

A basic service is the atomic building block of an SOA: it encapsulates **one** business entity or **one** business rule, is **stateless** and **synchronously** callable, and talks to **one** backend. Two kinds:

- **data-centric** — reads/writes one entity in one backend (create customer, change address, return address);
- **logic-centric** — a calculation or rule (is this a leap year, compute the commission for a period).

**(b) What does a fundamental SOA look like?** `[general]`

Two layers plus the backends:

```
Application frontends   (still contain the process logic)
        │
Basic services layer    (data-centric + logic-centric services)
        │
Backend systems         (one backend per basic service)
```

There is no orchestration and no composition layer: the frontend calls basic services directly. That is exactly why it is called *fundamental* — it is the first expansion stage; a *networked* SOA adds intermediary/composed services, a *process-enabled* SOA adds process services.

Draw the three boxes and write those two sentences; the 8 points are for the definition, the two kinds, and the layered picture.

---

<a id="8-recurring-exam-questions"></a>
## 8. Recurring exam questions

<a id="q1-in-the-context-of-distributed-systems-what-does-the-term-distribution-transparency-mean-ws-2019-20-ex-1a-1-point"></a>
### Q1. "In the context of distributed systems, what does the term distribution transparency mean?" — WS 2019/20 Ex 1a (1 point)

> **Answer.** Distribution transparency means hiding the complexity of distribution so that the distributed system behaves like a single computer: the user and the application do not see where a resource is, how it is accessed, whether it is replicated or whether it moved. It makes use, administration and maintenance easier.

<a id="q2-please-explain-also-the-term-fault-transparency-ws-2019-20-ex-1b-1-point"></a>
### Q2. "Please explain also the term fault transparency." — WS 2019/20 Ex 1b (1 point)

> **Answer.** Fault transparency hides that a resource has a temporary error and recovers from it: the middleware retries, redirects to a replica or masks the failure, so the application sees a successful operation instead of the fault.

<a id="q3-what-does-the-term-access-transparency-mean-ws-2020-21-ex-1a-1-point"></a>
### Q3. "… what does the term access transparency mean?" — WS 2020/21 Ex 1a (1 point)

> **Answer.** Access transparency hides **how** a resource is represented and accessed: a local and a remote resource are used through the same interface and the same operations, so the application does not encode the access mechanism.

<a id="q4-please-explain-also-the-term-replication-transparency-ws-2020-21-ex-1b-and-ws-2021-22-ex-2b-1-point"></a>
### Q4. "Please explain also the term replication transparency." — WS 2020/21 Ex 1b and WS 2021/22 Ex 2b (1 point)

> **Answer.** Replication transparency hides that a resource has been duplicated: the client sees and uses one logical resource although several replicas exist, and does not learn which replica answered.

<a id="q5-what-does-the-term-relocation-transparency-mean-ws-2021-22-ex-2a-1-point"></a>
### Q5. "… what does the term relocation transparency mean?" — WS 2021/22 Ex 2a (1 point)

> **Answer.** Relocation transparency hides that a resource can move **while it is in use**: an open session survives the migration of the resource to another location, and the client keeps using the same reference.

*Contrast to keep straight:* migration = moving between two uses; relocation = moving during use.

<a id="q6-please-explain-the-term-middleware-in-the-context-of-distributed-systems-name-at-least-two-different-approaches-that-realize-a-middleware-ws-2021-22-ex-1a-b-2-2-points"></a>
### Q6. "Please explain the term Middleware in the context of distributed systems." / "… name at least two different approaches that realize a Middleware." — WS 2021/22 Ex 1a/b (2 + 2 points)

> **Answer (a).** Middleware is the distribution platform between the distributed application and the network operating systems. It solves the general problems of distribution once — communication, marshalling, location, access — and offers them to applications, with the aim of the best possible transparency.
>
> **Answer (b).** Two of: distributed file systems (NFS, SMB), distributed documents (WWW/URLs), remote procedure calls, message-based systems, distributed objects (CORBA, SOAP, EJB).

<a id="q7-please-explain-what-a-soa-basic-service-is-what-different-kinds-of-basic-services-exist-ws-2021-22-ex-6a-4-points"></a>
### Q7. "Please explain what a SOA Basic Service is? What different kinds of Basic Services exist?" — WS 2021/22 Ex 6a (4 points)

> **Answer.** A basic service is the atomic, stateless service of an SOA that encapsulates exactly one business entity or one business rule and accesses one backend. Kinds: **data-centric** basic services (CRUD on one entity) and **logic-centric** basic services (calculations and business rules). `[exam-only topic — not in the current slides]`

<a id="q8-a-service-oriented-architecture-that-just-has-basic-services-is-called-fundamental-soa-how-does-its-architecture-look-like-ws-2021-22-ex-6b-4-points"></a>
### Q8. "A service oriented architecture that just has Basic Services is called Fundamental SOA. How does its architecture look like?" — WS 2021/22 Ex 6b (4 points)

> **Answer.** Three layers: application frontends on top, a layer of basic services in the middle, the backend systems below. Each basic service encapsulates one backend and one entity/rule; the frontend calls the basic services directly, so there is no composition or orchestration layer. Draw the three boxes and label the layers. `[exam-only topic — not in the current slides]`

<a id="q9-please-explain-the-purpose-of-a-naming-service-and-how-it-works-ws-2019-20-ex-4a-2-points"></a>
### Q9. "Please explain the purpose of a naming service and how it works." — WS 2019/20 Ex 4a (2 points)

> **Answer.** A naming service maps **names** to **references/addresses** of resources, so a client can ask for a service by name instead of hard-coding a location. The client queries the service with the name; the service returns the current binding (e.g. an object reference or address); the client then contacts the resource directly. This is also the reason the binding can change without changing the client — the full treatment, with the RMI registry and the bootstrap problem, is in chapter 04.

---

<a id="9-traps-and-true-false-drills"></a>
## 9. Traps and true/false drills

| statement | verdict | why |
|---|---|---|
| A distributed system is defined by having many computers. | **false** | the course definition requires spatial separation, no shared memory, decentralised management **and** a common goal |
| Distribution transparency means that the system hides the network completely, including latency and failures. | **false** | it hides realisation detail; latency and partial failure remain visible (and must remain visible) |
| Migration transparency and relocation transparency are the same thing. | **false** | migration = the resource can move; relocation = it can move **while in use** |
| Fault transparency means the system has no faults. | **false** | it hides a **temporary** error and its recovery |
| Replication transparency means the client must choose a replica. | **false** | the client sees one logical resource; replica choice is hidden |
| Persistence transparency is one of the seven types on slide 16. | **false** | the slide lists seven; persistence is book knowledge |
| Middleware sits between the application and the network operating systems. | **true** | slide 17 |
| CORBA is language-independent because it defines IDL. | **true** | slide 28: IDL is programming-language independent and specifies only the interface |
| An ORB is the same thing as a stub. | **false** | stub/skeleton are the application-side proxies; the ORB transports the request |
| A network operating system acts as one computer. | **false** | that is the distributed operating system; a network OS has one OS per machine |
| A fundamental SOA contains an orchestration layer. | **false** | it contains only the basic-service layer; orchestration arrives in later expansion stages |
| The exam accepts answers in German. | **true** | the paper states English questions, answer in English or German |

---

<a id="10-one-page-recall-sheet"></a>
## 10. One-page recall sheet

- **Definition:** spatially separated · no shared memory · decentralised · common goal (slide 8). Coulouris = messages; Tanenbaum = one coherent system; Lamport = partial failure.
- **Advantages:** scalability, integration, fault tolerance. **Disadvantages:** complexity, heterogeneity, security, concurrency, consistency, new faults.
- **Classification:** strong/loose hardware coupling (multiprocessor vs independent computers) × strong/loose software coupling (distributed OS vs network OS).
- **Requirements (8):** openness, integration, maintainability, manageability, modularity, QoS, security, transparency.
- **Transparency (7):** access, location, migration, relocation, replication, concurrency, fault — each = "hides that/what …".
- **Middleware:** platform between application and network OS; aim = transparency.
- **Five approaches:** DFS (NFS/SMB) · documents (WWW/URL) · RPC · message-based · distributed objects (CORBA/SOAP/EJB).
- **Client/server:** request → process → response.
- **CORBA:** stub → ORB → skeleton; object references (IOR); IDL = interface only.
- **SOA:** basic service = atomic, stateless, one entity/rule, one backend; kinds = data-centric, logic-centric; fundamental SOA = frontends + basic services + backends (no orchestration). `[exam-only]`
- **Exam shape:** transparency 2 points in every paper; middleware 4 points once; SOA 8 points once.

---

<a id="11-sources"></a>
## 11. Sources

- Read in full: `DS_01_Introduction.pdf` (29 slides), `Ch1.md` (draft, content only), `Distributed-Systems-Exam-WS201920.pdf`, `Distributed-Systems-Exam-WS202021.pdf`, `Distributed-Systems-Exam-WS202122.pdf`.
- Book-only content, marked in place: persistence transparency, tiers, the limits of transparency, all of the SOA taxonomy. Tanenbaum & Van Steen, *Distributed Systems*, 2nd ed., is in the course folder as `annas-arch-85a60525b9ad.pdf`.
- Slides embedded: 11 (distributed vs network OS), 16 (transparency table), 25 (CORBA chain). Rendered from the deck at 120 dpi into `Distributed Systems/attachments/`.
- **There are no official solutions for this course — all answers are model answers derived from the slides.**

---

**Related:** [DS Final Exam – Study Guide](exam-prep.md) · [02. Threads, Processes and Concurrency](02-threads-processes-and-concurrency.md) · [03. Communication, RPC and Serialization](03-communication-rpc-and-serialization.md)
