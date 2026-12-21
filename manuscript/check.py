"""Finite examples for the totient quotient criterion. Run with Python 3."""
from fractions import Fraction
from math import gcd, prod


def valuation(x, p):
    count = 0
    while x % p == 0:
        x //= p
        count += 1
    return count


def primes_to(n):
    primes = []
    for p in range(2, n + 1):
        if all(p % t for t in primes if t*t <= p):
            primes.append(p)
    return primes


primes = primes_to(4096)


def witness(q, a, b, r, s):
    A, B, h = a*r, b*s, b-a
    assert gcd(A, B) == gcd(A, h) == 2
    small = [p for p in primes if p <= 7]
    T = []
    H = 1

    def residual(p, K):
        e = valuation(q.numerator, p) - valuation(q.denominator, p)
        return e - a*valuation(H, p) + h*valuation(K, p)

    for p in reversed(small):
        if residual(p, 1) % 2:
            T.append(p)
            H *= p-1

    # Try small cutoffs and every eligible prime directly.
    for L in range(8, 2049):
        C = [p for p in primes if p <= L and p not in T]
        K = prod(p-1 for p in C)
        for z in [1] + [p for p in primes if L < p < 2*L]:
            k = K if z == 1 else K*(z-1)
            if all(residual(p, k) >= A-a and (residual(p, k)+a) % A == 0 for p in T):
                break
        else:
            continue
        break
    else:
        raise ArithmeticError((q, a, b, r, s))
    if z != 1:
        C.append(z)
    m = prod(p ** ((residual(p, k)+a)//A) for p in T)
    n = 1
    for p in C:
        d = residual(p, k)
        w = 1
        while d-h+B*w < A or (d-h+B*w) % A:
            w += 1
        m *= p ** ((d-h+B*w)//A)
        n *= p ** w
    return m, n, L


def phi_and_support(x):
    value = x
    factors = set()
    for p in primes:
        if x % p == 0:
            factors.add(p)
            value = value//p * (p-1)
            while x % p == 0:
                x //= p
        if x == 1:
            return value, factors
    raise ArithmeticError("unexpected prime divisors")


def verify(q, m, n, a, b, r, s):
    assert m > 0 and n > 0
    x, M = phi_and_support(m**r)
    y, N = phi_and_support(n**s)
    assert N <= M and q.denominator*x**a == q.numerator*y**b


def check_nested():
    small = primes_to(24)
    support = {i: {p for p in small if i % p == 0} for i in range(1, 25)}
    values = {}
    count = 0
    for a, b, r, s in [(3, 5, 2, 2), (3, 11, 4, 2), (1, 4, 3, 3), (2, 6, 2, 2)]:
        d, g = gcd(a*r, b*s), gcd(a*r, b-a)
        assert (b-a) % d == 0
        for x in support:
            for j in {r, s}:
                if (x, j) not in values:
                    values[x, j] = sum(gcd(k, x) == 1 for k in range(1, x**j + 1))
        for m, M in support.items():
            for n, N in support.items():
                if N <= M:
                    T = M - N
                    H = prod(p-1 for p in T)
                    q = Fraction(values[m, r]**a, values[n, s]**b)
                    for p in small:
                        f = valuation(q.numerator, p) - valuation(q.denominator, p) - a*valuation(H, p)
                        assert ((f+a) % g == 0 if p in T else f % d == 0)
                    count += 1
    print(count, "nested cases verified by counting coprime integers")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    check_nested()
    verify(Fraction(2), 54, 9, 3, 5, 2, 2)
    print("q = 2, m = 54, n = 9 verified")
    rationals = sorted({Fraction(i, j) for i in range(1, 8) for j in range(1, 8)})
    for args in [(3, 5, 2, 2), (1, 3, 2, 4), (3, 5, 4, 2)]:
        largest = 0
        for q in rationals:
            m, n, L = witness(q, *args)
            verify(q, m, n, *args)
            largest = max(largest, L)
        print(args, len(rationals), "positive rationals verified, largest cutoff", largest)
