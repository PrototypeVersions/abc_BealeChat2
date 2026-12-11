# Ordinary abc and Beal: independent continuation

Research for Blake A. Myers, 10 December 2026. **No complete proof of ordinary abc => Beal has been obtained.** Only this repository is modified. The existing projects were read-only.

## Cross-repository reassessment

[CROSS_REPO_REVIEW.md](CROSS_REPO_REVIEW.md) rereads the five companion projects and combines the older cube/square descent with the newer CM no-isogeny restriction. For p>=47 in the CM-only branches p=7 or 17 mod 24, the signed third base cannot be a negative square; a positive square requires an odd fourth-power base and is impossible altogether when p=7 mod 24. This excludes a composite-exponent subfamily, not the prime-exponent case. The review recommends pausing open-ended proof attempts and independently auditing the strongest existing results. No unestablished external theorem is used; the large censuses were not rerun and the project-specific proofs still need independent verification.

## CM isogeny obstruction and strategic checkpoint

[CM_ISOGENY_OBSTRUCTION.md](CM_ISOGENY_OBSTRUCTION.md) applies Lemos's published uniformity theorems to the two CM branches: a primitive Frey curve can have neither a rational cyclic isogeny nor residual image contained in a split Cartan normalizer. Both its 2- and 3-division polynomials must be irreducible over Q. In the respective CM branches, however, the relevant cubic or quartic has a root modulo every prime q>=5, q!=p, q<p^2/16. Qualitative Chebotarev ensures a prime with no root but does not supply a sufficiently small bound for these varying fields. This is a new global reduction, not a full exclusion. Ordinary abc does not close the gap. Further repetitions of finite sieves are unlikely to prove the full implication without a substantially new global mechanism. No unestablished results or new numerical search were used; independent audit remains necessary.

## Two CM-only distinct-exponent branches

[DISTINCT_EXPONENT_CM.md](DISTINCT_EXPONENT_CM.md) combines the published FNS local symplectic criteria with the prior exact trace sieve. For p>=47 with p=7 or 17 mod 24, every hypothetical primitive (3,4,p) solution must be p-congruent to the respective CM model 288a1 or 27a1, eliminating all three non-CM candidates in those classes. Every prime q|c then satisfies q=±1 mod 4p or 6p respectively, with quadratic-in-p lower bounds at split primes. Further exact counts force 595|v or 57720|u respectively, and 11|uv in both classes. [Verifier](verify_cm_trace.js). The two infinite classes are narrowed, not excluded; no unestablished theorem or new full signature exclusion is claimed.

## Distinct-exponent modular trace reduction

[DISTINCT_EXPONENT_TRACE.md](DISTINCT_EXPONENT_TRACE.md) uses published FNS modular results and exact point counts at seven auxiliary primes to reduce every primitive (3,4,p) solution for p>=47 to 13 reference curve/twist pairs, and to three pairs when p=1 mod 12. It then explicitly constructs nonprimitive integer families realizing all three remaining pairs at every prime >=5 simultaneously. The p-th-power condition at an individual good prime is invariant in attainability under weighted rescaling (gcd(12,p)=1), so it cannot strengthen this particular trace sieve. The bad-prime primitive conditions and global modular-curve arguments remain open. [Verifier](verify_distinct_trace.js). No new full signature exclusion or unestablished theorem is claimed.

## Lucas trace and local limitation

[LUCAS_TRACE_AND_LOCAL_LIMIT.md](LUCAS_TRACE_AND_LOCAL_LIMIT.md) applies the published primitive-divisor theorem at index 2n to prove a second prime r|u-v with r=±1 mod 6n, distinct from the index-n prime q|w. It also constructs, for every finite modulus, integer root-level variables satisfying the n|s branch's listed coprimality and prime-support restrictions and the Lucas equation modulo that modulus, and gives an exact n-adic solution. This demonstrates the limitation of refining the exponent-prime residue sieve alone, not of global modular methods. No new signature exclusion is claimed; a pivot to distinct-exponent signatures is warranted.

## Exponent-prime Lucas sieve

[LUCAS_EXPONENT_PRIME.md](LUCAS_EXPONENT_PRIME.md) gives an exact residue sieve modulo n^2 for the two-cube descent, and three Wieferich-type necessary conditions: n|t implies 3^(n-1)=1 mod n^2, n|s implies t^(n-1)=1 mod n^2, and n|(u-v) implies 108^(n-1)=1 mod n^2. Two modular algorithms agreed on 77 primes 31<=n<=1000 with n=1 mod 6; in 44 cases the sieve forces n|s. These are already excluded exponents, so the calculation illustrates the method and is not a new solved range. [Verifier](verify_exponent_prime.js). The branch n|s remains open, as does the full implication. Only established external results are used.

## Lucas primitive-divisor continuation

[LUCAS_DESCENT.md](LUCAS_DESCENT.md) applies the published Bilu–Hanrot–Voutier primitive-divisor theorem to the Eisenstein descent. For p=3, 3|w and prime n>30, the prior signed cancellation alternative is removed: even with opposite-sign inputs a prime q|u+v satisfies q=±1 mod 6n. Moreover the root-level Lucas term U_n is ±n^epsilon T^n, where epsilon is 0 or 1, T>1, and every prime factor of T is ±1 mod 6n. The companion root coordinate is ±S^n/(9 n^epsilon), with s=ST and gcd(S,T)=1. This supplies a more specific perfect-power equation to investigate, not a full exclusion; no unestablished result or new numerical search is used.

## Cyclotomic prime-support continuation

[CYCLOTOMIC_PRIME_SUPPORT.md](CYCLOTOMIC_PRIME_SUPPORT.md) factors the norm-one root difference into two integral ideals. Under the ramified repeated-odd-prime hypotheses of the preceding descent, either an eligible prime q|u+v satisfies a residue-degree-dependent congruence modulo n, or the signed inputs must exhibit strong cancellation quantified in (1) of that file. The second alternative is impossible for two positive inputs. In particular for p=3 and positive inputs, q|w with q=±1 mod 6n, so q>=6n-1, and the previous height lower bound strengthens to w^n>(6n-1)^n 3^(2n^2-4n). The signed cancellation branch and the ordinary-abc implication remain unresolved. This proof uses no new computational census or unestablished external classification.

## Higher cyclotomic descent

[CYCLOTOMIC_DESCENT.md](CYCLOTOMIC_DESCENT.md) proves a norm-one extraction lemma using the relative class number, followed by a local-to-global ideal norm bound. For distinct odd primes p,n, a primitive signed equation u^p+v^p=w^n with p|w and n not dividing the relative class number of Q(zeta_p) must satisfy w^n>p^((p-1)n(n-2)). The argument also bounds input valuations in the unramified case. It recovers the earlier Eisenstein height bound at p=3 and extends it to higher repeated exponents, without assuming element unique factorization. No assertion that p|w for arbitrary p is made; pairwise distinct exponents and the full ordinary-abc implication remain unresolved. No new numerical search or unestablished result is used.

## Eisenstein descent continuation

[EISENSTEIN_DESCENT.md](EISENSTEIN_DESCENT.md) uses the published Kraus/Chen–Siksek modular restriction 3|w and elementary Eisenstein unique factorization to prove that a remaining two-cube solution u^3+v^3=w^n, n>10^9 prime, must have w^n>3^(2n^2-4n). The earlier auxiliary abc triple then forces K*_(1/4)>3^(7*10^17). This is a necessary lower bound on an optimal abc constant if this family has a counterexample, not a proof of nonexistence from ordinary abc. A recent Jaswal preprint claims the full two-cube exclusion; its proof has not been certified here and is not used. No new global numerical exclusion is claimed.

## Critical-curve continuation (attached manuscript)

The supplied Overleaf note was reviewed. [CRITICAL_CURVES.md](CRITICAL_CURVES.md) proves a fixed-coefficient abc radical-defect estimate, a critical-signature rigidity theorem, finiteness for powerful coordinates outside a fixed prime set, and a genus-general ramification inequality. In particular the natural elliptic orbit on X^3+Y^3=kD^3 cannot produce infinitely many high-quality abc triples by this identity or infinitely many normalized third terms that are powers of exponent >=4, assuming ordinary abc. These results identify limitations of that construction, not a contradiction from the initial seed. No new numerical bound is claimed; the reported 24000 exclusion remains the current one, with its previous dependencies. The signed (3,5,7) preprint was located but not independently verified and that signature remains in the search.

## Latest continuation

The [prime-divisor argument](PRIME_DIVISORS.md) rules out every even base and every multiple of 43 in a primitive equation $u^3+v^4=\pm w^n$, at all exponents $n\ge3$. It also excludes six other odd primes. If $3\mid w$, the exponent must be a power of 13 and $w$ has a prime divisor at least 587 to odd multiplicity. The proof uses unconditional modular results and [exact finite-field point counts](verify_prime_divisors.py).

The subsequent [exact-height search and rational-map analysis](RATIONAL_MAPS.md) improves the numerical exclusion from 22500 to **24000** (118 additional regions, 464,434,564 visited pairs, zero primitive equalities). It also proves a ramification inequality obstructing formal rational-function lifts between hyperbolic signatures. See [verify_exact_extension.py](verify_exact_extension.py) for reproduction. The 22500 argument below is retained as the earlier step. Ordinary abc alone still does not yield a complete proof here.

## Inputs and status

- [abc_Beale](https://github.com/PrototypeVersions/abc_Beale/blob/main/README.md) (README blob SHA 9f1d5d626ea9ec3c7d740f2b5f210c108ffc98bc): finite searches, prime support exclusions and exact local counts.
- [abcBeale](https://github.com/PrototypeVersions/abcBeale/blob/main/README.md): Lean finiteness and finite-exception invariance.
- [abc__Beale](https://github.com/PrototypeVersions/abc__Beale/blob/main/README.md): signature reductions, 16384 bound, two-cube descent and attempted prime-index amplification.
- Three supplied PDFs: Prime-pairing arches and the limits of reductio arguments for Goldbach's conjecture; Goldbach's problem for cubic polynomials over finite fields; Goldbach's problem for cubic and quartic polynomials over finite fields. The first emphasizes the need for genuinely global arithmetic, not merely exhaustible moves; the latter two use explicit character counts. Their finite-field existence theorems do not transfer directly to primitive integer nonexistence. The previous project proves precise local counts for Beal with pairwise coprime exponents.
- Recent conditional preprints: [Younso](https://hexagonmath.org/2612.00605v2), [Yao](https://hexagonmath.org/2612.00786v1), [Różański](https://hexagonmath.org/2612.00637v2), and [piecewise bound](https://hexagonmath.org/2612.00808v4). They assume explicit inequalities beyond ordinary abc; their lengthy computations and recent signature claims are not certified in this continuation.

## 1. Finiteness is not nonexistence

For a primitive Beal solution put H=C^z and R=rad(ABC). Any common prime of two bases divides the third, so the powered terms are pairwise coprime. All bases exceed 1 by Mihailescu's theorem (two units give 2, and consecutive nonunit powers with both exponents at least 3 are impossible). Reduce every exponent to an odd prime divisor or 4, preserving powered values, and sort them as i<=j<=k.

Using the signed classifications listed in abc__Beale, every remaining signature satisfies s=1/i+1/j+1/k<=71/105. These exclusions are assumed as established literature inputs here, not independently proved. In particular we retain (3,5,7) even though a recent preprint claims its exclusion. The cases removed are i=j=k, (3,3,k) with k<=10^9, (3,4,4), (3,4,5), (3,4,7), (3,5,5), (4,4,5).

Since R<=ABC<H^s, ordinary abc at epsilon=1/4 gives H<K_(1/4)^(84/13). This implies finitely many primitive solutions, including exponents, but the unspecified constant prevents a bounded search.

Finite-exception invariance of abc is NOT a logical nonimplication theorem. The arithmetic of a hypothetical single exception could force infinitely many further exceptions; if so, abc would suffice. It is a mistake to conclude impossibility from invariance alone.

## 2. Weighted radical bound (proved)

Let D=ijk, S=ij+ik+jk, and d=4D-5S. Write the two positive summands as a=tH, b=(1-t)H. If their reduced exponents are p,q and the output exponent is r, then

R <= ABC = H^(S/D) t^(1/p)(1-t)^(1/q).

For fixed t in (0,1), this last product is nonincreasing in both reciprocal exponents. Its maximum across output positions is therefore at most the maximum when the two input exponents are j,k. (Swap t and 1-t if needed.) The derivative or weighted AM-GM gives its maximum at t=k/(j+k). Consequently

    R^D <= H^S * k^(ik) * j^(ij) / (j+k)^(ik+ij).

Suppose H <= K R^(5/4). Raising to 4D and applying the last inequality yields

    H^d * (j+k)^(5i(j+k)) <= K^(4D) k^(5ik) j^(5ij).       (1)

This is exact for every output position. In particular the maximum possible integer height can be bounded using integer comparisons, without floating point.

## 3. New finite extension: K=22500

**Result, relying on the earlier reported finite computation and cited signature classifications:** a primitive Beal counterexample necessarily satisfies H>22500 R^(5/4). This improves the 16384 bound in abc__Beale by 37.3%. It does not follow from ordinary abc that the constant 22500 is valid universally.

Proof of completeness of the extension: K=22500<2^15 implies H<2^(1260/13)<2^97, hence k<=96. Thus the signed two-cube exclusion applies throughout this calculation. Generate every sorted reduced signature with k<=96, excluding the solved patterns above. Since 105S<=71D, d>0. Discard k*d>=60D using H>=2^k and H^d<K^(4D)<2^(60D).

For each remaining signature, let N=K^(4D) k^(5ik) j^(5ij) and T=(j+k)^(5i(j+k)). If T*2^(kd)>N, no solution is possible. Otherwise take b to be the smallest integer >=k with T*2^(bd)>=N. Equation (1) implies H<=L=2^b.

For K=16384 the earlier repository searched every rectangle of j- and k-powers up to the old ceiling L_old=2^ceil(56D/d), for each signature with k*d<56D. Set L_old=0 for signatures not previously searched. If L<=L_old there is nothing further to check. Otherwise enumerate all j- and k-powers u,v in [2^j,L] and [2^k,L], and test whether u+v or |u-v| is an i-power w in [2^i,L]. These are every possible additive position. Only discard triples with max(u,v,w)<=L_old (covered by the earlier search) or failure of a necessary power-residue test. Exact integer roots check every candidate. A hit is primitive iff gcd of the two enumerated bases is 1, because any prime dividing the two corresponding terms also divides the third.

Run:

    python3 verify_extension.py

Observed output in the current session:

    85 8369032 2 0

Meaning: 85 additional exponent regions, 8,369,032 base pairs visited (including pairs in the old rectangle), 2 exact power equalities outside the old height regions, zero primitive equalities. The extension was executed using the Python source in this repository. Its dependencies are the previous project's signed exclusions and reported two-verifier result; the 5.68-billion-pair original census was not rerun in this session. The original code is [verify_bound.py](https://github.com/PrototypeVersions/abc__Beale/blob/main/verify_bound.py). No independent claim is made about the completeness of external high-quality triple catalogues.

## 4. Next proof target

A full proof must still produce either (a) an unconditional amplification of a hypothetical primitive Beal solution into infinitely many distinct ordinary abc exceptions with a single fixed positive quality gap, or (b) additional global arithmetic that eliminates all possible primitive solutions, perhaps by deriving an effective bound from the assumed abc inequality and obtaining a genuinely exhaustive certificate. An arbitrarily large but finite constant is insufficient for the currently executed search.

See AMPLIFICATION.md for new structural lemmas and a more specific search direction. Do not describe either the 22500 bound or the finite-exception lemma as a proof of Beal.

Source links: [abc_Beale default branch](https://github.com/PrototypeVersions/abc_Beale/blob/main/README.md), [abcBeale](https://github.com/PrototypeVersions/abcBeale/blob/main/README.md), [abc__Beale](https://github.com/PrototypeVersions/abc__Beale/blob/main/README.md).
