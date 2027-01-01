# Thirty milestones

[Overview](../README.md) · [Source and bridge](bridge.md) · [Scientific account](../science/README.md)

The first 9 questions build the model needed to understand the result. The remaining 21 follow its proof and implications, from the common measurement built from a state to the optimal rate and required effect depth. Each step uses the preceding one unless a different dependency is listed.

## Background · [Source and worked example](bridge.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M01 | Start | What fixes Pauli weight? | Count nonidentity factors without specifying their positions. |
| M02 | M01 | Why count supports and axes? | Together they enumerate every permitted request. |
| M03 | M02 | What is a binary effect? | Its expectation gives one output probability. |
| M04 | M03 | How does visibility enter? | It scales the difference between the two outcome probabilities. |
| M05 | M04 | What is a parent detector? | One initial POVM supplies every later binary response. |
| M06 | M05 | Which resource remains? | Only a classical outcome can survive to the choice of observable. |
| M07 | M06 | How is depth defined? | Normalize each effect and allow mixtures of small-block products. |
| M08 | M07 | Why can a singlet help? | Two-spin correlations can be large when one-spin expectations vanish. |
| M09 | M08 | Which advantage matters? | A nonzero difference of visibility exponents survives growing size. |

## Results · [From a parent measurement to correlations](../science/parent.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M10 | M09 | How does a response constrain a seed? | Tracing against a requested Pauli gives an absolute-correlation bound. |
| M11 | M10 | Why maximize on pure products of blocks? | Convexity moves the maximum to a component. |
| M12 | M11 | Why conjugate by every Pauli? | The orbit sums to a normalized measurement. |
| M13 | M12 | How do signs isolate a coefficient? | Character cancellation removes every other Pauli term. |
| M14 | M13 | Why average over axes and sites? | The group distributes the mean uniformly across requests. |
| M15 | M14 | How much can separable effects reach? | A Bloch-vector norm bounds the mean per requested site. |
| M16 | M15 | Which spin saturates? | The body diagonal realizes equal magnitude on all axes. |

## Results · [The half-register boundary](../science/boundary.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M17 | M16 | What limits total squared weight? | Hilbert–Schmidt orthogonality relates it to purity. |
| M18 | M17 | Why keep a random subset? | The reduced purity generates a weight-dependent bound. |
| M19 | M18 | What happens below half weight? | The optimized retention probability is physically allowed. |
| M20 | M19 | How does counting fix an exponent? | Binomial entropy leaves only polynomial uncertainty. |
| M21 | M20 | Which amplitudes matter above half? | A pair of local states should spread cross terms uniformly. |
| M22 | M21 | How are those spins found? | Equal coordinate products give equal transition magnitudes. |
| M23 | M22 | What handles destructive interference? | A phase average bounds the absolute cosine contribution. |
| M24 | M23 | Why does normalization matter? | Norm-weighting turns the unnormalized average into an achievable value. |
| M25 | M24 | Where is the phase boundary? | The two exponents join at the maximum of binary entropy. |
| M26 | M25 | What detects a fixed block limit? | A generating polynomial multiplies across blocks. |
| M27 | M26 | Why must the block bound be strict? | Its equality condition contradicts the identity coefficient. |
| M28 | M27 | What about nearly full weight? | Removing identity leaves a strict deficit at every bounded size. |
| M29 | M28 | Why does any growing depth suffice? | Rounding each block weight costs only subexponential support mass. |
| M30 | M29 | Which resources stay unresolved? | The effect-depth theorem leaves physical implementation costs open. |
