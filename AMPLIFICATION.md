# Amplification: exact constraints on a possible proof

The following lemmas are proved here to clarify which transformations might actually convert one Beal counterexample into an infinite set of ordinary abc exceptions. They are not a proof that such a transformation is impossible in general. The finite-field Goldbach papers motivate separating algebraic obstructions, local arithmetic and global counts.

## 1. The full power-defect estimate for exponentiation lifts

Assume ordinary abc. Fix positive coprime a<c and let b=c-a. For every positive integer n put T_n=c^n-a^n and F_n=T_n/b. The triple (a^n,T_n,c^n) is coprime. Define D(m)=m/rad(m), an integer.

For every epsilon>0, abc gives

    c^n <= K_epsilon [rad(ac) rad(T_n)]^(1+epsilon).

Therefore

    D(T_n) <= rad(ac) K_epsilon^(1/(1+epsilon)) c^(n epsilon/(1+epsilon)).

Since F_n divides T_n, the valuation formula D(m)=product p^(v_p(m)-1) over primes dividing m shows D(F_n)<=D(T_n). Taking logarithms, dividing by n, then taking limsup and letting epsilon tend to zero gives

    lim_(n->infinity) log D(T_n)/n = lim log D(F_n)/n = 0.

Also log F_n/n -> log c, so log rad(F_n)/n -> log c. This holds for ALL positive indices, not just primes eligible for the disjoint-support argument in abc__Beale. In particular the quality of the primitive sums (a^n,T_n,c^n) tends to 1 under abc. No fixed high-quality gap can arise merely from taking powers, regardless of perfect-power structure in the seed, unless one finds an additional identity forcing a positive asymptotic repeated-factor defect in these numbers. This is a quantitative target, not an unconditional exclusion of such additional identities.

## 2. Polynomial-value rigidity outside finitely many primes (unconditional)

Lemma. Let f in Z[t] be a nonzero polynomial, e>=2, S a finite set of rational primes. Suppose for every sufficiently large integer t with f(t)!=0 and every p outside S we have e | v_p(f(t)). Then f is a constant times an e-th power in Q[t].

Proof. Factor f=c product g_j^m_j over Q[t], taking pairwise distinct primitive irreducible nonconstant g_j in Z[t]. Suppose e does not divide some m_j. By Schur's theorem a nonconstant integer polynomial has infinitely many prime divisors of its nonzero values. For completeness: if all such primes belonged to a finite set P, choose u with g_j(u)!=0 and let M be the product of P. The nonconstant integral polynomial g_j(u+g_j(u) M v)/g_j(u) is congruent to 1 modulo every p in P. For sufficiently large v its absolute value exceeds 1, giving a prime outside P dividing a nonzero g_j-value, contradiction.

Choose a prime p dividing some g_j(t_0) outside S, the prime divisors of the numerator and denominator of c, the leading coefficients, the discriminant of g_j, and every nonzero resultant Res(g_j,g_l) for l!=j. All exclusions are finite, since characteristic zero irreducibles are separable. Then t_0 is a simple root modulo p, and no other factor vanishes there. Exactly one of the p choices t_0+p h modulo p^2 makes g_j(t_0+p h) vanish modulo p^2. Choose any other. All sufficiently large integers in that residue class have v_p(g_j(t))=1, v_p(g_l(t))=0 for l!=j, and v_p(f(t))=m_j, violating the hypothesis. Hence every m_j is divisible by e. QED.

Corollary (stronger obstruction to polynomial deformation). Let F,G,H in Z[t] be nonzero pairwise coprime over Q[t], with F+G=H and at least one nonconstant. There cannot be fixed x,y,z>=3 and a finite set S such that, for every sufficiently large integer t, the valuations of F(t),G(t),H(t) at every prime outside S are respectively multiples of x,y,z.

Indeed the lemma yields polynomial factorizations F=c_1 U^x, G=c_2 V^y, H=c_3 W^z. Put D=max(deg F,deg G,deg H)>0. Mason-Stothers gives

    D <= deg rad(FGH)-1
      <= deg F/x + deg G/y + deg H/z -1
      <= D(1/x+1/y+1/z)-1 <= D-1,

a contradiction. The same argument applies when the hypothesis holds throughout an infinite arithmetic progression, by substituting t=u+Mv with M>0.

Scope: this excludes dense polynomial deformations even if only the integer VALUES are required to have Beal power multiplicities away from finitely many primes, rather than being formal powers. It does not exclude sparse parameter values, rational functions with varying complexity, or other arithmetic constructions. Nor does it rule out amplification into ordinary abc triples without all three terms being powers. This is a refinement of the Mason obstruction from abc_Beale, not a claim of logical independence.

## 3. Prescribed local prime support cannot by itself finish pairwise-coprime signatures

Fix pairwise coprime x,y,z>=3. At any finite set of primes, prescribe for each prime one of A,B,C to have a given positive valuation and require the other two to be units. There is always a solution in the corresponding p-adic integers satisfying these conditions (not necessarily a common integer solution).

Proof at p: start with the prescribed coordinate zero modulo p. The remaining equation has unit solutions because the other two exponents are coprime: the map (u,v)->u^m/v^n on F_p^* is surjective by Bezout, so the right-hand ratio 1 or -1 is possible. At least one derivative in these two unit coordinates is nonzero modulo p, because p cannot divide both coprime exponents. Set the prescribed coordinate equal to p^r, r the desired positive valuation. Fix the other unit not selected for lifting at a representative of its residue class. Hensel's lemma solves uniquely for the selected coordinate within its residue class, preserving its unit property. CRT combines the resulting congruences modulo any finite prime powers. QED.

This extends the local point count in abc_Beale/prime_factors.md to arbitrarily prescribed positive valuations at the primes in a finite list, so long as one chooses exactly one divisible base per prime. It is compatible with the absence of integral solutions; the necessary step is a global constraint coupling infinitely many primes or archimedean sizes.

## 4. Open constructive directions

1. Use a hypothetical minimal primitive solution as the input to an arithmetic construction, not a polynomial family with fixed signature and dense integer parameter. A promising criterion is a sequence of pairwise coprime positive sums with height tending to infinity and radical logarithm <= (1-delta) log(height) for a fixed delta>0. It need not preserve Beal signatures. Any proposed construction should prove primitivity, height growth and this radical estimate explicitly.
2. Investigate whether the signed two-cube descent in abc__Beale/TWO_CUBES.md can be made iterable by a different invariant, rather than expecting the middle square to become another cube. Its single auxiliary triple has quality nearly 2 but is compatible with ordinary abc. An iteration needs a uniform quality gap and distinct heights.
3. Develop global constraints from cyclotomic factorization, Frey curves and integral points. Multiplication of a rational point on an elliptic curve generally produces denominators with exponents 2 and 3, not three Beal powers; the familiar Mordell identity with denominator exponent 6 has reciprocal-exponent sum 1. Do not mistake this critical signature for a contradiction with abc.
4. Audit and use externally verified signed classifications, including any recent work on (3,5,7). The numerical extension in README deliberately retains this signature. Improving the finite bound, while useful, cannot remove the dependence on a numerical abc constant unless one separately derives such a constant or another decisive global argument.

Current state: **no complete ordinary-abc implication**. These lemmas delimit failed methods and the exact requirements of a successful amplification. No assertion of literature novelty or formal verification is made for them.
