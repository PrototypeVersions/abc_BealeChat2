# Distinct exponents: two CM-only branches and prime support

Continuation of DISTINCT_EXPONENT_TRACE.md, 10 December 2026. No proof of ordinary abc => Beal or new full signature exclusion is claimed. We use only published results and classical CM theory, plus explicitly reproduced finite-field point counts. Novelty and independent proof review remain open.

## 1. Setup and uniform symplectic compatibility

Assume a primitive signed equation

    u^3+v^4=c^p,   v>1, |u|,|c|>1, gcd(u,v,c)=1,

where p>=47 is prime. Pairwise coprimality follows from the equation. Let F be y^2=x^3+3u x-2v^2. We use Freitas–Naskrecki–Stoll (FNS), *The generalized Fermat equation with exponents 2, 3, n*, Compositio Mathematica 156 (2020), 77–113. The authors' final text is https://mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf . Tables 1 and 2, and Lemmas 5.2 and 5.3 (printed pp. 9, 10, 18, 19), were checked directly, including rendered page images. Their global isomorphism F^(d)[p] ~= E[p] has a well-defined symplectic type (square class of its Weil-pairing multiplier) which must agree at 2 and 3.

The exact uniform trace sieve in DISTINCT_EXPONENT_TRACE.md leaves the CM candidates (27a1,-2),(27a1,6),(288a1,d) for d in D={-6,-3,-2,-1,1,2,3,6}, and the three non-CM pairs (864a1,-3),(864b1,-6),(864c1,2). Lemma 6.1 of FNS excludes 27a1 if p=1 mod 3 and 288a1 if p=1 mod 4.

For the non-CM pairs let s2=(2/p), s3=(3/p), the indicated Legendre symbols. In each row below the signs in the last two columns mean the required symplectic type, with +1 meaning symplectic and -1 anti-symplectic:

    E       d    FNS Table 1 row   Table 2 row   type at 2   type at 3
    864a1  -3           2               7            s2          s3
    864b1  -6           2               5            s2          s3
    864b1  -6           6               5            +1          s3
    864c1   2           5               5            +1          s3

Here a=v^2 in FNS notation. The possible residues of a mod 4 are 0,1, eliminating their Table 1 row 3; a mod 9 is 0,1,4,7, eliminating Table 2 rows 3,4. The remaining rows for these pairs follow directly from Tables 1–3. Lemma 5.2 gives the types at 2 and Lemma 5.3 at 3. Those lemmas describe the types even if an unramified quadratic twist is needed locally; an actual global isomorphism is in particular an inertia isomorphism, so its pairing multiplier has the same square class locally. This is a necessary type comparison, not an assertion that matching types imply existence of a global isomorphism.

Consequently 864a1 and the row-2 branch of 864b1 require s2=s3; the row-6 branch of 864b1 and 864c1 require s3=1.

For p=7 or 17 mod 24, s2=1 and s3=-1. All three non-CM pairs are eliminated. Combining with the CM exclusions proves:

**Theorem 1.** If p=7 mod 24, E must be 288a1 (CM by Q(i)). If p=17 mod 24, E must be 27a1 (CM by Q(sqrt(-3))). In either case c is coprime to 6, since the possible FNS rows for either CM model have potentially good reduction at both 2 and 3; the rows when 2 or 3 divides c lead instead to 54a1 or 96a1, respectively. This also follows from the local tables combined with the equation.

For clarity, the surviving non-CM pairs in other residue classes are subject to the following necessary restrictions:

    p mod 24    864a1       864b1 rows       864c1
       1         yes           2,6           yes
       5         yes            2             no
       7          no          none            no
      11          no            6            yes
      13          no            6            yes
      17          no          none            no
      19         yes            2             no
      23         yes           2,6           yes

No claim that all entries marked yes are genuinely possible is made.

## 2. Prime support in the two CM branches

Let K be Q(i) in the p=7 mod 24 case, and Q(sqrt(-3)) in the p=17 mod 24 case. In both cases p is inert in K. Let chi_K denote the associated quadratic Dirichlet character, extended multiplicatively to signed integers coprime to the discriminant. Thus chi_K(-1)=-1.

**Theorem 2.** Every rational prime q|c is different from p, at least 5, and satisfies

    q = chi_K(q) mod p.

More precisely:

- for p=7 mod 24, q=+/-1 mod 4p, with matching sign modulo 4 and p. If q splits in K, q>=p^2+1; if inert, q>=4p-1.
- for p=17 mod 24, q=+/-1 mod 6p, with matching sign modulo 3 and p. If q splits in K, q>=3p^2/4; if inert, q>=6p-1.

Proof. By Theorem 1 q>=5. If q=p, the Frey curve has multiplicative reduction at p, since its displayed c4=-144u is a p-adic unit and discriminant -1728c^p is divisible by p. Its quadratic twist by d is unramified at p and also multiplicative. Thus the residual representation at p is reducible (the Tate curve filtration). But E has good supersingular reduction at p by Deuring's criterion since p is inert in its CM field; the mod-p representation of a good supersingular curve over Q_p is irreducible. This is incompatible with the FNS isomorphism. These are the standard local Galois-representation facts also used in PRIME_DIVISORS.md.

If q!=p, use the trace condition from PRIME_DIVISORS.md:

    a_q(E)=chi_q(-3d)(q+1) mod p.                         (1)

Here chi_q is the Legendre symbol at q; its argument is a unit. If q is inert in K, the reduction of E is supersingular, so a_q(E)=0 (q>=5 and Hasse), hence q=-1 mod p.

If q splits in K, the classical CM Frobenius description gives an algebraic integer pi in O_K of norm q and trace a_q(E). For K=Q(i), write pi=A+B i with A,B integers. Then a_q(E)^2-4q=-4B^2. For K=Q(sqrt(-3)), write pi=(A+B sqrt(-3))/2 with A,B integers of the same parity; the discriminant is -3B^2. In either case the negative squarefree factor -1 or -3 is a nonsquare modulo p by inertness. By squaring (1) and subtracting 4q,

    (q-1)^2 = -4B^2 or -3B^2 mod p.

A nonzero square cannot equal a nonsquare, so p|B and q=1 mod p. Since q is prime, B!=0 (otherwise q is a square). For K=Q(i), A!=0 as well, so q=A^2+B^2>=1+p^2. For K=Q(sqrt(-3)), q=(A^2+3B^2)/4>=3p^2/4. This proves the split bounds. The sign-matching congruences follow by CRT, using the splitting criteria q=1 or -1 mod 4 or 3. In the latter case q is odd, which upgrades the modulus 3p to 6p. The inert bounds follow immediately. QED.

In particular each prime dividing c is at least 4p-1 (first class) or 6p-1 (second class); the split lower bounds are larger for p>=47. This is a uniform prime-support theorem, not a finite range computation.

Multiplicativity gives the additional global relation

    c = chi_K(c) mod p,

including signed c because chi_K(-1)=-1. By binomial expansion,

    c^p = chi_K(c) mod p^2.

In the p=17 mod 24 class, the FNS table for 27a1 requires row 5 at 3, since row 3 would have a=v^2=+/-3 mod 9, impossible for a square. Row 5 gives 3|u and 3 does not divide v, so c^p=1 mod 3 and c=1 mod 3. Thus chi_K(c)=1 and

    c=1 mod 6p,  u^3+v^4=1 mod p^2.

In the p=7 mod 24 class, c=+/-1 mod 4p with matching sign mod 4 and p. If the absolute value |c| has chi_K(|c|)=1, then either it contains a split prime or it contains at least two inert prime factors counted with multiplicity. This implies |c|>=min(p^2+1,(4p-1)^2)=p^2+1 in the first class, and |c|>=3p^2/4 in the second class. Without the character condition on |c|, only the preceding linear lower bound is asserted.

## 3. Additional forced divisibility of the other bases

At an auxiliary prime q<=37 the prime-support bound just proved ensures q does not divide c. The good-reduction trace congruence is

    a_q(F)=chi_q(d) a_q(E) mod p.

Both traces satisfy Hasse, so their difference has absolute value <=4 sqrt(q)<47<=p. Therefore this congruence is an exact equality of integers.

Enumerate all pairs (u,v) mod q with u^3+v^4 !=0 mod q. The trace of F is

    -sum_(x mod q) chi_q(x^3+3u x-2v^2).

We count the pairs of each specified trace by whether u=0, v=0, or neither is zero. The following table was computed exactly; the verifier verify_cm_trace.js also computes the target traces independently from the reference equations.

    q    target a_q(F)      u=0     v=0     neither
    5          0             4       0         0
    5       +4 or -4         0       1         0  (each sign)
    7          0             0       6         0
    11         0            10      10         0
    13        -5             4       0         0
    17      +8 or -8         0       4         0  (each sign)
    37       -11            12       0         0

For 288a1 the untwisted traces at q=5,7,17 are -4,0,-8; a twist changes at most the sign. Therefore 5,7,17 all divide v, giving

    595 | v   (p=7 mod 24).

For 27a1 the traces at q=5,13,37 are 0,5,11. Both allowable twists d=-2,6 have quadratic character -1 at 13 and 37. Hence the target traces are 0,-5,-11, and

    2405=5*13*37 | u   (p=17 mod 24).

Also in this branch the 2-adic row 4 requires 8|u and the preceding 3-adic condition gives 3|u. Thus in fact 57720|u. In both classes the trace at q=11 is zero, requiring 11|uv. These assertions hold for every signed placement. The table was calculated by direct full enumeration, not by an invalid normalization of the power equation. All arithmetic is exact (q<=37).

## 4. Relevance to abc and remaining gap

Write H=max(|u|^3,v^4,|c|^p), R=rad(uvc), and use ordinary abc with constant K_(1/4). R<=H^(7/12+1/p), so

    H <= K_(1/4) H^(35/48+5/(4p)).

For p>=47, the exponent of H on the right is strictly less than one. With A(p)=4p-1 or 6p-1 in the respective CM classes, Theorem 2 yields

    K_(1/4) >= A(p)^(13p/48-5/4).

Thus p log p is bounded in terms of log K, rather than merely p by the initial base-2 bound. This does not turn the existential abc constant into an explicit computable number.

The symplectic compatibility provides a sharper global restriction than the individual trace tests, and the prime-support and base-divisibility conclusions now apply to two infinite residue classes. Still, neither class is excluded. CM congruence does not imply CM of F, and the Frey–Mazur or Serre uniformity conjectures cannot be treated as published theorems. The next target is a genuine exclusion of primitive curves p-congruent to the fixed CM reference in these two classes, or a different global method for distinct-exponent cases. No general claim about unestablished uniformity results is made.

Established sources: FNS, cited above, Lemmas 2.3, 5.2, 5.3, 6.1, Tables 1–3; standard good supersingular and Tate-curve residual representations as in Darmon–Diamond–Taylor, *Fermat's Last Theorem*, Props. 2.11–2.12, https://www.math.mcgill.ca/darmon/pub/Articles/Expository/05.DDT/paper.pdf ; classical CM reduction and Frobenius theory, e.g. Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves*, Chapter II. No recent unverified theorem, new complete signature exclusion, or literature priority claim is used. The previous note's 13-pair sieve and its published inputs are dependencies. No Lean verification was performed.
