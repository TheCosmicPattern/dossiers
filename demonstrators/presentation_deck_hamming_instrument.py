#!/usr/bin/env python3
r"""Shared distinctions in the presentation deck.

The 72 addresses have simultaneous observations. The 128 seven-bit words
have arithmetic operations modeling fold, contact and overlay. These
calculations check the recorded incidence and the code. Physical agreement
with a particular instrument requires measurements.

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

  6. The [8,4,4] 16-Seat Parity Cube: the presentation groups have sizes
     1 + 3 + 4 + 4 + 3 + 1. The codeword weight counts are 1, 14, 1.
     Each 4-seat coset block XORs to 0x00. Antipodal
     seats satisfy c[15-i] == 0xFF ^ c[i]. These 16 seats are the [8,4,4] lifts
     of the deck's 16 [7,4,3] basins.

  7. The 72 occurrences. Compare all choices of observations on the same
     positions. Opening one bundled observation changes the minimal choices.

  8. An unlabelled remainder. Retain every compatible source across reports.
  9. Marked erasures. Correct the surviving parity relations, including
     when the data no longer admit a uniform guarantee on any single bit.

Syndromes specify no parsing order. Integer sum alone can lose the overlap
(1 + 1 = 0 + 2). The ten deck observations and ten presentation headings
have different domains. A common count supplies no correspondence.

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
    # Any of eight bit positions can serve as parity across the sixteen seats.
    labels = (0,1,2,4,3,5,6,7)
    for missing in labels:
        projected = {sum(((word >> j) & 1) << ((label ^ missing)-1)
                         for j,label in enumerate(labels) if label != missing)
                     for word in SEATS}
        assert projected == set(codewords())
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

def deck_observations(*, expanded=False):
    """Equality classes on addresses 0..71, derived from the deck calculation.

    Each listed block consists of equal readings. Unlisted addresses stand
    alone in that column. Block representatives have no numerical meaning.
    """
    blocks = {
        "WHO": [range(i,i+9) for i in (1,17,33,49)] + [range(64,72)],
        "WHAT": [(0,32),(1,33),(2,34),(3,19),(5,21),(6,38,54),(13,29),
                 (14,30,62),(24,56),(25,57),(26,58),(37,53),(43,59),(45,61)],
        "WHERE": [(13,64),(15,66),(28,68),(30,70),(40,67),(42,65),(57,71),(59,69)],
        "WHEN": [(i,i+64) for i in range(8)],
        "WHY": [(0,30,38,56,70),(1,31,39,57,71),(2,28,36,58,68),(3,29,37,59,69),
                (4,26,34,60),(5,27,35,61),(6,24,32,62),(7,25,33,63),
                (8,22,46,48),(9,23,47,49),(10,20,44,50,64),(11,21,45,51),
                (12,18,42,52,65),(13,19,43,53),(14,16,40,54,67),(15,17,41,55,66)],
        "HOW": [(0,1,18,19,36,37,54,55),(2,3,16,17,38,39,52,53),
                (4,5,22,23,32,33,50,51),(6,7,20,21,34,35,48,49),
                (8,9,26,27,44,45,62,63),(10,11,24,25,46,47,60,61),
                (12,13,30,31,40,41,58,59),(14,15,28,29,42,43,56,57),range(64,72)],
        "WHICH": [(0,1,4,5,18,19,22,23,32,33,36,37,50,51,54,55,64,67,69,70),
                  (2,3,6,7,16,17,20,21,34,35,38,39,48,49,52,53,65,66,68,71),
                  (8,9,12,13,26,27,30,31,40,41,44,45,58,59,62,63),
                  (10,11,14,15,24,25,28,29,42,43,46,47,56,57,60,61)],
        "WAY": [(4,36,40),(5,68),(11,13,54,69),(12,37),(18,41,44),(20,38),
                (25,64),(27,61),(28,39),(30,71),(42,52),(43,60),(46,51),(48,65)],
        "NOT": [(54,69)],
        "mask": [(0,30,38,56),(1,57),(2,58),(3,29,37,59,65),(4,60),(5,27,35,61),
                 (6,24,32,62,66,70),(7,25,33,63),(8,48),(9,23,47,49,69),
                 (10,20,44,50,64),(11,51),(12,18,42,52),(13,19,43,53,68),
                 (14,54),(15,17,41,55),(16,40),(21,45),(22,46),(26,34),(28,36),(31,39)],
    }
    columns = {}
    for name, groups in blocks.items():
        values = list(range(72))
        for group in groups:
            for z in group:
                values[z] = group[0]
        columns[name] = tuple(values)
    a,b = (tuple(z % m for z in range(72)) for m in (8,9))
    if expanded:
        columns.update(mod8=a,mod9=b)
    else:
        columns["n't"] = tuple(zip(columns.pop("mask"), a, b))
    return columns


def shared_blocks(columns):
    """Every nonsingleton class, keyed by the observations available together."""
    from collections import defaultdict
    sizes = {len(column) for column in columns.values()}
    if len(sizes) != 1:
        raise ValueError("nonempty family on common positions required")
    n = sizes.pop()
    ties = {frozenset(): {frozenset(range(n))}} if n > 1 else {}
    for name, values in columns.items():
        # Intersections commute. A singleton can never grow on refinement.
        for selected, blocks in list(ties.items()):
            shared = set()
            for block in blocks:
                by_value = defaultdict(set)
                for z in block:
                    by_value[values[z]].add(z)
                shared.update(frozenset(g) for g in by_value.values() if len(g) > 1)
            if shared:
                ties[selected | {name}] = shared
    return ties


def possible_sources(columns, known, alternatives):
    """Index a report by its named fields and one unlabelled value.

    The alternative columns must use comparable values. A block's arbitrary
    representative in deck_observations is meaningful only within its column.
    Keep the source column even when the occurrence itself is unambiguous.
    """
    known, alternatives = tuple(known), tuple(alternatives)
    if not alternatives:
        raise ValueError("supply at least one possible source")
    sizes = {len(columns[k]) for k in known + alternatives}
    if len(sizes) != 1:
        raise ValueError("observations must refer to the same positions")
    index = {}
    for i in range(sizes.pop()):
        named = tuple(columns[k][i] for k in known)
        for k in alternatives:
            report = named + (columns[k][i],)
            index.setdefault(report, {}).setdefault(k, set()).add(i)
    return index


def five_reports():
    """All explanations of the five atlas slips, retaining hidden choices on 0 and 1.

    The two parities label proposed conditions on the same five occurrences.
    A row records addresses, divisor marks and both parities. Equal displayed
    addresses can therefore retain distinct explanations.
    """
    from itertools import product

    deck = deck_observations(expanded=True)
    known = ("WHO", "HOW", "WHICH")
    sources = ("mod8", "mod9")
    index = possible_sources(deck, known, sources)
    slips = ((8, 0), (66, 2), (70, 6), (0, 0), (1, 1))
    options = []
    for i, remainder in slips:
        report = tuple(deck[k][i] for k in known) + (remainder,)
        options.append([(addr, bit) for bit, source in enumerate(sources)
                        for addr in sorted(index[report].get(source, ()))])
    for row in product(*options):
        addresses, marks = zip(*row)
        a, b, c, d, e = marks
        yield addresses, marks, (a ^ d ^ e, b ^ c ^ d ^ e)


def distinguishing_displacement(modulus, places):
    """One signed displacement with the resolving power of the full histogram.

    Every digit word of the stated length and sum residue occurs once.
    The last two places are convenient for counting. Any permutation works.
    """
    if type(modulus) is not int or modulus < 2 or type(places) is not int or places < 2:
        raise ValueError("at least two digits and two places required")
    k, odd = divmod(places, 2)
    edge = modulus - 1
    return ((-edge,) * (k - 1 + odd) + (edge,) * (k - 1)
            + (modulus // 2, modulus - odd - modulus // 2))


def hidden_totals(modulus, readings, *, places=2):
    """Totals compatible with all (joint shift, displacement count) observations.

    An unread shift is omitted. A measured count of zero is evidence.
    Counts refer to distinguishing_displacement. A shift t changes h to h-t.
    """
    if type(modulus) is not int or modulus < 2 or type(places) is not int or places < 2:
        raise ValueError("at least two digits and two places required")
    k, odd = divmod(places, 2)
    possible = set(range(modulus))
    for shift, count in readings:
        if (type(shift) is not int or type(count) is not int
                or not odd <= count <= (modulus + odd)//2):
            raise ValueError("integer shift and attainable count required")
        possible.intersection_update({(shift + count - k - odd) % modulus,
                                      (shift - count - k) % modulus})
    return possible


def shared_sources(index, reports):
    """All common sources with the full preimage at each named contact.

    Occurrences may repeat. Other restrictions on joint attendance would
    need to be imposed on these choices before inferring compatibility.
    """
    if not reports:
        raise ValueError("an empty collection supplies no source evidence")
    choices = {place: index.get(report, {}) for place, report in reports.items()}
    common = set.intersection(*(set(c) for c in choices.values()))
    return {k: {place: frozenset(c[k]) for place, c in choices.items()} for k in common}


def linked_sources(index, reports, links):
    """Factor choices by connected component of a given source-sharing rule.

    Each link lists any number of contacts whose source must agree. Separate
    components may use the same source. No shared rule is assumed by default.
    """
    if not reports:
        raise ValueError("supply the reports being compared")
    parts = {frozenset((i,)) for i in reports}
    for link in links:
        members = frozenset(link)
        if not members <= reports.keys():
            raise ValueError("link refers to an unknown contact")
        joined = {p for p in parts if p & members}
        if joined:
            parts.difference_update(joined)
            parts.add(frozenset.union(*joined))
    return {p: shared_sources(index, {i: reports[i] for i in p}) for p in parts}


def minimal_selections(columns):
    """Every minimal selection is one column beyond a tie, unless empty."""
    ties = shared_blocks(columns)
    if not ties:
        return {frozenset()}
    minimal = set()
    for selected in ties:
        for name in columns.keys() - selected:
            chosen = selected | {name}
            if chosen not in ties and all(chosen - {k} in ties for k in chosen):
                minimal.add(chosen)
    return minimal


def check_ten_interrogatives() -> None:
    from collections import Counter
    assert {syn(1 << k) for k in range(7)} == set(range(1,8)) and syn(0)==0
    columns = deck_observations()
    assert {k:len(set(c)) for k,c in columns.items()} == {
        "WHO":33, "WHAT":56, "WHERE":64, "WHEN":64, "WHY":16, "HOW":9,
        "WHICH":4, "WAY":54, "NOT":71, "n't":72}
    assert {k for k,c in columns.items() if c[54]==c[69]} == {"WHICH","WAY","NOT"}
    keys = minimal_selections(columns)
    assert Counter(map(len,keys)) == {1:1,2:24,3:2}
    assert {k for k in keys if len(k)==3} == {
        frozenset((name,"WHICH","WAY")) for name in ("WHO","WHY")}
    opened = minimal_selections(deck_observations(expanded=True))
    assert Counter(map(len,opened)) == {2:34,3:18}
    assert frozenset(("mod8","mod9")) in opened


def surviving_parities(received):
    """Binary Hamming positions 1..2**r-1, None for erasure, at most one error.

    Keys are all labels of a nonzero coset of the erased span. Each value
    is the corrected parity of that whole coset. No choice of origin or
    recovery of an individual erased bit is needed.
    """
    word = tuple(received)
    n = len(word)
    if not n or n & (n + 1) or any(
            x is not None and (type(x) is not int or x not in (0, 1)) for x in word):
        raise ValueError("expected 2**r - 1 positions with bits or None")
    span = {0}
    syndrome = 0
    for label, bit in enumerate(word, 1):
        if bit is None:
            span |= {v ^ label for v in span}
        elif bit:
            syndrome ^= label
    unseen = set(range(1, n + 1)) - span
    result = {}
    while unseen:
        label = min(unseen)
        group = frozenset(label ^ v for v in span)
        unseen -= group
        parity = sum(word[j - 1] for j in group) % 2
        result[group] = parity ^ int(syndrome in group)
    return result


def main() -> int:
    check_glyph_code_identity()
    check_complement_fold()
    check_periodic_tiling()
    check_sum_xor_and_bridge()
    check_fano_trichotomy()
    check_parity_cube()
    check_ten_interrogatives()

    CW = codewords()
    print("PRESENTATION DECK — seven-bit arithmetic and shared observations")
    print("-" * 78)
    print(f"  1. glyph [7,4,3] == deck [7,4,3]   : 16 codewords {[hex(c) for c in CW]}")
    print(f"  2. 0x7F complement fold            : involution, 8 antipodal mirror-pairs")
    print(f"  3. periodic-table tiling           : 16 basins x 8 syndromes = 128 words, each once")
    print(f"  4. butt/overlay bridge             : u+v == (u^v) + 2*(u&v) over 128x128 pairs (AND codeword closure: 88/256)")
    print("     orientation bits at XOR weights 0,3,4,7: unrestricted 0,3,4,7 / code 0,1,1,4")
    print("     three named contributors, one per position: unrestricted 2187 / code 45")
    print("  5. delimiter line: syndromes 5^1^4=0, word XOR 0x2a. Of 16 closures one has word XOR zero.")
    print("  6. [8,4,4] code: weights 0,4,8 occur 1,14,1 times. All eight punctures recover the seven-bit code.")
    print("  7. Minimal selections on 72 occurrences: 27 bundled, 52 with mask and residues separate.")
    for expanded in (False, True):
        columns = deck_observations(expanded=expanded)
        ties = shared_blocks(columns)
        largest = {s for s in ties if not any(s < t for t in ties)}
        print(f"     {len(columns)} columns, {len(ties)} nonseparating selections, "
              f"{len(largest)} maximal by inclusion. At most {max(map(len,ties))} columns agree.")
    marks = ("WHO", "HOW", "WHICH")
    index = possible_sources(deck_observations(expanded=True), marks, ("mod8", "mod9"))
    overlap = {r: c for r, c in index.items() if len(c) > 1}
    slips = {r[-1]: r for r, c in overlap.items() if len(set.union(*c.values())) > 1}
    print(f"  8. Hidden divisor: {len(index)} reports, {len(overlap)} allow either divisor.")
    for name, solution in sorted(shared_sources(index, slips).items()):
        print(f"     {name} at remainders 0, 2, 6: "
              f"{[sorted(solution[k]) for k in (0, 2, 6)]}")
    example = surviving_parities((None, 1, 0, 0, 0, 1, 0))
    print("  9. Erase position 1. Corrected parities:",
          [(sorted(group), bit) for group, bit in example.items()])
    print(" 10. Outer sum 78. Which hidden divisors agree at addresses 0 and 1?")
    for addresses, marks, checks in five_reports():
        a, b, c, _, _ = addresses
        if a + c == 78:
            print(f"     {addresses}   checks {checks}   divisors {8+marks[3]}, {8+marks[4]}")
    print("-" * 78)
    print(" 11. Decimal hidden totals compatible with the same initial count")
    for reports in ([(0,1)], [(0,1),(5,4)], [(0,1),(1,0)], [(0,1),(1,2)]):
        print("    ", reports, "allow", sorted(hidden_totals(10, reports)))
    print("  dossier anchors : PRESENTATION/PRESENTATION_DOSSIER.md, PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
