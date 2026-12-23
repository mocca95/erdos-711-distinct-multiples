"""Finite audits for 'Distinct multiples at moderate starting points'.

Run with Python 3.10+ and no third-party dependencies. This checks exact
arithmetic and a small incidence experiment. The asymptotic proof, Hall's
theorem and the Katz--Tao projection theorem are not verified by this code.
"""
from collections import Counter
from fractions import Fraction as F
from math import isqrt


def check(ok, description):
    if not ok:
        raise AssertionError(description)


def exponent_audit():
    def poly(a):
        return a**3 - 4 * a + 2

    lo, hi = F("1.675130870"), F("1.675130871")
    check(poly(lo) < 0 < poly(hi), "root bracket")
    check(3 * lo**2 > 4 and lo > 0, "monotone to the right")
    for a in (lo, hi):
        old = a / (2 + 2 * a)
        new = 1 / (5 - a)
        check(F(".313093") < old < F(".313094"), "old exponent")
        check(F(".300763") < new < F(".300764"), "new exponent")
        check(new / 2 < F(1, 4) < new < old < F(1, 3), "comparison")
    # The worst case for the two numerical guards in the proof is at
    # lambda=0.300, beta=1.68 and (for the second one) h_i=0.581.
    lam, beta = F(".300"), F("1.68")
    check(lam + (4 * lam - 1) / beta > F(".419"), "smaller scale")
    check(F(".581") < 2 * lam, "upper scale")
    check((3 + beta) * lam - 1 - (beta - 1) * F(".581") > 0, "m_i>h_j")
    # Formal coefficient vectors of linear forms in lambda, h1, h2,
    # mu1, mu2, delta1, delta2. The identity is affine in beta, so
    # evaluation at two distinct rational arguments suffices.
    for b in (F(1), F(2), F("1.676")):
        for i in range(7):
            l, h1, h2, u1, u2, d1, d2 = [int(j == i) for j in range(7)]
            t1, t2 = 3*l - u1 - b*d1, 3*l - u2 - b*d2
            # Slacks of the two mixed inequalities and the two
            # overlap inequalities. All four should be nonnegative.
            mixed1 = (2-b)*h1 + b*(u2+d2) - u2 - 2*l - t1
            mixed2 = (2-b)*h2 + b*(u1+d1) - u1 - 2*l - t2
            overlap1 = h2 + l - u1 - 2*d1
            overlap2 = h1 + l - u2 - 2*d2
            lhs = mixed1 + mixed2 + b*(overlap1 + overlap2)
            rhs = 2*(h1+h2) - 2*(5-b)*l
            check(lhs == rhs, ("coefficient", b, i))
    print("Exact root, exponent, range and coefficient checks passed.")


def row_audit():
    # Coordinates are already divided by the prime held fixed. Include
    # 113*139 in row 113 and take 139 only as an auxiliary pivot.
    q, length = 101, 81
    rows = (103, 107, 109, 113)
    primes = tuple(p for p in range(q+1, 2*q+1)
                   if all(p % d for d in range(2, isqrt(p)+1)))
    check(set(rows) < set(primes), "strictly enlarged pivot set")
    center = 113 * 139
    left = center - 40 * 103
    check(length * max(rows) < q*q, "diameter guard")
    for delete in (False, True):
        table = {}
        for e in rows:
            a = (left + e - 1) // e
            table[e] = {(a+i)*e for i in range(length)
                        if not delete or i != 7}
        V = set.union(*table.values())
        check(max(V) - min(V) < q*q, "actual diameter")
        check(center in table[113], "auxiliary witness retained")
        b = Counter(u for row in table.values() for u in row)
        for T in (rows, primes, (139,)):
            residues = {p: Counter(x % p for x in V) for p in T}
            energy = sum(n*n for c in residues.values() for n in c.values())
            check(energy <= len(T)*len(V)+len(V)*(len(V)-1), "second moment")
            recovered = {}
            projections = Counter()
            pairs = extra = 0
            for e in rows:
                for u in sorted(table[e]):
                    for p in T:
                        if p == e or u % p:
                            continue
                        pairs += 1
                        extra += int(p not in rows)
                        count = 0
                        for g in range(1-length, length):
                            t = g * e
                            if not t or not {u+t, u+2*t} <= table[e]:
                                continue
                            count += 1
                            check((p, t) not in recovered, "unique (p,t)")
                            check([d for d in rows if t % d == 0] == [e],
                                  "unique step")
                            check([v for v in V if v % (p*e) == 0] == [u],
                                  "unique common multiple")
                            recovered[p, t] = (u, e)
                            c = t % p
                            check((u+t) % p == c and (u+2*t) % p == 2*c % p,
                                  "residue classes")
                            projections[p, c] += 1
                        check(count >= (length-1)//4 - 2*int(delete), "choices")
            check(pairs >= sum(b[u]*max(0, sum(u % p == 0 for p in T)-1) for u in V),
                  "lower incidence count")
            for (p, c), n in projections.items():
                check(n <= residues[p][c]*residues[p][2*c % p],
                      "two-projection upper bound")
            check(len(recovered) <= energy, "Cauchy upper bound at beta=2")
            check((extra > 0) == (T != rows), "genuine extra pivots")
            print(f"deleted per row={int(delete)}, pivots={len(T)}, "
                  f"point-row-pivot triples={pairs}, extra={extra}, "
                  f"distinct (p,t)={len(recovered)}, energy={energy}")


if __name__ == "__main__":
    exponent_audit()
    row_audit()
