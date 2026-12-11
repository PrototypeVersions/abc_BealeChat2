# Eisenstein descent: a stronger necessary height bound

10 December 2026. This is an additional restriction on the two-cube family, not a proof of Beal or of the ordinary-abc implication. The new derivation uses the established modular exclusion of 3-coprime outputs and elementary unique factorization. No claim of literature priority is made.

## 1. Inputs

Suppose u^3+v^3=w^n, where u,v are nonzero signed coprime integers, w>1, and n>=17 is prime. By Kraus's modular restrictions, as stated in Chen–Siksek (2009), Proposition 2.1(iii), 3 divides w. Their Lemma 2.3 gives

    L=u+v=s^n/3, Q=u^2-uv+v^2=3t^n, w=st,
    gcd(s,t)=1, 3|s, 3 does not divide t.

These formulas also follow directly from 3|w, gcd(u,v)=1 and LQ=w^n: gcd(L,Q)=3, v_3(Q)=1. The positivity of L follows from Q>0. In a primitive Beal counterexample with two cubes the third exponent can be reduced to an odd prime n or to 4, and the published signed exclusions through 10^9 already rule out every reduced exponent <=10^9. Thus n>10^9 is prime for the remaining family. We do not assume the recent Jaswal preprint (see below).

## 2. The bound (unconditional given the published modular inputs)

**Proposition.** Put h=v_3(w)>=1. Then

    t >= 3^(2nh-3)/4,
    w > 3^((2n+1)h-5) >= 3^(2n-4),
    w^n > 3^(2n^2-4n).

Proof. Let zeta be a primitive cube root of unity, O=Z[zeta] the norm-Euclidean Eisenstein ring, and lambda=1-zeta. Normalize v_lambda(lambda)=1. We have N(lambda)=3, v_lambda(3)=2, and the six units of O are the sixth roots of unity. Define

    alpha=u+zeta v,
    beta=u+zeta^2 v=conjugate(alpha).

The identity L alpha beta=w^n holds. Any prime element other than lambda dividing two of L,alpha,beta must divide v (by subtracting the two factors, since differences of the third roots of unity are associates of lambda) and then u. This contradicts the integer Bezout identity for u,v. Moreover v_lambda(L)=2nh-2 and v_lambda(alpha)=v_lambda(beta)=1: for alpha use alpha=L-lambda v, with v a lambda-adic unit; beta is its conjugate. Unique factorization therefore gives alpha=epsilon lambda a^n and beta=epsilon' lambda b^n, for units epsilon,epsilon' and a,b in O. Taking norms gives N(a)=N(b)=t. Since n is coprime to 6, every unit of O is an nth power of a unit.

Now use the linear relation

    alpha+zeta beta+zeta^2 L=0.

Divide by lambda and absorb units into the nth powers. There exist X,Y in O of norms t, both lambda-adic units, for which

    X^n+Y^n = -zeta^2 L/lambda.

In fact, writing s=3^h s_0, the right side is an nth power times lambda^(n-3), up to a unit, since 3 is a unit times lambda^2. Its valuation is exactly 2nh-3. Reduction modulo lambda (residue field F_3) and oddness of n imply X+Y=0 mod lambda. Factoring X^n+Y^n by X+Y, the other factor reduces to n X^(n-1), nonzero in F_3. Hence

    v_lambda(X+Y)=2nh-3.

Also X+Y is nonzero, since L>0. Taking norms,

    3^(2nh-3) <= N(X+Y)
                  = |X+Y|^2
                  <= (|X|+|Y|)^2 = 4t.

This proves the first inequality. Since 4<9, t>3^(2nh-5), and s>=3^h. Multiplying gives the second inequality, and taking nth powers gives the third. QED.

The powered height H of the original Beal sum is at least w^n even if the third base was moved across the equality to obtain signed cubes. In particular the estimate is independent of the placement of the exponents.

## 3. Consequence for the earlier auxiliary abc triple

Use the notation and established estimates of [abc__Beale/TWO_CUBES.md](https://github.com/PrototypeVersions/abc__Beale/blob/main/TWO_CUBES.md). That construction yields a primitive positive abc sum U+V=W with W>=t^n and R'=rad(UVW)<W^(1/2+9/(4n)). For the optimal constant K*_(1/4)=sup c/rad(abc)^(5/4) (finite if ordinary abc holds),

    K*_(1/4) > W^(3/8-45/(16n))
              >= t^(3n/8-45/16)
              > 3^[(2nh-5)(3n/8-45/16)].

In particular n>10^9 and h>=1 imply K*_(1/4)>3^(700000000000000000). To check the last comparison, both factors are increasing for n>=10^9, and already at n=10^9 their product exceeds 7*10^17. This improves the previous two-cube lower bound 7^374999997 on the required optimal constant. It is not a universal numerical abc bound and does not contradict ordinary abc, which asserts finiteness rather than an upper numerical value of this constant.

Another consequence is that under ordinary abc, n is bounded on this family at a square-root-in-log(K*) scale, rather than linear in log(K*) as from the earlier bound t>=7. More precisely (2n-5)(3n/8-45/16)< log_3(K*_(1/4)).

## 4. Relation to existing work and limitations

- Chen and Siksek, *Perfect powers expressible as sums of two cubes*, J. Algebra 322 (2009), 638–656, Proposition 2.1(iii) and Lemma 2.3. [Publication record](https://wrap.warwick.ac.uk/id/eprint/27755/). The text of these results was retrieved; the online PDF screenshot endpoint failed, so the layout was not independently inspected. They attribute the modular restrictions to Kraus.
- Bennett, Bruni and Freitas, *Sums of two cubes as twisted perfect powers, revisited*, Algebra Number Theory 12 (2018), 959–999, Theorem 1.1. [arXiv](https://arxiv.org/abs/1702.07827). The previous project's published exclusions through 10^9 are used as inputs.
- Manvir Jaswal, *The generalized Fermat equation x^3+y^3=z^n*, preprint, 2 October 2026, Theorem A, with a later version dated 7 October. [Author page](https://manvirjaswal.github.io/papers/x3-y3-zn/), [version 2](https://hexagonmath.org/2610.00136v2). This manuscript claims to eliminate the entire two-cube family. We have not verified its substantial proof and do not use it as a theorem. If validated, the family addressed here is already settled unconditionally; this elementary bound would then be of methodological rather than case-elimination interest.
- The ordinary untwisted Fermat equation over Q(zeta) has unit solutions, so invoking Fermat's last theorem over Q cannot exclude the Eisenstein relation. In the actual ramified case the relation is twisted by lambda^(n-3), not even an untwisted Fermat equation.

The key phenomenon in section 2 is that a large valuation at a fixed ramified prime in the original solution forces a large valuation of a *root-level linear combination* after descent, because n is prime to the residue characteristic. This forces the root norms, not merely the original powered values, to be large. A possible next step is to investigate this mechanism over higher cyclotomic fields and for mixed signatures, taking care with unit groups, class groups and local ramification. There is no infinite descent or amplification theorem yet.
