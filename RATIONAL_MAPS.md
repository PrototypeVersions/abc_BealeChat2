# Continuation: rational-map amplification and exact height bounds

No proof of ordinary abc => Beal is obtained here. The following results are independent of any claim that abc itself has been proved. No literature priority or Lean formalization is claimed.

## 1. Rational-map obstruction to formal preservation of Beal signatures

Let f:P^1 -> P^1 be a nonconstant rational map over Q of degree d. On the source give 0,1,infinity weights x_0,x_1,x_infty >=3 and all other geometric points weight 1. On the target give 0,1,infinity weights y_0,y_1,y_infty >=3. Write s_x=sum 1/x_i and s_y=sum 1/y_i. Let m_P denote the local degree of f at P.

The following condition expresses a purely formal lift of power divisibility: whenever P maps to a target boundary point j, require y_j | m_P e_P, where e_P is its source weight. Thus a new point (weight 1) must have local multiplicity divisible by y_j; an old point with valuations divisible by x_i can contribute m_P x_i. This is a sufficient divisor-level condition, not a necessary condition for an exceptional individual numerical evaluation.

**Theorem.** Under this condition,

    d(1-s_y) <= 1-s_x.

Proof. Let T=f^{-1}({0,1,infinity}) as a set of distinct geometric points, N=|T|. Over each target point the local degrees sum to d, so sum_{P in T}(m_P-1)=3d-N. Riemann-Hurwitz for a degree d rational map in characteristic zero gives total ramification 2d-2; hence N>=d+2.

The divisibility hypothesis implies 1/e_P <= m_P/y_{f(P)}. Summing yields

    sum_{P in T} 1/e_P <= d s_y.

On the other hand,

    sum_{P in T} 1/e_P
      = N - sum_{i in {0,1,infinity} intersect T}(1-1/x_i)
      >= N-3+s_x
      >= d-1+s_x.

Rearrangement proves the assertion. QED.

Consequences:

* No degree d>1 map can formally preserve a hyperbolic signature (s_x=s_y<1).
* No degree d>1 map can formally send a hyperbolic signature to another with s_y<=s_x.
* Even permitting arbitrary reduced, not already excluded Beal signatures, the earlier classification bound s_y<=71/105 gives d<=105(1-s_x)/34. In particular s_x>37/105 rules out every d>=2. This includes the difficult (3,5,7) and (3,4,11) signatures. This last application depends on the signed classification inputs in the earlier project.

The theorem extends the polynomial-only Mason obstruction to rational maps and changing signatures. It does not prohibit lifts of a particular exceptional integer triple where extra numerical divisibility is available.

## 2. More general ordinary-abc lifts: the radical budget

We do not actually need a lift to another Beal signature; any fixed positive abc quality gap would suffice if produced infinitely often. Consider primitive positive a+b=c, let t=a/c, and evaluate a fixed degree d rational map f=P/Q, with P,Q integral homogeneous binary forms of degree d, coprime over Q. Its three signed numerator forms are P,Q-P,Q. Write their product as a constant times powers of distinct primitive irreducible homogeneous factors over Q. The sum of degrees of these distinct factors is N=|f^{-1}({0,1,infinity})| over the algebraic closure, counting each root once. Again N>=d+2.

Evaluate at (a,c), and let H' be the height (largest absolute term) after dividing by the common gcd and moving signs to make a positive sum; exclude evaluations giving a zero term. The common gcd of P(a,c), Q(a,c) is bounded by a constant depending on the map alone: Bezout identities on each affine chart, homogenized, express constant multiples of powers of a and c as integer polynomial combinations of P and Q; gcd(a,c)=1. Also max(|P|,|Q|) on the real unit square boundary is bounded below by a positive constant by compactness and absence of common projective roots. Consequently H' is bounded above and below by positive map-dependent constants times c^d.

Let I be the subset of the old three boundary points that lie in the preimage set T. The old factors evaluate to a,b,c up to sign. For every other distinct factor F of degree r the elementary bound |F(a,c)| <= C_F c^r applies. Taking radicals gives

    R' <= C_f c^(N-|I|) product_{i in I} rad(old_i).

If the input has Beal exponents x_i, then rad(old_i)<=c^(1/x_i), giving

    R' <= C_f c^E,
    E=N-|I|+sum_{i in I}1/x_i >= d-1+s_x.

Thus the elementary radical budget, even in the most favorable case N=d+2 and all old points retained, only certifies an asymptotic quality lower bound d/(d-1+s_x). For s_x<1 and d>1 this is strictly less than 1/s_x. In particular as d increases it tends to 1. The missing ingredient is an additional bound on repeated prime factors in the new irreducible factor values. This is a statement about the limits of a proof method, **not an upper bound on actual quality**.

For a composition of maps one can apply the same reasoning to the composite map; its constants may depend on the composite. No claim about asymptotic uniformity of these constants or the actual quality of an orbit is implied. The obstruction in section 1 is exact and has no such issue.

## 3. Exact-height computational extension: 24000

We improve the previous numerical exclusion to

    H > 24000 R^(5/4)

for every primitive Beal solution, subject to the established signature classifications and reported original 16384 exhaustive computation. This is unconditional with respect to abc itself; it is not a bound on the unknown abc constant.

Use the weighted inequality proved in README.md:

    H^d T <= N,
    d=4ijk-5(ij+ik+jk),
    T=(j+k)^(5i(j+k)),
    N=K^(4ijk) k^(5ik) j^(5ij).

For K=24000, K<2^15 implies H<2^(1260/13), so k<=96. For each remaining sorted signature, use exact integer binary search for the largest integer L with T L^d<=N. No upward power-of-two rounding is needed. Retain the previous ceiling L_old=2^ceil(56ijk/d) if k*d<56ijk, else zero. If L<=L_old, the old proof already covers it.

For each j-power u and k-power v bounded by L, the missing i-power is u+v or |u-v|. If v<=L_old, every u<=L_old-v can be skipped because all three terms would then be <=L_old, and so covered by the prior proof. If v>L_old, start at the first nonunit j-base. Binary search finds the first unexcluded base. For surviving pairs, retain only exact power residues; check the missing i-power by integer comparisons, require that all terms are <=L and that their maximum exceeds L_old, and test gcd of the two bases. The C++ root routine uses a floating approximation only as an initial guess; exact overflow-safe integer comparisons correct it to the floor root. All powers of accepted roots are <=L, and sums of evaluated powers are <=2L; the script asserts L<2^126. No floating point decision excludes a candidate.

Executed in this session at K=24000 with the exact-height and pruning algorithm:

    118 4599085623 464434564 2 0

These are respectively number of regions, total pairs in their full rectangles, pairs actually visited after pruning, exact power equalities outside the old height region, primitive equalities. The original 16384 computation and its literature dependencies were not rerun. The 30000 test timed out before completion, so no result is claimed for that value.

Run: python3 verify_exact_extension.py

The search retains (3,5,7) notwithstanding the new preprint claiming its resolution. No unverified new classification is needed. The numerical improvement only matters for quantitative variants of abc, and does not close the ordinary-abc gap.

## 4. Research frontier

The next possible route is to exploit nonformal divisibility in a fixed hypothetical seed, for example via arithmetic of cyclotomic factors or rational points on associated curves, rather than a universal rational map that merely preserves divisor multiplicity. The exact theorem in section 1 prevents an entire class of otherwise attractive symbolic iterations. It is not a proof of independence, and does not eliminate arbitrary arithmetic constructions.
