> **Scope:** the seq2seq bottleneck, attention (queries/keys/values, scaled dot-product), self-attention, masking, multi-head attention, the transformer block (residual + layer norm + MLP), positional encoding, transfer learning, and the Vision Transformer (patches, CLS token, head) incl. Swin/iGPT.
>
> **Sources:** `WS25/part_3_handouts.pdf` §5.1–5.4 (printed pp. 147–176; PDF pages 62–91), `WS25/part_3_ex_solutions.pdf` (Exercise III solutions), `WS25/KI-WS2025-03-04-Exercise.pdf`, `WS25/class slides/WS2024/AAI4.4_Natural_Language_Processing.pdf` (Prof. **Annuth** — motivation only, **different lecturer's slides**), exams.
>
> **Exam weight:** Part 3 — Exercise III (attention weights, context vector, attention vs. self-attention, order permutation, RNN vs. self-attention, ViT data hunger). **No old Part-1 paper asks an attention question** — the exercise sheet is the best predictor.

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| Topic | Handout page | Exam evidence |
|---|---|---|
| seq2seq bottleneck | 147 | Exercise III (decoder inputs) |
| Attention scores → weights → context vector | 148–151 | Exercise III (formula, T/F on weights) |
| General vs. self-attention, shapes | 160–161 | Exercise III (K/V learned, self-attention) |
| Permutation equivariance, positional encoding | 162 | Exercise III (order change, T/F) |
| Masked self-attention, multi-head | 163 | — |
| RNN vs. 1D conv vs. self-attention | 165 | Exercise III (RNN disadvantages) |
| Transformer block, Vaswani numbers | 167 | — |
| Transfer learning, scaling | 168–169 | — |
| ViT: patches, CLS, head, variants, Swin, iGPT | 171–176 | Exercise III (ViT data, T/F) |

---

<a id="1-definitions-and-equations-with-every-dimension"></a>
## 1. Definitions and equations (with every dimension)

<a id="1-1-why-attention-the-seq2seq-bottleneck-p-147"></a>
### 1.1 Why attention — the seq2seq bottleneck (p. 147)

Encoder computes $h_T$; the decoder starts from $s_0$ and one **context vector** $c$ (often $c=h_T$). **Problem:** the whole input is squeezed through a **fixed-size vector** — "what if $T=1000$?". **Idea:** a **new context vector at every decoder step**.

<a id="1-2-general-attention-p-160"></a>
### 1.2 General attention (p. 160)

| symbol | meaning | shape |
|---|---|---|
| $Q$ | query vectors | $N_Q\times D_Q$ |
| $X$ | input vectors | $N_X\times D_X$ |
| $W_K$ | key matrix (learned) | $D_X\times D_Q$ |
| $W_V$ | value matrix (learned) | $D_X\times D_V$ |
| $K=XW_K$ | keys | $N_X\times D_Q$ |
| $V=XW_V$ | values | $N_X\times D_V$ |
| $E=QK^{\mathsf T}/\sqrt{D_Q}$ | similarities | $N_Q\times N_X$ |
| $A=\operatorname{softmax}(E,\dim=1)$ | attention weights | $N_Q\times N_X$ |
| $Y=AV$ | output vectors | $N_Q\times D_V$ |

$$E_{i,j}=\frac{Q_i\cdot K_j}{\sqrt{D_Q}},\qquad A_{i,j}=\frac{e^{E_{i,j}}}{\sum_{j'}e^{E_{i,j'}}},\qquad Y_i=\sum_j A_{i,j}V_j .$$

In the familiar compact form: $\;\operatorname{softmax}\!\left(\dfrac{QK^{\mathsf T}}{\sqrt{d_k}}\right)V$ with $d_k=D_Q$.

<a id="1-3-self-attention-p-161"></a>
### 1.3 Self-attention (p. 161)

One query **per input vector** — $Q=XW_Q$ — so all matrices are $N_X\times N_X$:

| step | formula | shape |
|---|---|---|
| queries | $Q=XW_Q$ | $N_X\times D_Q$ |
| keys | $K=XW_K$ | $N_X\times D_Q$ |
| values | $V=XW_V$ | $N_X\times D_V$ |
| scores | $E=QK^{\mathsf T}/\sqrt{D_Q}$ | $N_X\times N_X$ |
| weights | $A=\operatorname{softmax}(E,\dim=1)$ | $N_X\times N_X$ (row sums 1) |
| output | $Y=AV$ | $N_X\times D_V$ |

![AI12-fig76.png](attachments/AI12-fig76.png)

**Permutation equivariance** (p. 162): permuting the input vectors permutes queries, keys, scores, weights, values and outputs — $f(s(x))=s(f(x))$. Self-attention works on **sets**, it "doesn't know the order", hence **positional encodings** are added (learned lookup table or fixed function).

**Masked self-attention** (p. 163): forbid looking ahead (set future scores to $-\infty$ before the softmax) — used for language modelling. **Multi-head**: $H$ independent heads in parallel; hyperparameters are the **query dimension $D_Q$** and **the number of heads $H$**.

![AI12-fig80.png](attachments/AI12-fig80.png)

<a id="1-4-transformer-block-p-167"></a>
### 1.4 Transformer block (p. 167)

> "All vectors interact with each other" (self-attention) → **residual** → **layer normalisation** → **MLP independently per vector** → **residual**.
> "Self-attention is the only interaction between vectors; layer norm and MLP work independently per vector; highly scalable, highly parallelizable."

A transformer is a **sequence of such blocks**; Vaswani et al. (2017): **12 blocks (6 encoder + 6 decoder)**, $D_Q=512$, **6 heads**.

![AI12-fig82.png](attachments/AI12-fig82.png)

**Transfer learning** (p. 168): pretrain a giant transformer on internet text (language modelling), then **finetune** on the own task — the "ImageNet moment for NLP"; two variants: **post-LN vs. pre-LN**.

<a id="1-5-vision-transformer-pp-171172"></a>
### 1.5 Vision Transformer (pp. 171–172)

For an input $H\times W\times C$ (with $C=3$) and patch size $P\times P$:

| quantity | formula | example $224\times224\times3$, $P=16$, $D=768$ |
|---|---|---|
| number of patches | $N=\dfrac{HW}{P^2}$ | $N=196$ |
| flattened patch length | $P^2\cdot C$ | $16^2\cdot3=768$ |
| sequence length (with CLS) | $N+1$ | **197** tokens |
| patch embedding | learnable linear projection $E$ | $768\times768$ (+bias) |
| CLS token | learnable $x_{class}$, prepended | 1 vector of length $D$ |
| positional embedding | $E_{pos}$ (1-D, learnable or fixed) | $197\times768$ |

"Only the first class embedding goes into the **MLP head**", which maps $D\to$ number of classes $C$. Variants: **ViT-Base / Large / Huge**; "ViT-L/16 means the *Large* variant with $16\times16$ input patch size"; **needs massive data**. Follow-ups: **Swin Transformer** (local windows, hierarchical feature maps, much more efficient; 2021 similar accuracy to CNNs), **Image GPT** (GPT-2 on pixels, unsupervised, ~2500 V100 days).

![AI12-fig86.png](attachments/AI12-fig86.png)

---

<a id="2-intuition-and-analogies"></a>
## 2. Intuition and analogies

| concept | intuition | analogy |
|---|---|---|
| query / key / value | "what I look for" / "what I offer" / "what I hand over" | a **soft dictionary lookup**: the query is compared with all keys, and the values are returned in proportion to the match |
| attention weight | how much of each input to take | a mixing console with faders |
| $\sqrt{d_k}$ scaling | keep the dot products from exploding with dimension | turning down the gain before the amplifier clips |
| self-attention | every token asks every other token | a meeting where everyone can talk to everyone |
| masking | no peeking into the future | an exam with the next page sealed |
| multi-head | several specialists read the same sentence | 6 different highlighters on the same text |
| positional encoding | inject order into a set-based operation | **seat numbers** so the model knows who sits where |
| residual connection | keep the old vector and add the update | an **express lane** around the block |
| layer norm | normalise per token, not per batch | calibrating each instrument on its own |
| transformer block | attention + small MLP per token | a discussion round followed by private notes |
| CLS token | a blank sheet that collects the summary | a note-taker at the meeting whose page is read at the end |

---

<a id="3-worked-attention-example-3-tokens-dk-2-verified"></a>
## 3. Worked attention example — 3 tokens, d_k=2 (verified)

$X$ = three tokens; for simplicity $W_Q=W_K=W_V=I$ (self-attention), so

$$Q=K=V=\begin{pmatrix}1&0\\0&1\\1&1\end{pmatrix},\qquad d_k=2,\quad \sqrt{d_k}=1.4142 .$$

**Step 1 — scores $QK^{\mathsf T}$:**

$$\begin{pmatrix}1&0&1\\0&1&1\\1&1&2\end{pmatrix}$$

**Step 2 — scale by $\sqrt{d_k}$:**

$$\begin{pmatrix}0.7071&0&0.7071\\0&0.7071&0.7071\\0.7071&0.7071&1.4142\end{pmatrix}$$

**Step 3 — softmax per row** (row 1: $e^{0.7071}=2.0281$, $e^{0}=1$, $e^{0.7071}=2.0281$, sum $5.0562$):

| query token | weights over the 3 keys | check |
|---|---|---|
| 1 | **0.4011, 0.1978, 0.4011** | sum 1 |
| 2 | **0.1978, 0.4011, 0.4011** | sum 1 |
| 3 | **0.2483, 0.2483, 0.5035** | sum 1 |

**Step 4 — output $Y=AV$:**

$$Y=\begin{pmatrix}0.8022&0.5989\\0.5989&0.8022\\0.7517&0.7517\end{pmatrix}$$

*All numbers verified by recomputation (Python).* **Interpretation:** token 1 is identical to key 1 and to key 3's direction, so it splits its weight equally; token 3 has the largest self-similarity ($2/\sqrt2=1.414$) and keeps **50 %** for itself — exactly the "soft lookup" behaviour.

---

<a id="4-parameter-and-dimension-bookkeeping"></a>
## 4. Parameter and dimension bookkeeping

| block | parameters | $D=512$ | $D=768$ |
|---|---|---|---|
| multi-head attention ($W_Q,W_K,W_V,W_O$, each $D\times D$) | $4D^2$ (+ $4D$ biases) | **1 048 576** (+2 048) | 2 359 296 (+3 072) |
| per head, with $d_k=D/H$ | $4D^2$ total regardless of $H$ | 6 heads ⇒ $d_k=85.3$ | 12 heads ⇒ $d_k=64$ |

| ViT component (224×224×3, $P=16$, $D=768$) | parameters |
|---|---|
| patch embedding $(P^2C)\times D + D$ | $768\cdot768+768=\mathbf{590\,592}$ |
| positional embeddings $(N+1)\times D$ | $197\cdot768=\mathbf{151\,296}$ (learnable case) |
| classification head $D\times C + C$ | $768\cdot C+C$ (e.g. 1000 classes ⇒ 769 000) |
| CLS token | $D=768$ |

**Rule of thumb:** multi-head with the same total $D$ costs the **same** as single-head — the heads only split the dimension. (ViT-Base has ≈86 M parameters in total **[general]**, mostly in the 12 blocks.)

---

<a id="5-why-these-design-choices"></a>
## 5. Why these design choices?

**Why $\sqrt{d_k}$?** The dot product of two independent random vectors with zero mean and unit variance per component has variance $d_k$. Without scaling, the scores grow like $\sqrt{d_k}$, the softmax saturates (one weight ≈ 1, all others ≈ 0) and the gradients through the softmax vanish. Dividing by $\sqrt{d_k}$ restores unit variance. *(Vaswani et al. 2017; the handout only states the formula, the argument is **[book/general]**.)*

**Why layer norm and not batch norm?** Sequences have variable length and **padding**; batch statistics mix different tokens of different samples and are unstable with small batches. Layer norm normalises **per token across features**, so it is independent of the batch and of the sequence length, and it works identically at train and test time. *(**[general]** — the handout only lists "Layer Normalization".)*

**Why residual connections?** (a) They give the gradient a direct path (the same argument as ResNet, cf. ch. 10–11); (b) they let the block learn a *correction* on top of the identity — important because a transformer is a deep stack of blocks. *(The handout lists the residual; the reasoning is **[general]**.)*

---

<a id="6-exercise-iii-attention-transformer-items-quoted-exercise-not-exam"></a>
## 6. Exercise III — attention/transformer items (quoted, "exercise, not exam")

The sheet `KI-WS2025-03-04-Exercise.pdf` is **English-only** (no German original exists). Marked answers come from `part_3_ex_solutions.pdf`.

| question | marked answer |
|---|---|
| T/F: attention weights $a_{ij}$ are computed directly from the hidden states $h_j$ | **False** — first the alignment scores $e_{t,i}$, then a **softmax** |
| Formula for the context vector at time $t$ | $c_t=\sum_i a_{t,i}h_i$ |
| Two matrices learned directly from the input vectors $X_i$ in the attention layer | **Key and Value** (in self-attention additionally the Query) |
| Difference attention layer vs. self-attention layer | in **self-attention** the queries are also learned/determined from the input vectors |
| T/F: permuting the input vectors of a self-attention layer permutes the outputs analogously | **True** (permutation equivariance) |
| Disadvantages of RNNs vs. self-attention | RNNs compute hidden states **sequentially** ⇒ **hard to parallelise** |
| T/F: vision transformers need very little data | **False** ("unfortunately ;)") |

---

<a id="7-recurring-exam-questions"></a>
## 7. Recurring exam questions

> **No Part-1 paper (2015–2026) contains an attention or transformer question**, and the Part-3 test exam covers only CNNs/RNNs and the box-filter calculation. The likely exam style is therefore **Exercise III**; the items are quoted above. Two further questions are natural follow-ups from the handout:

<a id="q1-why-does-seq2seq-need-attention-handout-p-147"></a>
### Q1. "Why does seq2seq need attention?" (handout p. 147)
**Answer.** The encoder squeezes the whole input into the fixed vector $h_T$; for long sequences that is a **bottleneck**. Attention computes a **new context vector at every decoder step**, so each output can look at the relevant input positions.

<a id="q2-describe-the-structure-of-a-transformer-block-handout-p-167"></a>
### Q2. "Describe the structure of a transformer block." (handout p. 167)
**Answer.** Self-attention (the only interaction between vectors) → residual → layer norm → MLP per vector → residual. A transformer stacks such blocks (Vaswani: 12 blocks, $D_Q=512$, 6 heads).

<a id="q3-describe-the-vision-transformer-pipeline-handout-pp-171172"></a>
### Q3. "Describe the Vision Transformer pipeline." (handout pp. 171–172)
**Answer.** Split the image into $N=HW/P^2$ patches → flatten each to $P^2C$ → project to $D$ with a learned matrix → prepend a learnable **CLS** token → add 1-D **positional embeddings** → transformer encoder → use only the CLS output in the MLP head ($D\to$ classes). Needs massive data; Swin is the efficient hierarchical variant.

---

<a id="8-traps-and-true-false-drills"></a>
## 8. Traps and true/false drills

| Statement | Verdict | Reason |
|---|---|---|
| Self-attention needs positional encodings to know the order | **True** | it is permutation-equivariant |
| Attention weights are the raw dot products | **False** | softmax after scaling |
| The softmax is applied over the **query** dimension | **False** | over the **keys** (dim = 1 of $E$) |
| Each row of $A$ sums to 1 | **True** | softmax per query |
| $K$ and $V$ come from the *query* matrix | **False** | from the input $X$ via $W_K,W_V$ |
| Self-attention is the only place where tokens interact in a transformer block | **True** | LN/MLP are per token |
| More heads means more parameters (with fixed $D$) | **False** | $4D^2$ regardless |
| Masked attention is used for classification | **False** | for autoregressive language modelling |
| Layer norm normalises across the batch | **False** | per token across features |
| Removing $\sqrt{d_k}$ makes training more stable | **False** | scores grow $\sim\sqrt{d_k}$, softmax saturates |
| ViT splits the image into $P^2$ patches | **False** | into $N=HW/P^2$ patches of size $P\times P$ |
| The CLS token is used for the final classification | **True** | only its output goes to the head |
| ViT needs less data than a CNN | **False** ("needs massive data") | |
| Swin computes attention globally | **False** | within local windows |

---

<a id="9-one-page-recall-sheet"></a>
## 9. One-page recall sheet

- **seq2seq:** encoder many→one, decoder one→many; one fixed vector = bottleneck → attention gives a context **per step**.
- **Attention:** $K=XW_K$, $V=XW_V$, $E=QK^{\mathsf T}/\sqrt{D_Q}$, $A=\text{softmax}(E,\dim1)$, $Y=AV$; shapes: $N_Q\times N_X$ scores, $N_Q\times D_V$ outputs.
- **Self-attention:** $Q=XW_Q$ too; $N\times N$ maps; permutation-equivariant ⇒ add positional encoding; masking = no look-ahead.
- **Multi-head:** $H$ heads, $d_k=D/H$; hyperparameters $D_Q$ and $H$; parameters $4D^2$ (+biases).
- **Block:** attention → residual → LN → MLP → residual; transformer = stack of blocks (12, $D_Q=512$, 6 heads).
- **ViT:** $N=HW/P^2$; patch vector $P^2C$; projection → $D$; CLS + positional; head from CLS; ViT-B/L/H, L/16; Swin = local windows.
- **Why:** $\sqrt{d_k}$ keeps softmax unsaturated; LN is batch/length-independent; residuals give gradient paths.

---

<a id="sources"></a>
## Sources

- `WS25/part_3_handouts.pdf` — §5.1 (pp. 147–151), §5.3 (pp. 160–165), §5.4 (pp. 167–176); PDF pages 62–91
- `WS25/part_3_ex_solutions.pdf` — Exercise III solutions (quoted as "marked") and test-exam solutions
- `WS25/KI-WS2025-03-04-Exercise.pdf` — Exercise III/IV questions (English only)
- `WS25/class slides/WS2024/AAI4.4_Natural_Language_Processing.pdf` — **Annuth** slides (language models, transformers, ChatGPT) — read for motivation only, **not** used as a source for any equation, because they belong to a different lecturer's chapter
- `Ref/deeplearningbook/10_rnn.pdf` — **[book]** only for the variance argument of $\sqrt{d_k}$ (the slides give the formula, not the derivation)
- Arithmetic: the 3-token attention example (scores, scaling, softmax rows, weighted outputs) and every parameter count were **recomputed** (Python); softmax rows sum to 1.000000
- Images: `attachments/AI12-fig76.png` (self-attention with shapes), `AI12-fig80.png` (three ways of processing sequences), `AI12-fig82.png` (transformer block), `AI12-fig86.png` (ViT patch embedding)

> Task numbers follow the English papers. Attention/transformers are Prof. Säring's Part-3 material; no Part-1 paper asks about them.

Related: [AI Final Exam – Study Guide](exam-prep.md) · [11. Recurrent Neural Networks and LSTM](11-recurrent-neural-networks-and-lstm.md) · [13. Previous Papers and Mock Examinations](13-previous-papers-and-mock-examinations.md)
