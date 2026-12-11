# Which primes can divide the base in a cube plus a fourth power?

**Theorem.** Suppose that

$$u^3+v^4=\pm w^n,\qquad n\ge3,$$

where the integer bases have absolute value greater than one and are pairwise coprime. Then

$$\gcd(w,\,2\cdot5\cdot11\cdot23\cdot43\cdot83\cdot251\cdot263)=1.$$

If $3\mid w$, then $n=13^k$ for some $k\ge1$, and some prime $q\ge587$ divides $w$ to odd multiplicity. Every prime divisor of $w$ other than 3 is at least 383. Separately, a primitive solution of $a^2+b^3=c^{13}$ with nonzero $c$ must satisfy $43\nmid c$, even for arbitrary $a$.

These conclusions are unconditional. In particular they exclude the entire family $w=43t^6$ from the earlier positive-rank example, for either sign, every exponent and every positive $t$. [Earlier example](https://github.com/PrototypeVersions/abc__Beale/blob/aa7203904f6806a5af4848c0fd7cf096f1683ff8/PRIME_SUPPORT.md)

## Reduction and published inputs

Any $n\ge3$ has an odd prime divisor or is divisible by four. Replacing $w$ with the corresponding integer power preserves its prime divisors. A factor of $3$, $4$, $5$ or $7$ in $n$ is already impossible:

| Factor | Result for the signed equation |
| --- | --- |
| $3$ | Move the two signed cubes to one side to obtain a fourth power. [Bennett–Bruni–Freitas, Theorem 1.1](https://personal.math.ubc.ca/~bennett/BeBrFr-final.pdf) |
| $4$ | A sum or difference of two fourth powers cannot be a nonzero cube in a primitive solution with nonunit bases. [Bennett–Chen–Dahmen–Yazdani, §5 and its reference to Cohen, Proposition 14.6.6](https://personal.math.ubc.ca/~bennett/BeChDaYa-IJNT-2015.pdf) |
| $5$ | The signed equation of signature $(3,4,5)$ has only primitive solutions with a zero term. [Siksek–Stoll, Theorem 1.1](https://arxiv.org/abs/1103.1979) |
| $7$ | Among the nonzero primitive solutions of $a^2+b^3=c^7$, the possible $|a|$ are $3,71,2213459,15312283,21063928$. None is a square. [Poonen–Schaefer–Stoll, Theorem 1.1](https://math.mit.edu/~poonen/papers/pss.pdf) |

Fix any remaining odd prime factor $p\ge11$ of $n$. Set $a=v^2$, $b=u$ and choose the sign of $c$ so that $a^2+b^3=c^p$. The Frey curve

$$F:\quad y^2=x^3+3bx-2a$$

has $c_4=-144b$, $c_6=1728a$ and discriminant $-1728c^p$. Freitas, Naskręcki and Stoll prove that there is a single twist $d\in D=\{\pm1,\pm2,\pm3,\pm6\}$ with $F^{(d)}[p]\simeq E[p]$ as Galois modules, for one of the seven curves below. Their Tables 1–3 constrain the same twist and curve. We also use their unconditional treatment of the complex multiplication cases at $p=11$ in §7.1 and their Lemma 8.2 at $p=13$. The GRH hypothesis in their full classification at $p=11$ enters a separate class group computation in §7.4. [Freitas–Naskręcki–Stoll, Lemma 2.3, Proposition 2.4 and §§3, 5, 7, 8](https://mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf)

## The local test, including the prime equal to the exponent

Write $\chi_q$ for the quadratic character modulo a prime $q\ge5$, and $a_q(E)=q+1-\#E(\mathbb F_q)$. All seven curves have good reduction at $q$. If $q\mid c$, then $a$ and $b$ are units modulo $q$, so $F$ has multiplicative reduction. Put $h=a/b\bmod q$. The polynomial on the right factors as $(x-h)^2(x+2h)$ because $h^2=-b$ and $h^3=-a$. The node is split exactly when $3h$ is a square. Since $a=v^2$, its split sign is $\chi_q(3h)=\chi_q(-3)$. We obtain

$$p\mid q+1-\chi_q(-3d)\,a_q(E) \qquad(q\mid c). \tag{1}$$

For $q\ne p$ this follows by taking traces on $p$-torsion. In multiplicative reduction the two local composition factors are the unramified split character and its product with the cyclotomic character. Twisting multiplies the two by $\chi_q(d)$. At a good prime $q\nmid c$, one instead obtains $a_q(F)\equiv\chi_q(d)a_q(E)\pmod p$.

Both tests continue to hold when $q=p$. In multiplicative reduction the unique unramified constituent has Frobenius eigenvalue equal to the split sign. In good ordinary reduction the eigenvalue on the unramified constituent is $a_p\bmod p$: reduction gives the étale quotient of order $p$, and its invertible Frobenius satisfies $\pi^2-a_p\pi+p=0$. The other constituent has nontrivial cyclotomic inertia. In good supersingular reduction the local residual representation is irreducible and the trace $a_p$ is zero modulo $p$. Thus the good curve matching a multiplicative curve must be ordinary, giving (1) since $p+1\equiv1\pmod p$. When both curves are good they have matching types and their traces satisfy the good-prime congruence. [Darmon–Diamond–Taylor, Propositions 2.11 and 2.12](https://www.math.mcgill.ca/darmon/pub/Articles/Expository/05.DDT/paper.pdf)

Define $T_q$ to consist of the traces of $y^2=x^3+3ux-2v^2$ as $u,v$ run over $\mathbb F_q$ with $u^3+v^4\ne0$, together with the integer $\chi_q(-3)(q+1)$. Then $\chi_q(d)a_q(E)$ must belong to $T_q$ modulo $p$, whether or not $q\mid c$. Counting affine points and adding the point at infinity gives the following sets.

| $q$ | $T_q$ |
| --- | --- |
| $5$ | $-6,-4,-2,0,1,2,3,4$ |
| $7$ | $-5,-3,0,1,2,4,8$ |
| $17$ | $-18,-8,-7,-6,-4,-3,-2,-1,0,2,3,4,5,8$ |
| $23$ | $-24,-9,-8,-4,-3,-2,-1,0,1,2,3,4,5,6,7,8$ |

## Why the base is odd, and what happens at 3

If $2\mid c$, Table 1 of Freitas–Naskręcki–Stoll forces $E=54\mathrm{a}1$. Then $a=v^2$ is odd and $a\equiv1\bmod4$, so the twist is $1$ or $-3$. Both have quadratic character $+1$ at 7. The curve has trace $-1$ at 7. Every element of $T_7$ differs from $-1$ by a nonzero integer of absolute value at most 9. This contradicts the trace congruence for all $p\ge11$. The same argument discards the model $54\mathrm{a}1$ whenever it occurs, since its only row in Table 1 requires these same twists.

If $3\mid c$, Table 2 forces $E=96\mathrm{a}1$ with $a\equiv\pm1\bmod9$. An integer square meeting that condition is $1\bmod9$, so $d=-3$ or $6$. At 7 the twist $-3$ demands trace $-4$, which misses $T_7$ modulo every $p\ge11$. At $17$ both twists demand trace $6$. None of the differences $6-t$ for $t\in T_{17}$ vanishes, and their only prime divisor at least 11 is 13. This also handles $p=17$ by the local argument above. We are left with $p=13$, $d=6$. The only $t\in T_{17}$ congruent to 6 modulo 13 is $-7$, a good-reduction trace. Of the $17^2$ residue pairs $(u,v)$, precisely 16 yield trace $-7$. They have $17\nmid uv$ and $u^3/v^4=5$ in $\mathbb F_{17}$.

Consequently $c^{13}\equiv6v^4\bmod17$, so $\chi_{17}(c)=-1$. Both $-1$ and every nonzero square are squares modulo 17. Since $c=\pm w^{n/13}$, the integer $n/13$ must be odd. Applying the argument above to each odd prime divisor of $n$ proves $n=13^k$.

For another prime $q\ge5$ dividing $w$, (1) now reads $13\mid q+1-\chi_q(-2)a_q(96\mathrm{a}1)$ because $-3d=-18$. Counting points for all primes $5\le q\le587$ gives exactly two possibilities:

| $q$ | $q+1-\chi_q(-2)a_q(96\mathrm{a}1)$ | $\chi_q(34)$ |
| --- | ---: | ---: |
| $383$ | $416$ | $+1$ |
| $587$ | $624$ | $-1$ |

At least one prime with the second character value must occur to odd multiplicity. Indeed, for $96\mathrm{a}1$ Table 1 permits rows 3 and 5. Row 3 requires $a\equiv2\bmod4$, impossible for a square. Row 5 gives odd $v$ and $u\equiv2\bmod8$. Hence $c^{13}\equiv1\bmod8$, so $c\equiv1\bmod8$. Put $m=|c|$. The Jacobi symbol $(2/m)$ is $+1$ and $(m/17)=-1$. Quadratic reciprocity therefore gives

$$\prod_{q^e\parallel m}\chi_q(34)^e=(2/m)(m/17)=-1.$$

All these primes are odd and $17\nmid m$. Since $\chi_3(34)=1$, the required prime has size at least 587. The multiplicity in $m=|w|^{n/13}$ has the same parity as its multiplicity in $w$.

## Why 43 cannot divide the base

Dropping the sign in (1) shows that $p$ must divide one of $44\pm a_{43}(E)$. The table gives the complete factor test using the models of Lemma 2.3.

| Cremona label | $[a_1,a_2,a_3,a_4,a_6]$ | $a_{43}$ | Possible $p\ge11$ |
| --- | --- | ---: | --- |
| 27a1 | $[0,0,1,0,-7]$ | $8$ | $13$ |
| 54a1 | $[1,-1,0,12,8]$ | $-10$ | $17$ |
| 96a1 | $[0,1,0,-2,0]$ | $4$ | none |
| 288a1 | $[0,0,0,3,0]$ | $0$ | $11$ |
| 864a1 | $[0,0,0,-3,6]$ | $-6$ | $19$ |
| 864b1 | $[0,0,0,-24,48]$ | $12$ | none |
| 864c1 | $[0,0,0,24,-16]$ | $-4$ | none |

At $p=11$, §7.1 of Freitas–Naskręcki–Stoll excludes $288\mathrm{a}1$ for nontrivial solutions. At $p=13$, Lemma 8.2 leaves only $96\mathrm{a}2,864\mathrm{a}1,864\mathrm{b}1,864\mathrm{c}1$. The first is 2-isogenous to $96\mathrm{a}1$, with the same good-prime traces. None has trace $\pm44\bmod13$. This last exclusion also works for arbitrary primitive $a^2+b^3=c^{13}$ with $c\ne0$, since dropping the split sign requires no square condition on $a$. For $p=17$, the model $54\mathrm{a}1$ was discarded at 7.

For $p=19$, the sole candidate $864\mathrm{a}1$ has trace $-6$ at 43. Since $\chi_{43}(-3)=1$, (1) forces $\chi_{43}(d)=-1$. Its traces at 5 and 23 are respectively $-1$ and $-6$. Neither lies in the corresponding $T_q\bmod19$, forcing $\chi_5(d)=\chi_{23}(d)=-1$. But $\chi_{43}(d)=\chi_5(d)\chi_{23}(d)$ for every $d\in D$, as one checks on $-1,2,3$. The contradiction completes the argument for 43.

## The other prime divisors and how to check them

For a proposed divisor $q\ge5$ of $w$, factor the positive integers in (1) for every curve and allowable twist. Retain prime factors $p\ge11$. The following are the possibilities even before imposing the published model restrictions or the tests at auxiliary primes.

| Proposed divisor $q$ | Candidates from $q+1\pm a_q(E)$ | After all tests |
| --- | --- | --- |
| $5,11,23$ | none | none |
| $43$ | $11,13,17,19$ | none |
| $83$ | $29$ | none |
| $251$ | $11$ | none |
| $263$ | $11,13,23,43$ | none |

For each surviving $p$, keep only pairs $(E,d)$ allowed by the cited results. Table 1 restricts $27\mathrm{a}1$ to $d=-2,6$ and $54\mathrm{a}1$ to $d=1,-3$. Table 2 restricts $96\mathrm{a}1$ to $d=-3,6$. For $p\ge17$, Lemma 6.1 excludes $27\mathrm{a}1$ when $p\equiv1\bmod3$ and $288\mathrm{a}1$ when $p\equiv1\bmod4$. For each remaining pair impose $\chi_r(d)a_r(E)\bmod p\in T_r\bmod p$ at $r=5,7,11,13,17,19,23,37$. The same pair must pass every test.

The verifier implements exactly these finite steps. It independently recounts the hand-proof tables using the original affine equations. Its run through 10,000 returned the seven primes in the table. A prime surviving these tests can still be impossible for other reasons. [Exact verifier](verify_prime_divisors.py)

~~~sh
python3 verify_prime_divisors.py --limit 10000
~~~

## A consequence for variable exponents

For each fixed prime $q\ge5$, only finitely many primitive solutions of $u^3+v^4=\pm w^n$ can have $q\mid w$, even as $n$ varies. Indeed (1) and Hasse's bound give $p\le(\sqrt q+1)^2$. For each of the finitely many possible $p$, the fixed signature $(3,4,p)$ has reciprocal sum less than one. Darmon–Granville gives finitely many primitive solutions. Each nonunit $|c|$ in that finite set has only finitely many representations as $|w|^{n/p}$. [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf)

In particular the set of positive integers $|w|$ that occur has natural density zero. For any $Y$, only finitely many of those bases are divisible by a prime between 5 and $Y$. The integers avoiding every such prime have density $\prod_{5\le q\le Y,\ q\ \mathrm{prime}}(1-1/q)$ by the Chinese remainder theorem. That product tends to zero.

The argument leaves open, in particular, the branch $3\mid w$ at exponent 13 subject to the displayed condition modulo 17. Ordinary abc gives finiteness for all primitive Beal counterexamples. Ruling out the remaining individual solutions is still necessary for the proposed implication.
