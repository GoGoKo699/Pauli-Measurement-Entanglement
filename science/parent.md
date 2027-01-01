# From a parent measurement to correlations

[Science guide](README.md) · [Next](boundary.md)

## Task

Let P range over all unsigned strings of I, X, Y and Z with exactly k nonidentity sites on n qubits. Write d = 2^n and M = binomial(n,k) 3^k, with 1 ≤ k ≤ n. A single POVM is measured before P is revealed. Only classical data remain. After seeing P, classical processing must realize the two effects (I ± ηP)/2 on every input state. Maximize the common visibility η.

For depth b, each nonzero effect divided by its trace must be a convex mixture of states that are products across blocks of at most b qubits. The partition may vary. Depth one means fully separable effects. The output data size and implementation cost are unrestricted.

## Seed identity

The optimum is the maximum, over allowed states ρ, of

> `A(ρ) = (1/M) Σ over weight-k P of |tr(ρP)|.`

This uses the Pauli compatibility principle of [McNulty, Facchi and Pascazio](../references/README.md). The direct argument here also keeps track of the effect-depth constraint.

For effects Eᵧ and response biases tᵧ(P) in [−1,1], their signed sum must be ηP. Trace against P, divide by d and average over P. The result is bounded by the average of A(Eᵧ/tr Eᵧ) with weights tr Eᵧ/d. This is no larger than the maximum above. Continuous outcomes can equivalently be postprocessed into a joint string of signs for the finite menu, drawing the marginal postprocessings independently given the outcome.

For the reverse inequality, fix ρ. Form effects QρQ/d over all unsigned Pauli strings Q, including identity. Pauli averaging gives their sum I. For P report the commutation sign of Q with P times the sign of tr(ρP). Take either sign on a zero. The signed sum equals |tr(ρP)|P, since only the Pauli coefficient of P survives the character average. In detail, for any distinct strings P and P′, a Pauli anticommuting with their product pairs the summands with opposite characters. Randomize the seed by a uniform permutation of sites and independent local Clifford rotations, recording the choice. These operations permute the weight-k Paulis transitively up to sign, so the averaged coefficient is A(ρ) for every P. They preserve the allowed depth, as does Pauli conjugation. Convexity allows restriction to pure block products when maximizing A.

## The separable benchmark

For a single pure qubit the three absolute Bloch components sum to at most √3. For each fixed support of size k, averaging a product state over all axis choices therefore gives at most 3^(−k/2). Equality holds simultaneously on all supports for identical pure spins pointing along (1,1,1)/√3. The identity above proves exact optimality at depth one. Such a parent can also be implemented by independent local Pauli orbits of that one-spin seed.
