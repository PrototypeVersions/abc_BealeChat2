# Cross-repository reassessment, 11 December 2026

The full ordinary-abc implication remains unproved. This review uses the current README files of all five companion repositories and the following source arguments: abc_Beale/prime_factors.md, abcBeale/AbcBeale/Barriers.lean, abc__Beale/PRIME_SUPPORT.md and TWO_CUBES.md, abc_BealeChat's independent local counts and full verifier described in its README, and abc_BealeChat2/AMPLIFICATION.md, RATIONAL_MAPS.md, DISTINCT_EXPONENT_CM.md and CM_ISOGENY_OBSTRUCTION.md. This is a targeted mathematical reread, not a line-by-line verification of every file or a rerun of the large censuses. No companion repository was modified. No unestablished external result is used.

## 1. A new bridge: squareclasses, elementary descent and CM isogeny exclusion

In abc__Beale/PRIME_SUPPORT.md, a cube and a square are associated with a Mordell curve; in the newer CM notes, the Frey curve attached to a cube and a fourth power is shown to admit no rational cyclic isogeny. We can use that second restriction in an elementary descent that was not present in the reviewed source arguments.

Suppose

    u^3+v^4=c^p,

where u,c are signed integers, |u|,v,|c|>1, the solution is primitive, and p>=47 is prime in one of the two CM-only classes p=7 or 17 mod 24. Use DISTINCT_EXPONENT_CM.md and CM_ISOGENY_OBSTRUCTION.md as dependencies. In particular c is coprime to 6, the cubic

    f(X)=X^3+3uX-2v^2

is irreducible over Q (otherwise the Frey curve has a rational 2-isogeny), and in the p=7 mod 24 class, 7 divides v. These dependencies use established FNS and Lemos theorems; the project-specific reductions still require independent review.

**Proposition.** In either CM class c cannot be a negative square. A positive square c forces v odd. In the p=7 mod 24 class, c cannot be a positive square either.

### Positive squares and the odd/even split

Suppose c=d^2, d>0 odd, and put M=d^p. Then

    (v^2+M)(v^2-M)=-u^3.

The factors are nonzero and their gcd in absolute value divides 2, because gcd(v,M)=1. If v is even, both factors are odd and coprime, so each is a signed cube, say A^3 and B^3. Then AB=-u and A^3+B^3=2v^2, giving

    f(A+B)=0.

This contradicts irreducibility. Thus v is odd. Both factors are even, exactly one has valuation 1 at 2, and the other has valuation congruent to 2 modulo 3, since their product is a signed cube. Every odd prime valuation in either factor is divisible by 3. Therefore the factor with valuation 1 at 2 is of the form 2A^3 for a nonzero signed integer A, and the other has form 4B^3.

In the p=7 mod 24 class, 7|v by the established prior trace deduction, and 7 does not divide u or d by pairwise coprimality. Reduction of u^3+v^4=d^(2p) modulo 7 shows that M^2 is a cube in F_7^*. Since F_7^*/(F_7^*)^3 has order three, M itself is a cube. Both v^2+M and v^2-M reduce to nonzero cubes (the sign -1 is itself a cube), but the factor 2A^3 cannot be a cube modulo 7, since the only nonzero cubes there are 1 and -1. Contradiction.

For p=17 mod 24 this step is unavailable: the prior trace result forces primes into u rather than v. The odd-v, positive-square case remains open in that class.

### Negative squares

Suppose c=-d^2 with d>0 odd, put M=d^p, and use oddness of p:

    v^4+M^2=(-u)^3.

If v is odd, the left side is 2 mod 8, impossible for a cube. Hence v is even and -u is odd. In the Gaussian integers Z[i],

    (v^2+iM)(v^2-iM)=(-u)^3.

The two factors are relatively prime as Gaussian ideals. A common prime ideal would divide 2v^2 and 2iM, hence lie above 2 by gcd(v,M)=1; the prime 1+i does not divide either factor because their real and imaginary parts have opposite parity. Unique factorization in Z[i] and the fact that cubing permutes its four units imply v^2+iM=alpha^3 for alpha in Z[i]. Conjugating gives v^2-iM=bar(alpha)^3. The norm of alpha satisfies N(alpha)^3=(-u)^3, so N(alpha)=-u. Therefore

    (alpha+bar(alpha))^3 + 3u(alpha+bar(alpha)) - 2v^2=0.

The trace alpha+bar(alpha) is a rational integer. Again f is reducible, contradiction.

This yields a necessary squareclass restriction on the third base, or equivalently an exclusion of some composite exponent cases: in the p=7 mod 24 class no signed primitive solution with exponent divisible by 2p is possible (absorb the even quotient into a square base in the reduced equation). For p=17 mod 24 it excludes the negative output placement of that form and the positive placement with even fourth-power base. The remaining exponent-p case is not excluded. No abc hypothesis or new computation was needed. No novelty claim is made.

Established external input for the no-isogeny step: Pedro Lemos, *Some cases of Serre's uniformity problem*, Math. Z. 292 (2019), 739–762, https://link.springer.com/article/10.1007/s00209-018-2189-8 (and the preceding rational-cyclic-isogeny theorem restated there). The project-specific FNS symplectic and trace reductions are cited in DISTINCT_EXPONENT_CM.md. Elementary Gaussian unique factorization and the cubic identity are used explicitly above.

## 2. What the combined repositories actually suggest

* The formal finite-exemption theorem in abcBeale is a valid and useful limit on arguments using abc only as a size bound. It is not a proof of nonimplication or independence. In particular, it does not forbid an arithmetic amplification of a counterexample.
* abc_Beale and abc__Beale use complete S-unit enumerations, strong local counts and a quality-near-two auxiliary sum. abc_BealeChat supplies an independent 23200 bound and exact repeated-exponent local counts. abc_BealeChat2 adds a 24000 extension (dependent on the reported original census), rational-map and critical-curve limitations, and narrower modular and descent restrictions. These are complementary, but the numerical thresholds and modular restrictions all remain compatible with a finite set of hypothetical exceptions under ordinary abc.
* The local counts are a strong reason not to spend more rounds on bare congruences. The nonprimitive good-prime examples further show why additional trace sieves need genuinely new arithmetic information. The rational-map and exponential-lift results leave open nonformal amplification, but none of the reviewed arguments supplies an invariant permitting iteration with a fixed positive quality gap.
* The squareclass descent above is one example of a genuinely different combination of the earlier arithmetic and newer modular results. It excludes a composite-exponent subfamily, not the reduced prime-exponent family. Further squareclass descent is unlikely by itself to resolve all signatures.

## 3. Recommendation

Pause open-ended proof attempts. It is worth independently auditing and consolidating the strongest results in the existing manuscript, retaining only established literature inputs, and clearly distinguishing unconditional bounds, computation-dependent bounds and consequences of ordinary abc. The single highest-value unresolved research question is whether one primitive exceptional triple can force infinitely many distinct high-quality ordinary abc triples by a construction using its actual arithmetic rather than a formal power-preserving map. A later focused attack could target that question or the hardest reduced signatures (3,5,7) and (3,4,11), but we do not currently have a concrete credible path to a complete proof. The cross-repository reread has not changed that assessment. No claim that the implication is false or unprovable follows.

All new material is in abc_BealeChat2. This note does not depend on or endorse unverified recent claims mentioned in older companion README files.
