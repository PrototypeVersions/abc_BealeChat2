# Lucas descent at the exponent prime

Continuation of LUCAS_DESCENT.md, 10 December 2026. No complete proof of ordinary abc => Beal or of the two-cube case is claimed. The results below are deductions from the previous descent, not new signature exclusions. No unestablished outside claim is used. The proofs and originality require independent review.

## 1. Setup

Take a primitive signed equation u^3+v^3=w^n with w>1, 3|w, and prime n>30. The previous notes give coprime positive s,t with

    L=u+v=s^n/3, Q=u^2-uv+v^2=3t^n, w=st.

They also give integers A,m of the same parity, t=(A^2+3m^2)/4, gcd(A,t)=1, and the Lucas term U_n defined by U_0=0, U_1=1, U_(k+2)=A U_(k+1)-t U_k. Write

    gamma=(A+m sqrt(-3))/2,
    beta=(u+zeta v)/(1-zeta)=gamma^n.

The conjugate of beta gives beta+bar(beta)=u-v. The previous exact multiplicity theorem yields

    U_n=sign(m) n^epsilon T^n,
    |m|=S^n/(9 n^epsilon),
    s=ST, gcd(S,T)=1, gcd(T,3n)=1,
    epsilon=1 iff n|S iff n|s.

Each prime dividing T is +/-1 mod 6n, hence T=+/-1 mod n, and binomial expansion gives T^n=+/-1 mod n^2. Thus U_n/n^epsilon is congruent to either sign of 1 modulo n^2.

## 2. Normalize the epsilon=0 case

Assume n does not divide s. Then epsilon=0, m is a unit mod n^2 and m=sign(m) S^n/9. Write a=A/S^n in Z/n^2 Z and set m0=1/9 in this ring. The homogeneous polynomial formula

    F_n(a,b)= 2^(-(n-1)) sum_(j=0)^((n-1)/2)
                 binom(n,2j+1) a^(n-2j-1) (-3 b^2)^j

gives U_n=F_n(A,m). It is homogeneous of degree n-1 and even in b. By Euler's theorem (S^n)^(n-1)=1 mod n^2, so

    U_n=F_n(a,1/9) mod n^2.

For j<(n-1)/2 the binomial coefficient is divisible by n, whereas the last term is independent of a. It follows that F_n(a,1/9) mod n^2 depends only on a mod n. It is even in a. Reduction modulo n leaves only the last term and gives

    F_n(a,1/9)=(-3/n) mod n,

where (-3/n) denotes the Legendre symbol, by Euler's criterion. Consequently the necessary exact residue condition is

    F_n(a,1/9)=(-3/n) mod n^2.                           (1)

In particular if no a in {0,...,(n-1)/2} satisfies (1), every hypothetical solution of the signed equation must have n|s, or equivalently n|u+v. This is an unconditional implication from the preceding descent and not an exclusion of the whole signature.

For the surviving congruence n=1 mod 6 (the published Freitas theorem excludes n=5 mod 6), the right side is +1. We tested 77 primes 31<=n<=1000 with n=1 mod 6. Two independent modular algorithms, a Lucas recurrence and binary powering in the ring with sqrt(-3), agreed: 44 had no roots, 33 had roots, 39 roots in total with representatives 0<=a<=(n-1)/2. These small exponents are already known to be excluded; the purpose is to illustrate the exact sieve, not claim new solved cases. The no-root primes were

    31,37,43,61,79,127,151,157,163,223,241,283,307,331,
    337,349,367,373,379,409,421,433,439,457,487,523,541,
    547,571,577,607,613,619,643,709,727,733,787,853,883,
    907,919,937,991.

See verify_exponent_prime.js for the exact BigInt versions of the two algorithms. Both algorithms were executed in JavaScript in this session (the recurrence test used safe exact JS integers in the small range; the ring test used BigInt). The saved version uses BigInt throughout. A naive full sweep requires O(n log n) modular operations using ring powering and is not claimed practical for all n>10^9. Individual candidate checks require O(log n) operations.

## 3. Three Wieferich restrictions

### 3.1 If n divides t

Then n does not divide s, so (1) applies. Since t=(A^2+3m^2)/4 is divisible by n and m is a unit, a^2+3/81=0 mod n and a is a unit. The derivative 2a is a unit, so choose the representative a modulo n^2 satisfying a^2+3/81=0 mod n^2. The residue F_n is unchanged by this choice. The normalized Lucas recurrence now has product zero modulo n^2, and hence F_n(a,1/9)=a^(n-1) mod n^2. By (1), this is a sign. Squaring,

    1=a^(2(n-1))=(-1/27)^(n-1) mod n^2.

Thus 27^(n-1)=1 mod n^2. Write 3^(n-1)=1+n k mod n^2 by Fermat's little theorem; cubing gives 1+3nk, so n|k as n!=3. Therefore

    n|t  =>  3^(n-1)=1 mod n^2.

This links the placement of the exponent prime in the factorization to the base-3 Wieferich condition. It does not assert that only finitely many such primes exist.

### 3.2 If n divides s

Then epsilon=1 and v_n(m)=n v_n(S)-1>=n-1, while A is a unit (since gcd(s,t)=1 and t=(A^2+3m^2)/4). In the binomial polynomial for U_n, every term other than j=0 is divisible by n^3, because m^2 is divisible by n^(2n-2), with powers of 2 invertible locally. Hence

    U_n/n=(A/2)^(n-1) mod n^2.

But U_n/n=+/-T^n is a sign modulo n^2. Its reduction modulo n is +1 by Fermat's little theorem, so its residue modulo n^2 is +1. This does not assert that the integer U_n/n itself is positive. Since t=(A/2)^2 mod n^2, we get

    n|s  =>  (A/2)^(n-1)=1 mod n^2
           => t^(n-1)=1 mod n^2.

Here the base t varies with the solution. This is a necessary congruence, not a restriction to a fixed list of Wieferich primes.

### 3.3 If n divides u-v

The trace beta+bar(beta)=u-v is congruent to (gamma+bar(gamma))^n=A^n mod n by the characteristic-n binomial identity. Thus n|u-v iff n|A. Since n is odd and gcd(u,v)=1, n|u-v implies n does not divide u+v, and therefore n does not divide s. Apply (1) with a=0 (the representative-independence allows this). Then

    F_n(0,1/9)=(-1/108)^((n-1)/2) mod n^2.

Its square must be one modulo n^2, which gives

    n|(u-v) => 108^(n-1)=1 mod n^2.

This is a fixed-base Wieferich restriction, independent of the abc conjecture.

## 4. Next steps and limits

For any n without a root in (1), the only remaining branch has n|s. Section 3.2 constrains t in that branch, but it is a variable base and the congruence is compatible with t=1 mod n^2. One cannot infer a contradiction merely from a fixed-base Wieferich test. Also, (1) is a necessary sieve, not sufficient for a global solution. The possible connection with modular restrictions at the exponent prime is the next concrete target.

Relevant established literature:
- N. Freitas, *On the Fermat-type equation x^3+y^3=z^p*, Comment. Math. Helv. 91 (2016), 295–304, https://ems.press/journals/cmh/articles/13848. The published theorem eliminates prime exponents for which -3 is nonsquare modulo p.
- M. A. Bennett and P. Das, *Gaps between cubes with perfect power sum*, Bull. London Math. Soc. 57 (2025), 3051–3060, https://doi.org/10.1112/blms.70141. The published abstract states a prime divisor of u-v exceeding 10^12 for primitive nonzero solutions. Their approach also uses Lucas–Lehmer primitive divisors and modular methods. Only the abstract was accessible in this session, so it is important to check the full paper for overlap before asserting novelty for our Lucas-derived restrictions. No theorem of that paper is needed for the deductions above.
- Earlier published two-cube classification inputs are recorded in EISENSTEIN_DESCENT.md.

No assertion of a new exponent range, literature novelty or Lean verification is made. The full ordinary-abc implication is open in this project.
