> **Scope:** sequential data and RNN input–output configurations; hidden state, the recurrence, unrolling; character-level language models; seq2seq; BPTT and truncated BPTT; vanishing/exploding gradients and clipping; LSTM cell/hidden state, four gates, update equations, gradient path; RNN vs. LSTM.
>
> **Sources:** `WS25/KI-WS2025-04-Handout.pdf` (the RNN deck, printed pp. 122–144 — **note:** `part_3_handouts.pdf` does *not* contain section 4, it jumps from 1.3 to 5.1), `WS25/part_3_ex_solutions.pdf` (Exercise III solutions + test exam), `WS25/KI-WS2025-03-04-Exercise.pdf`, `Ref/deeplearningbook/10_rnn.pdf` (**[book]**).
>
> **Exam weight:** Part 3 — True/False on the internal state and weight sharing, Exercise 2.2 (hidden-state formula, two training problems + fixes), and the seq2seq decoder-input question.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| Topic | Handout (printed page) | Exam evidence |
|---|---|---|
| Input–output configurations | 122 | Exercise 2.2.1 (context) |
| Recurrence, hidden state, weight sharing | 124–126 | Test exam 2.2.1; Exercise III T/F |
| seq2seq encoder/decoder | 127 | Exercise III (decoder inputs) |
| Language modelling, one-hot trick | 129–130 | Exercise III |
| BPTT, truncated BPTT | 131–132 | Exercise III |
| Gradient flow, clipping | 139–140 | Test exam 2.2.2; Exercise III |
| LSTM gates, equations, gradient path | 141–143 | Test exam 2.2.2 |
| Variants (GRU, multi-layer, highway) | 143–144 | — |

---

<a id="1-definitions-and-equations-exactly-as-the-handout"></a>
## 1. Definitions and equations (exactly as the handout)

> **Definition (key idea).** "RNNs have an **internal state** that is updated as a sequence is processed"; a sequence of vectors $x$ is processed by applying a **recurrence formula** at every time step. "**The same function and the same set of parameters are used at every time step**" (p. 124).

$$h_t=\tanh\!\big(W_{hh}h_{t-1}+W_{xh}x_t+b_h\big),\qquad y_t=W_{hy}h_t+b_y$$

The handout also writes the first line with one stacked matrix:

$$h_t=\tanh\!\left(\begin{pmatrix}W_{hh}&W_{xh}\end{pmatrix}\begin{pmatrix}h_{t-1}\\x_t\end{pmatrix}+b_h\right)=\tanh\!\left(W\begin{pmatrix}h_{t-1}\\x_t\end{pmatrix}+b_h\right)$$

so $W$ has shape $H\times(H+D)$ for hidden size $H$ and input size $D$ (p. 139).

![AI11-fig02.png](attachments/AI11-fig02.png)

**Initial state:** $h_0$ is set to all zeros (or learned). At each step: compute $h_t$, then $y_t$ and the loss $L_t$, **re-using the same $W$** (p. 125).

> **Definition (input–output configurations, p. 122).** one-to-one (image classification), **one-to-many** (image captioning: one image → sequence of words), **many-to-one** (video classification: sequence → one label), **many-to-many** (machine translation: sequence → sequence, per-frame video labels).

![AI11-fig01.png](attachments/AI11-fig01.png)

> **Definition (seq2seq, p. 127).** *Encoder* = many-to-one: encode the input sequence into a single vector. *Decoder* = one-to-many: produce the output sequence from that vector. **Different weight matrices $W_1$ and $W_2$ for encoder and decoder.**

> **Definition (language model, p. 129).** Given characters $1,\dots,t-1$, predict character $t$: for "hello" the training pairs are (h→e), (he→l), (hel→l), (hell→o). At test time, **sample** a character and feed it back. Inputs are **one-hot** vectors; multiplying by a one-hot vector just **extracts a column** of the weight matrix (p. 130).

> **Definition (BPTT / truncated BPTT, pp. 131–132).** BPTT: forward through the **entire** sequence to compute the loss, then backward through the entire sequence to compute the gradient — "takes a lot of memory for long sequences". Truncated BPTT: run forward/backward through **chunks**; "carry hidden states forward in time forever, but only backpropagate for some smaller number of steps".

> **Definition (LSTM, p. 141 — Hochreiter & Schmidhuber 1997).** Two vectors per time step: **cell state** $c_t\in\mathbb R^H$ and **hidden state** $h_t\in\mathbb R^H$; element-wise products are **Hadamard products** $\odot$. Four gates per time step (all $\in[0,1]^H$):
> - **input gate** $i_t$: how much of $g_t$ to **write** to the cell state,
> - **forget gate** $f_t$: how much to **erase** of $c_{t-1}$,
> - **output gate** $o_t$: how much of the cell to **reveal** in $h_t$,
> - **"g" gate** $g_t$: **what** to write to the cell (add or subtract).

The update equations, exactly as boxed on the slide (stacked form, $W$ of size $4H\times(H+D)$, bias $4H$):

$$\begin{pmatrix}i_t\\f_t\\o_t\\g_t\end{pmatrix}
=\begin{pmatrix}\sigma\\\sigma\\\sigma\\\tanh\end{pmatrix}\!\left(W\begin{pmatrix}h_{t-1}\\x_t\end{pmatrix}+b_h\right)$$

$$c_t=f_t\odot c_{t-1}+i_t\odot g_t,\qquad h_t=o_t\odot\tanh(c_t)$$

![AI11-fig04.png](attachments/AI11-fig04.png)

> **Definition (LSTM gradient flow, p. 142).** Backpropagation from $c_t$ to $c_{t-1}$ is **only an element-wise multiplication by $f$** — no matrix multiplication by $W$. The "$+$" operation copies the gradient (no information loss); $f=1$ is an identity mapping. "**Uninterrupted gradient flow** — similar to ResNet."

![AI11-fig03.png](attachments/AI11-fig03.png)

> **Variants (p. 143):** Highway Networks; single-layer and multi-layer RNNs (hidden states of one RNN are the inputs of the next); **GRU** (Cho et al. 2014). Summary (p. 144): "additive interactions improve gradient flow"; exploding → **gradient clipping**; vanishing → **LSTM** (additive interactions).

---

<a id="2-intuition-and-analogies"></a>
## 2. Intuition and analogies

| concept | intuition | analogy |
|---|---|---|
| hidden state | a summary of everything seen so far | the memory carried in a conversation: you do not repeat the whole dialogue |
| weight sharing | the same rule applied at every step | the same grammar rules for every word of a sentence |
| unrolling | the recurrence drawn as a chain | writing a loop out as a long line of copies |
| many-to-one / one-to-many | squash a sequence into a vector / expand a vector into a sequence | a translator listening to a sentence and then speaking |
| one-hot input | a switch for the current character | pressing one key of a keyboard |
| BPTT | the usual backprop on the unrolled chain | correcting a whole essay after writing it |
| truncated BPTT | correcting essay chunks and remembering the argument | proof-reading chapter by chapter |
| vanishing gradient | the error signal dies on the long way back | a message whispered through too many people |
| exploding gradient | the error signal blows up on the way back | a microphone feedback loop |
| gradient clipping | cap the step size | a speed limiter |
| LSTM cell state | a protected conveyor belt of memory | a conveyor belt with **valves** (gates) deciding what enters, stays and leaves |
| LSTM gates | learned valves | the tap, the drain and the tap head |

---

<a id="3-worked-steps-all-verified-by-recomputation"></a>
## 3. Worked steps (all verified by recomputation)

<a id="3-1-one-rnn-step-d-2-h-2"></a>
### 3.1 One RNN step — D=2, H=2

$$W_{hh}=\begin{pmatrix}0.5&-0.2\\0.1&0.4\end{pmatrix},\quad W_{xh}=\begin{pmatrix}1&0\\0&1\end{pmatrix},\quad b_h=\begin{pmatrix}0\\0\end{pmatrix},\quad x_t=\begin{pmatrix}1\\2\end{pmatrix},\quad h_{t-1}=\begin{pmatrix}0.1\\-0.3\end{pmatrix}$$

1. **Recurrent part:** $W_{hh}h_{t-1}=(0.5\cdot0.1+(-0.2)(-0.3),\ 0.1\cdot0.1+0.4\cdot(-0.3))=(0.11,\,-0.11)$
2. **Input part:** $W_{xh}x_t=(1\cdot1+0\cdot2,\ 0\cdot1+1\cdot2)=(1,\,2)$
3. **Pre-activation:** $z=(1.11,\,1.89)$
4. **Hidden state:** $h_t=\tanh(z)=(\mathbf{0.8041},\ \mathbf{0.9554})$
5. **Output:** with $W_{hy}=(1,1)$, $b_y=0$: $y_t=0.8041+0.9554=\mathbf{1.7594}$

<a id="3-2-one-lstm-step-d-2-h-2-so-4h-8-gate-values"></a>
### 3.2 One LSTM step — D=2, H=2 (so 4H=8 gate values)

Gate rows of $W$ over $(h_1,h_2,x_1,x_2)$ — chosen so the arithmetic stays checkable:

$$W_i=(0.5,0,0.5,0),\quad W_f=(0,0.5,0,0.5),\quad W_o=(0.5,0,0,0.5),\quad W_g=(0,0.5,0.5,0),\quad b=0$$

Inputs: $x_t=(1,2)$, $h_{t-1}=(0.1,-0.3)$, $c_{t-1}=(0.2,-0.1)$.

| gate | pre-activation | gate value |
|---|---|---|
| input $i$ | $0.5\cdot0.1+0.5\cdot1=0.55$ | $\sigma(0.55)=\mathbf{0.6341}$ |
| forget $f$ | $0.5\cdot(-0.3)+0.5\cdot2=0.85$ | $\sigma(0.85)=\mathbf{0.7006}$ |
| output $o$ | $0.5\cdot0.1+0.5\cdot2=1.05$ | $\sigma(1.05)=\mathbf{0.7408}$ |
| candidate $g$ | $0.5\cdot(-0.3)+0.5\cdot1=0.35$ | $\tanh(0.35)=\mathbf{0.3364}$ |

$$c_t=f_t\odot c_{t-1}+i_t\odot g_t=(0.7006\cdot0.2+0.6341\cdot0.3364,\ \ 0.7006\cdot(-0.1)+0.6341\cdot0.3364)$$

$$c_t=(\mathbf{0.3534},\ \mathbf{0.1433})$$

$$h_t=o_t\odot\tanh(c_t)=(0.7408\cdot0.3393,\ 0.7408\cdot0.1423)=(\mathbf{0.2514},\ \mathbf{0.1054})$$

**What the numbers show:** the forget gate keeps ~70 % of the old cell, the input gate writes ~63 % of the candidate; because $f<1$ the old memory fades, and $h_t$ is a *filtered* view of the cell ($o\odot\tanh c$), not the cell itself.

---

<a id="4-parameter-counting"></a>
## 4. Parameter counting

| layer | formula | example $D=2,H=2$ | example $D=10,H=32$ |
|---|---|---|---|
| **RNN** recurrent part | $H^2+H\cdot D+H$ | $4+4+2=\mathbf{10}$ | $1024+320+32=\mathbf{1376}$ |
| RNN output layer | $H\cdot O+O$ | $2+1=\mathbf{3}$ | $32\cdot5+5=\mathbf{165}$ |
| **LSTM** | $4H(H+D)+4H$ | $4\cdot2\cdot4+8=\mathbf{40}$ | $4\cdot32\cdot42+128=\mathbf{5504}$ |

**Why the count does not depend on the sequence length:** the *same* $W$ is applied at every time step (weight sharing). A longer sequence means more *applications*, not more parameters. **LSTM = four times the RNN recurrent parameters** (four gates, each with its own $H\times(H+D)$ block and bias).

---

<a id="5-bptt-and-the-two-failure-modes"></a>
## 5. BPTT and the two failure modes

**BPTT.** Unroll the network over $T$ steps and apply the chain rule:

$$\frac{\partial L}{\partial h_1}=\frac{\partial L}{\partial h_T}\prod_{t=2}^{T}\frac{\partial h_t}{\partial h_{t-1}},\qquad \frac{\partial h_t}{\partial h_{t-1}}=\operatorname{diag}\!\big(1-\tanh^2(z_t)\big)\,W_{hh}.$$

Each factor contains $W_{hh}$ (and a $\tanh'$ factor), so the product contains $W_{hh}^{\,T-1}$.

| failure | cause | symptom | fix |
|---|---|---|---|
| **exploding** | largest singular value of $W_{hh}>1$ | loss/gradients jump, NaN, unstable training | **gradient clipping** (scale the gradient if its norm is too large) |
| **vanishing** | largest singular value $<1$ (and $\tanh'$ small) | early layers learn nothing; long-range dependencies are not learned | **LSTM/GRU** (additive cell-state path), gating |

**Why LSTM helps (handout, p. 142).** Along the cell state the backward pass multiplies **element-wise by $f$ only** — no repeated matrix product. With $f\approx1$ the gradient is copied essentially unchanged ("identity mapping"); $f=0$ cuts the flow deliberately. The additive "+" is the same trick as a ResNet skip connection.

---

<a id="6-exercise-iii-questions-and-marked-answers-exercise-not-exam"></a>
## 6. Exercise III — questions and marked answers ("exercise, not exam")

Source: `KI-WS2025-03-04-Exercise.pdf` + the solutions in `part_3_ex_solutions.pdf`.

| question | marked answer |
|---|---|
| T/F: RNNs add an internal state that is computed sequentially over time | **True** |
| T/F: a different weight matrix is computed for each time step | **False** — the matrix is **identical** for all time steps (encoder and decoder have *separate* matrices) |
| Explain truncated BPTT | input may be huge (a whole book); the backward path is long → cut the input into segments, backprop per segment, keep the results ("long forward, short backward") |
| Three training phases of ChatGPT-3 | unsupervised → supervised → **reinforcement learning with human feedback** |
| T/F: in vanilla RNNs vanishing gradients can be solved by LSTMs | **True** |
| Two decoder inputs in seq2seq **without** attention | initial decoder state $s_0$ and the context vector $c$ |
| T/F: attention weights $a_{ij}$ are computed directly from the hidden states $h_j$ | **False** — first alignment scores $e_{t,i}$, then **softmax** |
| Formula for the context vector | $c_t=\sum_i a_{t,i}\,h_i$ |

---

<a id="7-recurring-exam-questions"></a>
## 7. Recurring exam questions

> The Part-1 papers (2015–2026) contain **no** RNN/LSTM question. The Part-3 exam style is the test exam and Exercise III; both are quoted with **marked** answers.

<a id="q1-state-the-formula-for-the-hidden-state-of-a-vanilla-rnn-at-time-t-and-name-the-learnable-components-test-exam-2-2-1"></a>
### Q1. "State the formula for the hidden state of a vanilla RNN at time t and name the learnable components." (Test exam 2.2.1)
*DE:* „Geben Sie die Formel für die Berechnung des ‚hidden state' eines Vanilla RNN für einen Zeitpunkt t an und benennen Sie die ‚erlernbaren' Komponenten."
**Answer (marked).** $h_t=\tanh(W_{hh}h_{t-1}+W_{xh}x_t+b_h)$; inputs are the old state $h_{t-1}$ and $x_t$; the learnable parts are the **weights (the same for every time step)**; function e.g. $\tanh$.

<a id="q2-describe-the-two-problems-when-training-a-vanilla-rnn-and-give-a-possible-solution-for-each-test-exam-2-2-2"></a>
### Q2. "Describe the two problems when training a vanilla RNN and give a possible solution for each." (Test exam 2.2.2)
**Answer (marked).** Computing the gradient of $h_0$ involves many factors of $W$ (and repeated $\tanh$): largest singular value $>1$ ⇒ **exploding** gradients → solve with **gradient clipping** (scale the gradient if its norm is too big); largest singular value $<1$ ⇒ **vanishing** gradients → solve by changing the architecture (additive interactions) ⇒ **LSTM**.

<a id="q3q6-the-exercise-iii-items-of-6-internal-state-weight-sharing-truncated-bptt-chatgpt-3-phases"></a>
### Q3–Q6 — the Exercise III items of §6 (internal state, weight sharing, truncated BPTT, ChatGPT-3 phases).

<a id="q7-why-is-the-lstm-better-than-a-vanilla-rnn-at-learning-long-range-dependencies"></a>
### Q7. "Why is the LSTM better than a vanilla RNN at learning long-range dependencies?"
**Answer.** Along $c$ the backward pass is only element-wise multiplication by $f$ — no repeated $W_{hh}$ product; the "+" copies the gradient, so with $f\approx1$ the gradient reaches early steps almost unchanged.

---

<a id="8-traps-and-true-false-drills"></a>
## 8. Traps and true/false drills

| Statement | Verdict | Reason |
|---|---|---|
| A vanilla RNN uses a different weight matrix per time step | **False** | same $W$ everywhere; only encoder/decoder differ |
| Number of parameters grows with sequence length | **False** | weight sharing |
| $h_t$ is the cell state | **False** | $h_t=o\odot\tanh(c_t)$; the cell is separate |
| The forget gate decides what to **write** | **False** | $i$ writes, $f$ erases, $o$ reveals |
| With $f_t=1$ the cell is copied unchanged | **True** | identity path |
| LSTM has 4× the recurrent parameters of an RNN with the same sizes | **True** (plus the same biases) | four gates |
| BPTT needs memory proportional to sequence length | **True** | that is why truncated BPTT exists |
| Truncated BPTT forgets the hidden state between chunks | **False** | hidden states are carried forward; only the backward pass is cut |
| Gradient clipping solves vanishing gradients | **False** | it only caps explosion |
| LSTM solves vanishing gradients by replacing tanh | **False** | by the additive cell path (gates) |
| The encoder and decoder in seq2seq share weights | **False** | $W_1\neq W_2$ |
| A one-hot input times $W$ extracts a column of $W$ | **True** | handout p. 130 |
| GRU is a gated variant of the RNN | **True** | Cho et al. 2014 |

---

<a id="9-one-page-recall-sheet"></a>
## 9. One-page recall sheet

- **RNN:** $h_t=\tanh(W_{hh}h_{t-1}+W_{xh}x_t+b_h)$, $y_t=W_{hy}h_t+b_y$; $h_0=0$; same weights at every step.
- **Configurations:** one-to-one, one-to-many (captioning), many-to-one (video), many-to-many (translation).
- **seq2seq:** encoder many→one, decoder one→many, separate weights.
- **Language model:** predict next character; one-hot input = column extraction; sample and feed back.
- **BPTT:** backward through the whole sequence (memory!); truncated = chunks, hidden state carried on.
- **Gradient:** product of Jacobians → $W_{hh}^{T}$; $>$1 explodes (clip), $<$1 vanishes (LSTM).
- **LSTM:** gates $i,f,o,g$ from $W(h_{t-1},x_t)+b$; $c_t=f\odot c_{t-1}+i\odot g$; $h_t=o\odot\tanh c_t$; gradient through $c$ only element-wise.
- **Params:** RNN $H^2+HD+H$ (+$HO+O$); LSTM $4H(H+D)+4H$; independent of $T$.

---

<a id="sources"></a>
## Sources

- `WS25/KI-WS2025-04-Handout.pdf` — printed pp. 122–144 (RNN basics, language modelling, BPTT, LSTM). **`part_3_handouts.pdf` does not contain section 4** (it jumps from 1.3 to 5.1); the RNN deck exists only as this separate handout
- `WS25/part_3_ex_solutions.pdf` — Exercise III solutions and test-exam solutions (quoted as "marked")
- `WS25/KI-WS2025-03-04-Exercise.pdf` — Exercise III/IV questions
- `WS25/KI-WS2025-Test-Exam.pdf` / `-Solution.pdf` — Exercise 2.2.1 and 2.2.2
- `Ref/deeplearningbook/10_rnn.pdf` — **[book]** for the full BPTT derivation (the handout gives the product argument only)
- Arithmetic: the RNN step, all four LSTM gates, the cell/hidden state and every parameter count were **recomputed** (Python); equations are copied symbol-for-symbol from the handout's manuscript style ($W_{hh},W_{xh},b_h,W_{hy},b_y$ and $i,f,o,g,c,h$)
- Images: `attachments/AI11-fig01.png` (configurations), `AI11-fig02.png` (recurrence), `AI11-fig03.png` (gradient flow), `AI11-fig04.png` (LSTM gates)

> Task numbers follow the English papers; German sheets are quoted bilingually. RNN/LSTM is Prof. Säring's Part-3 material, not in the Part-1 papers.

Related: [AI Final Exam – Study Guide](exam-prep.md) · [10. CNNs and CNN Architectures](10-cnns-and-cnn-architectures.md) · [12. Attention and Vision Transformers](12-attention-and-vision-transformers.md)
