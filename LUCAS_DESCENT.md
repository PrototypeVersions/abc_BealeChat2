# Two cubes: primitive divisors and an exact Lucas-power reduction

10 December 2026. This continues CYCLOTOMIC_PRIME_SUPPORT.md and EISENSTEIN_DESCENT.md. No proof of ordinary abc => Beal is claimed. The new argument removes the signed cancellation alternative for p=3 using the published primitive-divisor theorem of Bilu, Hanrot and Voutier (2001). It also specifies an exact remaining Lucas perfect-power problem. No unestablished classification, new numerical computation or claim of literature priority is used.

## 1. Setup and extraction

Suppose u,v are nonzero signed coprime integers, w>1, n>30 an odd prime, and

    u^3+v^3=w^n,  3|w.

Set h=v_3(w)>=1, L=u+v>0 and Q=u^2-uv+v^2. By the elementary factorization in the preceding notes,

    3L=s^n, Q=3t^n, w=st, gcd(s,t)=1,
    v_3(s)=h, 3 does not divide t.

In the Eisenstein ring O=Z[zeta], zeta a primitive cube root of unity, let lambda=1-zeta and beta=(u+zeta v)/lambda. The earlier proof gives (beta)=a^n, where a and its conjugate ideal are relatively prime and N(a)=t. Since O is norm Euclidean, a=(gamma) for an algebraic integer gamma, and beta=unit*gamma^n. Every unit is an nth power because the unit group has order six and gcd(n,6)=1. Absorb the unit to arrange

    beta=gamma^n,  N(gamma)=t,  (gamma,bar(gamma))=O.

Write gamma=(A+m sqrt(-3))/2, where A,m are integers of the same parity and t=(A^2+3m^2)/4. Here A=gamma+bar(gamma) and m=(gamma-bar(gamma))/sqrt(-3), choosing sqrt(-3)=zeta-zeta^2. The exact identity

    beta-bar(beta)=L(1+zeta)/(1-zeta)=L sqrt(-3)/3

implies

    m U_n=L/3=s^n/9,                                  (1)

where U_k=(gamma^k-bar(gamma)^k)/(gamma-bar(gamma)).

The denominator is nonzero: beta-bar(beta)!=0. Also gamma/bar(gamma) is not a root of unity. If it were, the relatively prime ideals (gamma) and (bar(gamma)) would be equal and hence unit ideals, implying t=1. But Q>3 for a putative Beal solution with |u|,|v|>=2; more generally for the present hypotheses t=1 forces Q=3 and |u|,|v|<=2, hence L<=4, incompatible with v_3(L)=nh-1>=30. Thus A is nonzero as well (A=0 would give ratio -1). Finally gcd(A,t)=1: if a rational prime q divided both, reduction modulo any prime ideal over q would give gamma*bar(gamma)=0 and gamma+bar(gamma)=0 in the residue field, forcing both to vanish, contrary to ideal coprimality. Therefore (gamma,bar(gamma)) is a Lucas pair: nonzero algebraic integers with coprime nonzero integral sum and product and quotient not a root of unity. Its integer sequence has U_0=0, U_1=1 and U_(k+2)=A U_(k+1)-t U_k.

## 2. Remove the signed cancellation alternative

The published primitive-divisor theorem states that for every Lucas pair and every index k>30, U_k has a rational prime divisor not dividing (gamma-bar(gamma))^2 U_1 ... U_(k-1). Apply it at k=n. Let q be such a prime. Then q divides U_n and by (1) divides L and s, hence w.

The prime q cannot divide 3m, since (gamma-bar(gamma))^2=-3m^2. Nor can q divide t, since q|t implies q does not divide A and the recurrence gives U_n=A^(n-1) mod q. At a prime ideal over q, gamma and bar(gamma) are therefore units and gamma-bar(gamma) is nonzero. If q=n, the characteristic-n identity gamma^n-bar(gamma)^n=(gamma-bar(gamma))^n would contradict q|U_n. Hence q!=3,n.

The residue of gamma/bar(gamma) has exact order n (its nth power is one, and the quotient is not one). If q=1 mod 3, the prime splits in Q(sqrt(-3)), so n divides q-1. If q=-1 mod 3, the prime is inert and Frobenius acts as conjugation; the quotient has norm one, so n divides q+1. These assertions combine into q=+1 or -1 mod 3n with matching signs. q=2 is impossible because n>30. Since q is odd,

    q=+1 or -1 mod 6n, q>=6n-1.

This proof makes no positivity assumption on u,v. It strengthens the preceding theorem by eliminating its cancellation alternative for p=3. Together with the earlier height bound, since s is divisible by 3^h q, we obtain for both sign configurations

    w^n > (6n-1)^n 3^(2n^2-4n).

For remaining Beal solutions with two cubes, one may use the published signed exclusion through n<=10^9 and the modular restriction 3|w already cited in EISENSTEIN_DESCENT.md. Those inputs are not needed for the Lucas theorem itself.

## 3. Exact prime multiplicities in the Lucas term

The argument is stronger than existence of a primitive divisor. We show that EVERY prime q|U_n other than n is eligible, and that U_n is an exact nth power apart from one possible factor n.

For any rational prime q dividing m, gamma=bar(gamma) modulo every prime ideal above q. The same is true at q=3 regardless of m. Since gamma and its conjugate are relatively prime, both are units at those prime ideals. The geometric-sum expression for U_n then reduces to n gamma^(n-1). Thus:

- 3 does not divide U_n;
- any common rational prime divisor of m and U_n must equal n.

If n divides U_n, reduction of the geometric sum in characteristic n gives (gamma-bar(gamma))^(n-1)=0; as n!=3, it follows that n|m. Conversely n|m implies n|U_n. If n|m, n is unramified in O and at each prime ideal over n the valuation of U_n is exactly one. Indeed write gamma=bar(gamma)+x with x=gamma-bar(gamma) divisible by that prime ideal. The binomial quotient U_n=n bar(gamma)^(n-1)+binom(n,2)bar(gamma)^(n-2)x+...+x^(n-1) has first term of valuation one and all other terms of valuation at least two. Hence v_n(U_n)=1.

For each q|U_n with q!=n, we now have q!=3 and q does not divide m or t. The order argument from section 2 applies without the primitive-divisor assumption. Thus all such q are congruent to +1 or -1 mod 6n. In addition (1) implies v_q(U_n)=n v_q(s), since q does not divide m. Every such valuation is a positive multiple of n.

Consequently there are coprime positive integers S,T with s=ST and an epsilon in {0,1} such that

    |U_n|=n^epsilon T^n,
    |m|=S^n/(9 n^epsilon),
    3|S, gcd(T,3n)=1,
    epsilon=1 iff n|S.

Here T contains all the full prime-power factors of s corresponding to primes other than n in U_n, and S contains the rest. The equality mU_n=s^n/9 fixes the magnitudes, and m,U_n have the same sign. The primitive-divisor theorem guarantees T>1; all its prime divisors satisfy q=+1 or -1 mod 6n. In particular T>=6n-1. These are integer identities, not just asymptotic estimates.

For completeness, 3-adic divisibility gives v_3(m)=nh-2. Since A^2+3m^2=4t and gcd(A,t)=1, the root-level variables satisfy gcd(A,m)=1: any common odd prime divides t (or 3, which is impossible by t being a 3-adic unit); at 2 this assertion may fail if both are even, so only gcd(A,m) dividing 2 is asserted and needed. More precisely if both are even, their halves cannot have a common prime, because that prime would divide both gamma and its conjugate. No false assertion of odd parity is used.

## 4. A concrete remaining Diophantine problem

The preceding identity turns the original two-cube question into a restricted Lucas perfect-power question. Any remaining solution supplies nonzero integers A,m of the same parity, t=(A^2+3m^2)/4 positive integral, gcd(A,t)=1, and

    U_n(A,t) = +/- n^epsilon T^n,
    m = +/- S^n/(9 n^epsilon),
    gcd(S,T)=1, 3|S, gcd(T,3n)=1, T>1,

with the signs agreeing and s=ST, w=st. Every prime factor of T is +/-1 mod 6n, and every prime factor of t is 1 mod 6 by the original cube factorization. A direct homogeneous polynomial expression for U_n is

    2^(n-1) U_n = sum_(j=0)^((n-1)/2) binom(n,2j+1) A^(n-2j-1) (-3m^2)^j.

This is obtained by the binomial expansion of gamma^n-bar(gamma)^n. It gives an explicit integer equation on A,S,T with no unknown abc constant in the equation itself.

The primitive divisor theorem alone does not control v_q(U_n) beyond existence of q. In fact a hypothetical solution requires every q!=n occurring in U_n to occur to an exponent divisible by n. One possible next step is to obtain a bound on these valuations or a perfect-power classification for this special *varying* Lucas pair, including the simultaneous constraint on m. Results about perfect powers in a single fixed Lucas sequence cannot automatically be applied because A and t vary with the hypothetical solution. No such classification has been established here.

The result also does not extend automatically to p>3, where the extracted root lives in a higher degree cyclotomic field and its conjugate pair need not have rational integral sum and product. Generalizations to those fields and to distinct exponents need other input.

## 5. Established literature and verification

Y. Bilu, G. Hanrot and P. M. Voutier (with an appendix by M. Mignotte), *Existence of primitive divisors of Lucas and Lehmer numbers*, Journal für die reine und angewandte Mathematik 539 (2001), 75–122. [Publication record](https://oskar-bordeaux.fr/handle/20.500.12278/166397). The published theorem for indices exceeding 30 is the only additional deep result used in sections 1–3. We check all Lucas-pair hypotheses explicitly. No claim of novelty for these consequences is made; a focused literature review and independent proof audit are still needed before publication.

The original repositories and other companions are unchanged. The full ordinary-abc implication remains unproved.
