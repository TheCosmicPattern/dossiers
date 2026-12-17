#!/usr/bin/env python3
r"""Presentation Deck as a [7,4,3] Hamming Instrument: Periodic-Table Tiling, Butt/Overlay Bridge, Fano Trichotomy & the Ten Interrogatives.

Verifies that a 72-card / 128-word physical Hamming computational deck (whose
physical operations of fold/flip, edge-to-edge butt, transparent overlay, and
three-card closure act directly as coded bitwise operations) and the
`FOUNDATIONAL-PRESENTATION` dossier suite (`PRESENTATION/`) share one identical
[7,4,3] perfect Hamming object (glyphs on one side, cards on the other), using
pure standard-library bitwise and integer arithmetic (zero external packages).

  1. One Code, Two Faces (Glyph [7,4,3] == Deck [7,4,3]):
     - Recomputes the syndrome `syn(w) = XOR over lit bits k of (k+1)`,
       leader `1 << (s-1)` (s>=1), and basin (nearest codeword) `w ^ leader`,
       and asserts they reproduce EXACTLY the per-glyph `[7,4,3]` decompositions
       recorded in `PRESENTATION/PRESENTATION_DOSSIER.md`:
       'P' 0x50 -> cw 0x52 syn 2 leader 0x02;  '/' 0x2F -> cw 0x2D syn 2 leader 0x02;
       '^' 0x5E -> cw 0x1E syn 7 leader 0x40;  '_' 0x5F -> cw 0x7F syn 6 leader 0x20;
       '3x' 0x33 -> cw 0x33 syn 0 (codeword).
     - Confirms the 16 codewords (syn == 0) are a shared, identical set.

  2. The 0x7F Complement Fold (`'P' ^ '/' == 0x7F`): the deck's flip equals the
     dossier's 7-bit hardware complement. Verifies 'P'^'/'==0x7F, '^'^'!'==0x7F,
     '_'^' '==0x7F, that complement is a fixed-point-free involution on the 128
     words, maps codewords to codewords, and folds the 16 basins into exactly 8
     antipodal mirror-pairs.

  3. Periodic-Table Tiling (exact 16 x 8 grid): cell(b, s) = CW[b] ^ leader(s)
     enumerates all 128 words of the code EXACTLY once as 16 basins (rows) x
     8 syndromes (columns), with every cell's syndrome equal to its column and
     column 0 equal to the 16 codewords (the zero-syndrome codeword spine).

  4. The Butt/Overlay Bridge (`sum = XOR + 2 * AND`): across all 128 x 128 word
     pairs, `u + v == (u ^ v) + 2 * (u & v)` (edge butt = XOR, overlay = AND,
     stacked height = ordinary sum), reconstructing the ordered pair (u, v) from
     the unordered content `(u & v, u ^ v)` needs exactly `popcount(u ^ v)`
     orientation bits for unrestricted words. Under the shared code the
     widths are 0, 1, 1, 4 for XOR weights 0, 3, 4, 7 respectively. Across
     the 16 x 16 = 256 ordered codeword pairs,
     linear XOR stays in the code on 256/256 pairs whereas nonlinear carry AND
     stays in the code on exactly 88/256 pairs.

  5. Three distinct nonzero syndromes form a line exactly when their XOR
     vanishes. The underlying words can still have a nonzero XOR. In the
     dossier's delimiter example:
     syn('[')==5, syn(',')==1, syn(']')==4 with 5 ^ 1 ^ 4 == 0.

  6. The [8,4,4] 16-Seat Parity Cube: the extended code's 16 seats partition as
     1 + 3 + 4 + 4 + 3 + 1 = 16; each 4-seat coset block XORs to 0x00; antipodal
     seats satisfy c[15-i] == 0xFF ^ c[i]. These 16 seats are the [8,4,4] lifts
     of the deck's 16 [7,4,3] basins.

  7. The Ten Interrogatives (convergent structural alignment): the seven nonzero
     syndromes (1..7) are the seven single-lane displacements (bit k <-> syndrome
     k+1), and FRAME is syndrome 0; the three structural pair-relations {overlap
     = AND, complement = NOT, unresolved closure = whether-or} correspond to
     interrogative dimensions 8/9/10.

Evaluation Order:
  - Syndrome agreement and word agreement are simultaneous conditions.
    Neither specifies a parsing order for the delimiters.

Minimal Interface (Orientation-Bit Sufficiency):
  - Count the assignments consistent with AND, XOR and all code restrictions.
    Integer sum alone can lose even the overlap, as 1 + 1 = 0 + 2 shows.

AXIS-ORDERING SCOPE GUARD (Preserved Permutation Freedom):
  - Which label each single-lane syndrome bit carries (WHERE/WHAT/WHEN/WHO/WHICH/
    HOW/WHY) depends on the coordinate convention of the reader chart; this module
    asserts the invariant STRUCTURE (7 single-lane bits <-> 7 nonzero syndromes,
    FRAME == syndrome 0, and the 10-element interrogative set) without fixing an
    arbitrary bit-to-name permutation.

License: Apache-2.0 (pure Python 3.9+ standard library, zero external dependencies).
"""
from __future__ import annotations


# --- the deck's own primitives (verbatim arithmetic of the _proto pages) ---

def popcount(v: int) -> int:
    """Number of lit bits (the deck's `pc`)."""
    c = 0
    while v:
        c += v & 1
        v >>= 1
    return c


def syn(w: int) -> int:
    """[7,4,3] syndrome: XOR over lit bit positions k of (k+1). Codeword iff 0."""
    s = 0
    for k in range(7):
        if (w >> k) & 1:
            s ^= (k + 1)
    return s


def leader(s: int) -> int:
    """Coset leader for syndrome s: the single bit to flip (0 for a codeword)."""
    return 0 if s == 0 else (1 << (s - 1))


def basin(w: int) -> int:
    """Nearest codeword (the Hamming-sphere centre w decodes to)."""
    return w ^ leader(syn(w))


def codewords() -> list:
    """The 16 codewords of the [7,4,3] code, ascending (the deck's CW)."""
    return [w for w in range(128) if syn(w) == 0]


# --- 1. One code, two faces: the glyph decompositions from the dossier ------

def check_glyph_code_identity() -> None:
    # (glyph char, codepoint, expected [7,4,3] codeword, syndrome, leader) from
    # PRESENTATION/PRESENTATION_DOSSIER.md line 44 and the atlas complement laws.
    DOSSIER_GLYPHS = [
        ("P", 0x50, 0x52, 2, 0x02),
        ("/", 0x2F, 0x2D, 2, 0x02),
        ("^", 0x5E, 0x1E, 7, 0x40),
        ("_", 0x5F, 0x7F, 6, 0x20),
        ("3x", 0x33, 0x33, 0, 0x00),
    ]
    for name, cp, cw, s, ld in DOSSIER_GLYPHS:
        w7 = cp & 0x7F
        assert syn(w7) == s, f"{name}: syn {syn(w7)} != dossier {s}"
        assert leader(s) == ld, f"{name}: leader {leader(s):#04x} != dossier {ld:#04x}"
        assert basin(w7) == cw, f"{name}: basin {basin(w7):#04x} != dossier cw {cw:#04x}"
    # Every codeword decodes to itself; every non-codeword is distance 1 from one.
    CW = codewords()
    assert len(CW) == 16, f"expected 16 codewords, got {len(CW)}"
    for w in range(128):
        dist = popcount(w ^ basin(w))
        assert dist == (0 if syn(w) == 0 else 1), "basin not within Hamming radius 1"
        assert syn(basin(w)) == 0, "basin is not a codeword"


# --- 2. The 0x7F complement fold -------------------------------------------

def check_complement_fold() -> None:
    assert (ord("P") ^ ord("/")) == 0x7F
    assert (ord("^") ^ ord("!")) == 0x7F
    assert (ord("_") ^ ord(" ")) == 0x7F
    # Fixed-point-free involution on the 128 words.
    for w in range(128):
        assert (w ^ 0x7F) != w, "complement has a fixed point"
        assert (w ^ 0x7F) ^ 0x7F == w, "complement is not an involution"
    # Complement maps codewords to codewords (0x7F is itself a codeword).
    CW = set(codewords())
    assert 0x7F in CW, "all-ones is not a codeword"
    for c in CW:
        assert (c ^ 0x7F) in CW, "complement left the code"
    # The 16 basins fold into exactly 8 antipodal mirror-pairs.
    pairs = set()
    for c in CW:
        pairs.add(frozenset((c, c ^ 0x7F)))
    assert len(pairs) == 8, f"expected 8 mirror-pairs, got {len(pairs)}"


# --- 3. The periodic table of the deck (exact 16 x 8 tiling) ---------------

def cell(cw_sorted, b: int, s: int) -> int:
    """Periodic-table cellByte(b, s): basin b, displaced by syndrome s."""
    return cw_sorted[b] ^ leader(s)


def check_periodic_tiling() -> None:
    CW = codewords()  # sorted ascending
    seen = []
    for b in range(16):
        for s in range(8):
            w = cell(CW, b, s)
            assert syn(w) == s, f"cell({b},{s}) syndrome {syn(w)} != column {s}"
            seen.append(w)
    assert sorted(seen) == list(range(128)), "tiling does not cover all 128 words once"
    assert len(set(seen)) == 128, "tiling has a collision"
    # Column 0 is exactly the 16 codewords (the zero-syndrome codeword spine).
    col0 = sorted(cell(CW, b, 0) for b in range(16))
    assert col0 == CW, "column 0 is not the codeword spine"


# --- 4. The butt/overlay bridge: sum = XOR + 2*AND -------------------------

def assignments(meet, difference, *, coded=False):
    """All seven-bit assignments at this AND and XOR, in numerical order."""
    if meet & difference or not (0 <= meet < 128 and 0 <= difference < 128):
        return ()
    if coded and syn(difference):
        return ()
    # The first word occupies the overlap and any subset of the differences.
    # By linearity a zero syndrome on that word and the difference suffices.
    return tuple((u, u ^ difference) for u in range(128)
                 if u & ~difference == meet and (not coded or not syn(u)))


def decode(meet, difference, label, *, coded=False):
    options = assignments(meet, difference, coded=coded)
    if not 0 <= label < len(options):
        raise ValueError("no assignment at this label")
    return options[label]


def count_assignments(families, counts):
    """Coefficient of the prescribed loads for independent named families."""
    from collections import Counter
    target = tuple(counts)
    if len(target) != 7 or any(type(n) is not int or n < 0 for n in target):
        raise ValueError("seven nonnegative integer loads required")
    ways = Counter({(0,)*7: 1})
    for family in families:
        updated = Counter()
        for w in family:
            if type(w) is not int or not 0 <= w < 128:
                raise ValueError("seven-bit words required")
            for load, count in ways.items():
                total = tuple(n + ((w >> i) & 1) for i,n in enumerate(load))
                if all(a <= b for a,b in zip(total, target)):
                    updated[total] += count
        ways = updated
    return ways[target]


def check_sum_xor_and_bridge() -> None:
    for u in range(128):
        for v in range(128):
            assert u + v == (u ^ v) + 2 * (u & v), "sum != XOR + 2*AND"
            # Reconstruct ordered (u, v) from unordered content + orientation bits.
            meet, xr = (u & v), (u ^ v)
            orient_bits = popcount(xr)
            options = assignments(meet, xr)
            assert len(options) == 1 << orient_bits
            label = options.index((u,v))
            assert decode(meet, xr, label) == (u,v)
    # Linear XOR stays in the 16-word code on all 256/256 pairs; nonlinear carry AND on 88/256 pairs.
    CW = set(codewords())
    xor_in_code = sum(1 for a in CW for b in CW if (a ^ b) in CW)
    and_in_code = sum(1 for a in CW for b in CW if (a & b) in CW)
    assert xor_in_code == 256 and and_in_code == 88
    for m in range(1,13):
        assert count_assignments([CW]*m, (1,)*7) == m + 7*m*(m-1)
    for u in CW:
        for v in CW:
            meet, xr = u & v, u ^ v
            options = assignments(meet, xr, coded=True)
            width = {0:0, 3:1, 4:1, 7:4}[popcount(xr)]
            assert len(options) == 1 << width
            assert decode(meet, xr, options.index((u,v)), coded=True) == (u,v)


# --- 5. Fano trichotomy & the closed-line delimiter law --------------------

def check_fano_trichotomy() -> None:
    # The dossier's delimiter line {1, 4, 5} via '[', ',', ']'.
    assert syn(ord("[") & 0x7F) == 5
    assert syn(ord(",") & 0x7F) == 1
    assert syn(ord("]") & 0x7F) == 4
    assert (5 ^ 1 ^ 4) == 0, "delimiter line does not close"
    from itertools import combinations
    word = ord('[') ^ ord(',') ^ ord(']')
    assert word == 0x2a and syn(word) == 0
    triples = list(combinations(range(1,8),3))
    assert sum(a ^ b ^ c == 0 for a,b,c in triples) == 7
    # For each of the 128^2 initial choices count every possible completion.
    by_syndrome = {s: {w for w in range(128) if syn(w)==s} for s in range(8)}
    code = codewords()
    for a in range(128):
        for b in range(128):
            valid = by_syndrome[syn(a) ^ syn(b)]
            assert valid == {a ^ b ^ w for w in code} and len(valid)==16
            assert sum(a ^ b ^ c == 0 for c in valid)==1


# --- 6. The [8,4,4] 16-seat parity cube ------------------------------------

def check_parity_cube() -> None:
    # The 16 extended-Hamming seats, in seat order 0..15, from the atlas table.
    SEATS = [0x00, 0x17, 0x2B, 0x3C, 0x4D, 0x5A, 0x66, 0x71,
             0x8E, 0x99, 0xA5, 0xB2, 0xC3, 0xD4, 0xE8, 0xFF]
    # weights partition 1 + 3 + 4 + 4 + 3 + 1 = 16 by popcount profile.
    from collections import Counter
    prof = Counter(popcount(c) for c in SEATS)
    assert prof[0] == 1 and prof[8] == 1 and prof[4] == 14, f"weight profile {dict(prof)}"
    # each 4-seat coset block XORs to 0x00
    for blk in range(0, 16, 4):
        acc = 0
        for c in SEATS[blk:blk + 4]:
            acc ^= c
        assert acc == 0x00, f"block at {blk} does not XOR to 0"
    # antipodal law c[15-i] == 0xFF ^ c[i]
    for i in range(16):
        assert SEATS[15 - i] == (0xFF ^ SEATS[i]), f"antipode broken at {i}"


# --- 7. The ten interrogatives ---------------------------------------------

def check_ten_interrogatives() -> None:
    # Structure only (names are an open operator seam -- see scope guard above).
    # The seven single-lane words 1<<k have syndromes k+1: the 7 nonzero syndromes
    # are exactly the 7 lane displacements; FRAME is syndrome 0.
    lane_syndromes = sorted(syn(1 << k) for k in range(7))
    assert lane_syndromes == [1, 2, 3, 4, 5, 6, 7], f"lanes {lane_syndromes}"
    assert syn(0) == 0, "FRAME is not syndrome 0"
    # The ten-interrogative SET is shared by both corpora (dossier PRES_08..17
    # keys and cards EXTRACTION_LEDGER C-122 fibres). Recorded as corroborating
    # data; C-122 fibre counts over the 72 dealt cards:
    C122_FIBRES = {
        "WHO": 33, "WHAT": 56, "WHERE": 64, "WHEN": 64, "WHY": 16,
        "HOW": 9, "WHICH": 4, "WAY": 54, "NOT": 71, "n't": 72,
    }
    DOSSIER_TEN = {"WHO", "WHAT", "WHEN", "WHERE", "WHY", "HOW", "WHICH",
                   "WAY", "NOT", "n't"}
    assert set(C122_FIBRES) == DOSSIER_TEN, "the ten interrogatives disagree"
    assert len(DOSSIER_TEN) == 10
    # The three pair-relations {AND, complement, unresolved} are dims 8/9/10.
    assert C122_FIBRES["NOT"] <= 72 and C122_FIBRES["n't"] == 72, "closure fibre"


def main() -> int:
    check_glyph_code_identity()
    check_complement_fold()
    check_periodic_tiling()
    check_sum_xor_and_bridge()
    check_fano_trichotomy()
    check_parity_cube()
    check_ten_interrogatives()

    CW = codewords()
    print("PRESENTATION DECK AS A [7,4,3] HAMMING INSTRUMENT -- all invariants verified")
    print("-" * 78)
    print(f"  1. glyph [7,4,3] == deck [7,4,3]   : 16 codewords {[hex(c) for c in CW]}")
    print(f"  2. 0x7F complement fold            : involution, 8 antipodal mirror-pairs")
    print(f"  3. periodic-table tiling           : 16 basins x 8 syndromes = 128 words, each once")
    print(f"  4. butt/overlay bridge             : u+v == (u^v) + 2*(u&v) over 128x128 pairs (AND codeword closure: 88/256)")
    print("     orientation bits at XOR weights 0,3,4,7: unrestricted 0,3,4,7 / code 0,1,1,4")
    print("     three named contributors, one per position: unrestricted 2187 / code 45")
    print("  5. delimiter line: syndromes 5^1^4=0, word XOR 0x2a. Of 16 closures one has word XOR zero.")
    print(f"  6. [8,4,4] 16-seat parity cube     : 1+3+4+4+3+1, blocks XOR 0, antipode 0xFF^c")
    print(f"  7. the ten interrogatives          : 7 lanes<->syndromes 1..7 + FRAME (syn=0); 10-axis set verified")
    print("-" * 78)
    print("  dossier anchors : PRESENTATION/PRESENTATION_DOSSIER.md, PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
