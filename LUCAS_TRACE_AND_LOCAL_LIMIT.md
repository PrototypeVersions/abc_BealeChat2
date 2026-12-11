# Lucas trace prime and the finite-congruence limitation

10 December 2026. Continuation of LUCAS_DESCENT.md and LUCAS_EXPONENT_PRIME.md. No new signature is excluded and no proof of ordinary abc => Beal is claimed. Only classical established theorems are used. The proofs below have not been independently checked or formalized.

## 1. An independent prime in the difference of the cube bases

Let u,v be signed nonzero coprime integers, w>1, n>30 prime, 3|w, and u^3+v^3=w^n. Use the notation of LUCAS_DESCENT.md:

    L=u+v=s^n/3, Q=u^2-uv+v^2=3t^n, w=st,
    gamma=(A+m sqrt(-3))/2, beta=gamma^n,
    U_k=(gamma^k-bar(gamma)^k)/(gamma-bar(gamma)).

The Lucas pair hypotheses are proved in that note. Taking the trace of beta=(u+zeta v)/(1-zeta) gives

    D=u-v=gamma^n+bar(gamma)^n=V_n.

Consequently U_(2n)=U_n D. By Bilu--Hanrot--Voutier's published primitive-divisor theorem at index 2n, there is a prime r dividing U_(2n) but not (gamma-bar(gamma))^2 U_1 ... U_(2n-1). In particular r divides D, not U_n or 3m. It cannot divide t because the recurrence with gcd(A,t)=1 then gives U_k=A^(k-1) mod r. For any prime ideal above r the quotient gamma/bar(gamma) is a unit whose order is exactly 2n: its (2n)-th power is one, its difference from one is nonzero, and every smaller positive index is excluded by primitivity. In particular r is neither 2 nor n: the multiplicative group of a finite field of characteristic r has order prime to r.

If r=1 mod 3, the field is split and 2n divides r-1. If r=-1 mod 3, conjugation is Frobenius and the quotient has norm one, so 2n divides r+1. Hence

    r = +1 or -1 mod 6n,  r>=6n-1.

As gcd(u,v)=1, gcd(L,D) divides 2, and therefore r does not divide L or s. Also r does not divide t, so r does not divide w. The earlier index-n primitive divisor q divides L and w with q=+/-1 mod 6n. We obtain TWO DISTINCT primes q,r in those progression classes, with one dividing w and one dividing u-v but not w. This holds for either sign placement. It is not a contradiction; nor is it a claim to improve all existing lower bounds on the prime factors of u-v.

For the branch n|s, write s=ST, |m|=S^n/(9n), U_n=sign(m)n T^n, as in LUCAS_DESCENT.md. The binomial formula gives U_n/n=(A/2)^(n-1) mod n, so U_n/n=1 mod n. Since T^n is a sign modulo n, this implies sign(m)*T=1 mod n. Reduction modulo 3 gives U_n/n=1 mod 3 as well (3|m, 3 does not divide A, n!=3), hence sign(m)*T=1 mod 3. In fact either sign is possible: one must not infer U_n/n=T^n merely from its residue modulo n. The sign of m and the residue of T are linked. Since T is odd, sign(m)*T=1 mod 6n. The bound t=(A^2+3m^2)/4>=S^(2n)/(108 n^2) and T>=6n-1 yield the improved necessary estimate in this branch:

    w=STt >= S^(2n+1)(6n-1)/(108 n^2)
            >= (3n)^(2n+1)(6n-1)/(108 n^2).

This improves the elementary lower height bound specifically when n|s. It does not bound the unknown abc constant from above.

## 2. The exponent-prime congruence is not a local contradiction

The previous sieve forces n|s for some exponents. We now show that even after the exact Lucas-power reduction, this branch has solutions to the equations over Z_n, the ring of n-adic integers. More strongly, for every positive integer modulus M, one can satisfy all the following at once using ordinary integer variables:

    n|S, 3|S, S,T>1, gcd(S,T)=1,
    m=S^n/(9n) (positive integer), A=2a, t=(A^2+3m^2)/4,
    gcd(A,t)=1, gcd(ST,t)=1,
    every prime divisor of T is 1 mod 6n,
    every prime divisor of t is 1 mod 6,
    U_n(A,t)/n = T^n mod M.

Moreover U_n/n is a positive integer and the associated cube bases u,v are coprime integers with

    u^3+v^3 = (STt)^n mod M.

This is an exact finite-congruence limitation for the listed conditions, not a global solution to the Lucas-power equation or a claim that every modular-method constraint is satisfiable.

### Construction

Choose S=6nM (or any sufficiently large multiple with the same prime support) and let b=S^n/(18n), so m=2b. Because n>30, b is an even integer divisible by 3,n,M, and by every prime dividing S. Put a=1+n b^2, A=2a, gamma=a+b sqrt(-3), and t=a^2+3b^2. Then a is odd, gcd(a,b)=1, and a is 1 modulo every prime dividing S. Thus t is odd, coprime to S and to 3, and gcd(A,t)=1. Every prime l dividing t is odd, l!=3, and b is a unit mod l. Therefore -3=(a/b)^2 mod l. By quadratic reciprocity l=1 mod 3, so l=1 mod 6.

The binomial formula gives

    U_n = sum_(j=0)^((n-1)/2) binom(n,2j+1) a^(n-2j-1) (-3b^2)^j.

Except for the last term all coefficients are divisible by n. The last term is also divisible by n because n|b. Define F=U_n/n, an integer. Every term of F other than a^(n-1) is divisible by b^2, including the last since b^(n-3)/n is integral. Consequently F=1 mod b^2, since a=1 mod b^2. In particular F=1 mod M and F=1 mod n^2. Also F>0: the argument theta of gamma satisfies 0<theta<sqrt(3)b/a<1/n because b>=2, and U_n=|gamma|^(n-1) sin(n theta)/sin(theta)>0.

By Dirichlet's theorem on primes in arithmetic progressions, choose a prime T=1 mod lcm(M,6n) larger than S,t and the magnitudes of the cube bases defined below. There is no circularity, because those bases depend only on gamma, not T. Then T^n=1 mod M, gcd(S,T)=gcd(ST,t)=1, T>1, and all stated prime-support conditions hold. We have F=T^n mod M, not an equality.

Write gamma^n=X+Y sqrt(-3), with X,Y integers. Set u=X+3Y, v=-X+3Y. Then L=6Y=6b U_n=3m U_n and Q=3(X^2+3Y^2)=3t^n. In particular

    u^3+v^3=9m U_n t^n=S^n t^n F.

This equals (STt)^n modulo M. The integers u,v are odd because a is odd and b is even; neither is divisible by 3 since X=a^n mod 3. If an odd prime l!=3 divides both, then it divides X,Y, so gamma^n lies in every prime ideal above l, forcing gamma to lie in every such ideal. Conjugation then forces bar(gamma) into the same ideals, contradicting gcd(a,b)=1 (the sum and difference are 2a and 2b sqrt(-3)). Hence gcd(u,v)=1. No prime dividing S divides u or v because gamma=1 mod such primes, and no prime dividing t divides u or v because Q=3t^n and gcd(u,v)=1. The choice of large T ensures gcd(u v, T)=1. Both u,v are nonzero: u>0 since 0<n theta<1, and a zero v would imply u^3=9m U_n t^n and gcd(u,v)=1, hence u=1, impossible since 3|u+v. Alternatively |X| and |Y| from the displayed binomial formulas give the same conclusion.

Thus even the global prime-support restrictions on S,T,t and the coprimality conditions can coexist with any finite list of congruences testing the exact equation F=T^n (take M to be their common multiple). This does not impose the additional global trace-prime condition of section 1 or any Frey-curve level-lowering constraints. It shows that refining the exponent-prime congruence alone cannot exclude the n|s branch.

### Exact n-adic interpretation

For the same S,a,b, F belongs to 1+n^2 Z_n. The nth-power map sends 1+n Z_n bijectively onto 1+n^2 Z_n for odd prime n, by the p-adic logarithm (or repeated binomial lifting). Choose its unique preimage T_n in 1+n Z_n. With T=T_n, the equations F=T^n and u^3+v^3=(STt)^n hold exactly in Z_n. The other coordinates above are integers, and S is divisible by n, t is a unit. Thus there is no contradiction in the complete tower of exponent-prime congruences in this branch. This local root is not asserted to be a rational integer.

## 3. Audit of the previous sign argument

Section 3.2 of LUCAS_EXPONENT_PRIME.md concludes t^(n-1)=1 mod n^2 in the n|s branch. That conclusion is sound: signed U_n/n is a sign modulo n^2 because T=+/-1 mod n, and reduction of U_n/n modulo n forces this residue to be +1. But the sign of U_n itself need not be positive; T may be -1 mod n and the actual sign can then be negative. Section 1 above retains this distinction.

## 4. Literature and strategic consequence

The primitive-divisor input is Bilu, Hanrot and Voutier, J. reine angew. Math. 539 (2001), 75--122, as in LUCAS_DESCENT.md. Dirichlet's theorem and elementary p-adic lifting are established classical results. Bennett and Das, *Gaps between cubes with perfect power sum*, Bull. London Math. Soc. 57 (2025), 3051--3060, DOI 10.1112/blms.70141, is directly relevant to the trace prime; only the abstract was accessible in the previous round and we do not claim priority for section 1. The full published modular argument was not available for inspection this round; no new modular-method exclusion is claimed.

The local construction is useful for choosing a research direction. A global argument controlling actual Lucas perfect powers (or the residual Galois representation), rather than a further search for an inconsistency in exponent-prime residues alone, is necessary to remove this branch. This is not an impossibility result about all congruence methods or about the implication itself. A pivot toward distinct-exponent signatures is also warranted, since all the work in this sequence of notes still addresses only repeated exponents.
