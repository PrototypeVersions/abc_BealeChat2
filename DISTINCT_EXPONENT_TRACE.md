# Distinct exponents: the (3,4,p) modular reduction and its good-prime limitation

10 December 2026. This is a pivot from repeated exponents. No complete proof of ordinary abc => Beal is claimed. We use the published work of Freitas–Naskręcki–Stoll (FNS), *The generalized Fermat equation with exponents 2, 3, n*, Compositio Mathematica 156 (2020), 77–113, specifically Lemma 2.3, Proposition 2.4, Tables 1–3 and Lemma 6.1. [Published article](https://www.cambridge.org/core/journals/compositio-mathematica/article/abs/generalized-fermat-equation-with-exponents-2-3-n/DAB951488A355980D5144CB78D6678AF); [authors' final text](https://mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf). The relevant printed pages 6, 9, 10 and 21 were inspected. No recent unestablished theorem is used.

## 1. Exact uniform finite reduction for large prime exponents

Suppose u^3+v^4=c^p is primitive, u,c signed and v>1, |u|,|c|>1, p>=47 prime. All orientations of the signature with one fourth power are included. As in PRIME_DIVISORS.md, set a=v^2, b=u. The Frey curve F has equation y^2=x^3+3u x-2v^2. FNS implies F^(d)[p] is isomorphic to E[p], where d is in D={-6,-3,-2,-1,1,2,3,6} and E belongs to the seven listed models. Because a is a square, Tables 1–2 restrict d to {-2,6} for 27a1, {1,-3} for 54a1 and {-3,6} for 96a1. Retain all eight twists for each of the other four models, an intentionally generous list of 38 pairs.

For q in {5,7,11,13,17,19,37}, define the exact integer trace set T_q as in PRIME_DIVISORS.md: for every pair (u,v) mod q with u^3+v^4 != 0 include the Froybenius trace of y^2=x^3+3u x-2v^2; include the integer chi_q(-3)(q+1) for multiplicative reduction. The latter is the correct split sign by the node computation in PRIME_DIVISORS.md. Since q != p and all the reference curves have good reduction at q, necessarily

    chi_q(d) a_q(E) = t mod p for some t in T_q.

Compute T_q and the seven traces by elementary exact finite-field point counts. Discard a pair when the target trace is not in T_q and every absolute difference from T_q is smaller than 47; all discarded pairs meet the latter condition. The actual computation returned:

    q       remaining pairs     maximum difference for newly discarded pairs
    5             33                      7
    7             21                     12
    11            19                     18
    13            18                     17
    17            15                     24
    19            14                     14
    37            13                     43

Thus for every prime p>=47 the surviving list of pairs is contained in

    (27a1,-2), (27a1,6),
    (288a1,d) for d in D,
    (864a1,-3), (864b1,-6), (864c1,2).

The bound 43 checks that no eliminated difference could be a nonzero multiple of p. This is a uniform finite calculation, not a finite search over p. It is intentionally not a claim that every surviving pair actually satisfies all FNS conditions. The verifier verify_distinct_trace.js reproduces the point counts and differences.

When p=1 mod 12, FNS Lemma 6.1 removes both CM models 27a1 and 288a1 for nontrivial primitive solutions. Therefore only the THREE pairs

    (864a1,-3), (864b1,-6), (864c1,2)

remain for every such p>=47. If p=1 mod 3 alone remove 27a1; if p=1 mod 4 alone remove 288a1. These restrictions use the established published theorem, not any asserted general non-split-Cartan exclusion.

Tables 1–3 also give explicit local restrictions for these three remaining pairs. For 864a1 with d=-3, v is even and u=1 or 5 mod 8 (row 2); u=1 mod 3 and v^2=1 or 4 mod 9 (row 7, since a square cannot be +/-3 mod 9). For 864b1 with d=-6, either v is even and u=3 or 7 mod 8 (row 2), or v is odd and u=6 mod 8 (row 6); u=0 mod 3 and v^2=1 or 7 mod 9 (row 5). For 864c1 with d=2, v is odd and u=2 mod 8 (row 5); u=0 mod 3 and v^2=1 or 7 mod 9 (row 5). In these cases c is coprime to 6: at 2 this follows from the parity constraints; at 3 the corresponding residues give c^p=1 or 2 mod 3, nonzero. These are necessary restrictions only.

## 2. Why adding the p-th-power condition to a single good-prime trace test cannot help

Let q>=5 be prime, p>=5 prime and p not divide 12. Let (u,v) be any nonzero pair modulo q, with C=u^3+v^4. For r a nonzero residue, use the weighted rescaling

    (u,v) -> (r^4 u,r^3 v), C -> r^12 C.

The elliptic curves before and after rescaling are isomorphic over F_q by the change x->r^2 x, y->r^3 y. For C!=0, choose a positive integer k with 12k+1 divisible by p and set r=C^k. Then r^12 C=(C^((12k+1)/p))^p. This realizes the exact same Frobenius trace by a pair whose sum is a p-th power modulo q. For C=0 no rescaling is needed. Local primitivity of the pair is unchanged. This proof works in any commutative ring for which C is a unit and r=C^k; in particular it works modulo all powers of q in the good-reduction branch.

Thus imposing the p-th-power residue condition alone cannot reduce the attainable traces at any one auxiliary prime, including primes q=1 mod p. A sieve that normalizes the fourth-power base by arbitrary weighted scaling and then imposes the power condition without allowing its change by r^12 is invalid. An exploratory such normalization gave apparent exclusions at p=13,q=53,131,157; full pair enumeration corrected all three. No exclusion is claimed from those tests.

## 3. Three explicit nonprimitive families surviving every good-prime test simultaneously

There is a stronger reason that the three models remaining in section 1 are difficult to remove. Their indicated quadratic twists are exactly the Frey curves of the following integer pairs:

    E       d       u       v       D0=u^3+v^4
    864a1   -3     -9       9       5832 = 2^3 3^6
    864b1   -6   -288      72       2985984 = 2^12 3^6
    864c1    2     32       8       36864 = 2^12 3^2

Verification: the reference short Weierstrass equations are y^2=x^3-3x+6, y^2=x^3-24x+48, y^2=x^3+24x-16 respectively. Quadratic twist by d multiplies the linear coefficient by d^2 and constant by d^3. In each row the resulting coefficients are 3u and -2v^2. The three values of D0 follow by direct integer arithmetic.

For any prime p>=5 choose k>=1 with p|(12k+1) and put r=D0^k. Define integers

    U=r^4 u, V=r^3 v, W=D0^((12k+1)/p).

Then U^3+V^4=W^p exactly. They are not primitive; their common prime factors are contained in {2,3}, and at least one common prime exists. For every prime q>=5 they are q-adic units, so satisfy local primitivity and the full power equation over Z_q. Moreover their Frey curve is Q-isomorphic to E^(d) via weighted scaling, so its d-twist is Q-isomorphic to E (twist by d^2). It has the same p-torsion representation and every good-prime trace as E^(d), not just the same residue trace. These examples are simultaneous, not independent choices at different primes.

Consequently no collection of good-prime local equation tests and local Frey trace congruences at q>=5 can eliminate these pairs on its own, even if one adds the p-th-power condition at every prime or examines all such primes. The examples do not satisfy global primitivity or the necessary 2-adic/3-adic primitive conditions of section 1. This is not a proof that the full modular method cannot succeed: it expressly leaves the bad-prime conditions, symplectic restrictions involving a specified global isomorphism, global modular-curve rational-point arguments, and additional arithmetic hypotheses available. It also does not assert that there are primitive solutions.

## 4. Strategic conclusion

The explicit examples explain why increasingly many ordinary good-prime tests cannot resolve the remaining non-CM cases, even though they may remove some other twists. The next genuinely useful target is to combine the required primitive local types at 2 and 3 with the global p-torsion isomorphism, or to exploit the fact that the discriminant of a genuinely primitive Frey curve has a prime divisor >=5 (by the prior restrictions), whereas the reference model does not. Ordinary abc provides a finite height bound but does not prove such an isomorphism impossible. We have not obtained a proof of any entire new exponent signature. The exact finite computation and explicit obstruction are recorded here without a claim of originality, and require independent verification before publication.
