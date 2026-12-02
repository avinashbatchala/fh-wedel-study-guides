> **Scope:** propositional and predicate logic as the basis, the goal and limits of logic programming, Horn clauses, Prolog syntax and operators, facts/rules/queries, unification, resolution, backtracking, recursion and infinite loops, formula conversion, query tracing.
>
> **Sources:** `AI2.pdf` (19 slides), `AAI2.pdf` (WS 2024 variant, 2 extra slides), `AISummary_1.pdf` (chapter 2), exam papers 2015–2026 (18 different Prolog questions).
>
> **Exam weight:** task 1 or task 2 of Part 1, 2–8 points — it appeared in every exam since 2015. Two question families dominate: **(A) formula ↔ Prolog / Horn clauses** and **(B) trace this query through this knowledge base**.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| Topic | Slides | Exams |
|---|---|---|
| Why Prolog, AI vs. algorithmics | AI2 1–2, AAI2 1–3 | 2019SS, 2025SS |
| Logic basis: propositional/predicate logic, decidability | AI2 13–17 | 2016, 2017, 2019SS, 2022SS, 2023SS, 2023WS, 2024WS |
| Syntax: terms, operators, facts/rules/queries | AI2 4–7 | 2024SS |
| Interpreter: unification, order, backtracking | AI2 8–10 | 2015, 2018, 2019WS, 2020WS, 2021WS, 2025SS, 2026SS |
| Horn clauses, expressiveness | AI2 18 | 2016, 2017, 2019SS, 2021SS, 2022SS, 2022WS, 2023SS, 2023WS, 2025WS |
| Negation, recursion, infinite loops | AI2 9, 12 | 2021WS, 2026SS |
| 8 queens as a Prolog program | AI2 12 | (as CSP in ch. 03) |

---

<a id="1-why-prolog-is-in-this-course"></a>
## 1. Why Prolog is in this course

The lecture is blunt about it (AI2 slide 2): **not** because Prolog builds good large expert systems, **not** because it is used in industry (it is not), **not** because it is modern (it is ancient). It is here because:

- it makes **how an expert system works** tangible — knowledge base + inference engine + dialog, with nothing else in between;
- the classic AI toy problems (family relations, 8 queens, planning) are 10 lines of Prolog;
- it is an excellent exercise in **formal logic** and in **recursive formulation**.

The WS 2024 version adds the framing (AAI2 slides 2–3):

| AI | Algorithmics |
|---|---|
| flexible solutions | exact solutions |
| human-customer-oriented solutions | efficient solutions |

> "This need not be contradictory!" — but there is a real trade-off: **generality vs. efficiency**. Mathematical logic is the most general description language for data and processes, which is exactly why traditional AI implementations used logic — and exactly why they were slow.

**Intuition.** Logic programming is the purest form of the ch. 01 idea "separate knowledge from control": you write *what* is true, the machine decides *how* to search.

**Analogy.** You give a lawyer the entire law book and the claim; you do not give her a procedure. She searches for a derivation. Prolog is that lawyer — brilliant on small cases, hopeless on a 4000-page book.

---

<a id="2-the-logic-underneath-and-why-it-cannot-work-in-general"></a>
## 2. The logic underneath (and why it cannot work in general)

<a id="2-1-three-tasks-in-increasing-difficulty-ai2-slide-14"></a>
### 2.1 Three tasks, in increasing difficulty (AI2 slide 14)

Given a set $\mathcal{F}$ of formulae:

1. **Construction task** (original goal): determine **all** formulae derivable from $\mathcal{F}$.
2. **Verification task**: given a new formula $F$, decide whether $F$ is derivable from $\mathcal{F}$.
3. Equivalent formulations: is $\{\neg F\}\cup\mathcal{F}$ contradictory? Is $\mathcal{F}$ contradictory? Is $\mathcal{F}$ **satisfiable**?

> **Definition.** A formula is **satisfiable** if some instantiation of its variables (an assignment of values to all literals / free variables, consistently) makes it evaluate to *true*.

**Resolution** is the proof rule that mechanically derives a contradiction: from clauses it produces the **empty clause**, which is unsatisfiable — hence the original set plus the negated claim was contradictory, hence the claim follows. Prolog implements resolution restricted to Horn clauses, with **unification** as the matching step instead of blind instantiation.

<a id="2-2-the-decidability-ladder-learn-this-table-several-exams-are-just-this-table"></a>
### 2.2 The decidability ladder (learn this table — several exams are just this table)

| Logic | Satisfiability | Why |
|---|---|---|
| **Propositional logic** | **Decidable**, but **NP-complete** | finitely many truth assignments, so brute force terminates — $2^n$, no better algorithm known |
| **First-order predicate logic** | **Undecidable** | arbitrary domains ⇒ no algorithm can ever decide it for all formulae (Church–Turing) |
| **Horn clause fragment of predicate logic** | **Decidable, and Prolog decides it in finite time** | the Horn calculus is complete; runtime may still be "very long" |

**Intuition of the ladder.** Propositional logic is a finite check — slow but guaranteed. Predicate logic quantifies over infinite domains, so a proof may need infinitely many steps. Prolog buys termination by giving up generality.

**Analogy.** Propositional logic = testing every key on a finite key ring. Predicate logic = "find any key in the universe that fits". Horn clauses = "only these three key shapes exist; try them in a fixed order".

<a id="2-3-predicate-logic-in-one-box-ai2-slide-16"></a>
### 2.3 Predicate logic in one box (AI2 slide 16)

Predicate logic extends propositional logic by

- **predicates** — propositions depending on $k$ variables ($k$-ary);
- **variables** — take values from an arbitrary domain (unlike propositional literals: true/false);
- **functions** — unique value per argument tuple; 0-ary functions are **constants**;
- **quantifiers** — $\exists$ and $\forall$, applied to variables only (otherwise not first order).

**Where the undecidability comes from:** the *variables* (arbitrary domain), i.e. the quantifiers. Functions alone are harmless: existential quantifiers can be removed by **Skolem normal form**. That is why Prolog drops the quantifiers and keeps variables implicitly universally quantified over the Herbrand universe.

<a id="2-4-what-prolog-gives-up-ai2-slide-18"></a>
### 2.4 What Prolog gives up (AI2 slide 18)

Prolog does **not** accept arbitrary predicate formulae:

- no quantifiers (all variables are implicitly $\forall$-quantified; $\exists$ only via Skolem constants/functions in facts);
- the formula set is in **CNF** and every clause must be a **Horn clause**.

> **Definition (Horn clause).** A clause $\neg p \lor \neg q \lor \dots \lor \neg r \lor x$ with **at most one positive literal**.
> Rule notation: $p \land q \land \dots \land r \to x$, i.e. in Prolog `x :- p, q, ..., r.`
> The premise contains **only positive literals** (a conjunction). A clause with no positive literal (e.g. $\neg a$) is also a Horn clause but can only be asserted indirectly via negation as failure; a clause with two positive literals ($a \lor b$) is **not** Horn.

> **Completeness of the Horn clause calculus.** For any set of old Horn clauses and a new Horn clause, Prolog decides after finite time whether the new clause follows. ("Finite time" includes "very long".)

![AI2-slide18.png](attachments/AI2-slide18.png)

**Intuition.** A Horn clause is a one-way street: many conditions can jointly imply *one* conclusion, but you can never state "either A or B" as a fact. Disjunction is only available as *several rules with the same head*.

**Analogy.** Rules of a bureaucracy: one form is valid if all boxes are ticked (conjunction in the premise), and one outcome per rule. "Either the stamp or the signature suffices" cannot be written as one rule — you must write two rules.

---

<a id="3-prolog-syntax-ai2-slides-47-the-exam-relevant-subset"></a>
## 3. Prolog syntax (AI2 slides 4–7) — the exam-relevant subset

<a id="3-1-terms"></a>
### 3.1 Terms

| Kind | Written as | Example |
|---|---|---|
| Number | `1`, `1.0` (integer ≠ real, `1 ≠ 1.0`) | `42` |
| Atom | starts with a **lower-case** letter | `anna`, `married` |
| Variable | starts with a **capital** letter, or `_` | `X`, `_Y`, `_` (anonymous) |
| List | `[]` or `[term \| list]`; short `[1,2,3]` = `[1\|[2\|[3\|[]]]]` | `[X/Y \| Others]` |
| Term / structure | `atom(term)`, `atom(term,term)`, … | `father(erwin,kuno)` |
| Predicate | a term of the form atom(…); two predicates are equal iff **same name and same arity** | `brother/2` ≠ `brother/3` |

<a id="3-2-operators-exactly-as-on-slide-5-the-2024-ss-question-is-about-the-first-row"></a>
### 3.2 Operators (exactly as on slide 5 — the `2024 SS` question is about the first row)

| Prolog | Logic | Meaning |
|---|---|---|
| `a , b` | $a \land b$ | conjunction |
| `a :- b` | $b \to a$ | **implication, reversed** — "a if b" |
| `a = b` | $b \leftrightarrow a$ | equivalence, in practice **unification** |
| `a \= b` | $b \not\leftrightarrow a$ | anti-equivalence (exclusive or); in practice "cannot be unified" |
| `\+ a` / `not a` | $\neg a$ | negation as failure (§6) |
| `X is Expr` | — | evaluate arithmetic and assign |
| `<`, `=<`, `>`, `>=`, `=:=`, `=\=` | — | arithmetic comparison **with evaluation** |

**Arithmetic is never evaluated automatically** (slide 6): `X = 1+2` binds $X$ to the *term* `1+2`; `X is 1+2` binds $X$ to `3`. And `1 =:= 1.0` is true, `1 = 1.0` is false (different terms).

**`:-` vs. `:=`** (asked in SS 2024 — a favourite because students mix them up):

| | Prolog `:-` | Pascal `:=` |
|---|---|---|
| Meaning | logical **implication** (body → head) | **assignment** |
| Left side | a predicate (head of a rule) | a variable |
| Right side | conjunction of predicates (subgoals) | an expression that is evaluated |
| Effect | declares a rule; computes nothing | stores a value in the variable |

<a id="3-3-knowledge-as-clauses-slide-7"></a>
### 3.3 Knowledge as clauses (slide 7)

![AI2-slide07.png](attachments/AI2-slide07.png)

```prolog
father(erwin,kuno).                          % fact: assumed true
grandfather(X,Y) :- father(X,Z), father(Z,Y). % rule: head true if body true
?- grandfather(erwin,W).                     % query
```

- **Fact**: `predicate.` — asserted true.
- **Rule**: `head :- body.` — the head is true *if* the body can be shown true. Several rules may share a head (that is the only way to express a disjunction).
- **Query**: `?- conjunction.` — the answer is `yes` plus the bindings, or `no`.

> **Critical semantic point (slide 8, and the answer to several exams):** `no` means **"cannot be derived from this knowledge base"**, *not* "is false". Prolog works under the **closed-world assumption** — everything not derivable is treated as false.

> **Practical footnote (verified with SWI-Prolog):** the exam KBs sometimes call a predicate that has **no clauses at all** (e.g. `female/1` in the WS 2018/19 uncle KB, `abnormal/1` in the SS 2026 penguin KB). In strict ISO-Prolog / SWI that raises an *existence error*; the course and the marking scheme treat such a call as an ordinary **failure**, which is why the expected answers are `no` (2018) and `yes` (2026). If you ever run these files, add `:- set_prolog_flag(unknown, fail).` or declare the predicate dynamic.

---

<a id="4-declarative-vs-procedural-reading-the-core-intuition"></a>
## 4. Declarative vs. procedural reading — the core intuition

The same clause has two readings:

```prolog
uncle(X,Y) :- brother(X,Z), father(Z,Y).
```

- **Declarative:** $X$ is an uncle of $Y$ if $X$ is a brother of some $Z$ and $Z$ is the father of $Y$. (This is the logic; it is what you are graded on in "explain in words".)
- **Procedural:** to prove `uncle(X,Y)`, prove `brother(X,Z)`, then prove `father(Z,Y)`, in exactly that order.

**Why the difference matters.** The declarative reading is *order-free*; Prolog's answer is not. Change the clause order or the subgoal order and you get a different search — possibly a different answer for queries with several solutions, possibly an infinite loop. This is the **generality/efficiency trade-off** made concrete, and the reason the lecture insists on writing rules in a sensible order.

**Analogy.** A recipe ("mix eggs and sugar") is declarative; a cook following it left to right is procedural. Same recipe, but if step 1 says "repeat step 2 forever", the cook never finishes.

---

<a id="5-how-the-interpreter-works-slide-10-four-bullets-the-exam-wants"></a>
## 5. How the interpreter works (slide 10) — four bullets the exam wants

![AI2-slide10.png](attachments/AI2-slide10.png)

1. **Goal decomposition.** The query is the first goal. Prolog tries to match it against the knowledge base; every matched premise becomes a **subgoal**. This is **resolution** with the **unification** of the query against clause heads.
2. **Evaluation order.** Knowledge base **top to bottom**; bodies **left to right**; facts and rules are treated identically.
3. **Instantiation.** Variables get values **only for the sake of unification**; the binding is undone when that alternative finally fails or succeeds.
4. **Backtracking.** A failed unification triggers a new instantiation automatically:
   - **deep backtracking** — same rule, different value in the body;
   - **shallow backtracking** — different rule for the same predicate.

**Unification, formally.** Two terms unify if there is a substitution $\theta$ (the **most general unifier**) that makes them syntactically identical: atoms unify with themselves, a variable unifies with anything (and becomes bound), structures unify if names/arities match and all arguments unify. `f(X,X)` unifies with `f(a,a)` but not with `f(a,b)`.

**Resolution, operationally.** Prolog keeps a list of goals. It takes the leftmost goal, unifies it with a clause head, replaces the goal by the clause body, and repeats. An empty goal list = success. No clause left to try = failure → backtrack.

**Analogy for backtracking.** Exploring a maze with a chalk: at each junction you take the first corridor; when you hit a dead end you return to the last junction and take the *next* corridor. Prolog's "chalk" is the trail of choice points it remembers.

<a id="5-1-the-tracing-recipe-that-earns-the-points"></a>
### 5.1 The tracing recipe that earns the points

Every "explain how Prolog proceeds" question is graded on these five lines:

1. State the clause(s) **tried in KB order** (give the numbers if the exam numbers them).
2. Show the **substitution** after each unification, e.g. $\theta = \{X \mapsto \text{egon}, Z \mapsto \text{maria}\}$.
3. Name the **subgoal** produced and whether it succeeds or fails.
4. On failure, say **which choice point** is revisited (deep = another fact/value, shallow = another rule).
5. State the final answer and — if it is `no` — whether the fact is actually false or merely not derivable.

---

<a id="6-negation-as-failure-slide-9-the-trap"></a>
## 6. Negation as failure (slide 9) — the trap

`not Term`, `\+ Term`, `Term1 =\= Term2` evaluate to **true if Prolog cannot prove** the positive version.

**Warning (verbatim from the slide):** this is *not* the same as proving that the term is false.

**Consequence:** avoid negation wherever possible; when you use it, make sure the variable is already bound, otherwise `\+ p(X)` with unbound `X` means "there is no `X` with `p(X)`" — which silently changes the meaning of your rule.

**Example (the penguin, SS 2026):**

```prolog
bird(X) :- penguin(X).
bird(X) :- eagle(X).
flies(X) :- bird(X), not abnormal(X).
```

`?- flies(tweety).` → `bird(tweety)` ✓ (penguin), `not abnormal(tweety)` ✓ because there is **no** `abnormal(tweety)` fact → answers **yes** — the classic non-monotonic trap: adding `abnormal(tweety).` later flips the answer.

**The marked answer for "how to block Tweety" (SS 2026)** is the *rule* `abnormal(X) :- penguin(X).` — more general than the single fact `abnormal(tweety).`, and it gives the expected "penguins are abnormal birds" semantics.

**Analogy.** "Innocent until proven guilty" is negation as failure: not provable guilty ⇒ treated as innocent. It is a *convention*, not a proof of innocence.

---

<a id="7-expressiveness-which-formulae-can-be-written-in-prolog"></a>
## 7. Expressiveness: which formulae can be written in Prolog?

This is the highest-yield table of the chapter. Learn the pattern, then any formula question is mechanical.

**Procedure:** put the formula into CNF; it is directly representable iff **every clause has at most one positive literal** (Horn). If not directly, ask whether the formula is **logically equivalent to a conjunction of Horn clauses** — only then can you rewrite it.

| Formula | Horn? | Prolog |
|---|---|---|
| $a$ | yes | `a.` |
| $a \land b$ | yes (two unit clauses) | `a.` `b.` |
| $a \land b \to c$ | yes | `c :- a, b.` |
| $a \to c$ and $b \to c$ | yes | `c :- a.` `c :- b.` |
| $a \lor b \to c$ | **no** (premise disjunction) — but equivalent to $(a\to c)\land(b\to c)$ | `c :- a.` `c :- b.` ✔ rewrite |
| $d \land b \to a \land c$ | **no** (two positives in head) — but equivalent to two rules | `a :- d, b.` `c :- d, b.` ✔ rewrite |
| $a \lor b$ | **no** (two positive literals) — **not** equivalently expressible | ✘ |
| $d \land b \to a \lor c$ | **no** (two positives, and the disjunction cannot be split) | ✘ |
| $\neg a$ | Horn (no positive literal) but Prolog cannot **assert** negatives | only `p :- not a.` |

**Why $a \lor b$ is hopeless (the justification examiners want).** A set of Horn clauses always has a **unique minimal model** and its model class is closed under intersection. $a \lor b$ has the two minimal models $\{a\}$ and $\{b\}$, and their intersection $\emptyset$ is not a model. Hence no Horn clause set can be equivalent to it — no "rewriting with several formulae" can save it.

**Which rewriting is allowed?** Only one that preserves logical equivalence, e.g.

$$a \lor b \to c \;\equiv\; (a \to c) \land (b \to c).$$

Splitting a **conjunctive conclusion** is allowed (the head $a \land c$ becomes two rules). Splitting a **disjunctive conclusion** is not: $d\land b \to a \lor c$ is *not* equivalent to $(d\land b \to a) \lor (d\land b \to c)$, and the latter is not a conjunction of clauses at all.

**Exam answer for "why can't all formulae be represented?"** Because (1) first-order satisfiability is undecidable, so a complete terminating procedure needs a restricted fragment; (2) the restriction to Horn clauses is what makes the calculus complete and terminating (and even then runtime can be very long). Additionally (3) propositions alone are NP-complete, so efficiency is never guaranteed.

---

<a id="8-recursion-and-infinite-loops-slides-1112"></a>
## 8. Recursion and infinite loops (slides 11–12)

<a id="8-1-the-family-knowledge-base-slide-11-and-the-symmetric-predicate-bug"></a>
### 8.1 The family knowledge base (slide 11) — and the symmetric-predicate bug

![AI2-slide11.png](attachments/AI2-slide11.png)

```prolog
father(erwin,kuno).   mother(erna,cleo).   married(erwin,erna).
brother(holger,alva). sister(alva,erna).

male(X)   :- brother(X,Y).
male(X)   :- father(X,Y).
female(X) :- mother(X,Y).
female(X) :- sister(X,Y).
uncle(X,Y) :- brother(X,Z), father(Z,Y).
uncle(X,Y) :- brother(X,Z), mother(Z,Y).
father(X,Y) :- mother(Z,Y), married(X,Z).
married(X,Y) :- married(Y,X).        % ← infinite loop in ISO-Prolog
```

`married(X,Y) :- married(Y,X).` makes every query on `married` recurse forever: the head unifies with the body (up to renaming), so Prolog calls itself with swapped arguments endlessly.

**Fix (memorise — it is the answer to several trace questions):**

```prolog
isMarried(X,Y) :- married(X,Y).
isMarried(X,Y) :- married(Y,X).
```

**Intuition.** A rule whose head can unify with its own body is a mirror corridor: the search never leaves it. An extra predicate name (`isMarried`) breaks the symmetry of the recursion.

**Real-world relevance.** This is exactly why the WS 2019/20 exam answer for "is Klaus a brother-in-law of Susi?" is `no`: the KB stores `married(erna,klaus)` and has no symmetry rule, so `married(klaus,Z)` cannot be satisfied — although in reality Klaus *is* Susi's brother-in-law. `no` ≠ false.

<a id="8-2-the-8-queens-program-slide-12-recursion-done-right"></a>
### 8.2 The 8-queens program (slide 12) — recursion done right

![AI2-slide12.png](attachments/AI2-slide12.png)

```prolog
queens1([]).
queens1([X/Y|Others]) :-
    queens1(Others),
    member(Y,[1,2,3,4,5,6,7,8]),
    conflictFree(X/Y,Others).

conflictFree(_,[]).
conflictFree(X/Y,[HeadX/HeadY|Others]) :-
    Y =\= HeadY,                       % different row
    DiffY is HeadY - Y,                % precompute for portability
    DiffY =\= HeadX - X,               % one diagonal
    DiffY =\= X - HeadX,               % other diagonal
    conflictFree(X/Y,Others).

template([1/Y1,2/Y2,3/Y3,4/Y4,5/Y5,6/Y6,7/Y7,8/Y8]).
```

Query all solutions: `?- template(S), queens1(S), write(S), nl, fail.`

**How it reads declaratively:** a placement is conflict-free if the empty placement is, and a placement `[X/Y|Others]` is if `Others` is conflict-free, `Y` is a valid row, and the new queen shares neither column nor diagonal with the others.

**Three details that are worth marks:**
- `1/Y` is an infix **term** `/(1,Y)`, a compact pair — not division.
- The recursion is **first** in the body, so the list is built from the *right* end; the fixed `X` comes from `template`, so only the rows are searched.
- `DiffY is HeadY - Y` instead of writing `HeadY - Y` twice: some Prologs evaluate only one side of `=\=`, so precomputing is portable (slide note: *not* `DiffY =:= HeadY-Y`).

**Why it is a good example of logic programming.** No algorithm is specified — no loop, no array, no counter. The search order comes from the interpreter, the pruning from unification failure.

---

<a id="9-worked-traces-the-exam-format"></a>
## 9. Worked traces (the exam format)

<a id="9-1-uncle-egon-holger-with-the-ws-2018-19-kb"></a>
### 9.1 `?- uncle(egon,holger).` with the WS 2018/19 KB

```
child(holger,maria).  child(klaus,erwin).  brother(egon,maria).  brother(egon,erwin).
male(erwin).
uncle(X,Y) :- brother(X,Z), father(Z,Y).
uncle(X,Y) :- brother(X,Z), mother(Z,Y).
mother(X,Y) :- child(Y,X), female(X).
father(X,Y) :- child(Y,X), male(X).
```

1. Only clauses 6 and 7 have head `uncle/2`. Clause 6: $\theta=\{X\mapsto egon, Y\mapsto holger\}$ → subgoals `brother(egon,Z)`, `father(Z,holger)`.
2. `brother(egon,Z)`: first match, fact 3 → $Z\mapsto maria$.
3. `father(maria,holger)`: clause 9 → `child(holger,maria)` ✓ (fact 1), `male(maria)` ✗ (facts: only `male(erwin)`).
4. **Deep backtracking**: no other clause for `father/2`; the value $Z=maria$ has no alternative → **shallow backtracking** to `brother(egon,Z)`, next fact 4 → $Z\mapsto erwin$.
5. `father(erwin,holger)`: clause 9 → `child(holger,erwin)` ✗ (only `child(holger,maria)`).
6. Deep backtracking exhausted, shallow backtracking to clause 7 (`mother`) with $Z=maria$: `mother(maria,holger)` → `child(holger,maria)` ✓, `female(maria)` ✗. Then $Z=erwin$: `child(holger,erwin)` ✗.
7. No choice point left → answer **`no`**.

*(Cross-check: the marked solution for WS 2018/19 gives exactly `No` for (a) and `Yes` for (b).)*

> **The mark-winning remark:** Egon *is* Holger's uncle in reality (Egon is Maria's brother and Maria is Holger's parent), but the KB never states that Maria is female, so neither `mother/2` nor `male/2` can be derived. Again: `no` does not mean false.

<a id="9-2-uncle-egon-klaus-same-kb"></a>
### 9.2 `?- uncle(egon,klaus).` (same KB)

Clause 6, $Z=maria$: `father(maria,klaus)` → `child(klaus,maria)` ✗. $Z=erwin$: `father(erwin,klaus)` → `child(klaus,erwin)` ✓ (fact 2), `male(erwin)` ✓ (fact 5) → **`yes`**, with derivation clause 6 + fact 4 + fact 2 + fact 5 + clause 9.

<a id="9-3-brotherinlaw-klaus-anna-with-the-ws-2019-20-kb"></a>
### 9.3 `?- brotherInLaw(klaus,anna).` with the WS 2019/20 KB

```
1 brotherInLaw(X,Y) :- brother(X,Z), married(Z,Y).
2 brotherInLaw(X,Y) :- married(X,Z), sibling(Z,Y).
3 brother(X,Y) :- male(X), sibling(X,Y).
4 sibling(X,Y) :- child(X,Z), child(Y,Z).
5 male(holger). 6 male(klaus). 7 married(holger,anna). 8 married(erna,klaus).
9 child(holger,maria). 10 child(klaus,maria). 11 child(erna,egon). 12 child(susi,egon).
```

1. Clause 1, $\theta=\{X\mapsto klaus,Y\mapsto anna\}$ → `brother(klaus,Z)`, `married(Z,anna)`.
2. `brother(klaus,Z)`: clause 3 → `male(klaus)` ✓ (fact 6), `sibling(klaus,Z)`.
3. `sibling(klaus,Z)`: clause 4 → `child(klaus,Z1)` → fact 10, $Z_1\mapsto maria$; `child(Z,maria)` → fact 9, $Z\mapsto holger$ ✓.
4. `married(holger,anna)` ✓ (fact 7) → **`yes`**, Klaus is Anna's brother-in-law via his sister Maria's husband Holger.

*(Had clause 1 failed, clause 2 would need `married(klaus,Z)`, which does not unify with `married(erna,klaus)` — argument order — so the answer would still be `yes` only through clause 1.)*

*(Cross-check: the marked WS 2019/20 solution reaches Anna with `bruder(klaus, Z)` → `geschwister` → Holger → `verheiratet(holger,anna)`, and answers Susi with "no", because `verheiratet` is not defined symmetrically.)*

<a id="9-4-isfriend-fridolin-knut-with-the-ws-2021-22-kb"></a>
### 9.4 `?- isFriend(fridolin,knut).` with the WS 2021/22 KB

```
1 male(fridolin). 2 male(knut). 3 female(erna).
4 loves(fridolin,erna). 5 loves(knut,erna).
6 isFriend(X,Y) :- loves(X,Y).
7 isFriend(X,Z) :- isFriend(X,Y), isFriend(Z,Y).
8 jealous(X,Y) :- male(X),male(Y),female(Z),loves(X,Z),loves(Y,Z).
9 male(X) :- jealous(X,Y).      10 female(X) :- jealous(X,Y).
```

1. Clause 6: `loves(fridolin,knut)` ✗.
2. Clause 7: `isFriend(fridolin,Y)` → clause 6 → `loves(fridolin,Y)` → $Y\mapsto erna$ ✓.
3. `isFriend(knut,erna)` → clause 6 → `loves(knut,erna)` ✓ → **`yes`**.

<a id="9-5-female-knut-with-the-same-kb-the-nasty-one"></a>
### 9.5 `?- female(knut).` with the same KB — the nasty one

1. Fact 3 `female(erna)` does not unify with `female(knut)`.
2. Clause 10: `jealous(knut,Y)`.
3. `male(knut)` ✓ (fact 2), `male(fridolin)` ✓ (fact 1), `female(erna)` ✓ (fact 3), `loves(knut,erna)` ✓ (fact 5), `loves(fridolin,erna)` ✓ (fact 4) → `jealous(knut,fridolin)` ✓.
4. Hence **`yes`** — `female(knut)` is derivable, which is logically absurd.

> **Interpretation:** the KB asserts *both* "whoever is jealous is male" (clause 9) and "whoever is jealous is female" (clause 10). Prolog never checks the consistency of a knowledge base — it only derives, so it happily derives `female(knut)` from a rule that was meant for women. Deriving an answer is not the same as establishing truth.

*(Cross-check: the marked WS 2021/22 solution gives yes for `isFriend`, yes for `jealous(knut,fridolin)`, yes for `female(knut)`, and "cannot be answered" for `jealous(erna,knut)`.)*

<a id="9-6-jealous-erna-knut-the-non-terminating-query"></a>
### 9.6 `?- jealous(erna,knut).` — the non-terminating query

1. Clause 8 needs `male(erna)`.
2. No fact matches → clause 9: `male(erna)` if `jealous(erna,Y)`.
3. `jealous(erna,Y)` again needs `male(erna)` → clause 9 → `jealous(erna,Y)` → … **infinite recursion**.

Prolog does not answer at all (in practice: stack overflow after a long time).

**Fix (this is exactly what the exam asks in (b) and (c)):** the culprit is the pair of left-recursive clauses 9 and 10 (`male(X) :- jealous(X,Y)` with `jealous` requiring `male`). Strike them out, and `?- jealous(erna,knut).` terminates immediately with **`no`** because `male(erna)` then fails at once.

**Analogy.** Two rules that refer to each other ("a person is male if jealous; jealousy requires male") form a hall of mirrors with no exit condition. Every recursive definition needs a base case that is checked *before* the recursive clause, and no cycle through the head.

<a id="9-7-mother-ada-liv-with-the-ss-2025-kb"></a>
### 9.7 `?- mother(ada,liv).` with the SS 2025 KB

```
1 child(ada,martha). 2 child(ada,erwin). 3 sister(ada,egon). 4 brother(egon,erwin).
5 parent(ada,liv).
6 female(X) :- sister(X,Y).
7 parent(X,Y) :- child(Y,X).
8 mother(X,Y) :- parent(X,Y), female(X).
```

1. Clause 8, $\theta=\{X\mapsto ada,Y\mapsto liv\}$ → `parent(ada,liv)`, `female(ada)`.
2. `parent(ada,liv)` ✓ **fact 5** (first match; clause 7 would also do it via `child(liv,ada)`, which does not exist → that clause is never reached).
3. `female(ada)`: clause 6 → `sister(ada,Y)` → fact 3, $Y\mapsto egon$ ✓ → `female(ada)` ✓.
4. **`yes`**.

And `?- child(liv,ada).` → **`no`**: there is no `child/2` fact with first argument `liv` and no rule with head `child/2`.

<a id="9-8-flies-glory-ss-2026-and-flies-tweety"></a>
### 9.8 `?- flies(glory).` (SS 2026) and `?- flies(tweety).`

`flies(glory)`: `bird(glory)` via clause 4 (`eagle(glory)` ✓), then `not abnormal(glory)` ✓ because no such fact exists → **`yes`**.
`flies(tweety)`: `bird(tweety)` via clause 3 ✓, `not abnormal(tweety)` succeeds initially → **`yes`**; it becomes **no** as soon as the exception is derivable. The marked answer adds the general rule `abnormal(X) :- penguin(X).` (a fact `abnormal(tweety).` also works).

---

<a id="10-recurring-exam-questions-with-model-answers"></a>
## 10. Recurring exam questions with model answers

> German originals are quoted; everything is translated.

!!! tip "Style of the marked solutions — copy it"
    For a **trace**, the booklet writes one line per resolution step in the form `query → clause (number) + substitution → subgoal ✓/✗`, ends with a bold `Yes`/`No`/`Endlosschleife`, and names the guilty clause (e.g. "Endlosschleife: `male` wird für `jealous` benutzt und `jealous` kann für `male` benutzt werden"). For a **formula question**, it writes one word per formula ("direkt" / "indirekt, 2 Formeln" / "geht gar nicht") plus the Prolog code. No prose, no restating the question.

<a id="q1-explain-the-difference-between-the-prolog-symbol-and-the-pascal-symbol-explain-the-mode-of-operation-first-and-state-which-terms-may-be-placed-left-and-right-of-them-ss-2024-task-2-3-ec"></a>
### Q1. "Explain the difference between the Prolog symbol `:-` and the Pascal symbol `:=`. Explain the mode of operation first, and state which terms may be placed left and right of them." (SS 2024, task 2, 3 EC)
*DE:* „Erklären Sie den Unterschied zwischen dem Prologzeichen ‚:-' und dem Pascalzeichen ‚:='…"

**Answer.** `:-` is the **rule/implication operator**: `head :- body` means "head is true if body is true", logically $body \to head$. Left: a predicate (the head); right: a **conjunction of predicates** (subgoals) — and it declares knowledge, it computes nothing. `:=` is the **assignment operator** of Pascal: the expression on the right is evaluated and its *value* is stored in the variable on the left; left: a variable, right: an expression of the variable's type. Prolog assigns by **unification** (`=`), which binds terms without evaluating, and evaluates arithmetic only explicitly with `is` or the comparison operators.

<a id="q2-which-formulas-can-be-represented-in-prolog-give-the-necessary-transformation-and-which-cannot-justify-ws-2025-26-task-2-5-ec-same-question-in-ss-2021-with-6-formulas"></a>
### Q2. "Which formulas can be represented in Prolog (give the necessary transformation) and which cannot? Justify." (WS 2025/26 task 2, 5 EC — same question in SS 2021 with 6 formulas)
*DE:* „Betrachten Sie die folgenden logischen Formeln: i) (a ∨ b) → (c ∧ d) ii) (a ∧ b) ∨ d …"

**Answer (method: CNF, Horn test, then equivalence check).**

*Task i)* $(a \lor b) \to (c \land d)$
- In CNF: $(\neg a \lor c) \land (\neg a \lor d) \land (\neg b \lor c) \land (\neg b \lor d)$ — four clauses, each with exactly one positive literal → **Horn**, so directly representable:
  ```prolog
  c :- a.  d :- a.  c :- b.  d :- b.
  ```
  (Equivalently: $c \land d$ is a conjunction in the head, and the disjunctive premise splits — both transformations are equivalence-preserving.)

*Task ii)* $(a \land b) \lor d$
- CNF: $(a \lor d) \land (b \lor d)$ — both clauses have **two positive literals** → **not Horn**, and no equivalence-preserving rewrite exists. Counter-argument: the formula has the minimal models $\{a,b\}$ and $\{d\}$; a Horn theory has a unique minimal model, and $\{a,b\}\cap\{d\}=\emptyset$ is not a model. → **cannot be represented in Prolog at all.**

*General justification:* Horn clauses allow **at most one positive literal**. Conjunctive conclusions can be split into several rules; disjunctive conclusions and disjunctive facts cannot. And Prolog must restrict to Horn clauses because general first-order logic is undecidable.

**The SS 2021 six-formula version, in table form:**

| # | Formula | Verdict | Prolog |
|---|---|---|---|
| 1 | $a \land b \to c$ | Horn | `c :- a, b.` |
| 2 | $a \lor b \to c$ | not Horn, **equivalent** rewrite | `c :- a.` `c :- b.` |
| 3 | $a \lor b$ | not Horn, **no** rewrite | — |
| 4 | $a \land b$ | Horn (two facts) | `a.` `b.` |
| 5 | $d \land b \to a \land c$ | not Horn, **equivalent** rewrite | `a :- d, b.` `c :- d, b.` |
| 6 | $d \land b \to a \lor c$ | not Horn, **no** rewrite | — |

<a id="q3-give-an-implication-with-a-b-c-that-can-be-coded-directly-one-that-is-not-a-horn-clause-but-can-be-coded-after-an-equivalent-transformation-one-that-cannot-be-represented-equivalently-ss-2022-task-2"></a>
### Q3. "Give an implication with a, b, c that can be coded directly; one that is not a Horn clause but can be coded after an equivalent transformation; one that cannot be represented equivalently." (SS 2022, task 2)
**Answer.** Direct: $a \land b \to c$ = `c :- a, b.` Transformation: $a \lor b \to c$ ≡ $(a\to c)\land(b\to c)$ = `c :- a.` `c :- b.` Not representable: $a \lor b$ (or $a \land b \to c \lor d$) — two positive literals, no Horn-equivalent set (no unique minimal model).

<a id="q4-why-does-prolog-not-offer-the-possibility-to-describe-all-predicate-logic-formulas-give-a-predicate-logic-formula-that-cannot-be-expressed-in-prolog-even-by-rewriting-with-several-formulas-ws-2023-24-task-2"></a>
### Q4. "Why does Prolog not offer the possibility to describe all predicate-logic formulas? Give a predicate-logic formula that cannot be expressed in Prolog even by rewriting with several formulas." (WS 2023/24, task 2)
*DE:* „Warum bietet Prolog nicht die Möglichkeit, alle prädikatenlogischen Formeln zu beschreiben?"

**Answer.** Because the satisfiability/derivability problem of full first-order predicate logic is **undecidable** — no algorithm can decide it for arbitrary formulae, so an interpreter for all formulae could never terminate with an answer. Prolog therefore restricts the KB to **Horn clauses** (plus dropping quantifiers), for which the calculus is complete and terminating. Counter-example: $a \lor b$ — two positive literals, and no equivalent set of Horn clauses exists (predicate-logic analogue: $\forall x\,(p(x) \lor q(x))$).

<a id="q5-what-was-the-original-goal-of-logic-programming-why-could-it-not-be-achieved-what-workaround-was-taken-in-the-design-of-prolog-ws-2024-25-task-2-english-original-exists-too"></a>
### Q5. "What was the original goal of logic programming? Why could it not be achieved? What workaround was taken in the design of Prolog?" (WS 2024/25, task 2 — English original exists too)
*DE:* „Was war das ursprüngliche Ziel der logischen Programmierung?"

**Answer.** (a) The **construction task**: given a set $\mathcal{F}$ of logical formulae, automatically determine **all** formulas derivable from it — i.e. declarative programming: state the problem in logic, let the machine find the solution **without specifying an algorithm**. (b) Not achievable, because for arbitrary predicate logic this problem is **undecidable** (already the verification task is; even propositional satisfiability is NP-complete). (c) Prolog's workaround: restrict formulae to **Horn clauses** (facts and rules), use a fixed, efficient-enough strategy — top-down, left-to-right, depth-first with **backtracking**, unification instead of blind instantiation, and negation as failure — and accept that termination is only guaranteed inside this fragment.

<a id="q6-give-at-least-one-advantage-and-one-disadvantage-of-using-a-general-logical-problem-solver-as-the-inference-component-of-a-knowledge-based-system-ws-2016-17-2017-18-2022-23-three-times-learn-it-by-heart"></a>
### Q6. "Give at least one advantage and one disadvantage of using a general logical problem solver as the inference component of a knowledge-based system." (WS 2016/17, 2017/18, 2022/23 — **three times, learn it by heart**)
**Answer.** *Marked answers across the three papers:*
*Advantage:* the solver **solves problems in general** — one universal mechanism instead of a hand-written algorithm; **useful for rapid prototyping**; the solution is mathematically secured (a proof is a justification).
*Disadvantage:* **poor runtime** (in general the problem is undecidable, so it may not terminate or take extremely long); the formulas are **often not intuitive** to write; and **some facts cannot be represented at all** in the restricted language. (Consequence: the user must understand the solver's strategy to get efficiency — which undermines the declarative advantage.)

<a id="q7-how-must-formulae-be-built-so-that-prolog-can-be-used-as-a-problem-solver-give-one-formula-that-may-be-used-and-one-that-may-not-why-not-use-a-language-that-accepts-all-formulae-same-exams-part-b-c"></a>
### Q7. "How must formulae be built so that Prolog can be used as a problem solver? Give one formula that may be used and one that may not; why not use a language that accepts all formulae?" (same exams, part b/c)
**Answer.** CNF, no quantifiers, **Horn clauses**: at most one positive literal, i.e. `head :- pos1, pos2, …` or a fact. Usable: `c :- a, b.` (i.e. $a\land b \to c$). Not usable: a formula with a **disjunction in the conclusion**, e.g. $a \to b \lor c$ (marked example), or the fact $a \lor b$ — two positive literals. A language accepting all formulae cannot exist, because the general problem is undecidable.

<a id="q8-what-is-the-goal-of-using-a-logical-problem-solver-why-can-it-not-always-be-achieved-what-compromise-does-prolog-make-are-several-rules-for-one-predicate-a-conjunction-a-disjunction-or-not-predefined-give-a-rule-that-cannot-be-formulated-in-prolog-and-say-why-ss-2019-task-2"></a>
### Q8. "What is the goal of using a logical problem solver? Why can it not always be achieved? What compromise does Prolog make? Are several rules for one predicate a conjunction, a disjunction, or not predefined? Give a rule that cannot be formulated in Prolog and say why." (SS 2019, task 2)
**Answer.** (a) Automate logical inference: decide derivability of a formula from a formula set = **theorem proving** (§2.1). (b) Undecidability of first-order logic (and NP-completeness of the propositional case). (c) Restriction to **Horn clauses** combined with a fixed depth-first search and negation as failure. (d) **The knowledge base as a whole is a conjunction** and **the body of a rule is a conjunction**; **several clauses with the same head act as a disjunction** (alternatives). The disjunction is therefore never implicit — you must write the alternatives as separate rules, which is exactly why a clause may contain only one positive literal. (e) $a \lor b$ (or $a \to b\lor c$): two positive literals, not Horn, no equivalent Horn set.

<a id="q9-prolog-tries-to-find-a-contradiction-for-a-formula-set-to-which-other-problem-important-for-automatic-proof-is-this-equivalent-what-property-must-the-formulae-have-give-an-example-and-a-counter-example-ss-2023-task-2"></a>
### Q9. "Prolog tries to find a contradiction for a formula set. To which other problem important for automatic proof is this equivalent? What property must the formulae have? Give an example and a counter-example." (SS 2023, task 2)
**Answer.** Equivalent to the **derivability/entailment problem** — "does formula $F$ follow from the set?" — which in turn is the **unsatisfiability** question for $\mathcal{F}\cup\{\neg F\}$ (marked answer: "Folgt eine Formel aus den anderen?"). Property: **Horn clauses** (CNF, ≤ 1 positive literal). Example: `c :- a, b.`; counter-example: `a ∨ b`.

<a id="q10-explain-in-words-what-a-brother-in-law-is-according-to-rule-1-and-according-to-rule-2-define-brother-x-y-explain-by-which-rules-prolog-finds-all-persons-to-whom-klaus-is-a-brother-in-law-and-denote-them-ws-2015-16-task-2-7-ec"></a>
### Q10. "Explain in words what a brother-in-law is according to rule 1 and according to rule 2; define `brother(X,Y)`; explain by which rules Prolog finds all persons to whom Klaus is a brother-in-law and denote them." (WS 2015/16, task 2, 7 EC)
**Answer.** Rule 1 (`brother-in-law(X,Y) :- brother(X,Z), married(Z,Y)`): X is the **brother of Y's spouse** — X's sibling Z is married to Y. Rule 2 (`… :- male(X), married(X,Z), sibling(Z,Y)`): X is the **husband of a sibling of Y** — X is married to Z who has the sibling Y.
`brother(X,Y) :- male(X), sibling(X,Y).`
Derivation for Klaus: rule 2 → `male(klaus)` (fact 5) ✓; `married(klaus,Z)` → $Z=erna$ (fact 9); `sibling(erna,Y)` via rule 3 → `child(erna,egon)` (fact 10) and `child(Y,egon)` → $Y=bernd$ (fact 11). So Klaus is brother-in-law of **Bernd** (his wife Erna's brother). Rule 1 is never applicable because there is no `brother/2` fact and no rule deriving it.
*Footnote worth one sentence:* because rule 3 allows the same child twice, `sibling(erna,erna)` also holds, so Prolog additionally derives `brotherInLaw(klaus,erna)` — a harmless artefact of the reflexive sibling definition.

<a id="q11-which-answers-does-prolog-give-uncle-egon-holger-and-uncle-egon-klaus-justify-by-showing-in-detail-how-prolog-derives-them-ws-2018-19-task-3"></a>
### Q11. "Which answers does Prolog give? `?-uncle(egon,holger).` and `?-uncle(egon,klaus).` Justify by showing in detail how Prolog derives them." (WS 2018/19, task 3)
**Answer.** See §9.1 and §9.2: **no** and **yes**. The `no` is the interesting one: the KB never says `female(maria)`, so both `father(maria,holger)` and `mother(maria,holger)` fail, although Egon really is Holger's uncle.

<a id="q12-is-klaus-a-brother-in-law-of-anna-explain-how-prolog-works-and-what-answer-is-found-does-prolog-find-out-that-klaus-is-a-brother-in-law-of-susi-justify-ws-2019-20-task-2-8-ec"></a>
### Q12. "Is Klaus a brother-in-law of Anna? Explain how Prolog works and what answer is found. Does Prolog find out that Klaus is a brother-in-law of Susi? Justify." (WS 2019/20, task 2, 8 EC)
**Answer.** Anna: **yes** — clause 1 → `brother(klaus,Z)` → clause 3 → `male(klaus)` ✓, `sibling(klaus,holger)` via clause 4 (`child(klaus,maria)`, `child(holger,maria)`), then `married(holger,anna)` ✓ (see §9.3). Susi: **no** — clause 2 would need `married(klaus,Z)`, but the only fact is `married(erna,klaus)` (wrong argument order) and there is no symmetry rule; no fact mentions Susi as spouse. Logically Klaus *is* Susi's brother-in-law (Erna and Susi are siblings), so this is a textbook case of **negation as failure**: `no` means "not derivable", not "false".

<a id="q13-indicate-which-questions-can-be-answered-and-with-what-answer-for-the-unanswerable-ones-state-how-prolog-behaves-and-which-statement-causes-it-strike-out-that-statement-and-answer-again-ws-2021-22-task-2-8-ec"></a>
### Q13. "Indicate which questions can be answered and with what answer; for the unanswerable ones, state how Prolog behaves and which statement causes it; strike out that statement and answer again." (WS 2021/22, task 2, 8 EC)
**Answer.**
- `?-isFriend(fridolin,knut).` → **yes** (clause 6 then 7; both love Erna).
- `?-jealous(knut,fridolin).` → **yes** (clause 8 with $Z=erna$; all five subgoals provable).
- `?-female(knut).` → **yes** (!) via clause 10: `jealous(knut,fridolin)` holds, hence `female(knut)` is derivable. Logically absurd — demonstrates that derivability ≠ truth.
- `?-jealous(erna,knut).` → **no answer**: `male(erna)` fails, clause 9 calls `jealous(erna,Y)` which again needs `male(erna)` → **infinite recursion**. The cause is the mutual recursion of clauses 9 and 10 with `jealous`. Strike them out → `male(erna)` fails immediately → **no**.

<a id="q14-how-does-prolog-respond-to-child-liv-ada-and-mother-ada-liv-justify-by-explaining-exactly-how-prolog-proceeds-ss-2025-task-2-german-and-english-versions"></a>
### Q14. "How does Prolog respond to `?-child(liv,ada).` and `?-mother(ada,liv).`? Justify by explaining exactly how Prolog proceeds." (SS 2025, task 2 — German and English versions)
**Answer.** `child(liv,ada)`: **no** — no fact matches (facts 1 and 2 have `ada` in the first position), and no clause has head `child/2`, so the query fails immediately. `mother(ada,liv)`: **yes** — clause 8 gives subgoals `parent(ada,liv)` (fact 5, first match) and `female(ada)` (clause 6 + fact 3 `sister(ada,egon)`). See §9.7.

<a id="q15-which-answer-does-prolog-give-for-flies-glory-how-can-an-additional-rule-prevent-the-same-answer-for-flies-tweety-ss-2026-task-2"></a>
### Q15. "Which answer does Prolog give for `?-flies(glory).`? How can an additional rule prevent the same answer for `?-flies(tweety).`?" (SS 2026, task 2)
**Answer.** `flies(glory)`: **yes** — `bird(glory)` via `eagle(glory)`, and `not abnormal(glory)` succeeds by negation as failure (no `abnormal/1` fact). To block Tweety, add the **fact** `abnormal(tweety).` — then `not abnormal(tweety)` fails, so `flies(tweety)` is `no`. (A "rule" in the loose sense of the question; the point is that the exception must be *derivable*, not "not derivable".)

<a id="q16-name-two-properties-of-software-that-ai-requires-in-particular-and-sketch-two-typical-ai-architectures-one-symbolic-one-statistical-ss-2023-task-1-the-symbolic-half-is-a-prolog-kbs-question"></a>
### Q16. "Name two properties of software that AI requires in particular, and sketch two typical AI architectures (one symbolic, one statistical)." (SS 2023, task 1 — the symbolic half is a Prolog/KBS question)
**Answer.** Properties: flexibility/adaptivity to non-formalised situations, and the ability to handle uncertain/incomplete knowledge (or: human-oriented solutions, learning capability). Symbolic architecture: the **knowledge-based system** — knowledge base + inference engine + dialog (+ acquisition/explanation) — of which a Prolog program (facts + rules = KB, resolution engine = inference) is the minimal instance. Statistical architecture: neural network (layers of weights) or an ant system (pheromone tables + local probabilistic rules).

<a id="q17-which-of-these-queries-can-be-answered-and-with-what-answer-for-the-unanswerable-one-state-how-prolog-behaves-and-which-statement-causes-it-then-change-the-code-so-that-all-queries-can-be-answered-keeping-the-successful-answers-ws-2020-21-german-paper-task-4-english-paper-assignment-1-6-ec"></a>
### Q17. "Which of these queries can be answered and with what answer? For the unanswerable one, state how Prolog behaves and which statement causes it; then change the code so that all queries can be answered, keeping the successful answers." (WS 2020/21 — German paper task 4, English paper assignment 1, 6 EC)

```
father(sven,georg).  brother(holger,anna).  married(sven,anna).
male(X)   :- father(X,Y).
male(X)   :- brother(X,Y).
uncle(X,Y) :- father(Z,Y), brother(X,Z).
uncle(X,Y) :- mother(Z,Y), brother(X,Z).
mother(X,Y) :- father(Z,Y), married(X,Z).
female(X) :- married(X,Z), male(Z).
married(X,Y) :- married(Y,X).          % ← culprit
```

**Answers.**
- `?-female(anna).` → **yes**: `married(anna,Z)` succeeds only through the symmetry clause (`married(Z,anna)` unifies with the fact `married(sven,anna)`, so $Z=sven$), then `male(sven)` via `father(sven,georg)`.
- `?-male(georg).` → **no** (terminates): `father(georg,_)` and `brother(georg,_)` both fail; `male/1` has no recursive clause.
- `?-female(georg).` → **no answer / infinite loop**: `married(georg,Z)` fails as a fact, then the symmetry clause calls `married(Z,georg)`, which again fails as a fact and calls `married(georg,Z)` … The cause is exactly `married(X,Y) :- married(Y,X).`
- `?-mother(anna,georg).` → **yes**: `father(sven,georg)` → $Z=sven$, `married(anna,sven)` via the symmetry clause.
- `?-uncle(holger,georg).` → **yes**: first clause needs `brother(holger,sven)` ✗; second clause: `mother(Z,georg)` gives $Z=anna$ (via `father(sven,georg)` + `married(anna,sven)`), and `brother(holger,anna)` ✓.

**Fix.** Replace the symmetry clause by the two-clause pattern of §8.1 and use the new predicate everywhere symmetry is needed:

```prolog
isMarried(X,Y) :- married(X,Y).
isMarried(X,Y) :- married(Y,X).
mother(X,Y) :- father(Z,Y), isMarried(X,Z).
female(X)   :- isMarried(X,Z), male(Z).
```

Now `female(georg)` terminates and answers `no`; the other answers are unchanged.

---

<a id="11-traps-and-true-false-drills"></a>
## 11. Traps and true/false drills

| Statement | Verdict | Reason |
|---|---|---|
| `no` means the fact is false | **False** | it means "not derivable" (closed-world assumption) |
| Prolog uses a complete calculus for all predicate logic | **False** | only for Horn clauses |
| $a \lor b$ can be written in Prolog as `a ; b.` | **False** as a knowledge-base clause | `;` exists inside rule bodies, but it is not a Horn clause and no equivalent Horn set exists |
| $a \lor b \to c$ cannot be represented in Prolog | **False** | it is equivalent to two Horn rules |
| A rule with the same head as its own body terminates | **False** | that is the infinite-loop pattern (`married(X,Y) :- married(Y,X)`) |
| Several rules with the same head express a conjunction | **False** | they express a **disjunction** (alternatives) |
| Several subgoals in a body express a conjunction | **True** | |
| `X = 1+2` binds X to 3 | **False** | unification builds the term `1+2`; use `is` |
| `1 = 1.0` is true in Prolog | **False** | integer ≠ real; `1 =:= 1.0` is true |
| Predicate equality requires the same name and arity | **True** | `brother/2` ≠ `brother/3` |
| `\+ p(X)` with unbound X means "there is no X with p(X)" | **True** | and that is usually not what you meant |
| Facts and rules are treated differently in the search order | **False** | evaluated top to bottom, no distinction |
| Prolog guarantees termination for Horn clauses | **True** in theory (finite time), **useless** in practice ("very long") | the completeness proposition |

---

<a id="12-one-page-recall-sheet"></a>
## 12. One-page recall sheet

- **Goal of logic programming:** declare knowledge in logic, get derivations without writing an algorithm. **Impossible in general** (first-order logic undecidable, propositional NP-complete).
- **Compromise:** restrict to **Horn clauses** (≤ 1 positive literal), CNF, no quantifiers → complete calculus, finite time (possibly very long).
- **Syntax:** atoms lower-case, variables upper-case/`_`; `,` = ∧, `:-` = reversed →, `=` unification, `\+`/`not` = negation as failure, `is` = arithmetic evaluation; `1 ≠ 1.0`.
- **Engine:** leftmost goal, top-to-bottom clauses, left-to-right body, unification, deep/shallow backtracking; bindings are undone on backtracking.
- **Expressiveness rule:** split conjunctive conclusions ✔, split disjunctive premises ✔ (via two rules), disjunctive facts/conclusions ✘. Justification: Horn theories have a unique minimal model / are closed under intersection.
- **`no` = not derivable**, not false (WS 2019/20 and WS 2018/19 are built on exactly this).
- **Infinite loops:** self-unifying rules (`married(X,Y) :- married(Y,X)` → use `isMarried`) and left recursion (`male(X) :- jealous(X,Y)` ↔ `jealous` needs `male`).
- **8 queens:** template + recursive `queens1` + `conflictFree` with `DiffY is HeadY - Y`; `fail` in the query enumerates all solutions.
- **Typical exam tasks:** (1) formula ↔ Prolog conversion table, (2) trace a query and say yes/no with the clause numbers, (3) advantage/disadvantage of a general logic solver, (4) `:-` vs `:=`, (5) why not all formulae.

---

<a id="sources"></a>
## Sources

- `WS25/class slides/AI2.pdf` — slides 1–19 (all content)
- `WS25/class slides/WS2024/AAI2.pdf` — same, plus "features of classical AI / AI vs. Algorithmics"
- `WS25/class slides/AISummary_1.pdf` — official summary of chapter 2
- Exams: `finalexamAAI2015WSeng` (brother-in-law), `2016WSeng`, `2017WSeng` (logic solver), `2018WSeng` (uncle trace), `2019SSeng` (goal/compromise), `2019WSeng` (brother-in-law trace, 8 EC), `2020WSeng` (looping symmetry rule), `2021SSeng` (6 formulas), `2021WSeng` (isFriend/jealous trace), `2022SSeng` (3 formulas), `AI2022WSeng`, `2023SSeng` (satisfiability), `2023WSeng`, `2024WSeng`, `2025SSeng`, `FinalExamAI2025WS`, `KlausurAAI2023WS`, `KlausurAAI2024SS` (`:-` vs `:=`), `KlausurAKI2024WS` (original goal), `KlausurAKI2025SS` (mother trace), `KlausurKI2026SS` (penguin/negation)
- Images: `attachments/AI2-slide07/10/11/12/18.png` (rendered from `AI2.pdf`)
- Answers cross-checked against the handwritten solution booklets `LsgKlausur*.pdf` (OCR): 2016WS (NN as knowledge base), 2018WS (uncle: No/Yes), 2019SS (formula table, KB = conjunction), 2019WS (Anna Yes / Susi No), 2020WS (loop + `isMarried` fix), 2021SS (formula table), 2021WS (isFriend/jealous/female), 2022SS (3 formulas), 2023SS (derivability, Horn), 2024SS (`:-` vs `:=`), 2025SS (mother Yes / child No), 2026SS (penguin: `abnormal(X) :- penguin(X)`)

> **Reading the task numbers:** the numbers in this note follow the **English** exam papers. In the German papers and in the handwritten solution booklets the numbering differs (e.g. the 2020/21 Prolog task is "Aufgabe 4" in German but "Assignment 1" in English) — identify a task by its title.

Related: [AI Final Exam – Study Guide](exam-prep.md) · [01. Introduction and AI Architectures](01-introduction-and-ai-architectures.md) · [03. Algorithmic Methods of AI](03-algorithmic-methods-of-ai.md)
