"""Finite tests for centered.tex. Run with Python 3.10+ without -O."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod
from local_checks import predicted

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def primes_to(n):
    return [p for p in range(2, n + 1) if all(p % d for d in range(2, isqrt(p) + 1))]


def check_centers():
    """Compare every translated congruence with an actual CRT start."""
    count = negative = 0
    for Q in (2, 3, 5, 6, 8, 9, 10, 12, 15, 20):
        units = [x for x in range(Q) if gcd(x, Q) == 1]
        images = [{(d*d + j*d) % Q for d in units} for j in range(Q)]
        density = F(sum(map(len, images)), Q*Q)
        tau = sum(Q % d == 0 for d in range(1, Q+1))
        assert density * tau >= 1
        for A, n, H in product((5, 7), (13, 17), (1, 8, 21, 32, 63)):
            primes = [p for p in primes_to(n) if p > A]
            mod = prod(primes)
            weights = [(mod//p)*pow(mod//p, -1, p) for p in primes]
            low = (H+2-Q)//2  # ceil((H+1-Q)/2)
            total = 0
            for t, b in product(range(Q), repeat=2):
                reps = [low + (p*p+t*p+b-low) % Q for p in primes]
                m = -sum(w*r for w, r in zip(weights, reps)) % mod + mod
                union = set()
                for p, r in zip(primes, reps):
                    assert (m+r) % p == 0 and -Q <= 2*r-H-1 < Q
                    for j in range((1-r+p-1)//p, (H-r)//p+1):
                        x = r+j*p
                        assert 1 <= x <= H and (x-b) % Q in images[(j+t) % Q]
                        negative += j < 0
                        union.add(x)
                actual = {x for x in range(1, H+1) if any((m+x) % p == 0 for p in primes)}
                assert actual == union
                total += len(union)
                count += 1
            bound = density*(H*(1+F(Q, A))+F(H*H, 4)*(F(1, A)-F(1, n)))
            assert F(total, Q*Q) <= bound
    assert negative > 0
    print(f"CRT translations checked: {count}, negative-index incidences: {negative}")


def check_hybrid():
    """Check the high digit block, then an extra low digit with all shifts."""
    for q in (2, 3, 5):
        R = q**q
        graph = [-sum(i*((x//q**i) % q)*q**i for i in range(q)) for x in range(R)]
        # For j with the same residue mod q the vanished digit is the same.
        # Enumerate all j at small q and a deterministic sample at q=5.
        slopes = range(R) if q < 5 else list(range(20))+[R-1]
        for j in slopes:
            assert len({(f+j*x) % R for x, f in enumerate(graph)}) <= R//q
        if q < 5:
            for j in range(q*R):
                leaf = {(f+j*x) % R for x, f in enumerate(graph)}
                z = F(len(leaf), R)
                # Independent uniform shifts, summed by each pair intersection.
                total = 0
                for t in range(q):
                    for low in range(q):
                        branches = [x for x in range(q) if (x*x+(t+j)*x) % q == low]
                        if len(branches) == 1:
                            total += z
                        if len(branches) == 2:
                            total += F(sum(len(leaf | {(x+h) % R for x in leaf})
                                           for h in range(R)), R*R)
                assert total / (q*q) == z - F(q-1, 2*q)*z*z
        print(f"High digit block q={q}: {len(slopes)} slopes tested")


def primes_in_upper_half(N):
    """Lower bound for pi(2**N)-pi(2**(N-1)), justified in README.md."""
    n = 2**N
    return (n-(N+1)-N*isqrt(n)-2*(n//3)-N)//N


def certificates():
    """Each printed K certifies h_P(n)>n*K by the finite criterion alone."""
    print(" N    K (squarefree)      K (prime powers)    Q>n (powers)")
    primes = primes_to(4096)
    for N in (64, 128, 256, 512, 1024, 2048):
        n = 2**N
        count = primes_in_upper_half(N)
        results = []
        for powers in (False, True):
            best, modulus, details = 0, None, None
            # This is just a list of candidates, not an optimality claim.
            # q=2 uses a high block, q=3 uses a high block when a>=3.
            choices = [(1, 1, 1, 1)] if not powers else product(range(1, 8), range(1, 6),
                                                                range(1, 4), range(1, 4))
            for exponents in choices:
                Q = 1
                delta = F(1)
                for i, q in enumerate(primes):
                    assert q <= n//2
                    a = exponents[i] if i < 4 else 1
                    Q *= q**a
                    nu = predicted(q, a)[1]
                    if a >= q:
                        z = F(1, q)
                        for _ in range(a-q):
                            z -= F(q-1, 2*q)*z*z
                        nu = min(nu, z)
                    delta *= nu
                    if Q > n*n:
                        break
                    if i < 3 or Q*Q < n:
                        continue
                    # At A=n/2 the strict test becomes
                    # n*K^2 + 4*(n+2Q)*K < 4*count/delta.
                    u, v = delta.numerator, delta.denominator
                    aa, bb, cc = n*u, 4*(n+2*Q)*u, 4*count*v-1
                    K = (isqrt(bb*bb+4*aa*cc)-bb)//(2*aa)
                    if K > best:
                        H = n*K
                        assert delta*(H*(1+F(2*Q, n))+F(H*H, 4*n)) < count
                        best, modulus, details = K, Q, (i+1, *exponents)
                    if Q > n and i >= 4 and 2*Q*u >= count*v:
                        break
            assert best > 0
            results.append(best)
            if powers and N == 256:
                print(f"  Witness N=256: first {details[0]} primes, initial powers={details[1:]}")
        assert results[1] >= results[0]
        print(f"{N:4} {results[0]:17} {results[1]:22} {str(modulus>n):>8}")


if __name__ == "__main__":
    check_centers()
    check_hybrid()
    certificates()
