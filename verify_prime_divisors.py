"""Exact finite-field calculations for PRIME_DIVISORS.md. Uses only Python 3."""

import argparse
from functools import lru_cache
from math import isqrt


# Cremona labels and [a1,a2,a3,a4,a6] from Freitas–Naskręcki–Stoll, Lemma 2.3.
MODELS = {
    "27a1":   (0, 0, 1, 0, -7),
    "54a1":   (1, -1, 0, 12, 8),
    "96a1":   (0, 1, 0, -2, 0),
    "288a1":  (0, 0, 0, 3, 0),
    "864a1":  (0, 0, 0, -3, 6),
    "864b1":  (0, 0, 0, -24, 48),
    "864c1":  (0, 0, 0, 24, -16),
}
TWISTS = (-6, -3, -2, -1, 1, 2, 3, 6)
AUXILIARY_PRIMES = (5, 7, 11, 13, 17, 19, 23, 37)


@lru_cache(maxsize=64)
def characters(q):
    values = [-1] * q
    values[0] = 0
    for y in range(1, (q + 1) // 2):
        values[y * y % q] = 1
    return values


def trace(q, model):
    a1, a2, a3, a4, a6 = model
    chi = characters(q)
    return -sum(
        chi[((a1*x + a3)**2 + 4*(((x + a2)*x + a4)*x + a6)) % q]
        for x in range(q)
    )


def trace_by_points(q, model):
    """Independent count using the original equation and every affine (x,y)."""
    a1, a2, a3, a4, a6 = model
    affine = 0
    for x in range(q):
        rhs = (x**3 + a2*x*x + a4*x + a6) % q
        for y in range(q):
            if (y*y + a1*x*y + a3*y) % q == rhs:
                affine += 1
    return q - affine  # The projective curve contributes one point at infinity.


@lru_cache(maxsize=None)
def model_trace(q, label):
    return trace(q, MODELS[label])


def good_frey_traces(q, count=trace):
    values = set()
    for a in {v*v % q for v in range(q)}:
        for b in range(q):
            if (a*a + b**3) % q:
                values.add(count(q, (0, 0, 0, 3*b, -2*a)))
    return values


@lru_cache(maxsize=None)
def local_traces(q):
    good = good_frey_traces(q)
    multiplicative = characters(q)[-3 % q] * (q + 1)
    return good | {multiplicative}


@lru_cache(maxsize=None)
def local_traces_mod(q, p):
    return {t % p for t in local_traces(q)}


def allowed_twists(label):
    # An integer square is 0 or 1 modulo 4 and 0,1,4,7 modulo 9.
    # These three restrictions follow from Tables 1 and 2 of the paper.
    return {"27a1": (-2, 6), "54a1": (1, -3), "96a1": (-3, 6)}.get(label, TWISTS)


def allowed_label(p, label):
    if p == 11:
        return label not in {"27a1", "288a1"}  # Section 7.1
    if p == 13:
        return label in {"96a1", "864a1", "864b1", "864c1"}  # Lemma 8.2
    if label == "27a1" and p % 3 == 1:
        return False  # Lemma 6.1(1)
    if label == "288a1" and p % 4 == 1:
        return False  # Lemma 6.1(2)
    return True


@lru_cache(maxsize=None)
def compatible(p, label, d):
    if not allowed_label(p, label):
        return False
    for r in AUXILIARY_PRIMES:
        twisted_trace = characters(r)[d % r] * model_trace(r, label)
        if twisted_trace % p not in local_traces_mod(r, p):
            return False
    return True


def prime_divisors(n):
    factors = set()
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            factors.add(divisor)
            while n % divisor == 0:
                n //= divisor
        divisor += 1
    if n > 1:
        factors.add(n)
    return factors


def candidates(q):
    """Triples (prime exponent, curve, global twist) still possible when q | w."""
    chi = characters(q)
    surviving = set()
    for label in MODELS:
        t = model_trace(q, label)
        for d in allowed_twists(label):
            order = q + 1 - chi[-3*d % q] * t
            for p in prime_divisors(order):
                if p >= 11 and compatible(p, label, d):
                    surviving.add((p, label, d))
    return surviving


def primes_through(limit):
    return [q for q in range(5, limit + 1)
            if all(q % d for d in range(2, isqrt(q) + 1))]


def check_divisors_when_three_divides_base():
    possible = []
    for q in primes_through(587):
        t = model_trace(q, "96a1")
        assert t == trace_by_points(q, MODELS["96a1"])
        order = q + 1 - characters(q)[-2 % q] * t
        if order % 13 == 0:
            possible.append((q, order, characters(q)[34 % q]))
    assert possible == [(383, 416, 1), (587, 624, -1)]
    return possible


def check_hand_proof():
    for q in (5, 7, 17, 23, 43):
        for label, model in MODELS.items():
            assert model_trace(q, label) == trace_by_points(q, model)
    for q in (5, 7, 17, 23):
        assert good_frey_traces(q) == good_frey_traces(q, trace_by_points)
    assert [model_trace(43, label) for label in MODELS] == [8, -10, 4, 0, -6, 12, -4]
    assert local_traces(7) == {-5, -3, 0, 1, 2, 4, 8}
    assert all(characters(7)[d % 7] * model_trace(7, "54a1") == -1
               for d in allowed_twists("54a1"))
    assert model_trace(7, "96a1") * characters(7)[-3 % 7] == -4
    assert all(characters(17)[d % 17] * model_trace(17, "96a1") == 6
               for d in allowed_twists("96a1"))
    assert 6 not in local_traces(17)
    assert {p for t in local_traces(17) for p in prime_divisors(abs(t - 6))
            if p >= 11} == {13}
    assert {t for t in local_traces(17) if t % 13 == 6} == {-7}
    assert characters(17)[6] == -1 and characters(17)[16] == 1
    pairs = [(u, v) for u in range(17) for v in range(17)
             if (u**3 + v**4) % 17 and trace(17, (0, 0, 0, 3*u, -2*v*v)) == -7]
    assert len(pairs) == 16
    assert all(u*v % 17 and (u**3 - 5*v**4) % 17 == 0 for u, v in pairs)
    for q in (5, 23):
        assert model_trace(q, "864a1") % 19 not in local_traces_mod(q, 19)
    assert all(characters(43)[d % 43] == characters(5)[d % 5] * characters(23)[d % 23]
               for d in TWISTS)
    assert not candidates(43)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=1000, help="largest prime divisor to test")
    args = parser.parse_args()
    check_hand_proof()
    print("Independent point counts agree for the hand proof.")
    for q in (5, 7, 17, 23):
        print(f"Allowed local traces at {q}: {sorted(local_traces(q))}")
    print("Model traces at 43:", {label: model_trace(43, label) for label in MODELS})
    print("Co-divisors when 3 divides the base, through 587:",
          check_divisors_when_three_divides_base())
    excluded = [q for q in primes_through(args.limit) if not candidates(q)]
    print(f"Excluded prime divisors from 5 through {args.limit}: {excluded}")
    print("The modulus-7 proof separately excludes 2 as a divisor of the base.")


if __name__ == "__main__":
    main()
