> **Scope:** network layers and encapsulation; why protocols exist; sockets and client/server; message-oriented communication; RPC (stub/skeleton, marshalling, call strategies); the four error semantics; XML-RPC (structure, types, binary, faults); JSON-RPC 2.0 compared; Java RMI; publish/subscribe; Protocol Buffers (.proto, code generation, binary wire format, schema evolution).
>
> **Sources:** `DS_03_Communication.pdf` (72 slides, all read), `DS_03a_Protocol-Buffers.pdf` (20 slides), `Exercise_02`–`Exercise_06.pdf`, `XML-RPC-Specification-4p.pdf` `[spec]`, `JSON-RPC-2.0-Specification.pdf` `[spec]`, and exams WS 2019/20 Ex 3 (13 pts), WS 2020/21 Ex 3 (12 pts), WS 2021/22 Ex 4 (4 pts) + Ex 5 (10 pts).
>
> **Exam weight:** asked in **3/3** papers — 13, 12 and 14 points. This is the biggest single block of the exam: two of the three papers spend a whole task on RPC error semantics, XML-RPC or Protocol Buffers.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| Topic | Slides | Exams |
|---|---|---|
| OSI layers, encapsulation, why protocols | 4–12 | — |
| Sockets, ports, client/server, multi-tier | 8–9, 15–22 | — |
| RPC: stub/skeleton, endianness, call strategies | 39–48 | WS 2020/21 Ex 3a/b |
| Error semantics (maybe / at-least-once / at-most-once / exactly-once) | 49–52 | WS 2019/20 Ex 3a (4 pts) · WS 2020/21 Ex 3a/b (4 pts) |
| XML-RPC structure, types, faults | 53–56 | WS 2020/21 Ex 3c–f (8 pts) · WS 2021/22 Ex 5 (10 pts) |
| JSON-RPC comparison | — | WS 2021/22 Ex 5d (2 pts) |
| Protocol Buffers (IDL, codegen, wire format, evolution) | 30–37 + DS_03a 1–20 | WS 2019/20 Ex 3b (9 pts) |
| Java RMI | 58–71 | — (Exercise 6) |
| Publish/subscribe | 48 | WS 2021/22 Ex 4 (4 pts) |

> **The one sentence this chapter is built on:** communication protocols give meaning to bytes — everything else (sockets, RPC, serialization) is a different answer to the same two questions: *how do the bytes get there* and *what do they mean*.

---

<a id="1-definitions"></a>
## 1. Definitions

| term | definition | source |
|---|---|---|
| **protocol** | the agreement that gives meaning to exchanged messages; an implementation encodes and decodes them | slide 10 |
| **encapsulation** | each layer wraps the message of the layer above in its own header (and trailer) on the way down, and strips it on the way up | slide 6 `[book for the term]` |
| **middleware** | the layer between application and network operating systems that provides distribution services (communication, naming, …) | ch. 01 slide 17; DS_03 slide 7 |
| **stub** | the client-side proxy that looks like the remote procedure; it marshals the call and hands it to the transport | slides 40–41, 59 |
| **skeleton** | the server-side counterpart that unmarshals the request and calls the real procedure | slides 41, 59 |
| **marshalling** | serialising parameters and results into a byte stream and back — the deck shows *why* it is hard (endianness), not the word | slides 42–44; word `[book]` |
| **IDL** | Interface Definition Language — declares the interface (types, operations) independently of the programming language; only the interface, not the implementation | slide 34 (PB), slide 28 in ch. 01 (CORBA) |
| **binding** | associating a client with the location (host, port, object reference) of the implementation | slide 67 (bootstrap problem); word `[book]` |
| **error semantics** | the guarantee a caller has about how often the operation was executed when messages are lost or a server crashes | slides 49–52 |
| **publish/subscribe** | an asynchronous pattern in which a publisher sends events to a broker, which delivers them to all subscribed clients, possibly filtered | slide 48 |
| **Protocol Buffers message** | a typed record defined in a `.proto` file and encoded as a binary stream of field-number/value pairs | slides 30–34, DS_03a |

---

<a id="2-layers-and-encapsulation"></a>
## 2. Layers and encapsulation

<a id="2-1-the-osi-model-as-the-deck-presents-it-slide-5"></a>
### 2.1 The OSI model as the deck presents it (slide 5)

| # | layer | job | examples on the slide |
|---:|---|---|---|
| 7 | application | the actual service semantics | SMTP, HTTP, FTP |
| 6 | presentation | system-independent encoding, compression, encryption | X.216, X.226 |
| 5 | session | logical connections, reconnect, synchronisation | RPC, X.215, X.225 |
| 4 | transport | segmentation, point-to-point communication | TCP, UDP |
| 3 | network | switching, routing, network addresses | IP, ICMP |
| 2 | data link | reliable frames, checksums | HDLC, Ethernet |
| 1 | physical | raw bits on the medium | RS232, IEEE 802.3 |

![DS3-slide5.png](attachments/DS3-slide5.png)
*Slide 5: the seven layers with the deck's own examples.*

<a id="2-2-encapsulation-with-the-http-example-slides-6-11"></a>
### 2.2 Encapsulation, with the HTTP example (slides 6, 11)

When a browser sends `GET /index.html HTTP/1.1` (slide 11), the HTTP text is the **payload**. Going down:

1. **transport** adds source and destination ports (TCP) and segments the stream;
2. **network** adds source and destination IP addresses and a TTL, so routers can forward it;
3. **data link** adds link addresses (MAC) and a checksum, so one hop can detect corruption;
4. **physical** transmits the bits.

The server strips the headers in the reverse order. Each layer reads only its own header — that is why the same HTTP text can travel over Ethernet, Wi-Fi or a serial line unchanged. The term *encapsulation* is `[book]`; the deck shows the "typical network message" picture on slide 6 without naming it.

**Why protocols exist (slide 10, the deck's own example):** the server receives `G433` and answers `LNXI`. Without a protocol this could mean "read record 433 from table G" and "the record is LNXI" — or anything else. "Protocols give meaning to messages."

**Middleware protocols (slide 7).** The deck places its own stack next to OSI: `SOAP/HTTP`, `XMLRPC/HTTP`, `CORBA/IIOP`, `RMI/RPC` — an "OSI-like model for middleware". The point for the exam: middleware protocols standardise the layer above TCP, not the transport itself.

<a id="2-3-text-based-internet-protocols-slide-12"></a>
### 2.3 Text-based Internet protocols (slide 12)

| protocol | function | RFC |
|---|---|---|
| SMTP | send e-mails | RFC 2821 |
| HTTP 1.1 | web requests | RFC 2616 |
| FTP | file transfer | RFC 959 |
| POP3 | receive e-mails | RFC 1939 |

Advantages: cross-platform, easy to implement and test. Drawback: interpreting the text can be too slow — which is exactly the motivation for binary formats such as Protocol Buffers.

---

<a id="3-sockets-and-client-server"></a>
## 3. Sockets and client/server

<a id="3-1-why-sockets"></a>
### 3.1 Why sockets

A **socket** is "a door from the application to the protocol of the transport layer (UDP or TCP)"; TCP gives "reliable transport of (uninterpreted) bytes between two different processes" (slide 14). Sockets are process-specific: one process per socket, but one process may own several sockets (slide 15).

<a id="3-2-the-berkeley-primitives-slide-16"></a>
### 3.2 The Berkeley primitives (slide 16)

| primitive | meaning |
|---|---|
| Socket | create a new communication end point |
| Bind | attach a local address to a socket |
| Listen | announce willingness to accept connections |
| Accept | block the caller until a connection request arrives |
| Connect | actively attempt to establish a connection |
| Send / Receive | send or receive data over the connection |
| Close | release the connection |

![DS3-slide16.png](attachments/DS3-slide16.png)
*Slide 16: the Berkeley socket primitives — the vocabulary for the connection flow below.*

<a id="3-3-the-connection-flow-slides-1819"></a>
### 3.3 The connection flow (slides 18–19)

Server: `create socket, port = x` → `bind` → `listen` → `accept` (**blocks**) → read request → write reply → close connection socket (the welcome socket stays open for the next client).

Client: `create socket` → `connect(host, port)` (three-way handshake) → send request → read reply → close.

**Ports (slide 20):** the server registers at a **well-known, fixed port** (1234 in the example); the client uses **any free local port**. That asymmetry is what makes the server findable without a lookup service — and it is the reason a naming service only needs to know the server's fixed port.

**Blocking behaviour:** `accept()` blocks until a client arrives; `read()` blocks until bytes arrive. A single-threaded server therefore serves one client at a time — the fix is the thread-per-request pattern from chapter 02 (slide 27 starts a `new Thread(request)` per connection).

<a id="3-4-java-essentials-slides-2128"></a>
### 3.4 Java essentials (slides 21–28)

```java
// server
ServerSocket server = new ServerSocket(1234);
while (true) {
    Socket client = server.accept();          // blocks
    new Thread(() -> handle(client)).start(); // concurrent server
}

// client
Socket socket = new Socket("demoserv", 1234);
OutputStream out = socket.getOutputStream();
out.write(bytes);
```

Data travels through streams (`OutputStream` / `InputStream`); text is usually wrapped in `DataOutputStream.writeUTF` or in a `PrintWriter`/`BufferedReader` pair (slides 22–26). This is Exercise 2: a raw HTTP client (`GET /index.html`) and a socket server.

<a id="3-5-client-server-and-tiers-slides-89"></a>
### 3.5 Client/server and tiers (slides 8–9)

Client sends a **request**, server processes it and returns a **response**. The deck also shows the **n-tier** variant: presentation, application logic and data on separate machines. The exam has not asked about tiers; the SOA question (WS 2021/22 Ex 6) is in chapter 01.

---

<a id="4-rpc"></a>
## 4. RPC

<a id="4-1-definition-and-variants-slide-39"></a>
### 4.1 Definition and variants (slide 39)

> Remote procedure calls: **call a procedure in another process** — with distribution transparency. Initially for procedure-oriented languages (C, Pascal); variants for object-oriented languages are **RMI**, and **XML-RPC** exchanges XML messages (SOAP is the heavier relative).

<a id="4-2-the-walkthrough-slides-4041-59"></a>
### 4.2 The walkthrough (slides 40–41, 59)

```
 client code
     │  looks like a local call
     ▼
   stub ──── marshal ────► network ────► skeleton ──── unmarshal ────► server object
     ▲                                                                    │
     └──────────────────── reply: unmarshal ◄────────────────────────────┘
```

1. The client calls a method on the **stub**, which has the same interface as the remote procedure.
2. The stub **marshals** the parameters into a byte stream.
3. The **transport** sends the request (TCP, HTTP, IIOP, JRMP …).
4. The **skeleton** on the server **unmarshals** the bytes and calls the real procedure.
5. The result travels back through skeleton → network → stub → caller.

The stub gives *distribution transparency*: the call looks local, "except their exception handling and timing" (chapter 01, slide 21 — the same caveat applies here).

<a id="4-3-why-marshalling-is-not-trivial-slides-4244"></a>
### 4.3 Why marshalling is not trivial (slides 42–44)

Binary data has **no universal byte order**:

| value `5` as 4 bytes | little endian (x86) | big endian (SPARC, Power) |
|---|---|---|
| byte sequence | `05 00 00 00` | `00 00 00 05` |

Send the bytes of a little-endian machine to a big-endian machine and `5` becomes `83 886 080`. The deck's warning: **swapping all bytes does not help**, because strings would be reversed too (`Hugo` → `oguH`) — the correction is needed **only for numbers**. This is exactly the problem Protocol Buffers, XML-RPC and Java serialization solve for you.

<a id="4-4-call-strategies-slides-4648"></a>
### 4.4 Call strategies (slides 46–48)

| strategy | behaviour | when used |
|---|---|---|
| **synchronous** | caller blocks until the reply arrives | default RPC |
| **asynchronous, no reply (one-way)** | fire and forget | logging, events |
| **deferred synchronous ("future")** | call returns immediately, result collected later | parallel requests |
| **publish/subscribe (callback)** | client registers; server calls back on events | event notification |

<a id="4-5-binding-and-the-bootstrap-problem-slide-67"></a>
### 4.5 Binding and the bootstrap problem (slide 67)

To call a remote object the client needs its **reference**. Getting the reference already requires communication — the *bootstrap problem*. Two solutions in the deck: serialise the stub and transfer it by other means (file, socket, HTTP), or use a **naming service / RMI registry** (`Naming.rebind`, `Naming.lookup`). The full naming treatment is chapter 04.

---

<a id="5-error-semantics-the-guaranteed-4-point-question"></a>
## 5. Error semantics — the guaranteed 4-point question

<a id="5-1-the-four-semantics-slides-4952"></a>
### 5.1 The four semantics (slides 49–52)

RPC can fail through a **lost request**, a **lost reply**, a **server crash** or a **client crash** (slide 49). The four answers:

| semantics | what the client does | what it guarantees | server state required |
|---|---|---|---|
| **maybe** | sends once, does not retry | nothing — the call may or may not have executed | none |
| **at least once** | retries until a reply arrives | executed **at least once**, possibly several times | none (it just executes again) |
| **at most once** | retries, but the server detects duplicates | executed **at most once** | duplicate detection: sequence numbers, reply cache / log |
| **exactly once** | retries with duplicate detection **and** survives crashes | executed exactly once | persistent log **and** a server that does not crash |

The deck's own commentary: maybe is "simple and efficient, no guarantee for success" (information-retrieval systems live with it); at-least-once is "acceptable with idempotent actions"; at-most-once "also for non-idempotent operations" but "no result on server crash"; exactly-once is "wishful thinking?" — possible only if the server never crashes and the reply is eventually delivered, and real solutions need transactions (slides 50–51). Slide 52 adds the trend: implementing them gets progressively harder.

<a id="5-2-what-the-client-can-conclude-per-failure"></a>
### 5.2 What the client can conclude, per failure

| failure | maybe | at least once | at most once |
|---|---|---|---|
| request lost | not executed, client does not know | retry → executed once | retry → executed once |
| reply lost | executed, client does not know | retry → **executed twice** | server sees duplicate → **resends stored reply**, no re-execution |
| server crash | no result | no result | no result (the deck: "no result on server crash") |

**Idempotency is the hinge:** with at-least-once, `getRecord(4101)` is safe, `addRecord(4101, "Appen")` may insert twice.

<a id="5-3-the-sequence-diagram-the-exam-asks-for-ws-2020-21-ex-3a"></a>
### 5.3 The sequence diagram the exam asks for (WS 2020/21 Ex 3a)

Successful call under **at-least-once**:

```
 Client                                   Server
   │                                         │
   │ ──── request(n) ──────────────────────► │
   │                                         │  execute
   │ ◄────────────────────── reply(n) ────── │
   │                                         │
```

Lost reply, same semantics (WS 2020/21 Ex 3b):

```
 Client                                   Server
   │ ──── request(n) ──────────────────────► │
   │                                         │  execute
   │            reply(n)  ✗ lost             │
   │  timeout                                │
   │ ──── request(n) ──────────────────────► │
   │                                         │  execute AGAIN  ← duplicate!
   │ ◄────────────────────── reply(n) ────── │
```

A lost **request** is harmless (the server never executed); a lost **reply** is the dangerous case, because the client cannot distinguish "not executed" from "executed, answer lost".

---

<a id="6-xml-rpc"></a>
## 6. XML-RPC

<a id="6-1-what-it-is-slides-5355"></a>
### 6.1 What it is (slides 53–55)

XML-RPC encodes a procedure call in XML and sends it as an **HTTP POST** with `Content-Type: text/xml` `[spec]`. The deck's summary: much simpler than SOAP, "the specification has just 6 pages", goal = maximal interoperability and easy implementation. (The slide calls XML-RPC the "successor of SOAP"; historically SOAP came later — the deck's point is the simplicity, not the chronology.)

<a id="6-2-a-complete-verified-request-and-response"></a>
### 6.2 A complete, verified request and response

Request for the exam's database server — `getRecord(4101)`:

```xml
<?xml version="1.0"?>
<methodCall>
  <methodName>getRecord</methodName>
  <params>
    <param>
      <value><i4>4101</i4></value>
    </param>
  </params>
</methodCall>
```

Response with the record:

```xml
<?xml version="1.0"?>
<methodResponse>
  <params>
    <param>
      <value><string>Appen</string></value>
    </param>
  </params>
</methodResponse>
```

Every element, in order:

| element | meaning |
|---|---|
| `<methodCall>` | the single root of a request |
| `<methodName>` | the procedure name; identifier characters only `[spec]` |
| `<params>` → `<param>` → `<value>` | zero or more parameters, each wrapped in a `<value>` |
| `<i4>` / `<string>` … | the **type tag inside `<value>`**; no tag means string `[spec]` |
| `<methodResponse>` | the single root of a successful response |
| `<params><param><value>` | exactly one return value |
| `<fault>` | the alternative to `<params>` on error |

![DS3-slide54.png](attachments/DS3-slide54.png)
*Slide 54: the deck's own pair — `getTemperature("Wedel")` returning `<double>20.2</double>`.*

Both documents were checked with `xmllint --noout` — they are well-formed.

<a id="6-3-data-types-slide-56-spec"></a>
### 6.3 Data types (slide 56 + spec)

| XML tag | type | example |
|---|---|---|
| `<i4>` or `<int>` | 4-byte signed integer | `-12` |
| `<boolean>` | 0 false / 1 true | `1` |
| `<string>` | string | `hallo Welt` |
| `<double>` | double-precision float | `-12.214` |
| `<dateTime.iso8601>` | date/time | `20091022T10:00:00` |
| `<base64>` | base64-encoded binary | `eW91IGNhbid0IHJlYWQgdGhpcyE=` |
| `<array><data><value>` | array (elements unnamed, types may mix) | `<value><i4>12</i4></value> …` |
| `<struct><member><name><value>` | structure (members unordered) | `lowerBound = 18` |

![DS3-slide56.png](attachments/DS3-slide56.png)
*Slide 56: the type table — learn the six scalars plus array and struct.*

**No null type** `[spec]`: XML-RPC has no representation for null. **No timezone** `[spec]`: the server must document its assumption. **Struct order is not preserved** `[spec]`: `{a=1,b=2}` equals `{b=2,a=1}`.

<a id="6-4-binary-data"></a>
### 6.4 Binary data

Binary is sent as **base64** inside `<base64>` (slide 56, spec). Verified: `you can't read this!` → `eW91IGNhbid0IHJlYWQgdGhpcyE=`. The encoding costs ~33 % size, and base64 is *the* answer to "can XML-RPC communicate arbitrary binary data?".

<a id="6-5-faults"></a>
### 6.5 Faults

```xml
<?xml version="1.0"?>
<methodResponse>
  <fault>
    <value>
      <struct>
        <member>
          <name>faultCode</name>
          <value><int>4</int></value>
        </member>
        <member>
          <name>faultString</name>
          <value><string>Too many parameters.</string></value>
        </member>
      </struct>
    </value>
  </fault>
</methodResponse>
```

A response contains **either** `<params>` **or** `<fault>`, never both `[spec]`; the fault struct may contain only `faultCode` and `faultString` `[spec]`. There is no global list of fault codes — the server defines them `[spec]`.

<a id="6-6-advantages-and-drawbacks-slide-55-exercise-5"></a>
### 6.6 Advantages and drawbacks (slide 55, Exercise 5)

| advantages | drawbacks |
|---|---|
| simple, 6-page specification | verbose XML, larger than binary |
| human-readable and testable by hand | slower to parse than binary |
| cross-platform, easy to implement | types limited (no null, no references) |
| runs over HTTP (proxies, firewalls) | HTTP adds overhead; only request/response |

Exercise 5 also asks for the difference between **direct XML-RPC** (the XML sent over your own socket) and **XML-RPC over HTTP** (POST with headers, `Content-Type: text/xml`, HTTP status codes): direct is simpler but loses proxying, standard error signalling and framing.

<a id="6-7-error-semantics-of-xml-rpc-ws-2020-21-ex-3f"></a>
### 6.7 Error semantics of XML-RPC (WS 2020/21 Ex 3f)

The protocol itself specifies **no retransmission and no duplicate detection** — the client sends one POST and either receives a response or an HTTP/transport error. Any retry is the application's decision. That makes it **maybe semantics** in the course's classification. The answer is a derivation, not a slide sentence — write it with the reasoning ("no duplicate detection → not at-most-once; no automatic repetition → not at-least-once").

---

<a id="7-json-rpc-2-0-compared-spec"></a>
## 7. JSON-RPC 2.0 compared `[spec]`

Request (verified with `python3 -m json.tool`):

```json
{"jsonrpc": "2.0", "method": "getRecord", "params": [4101], "id": 1}
```

Response:

```json
{"jsonrpc": "2.0", "result": "Appen", "id": 1}
```

Error:

```json
{"jsonrpc": "2.0", "error": {"code": -32601, "message": "Method not found"}, "id": 1}
```

| aspect | XML-RPC | JSON-RPC 2.0 |
|---|---|---|
| transport | HTTP POST (spec) | **transport agnostic** — sockets, HTTP, in-process `[spec]` |
| payload | XML, `text/xml` | JSON |
| request members | `methodCall`, `methodName`, `params` | `jsonrpc`, `method`, `params`, `id` |
| parameter styles | positional only | positional (array) **or named** (object) `[spec]` |
| success | `methodResponse` + `params` | `result` member |
| error | `<fault>` with `faultCode` (int) + `faultString` | `error` object: `code`, `message`, `data` |
| types | i4/int, boolean, string, double, dateTime, base64, array, struct | JSON: string, number, boolean, **null**, object, array |
| null | not supported | supported |
| binary | `<base64>` type | no dedicated type; base64 inside a string by convention |
| batch | no | yes (array of requests) |
| notifications | no | yes — request without `id`, server must not reply `[spec]` |
| version marker | none | `"jsonrpc": "2.0"` always |

Two consequences worth writing in the exam: JSON is smaller and parses faster, but JSON-RPC's flexibility (transport, named parameters, notifications, batches) is a **specification** feature, not an implementation detail.

---

<a id="8-protocol-buffers"></a>
## 8. Protocol Buffers

<a id="8-1-what-it-is-slides-3031-ds03a-34"></a>
### 8.1 What it is (slides 30–31, DS_03a 3–4)

- Google, 2001/2008; solves **serialization/deserialization**.
- "Restriction to essence: 80/20 rule" — only the common cases, not every type system feature.
- Serialisation to a **binary** format.
- Interface described in a `.proto` file (IDL); `protoc` generates code for C++, Java, Python and more.
- At Google: "48.162+ message types, 12.183+ .proto files" (slide 30).

<a id="8-2-the-proto-file-ds03-slides-3134-ds03a-12"></a>
### 8.2 The `.proto` file (DS_03 slides 31–34; DS_03a 12)

proto3 (slide 12 of DS_03a): **no `required`**, `optional` is the default, `syntax = "proto3";`.

```proto
syntax = "proto3";

message SearchRequest {
  string query = 1;
  int32 page_number = 2;
  int32 result_per_page = 3;
}
```

Types available (deck slide 34): scalars `double`, `float`, `int32`, `int64`, `uint32`, `uint64`, `sint32`, `sint64`, `fixed32`, `fixed64`, `sfixed32`, `sfixed64`, `bool`, `string`, `bytes`; enums; nested messages; `repeated` fields; default values; packages.

<a id="8-3-the-drawing-the-2019-20-exam-asks-for"></a>
### 8.3 The drawing the 2019/20 exam asks for

```
  you write:                      protoc generates:            you write:
 ┌──────────────┐    protoc    ┌────────────────────────┐   ┌─────────────────────┐
 │  Search.     │ ───────────► │  SearchRequest.java    │   │ client: build +     │
 │  proto (IDL) │              │  (builder, getters,    │──►│ writeTo(out)        │
 └──────────────┘              │   parseFrom(in),       │   │ server: parseFrom + │
                               │   serialization)       │   │ business logic      │
                               └────────────────────────┘   └─────────────────────┘
                                          wire: binary bytes
```

So: **you specify** the `.proto`; **protoc generates** the message classes and (de)serialisation; **you program** the application logic and the transport (socket, file, HTTP). The exam's phrasing — "what you need to specify, which parts are generated, what you program yourself" — maps exactly onto these three boxes.

<a id="8-4-the-wire-format-ds03a-1320"></a>
### 8.4 The wire format (DS_03a 13–20)

A field is encoded as `tag` + `value`, where

```
tag = (field_number << 3) | wire_type
```

- wire type 0 = varint, 2 = length-delimited (strings, bytes, embedded messages), 1/5 = fixed 32/64 bit `[book for 1 and 5]`.
- `message Test1 { int32 a = 1; }` with `a = 150` encodes as **`08 96 01`** (slide 14):

| byte | bits | meaning |
|---|---|---|
| `08` | `0000 1000` | tag: field number 1, wire type 0 |
| `96` | `1001 0110` | varint continuation, low 7 bits = `001 0110` = 22 |
| `01` | `0000 0001` | last group, value 1 |

Value = 22 + (1 × 128) = **150**. Verified by computation: `150 → 96 01`; `300 → ac 02` (the slide's second varint example).

- **Varints:** numbers use a variable number of bytes; the MSB is 1 on all but the last byte; the remaining 7-bit groups are little-endian (least significant group first) (slide 15).
- **Negative numbers** take too many bytes as varints, so `sint32`/`sint64` use **Zig-Zag** encoding: `(n << 1) ^ (n >> 31)` (slide 19). Verified: `-1 → 1`, `1 → 2`, `-2 → 3`.
- **Strings** are length-delimited: `message Test2 { string b = 2; }` with `b = "testing"` → `12 07 74 65 73 74 69 6e 67` (field 2, wire type 2, length 7, then the bytes).

<a id="8-5-schema-evolution-the-9-point-sub-question"></a>
### 8.5 Schema evolution (the 9-point sub-question)

The rules, mixing the deck (compatibility, unknown fields) with the standard `[book]` specifics:

1. **Field numbers are the identity of a field**, not the name. Never reuse a number for a different meaning — mark removed numbers `reserved`.
2. **Adding a new optional/repeated field is compatible** in both directions: old readers skip it, new readers see the default.
3. **Unknown fields are transmitted** (deck: "transmission of unknown data fields") — an old server can pass through fields it does not understand.
4. **Do not change a field's type incompatibly**; widening between compatible integer types and `string`↔`bytes` (UTF-8) is allowed, changing e.g. `int32` to `string` is not.
5. **Never renumber** and never change the wire type of an existing field.
6. proto3 dropped `required`; `optional` is the default, which removes a whole class of compatibility breakage (DS_03a 11).

The deck's summary of the benefit (its "Advantages of Protocol Buffers" slide, DS_03a 12): speed (binary, "7–10x as fast as JSON"), reliability (tooling, many languages), **changeability** (forward/backward compatibility).

---

<a id="9-publish-subscribe-ws-2021-22-ex-4"></a>
## 9. Publish/subscribe (WS 2021/22 Ex 4)

<a id="9-1-the-pattern-slide-48"></a>
### 9.1 The pattern (slide 48)

```
 Publisher ──publish(event)──► Broker / notification service ──notify──► Subscriber 1
                                        │                                Subscriber 2
                                        └── filter ─────────────────────► Subscriber 3
 Subscriber registers with subscribe(topic/filter) and gets an acknowledgement.
```

The deck draws the callback variant: the client **subscribes**, the server acknowledges and adds it to the subscriber table; on an event the server **publishes** (notifies) and the client acknowledges. Notification can be direct or via a broker, and messages can be filtered.

<a id="9-2-the-4-point-answer-communication-behaviour"></a>
### 9.2 The 4-point answer: communication behaviour

- **Publisher** sends an event to the broker (or directly to subscribers) and does **not wait** for the subscribers to process it — asynchronous, one-to-many.
- **Broker** holds subscriptions (topic or filter), matches each event, delivers it to all matching subscribers, and decouples publisher and subscriber.
- **Subscriber** registers once with `subscribe`, then receives `notify` calls; it may acknowledge.
- **Decoupling:** in **space** (publisher does not know the subscribers' identities) and in **time** (they do not have to be active at the same moment — the broker stores events). `[book rationale — the slide shows the mechanism, not the argument]`

Draw the three boxes, the subscribe arrow and the notify arrows — the point is the indirection through the broker.

---

<a id="10-recurring-exam-questions"></a>
## 10. Recurring exam questions

<a id="q1-please-name-and-explain-the-four-different-kinds-of-error-semantics-that-can-be-distinguished-with-remote-procedure-calls-ws-2019-20-ex-3a-4-points"></a>
### Q1. "Please name and explain the four different kinds of error semantics that can be distinguished with remote procedure calls." — WS 2019/20 Ex 3a (4 points)

> **Answer.** **Maybe:** the request is sent once and not repeated — simple and efficient, but no guarantee whether it executed; acceptable when the client can simply ask again (information retrieval). **At least once:** the client repeats the request until a reply arrives — the operation is executed at least once, possibly several times, because duplicates are not detected; acceptable for idempotent operations. **At most once:** the server detects duplicates (sequence numbers, log files) and does not repeat the operation, only retransmits the stored reply — also usable for non-idempotent operations, but there is no result if the server crashes. **Exactly once:** the operation is executed exactly once — only achievable with a server that does not crash and a persistent log, i.e. with transactions; without that it is "wishful thinking".

<a id="q2-please-draw-a-sequence-diagram-showing-a-successful-rpc-under-at-least-once-semantics-ws-2020-21-ex-3a-2-points"></a>
### Q2. "Please draw a sequence diagram showing a successful RPC under at least once semantics." — WS 2020/21 Ex 3a (2 points)

> **Answer.** Client sends `request(n)`; server executes; server returns `reply(n)`; client continues. Under at-least-once the client would retransmit `request(n)` on timeout — in the successful case no timeout occurs, so exactly one request and one reply appear (diagram in §5.3).

<a id="q3-what-happens-if-the-request-or-the-response-message-gets-lost-at-least-once-semantics-ws-2020-21-ex-3b-2-points"></a>
### Q3. "What happens if the request or the response message gets lost? (at least once semantics)" — WS 2020/21 Ex 3b (2 points)

> **Answer.** Lost **request**: the client times out and retransmits; the server never saw the first one, so it executes once — the result is correct. Lost **reply**: the server has already executed; the client times out and retransmits; the server executes **again**, producing a duplicate execution. At-least-once therefore requires idempotent operations or duplicate suppression at the application level.

<a id="q4-please-describe-how-xml-rpc-encodes-a-remote-procedure-call-especially-the-procedure-to-be-called-and-the-parameters-ws-2020-21-ex-3c-2-points"></a>
### Q4. "Please describe how XML-RPC encodes a remote procedure call, especially the procedure to be called and the parameters." — WS 2020/21 Ex 3c (2 points)

> **Answer.** The call is a single `<methodCall>` document sent as an HTTP POST with `Content-Type: text/xml`. `<methodName>` holds the procedure name; each parameter is a `<param><value>` inside `<params>`, and the type is given by the tag inside `<value>` (`<i4>`, `<string>`, `<double>`, …); without a type tag the value is a string. Example: `<methodName>getRecord</methodName>` with `<value><i4>4101</i4></value>`.

<a id="q5-what-data-types-does-xml-rpc-support-ws-2020-21-ex-3d-2-points-ws-2021-22-ex-5b-2-points"></a>
### Q5. "What data types does XML-RPC support?" — WS 2020/21 Ex 3d (2 points), WS 2021/22 Ex 5b (2 points)

> **Answer.** `i4`/`int` (4-byte signed integer), `boolean` (0/1), `string`, `double`, `dateTime.iso8601`, `base64` for binary, plus the composite `array` (a `<data>` of unnamed values) and `struct` (named members). No null type.

<a id="q6-please-characterise-xml-rpc-s-advantages-and-its-drawbacks-ws-2020-21-ex-3e-2-points"></a>
### Q6. "Please characterise XML-RPC's advantages and its drawbacks." — WS 2020/21 Ex 3e (2 points)

> **Answer.** Advantages: very simple (6-page specification), human-readable, cross-platform, easy to implement and test, runs over HTTP so it passes firewalls and proxies. Drawbacks: verbose XML (larger and slower to parse than binary), limited type system (no null, no object references), only request/response (no notifications or batching).

<a id="q7-what-kind-of-error-semantics-does-xml-rpc-provide-ws-2020-21-ex-3f-2-points"></a>
### Q7. "What kind of error semantics does XML-RPC provide?" — WS 2020/21 Ex 3f (2 points)

> **Answer.** **Maybe semantics.** The protocol specifies no retransmission and no duplicate detection: the client sends one HTTP POST and either gets a response or an error; whether the procedure executed when the reply is lost is unknown. Any retry is left to the application. (Derived answer — the slides do not state it.)

<a id="q8-please-characterize-the-structure-of-xml-rpc-request-and-of-xml-rpc-response-messages-ws-2021-22-ex-5a-4-points"></a>
### Q8. "Please characterize the structure of XML-RPC request and of XML-RPC response messages." — WS 2021/22 Ex 5a (4 points)

> **Answer.** Request: `<methodCall>` with `<methodName>` and optional `<params>`, each `<param>` containing a `<value>` whose inner tag gives the type. Response: `<methodResponse>` containing either `<params><param><value>` (success, exactly one value) or `<fault><value><struct>` with `faultCode` and `faultString` (error) — never both. Transport: HTTP POST, `Content-Type: text/xml`; the response is usually `200 OK` even for a fault.

<a id="q9-can-xml-rpc-communicate-arbitrary-binary-data-if-yes-how-ws-2021-22-ex-5c-2-points"></a>
### Q9. "Can XML-RPC communicate arbitrary binary data? If yes how?" — WS 2021/22 Ex 5c (2 points)

> **Answer.** Yes — base64-encoded inside the `<base64>` type. Example: `you can't read this!` becomes `eW91IGNhbid0IHJlYWQgdGhpcyE=`. The cost is about 33 % more bytes and the need to encode/decode on both sides.

<a id="q10-what-is-the-difference-between-xml-rpc-and-json-rpc-ws-2021-22-ex-5d-2-points"></a>
### Q10. "What is the difference between XML-RPC and JSON-RPC?" — WS 2021/22 Ex 5d (2 points)

> **Answer.** Encoding: XML vs JSON. Transport: XML-RPC is tied to HTTP POST, JSON-RPC 2.0 is transport-agnostic. Types: XML-RPC has explicit tags and no null; JSON-RPC uses JSON types including null. Structure: JSON-RPC has `jsonrpc`/`method`/`params`/`id`, a `result` XOR `error` object, named or positional parameters, notifications (no `id`) and batches; XML-RPC has none of those. JSON is more compact and parses faster.

<a id="q11-please-describe-what-tasks-in-a-remote-communication-protocol-buffers-deals-with-ws-2019-20-ex-3b-1-part-of-9-points"></a>
### Q11. "Please describe what tasks in a remote communication Protocol Buffers deals with." — WS 2019/20 Ex 3b.1 (part of 9 points)

> **Answer.** Serialisation and deserialisation of structured messages: defining the message schema in an IDL (`.proto`), generating the encoder/decoder, and encoding the data into a compact binary format that is language- and platform-independent. It does **not** transport the bytes, address the partner, or implement the call semantics — that stays with the application/protocol.

<a id="q12-what-kind-of-data-structures-does-protocol-buffers-allow-to-handle-ws-2019-20-ex-3b-2"></a>
### Q12. "What kind of data structures does Protocol Buffers allow to handle?" — WS 2019/20 Ex 3b.2

> **Answer.** Scalar types (`double`, `float`, `int32/64`, `uint32/64`, `sint32/64`, `fixed32/64`, `sfixed32/64`, `bool`, `string`, `bytes`), enumerations, nested messages, `repeated` fields (lists), optional fields with default values, and packages/namespaces.

<a id="q13-how-do-you-make-use-of-protocol-buffers-from-a-programming-language-say-java-please-create-a-drawing-ws-2019-20-ex-3b-3"></a>
### Q13. "How do you make use of Protocol Buffers from a programming language, say Java? … Please create a drawing." — WS 2019/20 Ex 3b.3

> **Answer.** Write the `.proto` file; run `protoc --java_out=…` to generate the message classes (builder, getters, `writeTo`, `parseFrom`); in your code, build the message and call the serialisation API, and on the receiving side call `parseFrom`. You program the application logic and the transport; you do not write the encoding. Drawing: `.proto` → `protoc` → generated classes → your client/server code.

<a id="q14-how-does-protocol-buffers-handle-the-evolution-of-message-formats-ws-2019-20-ex-3b-4"></a>
### Q14. "How does Protocol Buffers handle the evolution of message formats?" — WS 2019/20 Ex 3b.4

> **Answer.** By using **field numbers** as the stable identity: new optional fields can be added without breaking old readers, unknown fields are preserved and transmitted, and the encoding is wire-compatible between proto2 and proto3. You must never reuse or renumber a field, and must not change a field's type incompatibly; removed numbers are reserved.

<a id="q15-please-describe-the-communication-behavior-of-client-and-server-for-the-publish-and-subscribe-communication-pattern-ws-2021-22-ex-4-4-points"></a>
### Q15. "Please describe the communication behavior of client and server … for the Publish and Subscribe communication pattern." — WS 2021/22 Ex 4 (4 points)

> **Answer.** See §9.2: subscriber registers with `subscribe`, publisher sends events to the broker, the broker filters and notifies all matching subscribers, subscribers acknowledge. The pattern decouples in space (publisher does not know subscribers) and time (broker buffers events), and is asynchronous.

<a id="q16-one-of-the-communication-protocols-is-protocol-buffers-the-full-9-point-structure"></a>
### Q16. "One of the communication protocols … is Protocol Buffers" — the full 9-point structure

Covered by Q11–Q14; in the exam, answer in that order (tasks → data structures → usage + drawing → evolution) because the points are distributed exactly that way (1 + 2 + 4 + 2).

---

<a id="11-traps-and-true-false-drills"></a>
## 11. Traps and true/false drills

| statement | verdict | why |
|---|---|---|
| XML-RPC can transmit `null`. | **false** | no null type in the specification |
| XML-RPC uses HTTP GET. | **false** | the call is an HTTP **POST** with `text/xml` |
| An XML-RPC response may contain both `<params>` and `<fault>`. | **false** | either one, never both `[spec]` |
| XML-RPC can transmit binary data. | **true** | `<base64>` |
| XML-RPC preserves the order of struct members. | **false** | structs are unordered `[spec]` |
| XML-RPC's fault struct may contain arbitrary members. | **false** | only `faultCode` and `faultString` `[spec]` |
| JSON-RPC 2.0 requires HTTP. | **false** | it is transport-agnostic |
| A JSON-RPC request without `id` is a notification and gets no response. | **true** | `[spec]` |
| At-least-once semantics is safe for non-idempotent operations. | **false** | duplicates can be executed twice |
| At-most-once semantics requires duplicate detection on the server. | **true** | sequence numbers / reply cache |
| Exactly-once is achievable without a persistent log. | **false** | needs a non-crashing server plus transactions/log |
| Protocol Buffers is a text format. | **false** | binary; XML-RPC and JSON-RPC are text |
| In Protocol Buffers, field names are transmitted on the wire. | **false** | only field numbers (tags) and values |
| A deleted Protocol Buffers field number may be reused for a new field. | **false** | old data would be misread — reserve it |
| proto3 still has `required` fields. | **false** | removed in proto3; `optional` is the default |
| Endianness corrupts strings in binary RPC too. | **false** | only multi-byte numbers; strings are byte sequences |
| RPC hides all failures from the caller. | **false** | transparency is limited by exception handling and timing |

---

<a id="12-one-page-recall-sheet"></a>
## 12. One-page recall sheet

- **Why protocols:** bytes alone are ambiguous (`G433` / `LNXI`); a protocol fixes the meaning (slide 10).
- **OSI 7→1:** application, presentation, session, transport, network, data link, physical (slide 5).
- **Encapsulation:** each layer adds/strips its header; HTTP text unchanged end to end.
- **Socket:** door to TCP/UDP; server binds a **fixed port**, client any port; `accept()` blocks; thread per request.
- **RPC chain:** stub → marshal → transport → skeleton → unmarshal → server method → reply.
- **Marshalling hazard:** little vs big endian for numbers; strings unaffected.
- **Call strategies:** synchronous · one-way · deferred synchronous (future) · pub/sub callback.
- **Error semantics:** maybe · at least once · at most once · exactly once; only at-most-once needs server state (duplicate detection); lost reply is the dangerous case.
- **XML-RPC:** HTTP POST, `<methodCall>`/`<methodResponse>`, type tags in `<value>`, 6 scalars + array + struct, base64 for binary, `<fault>` alternative, no null.
- **JSON-RPC 2.0:** transport-agnostic, `jsonrpc/method/params/id`, result XOR error, notifications, batches, JSON types incl. null.
- **Protocol Buffers:** `.proto` IDL → `protoc` → classes → your code; binary `tag = (field<<3)|wire`; varint; zigzag; length-delimited strings; field numbers stable, unknown fields preserved.
- **Pub/sub:** publisher → broker → subscribers; decoupled in time and space; 4-point answer = behaviour + diagram + decoupling.
- **Exam shape:** 12–14 points every year; error semantics (4) and XML-RPC (8–10) are the most repeatable.

---

<a id="13-sources"></a>
## 13. Sources

- Read in full: `DS_03_Communication.pdf` (72 slides), `DS_03a_Protocol-Buffers.pdf` (20 slides), `Exercise_02`–`Exercise_06.pdf`, `XML-RPC-Specification-4p.pdf` `[spec]`, `JSON-RPC-2.0-Specification.pdf` `[spec]`.
- All four exam tasks: WS 2019/20 Ex 3 (13 pts), WS 2020/21 Ex 3 (12 pts), WS 2021/22 Ex 4 (4 pts) and Ex 5 (10 pts).
- Verified by machine: the three XML documents with `xmllint --noout` (well-formed); the JSON request and response with `python3 -m json.tool`; the base64 example with `base64`; the Protocol Buffers varints (150 → `96 01`, 300 → `ac 02`), the tag arithmetic (`0x08`, `0x12`) and Zig-Zag (`-1 → 1`, `1 → 2`, `-2 → 3`) with a Python script.
- `[spec]` marks XML-RPC/JSON-RPC specification content; `[book]` marks standard Distributed Systems knowledge not on the slides (marshalling, binding, the compatibility rules in §8.5).
- **There are no official solutions for this course — all answers are model answers derived from the slides and the specifications.**

---

**Related:** [DS Final Exam – Study Guide](exam-prep.md) · [02. Threads, Processes and Concurrency](02-threads-processes-and-concurrency.md) · [04. Naming and Naming Services](04-naming-and-naming-services.md)
