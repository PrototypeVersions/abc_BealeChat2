# Critical curves and arithmetic amplification

Continuation, 10 December 2026. No complete proof of ordinary abc => Beal is claimed. These are elementary conditional consequences of ordinary abc and an unconditional ramification bound; no priority claim or Lean certification is made.

## Input

The supplied Overleaf archive abc_beal_note_overleaf(1).zip consolidates the earlier finiteness, signature exclusion, 16384 numerical certificate, two-cube descent, polynomial case and Lean formalization. Its section on the missing step explicitly proposes amplification, discusses Belyi maps, and distinguishes a strategy obstruction from independence. Its two-fifth-power observation confirms that simply generalizing the cubic identity does not improve the original fifth-power radical estimate. We retain the established results from README, AMPLIFICATION and RATIONAL_MAPS; no original repository is edited.

## 1. A uniform radical-defect theorem for fixed-coefficient equations

Fix nonzero integers a,b,c, positive integer exponents p,q,r, and let (X,Y,Z) range over nonzero integers with gcd(X,Y,Z)=1 and

    a X^p + b Y^q = c Z^r.

Set e_1=p,e_2=q,e_3=r, s=1/p+1/q+1/r, H=max(|aX^p|,|bY^q|,|cZ^r|).
Put G=lcm(|a|,|b|,|c|), J=rad(|abc|), and C=|a|^(-1/p)|b|^(-1/q)|c|^(-1/r).
For the three base magnitudes x_i define

    B_i = (H/|coefficient_i|)^(1/e_i) / rad(x_i) >= 1.

**Theorem.** Assuming ordinary abc with constant K_epsilon at exponent 1+epsilon,

    product B_i <= JC (G K_epsilon)^(1/(1+epsilon))
                    H^(s-1/(1+epsilon)).                       (1)

Proof. Let g=gcd(|aX^p|,|bY^q|,|cZ^r|). For any prime l, one base is an l-adic unit by the primitive hypothesis. Thus v_l(g)<=max(v_l(a),v_l(b),v_l(c)) and g divides G. Divide by g and, if needed, move a negative term to the other side to make a positive coprime sum. Its largest term is H/g; its radical R is at most J rad(|X|)rad(|Y|)rad(|Z|). Hence

    H/G <= H/g <= K_epsilon (J C H^s / product B_i)^(1+epsilon).

Rearrange. QED.

This proves finiteness when s<1 by choosing epsilon with s<1/(1+epsilon). This is the familiar abc generalized Fermat argument with coefficients, not claimed as new.

The useful extra conclusion is at the critical boundary s=1. For any sequence of primitive solutions with H tending to infinity,

    log B_i / log H -> 0   (each i),
    log |x_i| / log H -> 1/e_i,
    log rad(x_i) / log H -> 1/e_i,
    log (|x_i|/rad(x_i)) / log H -> 0.

Indeed all B_i>=1, and (1) for each fixed epsilon bounds each log B_i/log H from above by epsilon/(1+epsilon)+o(1); let epsilon tend to zero. Sandwich rad(x_i)<=|x_i|<=(H/|coefficient_i|)^(1/e_i). The inequalities prove all four limits, uniformly in the sense that for each fixed tolerance only finitely many primitive solutions violate it. There is no dependence on the manner in which the points are generated.

## 2. Powerful-coordinate exclusion at critical signatures

Fix a finite set S of primes. A nonzero integer is powerful outside S if every prime outside S occurring in it has valuation at least 2. If x_i is powerful outside S,

    rad(x_i) <= rad(product of primes in S) |x_i|^(1/2).

(The bound also covers units.) For any fixed critical signature and fixed coefficients, there are, assuming abc, only finitely many primitive solutions with ANY one coordinate powerful outside S. More generally the same holds if log(|x_i|/rad(x_i)) >= delta log H for some fixed delta>0, by section 1.

For explicit dependence, set s_i=1-1/(2e_i)<1. Then the radical of the normalized abc triple is at most

    J rad(product S) C_i H^s_i,

where C_i=product |coefficient_j|^(-1/e_j) with the exponent for coefficient i replaced by -1/(2e_i). Hence for epsilon with (1+epsilon)s_i<1,

    H <= [G K_epsilon (J rad(product S) C_i)^(1+epsilon)]
                ^(1/[1-(1+epsilon)s_i]).

In particular the denominator can be powerful without being a perfect power: the argument does not need a fixed exponent or uniform squarefree kernel.

## 3. Application to the two-cube family

Suppose a hypothetical primitive Beal solution gives signed cubes u^3+v^3=k=w^n (w>1). Consider the smooth plane cubic

    E_k: X^3+Y^3=k D^3.

It has a rational point (u:v:1), hence is a genus-one curve that can be made an elliptic curve by choosing a rational origin. We do NOT know that this point produces a positive-rank elliptic curve. If there are infinitely many rational points, each may be represented by primitive integer coordinates (X,Y,D), unique up to simultaneous sign. Points with a zero coordinate are finite and irrelevant to unbounded sequences. Bounded H permits only finitely many points.

Since p=q=r=3, section 1 applies at the exact critical boundary. In particular along any unbounded sequence,

    log rad(|D|) / log H -> 1/3,
    log |D| / log H -> 1/3.

This is a severe restriction on an attempt to use multiples of a rational point to regenerate higher powers.

Let S consist of primes dividing k. In the normalized positive abc triple from such a rational point, the term corresponding to kD^3 is |k D^3|/g, where g divides |k|. If that term is a perfect power of some exponent m>=4 (even if m changes from point to point), then for every prime l outside S we have m | 3 v_l(D). Thus if l divides D then v_l(D) is a positive multiple of m/gcd(m,3)>=2. D is powerful outside S. Section 2 excludes infinitely many such points under ordinary abc. The same conclusion holds for any positive proportionality factor supported only on S when interpreting the term as a higher power.

For example, if m=n>10^9 is an odd prime, then D would have to be an nth power outside S. The starting point D=1 is consistent with the theorem; no argument is given excluding it.

This closes the naive route of obtaining infinitely many two-cube Beal-type triples by varying rational points on this *fixed* cubic while preserving the third term's higher power. More generally, irrespective of whether the third term is a perfect power, the critical-signature defect theorem shows that the quality of these particular normalized abc triples tends to 1. Indeed log H/g=log H+O(1), and abc gives liminf log R/log H>=1, while the product radical bound gives limsup<=1. This is not a prohibition on other arithmetic constructions from the seed.

## 4. Unconditional geometric obstruction, arbitrary source curves

Let C be a smooth projective geometrically connected curve over Q, of genus g, and f:C -> P^1 a nonconstant rational map of degree d. Assign weights e_P>=1 to finitely many geometric source points (weight 1 elsewhere), with W=sum_P(1-1/e_P). Target boundary points 0,1,infinity have weights p,q,r, s=1/p+1/q+1/r. Suppose that for every P over a target boundary j the local degree m_P satisfies

    target_weight_j | m_P e_P.

Then

    d(1-s) <= 2g-2+W.                                       (2)

Proof. Write T=f^(-1)({0,1,infinity}), N=|T|. Over these three fibers the ramification contribution is 3d-N. Riemann-Hurwitz bounds it by 2g-2+2d; hence N>=d+2-2g. Divisibility gives 1/e_P<=m_P/target_weight_j. Summation yields d s >= sum_{P in T}1/e_P >= N-W >= d+2-2g-W. Rearrange. QED.

For an elliptic curve (g=1), no unweighted rational map can have target hyperbolic signature s<1 with this formal ramification condition. Source weights can overcome this bound only by paying W; these weights represent additional divisibility hypotheses, not facts about arbitrary rational points. The genus-zero specialization with three weighted boundary points recovers RATIONAL_MAPS.md section 1. This is standard Riemann-Hurwitz reasoning applied to the proposed amplification, not an independence result.

## 5. Research status and next step

Ordinary abc makes primitive Beal solutions finite. The critical-curve estimates describe the asymptotic loss of higher-power divisibility on a natural elliptic orbit, and the ramification bound restricts formal geometric constructions. Both are limitations of specific routes, not a proof that the desired implication cannot be established.

A successful amplification still needs a nonformal mechanism specific to a single hypothetical seed: perhaps a sequence of distinct twists with controlled coefficient radical, or a descent that makes a new smaller primitive solution instead of producing infinitely many large ones. In the variable-coefficient case the factors G and J in (1) can grow, so this analysis cannot simply be applied uniformly; controlling those factors is a precise target. No such mechanism has been proved here.

Recent literature check: a computer-assisted preprint claims the full signed (3,5,7) exclusion (arXiv:2609.26996). It is not independently certified in this work, so the existing numerical search continues to retain that signature. See https://arxiv.org/abs/2609.26996 and https://isitsolved.com/journal/iis%3A2611.00328. No new numerical exclusion is claimed in this session.
