> **Scope:** artificial neuron, weights and biases, layers, activation functions and their derivatives, forward propagation, loss functions, computational graph, chain rule, backpropagation, gradient descent update, node-based vs. edge-based weights, deep networks, perceptron limits, bias nodes.
>
> **Sources:** `WS2024/AAI4.4.pdf` slides 8–26 (the FH source), `AAI4.4exampleBackP.pdf` + `AAI4.4exampleBackPsolved2.pdf` (class example, 2 pages each), `Ref/deeplearningbook/06_mlp.pdf` (**book**), exams 2019–2025.
>
> **Exam weight:** Part-2 chapter, examined as "Neuronale Netze": 1–6 points, one numeric task (forward, error, one weight update) plus one concept task (node→edge transformation, deep or not, phases, nonlinearity).

---

<a id="0-chapter-map"></a>
## 0. Chapter map

| Topic | Slides | Exams |
|---|---|---|
| Perceptron, XOR limit, deep feed-forward, RNN/CNN as context | AAI44 8–11, 19–22 | 2020WS, 2023WS |
| Node weights vs. edge weights (conversion) | AAI44 13–14 | 2023WS, 2025SS, 2019WS |
| Forward pass, loss, backprop, gradient descent | AAI44 12, 15–17 | 2024SS, 2024WS, 2021SS, 2022SS, 2023SS, AI2022WS |
| Activation functions, bias nodes, dropout | AAI44 23–25 | 2021SS (nonlinearity), 2023WS |
| Traps: training vs. test error, overfitting | AAI44 6, 15 | 2019SS, 2024SS |

---

<a id="1-definitions-and-equations"></a>
## 1. Definitions and equations

<a id="1-1-the-neuron"></a>
### 1.1 The neuron

> **Definition (artificial neuron).** A neuron receives inputs $e_1,\dots,e_n$, multiplies them with weights $w_{i,j}$ and applies a (usually nonlinear) **activation function** $g$:
>
> $$a_i(e_1,\dots,e_n) \;=\; g\Big(\sum_{j=1}^{n} w_{i,j}\,e_j\Big).$$
>
> Without $g$ the neuron is a **linear** function, represented by an $(m\times n)$ matrix $W$ (AAI44 slides 9–10).

> **Definition (bias / threshold).** The bias shifts the input of the activation function: $g\big(\sum_j w_j e_j + b\big)$. In the course's picture it is an **extra input node per layer** that always feeds "1" and is not connected to the previous layer (slide 24).

**Intuition.** A neuron is a **weighted vote with a threshold**: each input argues for or against firing, the weights say how loud each voice is, the bias moves the threshold.

**Analogy.** A bouncer: the inputs are the guests' credentials, the weights are how much he trusts each document, the bias is his mood, and $g$ decides "in or out".

<a id="1-2-layers-and-forward-propagation"></a>
### 1.2 Layers and forward propagation

> **Definition (layered network).** One input neuron per input variable, one output neuron per output variable; neurons on the same layer have the same distance to input and output; links only between adjacent layers, by default fully connected (slide 11). **Deep** = at least **two hidden layers** (same slide).

**Forward recursion** (layer $\ell$):

$$z^{(\ell)} = W^{(\ell)} a^{(\ell-1)} + b^{(\ell)},\qquad a^{(\ell)} = g^{(\ell)}\big(z^{(\ell)}\big),\qquad a^{(0)}=x .$$

<a id="1-3-loss"></a>
### 1.3 Loss

> **Definition (mean squared error).** With targets $t_i$ and outputs $o_i$:
>
> $$\text{MSE} \;=\; \frac{1}{m}\sum_{i=1}^{m}(o_i-t_i)^2 .$$
>
> The course uses different normalisations: $\tfrac12\sum_i(o_i-t_i)^2$ (2019SS, 2024SS marked page), $\tfrac13\sum_i(o_i-t_i)^2$ in the **class example**, and "mean" over a batch (slide 15). **Always state which one you use** — the factor changes the gradient.

**Intuition.** The loss is a single number "how wrong is the network"; training means making it small.

<a id="1-4-the-delta-rules-chain-rule"></a>
### 1.4 The delta rules (chain rule)

Output layer ($\delta$ = "error signal of the neuron"):

$$\delta_i^{(L)} \;=\; \frac{\partial L}{\partial z_i^{(L)}} \;=\; (o_i-t_i)\cdot g'\!\big(z_i^{(L)}\big)$$

Hidden layer:

$$\delta_j^{(\ell)} \;=\; g'\!\big(z_j^{(\ell)}\big)\sum_{i} w_{ij}^{(\ell+1)}\,\delta_i^{(\ell+1)} .$$

Gradients and update:

$$\frac{\partial L}{\partial w_{ij}^{(\ell)}} = \delta_i^{(\ell)}\,a_j^{(\ell-1)},\qquad w \leftarrow w - \alpha\,\frac{\partial L}{\partial w}.$$

**Why the hidden rule looks like that.** The error of a hidden neuron is the **sum of the errors it caused downstream**, weighted by the edges it used — exactly the chain rule, summed over all paths.

**Intuition (the prompt's analogy).** Backprop is a company after a failed project: the output layer is blamed first, then each department is blamed **in proportion to how much it contributed** to the failure, and so on down to the interns. The report travels backwards, one layer per step.

**Two weight conventions:**
- **Weights in the edges** (the usual textbook version): each edge carries a scalar $w_{ij}$; a node first **sums** its incoming values, applies $g$, and sends the result along the outgoing edges.
- **Weights in the nodes** (AAI44 slide 13): the node carries a **matrix**; the incoming values are activation-transformed into a vector, multiplied by the matrix, and the resulting vector is placed on the outgoing edges.

![AI44-slide13.png](attachments/AI44-slide13.png)

**Conversion node → edge** is possible iff every matrix entry corresponds to exactly one (incoming edge, outgoing edge) pair: the entry $W_j[\,\text{out-edge } k,\ \text{in-edge } i\,]$ becomes the weight of the edge from input $i$ to output $k$. In the course's class example the two pictures give the same numbers (slide 14 below). **Not convertible** (marked answer WS 2023/24): (i) a matrix **row with different values** — a row must collapse to one edge weight, so $(1,3)$ would need two weights on one edge; (ii) **entries other than 1 in the output layer** — output nodes have no outgoing edges to carry them.

![AI44-slide14.png](attachments/AI44-slide14.png)

<a id="1-5-perceptron-and-deep-networks-context"></a>
### 1.5 Perceptron and deep networks (context)

> **Definition (perceptron, 1957).** A single neuron with **step function**, weights in the individual input neurons, no further weight at the output. It corresponds to one regression function, **cannot compute XOR** (Minsky 1971), and is trained by **Hebb's rule** ("cells that fire together, wire together"), **not** by backpropagation (slide 19).

> **Definition (deep feed-forward network).** Uses backpropagation (Rumelhart 1986), can compute **all logical functions**, differs from the perceptron by hidden layers **and** by other activation functions than the step function (slide 20).

![AI44-slide19.png](attachments/AI44-slide19.png)

---

<a id="2-activation-functions-and-derivatives"></a>
## 2. Activation functions and derivatives

| function | $g(z)$ | $g'(z)$ | why used | drawn in |
|---|---|---|---|---|
| identity | $z$ | $1$ | simplification in examples; linear layers | class example |
| step | $1$ if $z\ge0$ else $0$ | $0$ (a.e.) — **not differentiable** | perceptron only | slide 19 |
| sigmoid | $\dfrac{1}{1+e^{-z}}$ | $\sigma(z)\,(1-\sigma(z)) = \sigma'(z)$ | squashes to (0,1); derivative in closed form | slide 23 |
| tanh | $\dfrac{e^{z}-e^{-z}}{e^{z}+e^{-z}}$ | $1-\tanh^2(z)$ | zero-centred, stronger gradients than sigmoid | slide 23 |
| ReLU | $\max(0,z)$ | $1$ if $z>0$, else $0$ | no saturation for $z>0$, cheap, fast convergence | slide 23 **[general]** |

**Why the derivative matters:** every $\delta$ contains $g'(z)$ as a factor. If $g'$ is close to 0 everywhere (sigmoid for large $|z|$), the error vanishes on its way back — the **vanishing gradient** problem; if it is much larger than 1, the product explodes (slide 17).

![AI44-slide24.png](attachments/AI44-slide24.png)

---

<a id="3-the-fully-worked-class-example-reproduced-number-by-number"></a>
## 3. THE fully worked class example (reproduced number by number)

![AI44-example-edges.png](attachments/AI44-example-edges.png)

**Network (edge weights, identity activation):** 2 inputs with values $1,1$; **3 hidden neurons**;
- $h_1 = in_1\cdot w_{111} = 1$, $h_2 = in_1\cdot w_{112}+in_2\cdot w_{121}=2$, $h_3 = in_2\cdot w_{122}=1$,
- $out_1 = h_1 w_{211}+h_2 w_{221} = 6$, $out_2 = h_1 w_{212}+h_3 w_{231} = 4$, $out_3 = h_2 w_{222}+h_3 w_{232} = 6$.

All weights initially: $w_{111}=w_{112}=w_{121}=w_{122}=1$, $w_{211}=\dots=w_{232}=2$. Observed (red): $\mathbf{t=(4,4,2)}$.

**Step 1 — forward pass (as above):** $o=(6,4,6)$.

**Step 2 — loss** (the sheet uses factor $\tfrac13$):

$$L=\tfrac13\big[(6-4)^2+(4-4)^2+(6-2)^2\big]=\tfrac13(4+0+16)=\tfrac{20}{3}=6.67 .$$

Errors: $e=(2,\,0,\,4)$.

**Step 3 — deltas of the output weights** ($\tfrac{\partial L}{\partial w}=\tfrac{2}{3}\,e_i\cdot(\text{input of that edge})$):

| weight | computation | gradient |
|---|---|---|
| $w_{211}$ | $\tfrac13\cdot2\cdot2\cdot(in_1 w_{111}=1)$ | $4/3$ |
| $w_{212}$ | $\tfrac13\cdot2\cdot0\cdot1$ | $0$ |
| $w_{221}$ | $\tfrac13\cdot2\cdot2\cdot(h_2=2)$ | $8/3$ |
| $w_{222}$ | $\tfrac13\cdot2\cdot4\cdot2$ | $16/3$ |
| $w_{231}$ | $\tfrac13\cdot2\cdot0\cdot1$ | $0$ |
| $w_{232}$ | $\tfrac13\cdot2\cdot4\cdot1$ | $8/3$ |

**Step 4 — deltas of the hidden weights** (each hidden neuron collects the errors of **all** outputs it feeds):

| weight | computation | gradient |
|---|---|---|
| $w_{111}$ | $\tfrac13\cdot2\,[\,e_1\cdot in_1 w_{211}+e_2\cdot in_1 w_{212}\,]=\tfrac13\cdot2(2\cdot1\cdot2+0)$ | $8/3$ |
| $w_{112}$ | $\tfrac13\cdot2\,[\,e_1\cdot in_1 w_{221}+e_3\cdot in_1 w_{222}\,]=\tfrac13\cdot2(4+8)$ | $8$ |
| $w_{121}$ | $\tfrac13\cdot2\,[\,e_1\cdot in_2 w_{221}+e_3\cdot in_2 w_{222}\,]=\tfrac13\cdot2(4+8)$ | $8$ |
| $w_{122}$ | $\tfrac13\cdot2\,[\,e_2\cdot in_2 w_{231}+e_3\cdot in_2 w_{232}\,]=\tfrac13\cdot2(0+8)$ | $16/3$ |

**Step 5 — update with $\alpha = 0.1$** ($w \leftarrow w-\alpha\,\partial L/\partial w$):

| weight | old | new (exact) | sheet (2 dec.) |
|---|---|---|---|
| $w_{211}$ | 2 | $2-0.1333=1.8667$ | 1.87 |
| $w_{212}$ | 2 | 2 | 2 |
| $w_{221}$ | 2 | $1.7333$ | 1.73 |
| $w_{222}$ | 2 | $1.4667$ | 1.47 |
| $w_{231}$ | 2 | 2 | 2 |
| $w_{232}$ | 2 | $1.7333$ | 1.73 |
| $w_{111}$ | 1 | $0.7333$ | 0.73 |
| $w_{112}$ | 1 | $0.2$ | 0.2 |
| $w_{121}$ | 1 | $0.2$ | 0.2 |
| $w_{122}$ | 1 | $0.4667$ | 0.47 |

**Step 6 — new forward pass and loss:**

| | sheet (rounded weights) | exact weights |
|---|---|---|
| $out_1$ | 2.0571 | 2.0622 |
| $out_2$ | 2.4 | 2.4 |
| $out_3$ | 1.4011 | 1.3956 |
| **new loss** | **2.2312** | **2.2268** |

**Loss falls from 6.67 to ≈2.23 — to about one third.** ✓

*Verified by recomputation (Python).* **Discrepancy found and explained:** the sheet's second forward pass uses the weights **rounded to two decimals**; with the exact weights the new loss is 2.2268 instead of 2.2312. Everything else (outputs 6/4/6, loss 20/3, all ten gradients, the new weights) matches exactly.

![AI44-example-solved1.png](attachments/AI44-example-solved1.png)

> **What to write in the exam:** (1) forward values, (2) loss with the stated factor, (3) error vector, (4) **one** gradient per requested weight with the chain-rule factor written out, (5) new weight(s) with $\alpha$ stated. One line per weight; no prose.

---

<a id="4-a-second-smaller-example-2-2-1-with-sigmoid-own-verified"></a>
## 4. A second, smaller example — 2-2-1 with sigmoid (own, verified)

**Network:** 2 inputs $(x_1,x_2)=(1,1)$; 2 hidden neurons with sigmoid; 1 output with sigmoid; no bias; MSE $=\tfrac12(t-o)^2$; target $t=1$; $\alpha=0.5$.
Weights: $w_{11}=0.5,\ w_{12}=0.1$ (into $h_1$), $w_{21}=0.3,\ w_{22}=0.4$ (into $h_2$), $v_1=1.0,\ v_2=-0.5$ (into the output).

**Forward:**
- $z_1 = 0.5+0.1 = 0.6 \Rightarrow h_1=\sigma(0.6)=0.6457$
- $z_2 = 0.3+0.4 = 0.7 \Rightarrow h_2=\sigma(0.7)=0.6682$
- $z_o = 1.0\cdot0.6457 + (-0.5)\cdot0.6682 = 0.3116 \Rightarrow o=\sigma(0.3116)=0.5773$
- $L = \tfrac12(1-0.5773)^2 = 0.0894$

**Backward** (using $\sigma'=\sigma(1-\sigma)$):
- $\delta_o = (o-t)\cdot o(1-o) = (-0.4227)(0.2440) = -0.1032$
- $\delta_{h_1} = \delta_o\,v_1\,h_1(1-h_1) = -0.1032\cdot1\cdot0.2288 = -0.0236$
- $\delta_{h_2} = \delta_o\,v_2\,h_2(1-h_2) = -0.1032\cdot(-0.5)\cdot0.2217 = +0.0114$

**Gradients and update ($\alpha=0.5$):**

| weight | gradient | new |
|---|---|---|
| $v_1$ | $\delta_o h_1=-0.0666$ | 1.0333 |
| $v_2$ | $\delta_o h_2=-0.0689$ | −0.4655 |
| $w_{11}$ | $\delta_{h_1}x_1=-0.0236$ | 0.5118 |
| $w_{12}$ | $\delta_{h_1}x_2=-0.0236$ | 0.1118 |
| $w_{21}$ | $\delta_{h_2}x_1=+0.0114$ | 0.2943 |
| $w_{22}$ | $\delta_{h_2}x_2=+0.0114$ | 0.3943 |

**New forward pass:** $o=0.5897$, **loss 0.0842** (was 0.0894) — smaller, as it must be for a small $\alpha$. *Verified by recomputation.*

**What the example teaches:** with sigmoid the derivative is $o(1-o)$ **at every layer**; the output delta carries $(o-t)$, the hidden deltas do **not** contain the target — they only carry the weighted downstream errors.

---

<a id="5-recurring-exam-questions-with-model-answers"></a>
## 5. Recurring exam questions with model answers

> German originals quoted and translated. Task numbers follow the English papers; the booklets number continuously across the whole exam.

<a id="q1-given-a-network-with-the-weights-in-the-nodes-a-compute-the-output-b-transform-it-into-an-equivalent-network-with-the-weights-in-the-edges-c-name-a-feature-that-makes-such-a-transformation-impossible-d-is-this-a-deep-network-ws-2023-24-task-11-ss-2025-task-10"></a>
### Q1. "Given a network with the weights in the **nodes**: (a) compute the output, (b) transform it into an equivalent network with the weights in the **edges**, (c) name a feature that makes such a transformation impossible, (d) is this a deep network?" (WS 2023/24, task 11; SS 2025, task 10)
*DE:* „Betrachten Sie das folgende neuronale Netz mit den Gewichten in den Knoten … Transformieren Sie das in ein äquivalentes Netz mit den Gewichten in den Kanten …"

**Answer.** (a) Node $j$ computes $W_j\cdot(\text{incoming vector})$, so multiply the matrices along the path (with identity activation the network is a product of matrices). (b) Each **row** of $W_j$ becomes one **outgoing edge**, each **column** one incoming edge; write the scalar on the edge. (c) Marked answer: **different values inside one matrix row** (one row must collapse to a single edge weight — a row like $(1,3)$ would need two weights on one edge), and **matrix entries other than 1 in the output layer** (there are no outgoing edges left to carry them). (d) **No** — a deep network needs **at least two hidden layers**; this one has one.

<a id="q2-compute-the-output-for-the-given-input-compute-the-mean-squared-error-for-the-observed-output-update-w-11-with-learning-rate-0-1-ss-2024-task-10-ws-2024-25-task-9-ss-2021-task-6"></a>
### Q2. "Compute the output for the given input. Compute the mean squared error for the observed output. Update w_{11} with learning rate 0.1." (SS 2024, task 10; WS 2024/25, task 9; SS 2021, task 6)
*DE:* „Berechnen Sie die Ausgabe … den gemittelten quadratischen Fehler … Aktualisieren Sie das Gewicht w11 bei einer Lernrate von 0.1."

**Answer (recipe, one line each).** (1) $o_j=\sum_i w_{ij}x_i$ (identity activation) — or with $\sigma$ if the task says so. (2) $\text{MSE}=\frac1m\sum(o-t)^2$ (or $\frac12$; state it). (3) $\partial L/\partial w_{11} = \frac{2}{m}(o_1-t_1)\cdot x_1$ for an output weight — and for a hidden weight multiply by the downstream weight as well. (4) $w_{11}^{\text{new}}=w_{11}-\alpha\,\partial L/\partial w_{11}$.

> **Marked-page discrepancy (SS 2024):** the booklet computes outputs **18, 18**, MSE $=\frac12(6^2+6^2)=\mathbf{36}$ ✓, but then writes $w_{11}^{\text{new}}=6+0.1\cdot6=\mathbf{6.6}$ — i.e. it adds $\alpha\cdot$(residual) without the factor 2 and **without the input factor**, and with the wrong sign. Correct gradient descent gives
>
> $$\frac{\partial E}{\partial w_{11}}=(18-12)\cdot2=12,\qquad w_{11}^{\text{new}}=6-0.1\cdot12=\mathbf{4.8}.$$
>
> If you meet this task, **write the convention explicitly** ("$E=\frac12\sum$, $w\leftarrow w-\alpha\partial E/\partial w$") and then apply it consistently — that is what the marking scheme rewards elsewhere.

<a id="q3-characterise-both-phases-of-the-backpropagation-algorithm-in-words-is-the-error-to-be-minimised-a-training-error-or-a-test-error-ws-2019-20-task-9"></a>
### Q3. "Characterise both phases of the backpropagation algorithm in words. Is the error to be minimised a training error or a test error?" (WS 2019/20, task 9)
**Answer.** *Forward:* attach the input, compute layer by layer with the current weights until the output is known; compare with the target and evaluate the loss. *Backward:* starting at the output, compute for each neuron how much it contributed to the error (partial derivative), propagate this back layer by layer and change the weights proportionally (with learning rate $\alpha$). The minimised error is the **training error** — the test error is only measured afterwards.

<a id="q4-explain-the-aspects-of-backpropagation-with-gradient-descent-why-is-it-an-advantage-that-neural-networks-also-work-with-a-training-error-ss-2023-task-ss-2024"></a>
### Q4. "Explain the aspects of backpropagation with gradient descent." / "Why is it an advantage that neural networks also work with a training error?" (SS 2023, task; SS 2024)
**Answer.** Gradient descent: the impact of a weight is the **partial derivative** of the error; the update is proportional and **negative** to it; the derivative of the activation function must be included; earlier layers get more complicated derivatives (chain rule). Advantage of a **non-zero training error**: driving it to zero means memorising the training data → **overfitting**; the learning rate $\alpha<1$ deliberately does not correct the error to zero (slide 15).

<a id="q5-classify-the-neurons-into-input-hidden-and-output-layer-ws-2020-21"></a>
### Q5. "Classify the neurons into input, hidden and output layer." (WS 2020/21)
**Answer.** Input neurons = one per input variable, pass the value through (identity); hidden neurons = no direct contact with input or output; output neurons = one per output variable. The **bias node** belongs to no layer and always emits 1.

<a id="q6-compute-the-changed-weights-in-the-output-layer-the-updated-weights-x1-x2-x3-of-neuron-x-with-mse-and-learning-rate-0-01-ss-2022-ss-2021"></a>
### Q6. "Compute the changed weights in the output layer / the updated weights x_1,x_2,x_3 of neuron x with MSE and learning rate 0.01." (SS 2022; SS 2021)
**Answer.** $\delta_x=(o-t)\,g'(z_x)$ for the output neuron; $x_i^{\text{new}}=x_i-\alpha\,\delta_x\,(\text{input}_i)$. For a hidden neuron $x$: $\delta_x=g'(z_x)\sum_k w_{xk}\delta_k$ first, then update. Grade-relevant: **the factor 2 of the square**, the **input value**, and the **learning rate**.

<a id="q7-name-2-reasons-why-nonlinear-functions-must-be-considered-when-the-changed-weights-are-computed-ss-2021-task-6b"></a>
### Q7. "Name 2 reasons why nonlinear functions must be considered when the changed weights are computed." (SS 2021, task 6b)
**Answer.** (1) With linear activation the whole network collapses to one linear map — extra layers add nothing; (2) the derivative of a nonlinear activation is a factor in every $\delta$, so the weight change depends on the activation's slope (and nonlinearity is what allows learning non-linearly separable functions such as XOR).

<a id="q8-why-does-the-perceptron-fail-on-xor-and-what-does-a-deep-network-do-differently-concept-question"></a>
### Q8. "Why does the perceptron fail on XOR, and what does a deep network do differently?" (concept question)
**Answer.** The perceptron is a **single linear threshold**: XOR is not linearly separable, so no weight choice solves it (Minsky 1971). A **deep feed-forward network** with hidden layers and nonlinear activations can represent XOR (and all logical functions) and is trained by backpropagation.

<a id="q9-why-is-dropout-used-and-what-does-it-change-in-training-slide-25"></a>
### Q9. "Why is dropout used, and what does it change in training?" (slide 25)
**Answer.** To **avoid overfitting**: the input is fed several times, each time a random set of connections is cut; a connection whose removal does not increase the training error is dropped for the future.

<a id="q10-which-parameter-counting-rate-questions-appear-for-a-fully-connected-layer-text-inputs-1-cdot-text-outputs-parameters-weights-biases-for-a-network-sum-over-layers-state-the-bias-convention"></a>
### Q10. "Which parameter counting / rate questions appear?" — for a fully connected layer: (\text{inputs}+1)\cdot\text{outputs} parameters (weights + biases); for a network: sum over layers. State the bias convention.

---

<a id="6-traps-and-true-false-drills"></a>
## 6. Traps and true/false drills

| Statement | Verdict | Reason |
|---|---|---|
| Backpropagation needs a differentiable activation | **True** | the delta contains $g'$ |
| The hidden delta contains $(o-t)$ directly | **False** | only through the weighted sum of downstream deltas |
| Identity activation makes a deep network a single linear map | **True** | composition of linear maps |
| A network with one hidden layer is "deep" in this course | **False** | deep = **at least two** hidden layers |
| The perceptron is trained by backpropagation | **False** | Hebb's rule |
| The perceptron can compute XOR | **False** | Minsky 1971 |
| Bias nodes are connected to the previous layer | **False** | they always feed 1 |
| A too-small learning rate guarantees a good minimum | **False** | slow; may stop early — and the minimum may still be local |
| Correcting the output error exactly to zero is the goal | **False** | overfitting; $\alpha<1$ deliberately slows it |
| Weight matrices in nodes and scalar weights on edges are always convertible | **False** | only if the matrix rows match the outgoing edges |
| MSE factor $\frac12$, $\frac1m$ or $\frac13$ changes the gradient by a constant | **True** | state the convention |
| The forward pass needs the activations of all layers except the input | **False** | the input layer is usually identity |
| Vanishing gradients are caused by the chain rule product | **True** | many factors $<1$ multiply |

---

<a id="7-one-page-recall-sheet"></a>
## 7. One-page recall sheet

- **Neuron:** $a=g(\sum w_j e_j+b)$; **layers:** input/hidden/output; **deep** = ≥2 hidden layers.
- **Forward:** $z=Wa+b$, $a=g(z)$; output $o$; loss MSE (say which factor).
- **Backward:** $\delta^{out}=(o-t)g'(z)$; $\delta^{hidden}=g'(z)\sum w\,\delta^{downstream}$; $\partial L/\partial w=\delta\cdot(\text{input of the edge})$.
- **Update:** $w\leftarrow w-\alpha\partial L/\partial w$; loss must decrease.
- **Activation derivatives:** sigmoid $\sigma(1-\sigma)$; tanh $1-\tanh^2$; ReLU $1_{z>0}$; step not differentiable.
- **Node vs. edge weights:** matrix rows = outgoing edges, columns = incoming edges; not convertible if a weight is shared or the topology does not match.
- **Class example:** outputs 6/4/6, loss 20/3, gradients (4/3, 8/3, 16/3, 8, 8, 16/3 …), $\alpha=0.1$ ⇒ loss 2.23.

---

<a id="sources"></a>
## Sources

- `WS25/class slides/WS2024/AAI4.4.pdf` — slides 8–26 (neuron, layers, forward/backward, gradient descent, node/edge weights, perceptron, deep nets, activation functions, bias, dropout, cross-validation)
- `WS25/class slides/WS2024/AAI4.4exampleBackP.pdf`, `AAI4.4exampleBackPsolved2.pdf` — the class example (2 pages unsolved, 2 pages solved, handwritten)
- `Ref/deeplearningbook/06_mlp.pdf` — **[book]** for the general chain-rule derivation and the XOR argument; the slides cover the same in pictures
- Exams: `finalexamAAI2019SSeng` (phases, training vs test error), `finalexamAAI2019WSeng` (matrices, vector input), `finalexamAAI2020WSeng` (classify neurons), `finalexamAAI2021SSeng` (update weights, nonlinearity), `finalexamAAI2022SSeng` (output-layer weights), `AI2022WSeng` (gradient descent), `finalexamAAI2023SSeng` (gradient descent aspects), `KlausurAAI2023WS` (node→edge, deep?), `KlausurAAI2024SS` (forward/MSE/update), `KlausurAKI2024WS` (forward/update), `KlausurAKI2025SS` (node→edge)
- Cross-check: the whole class example was **recomputed in Python** (exact fractions); the marked pages `LsgKlausurAAI2023WS.pdf` (node→edge task: features (i) different values in one matrix row, (ii) weights ≠ 1 in the output layer) and `LsgKlausurAAI2024SS.pdf` (forward/MSE/update — MSE matches, the $w_{11}$ update does **not**: 6.6 vs. gradient-descent 4.8, explained in Q2) were read
- Images: `attachments/AI44-slide13/14/19/24.png`, `attachments/AI44-example-edges.png`, `attachments/AI44-example-solved1.png`

> Task numbers follow the English papers; the German papers and the handwritten solution booklets number continuously across the whole exam.

Related: [AI Final Exam – Study Guide](exam-prep.md) · [06. Machine Learning Foundations](06-machine-learning-foundations.md) · [08. Optimization and Regularization](08-optimization-and-regularization.md)
