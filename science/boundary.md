# The half-register boundary

[Science guide](README.md) · [Checks](../verification/README.md)

## Two upper bounds

Write Aⱼ for the sum of squared Pauli expectations of weight j in a candidate seed. Total purity gives Σ Aⱼ = 2^n tr(ρ²) ≤ 2^n, so the [seed identity](parent.md) and Cauchy–Schwarz imply η ≤ √(2^n/M). There is a stronger bound for light observables. Keep each site independently with probability t in [0,1] and call the retained set S. Then

> Σ t\^j Aⱼ = E\[2\^\|S\| tr(ρ\_S²)\] ≤ E\[2\^\|S\|\] = (1+t)\^n.

Indeed exactly the Pauli strings supported on S contribute to its reduced purity. For a = k/n ≤ 1/2, take t = a/(1−a), giving Aₖ ≤ exp(n h(a)), with h(a) = −a ln a − (1−a) ln(1−a) and zero terms defined by continuity. Since exp(nh(a))/(n+1) ≤ binomial(n,k) ≤ exp(nh(a)), the upper bound on η differs by at most √(n+1) from the separable benchmark. These binomial bounds follow by taking the largest term in a binomial law of parameter k/n.

## Two product branches for heavy observables

Let 1/2 < a ≤ 1. We need two pure qubit states u,v such that

> \|〈u\|v〉\|² = 2(1−a),  
> \|〈u\|σᵢ\|v〉\|² = 2a/3   for each i in \{x,y,z\}.

For their unit Bloch vectors U,V put c = 3−4a. Choose Uᵢ Vᵢ = c/3 for all three components. If c = 0 take U and V on distinct coordinate axes. Otherwise let the squared components of U be y, (1−y)/2, (1−y)/2 with positive roots, and set Vᵢ = c/(3Uᵢ). The squared length of V is c²(1/y + 4/(1−y))/9. At y = 1/3 this is c² ≤ 1, and it diverges as y decreases to zero. Some y gives unit length. The overlap formulas follow from U·V = c and the fact that conjugating by σᵢ changes the signs of the other two components.

Take the unnormalized cat vector

> w(θ) = (u\^⊗n + exp(iθ) v\^⊗n)/√2.

For every weight-k string the cross amplitude has the same modulus B = [2(1−a)]^((n−k)/2) (2a/3)^(k/2). Interpret zero to the zero power as one. Its real contribution is a cosine of amplitude B added to a constant. Averaging the absolute value over θ gives at least 2B/π because a symmetric cosine has median zero. The average squared norm of w is one. Thus a normalized choice attains mean absolute correlation at least 2B/π. Equivalently sample θ with density proportional to the squared norm and keep the angle in the parent record. A maximizing single phase exists by compactness.

Combining with the upper bound gives

> (2/π) B ≤ η ≤ √(n+1) B,  
> ln B = n \[ln 2 − h(a) − a ln 3\]/2.

Hence for every sequence k/n → α the limiting (ln η)/n is −α ln(3)/2 up to α = 1/2 and [ln 2 − h(α) − α ln 3]/2 thereafter. At the junction the exponents agree. Above it the gain over separable effects has positive exponent [ln 2 − h(α)]/2. Visibility still decays exponentially. The construction has a two-branch state across every cut, which need not be a product over small blocks.

## Every fixed block size loses in the heavy regime

For a block of size l define H(z) = Σ over its Pauli strings of z^weight times the absolute expectation. Cauchy–Schwarz gives H(z) ≤ [2(1+3z²)]^(l/2). At z > 1/√3 this is strict. Equality would require purity one and every absolute expectation proportional to z^weight. The identity coefficient fixes the proportionality to one, contradicting (1+3z²)^l > 2^l.

For fixed b, compactness and the finitely many sizes l ≤ b give a common factor κ^l multiplying the bound, where κ < 1 depends only on b and z. The polynomials multiply on products and convex mixtures only reduce the absolute coefficients relative to their averaged bounds. Thus

> M η\_b ≤ z\^(−k) κ\^n \[2(1+3z²)\]\^(n/2).

For 1/2 < α < 1 take z² = α/[3(1−α)]. The right side without κ has limiting log per spin (ln 2 + h(α) + α ln 3)/2, giving a strict exponent gap after division by M. At α = 1 the normalized block bound stays strict as z tends to infinity. Its limiting ratio for size l is at most √(1−2^(−l)), by subtracting the identity contribution from total purity and applying Cauchy–Schwarz to full-weight terms. This convergence of normalized polynomials is uniform over states. Choose a large fixed z so the remaining excess ln(1+1/(3z²))/2 is smaller than −ln κ, which proves the same conclusion even for k/n approaching one.

Conversely any b tending to infinity, capped at n, suffices at the exponent level. Partition into ceil(n/b) nearly equal blocks so the smallest block grows. Choose local weights by rounding each block size times k/n up or down to total k. Use the construction above or the separable seed on each block. Retain just those strings having the specified local weights in the sum for A. Their fraction is the product of the block binomial coefficients divided by binomial(n,k). Its log is o(n) by the same entropy bounds, uniform continuity of h and vanishing rounding error per site. The product of the block visibility bounds also has the desired exponent, since log of each constant-factor loss is bounded and there are o(n) blocks. Finally randomize the parent over permutations and axes as before. This proves sufficiency with a growing depth and necessity along every subsequence at heavy limiting weight.
