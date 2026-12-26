"""Exhaustive check of FC-S7 for two atoms p, q, and the examples of FC-S8 (see ../REPORT.md).

A set of sentences is represented by its set of models. T, M, K are the models of the background theory, of theory
and document together, and of the required consequences; M is a non-empty subset of T and of K. A and B are two
different options, non-empty subsets of M. A neutral single-valued selection exists unless some permutation of the
valuations keeps T, M and K and swaps A and B. FC-S7 says: such a swap exists if and only if |A| = |B|.
"""
import itertools

V = range(4)  # valuations: bit 0 is p, bit 1 is q
PERMS = list(itertools.permutations(V))
SETS = [frozenset(c) for r in range(5) for c in itertools.combinations(V, r)]


def image(s, a):
    return frozenset(s[x] for x in a)


def swappable(t, m, k, a, b):
    return any(
        image(s, t) == t and image(s, m) == m and image(s, k) == k and image(s, a) == b and image(s, b) == a
        for s in PERMS
    )


cases = violations = 0
for t, m, k in itertools.product(SETS, repeat=3):
    if not m or not m <= t or not m <= k:
        continue
    for a, b in itertools.product(SETS, repeat=2):
        if a != b and a and b and a <= m and b <= m:
            cases += 1
            violations += swappable(t, m, k, a, b) != (len(a) == len(b))
print("FC-S7 ordered pairs of options:", cases, "violations:", violations)

FULL = frozenset(V)
P = frozenset(v for v in V if v & 1)
Q = frozenset(v for v in V if v & 2)


def show(name, a, b):
    print(f"{name}: {len(a)} against {len(b)} models, neutral selection possible: {len(a) != len(b)}")


show("p / not p", P, FULL - P)
show("p and q / not (p and q)", P & Q, FULL - (P & Q))
m = FULL - (P & Q)  # background: not (p and q); read p as 'released', q as 'recalled'
show("p / not p after the conservative addition of q with not (p and q)", m & P, m - P)
