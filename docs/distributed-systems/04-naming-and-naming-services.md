> **Scope:** why names instead of addresses; name, access point, address, identifier; name spaces (flat vs hierarchical); resolution and the resolver (iterative vs recursive); closure; linking and mounting; naming services (DNS, CORBA, RMI registry); directory services; attribute-based lookup; the bootstrap problem; the Java RMI registry in detail.
>
> **Sources:** `DS_04_Naming.pdf` (19 slides, all read), `Distributed-Systems-Exam-WS201920.pdf` Ex 4, and Tanenbaum & Van Steen ch. 5 for the items the deck does not cover (marked `[book, not slides]`).
>
> **Exam weight:** asked **once** in the three available papers — WS 2019/20 Ex 4a, **2 points** (`Please explain the purpose of a naming service and how it works.`). WS 2020/21 and WS 2021/22 contain no naming task. Low weight, but a full lecture chapter and cheap points if it appears.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| Topic | Slides | Status |
|---|---|---|
| RMI is Java-only; alternatives | 3 | slides |
| Bootstrap problem, stub transfer | 4 | slides |
| Name, access point, address, identifier | 5–6 | slides |
| Why names, loose coupling | 7 | slides |
| Naming service definition, "phone book" | 8 | slides |
| DNS / CORBA / RMI registry as examples | 9–11 | slides |
| Directory services (yellow pages) | 12 | slides |
| Organising names in large systems (hierarchical) | 13 | slides |
| Java naming support, registry API | 14–18 | slides |
| Flat vs hierarchical name spaces | — | `[book]` |
| Resolution, resolver, iterative vs recursive | — | `[book]` |
| Closure | — | `[book]` |
| Linking and mounting | — | `[book]` |

> **The one sentence this chapter is built on:** a name is an indirection — it lets a client ask *for the thing* instead of *for the address*, which is the only way a service can move, replicate or be replaced without breaking its clients.

---

<a id="1-definitions"></a>
## 1. Definitions

<a id="1-1-name-access-point-address-identifier-slides-56-quote-these"></a>
### 1.1 Name, access point, address, identifier (slides 5–6 — quote these)

> **Name.** A name is a (bit-)string that references a ressource. [sic]
>
> **Access point.** Access to a ressource happens via access points.
>
> **Address.** Names of access points are called addresses.
>
> **Identifier.** A (true) identifier (ID) is a name with the following properties:
> - it references at most one ressource,
> - every ressource is referenced by at most one identifier,
> - an identifier always references the same ressource (is never reused).

![DS4-slide6.png](attachments/DS4-slide6.png)
*Slide 6: one resource (a person) with two access points (two phones), two addresses (the numbers), one name and one ID — the whole vocabulary in one picture.*

The picture is the exam-safe explanation: **resource** (Heinrich Khort) → **access points** (mobile, desk phone) → **addresses** (0176 009311, 04103 99912) → **name** ("Heinrich Khort") → **ID** (261083-K-20903).

**Intuition.** The address is *where* you can reach it right now; the name is *who/what* it is; the identifier is the one thing that can never be confused with anything else.

**Analogy.** A person's phone number changes when they move; their name does not; their passport number never does.

<a id="1-2-name-space-book-not-slides"></a>
### 1.2 Name space `[book, not slides]`

A **name space** is the set of all valid names plus the rules that say how a name is formed and interpreted.

| | flat name space | hierarchical name space |
|---|---|---|
| structure | one unstructured collection; the name has no internal structure | names are paths of labels, e.g. `nl/vu/cs/ftp/pub/globe/index.html` |
| lookup | single table lookup (hash map) | walk the labels from a root |
| example | RMI registry names (`DBServer`), a set of UUIDs | DNS, file systems, LDAP DNs, CORBA naming contexts |
| advantage | trivial to implement | scales: parts can be delegated to different servers, sub-names cannot collide |
| drawback | no delegation, one authority, name collisions | more machinery (root, delegation, resolvers) |

The deck only says that large systems need **hierarchical structures** so that sub-names can be managed locally "without naming conflicts" (slide 13) — the flat/hierarchical terminology is the book's.

<a id="1-3-resolution-and-the-resolver-book-not-slides"></a>
### 1.3 Resolution and the resolver `[book, not slides]`

> **Name resolution** is the process of looking up a name and returning the information stored for it (typically an address or a reference). — Tanenbaum ch. 5

A **resolver** is the local software component that performs the lookup on behalf of the application; it may cache results and may itself query several name servers.

Two strategies (the distinction is the book's; the deck shows only the outcome, not the strategy):

| | iterative resolution | recursive resolution |
|---|---|---|
| who asks the next server | the **client's resolver** | the **name server** that was asked |
| what comes back | the address of the next server + the remaining name | the final result (the server does the rest) |
| load on the client | higher (several round trips) | lower (one request) |
| load on the servers | lower | higher |
| caching | the resolver caches each step | the servers cache |

```
ITERATIVE                                    RECURSIVE
resolver ──<nl,vu,cs,ftp>──► root            resolver ──<nl,vu,cs,ftp>──► root
resolver ◄──#<nl>─────────── root                          root ──<vu,cs,ftp>──► nl server
resolver ──<vu,cs,ftp>─────► nl server                     nl  ──<cs,ftp>────► vu server
resolver ◄──#<vu>─────────── nl                            vu  ──<ftp>───────► cs server
resolver ──<cs,ftp>────────► vu server                     cs  ──result──────► vu
resolver ◄──#<cs>─────────── vu                            ...result flows back to the resolver
resolver ──<ftp>───────────► cs server
resolver ◄──#<ftp>────────── cs
```

(`#<x>` = the address of the server responsible for `x`, Tanenbaum's notation.)

<a id="1-4-closure-book-not-slides"></a>
### 1.4 Closure `[book, not slides]`

> **Closure mechanism:** how and where name resolution **starts** — i.e. how the initial node of the name space is selected.

Examples: the root directory of a file system (its inode is fixed), the `HOME` environment variable (resolved in a user-specific table), a phone number (the leading digits tell the network where to start), and in the web a root DNS server's address.

**Why it matters for the exam:** every naming service has one, and it is always *partly implicit*. In the RMI registry the closure is the host and port `//host:1099` that the client must already know — which is exactly the bootstrap problem of slide 4.

**Analogy.** "Ask the receptionist, who asks the manager" only works because you already know where the reception is.

<a id="1-5-naming-service-slide-8"></a>
### 1.5 Naming service (slide 8)

> **Naming service:** maps logical names to resource addresses (objects, files, services, computers, …) — like a "phone book"; a central concept in distributed systems.

**Intuition.** You look up a name, get the current address, and then talk to the resource directly.

**Analogy.** The phone book: name in, number out; the call itself does not go through the book.

<a id="1-6-directory-service-slide-12"></a>
### 1.6 Directory service (slide 12)

> **Directory service:** maps attributes/properties of a resource to its address (or its name) — like "yellow pages"; the client does not need to know the name of a resource, only its properties. Also called trading service or discovery service; examples: X.500, LDAP, Jini discovery, CORBA trading service, zeroconf, UDDI (white, yellow, green pages).

**Analogy.** Yellow pages: you do not know the plumber's name, you search "plumber, Wedel, open on Saturday".

| | naming service | directory service |
|---|---|---|
| input | a **name** | **attributes/properties** |
| output | address or reference | address or name |
| example | DNS, RMI registry, CORBA naming | LDAP, X.500, UDDI, Jini discovery, zeroconf |
| client must know | the name | only what it wants |

<a id="1-7-linking-and-mounting-book-not-slides"></a>
### 1.7 Linking and mounting `[book, not slides]`

- **Hard link:** several absolute path names refer to the same node (an alias with no extra indirection).
- **Symbolic link:** a leaf node stores another absolute path name; resolution continues with that name.
- **Mounting:** a directory node (the **mount point**) stores the identifier of a directory node from a **foreign name space** (the **mounting point**, usually its root), so that resolution can cross into it transparently.

The deck does not use these terms; it only shows `rebind` as a way to (re)point a name at a new object.

---

<a id="2-why-names-instead-of-addresses-slide-7"></a>
## 2. Why names instead of addresses (slide 7)

> Technically resources are accessed via their address. The address of a resource can change. Access via name is still possible if the name designates the new address. Names are more expressive to users. Names give **lose coupling** of clients and servers. [sic — loose coupling]

Three consequences worth writing in the exam:

1. **Mobility** — the server can move; the binding is updated, the client is not.
2. **Multiple access points** — one resource, several addresses; a name gives a single handle.
3. **Replaceability** — a new implementation can take over the name.

This is the same argument as *location transparency* in chapter 01: the name is the stabiliser, the address is the volatile part.

---

<a id="3-name-vs-address-vs-identifier"></a>
## 3. Name vs address vs identifier

| | name | address | identifier |
|---|---|---|---|
| what it is | any bit string that references a resource | the name of an **access point** | a name with the three ID properties (1:1, never reused) |
| who assigns it | naming authority / administrator | network administration (IP), OS/service (port) | issuing authority, once |
| can it change | yes — that is its purpose | yes — mobility, reassignment, restart | **no** — never reused, never re-pointed |
| location-independent | yes, if designed as a location-independent name | no — it *is* a location | yes |
| uniqueness | not guaranteed (two services may share a name in different contexts) | unique per access point at a time | globally 1:1 with the entity, forever |
| example (slide 6) | "Heinrich Khort" | 0176 009311 | 261083-K-20903 |
| example (system) | `www.fh-wedel.de`, `DBServer` | `213.39.232.194:80`, `//host:1099/DBServer` | UUID, ISBN, tax ID |

**Two traps** the table is designed to prevent: an address **is** a name (of an access point) — they are not opposites; and a name is **not** automatically an identifier — only the three properties make it one.

---

<a id="4-naming-services-in-practice-slide-9"></a>
## 4. Naming services in practice (slide 9)

| service | names | values stored |
|---|---|---|
| Domain Name System (DNS) | domain names | IP addresses, record type (host, nameserver, email), time to live |
| CORBA Naming Service | CORBA context/component names | CORBA object references |
| Java RMI registry | object names (URL `rmi://`) | Java remote object references (stubs) |

![DS4-slide9.png](attachments/DS4-slide9.png)
*Slide 9: the three examples with the values they store.*

<a id="4-1-dns-slide-10"></a>
### 4.1 DNS (slide 10)

The deck's `dig www.fh-wedel.de` shows the whole answer:

- `QUESTION`: `www.fh-wedel.de. IN A`
- `ANSWER`: `www.fh-wedel.de. 86400 IN A 213.39.232.194` — the name, the **TTL** (86400 s), the record type `A`, the address.
- `AUTHORITY`: the `NS` records of `fh-wedel.de` (the zone's name servers).
- `ADDITIONAL`: the `A` records of those name servers.
- `Query time: 20 msec`, `SERVER: 213.39.232.222#53`.

So DNS is a hierarchical, distributed naming service with **caching controlled by the TTL** — the TTL is what makes "how is the entry maintained?" answerable.

<a id="4-2-corba-naming-service-slide-11"></a>
### 4.2 CORBA Naming Service (slide 11)

`nsadmin` lists names (`AddressBook`), prints the stored value (a long `IOR:...` string), and `iordump` decodes it into profile, address, object key, codesets. The point: the value of a CORBA naming binding is an **object reference**, not an address — the client can use it without knowing where the object lives.

<a id="4-3-java-rmi-registry"></a>
### 4.3 Java RMI registry

See §6 — it is the one the deck develops.

---

<a id="5-resolution-walkthroughs"></a>
## 5. Resolution walkthroughs

<a id="5-1-rmi-registry-lookup-end-to-end"></a>
### 5.1 RMI registry lookup, end to end

Goal: the client calls `db.getRecord(4101)` on a database server it has never met.

| step | who | what happens | who answers |
|---:|---|---|---|
| 1 | server | `LocateRegistry.createRegistry(1099)` or `./rmiregistry &` | — (the registry process starts) |
| 2 | server | `UnicastRemoteObject.exportObject(db, 0)` → a stub is created | RMI runtime |
| 3 | server | `registry.rebind("DBServer", stub)` | **registry** stores `DBServer → stub` |
| 4 | client | `LocateRegistry.getRegistry("host", 1099)` | client gets a registry proxy |
| 5 | client | `registry.lookup("DBServer")` | **registry** returns the stub |
| 6 | client | `db.getRecord(4101)` — a normal method call on the stub | **stub** marshals, connects to the server's exported port |
| 7 | server | skeleton unmarshals, calls the real method, returns | **server object** |

**The key observation:** the registry answers exactly one question ("which reference belongs to this name?") and then leaves the data path. Steps 6–7 never touch the registry again.

<a id="5-2-a-url-through-dns-end-to-end"></a>
### 5.2 A URL through DNS, end to end

| step | who | what happens | who answers |
|---:|---|---|---|
| 1 | browser | needs `www.fh-wedel.de`, asks the local resolver | — |
| 2 | resolver | cache miss → asks the configured DNS server (`213.39.232.222:53`) | — |
| 3 | DNS server | resolves the name (iteratively or recursively via root → `de` → `fh-wedel.de`) | **authoritative server** |
| 4 | resolver | returns `213.39.232.194`, TTL 86400, caches it | **DNS** |
| 5 | browser | opens TCP to `213.39.232.194:443` | **web server** |

Again: the naming service is consulted once; afterwards the client talks to the address directly.

<a id="5-3-organising-naming-information-slide-13"></a>
### 5.3 Organising naming information (slide 13)

For a large number of resources: distribute the naming information over several servers and structure the names **hierarchically** — then each institution can manage its own sub-names, access is faster (less data per server), and sub-names cannot collide. This is the deck's own justification for DNS-style hierarchies.

---

<a id="6-the-java-rmi-registry"></a>
## 6. The Java RMI registry

<a id="6-1-the-bootstrap-problem-slide-4"></a>
### 6.1 The bootstrap problem (slide 4)

> In order to get the server reference, a communication is already necessary. General: how can a client process (or a human) find the correct server process for communication?

Two answers:

- **simple:** serialise the stub and transfer it by other means (file, socket, HTTP) — the approach used in Exercise 6;
- **general:** a **naming service**, here the RMI registry.

The same problem exists one level down: to use the registry the client must know its host and port — the **closure** of the RMI name space.

<a id="6-2-the-api-slides-1416"></a>
### 6.2 The API (slides 14–16)

```java
public interface Registry {
    void   bind(String name, Remote obj);     // error if the name is taken
    void   rebind(String name, Remote obj);   // overwrite
    Remote lookup(String name);
    String[] list();
    void   unbind(String name);
}
```

`LocateRegistry` finds or creates registries:

```java
Registry registry = LocateRegistry.createRegistry(1099); // server side
registry.rebind("DBServer", stub);

Registry registry = LocateRegistry.getRegistry("host", 1099); // client side
Database db = (Database) registry.lookup("DBServer");
```

**Name syntax (slide 15):**

| form | example | meaning |
|---|---|---|
| complete | `//host:port/name` | explicit host and port |
| standard port | `//host/name` | port 1099 implied |
| local | `name` | localhost, standard port |

The registry process must be running (`./rmiregistry &`), otherwise `bind`/`rebind`/`lookup` fail.

`bind` versus `rebind` is a classic exam detail: **bind fails if the name already exists; rebind overwrites** — which is why development code uses rebind (slide 15).

<a id="6-3-who-writes-who-reads-slide-18"></a>
### 6.3 Who writes, who reads (slide 18)

![DS4-slide17.png](attachments/DS4-slide17.png)
The registry has **no access-rights management**:

- **only servers on the same host** as the registry may `bind`/`rebind`/`unbind` — otherwise any remote client could overwrite a server's entry;
- **everyone** may `lookup`, local or remote.

That is a security-by-location rule, not an authentication mechanism.

<a id="6-4-rmi-is-not-interoperable-slide-3"></a>
### 6.4 RMI is not interoperable (slide 3)

RMI works only between Java programs, and even then it is **dependent on Java versions** — a problem for long-lived projects; for interoperable systems the deck recommends XML-RPC, JSON-RPC or SOAP (chapter 03).

---

<a id="7-recurring-exam-questions"></a>
## 7. Recurring exam questions

<a id="q1-please-explain-the-purpose-of-a-naming-service-and-how-it-works-ws-2019-20-ex-4a-2-points"></a>
### Q1. "Please explain the purpose of a naming service and how it works." — WS 2019/20 Ex 4a (2 points)

> **Answer.**
> **Purpose.** A naming service maps logical names to resource addresses (objects, files, services, computers). It lets a client use a stable name instead of a changeable address, so servers can move or be replaced without changing clients — it decouples client and server and provides location transparency.
> **What is stored.** Bindings from a name to a value: DNS stores domain name → IP address, record type and TTL; CORBA stores name → object reference (IOR); the RMI registry stores name → remote object reference (stub).
> **How a client resolves.** The client asks the service with the name (`lookup(name)`); the service returns the current binding; the client then contacts the resource directly. If the name is not known locally, a resolver queries the hierarchy (iteratively or recursively) and caches the result.
> **How the entry is maintained.** Servers register their binding at start-up (`bind`, or `rebind` to overwrite); DNS entries expire after their TTL and are refreshed by the zone's administrator; the RMI registry restricts writes to the registry's own host.

Two points are awarded for *purpose* plus *mechanism*, so the four-part structure above is more than enough — write the first two parts even if time is short.

---

<a id="8-traps-and-true-false-drills"></a>
## 8. Traps and true/false drills

| statement | verdict | why |
|---|---|---|
| An address is a special kind of name. | **true** | it names an access point (slide 5) |
| A name is automatically unique. | **false** | uniqueness is what makes a *true identifier*; names may collide across contexts |
| A true identifier may be reused once the resource is deleted. | **false** | "is never reused" (slide 5) |
| A name can stay valid while the address changes. | **true** | that is the purpose of names (slide 7) |
| Location independence means the name contains no address. | **true** (in effect) | the name is independent of the access point |
| A naming service maps attributes to addresses. | **false** | that is a **directory** service (slide 12) |
| A directory service requires the client to know the resource's name. | **false** | the client knows properties only (slide 12) |
| DNS returns only IP addresses. | **false** | record types include A, NS, MX, … plus TTL (slide 10) |
| `bind` overwrites an existing binding. | **false** | `rebind` overwrites; `bind` fails (slide 15) |
| Any remote client may register an object in an RMI registry. | **false** | only the registry's own host may write (slide 18) |
| Every request passes through the naming service. | **false** | it resolves once; the data path then goes directly to the server |
| RMI works between Java and C++. | **false** | Java only, version-dependent (slide 3) |
| Hierarchical names allow local administration without collisions. | **true** | slide 13 |
| Recursive resolution puts the work on the client's resolver. | **false** | that is iterative; recursive puts it on the name servers |

---

<a id="9-one-page-recall-sheet"></a>
## 9. One-page recall sheet

- **Name** = bit string referencing a resource; **access point** = where you can reach it; **address** = name of an access point; **identifier** = name that is 1:1, permanent, never reused (slide 5).
- **Why names:** addresses change, names do not; expressive; loose coupling; location transparency (slide 7).
- **Name space:** flat (one table, e.g. RMI registry) vs hierarchical (DNS, file systems) `[book]`.
- **Resolution** = lookup; **resolver** = local component; **iterative** = the client asks each server in turn; **recursive** = each server asks the next `[book]`.
- **Closure** = how/where resolution starts (root, `HOME`, `host:1099` of the registry) `[book]`.
- **Naming service** = phone book (name → address/reference); **directory service** = yellow pages (attributes → address) (slides 8, 12).
- **Examples:** DNS (name → IP + type + TTL), CORBA naming (name → IOR), RMI registry (name → stub) (slide 9).
- **Bootstrap problem:** to get the reference you already need communication; solutions = pass the stub by file/socket/HTTP, or a registry (slide 4).
- **RMI registry:** `bind` fails if taken, `rebind` overwrites, `lookup` reads, `list` enumerates, `unbind` removes; syntax `//host:port/name`; registry must run; only the registry host may write, everyone may read (slides 14–18).
- **RMI limitation:** Java-only, version-dependent (slide 3).
- **Exam:** one question, 2 points, WS 2019/20 — "purpose + how it works".

---

<a id="10-sources"></a>
## 10. Sources

- Read in full: `DS_04_Naming.pdf` (19 slides), `Distributed-Systems-Exam-WS201920.pdf` (Ex 4a).
- Checked the other two papers for naming tasks: **none** (WS 2020/21 Ex 1–6, WS 2021/22 Ex 1–7 contain no naming-service question) — hence the honest "asked once" statement.
- `[book, not slides]` content: flat vs hierarchical name spaces, resolution/resolver, iterative vs recursive resolution, closure, linking and mounting — all from Tanenbaum & Van Steen ch. 5 (`annas-arch-85a60525b9ad.pdf`); the deck only covers hierarchical organisation (slide 13) and the outcome of resolution.
- Slides embedded: 6 (resource → access points → addresses → name → ID), 9 (DNS/CORBA/RMI examples), 17 (registry rebind/lookup).
- **There are no official solutions for this course — all answers are model answers derived from the slides.**

---

**Related:** [DS Final Exam – Study Guide](exam-prep.md) · [03. Communication, RPC and Serialization](03-communication-rpc-and-serialization.md) · [05. Erlang](05-erlang.md)
