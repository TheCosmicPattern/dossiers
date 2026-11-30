#!/usr/bin/env python3
"""tb12 -- multiple exact representations of the floor-quotient staircase Q on <7, 10>.

Every representation is computed directly from the numerical semigroup S = <7, 10>
(Frobenius number F = 53, genus g = 27) and verified for exact agreement across
gap-count, signed-difference, 70-cell CRT torus, pair-sum multiplicity, and
cyclic 142857 place-value views.

Architectural invariants:
  - Evaluation Order: Enumerate numerical semigroup `S = <m, b>` up to Frobenius ceiling
    `F = m*b - m - b` BEFORE counting residue-class gaps (`gapcount(b*x) == floor(b*x/m)`).
  - Minimal Interface: Coprime pair `(m, b)` (`2` integers) determines all `genus = (m-1)(b-1)/2`
    gaps (e.g., `(7, 10) -> F=53, 27 gaps`; composite `(57=3*19, 10) -> F=503, 252 gaps`).
"""
from collections import Counter


def hdr(s: str) -> None:
    print("\n" + "=" * 72 + "\n" + s + "\n" + "=" * 72)


m, b = 7, 10
p = 6  # ord_7(10)

# ---------------------------------------------------------------- source
F = m * b - m - b  # Frobenius number = 53
S = {i * m + j * b for i in range(b) for j in range(m)}
gaps = sorted(n for n in range(1, F + 1) if n not in S)
genus = (m - 1) * (b - 1) // 2

hdr("PART 0   Semigroup Source <7, 10>")
print(f"  S = <{m},{b}>   Frobenius F = {F}   genus = {genus}   |gaps| = {len(gaps)}")
print(f"  gaps = {gaps}")
sym_ok = all((n in S) != ((F - n) in S) for n in range(0, F + 1))
print(f"  Frobenius symmetry (n in S <=> F-n not in S): {sym_ok}")
assert sym_ok and len(gaps) == genus == 27


def gapcount(r: int) -> int:
    return sum(1 for g in gaps if g % m == r % m)


def q(x: int) -> int:
    return (b * x) // m


print(f"  q(x)=floor(bx/m)      : {[q(x) for x in range(m)]}")
print(f"  gaps in class b*x mod m: {[gapcount(b * x) for x in range(m)]}")
assert all(q(x) == gapcount(b * x) for x in range(m))


def T_pair(n: int, k: int) -> int:
    return (
        18 * (k // 7)
        + (10 * ((k * 10 ** (n - k)) % 7)) // 7
        + (10 * (((k + 1) * 10 ** (n - k)) % 7)) // 7
    )


def flatten(T_fn, N: int):
    out = []
    n = 0
    while len(out) < N:
        for k in range(n + 1):
            out.append(T_fn(n, k))
        n += 1
    return out[:N]


ref_terms = flatten(T_pair, 105)

# ================================================================ R1: Shifted Gap-Count Identity
hdr("R1   Gap-Count Identity (Successor Orbit Shift)")


def T_gap_shifted(n: int, k: int) -> int:
    e = n - k + 1
    return 18 * (k // 7) + gapcount(k * 10 ** e) + gapcount((k + 1) * 10 ** e)


ok_gap = flatten(T_gap_shifted, len(ref_terms)) == ref_terms
print(f"  q(x) = floor(b*x/m) counts gaps of <7, 10> in residue class b*x (mod m).")
print(f"  Shifted gap-count matches all {len(ref_terms)} triangular terms: {ok_gap}")
assert ok_gap

# ================================================================ R2: Oriented Difference Triangle
hdr("R2   Oriented Difference Triangle Delta(n, k) = q(v) - q(u)")


def D_tri(n: int, k: int) -> int:
    e = n - k
    u = (k * 10 ** e) % m
    v = ((k + 1) * 10 ** e) % m
    return q(v) - q(u)


rows = [[D_tri(n, k) for k in range(n + 1)] for n in range(8)]
for r in rows:
    print("   ", ", ".join(f"{x:3d}" for x in r))
christoffel = [q(x + 1) - q(x) for x in range(m)]
print(f"  Consecutive step differences q(x+1) - q(x) = {christoffel} (sum = {sum(christoffel)} == {b})")
assert sum(christoffel) == b

# ================================================================ R3: 70-Cell CRT Torus
hdr("R3   70-Cell Chinese Remainder Torus (Z/7Z x Z/10Z)")
grid = [[0] * b for _ in range(m)]
for g in gaps:
    grid[g % m][g % b] = 1
print("      " + " ".join(str(j) for j in range(b)) + "   <- n mod 10")
for i in range(m):
    print(f"  {i}   " + " ".join(str(c) for c in grid[i]) + f"   row sum {sum(grid[i])}")
assert sum(map(sum, grid)) == genus == 27

# ================================================================ R4: Pair-Sum Fiber Histogram (Missing 14)
hdr("R4   Off-Diagonal Pair-Sum Multiplicity & Missing 14")
pairs = [(u, v) for u in range(m) for v in range(m) if u != v]
hist = Counter(q(u) + q(v) for u, v in pairs)
seq15 = [hist.get(s, 0) for s in range(16)]
zeros_at = [i for i, v in enumerate(seq15) if v == 0]
print(f"  counts for s = 0..15: {seq15} (sum = {sum(seq15)} == 42)")
print(f"  unattained off-diagonal sums: {zeros_at} (14 = 7 + 7 requires diagonal u == v == 5)")
assert sum(seq15) == 42 and zeros_at == [0, 14]

# ================================================================ R5: Diagonal Zero-Sum & 142857 Place-Value
hdr("R5   Zero Diagonal Telescoping & 142857 Cyclic Multiples")


def Ud(r: int, s: int) -> int:
    return D_tri(r + s, r)


def Us(r: int, s: int) -> int:
    return T_pair(r + s, r)


diag_sums = [sum(Ud(r, s) for r in range(m)) for s in range(p)]
print(f"  diagonal sums sum_r Ud(r, s) for s=0..5: {diag_sums}")
assert diag_sums == [0] * p


def placeval(row) -> int:
    return sum(v * 10 ** (p - 1 - i) for i, v in enumerate(row))


for r in range(m):
    row_s = [Us(r, s) for s in range(p)]
    v = placeval(row_s) % 999999 or 999999
    assert v % 142857 == 0
    print(f"  r={r}: {row_s}  ->  {v:6d} = {v // 142857} * 142857")

# Composite (m=57 = 3*19, b=10) Spine-x-Midy Quadrature check (F=503, 252 gaps, period 18):
m57, b10 = 57, 10
f57 = m57 * b10 - m57 - b10
g57 = (m57 - 1) * (b10 - 1) // 2
assert f57 == 503 and g57 == 252
rem57 = [pow(b10, s, m57) for s in range(18)]
assert all(r_v % 3 == 1 for r_v in rem57) and all((rem57[s] + rem57[s + 9]) % 19 == 0 for s in range(9))
print(f"\n  Composite (57=3*19, 10): F={f57}, genus={g57}, mod-3 spine=1 & mod-19 half-turn Midy verified.")
