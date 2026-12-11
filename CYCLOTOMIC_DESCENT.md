# Cyclotomic descent for repeated odd exponents

10 December 2026. **No proof of ordinary abc => Beal is claimed.** This continues EISENSTEIN_DESCENT.md using elementary cyclotomic ideal arithmetic. Only established general theorems are used; no unverified classification is invoked. Literature priority and formal verification have not been established.

## 1. Result

Let p,n be distinct odd primes, let K=Q(zeta_p), F=Q(zeta_p+zeta_p^(-1)), and let h^-=h_K/h_F denote the relative class number. Suppose

    u^p+v^p=w^n,  gcd(u,v)=1, u v != 0, w>1,

with u,v signed integers and w positive. If p|w and n does not divide h^-, put h=v_p(w). Define L=u+v>0 and Q=(u^p+v^p)/L>0. Then there exist coprime positive integers s,t with

    pL=s^n, Q=p t^n, w=st, v_p(s)=h, p does not divide t.

**Theorem.**

    t >= p^((p-1)(nh-1)-1) / 2^(p-1),
    w^n > p^((p-1)n(n-2)).

The theorem generalizes the earlier p=3 bound to arbitrary odd repeated prime exponents, in the stated ramified and relative-class-number case. Unlike an argument requiring element unique factorization, it works even if the class number of K is nontrivial. The stronger hypothesis n does not divide h_K is also sufficient, but is not necessary for this proof.

## 2. A norm-one extraction lemma

Write bar for complex conjugation. All embeddings of K commute with conjugation. Let beta be a nonzero algebraic integer, with principal ideal (beta)=a^n for an integral ideal a coprime to the unique prime lambda above p. Set r=beta/bar(beta). Assume n is an odd prime distinct from p and n does not divide h^-.

**Lemma.** There exists rho in K^* such that

    rho^n=r, rho bar(rho)=1, (rho)=a/bar(a).

Proof. The ideal class [a] has order dividing n. The class [a/bar(a)] has norm trivial in Cl(F) because the ideal norm of a is the same as that of bar(a). The norm map Cl(K) -> Cl(F) is onto on the n-primary parts: composing extension of ideals from F with norm gives squaring, which is an automorphism of the finite n-primary group for odd n. Since n does not divide h_K/h_F, the n-primary parts have equal sizes. The norm is consequently injective on the n-primary part of Cl(K), so [a/bar(a)]=1.

Choose delta in K^* with (delta)=a/bar(a). Then r=epsilon delta^n for a unit epsilon. Put k=delta bar(delta); this is a real unit since its fractional ideal is trivial. The equality r bar(r)=1 gives epsilon bar(epsilon)=k^(-n). Set

    gamma = delta epsilon k^((n-1)/2).

The multiplier of delta is a unit, so (gamma)=a/bar(a). Moreover gamma bar(gamma)= k*k^(-n)*k^(n-1)=1. Thus eta=r/gamma^n is a unit with eta bar(eta)=1. Under every complex embedding its absolute value is 1. By Kronecker's theorem eta is a root of unity. The roots of unity in K have order 2p as a group; since gcd(n,2p)=1, choose a root of unity xi with xi^n=eta. Now rho=xi gamma has all three properties. QED.

This unit correction is important: an arbitrary generator delta of the fractional ideal need not itself have absolute value 1 at all embeddings. The explicit correction above resolves that problem.

## 3. A local-to-global norm inequality

Let v_lambda be normalized by v_lambda(1-zeta)=1. Suppose in addition that beta and bar(beta) are lambda-adic units and M=v_lambda(beta-bar(beta))>0, with beta!=bar(beta). Then

    N(a) >= p^M / 2^(p-1).                                      (1)

Proof. The lemma gives rho^n=beta/bar(beta), a lambda-adic unit congruent to 1. Conjugation acts trivially on the residue field F_p, and rho bar(rho)=1, so rho reduces to either 1 or -1. Since n is odd, its nth power reduces to 1 only in the former case. Consequently rho=1 mod lambda. Factor

    rho^n-1=(rho-1)(1+rho+...+rho^(n-1)).

The second factor is a lambda-adic unit because n!=p. Hence v_lambda(rho-1)=M.

The ideal b=(rho-1)bar(a) is integral: (rho)bar(a)=a and 1*bar(a) is also integral. Because a is coprime to lambda, lambda^M divides b. The norm of lambda is p. Taking norms,

    p^M <= N(b)=|N_K/Q(rho-1)| N(a).

Every complex embedding of rho has absolute value 1 by rho bar(rho)=1, so each conjugate of rho-1 has absolute value <=2. Thus |N_K/Q(rho-1)|<=2^(p-1), proving (1). QED.

There is no assumption that n is coprime to p-1: the norm-one property forces rho modulo lambda to be a sign, avoiding that extra restriction.

## 4. Apply the inequality to the ramified case

Since p|w, Fermat's little theorem gives p|u+v, and neither u nor v is divisible by p. For any rational prime l dividing L, the binomial factor Q satisfies Q=p v^(p-1) modulo l. Therefore gcd(L,Q) has no prime other than p, and the elementary odd-prime lifting-the-exponent identity gives v_p(Q)=1. (Alternatively, expand (L-v)^p+v^p and divide by L; the first term has valuation 1 and all others have valuation >=2.) As LQ=w^n and v_p(L)=nh-1, the integers pL and Q/p are coprime with product w^n. This proves the claimed factorization pL=s^n, Q=p t^n, w=st.

Let lambda also denote 1-zeta when writing an element rather than its ideal. The ring of integers is Z[zeta], p is totally ramified, v_lambda(p)=p-1, and N(lambda)=p. Put

    alpha=u+zeta v=L-lambda v,
    beta=alpha/lambda=L/lambda-v.

Because v_lambda(L)=(p-1)(nh-1)>1 and v is a unit, beta is an algebraic integer and is a lambda-adic unit. Its conjugate has the same property.

The factorization in K is

    L product_(j=1 to p-1) (u+zeta^j v)=w^n.

Away from lambda the factors are pairwise relatively prime as ideals: a shared prime ideal divides (zeta^i-zeta^j)v, where the difference is a unit times lambda, and hence divides both rational integers u and v, violating their Bezout identity. At lambda each alpha_j has valuation exactly 1. Thus (beta)=a^n for an integral ideal a prime to lambda. Taking norms and using N(alpha)=Q gives N(a)=t.

Moreover bar(lambda)=-zeta^(-1)lambda, so

    beta-bar(beta)=L(1+zeta)/lambda.

The element 1+zeta reduces to 2, a unit at lambda. Since L>0, the difference is nonzero. Its valuation is

    M=(p-1)(nh-1)-1.

Equation (1) yields t>=p^M/2^(p-1). Since s>=p^h and 2<p,

    w=st > p^(M+h-(p-1))
         = p^((p-1)nh-2p+1+h)
         >= p^((p-1)(n-2)).

Taking nth powers proves the theorem.

A useful additional exact observation: every rational prime l|t is congruent to 1 modulo 2p. Indeed l!=p, l cannot divide uv or L, and -u/v has order exactly p in F_l^*. The prime l is odd (the only nonzero element of F_2 has order 1), so 2p|l-1. This statement follows from the integer factorization and does not need the relative-class-number assumption.

## 5. Companion bound when p divides an input instead

If p does not divide w, then p does not divide L or Q. The same gcd argument gives L=s^n, Q=t^n, w=st. If p divides one input, swap u,v if necessary to arrange p|v. Set beta=u+zeta v, without dividing by lambda. It is a lambda-adic unit, and the factorization gives (beta)=a^n and N(a)=t. Now beta-bar(beta)=(zeta-zeta^(-1))v, with valuation

    M=(p-1)v_p(v)+1.

The same lemma proves

    t >= p^((p-1)v_p(v)+1)/2^(p-1).

This is a bound on possible ramification in an input, not a quadratic-in-n bound in general. In particular we have not shown that p must divide w for arbitrary p. The previous modular input forcing 3|w was special to two cubes. No extension of that modular statement is assumed here.

## 6. Connection with ordinary abc

Let H be the largest magnitude of the original powered terms (so H>=w^n) and R=rad(uvw). The signed equation normalizes to a coprime positive sum. It has R<=|uvw|<=H^(2/p+1/n). Since p,n are distinct odd primes, the reciprocal sum is <=13/15<11/12 (indeed its maximum is 2/3+1/5). Ordinary abc at epsilon=1/22 with any constant K>=1 gives H<K^24 as in the companion projects. In the ramified case covered by the theorem,

    (p-1)n(n-2) < 24 log_p K_(1/22).

Thus the possible exponent is bounded at a square-root-in-log(K) scale for fixed p in this case. For p>=5, epsilon=1/4 also works uniformly, since 2/p+1/n<=11/15<4/5. Define K*_(1/4)=sup H/R^(5/4), finite under ordinary abc. The same theorem forces

    K*_(1/4) > p^[(p-1)n(n-2)(1-5/(2p)-5/(4n))].

The strict inequality follows from H>w-bound and positivity of the last factor. This is a necessary quantitative condition, not a contradiction with ordinary abc. The constant remains unknown. If n divides h^-, the descent has not been established; for each fixed p this is a finite set of prime exponents, but it is not uniformly finite as p varies. If p does not divide w and no high input valuation is known, the main height bound is unavailable. Pairwise distinct exponent signatures are not covered.

## 7. Established foundations and continuation

Standard cyclotomic facts used here (integer ring, ramification of p, roots of unity, conjugation) can be found in Lawrence C. Washington, *Introduction to Cyclotomic Fields*, 2nd ed., Springer, 1997, and in the [Encyclopedia of Mathematics entry on cyclotomic fields](https://encyclopediaofmath.org/wiki/Cyclotomic_field). The only other inputs are elementary ideal norm/class-group arithmetic and Kronecker's theorem on algebraic integers with all conjugates on the unit circle. The norm-one correction and the specific quantitative bound are derived in full above. No novelty claim is made without a wider review of published literature.

A direction suggested by the exact equation rho^n=(u+zeta v)/(u+zeta^(-1)v) * (bar(lambda)/lambda) is to study the constraint that this nth power lies in the one-dimensional rational fractional-linear family in u/v. The norm inequality only uses a single ramified prime and an elementary archimedean bound; the rationality constraint across all conjugates may give more information. Turning it into a contradiction (or into a smaller primitive solution) remains open. In particular this round has not obtained the desired infinite descent or exception amplification.

The companion abc_BealeChat repository was also reviewed, including its exact local counts and earlier finite searches. The present theorem is a different, arithmetic-global restriction and does not depend on those computations. No new computational result is claimed.
