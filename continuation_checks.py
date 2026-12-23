"""Finite tests for fibres.tex and paths.tex. Standard Python 3.10+.

These checks do not prove asymptotic statements. In particular the row
experiments test local counting identities without assuming Hall failure.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations
from math import gcd, isqrt, lcm
from random import Random


def require(ok, label):
    if not ok:
        raise AssertionError(label)


def moments():
    tests = 0
    for theta in (F(0), F(1, 10), F(1, 4), F(301, 1000), F(1, 3)):
        for lam in (F(0), theta, F(3, 10), F(1, 3), F(1)):
            for a in (1, 2, 5, 15, 73, 10000):
                # Eliminate kappa, retaining the rounding error at a+1.
                left = (1-2*lam-a*(lam-theta))*(a-(a+1)*theta)
                right = (3*lam+(a+1)*(lam-theta))*(1+a*theta)
                c = (3+theta)*lam-1
                require(right-left == (lam-theta)*a*a+c*a+(4-2*theta)*lam,
                        'elimination')
                b = 3-7*theta+4*theta**2
                require(c*c-4*(lam-theta)*(4-2*theta)*lam ==
                        1-2*b*lam-(7-14*theta-theta**2)*lam**2,
                        'discriminant')
                tests += 1
    print(f'Consecutive moment identities: {tests} exact rational tests.')
    K = (6, 8, 9, 10, 11)
    for start in (0, 5, 10**80-10, lcm(*K)**20-11):
        for m in (2, 3, 4, 5):
            H = 117
            actual = sum(sum(x % k == 0 for k in K)**m
                         for x in range(start, start+H))
            counts = {1: 1}
            for _ in range(m):
                new = Counter()
                for b, mult in counts.items():
                    for k in K:
                        new[lcm(b, k)] += mult
                counts = new
            explicit = sum(t*((start+H-1)//b-(start-1)//b)
                           for b, t in counts.items())
            expected = sum(F(H*t, b) for b, t in counts.items())
            require(actual == explicit and abs(expected-actual) <= len(K)**m,
                    'rounding over translated blocks')
    print('LCM moments: 16 translated block checks.')
    for th in [F(1, 4), F(301, 1000)]:
        def discrete(a):
            return a*(1+a*th)/(a*a+(3+th)*a+4-2*th)
        # Discrete derivative changes sign once: its numerator is a
        # quadratic with negative leading term and positive constant.
        a = 1
        while discrete(a+1) > discrete(a):
            a += 1
        t = discrete(a)
        require(t > th and discrete(2*a) < t, 'peak')
        print(f'theta={th}, best integer a={a}, one-factor bound={t}.')


def divisors(n):
    return sum(1 + (k*k != n) for k in range(1, isqrt(n)+1) if n % k == 0)


def audit_bad(length, H, U, bad):
    counts = Counter((b-j*h, j) for b in bad for j in range(1, H+1)
                     for h in range(1, U+1) if 0 <= b-j*h < length)
    P = max(map(divisors, range(1, length)))
    m = len(bad)
    require(sum(v*v for v in counts.values()) <= U*(m*H+m*m*P),
            'simultaneous endpoint losses')


def paths(H, mode):
    Q, L = 503, 240
    U = L//(8*H*2)  # Two test times 1,2. No use of Katz--Tao numerically.
    rng = Random(711)
    primes = [p for p in range(Q+1, 2*Q+1)
              if all(p % k for k in range(2, isqrt(p)+1))]
    roots = [0, 1253, -3217, 7937]
    starts = {p: (roots[i % 4] if mode == 'cluster' else rng.randrange(p))-p*(L//2)
              for i, p in enumerate(primes)}
    rows = {p: {starts[p]+i*p for i in range(L)} for p in primes}
    mid = defaultdict(list)
    for p in primes:
        for i in range(L//4, 3*L//4+1):
            mid[starts[p]+i*p].append(p)
        audit_bad(L, H, U, {i for i in range(L) if rng.randrange(5) == 0})
    V = set.union(*rows.values())
    require(max(V)-min(V) < Q*Q, 'diameter')
    triples = Counter()
    lifts = Counter()
    originals = set()
    groups = defaultdict(list)
    slopes = set()
    for x, through in mid.items():
        for p, q in permutations(through, 2):
            for k in range(1, U+1):
                triples[p, k*q % p] += 1
                for a in range(1, H+1):
                    t = a*k*q
                    require(x+t in rows[q] and x+2*t in rows[q], 'full step')
                    lifts[p, t] += 1
                    originals.add((p, q, x, t))
                for h in range(1, U+1):
                    if gcd(h, k) != 1:
                        continue
                    d = h*p-k*q
                    require(d != 0 and (d, h*p) not in slopes, 'recovery')
                    slopes.add((d, h*p))
                    groups[d].append((p, q, h, k, x))
                    for j in range(H+1):
                        y = x+j*h*p
                        require(y in rows[p] and y-j*d in rows[q], 'paired values')
    require(len(originals) == len(lifts), 'unique full step')
    require(sum(lifts.values()) == H*sum(triples.values()), 'total dilation')
    for p, t in lifts:
        require(lifts[p, t] <= divisors(t//next(q for q in primes if t % q == 0)),
                'dilation multiplicity')
    # Include negative differences, sparse sublists and lists chosen by popularity.
    for B in (set(groups), {d for d in groups if d % 11 == 3},
              {d for d, g in groups.items() if len(g) >= 3}):
        r = len(B)
        variance = F(0)
        pairs = bound = 0
        for p in primes:
            c = Counter(-d % p for d in B)
            squares = sum(w*w for w in c.values())
            pairs += squares-r
            variance += squares-F(r*r, p)
            bound += sum(min(U, w)*triples[p, a] for a, w in c.items())
        require(sum(len(groups[d]) for d in B) <= bound, 'weighted residue bound')
        require(pairs <= 2*r*r and variance <= 21*Q*r, 'collision and sieve bounds')
    chosen = 0
    for d, edges in groups.items():
        used = set()
        deg = Counter(p for a, b, *_ in edges for p in (a, b))
        for p, q, h, k, x in edges:
            require(deg[p] <= triples[p, -d % p]+triples[p, d % p],
                    'two orientations')
            if p not in used and q not in used:
                used.update([p, q])
        require(len(used)*max(deg.values()) >= len(edges), 'greedy matching')
        chosen += len(used)//2
    print(f'{mode:7} H={H}, U={U}, paths={len(slopes)}, differences={len(groups)}, '
          f'matched={chosen}, max dilation multiplicity={max(lifts.values())}.')



def coding():
    """A small projection obstruction and a concrete two-prime encoding."""
    from itertools import product
    base = [(0, 0), (-1, 1), (3, -1)]
    H, L = 3, 300
    Q, Y = L**3, L//H
    h, k = 61, 23
    require(all(len({x+j*t for x, t in base}) == 2 for j in range(1, H+1)),
            'three lines')
    # Enumerate all linear maps in dimension two. Every nonzero difference
    # of slope vectors is killed by exactly ell functionals.
    ell = 19
    collisions = 0
    for a, b in product(range(ell), repeat=2):
        lifted = [((a*x+b*y) % ell, (a*t+b*u) % ell)
                  for (x, t), (y, u) in product(base, repeat=2)]
        collisions += sum(v*(v-1)//2 for v in Counter(t for x, t in lifted).values())
        for j in range(1, H+1):
            values = {x+j*t for x, t in lifted}
            require(len({v % ell for v in values}) <= 4 and len(values) <= (j+1)*4,
                    'lifting loss')
    require(collisions == 36*ell, 'linear compression')
    print(f'Linear maps tested={ell**2}, total colliding slope pairs={collisions}.')

    def is_prime(n):
        return n > 1 and all(n % d for d in range(2, isqrt(n)+1))
    def triple(low, high, step):
        return next(v for v in range(low+step+1, high-step+1)
                    if all(is_prime(v+i*step) for i in (-1, 0, 1)))
    # Concrete translated triple. This checks only the encoding identities,
    # not the asymptotic minimum size L^(3-eta) in the projection test.
    require(is_prime(h) and is_prime(k), 'two small primes')
    p0 = triple(13*Q//10, 14*Q//10, 6*k)
    q0 = triple(11*Q//10, 12*Q//10, 6*h)
    scale = 6*h*k
    u, d = h*p0, h*p0-k*q0
    require(4*Q*Y < 10*d < 8*Q*Y, 'macroscopic d')
    labels = set()
    points = [set() for _ in range(H)]
    for x, t in base:
        p, q = p0+6*k*t, q0+6*h*t
        labels.update((p, q))
        require(scale*t+u == h*p == k*q+d, 'common shift')
        for j in range(1, H+1):
            v = (x+1)*scale+j*h*p
            require(v-j*d == (x+1)*scale+j*k*q, 'paired projection')
            points[j-1].add(v)
        require(0 <= (x+1)*scale and (x+1)*scale+(L-1)*max(p, q) < 2*Q*L,
                'diameter with translated origins')
    require(len(labels) == 6 and all(len(pts) == 2 for pts in points), 'projection sizes')
    print(f'Three-line example: p0={p0}, q0={q0}, u={u}, d={d}, '
          f'labels={len(labels)}, projection sizes={[len(pts) for pts in points]}.')


if __name__ == '__main__':
    moments()
    coding()
    for h in (2, 3, 5):
        for style in ('cluster', 'random'):
            paths(h, style)
