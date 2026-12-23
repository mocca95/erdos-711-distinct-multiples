"""Exhaustive finite checks for the prime-power projection construction.

Run with Python 3.10+ and no dependencies. The enumeration counts equally
likely choices, retaining duplicate tables. It does not sample, and it does
not use the density recurrences to generate tables or calculate image sizes.
"""

from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd, prod


def predicted(q, a):
    """Return the two proposed mean image densities, full and units."""
    c = Fraction(q - 1, q)
    z = Fraction(1)
    for _ in range(a - 1):
        z -= c * z * z / 2
    return z - c * z * z / 2, c * z - Fraction((q - 1) * (q - 2), 2 * q * q) * z * z


@cache
def tables(q, a):
    """Tabulate all maps on Z/(q**a), with a fresh slope at each node."""
    if a == 0:
        return ((0,),)
    r = q ** (a - 1)
    # Each child independently chooses both a map and a high-digit shift.
    choices = tuple(product(tables(q, a - 1), range(r)))
    maps = []
    for t in range(q):
        for children in product(choices, repeat=q):
            f = [0] * (q * r)
            for x, (child, h) in enumerate(children):
                for y, value in enumerate(child):
                    f[x + q * y] = (x * x + t * x + q * (value + h)) % (q * r)
            maps.append(tuple(f))
    return tuple(maps)


def check_means(modulus, maps, expected):
    """Check all slopes separately, removing nonunits only at the root."""
    units = [d for d in range(modulus) if gcd(d, modulus) == 1]
    denominator = modulus * len(maps)
    for j in range(modulus):
        full = restricted = 0
        for f in maps:
            values = [(v + j * d) % modulus for d, v in enumerate(f)]
            full += len(set(values))
            restricted += len({values[d] for d in units})
        observed = Fraction(full, denominator), Fraction(restricted, denominator)
        if observed != expected:
            raise AssertionError((modulus, j, observed, expected))
    print(f"{modulus:4} {len(maps):8} {str(observed[0]):>14} {str(observed[1]):>14}")


def check_crt(factors):
    """Enumerate global maps by CRT, then measure their images directly."""
    sizes = [q**a for q, a in factors]
    modulus = prod(sizes)
    weights = [(modulus // m) * pow(modulus // m, -1, m) for m in sizes]
    maps = []
    for components in product(*(tables(q, a) for q, a in factors)):
        f = tuple(
            sum(w * part[d % m] for w, part, m in zip(weights, components, sizes))
            % modulus
            for d in range(modulus)
        )
        for m, part in zip(sizes, components):
            if any(v % m != part[d % m] for d, v in enumerate(f)):
                raise AssertionError("CRT reduction failed")
        maps.append(f)
    expected = tuple(map(prod, zip(*(predicted(q, a) for q, a in factors))))
    check_means(modulus, maps, expected)


def main():
    print("   Q     maps           full          units")
    for q, a in ((2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (5, 1), (7, 1)):
        check_means(q**a, tables(q, a), predicted(q, a))
    for factors in (
        ((2, 2), (3, 1)),
        ((2, 1), (3, 2)),
        ((2, 2), (5, 1)),
        ((2, 1), (3, 1), (5, 1)),
        ((2, 2), (3, 2)),
    ):
        check_crt(factors)
    print("Every slope passed for the full domain and the unit group.")


if __name__ == "__main__":
    main()
