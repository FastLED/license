"""Finite-domain tests. All decisions come from the native Catala interpreter."""
from collections import Counter
from itertools import product

from run import evaluate

bits = (0, 1)
tri = (-1, 0, 1)
versions = (1, 2)
times = (-1, 0, 1, 2, 3, 2592000, 2592001, 2592002, 2592003)
domains = {
    1: (range(1, 6),),
    6: (bits, bits, bits, tri, bits),
    7: (versions, times[1:], times, times),
    8: (bits, times, times, bits),
    12: (versions, tri, bits, bits, bits),
    23: (bits, tri, bits, bits),
    28: (tri,),
    30: (bits, (-1, 0, 11), (-1, 0, 1, 10, 11, 86400, 86401, 86411, 86412)),
}
for width, queries in [
    (1, (5, 22, 29)),
    (2, (2, 9, 10, 11, 15, 16, 17, 24, 27)),
    (3, (4, 18, 20, 21, 26)),
    (4, (3, 13, 14, 19)),
    (5, (25,)),
]:
    domains.update(dict.fromkeys(queries, (bits,) * width))

# Nonvacuity: every possible verdict must have a witness for each question.
support = [
    {0, 1}, {0, 3, 4}, {0, 3, 4}, {0, 2}, {0, 2}, {0, 2, 7},
    {3, 4}, {4, 8, 9}, {6, 11}, {6, 11}, {10, 11}, {0, 1, 2, 5, 7},
    {3, 4}, {0, 2}, {0, 3, 4}, {0, 5}, {0, 9}, {0, 3, 4}, {0, 3, 4},
    {0, 3, 4}, {0, 3, 4}, {0, 7}, {0, 2, 7}, {0, 2, 7}, {0, 3, 4},
    {0, 2}, {0, 3, 4}, {1, 5}, {0}, {2, 3, 4, 5},
]
keys = [(q, *values) for q, ds in sorted(domains.items()) for values in product(*ds)]
verdict = dict(zip(keys, evaluate([k + (0,) * (8 - len(k)) for k in keys]), strict=True))
for q, expected in enumerate(support, 1):
    counts = Counter(v for k, v in verdict.items() if k[0] == q)
    assert set(counts) == expected, (q, counts)
    print(q, dict(sorted(counts.items())))

for d, p in product(bits, repeat=2):
    assert (verdict[2, d, p] != 0) == (verdict[5, d] == 2)
    assert (verdict[2, d, p] == 4) == (d and not p)
for d, c, m, t in product(bits, repeat=4):
    trigger = verdict[4, d, c, m] == 2
    assert trigger == bool(d * c * m)
    assert (verdict[3, d, c, m, t] != 0) == trigger
    assert (verdict[3, d, c, m, t] == 4) == (trigger and not t)
    for school in bits:
        outcomes = {verdict[6, d, c, m, edu, school] for edu in bits}
        assert (verdict[6, d, c, m, -1, school] == 7) == (len(outcomes) > 1)
        assert verdict[6, d, c, m, 0, school] == verdict[4, d, c, m]
        assert verdict[6, d, c, m, 1, school] == 2 * trigger * school

for t, x, y in product(times[1:], times, times):
    assert verdict[7, 1, t, x, y] == verdict[7, 2, t, y, x]
    assert (verdict[7, 1, t, x, y] == 3) == (0 <= x <= t)
for n, c, written in product(times, times, bits):
    assert verdict[8, 1, n, c, written] == 9 - written
    assert verdict[8, 0, n, c, written] == (
        4 if n < 0 else 8 if 0 <= c - n <= 2592000 else 9
    )

for q, bad in [(9, 6), (10, 6), (11, 10)]:
    assert verdict[q, 1, 1] == bad
    assert verdict[q, 0, 0] == verdict[q, 0, 1] == verdict[q, 1, 0] == 11
for auth, secret, security, trigger in product(tri, bits, bits, bits):
    assert verdict[12, 2, auth, secret, security, trigger] == 2 * trigger
    assert verdict[12, 1, auth, secret, security, trigger] == (
        5 if secret or security else {-1: 7, 0: 5, 1: 1}[auth]
    )
for m, material, paid in product(bits, tri, bits):
    assert verdict[23, m, material, paid, 1] == verdict[23, m, material, paid, 0]
assert verdict[23, 1, 1, 1, 1] == 2
assert verdict[25, 1, 1, 1, 1, 1] == 3
assert verdict[25, 1, 1, 1, 1, 0] == 4
assert verdict[26, 1, 1, 1] == 0
for lift, sent in product(*domains[30][1:]):
    assert verdict[30, 0, lift, sent] == (3 if sent == 0 else 4)
    status = verdict[30, 1, lift, sent]
    assert (status == 2) == (lift == sent == -1)
    assert (status == 3) == (lift >= 0 and 0 <= sent - lift <= 86400)
    assert (status == 5) == (sent >= 0 and (lift < 0 or sent < lift))
print("PASS", len(keys), "rows")
