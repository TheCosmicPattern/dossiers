#!/usr/bin/env python3
"""tb10 -- Idempotent Quotient-Section Projections, Divisor Refinement & Structural Naming.

Runs standalone with zero external imports. Verifies idempotent projection laws across
integer modular arithmetic, the 7-bit [7,4,3] Hamming parity code, and divisor lattices.
"""
from math import gcd

def hdr(s): print("\n" + "=" * 72 + "\n" + s + "\n" + "=" * 72)

# ------------------------------------------------------------------ PART 1
# A sectioned projection is (X, q, s, iota):
#   q     forward idempotent projection onto its attained image
#   s     right-inverse section on the attained image (q(s(y)) == y)
#   iota  involution on the attained image
# The retained kernel residual is r(x; s) = x - s(q(x)).
def audit(name, X, q, s, iota, show=0):
    img = sorted(set(q(x) for x in X))
    fix = sorted(x for x in X if q(x) == x)
    c1_idem   = all(q(q(x)) == q(x) for x in X)
    c1_imgfix = (img == fix)
    c2_sect   = all(q(s(y)) == y for y in img)          # local equality reading
    c3_inv    = all(iota(iota(y)) == y for y in img)
    c3_closed = all(iota(y) in img for y in img)
    ifix      = [y for y in img if iota(y) == y]
    ok = all([c1_idem, c1_imgfix, c2_sect, c3_inv, c3_closed])
    print(f"  {name:36s} |img|={len(img):5d}  idem={c1_idem}  img=fix={c1_imgfix}")
    print(f"  {'':36s} section={c2_sect}  involution={c3_inv}  closed={c3_closed}"
          f"  iota-fixed={len(ifix)}")
    if show: print("       image =", img[:show])
    return dict(img=img, ifix=ifix, ok=ok)

hdr("PART 1   one law, three unlike carriers")

Xint = list(range(-60, 200))
r_mod = audit("integers, bound 7", Xint,
              lambda x: x % 7, lambda y: y, lambda y: (7 - y) % 7)

# --- the ASCII low-7 instance, via the [7,4] binary parity kernel -----------
G = [0b1101001, 0b1011010, 0b0111100, 0b1111111]
def span(gens):
    cw = {0}
    for g in gens:
        cw |= {c ^ g for c in cw}
    return sorted(cw)
CODE = span(G)
def wt(x): return bin(x).count("1")
BASIN = {x: min(CODE, key=lambda c: (wt(x ^ c), c)) for x in range(128)}

r_asc = audit("ASCII low 7 bits, parity-kernel bound", list(range(128)),
              lambda x: BASIN[x], lambda y: y, lambda y: y ^ 0x7F)
covers = {}
for x in range(128):
    covers.setdefault(BASIN[x], []).append(x)
sizes = sorted({len(v) for v in covers.values()})
print(f"       |kernel| = {len(CODE)}   all-ones in kernel: {0x7F in CODE}")
print(f"       fibre sizes = {sizes};  {len(CODE)} x {sizes[0]} = "
      f"{len(CODE)*sizes[0]}  -> the 128 are exactly covered")
ack = sum(1 for x in range(128) if BASIN[x] == x)
printable = [x for x in range(128) if 33 <= x <= 126]
ack_pr = sum(1 for x in printable if BASIN[x] == x)
print(f"       syndrome = 0 on {ack}/128 of all 7-bit words, {ack_pr}/{len(printable)} "
      f"of printable ASCII = {100*ack_pr/len(printable):.1f}%")

# --- the law applied to the COLLECTION of bounds ---------------------------
N = 5040
Xd = list(range(1, 4 * N))
r_div = audit(f"the bounds themselves, refinement {N}", Xd,
              lambda d: gcd(d, N), lambda y: y, lambda y: N // y)

hdr("PART 2   the unbounded tessellation, and where it closes")
print("  level 0   x -> x mod m            idempotent:",
      all((x % 7) % 7 == x % 7 for x in Xint))
print("  level 1   m -> gcd(m, N)          idempotent:",
      all(gcd(gcd(d, N), N) == gcd(d, N) for d in Xd))
lvl1_img = sorted({gcd(d, N) for d in Xd})
lvl1_fix = sorted({d for d in Xd if gcd(d, N) == d})
print("  level 2   level-1 image = its own fixed set:", lvl1_img == lvl1_fix)
print("  level 3   applying the law to level 2 returns level 2 unchanged:",
      sorted({gcd(d, N) for d in lvl1_img}) == lvl1_img)
print()
print("  The tower is unbounded and adds nothing after level 1.")
print("  The law is an instance of itself; that is its closure, not a limit.")

hdr("PART 3   composition: nesting holds exactly along refinement")
rows = []
for m1 in (70, 21, 49, 128, 5040):
    for m2 in (2, 3, 5, 7, 8, 10, 14, 16, 64):
        holds = all((x % m1) % m2 == x % m2 for x in range(0, 4 * m1))
        rows.append((m1, m2, holds, m1 % m2 == 0))
bad = [r for r in rows if r[2] != r[3]]
print(f"  {len(rows)} ordered pairs tested.  'nesting holds' equals "
      f"'m2 refines m1' with {len(bad)} exceptions.")
print("  transverse pair (7,10), gcd =", gcd(7, 10),
      "-> nesting holds:", all((x % 7) % 10 == x % 10 for x in range(200)))
print("  Two bounds that do not refine one another do not nest.  Their joint")
print("  is a product of 70 cells, not a tower.  Nothing extra is posited.")

hdr("PART 4   ASCII already ships a four-level scope index")
for nm, h in (("FS", 0x1C), ("GS", 0x1D), ("RS", 0x1E), ("US", 0x1F)):
    print(f"  {nm}  0x{h:02X}  {h:07b}   prefix={h>>2:05b}  level={h & 3:02b}")
print("  One fixed 5-bit prefix and a 2-bit level index, in the standard,")
print("  at the coordinates the standard already reserves for nesting.")

hdr("PART 5   systematic names, generated from tangible counts only")

def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]

# Evaluation Order (Sylvester/Frobenius Floor-Sum Genus g_NOT):
#   Evaluate g = gcd(m, b) and subtract the interior zero-remainder seam count (g - 1)
#   from the lattice rectangle (m - 1) * (b - 1) BEFORE halving by 2:
#       g_NOT(m, b) = ((m - 1) * (b - 1) - (gcd(m, b) - 1)) // 2.
#   Swapping evaluation order -- dividing (m - 1) * (b - 1) by 2 before removing (g - 1) --
#   breaks integrality whenever m and b are both even (where (m - 1)*(b - 1) is odd while
#   gcd(m, b) - 1 is also odd) and conflates strict interior gap steps sum_{x=1}^{m-1}(ceil(bx/m)-1)
#   with the floor-quotient sum sum_{x=1}^{m-1} floor(bx/m) = g_NOT(m, b) + (gcd(m, b) - 1).
# Minimal Interface:
#   Two positive integers (m, b) alone (zero lookup tables) pin g = gcd(m, b), g_NOT(m, b),
#   the floor-quotient sum g_NOT + g - 1, and (when g == 1) Frobenius conductor F = m*b - m - b.
def sylvester_frobenius_genus(m, b):
    """Exact strict gap-fill / Sylvester-Frobenius floor-sum genus for (m, b)."""
    if m < 1 or b < 1:
        raise ValueError("m and b must be >= 1")
    g = gcd(m, b)
    num = (m - 1) * (b - 1) - (g - 1)
    assert num % 2 == 0
    return num // 2

def systematic_name(carrier, bound, img, fibre, ifix, g_not=None):
    """Tangible structural fields, in fixed order, each independently computable:
       4-field (backward-compatible default when g_not is None):
         attained count | fibre size | involution fixed points | refinement chain
       5-field (when g_not is supplied):
         attained count | fibre size | involution fixed points | refinement chain | g_NOT
       No field is a chosen word; the name is read back as the structure."""
    chain = ".".join(str(d) for d in divisors(bound))
    if g_not is None:
        return f"{carrier}<{len(img)}|{fibre}|{ifix}|{chain}>"
    return f"{carrier}<{len(img)}|{fibre}|{ifix}|{chain}|{g_not}>"

def autoname_5field(m, b=10, carrier="INT"):
    """Compute both the 4-field bound-form signature and its 5-field Sylvester/Frobenius
    genus extension on q(x) = (b * x) // m over x in 0..m-1.

    Evaluation Order:
      Evaluate the forward quotient map q(x) = (b * x) // m across all x in 0..m-1 FIRST
      to obtain attained image q_img, maximum fiber multiplicity fibre_max, fixed-point
      count ifix_cnt = #{x : q(x) == x}, and divisor count |D(m)|, BEFORE adjoining the
      5th invariant g_NOT = ((m - 1)*(b - 1) - (gcd(m, b) - 1)) // 2 to split Intra-Decade
      isomorphic quotient profiles (such as primes {11, 13, 17, 19} at b = 10).
    Minimal Interface:
      Adjoining the single scalar g_NOT to the 4-tuple (attained, fibre_max, ifix_cnt, |D(m)|)
      reduces collision groups across m in 2..128 at b = 10 from 30 to 0.
    """
    q_vals = [(b * x) // m for x in range(m)]
    q_img = sorted(set(q_vals))
    attained = len(q_img)
    fibre_max = max(q_vals.count(qv) for qv in q_img)
    ifix_set = [x for x in range(m) if q_vals[x] == x]
    divs = divisors(m)
    div_cnt = len(divs)
    g = gcd(m, b)
    g_not = sylvester_frobenius_genus(m, b)
    frobenius = (m * b - m - b) if (g == 1 and m > 1 and b > 1) else None
    tuple_4 = (attained, fibre_max, len(ifix_set), div_cnt)
    tuple_5 = (attained, fibre_max, len(ifix_set), div_cnt, g_not)
    return {
        "m": m,
        "b": b,
        "gcd": g,
        "attained": attained,
        "fibre_max": fibre_max,
        "ifix_count": len(ifix_set),
        "ifix_set": ifix_set,
        "divisor_count": div_cnt,
        "divisors": divs,
        "g_not": g_not,
        "frobenius": frobenius,
        "tuple_4field": tuple_4,
        "tuple_5field": tuple_5,
        "name_4field": f"{carrier}<{attained}|{fibre_max}|{len(ifix_set)}|{div_cnt}>",
        "name_5field": f"{carrier}<{attained}|{fibre_max}|{len(ifix_set)}|{div_cnt}|{g_not}>",
        "chain_5field": systematic_name(carrier, m, q_img, fibre_max, len(ifix_set), g_not=g_not),
    }

n_mod = systematic_name("INT", 7,  r_mod['img'], "inf", len(r_mod['ifix']))
n_asc = systematic_name("OCT", 16, r_asc['img'], sizes[0], len(r_asc['ifix']))
n_div = systematic_name("REF", 60, r_div['img'], "inf", len(r_div['ifix']))
for n in (n_mod, n_asc, n_div): print("  ", n)
print("  distinct:", len({n_mod, n_asc, n_div}) == 3)

print()
print("  The same four fields for the record's two bounds, side by side:")
for b in (7, 10):
    img = sorted(set(x % b for x in range(200)))
    ifix = [y for y in img if (b - y) % b == y]
    print("   ", systematic_name("INT", b, img, "inf", len(ifix)))
print("  Their refinement chains share only 1: transverse, so they multiply.")
print("    joint attained count =", len({(x % 7, x % 10) for x in range(1000)}))

hdr("PART 6   transform names, derived from what the fields do")

def fields(carrier, bound, img, fibre, ifix, g_not=None):
    out = dict(carrier=carrier, bound=bound, n=len(img), fibre=fibre,
               ifix=ifix, chain=set(divisors(bound)))
    if g_not is not None:
        out["g_not"] = g_not
    return out

def name_transform(a, b):
    """The class is read off the field deltas.  Nothing is chosen."""
    if a['carrier'] != b['carrier']:
        return "TRANSPORT", "carrier changes; needs a declared chart"
    if a['bound'] == b['bound'] and a['n'] == b['n']:
        return "REORIENT", ("same bound, same attained count: a different "
                            "section, so only the returned representative moves")
    if b['chain'] > a['chain']:
        return "REFINE", "the finer chain contains the coarser: nesting is legal"
    if a['chain'] > b['chain']:
        return "COARSEN", "the coarser chain is contained: nesting is legal"
    if a['chain'] & b['chain'] == {1}:
        return "TRANSVERSE", (f"chains meet only at 1: the joint is a product of "
                              f"{a['n'] * b['n']} cells, not a tower")
    return "OBLIQUE", "chains overlap without containment"

F7   = fields("INT", 7,  sorted({x % 7 for x in range(200)}), "inf", 1)
F10  = fields("INT", 10, sorted({x % 10 for x in range(200)}), "inf", 2)
F14  = fields("INT", 14, sorted({x % 14 for x in range(200)}), "inf", 2)
F7b3 = fields("INT", 7,  sorted({x % 7 for x in range(200)}), "inf", 1)
FOCT = fields("OCT", 16, r_asc['img'], 8, 0)

pairs = [("bound 7 -> bound 10   (the record's two bounds)", F7,  F10),
         ("bound 7 -> bound 14   (14 = 2*7)",                F7,  F14),
         ("bound 14 -> bound 7",                             F14, F7),
         ("base 10 -> base 3     (same bound, values move)", F7,  F7b3),
         ("integers -> ASCII octets",                        F7,  FOCT)]
for label, a, b in pairs:
    cls, why = name_transform(a, b)
    print(f"  {label:44s} {cls:11s} {why}")

print()
print("  The base change b -> b + m*h lands on REORIENT with no special case.")
print("  That is the whole content of the Example's two tables: the substance")
print("  is unchanged and only the returned representative moves.")

hdr("PART 7   parity-kernel exact cover vs multi-codeword chart capacity")
print(f"  Computed here against the [7,4] parity kernel: {ack}/128 = "
      f"{100*ack/128:.1f}% over all bytes.")
print("  A length-7 binary parity kernel has exactly 16 codewords, so any single")
print("  [7,4,3] chart has exact codeword density 16/128 = 12.5% of bytes, with")
print("  the remaining 112/128 = 87.5% resolved at syndrome distance 1.")

hdr("PART 8   5-field Sylvester/Frobenius genus g_NOT & (57, 10) quadrature witness")

def verify_5field_collision_resolution_and_quadrature(b_probe=10, m_min=2, m_max=128):
    """Verify 30 -> 0 collision groups across m in 2..128 at b = 10 when adjoining
    g_NOT = ((m - 1)*(b - 1) - (gcd(m, b) - 1)) // 2, plus the (m = 57, b = 10)
    spine-by-Midy quadrature witness (57 = 3 * 19, F = 503, 252 gaps).
    """
    by_4 = {}
    by_5 = {}
    for m in range(m_min, m_max + 1):
        rec = autoname_5field(m, b_probe)
        by_4.setdefault(rec["tuple_4field"], []).append(m)
        by_5.setdefault(rec["tuple_5field"], []).append(m)
        # Verify floor-sum vs strict gap-fill seam difference equals gcd(m, b) - 1:
        floor_sum = sum((b_probe * x) // m for x in range(1, m))
        strict_gap_sum = sum(((b_probe * x + m - 1) // m) - 1 for x in range(1, m))
        assert strict_gap_sum == rec["g_not"]
        assert floor_sum - strict_gap_sum == rec["gcd"] - 1

    coll_4 = sorted((ms for ms in by_4.values() if len(ms) > 1), key=lambda ms: ms[0])
    coll_5 = [ms for ms in by_5.values() if len(ms) > 1]
    assert len(coll_4) == 30, f"Expected 30 4-field collision groups, got {len(coll_4)}"
    assert len(coll_5) == 0, f"Expected 0 5-field collision groups, got {len(coll_5)}"
    assert [11, 13, 17, 19] in coll_4 and [12, 18, 20] in coll_4 and [23, 29] in coll_4

    # (m = 57, b = 10) spine-x-Midy quadrature witness (57 = 3 * 19):
    # Evaluation Order: factor 57 = 3 * 19 into its coprime CRT components BEFORE
    # reading decimal reptend symmetry: mod 3 holds a period-1 fixed spine (10^s == 1 mod 3)
    # while mod 19 executes a full 18-step Midy half-turn cycle (10^9 == -1 mod 19).
    # Minimal Interface: 2 coprime factors (3, 19) at base 10 pin F = 503 and g_NOT = 252.
    w57 = autoname_5field(57, 10)
    assert w57["gcd"] == 1
    assert w57["frobenius"] == 503
    assert w57["g_not"] == 252
    assert 2 * w57["g_not"] - 1 == w57["frobenius"]
    assert w57["tuple_4field"] == (10, 6, 1, 4)
    assert w57["tuple_5field"] == (10, 6, 1, 4, 252)

    q57 = [(10 * x) // 57 for x in range(57)]
    assert sum(q57) == 252
    fib57 = {d: q57.count(d) for d in range(10)}
    assert fib57 == {0: 6, 1: 6, 2: 6, 3: 5, 4: 6, 5: 6, 6: 5, 7: 6, 8: 6, 9: 5}

    orbit57 = []
    cur = 1
    while cur not in orbit57:
        orbit57.append(cur)
        cur = (cur * 10) % 57
    assert len(orbit57) == 18
    digits57 = [(10 * r) // 57 for r in orbit57]
    assert all((10 * orbit57[s] - orbit57[(s + 1) % 18]) == 57 * digits57[s] for s in range(18))
    assert all((r % 3) == 1 for r in orbit57)
    assert all(((orbit57[s] % 19) + (orbit57[(s + 9) % 18] % 19)) == 19 for s in range(9))
    return dict(coll_4=coll_4, coll_5=coll_5, w57=w57, period57=len(orbit57), fib57=fib57)

v8 = verify_5field_collision_resolution_and_quadrature()
print(f"  m in 2..128 at b = 10: 4-field collision groups = {len(v8['coll_4'])} -> "
      f"5-field collision groups = {len(v8['coll_5'])}")
print("  sample 4-field decade collisions resolved by g_NOT:", v8["coll_4"][:4])
print("  (m=57, b=10) quadrature witness 57 = 3 * 19:",
      v8["w57"]["name_4field"], "->", v8["w57"]["name_5field"])
print(f"    Frobenius conductor F = {v8['w57']['frobenius']}, "
      f"Sylvester/Frobenius genus g_NOT = {v8['w57']['g_not']} gaps, "
      f"orbit period = {v8['period57']}")
print("    mod-3 fixed spine r == 1 (mod 3) paired with mod-19 Midy half-turn r(s)+r(s+9) == 19.")
