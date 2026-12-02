> **Scope:** why Erlang exists (Concurrency Oriented Programming); the language — atoms, tuples, lists, strings, binaries, records, funs, pattern matching, guards, `case`/`if`, recursion; processes — `spawn`, pid, `!`, mailbox, selective `receive`, timeouts; the canonical server pattern; links, exit signals, supervision and "let it crash"; distributed Erlang; bit syntax; communication patterns; filters and pipelines.
>
> **Sources:** `DS_05_Erlang.pdf` (27 slides, all read), `DS_06_Erlang_2.pdf` (18 slides, all read), `Exercise_07`–`Exercise_10.pdf`, `bsp.erl`, `ex9.erl`, and all three papers (WS 2019/20 Ex 7, WS 2020/21 Ex 6, WS 2021/22 Ex 7).
>
> **Exam weight:** asked in **3/3** papers — 14, 6 and 6 points. The 6-point versions are pure multiple choice and repeat almost verbatim; the 14-point version is an essay on the server pattern plus supervision.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| Topic | Slides | Exams |
|---|---|---|
| Why Erlang: COP, process creation cost, YAWS | DS_05 3–13 | — |
| Sequential Erlang: factorial, tree, append, sort, funs | DS_05 14–15 | WS 2021/22 Ex 7b (function headers) |
| Processes: spawn, `!`, receive, timeout | DS_05 16–17 | WS 2020/21 Ex 6b–d · WS 2021/22 Ex 7c–e |
| Distribution: spawn on node | DS_05 17 | — |
| Error handling: catch/throw, links, `'EXIT'` | DS_05 18–19 · DS_06 12–16 | WS 2019/20 Ex 7d · MCQ e/f |
| Bit syntax (IP datagram) | DS_05 20 | — |
| Communication patterns: cast, call, callback | DS_05 21–25 | WS 2019/20 Ex 7a |
| Case/if, receive handling, functionals, strings, records | DS_06 3–11 | — |
| Registry (`register`) | DS_06 11 | — |
| Server pattern / state | DS_05 16, 23 · DS_06 11 | WS 2019/20 Ex 7b (5 pts) |
| Data types | DS_05 13–14 · DS_06 8–10 | WS 2019/20 Ex 7c (3 pts) |

> **The one sentence this chapter is built on:** an Erlang process is a value with a mailbox — it owns no shared state, it changes by calling itself with new arguments, and it fails loudly so that a supervisor can restart it.

---

<a id="1-why-erlang-exists-ds05-313"></a>
## 1. Why Erlang exists (DS_05 3–13)

Erlang is a **functional language for high-availability distributed systems**, developed at Ericsson in the late 1980s by Joe Armstrong and others, named after Agner Krarup Erlang (or "Ericsson Language"). It ships with **OTP** (slide 3: "Open Telecommunication Platform" — middleware, framework, standard library, Mnesia) and supports **hot code updates at run time** (slide 3).

**Concurrency Oriented Programming (COP), after Armstrong** — the principles (slide 10):

- processes are completely independent, as if they ran on different machines;
- **no common data**; messages are exchanged as **complete copies**;
- every process has an **unforgeable name** (the pid);
- whoever knows the name can send a message;
- transmission is **"send and pray"** — you send and hope;
- remote processes can be monitored.

The argument for it (slides 5–9): process creation and message passing are far cheaper than OS threads (Armstrong's ring benchmark, red = Erlang, green = Java, blue = C#), and a concurrent web server (YAWS) handled ~80 000 processes where Apache failed around 4 000. "They forgot concurrency" — most languages added it on top instead of designing for it.

**COPL definition (slide 11):** a language is *concurrency oriented* if its processes are really independent, parallelisation scales, distribution does not destroy speed, distribution behaves the same on every OS, and it can handle failure.

**Erlang's properties (slide 13, learn this list):** functional with single-assignment variables · lightweight user-mode processes · asynchronous message exchange (send and pray) · OS independent · language constructs for error handling · lists, tuples, binary data · **dynamic typing** · garbage collector with soft real-time properties · **transparent distribution**.

---

<a id="2-the-language-in-one-table"></a>
## 2. The language in one table

| concept | Erlang syntax | what it replaces in Java/C | one-line example |
|---|---|---|---|
| **atom** | `ok`, `'EXIT'`, `done` | enum constant / `#define` | `stop -> ok` |
| **tuple** | `{ok, Value}`, `{person, donald, duck, 35}` | struct / small record / `Pair` | `{get, self()}` |
| **list** | `[1,2,3]`, `[H\|T]` | `ArrayList` / linked list | `[X \|\| X <- T, X < Pivot]` |
| **string** | `"hello"` = `[104,101,108,108,111]` | `char[]` / `String` | `io:format("~p~n", ["hi"])` |
| **binary** | `<<1,2,3>>`, `<<X:4, Y:4>>` | `byte[]` / `ByteBuffer` | `<<Version:4, HLen:4, Rest/binary>>` |
| **fun** | `fun(X) -> X + 1 end` | lambda / anonymous class | `lists:map(fun(X) -> X*2 end, L)` |
| **pattern match** | `{ok, X} = f()` | assignment + destructuring (Java 21 `instanceof` pattern) | `lookup(K, {K, V, _, _}) -> {ok, V}` |
| **guard** | `when N > 0`, `when is_integer(X)` | `if` at the top of a method / precondition | `fac(N) when N > 0 -> ...` |
| **case** | `case X of ... end` | `switch` / if-else chain | `case N of 1 -> one; _ -> many end` |
| **receive** | `receive Msg -> ... after T -> ... end` | `BlockingQueue.take()` with pattern matching | `receive {counter, C} -> C end` |
| **record** | `#person{name=N}` | POJO / struct | `#person{firstname=donald, age=35}` |
| **process** | `spawn(?MODULE, loop, [0])` | `new Thread(r).start()` | `Pid = spawn(fun() -> loop(0) end)` |
| **send** | `Pid ! Msg` | `queue.put(Msg)` — asynchronous | `Pid ! {get, self()}` |
| **link / monitor** | `link(Pid)`, `spawn_link(F)`, `monitor` | watchdog / supervisor | `process_flag(trap_exit, true)` |
| **module / export** | `-module(m). -export([f/1]).` | package + public API | `-export([start/0, loop/1]).` |

---

<a id="3-intuition-and-analogies"></a>
## 3. Intuition and analogies

| concept | analogy |
|---|---|
| process + mailbox | a person with a private letterbox who only opens the letters they recognise |
| selective receive | reading through the pile until a matching letter appears, leaving the others in the pile |
| send and pray | posting a letter with no tracking number |
| supervision | a manager who does not debug the crashed employee — they restart them |
| "let it crash" | a fuse box: one blown fuse, replace it, do not repair the fuse |
| functional state | a new version of a document per edit, not ink on the same page |
| record | a labelled tuple — a row of boxes with a name tag on the front |
| bit syntax | a stencil over a byte stream that cuts out fields of exactly n bits |

---

<a id="4-sequential-erlang-ds05-1415-ds06-310"></a>
## 4. Sequential Erlang (DS_05 14–15, DS_06 3–10)

<a id="4-1-match-don-t-assign"></a>
### 4.1 Match, don't assign

`=` is a **match**, not an assignment: `X = 5` binds, `5 = X` checks, `{ok, V} = {ok, 42}` destructures. A variable can be bound only once per clause — that is what "single assignment" means (slide 13).

<a id="4-2-functions-clauses-and-guards-slide-14"></a>
### 4.2 Functions: clauses and guards (slide 14)

```erlang
-module(math).
-export([fac/1]).

fac(N) when N > 0 -> N * fac(N-1);
fac(0)            -> 1.
```

Two clauses, separated by `;`, terminated by `.`; the guard `when N > 0` decides which clause matches. Erlang chooses the **first matching clause in source order** — unlike Prolog it does not backtrack.

<a id="4-3-recursion-instead-of-loops"></a>
### 4.3 Recursion instead of loops

```erlang
append([H|T], L) -> [H | append(T, L)];
append([], L)     -> L.

sort([Pivot|T]) ->
    sort([X || X <- T, X < Pivot]) ++ [Pivot] ++
    sort([X || X <- T, X >= Pivot]);
sort([]) -> [].
```

No `for`, no `while` — a list is deconstructed with `[H|T]` and rebuilt. The quicksort is the slide's example (15).

<a id="4-4-functions-are-values-slide-15"></a>
### 4.4 Functions are values (slide 15)

```erlang
Adder = fun(N) -> fun(X) -> X + N end end,
G = Adder(10),
G(5).        % 15
```

<a id="4-5-if-has-no-else-case-has-no-fallthrough-ds06-34"></a>
### 4.5 `if` has no `else`; `case` has no fallthrough (DS_06 3–4)

```erlang
if
    X > 0 -> positive;
    true  -> not_positive      % the "else" is a guard that is always true
end.

case N of
    1     -> one;
    2     -> two;
    _Else -> many              % default by a catch-all pattern
end.
```

<a id="4-6-strings-are-lists-ds06-8"></a>
### 4.6 Strings are lists (DS_06 8)

`"hello"` is `[104,101,108,108,111]`; `$e` is the integer 101; `S ++ S` concatenates. `~w` prints the list of integers, `~p` prints it as a string:

```erlang
io:format("~w~n", [S ++ S]).   % [104,101,108,108,111,104,101,108,108,111]
io:format("~p~n", [S ++ S]).   % "hellohello"
```

<a id="4-7-records-are-tagged-tuples-ds06-10"></a>
### 4.7 Records are tagged tuples (DS_06 10)

```erlang
-record(person, {firstname, name, age}).

P = #person{firstname = donald, name = duck, age = 35},
% is exactly: {person, donald, duck, 35}
#person{name = N} = P.          % pattern match on a field
```

<a id="4-8-functionals-ds06-67"></a>
### 4.8 Functionals (DS_06 6–7)

```erlang
lists:map(fun({_, Second, _}) -> Second end, List),   % extract middle elements
lists:foldl(fun(Element, Acc) -> ... end, 0, String), % fold from the left
lists:foldr(...)                                      % from the right (not tail recursive)
```

---

<a id="5-the-canonical-server-pattern-the-5-point-answer"></a>
## 5. The canonical server pattern — the 5-point answer

This is the module that answers WS 2019/20 Ex 7b, and it is the version I compiled and ran (see §10). Note where the timeout sits: in the **client** function, not in the server loop — a server that times out stops being a server.

```erlang
-module(counter).
-export([start/0, inc/1, get/1, stop/1, loop/1]).

start() ->
    spawn(?MODULE, loop, [0]).          % initialize: spawn the loop with initial state

loop(C) ->
    receive
        inc ->                          % -------- one clause per message type
            loop(C + 1);                % -------- state change = call loop(NewState)
        {get, From} ->
            From ! {counter, C},        % -------- reply to the sender
            loop(C);                    % state unchanged
        stop ->
            ok                          % -------- terminate (return, no loop call)
    end.

inc(Pid) ->
    Pid ! inc,
    ok.

get(Pid) ->
    Pid ! {get, self()},
    receive
        {counter, C} -> C
    after 1000 ->
        timeout
    end.

stop(Pid) ->
    Pid ! stop,
    ok.
```

<a id="5-1-the-four-sub-questions-of-the-exam-answered-on-this-code"></a>
### 5.1 The four sub-questions of the exam, answered on this code

**1. What structure do the functions have?**
Every server has a **start function** (`start/0`) and a **loop function** (`loop/1`). The loop consists of a single `receive` whose branches are the message handlers; every branch either returns (stop) or calls `loop/NewState` again — **tail recursion**, so the loop never grows the stack.

**2. How do they react to incoming messages?**
By **pattern matching** on the message inside `receive`. A message that matches no clause stays in the **mailbox** until a later `receive` (or forever) — the mismatch is not an error by itself.

**3. How does the program handle state changes?**
There are no mutable variables. The state is a **parameter of the loop** (`C`); "changing" it means calling `loop(C + 1)`. The old process continues with the new argument — this is why the pattern is a *process*, not an object.

**4. How is the server initialized and started?**
`start/0` calls `spawn(?MODULE, loop, [InitialState])` — the spawned process begins executing `loop(0)` in its own mailbox. The pid is returned to the caller; `register(Name, Pid)` gives it a global name (DS_06 11):

```erlang
start() -> spawn(?MODULE, loop, [0]).
% register(globalCounter, counter:start()),
% globalCounter ! reset.
```

**Why this is the answer to a 5-point question:** it contains the four things the examiner asks for — the two function roles, the message dispatch, the state-as-argument trick, and the spawn/initialisation step.

<a id="5-2-client-side-the-request-reply-idiom-ds05-2122"></a>
### 5.2 Client side: the request/reply idiom (DS_05 21–22)

```erlang
% call / RPC: send my pid, wait for the tagged reply
A ! {self(), B},
receive {A, Reply} -> Reply end.
```

The reply is matched by the **sender's pid**, so a late reply from an earlier call cannot be mistaken for the current one. For concurrent calls, use a unique `make_ref()` tag instead (DS_05 23–25).

---

<a id="6-processes-mailboxes-timeouts-ds05-16"></a>
## 6. Processes, mailboxes, timeouts (DS_05 16)

- `spawn(Fun)` / `spawn(Module, Function, Args)` creates a process and returns its **pid**.
- `Pid ! Msg` **sends asynchronously**: it returns immediately, the message is copied, and there is no delivery confirmation ("send and pray", slide 10).
- `receive ... end` **blocks** until a matching message is in the mailbox; `receive ... after Ms -> ... end` adds a timeout.
- `after 0` checks the mailbox without waiting; `after infinity` is the default (no timeout) (DS_06 5).
- `timer:sleep(Ms)` is an alternative when you just want to wait.

**Selective receive** is the subtle part: the mailbox is scanned **in arrival order for the first message that matches any clause**. Non-matching messages remain queued — which is why a missing clause is a memory leak, not an exception, and why the deck's "log unexpected messages" pattern exists (DS_06 5):

```erlang
receive
    expectedMsg1 -> action1;
    ...
    Unexpected -> error_logger:error_report("unexpected msg: ~p~n", [Unexpected])
end.
```

---

<a id="7-supervision-and-fault-tolerance-ds05-1819-ds06-1217"></a>
## 7. Supervision and fault tolerance (DS_05 18–19, DS_06 12–17)

<a id="7-1-links-and-exit-signals"></a>
### 7.1 Links and exit signals

`link(Pid)` connects two processes **bidirectionally**. When one dies, an **exit signal** is sent to every process in its link set (DS_06 12). A process that is **not** trapping exits dies too when it receives a non-normal signal; a process that is trapping (`process_flag(trap_exit, true)`) receives the signal as an ordinary message:

```
{'EXIT', Pid, Why}
```

![DS5b-slide12.png](attachments/DS5b-slide12.png)
*DS_06 slide 12: A is linked to B and traps exits; B dies; A receives `{'EXIT', B, Why}`.*

<a id="7-2-the-exit-signal-table-ds06-15-reproduce-it"></a>
### 7.2 The exit-signal table (DS_06 15 — reproduce it)

| trap_exit | exit signal | action |
|---|---|---|
| true | `kill` | **die** — exit signal `killed` to the link set |
| true | X | `{'EXIT', Pid, X}` into the mailbox |
| false | `normal` | continue — the signal vanishes |
| false | `kill` | **die** — exit signal `killed` to the link set |
| false | X | **die** — exit signal X to the link set |

Two exam-relevant footnotes on the slide: `kill` is for **misguided processes**, and **`kill` is not transitive**.

![DS5b-slide15.png](attachments/DS5b-slide15.png)
*DS_06 slide 15: the trap_exit/exit-signal table.*

<a id="7-3-link-vs-monitor-book"></a>
### 7.3 `link` vs `monitor` `[book]`

| | link | monitor |
|---|---|---|
| direction | bidirectional | unidirectional (the monitor watches) |
| effect on death | propagates an exit signal (can kill the watcher) | delivers `{'DOWN', Ref, process, Pid, Reason}` |
| used for | coupling lifetimes, supervision | observing without being killed |

The deck mentions monitors only in passing; the distinction is standard OTP knowledge.

<a id="7-4-why-let-it-crash-works"></a>
### 7.4 Why "let it crash" works

Instead of defensive code everywhere, a process is allowed to die on an unexpected state, and a **supervisor** restarts it from a known-good initial state. The restarted process has no corrupted state to reason about — the failure is isolated by the link/monitor boundary. The deck's `on_exit` example (DS_06 13) is a one-process supervisor:

```erlang
on_exit(Pid, Fun) ->
    spawn(fun() ->
        process_flag(trap_exit, true),
        link(Pid),
        receive
            {'EXIT', Pid, Why} -> Fun(Why)
        end
    end).
```

And the keep-alive loop (DS_06 17):

```erlang
keep_alive(Name, Fun) ->
    register(Name, Pid = spawn(Fun)),
    on_exit(Pid, fun(_Why) -> keep_alive(Name, Fun) end).
```

The slide itself warns: **attention, race condition** — between `spawn` and `register`, or between death and re-registration, another process may see the name missing.

<a id="7-5-the-2-point-exam-answer-ws-2019-20-ex-7d"></a>
### 7.5 The 2-point exam answer (WS 2019/20 Ex 7d)

> **Answer.** Processes are linked with `link/1` or `spawn_link/1`. If a linked process dies, an exit signal is sent to the other process; a supervisor sets `process_flag(trap_exit, true)` so that the signal becomes the message `{'EXIT', Pid, Why}` instead of killing it. On receiving that message the supervisor restarts the child, typically with the same function and a fresh state (`on_exit`, `keep_alive`). This isolates errors: the failed process is replaced instead of corrupting shared state.

---

<a id="8-distributed-erlang-and-bit-syntax"></a>
## 8. Distributed Erlang and bit syntax

<a id="8-1-distribution-ds05-17"></a>
### 8.1 Distribution (DS_05 17)

The deck's pseudo-code:

```erlang
Pid = spawn(Fun@Node),   % spawn a process on another node
alive(Node) / not_alive(Node)
```

`[book]` — the real API behind this: nodes are started with `-name`/`-sname`, connected with `net_adm:ping(Node)` (returns `pong`/`pang`), listed with `nodes()`, and a process is spawned remotely with `spawn(Node, Fun)` or `spawn(Node, Module, Function, Args)`. Message sending to a remote pid is the same `!` — that is what "transparent distribution" (slide 13) means.

<a id="8-2-bit-syntax-ds05-20"></a>
### 8.2 Bit syntax (DS_05 20)

```erlang
-define(IP_VERSION, 4).
-define(IP_MIN_HDR_LEN, 5).

DgramSize = size(Dgram),
case Dgram of
    <<?IP_VERSION:4, HLen:4,
      SrvcType:8, TotLen:16, ID:16, Flgs:3,
      FragOff:13, TTL:8, Proto:8, HdrChkSum:16,
      SrcIP:32, DestIP:32, Body/binary>> when
        HLen >= 5, 4*HLen =< DgramSize ->
        OptsLen = 4*(HLen - ?IP_MIN_HDR_LEN),
        <<Opts:OptsLen/binary, Data/binary>> = Body,
        ...
end.
```

`X:N` takes the next **N bits** into `X`; `/binary` takes the rest as a byte-aligned binary. This is how Erlang parses an IPv4 header without a byte-offset library — the fields are 4, 4, 8, 16, 16, 3, 13, 8, 8, 16, 32, 32 bits.

---

<a id="9-communication-patterns-ds05-2125"></a>
## 9. Communication patterns (DS_05 21–25)

| pattern | code | meaning |
|---|---|---|
| **cast** | `A ! B` | fire and forget |
| **event** | `receive A -> A end` | wait for any message |
| **call (RPC)** | `A ! {self(), B}, receive {A, Reply} -> Reply end` | request/reply |
| **callback** | `receive {From, A} -> From ! F(A) end` | the receiver answers with a computed value |
| **parallel RPC** | spawn one worker per target, collect by `make_ref()` tags | several calls in flight |
| **universal server** | `server(Fun, Data)` with `{new_fun, F}` and `{rpc, From, Tag, Q}` | hot code swapping (slide 23) |

![DS5-slide23.png](attachments/DS5-slide23.png)
*DS_05 slide 23: the universal server — `Fun` and `Data` are replaced by a message, which is the purest form of "state as arguments".*

**The encapsulation question (slide 25):** do **not** hide the message exchange inside a function if you want parallel RPCs — a blocking `rpc/2` serialises them, while an explicit send plus a separate collection step allows several outstanding calls.

---

<a id="10-worked-code-executed"></a>
## 10. Worked code — executed

All modules below were compiled with `erlc` and run on **Erlang/OTP 29** on this machine. Output is pasted verbatim.

<a id="a-counter-server"></a>
### (a) Counter server

The module is the one in §5. Interaction:

```erlang
C = counter:start(),
counter:inc(C), counter:inc(C), counter:inc(C),
counter:get(C).
```

```
(a) counter after 3 inc = 3
```

<a id="b-supervisor-that-restarts-it"></a>
### (b) Supervisor that restarts it

```erlang
-module(sup).
-export([start/0, inc/1, get/1, crash/1, stop/1, loop/1]).

start() ->
    spawn(fun() -> init() end).

init() ->
    process_flag(trap_exit, true),
    Pid = spawn_link(fun() -> counter:loop(0) end),
    loop(Pid).

loop(Pid) ->
    receive
        {inc, _From} ->
            Pid ! inc,
            loop(Pid);
        {get, From} ->
            From ! {sup, counter:get(Pid)},
            loop(Pid);
        crash ->
            exit(Pid, kill),
            loop(Pid);
        {'EXIT', Pid, Why} ->
            io:format("supervisor: child died with ~p, restarting~n", [Why]),
            New = spawn_link(fun() -> counter:loop(0) end),
            loop(New);
        stop ->
            exit(Pid, kill),
            ok
    end.

inc(Sup)   -> Sup ! {inc, self()}, ok.
get(Sup)   -> Sup ! {get, self()},
              receive {sup, V} -> V after 1000 -> timeout end.
crash(Sup) -> Sup ! crash, ok.
stop(Sup)  -> Sup ! stop, ok.
```

Run: two increments, then kill the child, then read again:

```
(b) supervised counter after 2 inc = 2
supervisor: child died with killed, restarting
(b) after crash + restart = 0
```

The counter is back at **0** — the crash was not repaired, the process was replaced. That is the whole idea in one line of output.

<a id="c-a-filter-pipeline-in-the-style-of-exercise-9"></a>
### (c) A filter pipeline in the style of Exercise 9

```erlang
-module(filter).
-export([echo/0, loop/3, start/1, demo/0]).

echo() ->
    receive
        stop -> ok;
        Msg -> io:format("echo: ~p~n", [Msg]), echo()
    end.

start(N) ->
    Echo = spawn(?MODULE, echo, []),
    F = spawn(?MODULE, loop, [N, Echo, 0]),
    {F, Echo}.

loop(N, Target, Count) ->
    receive
        {set_sender, Pid} ->
            loop(N, Pid, Count);
        {filter, Msg} ->
            C1 = Count + 1,
            case C1 rem N of
                0 -> Target ! {filter, Msg};
                _ -> ok
            end,
            loop(N, Target, C1);
        stop ->
            ok
    end.

demo() ->
    {F2, Echo} = start(2),
    [F2 ! {filter, I} || I <- [1, 2, 3, 4, 5]],
    timer:sleep(100),
    F2 ! stop,
    Echo ! stop,
    ok.
```

Output for `N = 2` and messages 1…5:

```
(c) filter N=2 on messages 1..5
echo: {filter,2}
echo: {filter,4}
```

The filter keeps its position in the stream as the `Count` argument — the same state-as-argument pattern as the counter. Exercise 9 asks for exactly this (`P2`, `{filter, Msg}`, and the configure message printed as `{set sender, Pid}` in the sheet, implemented here as `{set_sender, Pid}`); the file `ex9.erl` in the folder is only the echo test harness, with `P2 = Echo` and no filtering logic.

---

<a id="11-the-multiple-choice-bank-12-statements"></a>
## 11. The multiple-choice bank (12 statements)

The two 6-point papers overlap heavily: **a, c and d are identical**, b/c (process identity) and e/f (supervision) test the same fact in different words, and only two items are unique — the **atom** definition (WS 2020/21 f) and **function headers with patterns** (WS 2021/22 b). Learn all twelve.

<a id="ws-2020-21-ex-6-6-1-point"></a>
### WS 2020/21 Ex 6 (6 × 1 point)

| # | question | options (✓ = correct) | why |
|---|---|---|---|
| a | How can Erlang be characterized? | numeric imperative · query language · object-oriented strongly typed · **✓ functional, dynamically typed** | slide 13: functional, dynamic typing |
| b | How is an Erlang process identified? | unique name · **✓ PID** · recieve expression [sic] · mailbox address | `spawn` returns a pid |
| c | Erlang processes send messages … | synchronously · at-least-once · **✓ asynchronously with send and pray** · shared memory | slide 10 |
| d | Erlang processes receive messages … | **✓ through their mailbox using pattern matching** · rendezvous · topic channels · shared memory | `receive` matches in the mailbox |
| e | How is supervision established? | arithmetic · inspecting variables · rpc · **✓ linking with `link`/`spawn_link`** | DS_06 12–16 |
| f | What is the Erlang data type atom? | atomic transactions · **✓ set of symbolic values used to identify message types** · nuclear control type · ATOM editor type | atoms are constants like `ok`, `stop` |

<a id="ws-2021-22-ex-7-6-1-point"></a>
### WS 2021/22 Ex 7 (6 × 1 point)

| # | question | options (✓ = correct) | why |
|---|---|---|---|
| a | How can Erlang be characterized? | numeric imperative · query language · object-oriented strongly typed · **✓ functional, dynamically typed** | identical to 2020/21 |
| b | Erlang function definitions … | WHILE loops · **✓ may have several function headers with patterns** · must be recursive · no side effects | `fac(0)` and `fac(N) when N>0` are two headers; Erlang functions *can* have side effects (send, io) |
| c | What is an Erlang PID? | program identifier · PID controller · **✓ process identifier** · mailbox address | `spawn` returns it |
| d | Erlang processes send messages … | synchronously · at-least-once · **✓ asynchronously with send and pray** · shared memory | same as 2020/21 |
| e | Erlang processes receive messages … | **✓ through their mailbox using pattern matching** · rendezvous · topic channels · shared memory | same as 2020/21 |
| f | How do system processes exercise supervision? They … | heartbeat · inspect variables · query children · **✓ receive messages when a linked process dies** | `{'EXIT', Pid, Why}` |

**Say this in the exam:** "ten of the twelve statements test the same facts in both papers, so the answer set is almost fixed" — true for the three papers we have.

---

<a id="12-the-essay-answers-ws-2019-20-ex-7-14-points"></a>
## 12. The essay answers — WS 2019/20 Ex 7 (14 points)

<a id="a-characterize-the-method-how-messages-are-exchanged-between-erlang-processes-4-points"></a>
### (a) "Characterize the method how messages are exchanged between Erlang processes." (4 points)

> **Answer.** Sending is **asynchronous**: `Pid ! Msg` copies the message into the receiver's **mailbox** and returns immediately — "send and pray", with no delivery guarantee and no shared memory. The receiver is identified by its **pid**, which the sender must know. Receiving is **selective**: `receive` scans the mailbox in arrival order and executes the first clause whose **pattern** matches; non-matching messages stay queued. A receive can have a timeout (`after Ms -> ...`), and an empty mailbox blocks. Replies are correlated either by the sender's pid (`{self(), Request}`) or by a unique `make_ref()` tag.

<a id="b-describe-the-typical-program-structure-used-to-define-a-server-in-erlang-5-points"></a>
### (b) "Describe the typical program structure used to define a server in Erlang." (5 points)

> **Answer.** (1) **Structure:** a module with `start/N` and a `loop/N`; the loop is one `receive` with one clause per message type, each clause ending in `loop(NewState)` (tail recursion) or `ok` for stop. (2) **Reacting to messages:** by pattern matching in `receive`, with guards where needed; unknown messages stay in the mailbox. (3) **State changes:** the state is an argument of the loop — "changing" it means calling `loop(NewState)`; there are no mutable variables. (4) **Initialisation:** `start/N` calls `spawn(?MODULE, loop, [InitialState])`, optionally followed by `register(Name, Pid)`; the pid is returned to the caller.

<a id="c-erlang-is-a-dynamically-typed-language-and-supports-numerous-data-types-please-name-at-least-three-of-them-3-points"></a>
### (c) "Erlang is a dynamically typed language and supports numerous data types. Please name at least three of them." (3 points)

> **Answer.** Atoms (`ok`, `stop`), integers and floats, tuples (`{ok, 42}`), lists (`[1,2,3]`), strings (lists of character codes, `"hello"` = `[104,101,108,108,111]`), binaries (`<<1,2,3>>`), pids, funs, records (tagged tuples), maps `[book]`.

<a id="d-describe-how-fault-tolerant-programs-can-be-produced-by-supervising-processes-2-points"></a>
### (d) "Describe how fault tolerant programs can be produced by supervising processes." (2 points)

> **Answer.** Link the worker to a supervisor (`spawn_link` / `link`). When the worker dies, an exit signal reaches the supervisor; with `process_flag(trap_exit, true)` it arrives as `{'EXIT', Pid, Why}` instead of killing the supervisor. The supervisor then restarts the worker with its initial state (`on_exit`, `keep_alive`). Errors are isolated and the system recovers without shared-state corruption — "let it crash".

---

<a id="13-recurring-exam-questions-verbatim-with-points"></a>
## 13. Recurring exam questions (verbatim, with points)

| paper | task | points |
|---|---|---:|
| WS 2019/20 | Ex 7: "Exercise 7: Erlang" — a) characterize message exchange (4), b) typical server program structure + four sub-questions (5), c) name at least three data types (3), d) fault tolerance by supervision (2) | 14 |
| WS 2020/21 | Ex 6: "Please mark the correct answers" — a–f, one point each (see §11) | 6 |
| WS 2021/22 | Ex 7: "Please mark the correct answers" — a–f, one point each (see §11) | 6 |

Model answers: §12 for the essay, §11 for the MCQ. The MCQ answers are not repeated here on purpose — one place per fact.

---

<a id="14-traps-and-true-false-drills"></a>
## 14. Traps and true/false drills

| statement | verdict | why |
|---|---|---|
| Erlang variables can be reassigned with `=`. | **false** | single assignment; `=` matches and binds once |
| `!` waits for the receiver to process the message. | **false** | asynchronous, send and pray |
| Messages are passed by reference. | **false** | complete copies (slide 10) |
| `receive` takes the first message in the mailbox, whatever it is. | **false** | it takes the first **matching** message; others stay |
| A message that matches no clause is discarded. | **false** | it stays in the mailbox |
| `receive` without `after` waits forever. | **true** | default timeout is `infinity` |
| `if` needs an `else` branch. | **false** | the last guard is `true -> ...` |
| Erlang strings are arrays of characters. | **false** | they are lists of integer character codes |
| A record is a map. | **false** | a record is a tagged tuple |
| A process that ends normally sends the reason `normal`. | **true** | slide 14 (DS_06) |
| With `trap_exit` set to `true`, `exit(Pid, kill)` can be trapped. | **false** | `kill` still kills; it is not a normal exit signal |
| A normal process that receives a non-normal exit signal dies. | **true** | only system processes survive it |
| `link` is unidirectional. | **false** | links are bidirectional; monitors are one-way |
| Erlang processes are operating-system threads. | **false** | lightweight user-mode processes |
| A supervisor repairs the crashed state. | **false** | it restarts the process with a fresh state |

---

<a id="15-one-page-recall-sheet"></a>
## 15. One-page recall sheet

- **Erlang:** functional, single assignment, dynamic typing, lightweight processes, send and pray, hot code swap, OTP (slides 3, 13).
- **COP:** no shared data, copies, unforgeable pids, monitorable (slide 10).
- **Table:** atom · tuple · list · string = list of ints · binary · fun · match · guard · case · receive · record = tagged tuple.
- **Server pattern:** `start/N` → `spawn(?MODULE, loop, [Init])`; `loop(State)` → `receive` clauses → `loop(NewState)`; `stop -> ok`; reply `From ! {tag, Value}`.
- **Messages:** `Pid ! Msg` asynchronous; `receive` selective; `after` timeout; `after 0` poll; `after infinity` default.
- **Links:** `link`, `spawn_link`; exit signal; `trap_exit` table; `{'EXIT', Pid, Why}`; `kill` cannot be trapped and is not transitive.
- **Supervision:** on_exit / keep_alive, restart with fresh state, "let it crash"; race condition on re-register (slide 17).
- **Distribution:** `spawn(Node, Fun)`, `net_adm:ping`, `nodes()` `[book]`; same `!` across nodes.
- **Bit syntax:** `<<V:4, H:4, Rest/binary>>` — fields in bits.
- **Exam:** 14-point essay = (a) messages, (b) server structure, (c) data types, (d) supervision; 6-point MCQ = the twelve statements in §11.

---

<a id="16-sources"></a>
## 16. Sources

- Read in full: `DS_05_Erlang.pdf` (27 slides), `DS_06_Erlang_2.pdf` (18 slides), `Exercise_07`–`Exercise_10.pdf`, `bsp.erl`, `ex9.erl`.
- All three papers: WS 2019/20 Ex 7 (14 pts), WS 2020/21 Ex 6 (6 pts), WS 2021/22 Ex 7 (6 pts). The MCQ options are transcribed and compacted into the tables; the paper's own typo "recieve" is kept and marked `[sic]`.
- **Code executed:** Erlang/OTP 29 on this machine — `counter.erl`, `sup.erl`, `filter.erl`, `demo.erl` compiled with `erlc` and run with `erl -noshell`. The four output lines quoted in §10 are real; nothing was simulated.
- `[book]`: the real distributed-Erlang API (`net_adm:ping`, `nodes`, `spawn/2`), the link-vs-monitor distinction, and maps as a data type.
- Slides embedded: DS_05 23 (universal server), DS_06 12 (exit signals), DS_06 15 (trap_exit table) — saved as `DS5b-slide12.png` / `DS5b-slide15.png` so they do not collide with the chapter-06 images.
- **There are no official solutions for this course — all answers are model answers derived from the slides and from executed code.**

---

**Related:** [DS Final Exam – Study Guide](exam-prep.md) · [04. Naming and Naming Services](04-naming-and-naming-services.md) · [06. Synchronisation and Clocks](06-synchronisation-and-clocks.md)
