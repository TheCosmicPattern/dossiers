#!/usr/bin/env python3
"""tb11 -- Floor Quotient Q Read Against Idempotent Modular Projection.

Tests whether q(x) = floor(b*x / m) is an idempotent projection, proves that
q(x) = (b*x - (b*x mod m)) / m measures the retained Euclidean kernel in units
of m, and demonstrates that symmetric pair sums Sigma = q(u) + q(v) have ragged
fiber sizes {2, 4, 6} resolved uniquely by antisymmetric Delta = q(v) - q(u).

Architectural invariants:
  - Evaluation Order: Evaluate Euclidean remainder `r = (b * x) mod m` FIRST, subtract `r`
    from `b * x` to isolate the exact multiple in `m Z`, and divide by `m` (`q = (b*x - r)/m`).
    Notice `q` is NOT idempotent (`q(q(3)) = 5 != 4 = q(3)`), whereas `r` IS idempotent.
  - Minimal Interface: Symmetric `Sigma = q(u) + q(v)` alone has fiber collisions `{2, 4, 6}`;
    adjoining antisymmetric `Delta = q(v) - q(u)` (or `wt(u ^ v)` orientation bits) restores `1:1`
    injectivity across all `m(m - 1)` off-diagonal pairs, while odd `m` alternating pair sums
    telescope `sum_{i=0}^{m-1} (-1)^i (q(r+i) + q(r+i+1)) == 2 * q(r)`.
"""
from __future__ import annotations

from collections import Counter
from math import gcd


def hdr(s: str) -> None:
    print("\n" + "=" * 72 + "\n" + s + "\n" + "=" * 72)


m, b = 7, 10

hdr("PART 1   Is q(x) = floor(b*x/m) an idempotent projection?")
q = lambda x: (b * x) // m
img = sorted({q(x) for x in range(m)})
print(f"  q(0..{m-1}) = {[q(x) for x in range(m)]}")
idem = all(q(q(x)) == q(x) for x in range(m))
assert not idem and q(3) == 4 and q(q(3)) == 5
print(f"  idempotent: {idem}")
print(f"  witness: q(3) = {q(3)}, q(q(3)) = {q(q(3))} -> q is NOT idempotent.")

hdr("PART 2   Euclidean Decomposition b*x = m*q(x) + r(x)")
print("   x | b*x | r = b*x mod m | kernel = b*x - r | kernel/m | floor(b*x/m)")
print("  ---+-----+---------------+------------------+----------+-------------")
ok = True
for x in range(m):
    r = (b * x) % m
    kern = b * x - r
    ok &= (kern % m == 0) and (kern // m == q(x))
    print(f"   {x} | {b*x:3d} |       {r}       |       {kern:3d}        |"
          f"    {kern//m}     |      {q(x)}")
assert ok
print(f"\n  (b*x - r)/m == floor(b*x/m) for every x: {ok}")
print("  r(x) is the modular projection; m*q(x) = b*x - r(x) is its complementary kernel.")

hdr("PART 3   Block Quotient Sum Equals Sylvester Semigroup Genus")
tot = sum(q(x) for x in range(m))
genus = (m - 1) * (b - 1) // 2
assert tot == genus == 27
print(f"  sum_{{x=0}}^{{m-1}} q(x) = {tot} == genus (m-1)(b-1)/2 = {genus}")
for mm, bb in [(5, 3), (7, 3), (11, 10), (13, 10), (7, 12), (17, 5), (5, 2), (11, 7), (23, 10)]:
    if gcd(mm, bb) != 1:
        continue
    t = sum((bb * x) // mm for x in range(mm))
    g = (mm - 1) * (bb - 1) // 2
    assert t == g
    print(f"    m={mm:3d} b={bb:3d}   sum q = {t:4d}   (m-1)(b-1)/2 = {g:4d}   {t==g}")

hdr("PART 4   Symmetric Pair Sum Sigma & Antisymmetric Difference Delta")
pairs = [(u, v) for u in range(m) for v in range(m) if u != v]
S = {(u, v): q(u) + q(v) for u, v in pairs}
D = {(u, v): q(v) - q(u) for u, v in pairs}
assert all(S[(u, v)] == S[(v, u)] for u, v in pairs)
assert all(D[(u, v)] == -D[(v, u)] for u, v in pairs)
vals = sorted(set(S.values()))
expected_vals = list(range(1, 14)) + [15]
assert vals == expected_vals
print(f"  ordered distinct pairs : {len(pairs)} (= m(m-1) = 42)")
print(f"  attained Sigma values  : {vals} (14 is omitted off-diagonal since 7+7 requires u=v=5)")

hdr("PART 5   7-Bit ASCII & [7,4,3] Parity Structure of 'Q' and 'q'")
G = [0b1101001, 0b1011010, 0b0111100, 0b1111111]
CODE = {0}
for g in G:
    CODE |= {c ^ g for c in CODE}
CODE = sorted(CODE)
wt = lambda x: bin(x).count("1")
basin = lambda x: min(CODE, key=lambda c: (wt(x ^ c), c))
for ch in "Qq":
    o = ord(ch)
    low = o & 0x7F
    cw = basin(low)
    d = low ^ cw
    print(f"  '{ch}'  ord={o:3d}  0x{o:02X}  low7={low:07b}  codeword={cw:07b}  error={d:07b} (wt {wt(d)})")
assert (ord("Q") ^ ord(".")) == 0x7F
print(f"  7-bit mirror: 'Q' (0x51) ^ '.' (0x2E) == 0x{ord('Q') ^ ord('.'):02X}")

hdr("PART 6   Ragged Sigma Fibers {2, 4, 6} & Exact (Sigma, Delta) Injectivity")
cnt = Counter(S[p] for p in pairs)
dist = Counter(cnt.values())
assert dict(sorted(dist.items())) == {2: 8, 4: 5, 6: 1}
print(f"  Sigma fiber-size distribution: {dict(sorted(dist.items()))} (total = {sum(k*v for k,v in dist.items())} pairs)")
for s in sorted(cnt):
    if cnt[s] >= 4:
        ps = sorted({tuple(sorted(p)) for p in pairs if S[p] == s})
        print(f"    Sigma={s:2d} is shared by unordered pairs {ps}")
inj = len({(S[p], D[p]) for p in pairs}) == len(pairs)
assert inj
print(f"\n  Joint pair map (u, v) |-> (Sigma(u,v), Delta(u,v)) injective on all 42 pairs: {inj}")
fibres = "/".join(str(k) for k in sorted(dist))
print(f"  Structural descriptor: PAIR<{len(vals)}|{fibres}|0|1.2.7.14>")

# Odd-m alternating carry-pair telescoping sum: sum_{i=0}^{m-1} (-1)^i (q((r+i)%m) + q((r+i+1)%m)) == 2*q(r)
for r0 in range(m):
    alt_sum = sum(((-1) ** i) * (q((r0 + i) % m) + q((r0 + i + 1) % m)) for i in range(m))
    assert alt_sum == 2 * q(r0)
print(f"  Odd-m alternating pair sum == 2*q(r) verified across all {m} phases.")
