# CM branches: rational isogenies and a small-prime polynomial obstruction

11 December 2026. Continuation of DISTINCT_EXPONENT_CM.md. No complete proof of ordinary abc => Beal and no new full signature exclusion. The aim is to use established global uniformity theorems, not a stronger conjecture. This note is conditional on the published FNS reduction and the preceding project deductions; it has not been independently audited.

## 1. Global isogeny exclusion

Use the two CM branches of DISTINCT_EXPONENT_CM.md: a primitive signed solution u^3+v^4=c^p with |u|,v,|c|>1, p>=47 prime, p=7 or 17 mod 24. We have gcd(c,6)=1 and the Frey curve F:y^2=x^3+3u x-2v^2, with residual representation after an allowed quadratic twist isomorphic to that of 288a1 (p=7 mod 24) or 27a1 (p=17 mod 24).

The j-invariant of F is 1728u^3/c^p. Because c is coprime to 6u and |c|>1, this is a nonintegral rational number. CM j-invariants are algebraic integers, so F is non-CM. Its mod-p image is not surjective: the reference CM representation lies in a Cartan normalizer, and twisting by a quadratic character multiplies matrices by scalars, which are already in that normalizer.

Apply the established theorems of Pedro Lemos:
- Serre's uniformity conjecture for elliptic curves with rational cyclic isogenies, Trans. Amer. Math. Soc. (2019), DOI 10.1090/tran/7198, Theorem 1.1.
- Some cases of Serre's uniformity problem, Math. Z. 292 (2019), 739–762, DOI 10.1007/s00209-018-2189-8, Theorems 1.3 (restating the preceding result) and 1.4. Published full text: https://link.springer.com/article/10.1007/s00209-018-2189-8 .

These imply that a non-CM curve over Q with a nontrivial rational cyclic isogeny, or with residual image at any prime contained in a split Cartan normalizer, is surjective at every prime >37. All their relevant hypotheses have just been verified for the contrapositive application.

Consequently F has no nontrivial rational cyclic isogeny of any degree, and its residual image at any prime is not contained in a split Cartan normalizer. This holds also for any quadratic twist of F, though we need only F.

## 2. Two irreducible division polynomials

Define

    f2(X)=X^3+3u X-2v^2,
    f3(X)=X^4+6u X^2-8v^2 X-3u^2.

The roots of f2 are the x-coordinates of nonzero 2-torsion. A rational root gives a rational 2-isogeny. Hence f2 is irreducible over Q. Its discriminant is -108(u^3+v^4)=-108c^p, which has odd 3-adic valuation because 3 does not divide c. Thus its Galois group is S3.

The polynomial 3 f3 is the standard third division polynomial for the short Weierstrass model of F. Its four distinct roots correspond to the four one-dimensional subspaces of F[3]: the two nonzero points of each subspace have the same x-coordinate. A rational root gives a rational cyclic 3-isogeny, already excluded. If f3 were reducible without a linear factor, it would have two irreducible quadratic factors. The pair of roots of either factor corresponds to an unordered pair of distinct lines in the two-dimensional F_3-vector space F[3]. Its preservation by the Galois group forces the mod-3 image into the normalizer of the split Cartan associated to those two lines. This too is excluded by Lemos. Therefore f3 is irreducible over Q.

The reasoning establishes both irreducibilities in both CM branches; it does not require a classification of all mod-3 images.

## 3. A long initial interval with a root modulo every good auxiliary prime

In the p=7 mod 24 branch use f2. In the p=17 mod 24 branch use f3. The following property follows from the FNS representation isomorphism:

    The indicated polynomial has a root modulo every prime q>=5
    with q!=p and 4 sqrt(q)<p.

Proof. If q does not divide c, F has good reduction at q. The exact trace congruence from the FNS isomorphism is a_q(F)=chi_q(d)a_q(E) modulo p. Both integer traces satisfy the Hasse bound. Their difference has absolute value <=4 sqrt(q)<p, so the equality holds over Z.

For E=288a1, the model y^2=x^3+3x has rational 2-torsion at (0,0). Its good reductions at q>=5 have even group order, and the Frobenius trace equality up to sign implies #F(F_q) is even too. Cauchy's theorem gives nonzero rational 2-torsion over F_q, hence a root of f2 modulo q.

For E=27a1, the model y^2+y=x^3-7 has the rational point (3,4) of order three (its tangent intersects with multiplicity three; the slope is 3, or the doubling formula gives x(2P)=3). Its good reductions at q>=5 retain the order-three point. Thus a_q(E)=q+1 modulo 3. The trace equality up to sign implies the characteristic polynomial of Frobenius on F[3] has a root +1 or -1 in F_3: evaluate X^2-a_q(F)X+q at the corresponding sign. The resulting invariant line has a rational x-coordinate, hence a root of f3 modulo q. This argument works also for a negative trace sign and does not assert that F has an F_q-rational point of order three in that case.

If q divides c, set h=v^2/u modulo q, which is defined and a unit by primitivity. The original equation implies h^2=-u, h^3=-v^2. Substitution gives f2(h)=0 and f3(h)=0 modulo q. Thus the polynomial-root assertion also holds at the bad primes in the specified range. No good-reduction trace statement is used there.

This proves the claim without any assertion about q=p (which could be addressed separately). In both branches, there is at least one prime q>=5 not dividing the polynomial discriminant at which the indicated polynomial has no root. Indeed the Galois group of either irreducible polynomial acts transitively on more than one root, and by the orbit-counting lemma it contains a derangement: if every group element fixed at least one point, the identity's larger fixed-point count would force the average above one. Chebotarev gives infinitely many unramified primes with that Frobenius conjugacy class. Hence the least such prime outside {2,3,p} must be at least p^2/16. This is a uniform necessary condition on an auxiliary cubic or quartic field, not a contradiction.

## 4. Why this does not finish the abc implication

We examined whether these irreducible division polynomials can be forced to have a rational root from their very long initial interval of roots modulo primes. The qualitative Chebotarev theorem supplies no sufficiently small prime without a root. The fields and their discriminants vary with the hypothetical counterexample. The ordinary abc bound only says the height is bounded in terms of an unspecified constant; it does not supply a comparison strong enough to force a derangement prime below p^2/16 uniformly. A root at every prime in a finite interval is not equivalent to a rational root. Nor can we invoke the full Serre uniformity or Frey–Mazur conjectures as established results.

This route gives a global arithmetic reduction of the two CM branches to a least-prime-with-no-root problem for explicit irreducible polynomials. It still leaves both branches, other residue classes, and all other signatures unresolved. No new numerical computation or claim of priority is made. The manuscript should not treat this as a proof or as evidence of logical nonimplication. After the many preceding reductions, a continued attack on the full implication is likely to require a new global mechanism rather than additional finite congruences or stronger isolated lower bounds. A focused investigation of this least-prime problem or a fundamentally different approach would be more defensible than open-ended repetition of the existing sieves.
