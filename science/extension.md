# A bias sweep fixes the intermediate Slater success exponent

## The regime and its cost

Take the [chain and single-specimen promise](model.md) at the ballistic time of the [singular-value theorem](dynamics.md), with fixed filling strictly between zero and one. Let P★ be the best worst-case probability of success at fixed conditional half-trace error 0 < ε < 1/2 on all pure Slater determinants. No occupied-orbital descriptions, fresh copies or preparation oracles are supplied. The processor may be non-Gaussian and include measurements, arbitrary ancillas and adaptive control.

For g = g_N with gN → 0 and gN^(3/2) → ∞,

    −ln P★ = Θ(gN²).

The constants may depend on the fixed physical parameters and the allowed error. This theorem does not determine the crossover function when gN^(3/2) stays bounded. The [sign discriminator](gaussian_converse.md) applied once costs order g²N³ in the converse exponent, smaller by the vanishing factor gN. Here the same processor must work at many different biases. Comparing its success at successive biases recovers the missing factor.

## 1. A family of admissible inputs

Put τ = gN. The [singular-mode supply](gaussian_converse.md#apply-the-singular-mode-supply-of-the-chain) gives r = Θ(N) disjoint low/high pairs of right singular vectors. The corresponding ratios k_j of high to low singular values obey

    c₁ τ ≤ ln k_j ≤ c₂ τ

for fixed positive constants and all large N. The lower bound follows from k_j ≥ (exp(αN sinh g)−2η_N)² with exponentially small η_N. The upper bound follows from the one-particle similarity transform to the Hermitian chain, which bounds both the propagator norm and its inverse norm by exp(g(N−1)). Choose fixed spectator singular modes as in that supply argument.

Let q(s) = exp(s)/(1+exp(s)), 0 ≤ s ≤ 1. Occupy in each pair the orbital with amplitudes √(1−q(s)) on the low mode and exp(iθ_j)√q(s) on the high mode, with independently variable phases. Disjoint supports make their exterior product with the spectators a unit Slater. In the ordered pair-occupation basis x ∈ {0,1}ʳ the squared amplitude is

    μ_s(x) = exp(s |x|) / (1+exp s)ʳ,

where |x| counts high modes. The ideal normalized output uses left singular modes with the same phases and independent probabilities q(s+2 ln k_j). The wedge order is fixed on both sides to preserve the pair phases.

There are constants a > 0 and ρ < 1, uniform in s and large N, such that every ideal output bit has each outcome probability ≤ ρ and the ideal mean output weight exceeds r q(s) by at least 2a rτ. This follows from a positive lower bound on q′ on the compact range of logits. Set b_s = r q(s) + a rτ. The ideal probability of output weight below b_s is at most

    ζ = 1/(4a² r τ²) = o(1)

by the variance bound r/4. Normalize the ideal output restricted to weights at least b_s, calling the resulting pure vector v(s,θ). Its trace distance from the ideal is at most √ζ. On each accepted input the projection onto v therefore succeeds with probability at least 1−ε−√ζ. A test based only on the mean could miss this, since a small admixture of an all-low output can move the mean by order εr.

## 2. What independent phases exclude

Let A_l be the Kraus operators of the successful map, with Σ A_l† A_l ≤ I. The positive complement supplies a failure effect. Define w(x) = Σ_l ‖A_l|x⟩‖² in the paired input basis, including **all** successful outputs. Each w(x) lies in [0,1]. Averaging success over uniform θ gives

    P(s) = Σ_x μ_s(x) w(x).

This same function w must serve every s. If any input has zero success the desired converse already holds.

For the projection test compress each A_l to the paired output basis and write its entries as A_l(y,x). The test amplitude is a sum of monomials exp(i θ·(x−y)), with coefficients

    conjugate(v_y(s,0)) A_l(y,x) √μ_s(x).

Averaging the squared modulus deletes cross terms except within the same shift t = y−x ∈ {−1,0,1}ʳ. Thus the averaged joint test-and-success probability is a sum over l,t of squared inner products of v(s,0) with vectors z_(l,t). At y = x+t the latter vector has entry A_l(y,x)√μ_s(x), zero elsewhere. The map from x to x+t is injective. Consequently Σ ‖z_(l,t)‖² ≤ P(s), even if some success leaves the paired output subspace.

If h coordinates of t are nonzero, those h output bits are fixed. Their joint probability in the untruncated target is at most ρʰ. By Cauchy–Schwarz the corresponding squared inner product is at most ρʰ ‖z_(l,t)‖²/(1−ζ). Choose a fixed integer H with ρ^(H+1) ≤ 1/16. For large N all h > H together contribute at most P(s)/8. For h ≤ H a term in the inner product must come from |x| ≥ b_s−H. Cauchy–Schwarz on this restricted sum and the same injectivity bound give

    (1−ε−√ζ−1/8) P(s) ≤ Σ_(|x|≥b_s−H) μ_s(x) w(x).

The left coefficient is at least 1/4 for large N. This estimate is relative to success, however small its probability. The method uses phase integration as a mathematical test and imposes no covariance assumption on the actual processor.

## 3. Success must climb with bias

For δ > 0 and s+δ ≤ 1, Taylor expansion of ln(1+exp s), whose second derivative is at most 1/4, gives

    ln(μ_(s+δ)(x)/μ_s(x)) ≥ δ(|x|−r q(s)) − r δ²/8.

Set δ = aτ. On the required tail the right side is at least (7/8)a²rτ² − aτH, hence at least a²rτ²/2 for all large N. It follows that

    P(s+δ) ≥ exp(a²rτ²/2) P(s)/4.

Since rτ² diverges, the logarithm of the factor is eventually at least a²rτ²/4. Iterate from zero for floor(1/δ) steps. Success at the endpoint is at most one. Therefore P(0) ≤ exp(−Ω(rτ)). The worst success is at most this average, which proves the desired upper bound on P★.

Conversely the exact filter K/‖K‖ for the m-particle operator K is a contraction and has minimum success at least 1/κ(K)². The one-particle norm bounds give ln κ(K) ≤ 2mg(N−1). This proves the matching order even with zero conditional error. The [implementation account](implementation.md) explains the orbital decomposition, helper modes, gate synthesis and per-attempt costs. A failed attempt can consume the unknown specimen.

## Comparison and checks

The [probabilistic transformation and discrimination literature](../references/RELATED_WORK.md) supplies the operational setting. Here independent continuous phases separate changes to the occupied pairs, while the likelihood comparison uses the conditional guarantee at every bias. The argument retains the original [deterministic approximation](gaussian_approximation.md) below the threshold and makes no claim about a sharp coefficient at the threshold.

Run `python verification/check_extension.py` with NumPy. It checks phase averaging against a direct finite Fourier sum for a trace-decreasing map with leakage, and tests the likelihood inequality on all input weights.
