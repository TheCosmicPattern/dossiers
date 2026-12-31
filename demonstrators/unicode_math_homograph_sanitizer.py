#!/usr/bin/env python3
r"""Chiral UTF-8 Homograph Sanitizer, Printable Affine 6-Flat, Linear Section q_sec & Augmentation Puncture.

Checks five families of finite-field, coding and notation claims
in pure standard-library Python (zero external packages):

  1. Chiral UTF-8 Carry-Seam Separation vs. Naive `ord(c) & 0x7F` Low-Bit Collision:
     - Proves naive 7-bit codepoint masking (`ord(c) & 0x7F`) silently aliases non-ASCII
       scalars onto ASCII identifiers (`U+0150 'Ő'`, `U+03D0 'ϐ'`, `U+2250 '≐'` all mask
       to `0x50 'P'`), while visual mathematical homographs (`'P', 'Ρ', 'Р', '𝐏'` and
       `'Π', '∏', 'П'`) have distinct UTF-8 byte journals in the finite check.
       EpochInverse preserves length and every byte, including continuations 0x80..0xBF.
     - Compares source spellings, Unicode compatibility normalization, case
       folding and the names that Python actually binds, including final
       sigma. Tests the Greek `Omicron/Pi` carry at `U+039F -> U+03A0`
       via `m - c = e - 2 * (c & e)`.

  2. Self-Dual Printable Affine 6-Flat `A_64 = [0x20, 0x5F]`, Orthogonal `F_2^3 x F_2^3`
     Latin Bijection & Prime-7 Chiral Jigsaw Lock:
     - Proves `A_64 = {x in F_2^7 : x_6 ^ x_5 == 1}` is closed under 3-term affine sum
       `a ^ b ^ c in A_64` (`10,416` unordered 4-element Set-Quads) and `0x7F` complement.
     - Verifies the `64 -> 8 x 8` orthogonal Latin bijection `(syn_7(b), p ^ (r >> 1))`.
     - Proves prime-7 contour shift `L_h(x)` vs `R_h(x)` forces `L(x) != R(x)` on all
       `64/64` printable core bytes (contrasted with composite `m = 6` where period-2/3
       words have proper rotational symmetries and period-2 words self-lock) and achieves
       a unique `7/7` complement lock (`R_A ^ rot7(L_B, d) == 0x7F`) at
       `Delta_lock = (m_A + 1 - m_B) mod 7`.

  3. Shift-Equivariant Linear Section `q_sec` (`0` Additivity Defects) vs. Minimum-Weight
     Coset Leader `e_min` (`21/21` Defects), ASCII-Hex Differential & Case-Toggle Cocycle:
     - Proves constructively across all 16 cyclic coset candidates that
       `q_sec = (0x00, 0x72, 0x65, 0x17, 0x4B, 0x39, 0x2E, 0x5C)` is the unique
       shift-equivariant `F_2`-linear section of cyclic `[7,4,3]` (`g(x) = 1 + x + x^3`)
       with `0` additivity defects across all `64` syndrome pairs, whereas `e_min` fails
       additivity on all `C(7, 2) = 21` distinct nonzero syndrome pairs.
     - Verifies ASCII-hex differential `g(w) - g(v) = (w - v) + 7*(I(w) - I(v))` +
       binary residual `R(v) in {0x30, 0x4B, 0x49, 0x4F}`, and the odd-word case-toggle
       cocycle `kappa(s_up, 6) in {0x00, 0x61, 0x2A, 0x34}`.

  4. Universal Reference-Pinned Augmentation Puncture onto `I(G)^2`:
     - Exhaustively proves for `G = F_2^r` (`r = 3`: `2,048` pairs; `r = 4`: `1,048,576`
       pairs) and every pin `r_0 in G` that
       removing `P_{r_0}(f) = (1 ^ p(f)) e_{r_0} ^ e_{r_0 ^ m(f) ^ p(f)*r_0}` (weight at most two)
       gives `C_{r_0}(f) = f ^ P_{r_0}(f) in I(G)^2 = {p == 0, m == 0}`.
       Use pinned_sources to see which words survive several readings together.

  5. SI Case-Space Metrology, MathML3 Invisible-Operator Recovery,
     Rotation differences and the LingCode readhead. Try --orders.
     - Proves SI `Ms` (`10^6 s`) and `m s` (`m * s`) co-alias on `(F=62, H=6, c=30)` while `ms`
       co-aliases grammatically invalid `M s` at `(30, 0, 30)`, and separates them via the
       bijective 4-lane continuous readhead `(F, L, S, R)` (`11 * 163 === 1 mod 256`).
     - Recovers all three-byte UTF-8 scalars, including U+2061..2064, from
       `(cp >> 9, U_utf8_xor7, H_std(cp & 0x7F))`. Dropping another prefix bit
       admits a collision. Rotation differences already distinguish
       the 52 letters. Also check `COSINE` vs. `cosine -> cos | in | e` parity-zero cuts,
       `X^i N^j OR` Boolean word modulation, `-ING ^ -ED == 'A'/'a'`, and `16`-codeword
       cross-script case-center partition (`6 + 2 + 5 + 2 + 1 = 16`).

Architectural Guards:
  - Evaluation Order: Inspect UTF-8 multi-byte seams and technical variants BEFORE NFKC
    folding or 7-bit masking; inspect `c & e` BEFORE signed case offset.
  - Minimal Interface: `1B/B` EpochInverse state `(whole, pin)`; `wt <= 2` puncture `P_{r_0}(f)`.
  - SCOPE GUARD: The odd-word case-toggle cocycle shifts odd-letter folds (`0x20`), whereas even-letter
    all-caps/all-lower word flips cancel `0x20 ^ 0x20 == 0x00` in commutative XOR folds.

License: Apache-2.0
"""
from __future__ import annotations

import argparse
import ast
import json
import sys
import time
from typing import Dict, List, Optional, Sequence, Set, Tuple
import unicodedata

if not __debug__:
    raise SystemExit("Verification requires assertions. Run without -O or PYTHONOPTIMIZE.")

sys.dont_write_bytecode = True

G_RM13_PACKED = 0x9655330F  # Sorted basis generators of [8,4,4] RM(1,3): 0x0F, 0x33, 0x55, 0x96

TECHNICAL_GREEK_VARIANTS: Dict[int, Tuple[str, int]] = {
    0x03F5: ("var_epsilon", 0x03B5),
    0x03D1: ("var_theta", 0x03B8),
    0x03F0: ("var_kappa", 0x03BA),
    0x03D6: ("var_pi", 0x03C0),
    0x03F1: ("var_rho", 0x03C1),
    0x03D5: ("var_phi", 0x03C6),
}
LATIN_UPPER_CPS: Tuple[int, ...] = tuple(range(0x0041, 0x005B))
GREEK_UPPER_CPS: Tuple[int, ...] = tuple(range(0x0391, 0x03A2)) + tuple(range(0x03A3, 0x03AA))


def popcount16(x: int) -> int:
    """Python 3.9+ SWAR population count for 16-bit integers."""
    v = x & 0xFFFF
    v = (v & 0x5555) + ((v >> 1) & 0x5555)
    v = (v & 0x3333) + ((v >> 2) & 0x3333)
    v = (v + (v >> 4)) & 0x0F0F
    return (v + (v >> 8)) & 0x1F


def parity8(x: int) -> int:
    v = x & 0xFF
    v ^= v >> 4
    v ^= v >> 2
    v ^= v >> 1
    return v & 1


def syn7_std(v7: int) -> int:
    """Standard 1-based [7,4,3] Hamming syndrome in 0..7."""
    v = v7 & 0x7F
    return parity8(v & 0x55) | (parity8(v & 0x66) << 1) | (parity8(v & 0x78) << 2)


# ============================================================================
# 1. Chiral UTF-8 Carry-Seam Separation vs Naive `ord(c) & 0x7F` Collision
# ============================================================================

def rm13_encode4(info4: int) -> int:
    cw = 0
    for b in range(4):
        if (info4 >> b) & 1:
            cw ^= (G_RM13_PACKED >> (8 * b)) & 0xFF
    return cw


def rm13_syndrome_and_leader(y: int) -> Tuple[int, int]:
    b = y & 0xFF
    s0 = parity8(b)
    addr = (parity8(b & 0xF0) << 2) | (parity8(b & 0xCC) << 1) | parity8(b & 0xAA)
    syn4 = (addr << 1) | s0
    if syn4 == 0:
        lead = 0
    elif s0 == 1:
        lead = 1 << addr
    else:
        lead = 1 | (1 << addr)
    return syn4, lead


def epoch_utf8_encode(raw: bytes) -> bytes:
    """Lossless 1.000x (1B/B) [8,4,4] EpochInverse transducer over UTF-8 byte streams."""
    whole = 0
    pin = 0
    out = bytearray(len(raw))
    for i, b in enumerate(raw):
        whole ^= b
        y = whole ^ pin
        syn4, lead = rm13_syndrome_and_leader(y)
        cw = y ^ lead
        info4 = ((cw >> 4) & 0x0E) | ((cw >> 3) & 0x01)
        out[i] = (info4 << 4) | syn4
        if syn4 == 0:
            pin = whole
    return bytes(out)


def epoch_utf8_decode(journal: bytes) -> bytes:
    """Invert 1.000x EpochInverse journal back to exact UTF-8 bytes."""
    whole = 0
    pin = 0
    out = bytearray(len(journal))
    for i, jb in enumerate(journal):
        info4 = (jb >> 4) & 0x0F
        syn4 = jb & 0x0F
        s0 = syn4 & 1
        addr = (syn4 >> 1) & 7
        lead = 0 if syn4 == 0 else ((1 << addr) if s0 else (1 | (1 << addr)))
        y = rm13_encode4(info4) ^ lead
        new_whole = y ^ pin
        out[i] = new_whole ^ whole
        whole = new_whole
        if syn4 == 0:
            pin = whole
    return bytes(out)


def canonicalize_math_identifiers(text: str, ascii_safe_tokens: bool = False) -> str:
    """Display variants before folding. Generated labels can coincide with user names.

    Keep the raw source for identity. This display is neither a parser nor an
    injective renaming of arbitrary programs.
    """
    nfc = unicodedata.normalize("NFC", text)
    out: List[str] = []
    n = len(nfc)
    for i, ch in enumerate(nfc):
        cp = ord(ch)
        tok: Optional[str] = None
        if cp in TECHNICAL_GREEK_VARIANTS:
            tok = TECHNICAL_GREEK_VARIANTS[cp][0] if ascii_safe_tokens else ch
        elif cp == 0x03C2:
            tok = "final_sigma" if ascii_safe_tokens else ch
        elif 0x1D400 <= cp <= 0x1D7FF:
            base = unicodedata.normalize("NFKC", ch)
            tok = f"math_{cp:05x}_{base}" if ascii_safe_tokens else ch
        if tok is not None:
            if ascii_safe_tokens:
                left_id = i > 0 and (nfc[i - 1].isalnum() or nfc[i - 1] == "_")
                right_id = (i + 1) < n and (nfc[i + 1].isalnum() or nfc[i + 1] == "_")
                if left_id or right_id:
                    tok = f"__{tok}__"
            out.append(tok)
        else:
            out.append(unicodedata.normalize("NFKC", ch))
    return "".join(out)


def spelling_records(*, protect_loss=False) -> Dict[str, tuple]:
    """Tag, NFKC, low seven bits and check bit, optionally with a fifth field.

    A family is named by its ordinary capital. The optional index is
    assigned before transmission, in code point order within each bit.
    """
    tags = {chr(cp + offset): chr(cp)
            for cp in LATIN_UPPER_CPS + GREEK_UPPER_CPS for offset in (0, 32)}
    for ch in "0123456789ς" + "".join(map(chr, TECHNICAL_GREEK_VARIANTS)):
        tags[ch] = ch
    result = {}
    for ch, tag in tags.items():
        x = ord(ch)
        # The case jumps 0x20 and 0x60 differ by the 0x40 jump from ε
        # to ϵ. No linear parity changes on all three. Keep the product.
        bit = parity8(x & 0xB5) ^ ((x >> 4) & (x >> 6) & 1)
        result[ch] = tag, unicodedata.normalize("NFKC", ch), x & 127, bit
    if protect_loss:
        # Two rows sharing a field need distinct indices. Within a bit
        # class this is automatic. Check cross-class pairs on this roster.
        sizes = [0, 0]
        for ch in sorted(result):
            bit = result[ch][3]
            result[ch] += (sizes[bit],)
            sizes[bit] += 1
    return result


def _check_fields(tag, nfkc, low7, bit, index=None):
    for value in (tag, nfkc):
        if value is not None and (not isinstance(value, str) or len(value) != 1):
            raise ValueError("use one character per supplied spelling")
    for value, limit in ((low7, 128), (bit, 2)):
        if value is not None and (type(value) is not int or not 0 <= value < limit):
            raise ValueError("invalid seven-bit value or check bit")
    if index is not None and (type(index) is not int or index < 0):
        raise ValueError("expected a nonnegative index")


def recover_spelling(tag=None, nfkc=None, low7=None, bit=None, index=None, *, errors=0) -> str:
    """Recover one spelling. Use None for an erasure, including a lost index."""
    fields = (tag, nfkc, low7, bit, index)
    if type(errors) is not int or errors not in (0, 1):
        raise ValueError("allow zero or one incorrect field")
    _check_fields(*fields)
    matches = [ch for ch, row in spelling_records(protect_loss=index is not None).items()
               if sum(a != b for a,b in zip(fields, row) if a is not None) <= errors]
    if len(matches) != 1:
        raise ValueError(f"{len(matches)} compatible spellings {sorted(matches)}")
    return matches[0]


def shared_spellings(reports: Sequence[tuple]) -> Dict[str, str]:
    """Return every possible faulty column and the string it permits.

    Erase the same one of the four original fields throughout. One other
    column may be wrong on any subset of rows. An empty result means
    no such column works. Clean rows do not identify the column.
    """
    rows = tuple(tuple(row) for row in reports)
    if not rows or any(len(r) != 4 or r.count(None) != 1 for r in rows):
        raise ValueError("supply four fields per row with one erasure")
    hole = rows[0].index(None)
    for r in rows:
        _check_fields(*r)
        if r[hole] is not None:
            raise ValueError("erased column changed")
    records = spelling_records()
    answers = {}
    for bad, name in enumerate(("tag", "nfkc", "low7", "bit")):
        if bad == hole:
            continue
        i, j = (k for k in range(4) if k not in (hole, bad))
        # Select the trusted pair once. Picking it row by row would
        # put back strings requiring incompatible failures.
        inverse = {(row[i], row[j]): ch for ch, row in records.items()}
        if len(inverse) != len(records):
            raise ValueError("the trusted pair no longer separates this alphabet")
        text = [inverse.get((r[i], r[j])) for r in rows]
        if None not in text:
            answers[name] = "".join(text)
    return answers


def verify_utf8_homograph_and_carry_seams() -> Dict[str, object]:
    """Prove naive `ord(c) & 0x7F` low-bit aliasing vs UTF-8 EpochInverse 1B/B separation."""
    # 1. Naive `ord(c) & 0x7F` low-bit aliases onto 0x50 'P':
    low7_aliases_p = ("\u0050", "\u0150", "\u03D0", "\u2250")  # 'P', 'Ő', 'ϐ', '≐'
    masked_low7 = {ord(ch) & 0x7F for ch in low7_aliases_p}
    assert masked_low7 == {0x50}

    # 2. Visual mathematical homographs:
    homograph_p = ("\u0050", "\u03A1", "\u0420", "\U0001D40F")  # Latin P, Greek Ρ, Cyrillic Р, Bold 𝐏
    homograph_pi = ("\u03A0", "\u220F", "\u041F")  # Greek Π, N-ary Product ∏, Cyrillic П

    all_distinct_glyphs = low7_aliases_p + homograph_p[1:] + homograph_pi
    assert len(set(all_distinct_glyphs)) == 10

    journals: Set[bytes] = set()
    roundtrip_errors = 0
    continuation_invariant_ok = True
    for ch in all_distinct_glyphs:
        raw_u8 = ch.encode("utf-8")
        if ord(ch) >= 0x80:
            assert len(raw_u8) >= 2 and (0xC2 <= raw_u8[0] <= 0xF4)
            if not all((b & 0xC0) == 0x80 for b in raw_u8[1:]):
                continuation_invariant_ok = False
        j = epoch_utf8_encode(raw_u8)
        assert len(j) == len(raw_u8)
        journals.add(j)
        if epoch_utf8_decode(j) != raw_u8:
            roundtrip_errors += 1

    assert continuation_invariant_ok
    assert len(journals) == len(all_distinct_glyphs) and roundtrip_errors == 0

    # Normalization and case folding can erase different distinctions.
    # Count the actual partners. An exchange preserves the class sizes.
    records = {}
    pairs = [(var, lower) for var, (_, lower) in TECHNICAL_GREEK_VARIANTS.items()]
    for var_cp, low_cp in pairs + [(0x03C2, 0x03C3)]:
        upper, lower, variant = chr(low_cp-32), chr(low_cp), chr(var_cp)
        tri = upper, lower, variant
        nfkc = tuple(unicodedata.normalize("NFKC", c) for c in tri)
        folded = tuple(c.casefold() for c in tri)
        parsed = tuple(ast.parse(c, mode="eval").body.id for c in tri)
        assert tuple(map(canonicalize_math_identifiers, tri)) == tri
        assert variant.upper() == lower.upper() == upper
        assert nfkc == (upper, lower, variant if variant == "ς" else lower)
        assert folded == tuple(c.casefold() for c in nfkc) == (lower,)*len(tri)
        assert parsed == nfkc
        records[variant] = dict(raw=tri, nfkc=nfkc, casefold=folded, python=parsed)

    dirty_ast_expr = "\u03d5(t) + \u03c6(n)"  # straight phi + loopy phi
    raw_names = {n.id for n in ast.walk(ast.parse(dirty_ast_expr, mode="eval")) if isinstance(n, ast.Name)}
    safe_names = {
        n.id
        for n in ast.walk(
            ast.parse(canonicalize_math_identifiers(dirty_ast_expr, ascii_safe_tokens=True), mode="eval")
        )
        if isinstance(n, ast.Name)
    }
    assert raw_names == {"\u03c6", "t", "n"} and safe_names == {"var_phi", "\u03c6", "t", "n"}
    assert canonicalize_math_identifiers("\u03d5", True) == canonicalize_math_identifiers("var_phi", True)
    assert epoch_utf8_encode("\u03d5".encode()) != epoch_utf8_encode(b"var_phi")

    # 4. Chiral signed-difference `low - up == e - 2 * (up & e) == 32` across Greek U+039F/U+03A0 seam:
    pre_seam_xor32 = 0
    post_seam_xor96 = 0
    for up_cp in LATIN_UPPER_CPS + GREEK_UPPER_CPS:
        low_cp = up_cp + 32
        e = up_cp ^ low_cp
        ov = up_cp & e
        assert (low_cp - up_cp) == (e - 2 * ov) == 32
        if ov == 0:
            assert e == 32
            pre_seam_xor32 += 1
        else:
            assert ov == 32 and e == 96
            post_seam_xor96 += 1
    assert pre_seam_xor32 == 41 and post_seam_xor96 == 9

    from itertools import combinations
    words = spelling_records()
    assert len(words) == 117
    for i, j in combinations(range(4), 2):
        assert len({(v[i], v[j]) for v in words.values()}) == len(words)
    assert recover_spelling("Υ", "υ", 69, 0, errors=1) == "υ"
    p, a = ("Υ", None, 69, 0), ("1", None, 49, 0)
    b, c = ("A", None, 97, 1), ("0", None, 69, 0)
    assert shared_spellings([p,a,b]) == {"bit": "υ1a"}
    assert shared_spellings([p,a,c]) == {"tag": "EαE"}
    assert shared_spellings([p,b,c]) == {"low7": "ΥA0"}
    assert shared_spellings([a,b,c]) == {}
    protected = spelling_records(protect_loss=True)
    assert all(len({(r[i], r[4]) for r in protected.values()}) == len(words)
               for i in range(4))
    assert len({r[4] for r in protected.values()}) == max(
        sum(row[3] == bit for row in words.values()) for bit in (0, 1))

    return {
        "distinct_readings": [len(set(column)) for column in zip(*words.values())],
        "low7_0x50_colliding_scalars": [f"U+{ord(c):04X}" for c in low7_aliases_p],
        "distinct_utf8_epoch_journals": len(journals),
        "epoch_1b_per_b_roundtrip_errors": roundtrip_errors,
        "utf8_continuation_highbit_invariant": continuation_invariant_ok,
        "greek_spellings": records,
        "pep3131_ast_phi_preserved": True,
        "chiral_case_seam_41_vs_9": [pre_seam_xor32, post_seam_xor96],
    }


# ============================================================================
# 2. Printable Affine 6-Flat A_64, Orthogonal Latin Bijection & Prime-7 Lock
# ============================================================================

def rot7(word7: int, shift: int) -> int:
    """Shift 7-bit contour by `shift` rungs: bit `h` of result is bit `(h + shift) mod 7`."""
    w = word7 & 0x7F
    s = shift % 7
    if s == 0:
        return w
    return ((w >> s) | (w << (7 - s))) & 0x7F


def rot6(word6: int, shift: int) -> int:
    w = word6 & 0x3F
    s = shift % 6
    if s == 0:
        return w
    return ((w >> s) | (w << (6 - s))) & 0x3F


def verify_printable_affine_flat_and_prime7_lock() -> Dict[str, object]:
    """Prove A_64 = [0x20..0x5F] Set-Quad closure (10,416), 8x8 Latin bijection, and prime-7 lock."""
    a64 = [b for b in range(128) if (((b >> 6) ^ (b >> 5)) & 1) == 1]
    assert a64 == list(range(0x20, 0x60)) and len(a64) == 64
    a64_set = set(a64)

    # Verify 0x7F complement closure (32 fixed-point-free pairs):
    for b in a64:
        comp = b ^ 0x7F
        assert comp in a64_set and comp != b

    # Count all unordered 4-element affine Set-Quads {a, b, c, d} subset A_64 with a ^ b ^ c ^ d == 0:
    set_quads = 0
    for i in range(64):
        ai = a64[i]
        for j in range(i + 1, 64):
            aij = ai ^ a64[j]
            for k in range(j + 1, 64):
                d = aij ^ a64[k]
                assert d in a64_set
                if d > a64[k]:
                    set_quads += 1
    assert set_quads == 10_416  # Exact C(64, 3) / 4 = 41,664 / 4 = 10,416

    # Verify 64 -> 8 x 8 orthogonal F_2^3 x F_2^3 Latin bijection (s(p, r), j(p, r)):
    latin_cells: Set[Tuple[int, int]] = set()
    for p in range(4):
        suit_s = []
        suit_j = []
        for r in range(16):
            b = ((2 + p) << 4) | r
            assert b in a64_set
            s_val = syn7_std(b)
            j_val = p ^ (r >> 1)
            latin_cells.add((s_val, j_val))
            suit_s.append(s_val)
            suit_j.append(j_val)
        assert len(set(suit_s)) == 8 and len(set(suit_j)) == 8
    assert len(latin_cells) == 64

    # Prime-7 contour shift L_h(x) vs R_h(x) across all 64/64 bytes of A_64:
    #   L(x) = rot7(x, m_x), R(x) = rot7(x, m_x + 1), where m_x = (x - 0x20) mod 7.
    asymmetric_lr_count = 0
    unique_complement_locks = 0
    for a_byte in a64:
        assert 1 <= popcount16(a_byte) <= 6
        m_a = (a_byte - 0x20) % 7
        l_a = rot7(a_byte, m_a)
        r_a = rot7(a_byte, m_a + 1)
        if l_a != r_a:
            asymmetric_lr_count += 1

        # Pair A with its 0x7F complement B = A ^ 0x7F:
        b_byte = a_byte ^ 0x7F
        m_b = (b_byte - 0x20) % 7
        l_b = rot7(b_byte, m_b)
        expected_delta = (m_a + 1 - m_b) % 7
        matching_slides = [
            delta for delta in range(7) if (r_a ^ rot7(l_b, delta)) == 0x7F
        ]
        assert matching_slides == [expected_delta]
        unique_complement_locks += 1

    assert asymmetric_lr_count == 64 and unique_complement_locks == 64

    # Contrast with composite m = 6: among the 62 non-constant 6-bit words (1 <= wt <= 5),
    # period-2 words (0x15, 0x2A) self-lock under unit complement shift (w ^ rot6(w, 1) == 0x3F)
    # and 8 words total (2 period-2 + 6 period-3) have non-trivial rotational stabilizers:
    m6_periodic_words = [
        w for w in range(1, 63) if any(rot6(w, d) == w for d in (1, 2, 3, 4, 5))
    ]
    m6_self_complement_step1 = [w for w in range(1, 63) if (w ^ rot6(w, 1)) == 0x3F]
    assert len(m6_periodic_words) == 8 and m6_self_complement_step1 == [0x15, 0x2A]

    return {
        "a64_cardinality": len(a64),
        "set_quads_count": set_quads,
        "orthogonal_8x8_latin_cells": len(latin_cells),
        "prime7_lr_distinct_bytes": asymmetric_lr_count,
        "prime7_unique_7of7_complement_locks": unique_complement_locks,
        "composite_m6_periodic_degeneracies": len(m6_periodic_words),
        "composite_m6_step1_self_locks_hex": [f"0x{w:02X}" for w in m6_self_complement_step1],
    }


# ============================================================================
# 3. Linear Section q_sec vs Coset Leader e_min, ASCII-Hex Diff & Case Cocycle
# ============================================================================

def rotl7_word(w: int, k: int = 1) -> int:
    v = w & 0x7F
    s = k % 7
    if s == 0:
        return v
    return ((v << s) | (v >> (7 - s))) & 0x7F


def verify_qsec_emin_d59_and_d19() -> Dict[str, object]:
    """Prove uniqueness & 0 defects of q_sec vs 21/21 defects of e_min, ASCII-hex diff, & case cocycle."""
    # Build cyclic [7,4,3] code generated by g(x) = 1 + x + x^3 (0b1011):
    k_cyclic: Set[int] = {0}
    for shift in range(4):
        gen = (0b1011 << shift) & 0x7F
        k_cyclic |= {c ^ gen for c in list(k_cyclic)}
    assert len(k_cyclic) == 16

    dual_s = sorted(
        u for u in range(128) if all((popcount16(u & c) & 1) == 0 for c in k_cyclic)
    )
    assert len(dual_s) == 8
    h_rows = (dual_s[1], dual_s[2], dual_s[4])

    def h_cyc(w: int) -> int:
        return (
            (popcount16(w & h_rows[0]) & 1)
            | ((popcount16(w & h_rows[1]) & 1) << 1)
            | ((popcount16(w & h_rows[2]) & 1) << 2)
        )

    # The colon and low seven bits of kappa have zero syndrome here,
    # but the numbered-column check would change position five.
    assert h_cyc(0x3A) == 0 and syn7_std(0x3A) == 5
    # Exhaustively test all 16 candidates in H_cyc^-1(1) to prove q_sec is the UNIQUE
    # cyclic-shift-equivariant F_2-linear right-inverse of H_cyc:
    coset_1 = [w for w in range(128) if h_cyc(w) == 1]
    assert len(coset_1) == 16
    linear_equivariant_sections: List[Tuple[int, ...]] = []
    for seed_w in coset_1:
        sec = [0] * 8
        valid_orbit = True
        for k in range(7):
            wk = rotl7_word(seed_w, k)
            uk = h_cyc(wk)
            if sec[uk] != 0:
                valid_orbit = False
                break
            sec[uk] = wk
        if valid_orbit and all((sec[u] ^ sec[v] ^ sec[u ^ v]) == 0 for u in range(8) for v in range(8)):
            linear_equivariant_sections.append(tuple(sec))

    expected_q_sec = (0x00, 0x72, 0x65, 0x17, 0x4B, 0x39, 0x2E, 0x5C)
    assert linear_equivariant_sections == [expected_q_sec]

    q_sec_defects_64 = sum(
        1 for u in range(8) for v in range(8)
        if (expected_q_sec[u] ^ expected_q_sec[v] ^ expected_q_sec[u ^ v]) != 0
    )
    e_min = [0] * 8
    for bit in range(7):
        e_min[h_cyc(1 << bit)] = 1 << bit
    e_min_defects_21 = sum(
        1 for u in range(1, 8) for v in range(u + 1, 8)
        if (e_min[u] ^ e_min[v] ^ e_min[u ^ v]) != 0
    )
    assert q_sec_defects_64 == 0 and e_min_defects_21 == 21

    # ASCII-Hex Differential across all 16 x 16 = 256 nibble pairs:
    def g_hex(nib: int) -> int:
        return 48 + nib + (7 if nib >= 10 else 0)

    residuals_seen: Set[int] = set()
    hex_pairs_checked = 0
    for v in range(16):
        iv = 1 if v >= 10 else 0
        gv = g_hex(v)
        rv = gv ^ v
        residuals_seen.add(rv)
        # Verify branchless nibble extractor ((b >> 6) * 9 + b) & 0x0F:
        assert ((((gv >> 6) * 9) + gv) & 0x0F) == v
        for w in range(16):
            iw = 1 if w >= 10 else 0
            gw = g_hex(w)
            rw = gw ^ w
            assert (gw - gv) == ((w - v) + 7 * (iw - iv))
            assert (gw ^ gv) == ((w ^ v) ^ rv ^ rw)
            hex_pairs_checked += 1

    assert hex_pairs_checked == 256
    assert residuals_seen == {0x30, 0x4B, 0x49, 0x4F}
    # Radix-boundary guard: 'G' (0x47) aliases raw formula to 0 alongside '0' (0x30) unless range-guarded:
    assert ((((0x47 >> 6) * 9) + 0x47) & 0x0F) == 0 == ((((0x30 >> 6) * 9) + 0x30) & 0x0F)

    # Odd-Word Case-Toggle Cocycle kappa(s_up, 6) in {0x00, 0x61, 0x2A, 0x34}:
    assert syn7_std(0x20) == 6
    e_std = [0 if s == 0 else (1 << (s - 1)) for s in range(8)]
    cocycle_6 = [e_std[s] ^ e_std[6] ^ e_std[s ^ 6] for s in range(8)]
    assert set(cocycle_6) == {0x00, 0x61, 0x2A, 0x34}

    def cor7_std(v7: int) -> int:
        s = syn7_std(v7)
        return (v7 & 0x7F) ^ e_std[s]

    # Check across all 26 single uppercase letters and odd-length words:
    letter_cocycles: Set[int] = set()
    for ch_code in LATIN_UPPER_CPS:
        c_shift = cor7_std(ch_code) ^ cor7_std(ch_code ^ 0x20)
        assert c_shift == cocycle_6[syn7_std(ch_code)]
        letter_cocycles.add(c_shift)
    assert letter_cocycles == {0x00, 0x61, 0x2A, 0x34}

    for word_up in ("CAT", "FANO", "SEVEN", "MATHS"):
        fold_up = 0
        fold_lo = 0
        for ch in word_up:
            fold_up ^= ord(ch)
            fold_lo ^= ord(ch.lower())
        if (len(word_up) & 1) == 1:
            assert (fold_up ^ fold_lo) == 0x20
            assert (cor7_std(fold_up) ^ cor7_std(fold_lo)) in {0x00, 0x61, 0x2A, 0x34}
        else:
            # SCOPE GUARD: Even-length full-word case flip cancels 0x20 ^ 0x20 == 0x00 in XOR fold:
            assert (fold_up ^ fold_lo) == 0x00

    return {
        "unique_linear_equivariant_q_sec_hex": [f"0x{x:02X}" for x in expected_q_sec],
        "q_sec_additivity_defects_of_64": q_sec_defects_64,
        "e_min_additivity_defects_of_21": e_min_defects_21,
        "d59_hex_differential_pairs": hex_pairs_checked,
        "d59_binary_residuals_hex": sorted(f"0x{x:02X}" for x in residuals_seen),
        "d19_case_cocycle_values_hex": sorted(f"0x{x:02X}" for x in set(cocycle_6)),
    }


# ============================================================================
# 4. Universal Reference-Pinned Augmentation Puncture onto I(G)^2
# ============================================================================

def pinned_sources(width, observations):
    """Original words consistent with nonempty (pin, codeword) observations.

    Position j is labelled j in a common binary chart of the given width.
    The codewords may vary with the pin. The source word must be the same.
    """
    if type(width) is not int or width <= 0 or width & (width - 1):
        raise ValueError("use one position per binary label")
    surviving = None
    for pin, code in observations:
        if (type(pin) is not int or not 0 <= pin < width or
                type(code) is not int or code < 0 or code.bit_length() > width):
            raise ValueError("pin or word outside the given chart")
        moment = 0
        for j in range(width):
            if code >> j & 1:
                moment ^= j
        if moment or bin(code).count("1") % 2:
            return ()
        # Odd sources remove one bit anywhere. Even sources remove
        # the pin and one more bit, possibly the pin itself.
        possible = {code ^ (1 << j) ^ mask
                    for j in range(width) for mask in (0, 1 << pin)}
        surviving = possible if surviving is None else surviving & possible
    if surviving is None:
        raise ValueError("supply at least one reading")
    return tuple(sorted(surviving))


def verify_augmentation_puncture_ig2() -> Dict[str, object]:
    """Check the projection f XOR puncture at every word and pin in ranks 3 and 4."""
    results: Dict[str, object] = {}
    for r_rank in (3, 4):
        g_order = 1 << r_rank
        ring_size = 1 << g_order  # 256 for r=3, 65,536 for r=4

        # Precompute total parity p(f) in F_2 and linear group moment m(f) in G = 0..(2^r - 1) via DP:
        p_arr = [0] * ring_size
        m_arr = [0] * ring_size
        bit_to_elem = {1 << x: x for x in range(g_order)}
        for f in range(1, ring_size):
            lsb = f & -f
            prev = f ^ lsb
            p_arr[f] = p_arr[prev] ^ 1
            m_arr[f] = m_arr[prev] ^ bit_to_elem[lsb]

        ig2_kernel_count = sum(1 for f in range(ring_size) if p_arr[f] == 0 and m_arr[f] == 0)
        assert ig2_kernel_count == (1 << (g_order - r_rank - 1))

        pairs_verified = 0
        max_puncture_wt = 0
        # Precompute P_{r0}(p_val, m_val) for all 2 * g_order states to check all ring_size * g_order pairs:
        for r0 in range(g_order):
            e_r0 = 1 << r0
            p_lut0 = [e_r0 ^ (1 << (r0 ^ m_val)) for m_val in range(g_order)]  # p(f) == 0
            p_lut1 = [1 << m_val for m_val in range(g_order)]  # p(f) == 1 -> r0 ^ m ^ r0 == m
            for pv in p_lut0 + p_lut1:
                wt = popcount16(pv)
                if wt > max_puncture_wt:
                    max_puncture_wt = wt
            for f in range(ring_size):
                p_f = p_arr[f]
                m_f = m_arr[f]
                punct = p_lut1[m_f] if p_f else p_lut0[m_f]
                c_proj = f ^ punct
                if p_arr[c_proj] != 0 or m_arr[c_proj] != 0:
                    raise AssertionError(f"I(G)^2 projection failed at r={r_rank}, r0={r0}, f={f}")
                pairs_verified += 1

        # At zero, an absent report allows more words than a reported
        # zero. The nonconstant pair distinguishes a different family.
        assert pinned_sources(g_order, [(0,0),(1,15)]) == (5,9)
        assert pinned_sources(g_order, [(0,0),(1,15),(2,0)]) == (5,)
        assert pinned_sources(g_order, [(j,0) for j in range(g_order)]) == (
            0, *(1 << j for j in range(g_order)))

        assert max_puncture_wt == 2
        results[f"F2_pow_{r_rank}"] = {
            "group_order": g_order,
            "group_ring_elements": ring_size,
            "ig2_code_dimension_size": ig2_kernel_count,
            "f_pin_pairs_verified": pairs_verified,
            "max_puncture_weight": max_puncture_wt,
        }

    return results


# ============================================================================
# 5. SI Case-Space Square, MathML3 UTF-8 Recovery & LingCode Readhead
# ============================================================================

def rx_4lane_step(state: Tuple[int, int, int, int], b: int) -> Tuple[int, int, int, int]:
    """Bijective 4-lane continuous readhead step `(F, L, S, R) -> (F', L', S', R')` on `(Z/256Z)^4`.
    Evaluation Order: Compute `f_next = f ^ b` and carry overlap `f & b` from pre-step `f` FIRST
    before updating `S` and `R`; using post-step `f_next & b` corrupts carry parity.
    For each known byte the previous state is unique since 11 * 163 == 1 (mod 256).
    With the byte unspecified, every final state admits 256 different predecessors.
    """
    f, l_lane, s_lane, r_lane = state
    b8 = b & 0xFF
    f_next = (f ^ b8) & 0xFF
    l_next = ((((l_lane << 1) | (l_lane >> 7)) & 0xFF) ^ b8) & 0xFF
    s_next = (s_lane + b8 + (f & b8)) & 0xFF
    r_next = (11 * (r_lane ^ f_next) + 7) & 0xFF
    return (f_next, l_next, s_next, r_next)


def rx_4lane_inv_step(next_state: Tuple[int, int, int, int], b: int) -> Tuple[int, int, int, int]:
    """Exact inverse of `rx_4lane_step` on `(Z/256Z)^4`."""
    f_next, l_next, s_next, r_next = next_state
    b8 = b & 0xFF
    f_prev = (f_next ^ b8) & 0xFF
    l_tmp = (l_next ^ b8) & 0xFF
    l_prev = ((l_tmp >> 1) | ((l_tmp & 1) << 7)) & 0xFF
    s_prev = (s_next - b8 - (f_prev & b8)) & 0xFF
    r_prev = (((163 * ((r_next - 7) & 0xFF)) & 0xFF) ^ f_next) & 0xFF
    return (f_prev, l_prev, s_prev, r_prev)


def three_byte_record(cp: int, drop: int = 9) -> Tuple[int, int, int]:
    """Prefix, seven low bits of the byte XOR and low-seven scalar syndrome."""
    a, b, c = chr(cp).encode("utf-8")
    return cp >> drop, (a ^ b ^ c) & 127, syn7_std(cp)


def recover_three_byte(prefix: int, folded: int, syndrome: int) -> int:
    """Inverse on attained records. The prefix is the scalar shifted right nine bits.

    In a block of 512, toggling the low six bits changes the last UTF-8
    byte. Toggling the next three changes the second byte. At unchanged
    byte XOR the only possible changes are generated by 0x41, 0x82, 0x104.
    They give independent syndrome changes 6, 2 and 3 in this bit convention.
    """
    base = prefix << 9
    if not (0x800 <= base < 0x10000) or 0xD800 <= base < 0xE000:
        raise ValueError("invalid three-byte scalar block")
    a, b, c = chr(base).encode("utf-8")
    low = folded ^ ((a ^ b ^ c) & 127)
    if not 0 <= low < 64 or not 0 <= syndrome < 8:
        raise ValueError("incompatible fold or syndrome")
    # The syndrome differences indexed by the three unknown bits are
    # 0,6,2,4,3,5,1,7. Invert this permutation on their common contact.
    high = (0, 6, 2, 4, 3, 5, 1, 7)[syndrome ^ syn7_std(low)]
    return base | (high << 6) | (low ^ high)


def byte_trace(raw, initial=(0, 0, 0, 0)):
    """State at each contact, including the actual start."""
    state = initial
    yield state
    for byte in raw:
        state = rx_4lane_step(state, byte)
        yield state


def _shadow_check(m):
    return tuple(parity8(m & mask) for mask in (0x4B,0x2D,0x17))


# Parities locate the displacement. Routing labels the displacement
# separately, so changing the order of the check rows cannot rename it.
_ROUTE = dict(zip((0,1,2,4,8,16,32,64), (0,1,2,4,7,3,5,6)))
_LEADERS = {_shadow_check(d):d for d in _ROUTE}


def _advance_shadow(s,r,d):
    s ^= d
    return s, (11*(r ^ s ^ (_ROUTE[d]<<4) ^ (d>>1))+7) % 128


def shadow_trace(raw):
    """Two seven-bit registers on the character branch, starting at zero."""
    s = r = 0
    for x in raw:
        if not 0 <= x < 128:
            raise ValueError("expected seven-bit character")
        s,r = _advance_shadow(s,r,_LEADERS[_shadow_check(x ^ s ^ r)])
        yield s,r


def shadow_sources():
    """Recover three characters given the endpoint (38,46) and twelve bits."""
    from itertools import permutations, product
    # Three flips are necessary to set three distinct bits. Test their
    # order against the second register without supplying the input word.
    recovered = {}
    for order in permutations((2,4,32)):
        s = r = 0
        choices = []
        for d in order:
            old_r = r
            s,r = _advance_shadow(s,r,d)
            # x XOR old_s XOR old_r XOR d = x XOR old_r XOR new_s.
            choices.append([x for x in range(128) if not any(_shadow_check(x^old_r^s))])
        if r != 46:
            continue
        for word in product(*choices):
            f,l,_,r = tuple(byte_trace(word))[-1]
            key = (f & 7, l, (r >> 2) & 1)
            if key in recovered:
                raise AssertionError("two sources at the same twelve bits")
            recovered[key] = bytes(word)
    return recovered


def order_experiment():
    """Recover permutations with a known prefix. Then allow repeated letters."""
    from itertools import combinations, permutations, product

    def runs(raw):
        return tuple(byte_trace(raw))

    def readings(words, start):
        for word in words:
            *_, (_, l, _, r) = byte_trace(word, start)
            yield l | (r << 8)

    def minima(values):
        # Every pair must be separated by some retained bit. Never mix
        # the start of one trial with the end of a different trial.
        differences = sorted({x ^ y for x,y in combinations(values,2)})
        for size in range((len(values)-1).bit_length(),17):
            masks = [sum(1 << i for i in subset) for subset in combinations(range(16),size)]
            good = [mask for mask in masks if all(mask & d for d in differences)]
            if good:
                return good
        raise ValueError("two orders agree even with all positions retained")

    cases = (b"bdpq",b"BDPQ")
    lower, upper = (tuple(permutations(s)) for s in cases)
    results = {}
    for words, name in ((lower,"lower"),(lower+upper,"either uniform case")):
        masks = {pre: minima(tuple(readings(words,runs(pre)[-1])))
                 for pre in (b"",b"b",b"dq",b"qd")}
        # Only the lowest three bits of F and R affect those bits of R.
        # A common initial L adds the same rotated XOR to every result.
        common, = set(masks[b""]) & set(masks[b"b"])
        assert common >> 8 < 8
        for f,r in product(range(8),repeat=2):
            assert len({common & x for x in readings(words,(f,0,0,r))}) == len(words)
        results[name] = dict(common=f"{common:04X}", prefixes={
            pre.decode() or "empty":dict(bits=bin(mm[0]).count("1"), choices=len(mm),
                                         example=f"{min(mm):04X}") for pre,mm in masks.items()})

    # These early marks are available before the final state. Keep the
    # actual word so that a repeated endpoint cannot erase its rival.
    bins = {}
    for alphabet in cases:
        for w in product(alphabet,repeat=6):
            path = runs(w)
            marks = tuple((f >> 1) & 1 for f,_,_,_ in path[1:3])
            bins.setdefault(path[-1],[]).append((bytes(w).decode(),marks))
    ties = [group for group in bins.values() if len(group)>1]
    assert all(len({marks for _,marks in g})==len(g) for g in ties)
    return dict(permutations=results, endpoints=len(bins), ties=ties)


def verify_si_case_space_mathml_and_lingcode_readhead() -> Dict[str, object]:
    """Check unit spacing, invisible operators, rotation and byte order."""
    def _fold_fhc(text: str) -> Tuple[int, int, int]:
        acc = 0
        for ch in text:
            acc ^= ord(ch) & 0x7F
        s = syn7_std(acc)
        cw = acc if s == 0 else (acc ^ (1 << (s - 1)))
        return (acc, s, cw)

    def _run_4lane(text: str) -> Tuple[int, int, int, int]:
        return tuple(byte_trace(text.encode("utf-8")))[-1]

    # 1. SI Case-vs-Space Commutative Square (`ms`, `Ms`, `m s`, `M s`):
    assert _fold_fhc("Ms") == _fold_fhc("m s") == (62, 6, 30)
    assert _fold_fhc("ms") == _fold_fhc("M s") == (30, 0, 30)
    assert _fold_fhc("1ms") == _fold_fhc("1 m s") == (47, 2, 45)
    assert _fold_fhc("1 ms") == (15, 4, 7)
    assert _run_4lane("Ms") != _run_4lane("m s")
    assert _run_4lane("ms") != _run_4lane("M s")

    # Verify exact 4-lane step invertibility across all 256 byte values:
    sample_state = (0x52, 0x2D, 0x34, 0x4B)
    for b_val in range(256):
        assert rx_4lane_inv_step(rx_4lane_step(sample_state, b_val), b_val) == sample_state
    predecessors = [rx_4lane_inv_step(sample_state, b) for b in range(256)]
    assert len(set(predecessors)) == 256
    assert all(rx_4lane_step(st, b) == sample_state for b, st in enumerate(predecessors))

    # 2. 3-byte UTF-8 MathML3 invisible operators `U+2061..2064` scalar recovery:
    count = 0
    for cp in range(0x800, 0x10000):
        if 0xD800 <= cp < 0xE000:
            continue
        actual = recover_three_byte(*three_byte_record(cp))
        if actual != cp:
            raise AssertionError(f"wrong scalar at U+{cp:04X}: {actual!r}")
        count += 1
    if count != 61440:
        raise AssertionError(f"incomplete scalar domain: {count}")
    inv_op_triples = {three_byte_record(cp) for cp in range(0x2060, 0x2070)}
    assert len(inv_op_triples) == 16
    # The original 16 examples never needed the syndrome.
    assert len({r[:2] for r in inv_op_triples}) == 16
    assert three_byte_record(0x2061, 7)[:2] == three_byte_record(0x2020, 7)[:2]
    assert three_byte_record(0x2061, 7)[2] != three_byte_record(0x2020, 7)[2]
    assert three_byte_record(0x2061, 10) == three_byte_record(0x22AA, 10)
    assert three_byte_record(0x2061) != three_byte_record(0x22AA)

    # Complementary words have the same differences and syndrome.
    # No two ASCII letters are complements. Supplying case here
    # would conceal a defect in the rotation calculation itself.
    ascii52 = [ord(c) for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"]
    rotation = [x ^ rotl7_word(x,1) for x in range(128)]
    letters = {rotation[x] for x in ascii52}
    assert len(letters) == len(ascii52)
    assert len(set(zip(rotation,map(syn7_std,range(128))))) == 64
    assert len({(d,bin(i).count("1")%2) for i,d in enumerate(rotation)}) == 128
    closed_52 = {(rotation[x], syn7_std(x), (x >> 5) & 1) for x in ascii52}

    # 4. Parity-zero case segmentation (`COSINE` unsplit vs `cosine -> cos | in | e`),
    #    `-ING ^ -ED == 'A'/'a'`, `X^i N^j OR` Boolean modulation, & `word!` vs `word?`:
    def _har_cuts(word: str) -> List[Tuple[str, int]]:
        out_segs: List[Tuple[str, int]] = []
        acc = 0
        buf: List[str] = []
        for ch in word:
            acc ^= ord(ch) & 0x7F
            buf.append(ch)
            if syn7_std(acc) == 0:
                out_segs.append(("".join(buf), acc))
                acc = 0
                buf = []
        if buf:
            out_segs.append(("".join(buf), acc))
        return out_segs

    assert _har_cuts("COSINE") == [("COSINE", 0x1D)]
    assert _har_cuts("cosine") == [("cos", 0x7F), ("in", 0x07), ("e", 0x65)]
    assert (_fold_fhc("ROUTING")[0] ^ _fold_fhc("ROUTED")[0]) == ord("A")
    assert (_fold_fhc("OR")[0] ^ _fold_fhc("NOR")[0]) == ord("N")
    assert (_fold_fhc("OR")[0] ^ _fold_fhc("XOR")[0]) == ord("X")
    assert syn7_std(_fold_fhc("stop!")[0]) == syn7_std(_fold_fhc("stop?")[0])
    assert _run_4lane("stop!") != _run_4lane("stop?")
    ipa = ("ˈkɑzmoʊs", "si oʊ ɛs ɛm oʊ ɛs")
    assert tuple(_run_4lane(t)[0] for t in ipa) == (0x3B,0x05)
    assert tuple(_fold_fhc(t)[0] for t in ipa) == (0x73,0x0C)
    assert tuple(shadow_trace(b"e t")) == tuple(shadow_trace(b".k?"))
    assert tuple(shadow_trace(b"&")) == ((64,7),)
    assert tuple(shadow_trace(b"et"))[-1] == (34,19)
    sources = shadow_sources()
    assert len(sources) == 4096
    assert sources[1,161,0] == b"e t" and sources[1,161,1] == b"Q|\x1c"

    # 5. Cross-script 16-codeword case-invariant center partition (`6 + 2 + 5 + 2 + 1 = 16`):
    ws_cws = {x for x in range(128) if syn7_std(x) == 0}
    lat_inv = {
        _fold_fhc(chr(up))[2]
        for up in LATIN_UPPER_CPS
        if _fold_fhc(chr(up))[2] == _fold_fhc(chr(up + 32))[2]
    }
    gr_inv = {
        _fold_fhc(chr(up))[2]
        for up in GREEK_UPPER_CPS
        if _fold_fhc(chr(up))[2] == _fold_fhc(chr(up + 32))[2]
    }
    assert len(gr_inv - lat_inv) == 6 and (gr_inv & lat_inv) == {0x61, 0x66} and len(lat_inv - gr_inv) == 5
    assert (gr_inv | lat_inv | {0x2A, 0x2D, 0x7F}) == ws_cws

    return {
        "si_ms_Ms_square_separated_by_4lane": True,
        "u2060_u206f_3byte_recovered": len(inv_op_triples),
        "three_byte_scalars_recovered": count,
        "predecessors_without_input_byte": len(set(predecessors)),
        "ascii_rotation_only": len(letters),
        "ascii_52_1bit_closure": len(closed_52),
        "cosine_har_segments": [seg for seg, _ in _har_cuts("cosine")],
        "sources_at_shadow_38_and_r_46": len(sources),
        "case_center_16_partition": [6, 2, 5, 2, 1],
    }


def verify_all() -> Dict[str, object]:
    t0 = time.perf_counter_ns()
    s1 = verify_utf8_homograph_and_carry_seams()
    s2 = verify_printable_affine_flat_and_prime7_lock()
    s3 = verify_qsec_emin_d59_and_d19()
    s4 = verify_augmentation_puncture_ig2()
    s5 = verify_si_case_space_mathml_and_lingcode_readhead()
    elapsed_ns = time.perf_counter_ns() - t0
    return {
        "demonstrator": "unicode_math_homograph_sanitizer",
        "elapsed_ns": elapsed_ns,
        "elapsed_ms": f"{elapsed_ns // 1_000_000}.{elapsed_ns % 1_000_000:06d}",
        "utf8_homograph_and_carry_seams": s1,
        "printable_a64_and_prime7_lock": s2,
        "qsec_vs_emin_d59_and_d19": s3,
        "augmentation_puncture_ig2": s4,
        "si_case_space_and_lingcode_readhead": s5,
        "all_verified": True,
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify UTF-8 homograph seams, A_64 prime-7 lock, q_sec, I(G)^2 puncture, SI case-space & LingCode readhead."
    )
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON verification report.")
    parser.add_argument("--orders", action="store_true",
                        help="Compare dq with qd, then try all six-letter strings in either case.")
    args = parser.parse_args(argv)
    if args.orders:
        print(json.dumps(order_experiment(), indent=2))
        return 0

    report = verify_all()
    if args.json:
        print(json.dumps(report, indent=2))
        return 0

    s1 = report["utf8_homograph_and_carry_seams"]
    s2 = report["printable_a64_and_prime7_lock"]
    s3 = report["qsec_vs_emin_d59_and_d19"]
    s4 = report["augmentation_puncture_ig2"]
    s5 = report["si_case_space_and_lingcode_readhead"]
    r3_cnt = s4["F2_pow_3"]["f_pin_pairs_verified"]  # type: ignore[index]
    r4_cnt = s4["F2_pow_4"]["f_pin_pairs_verified"]  # type: ignore[index]
    print("UTF-8 HOMOGRAPH SEAMS, A_64 LOCK, q_sec, I(G)^2 PUNCTURE & LINGCODE CASE-SPACE READHEAD")
    print("=" * 88)
    for symbol, row in s1["greek_spellings"].items():
        print(f"  U+{ord(symbol):04X}  raw {''.join(row['raw'])}  "
              f"Python {''.join(row['python'])}  casefold {''.join(row['casefold'])}")
    print("  Low seven bits 69: bit 0 gives", recover_spelling(low7=69, bit=0),
          "and bit 1 gives", recover_spelling(low7=69, bit=1))
    print("  One column may be wrong throughout:",
          shared_spellings([("Υ", None, 69, 0), ("1", None, 49, 0), ("A", None, 97, 1)]))
    print(
        f"1. Chiral UTF-8 & Homographs: 0x50 aliases={s1['low7_0x50_colliding_scalars']}, "
        f"{s1['distinct_utf8_epoch_journals']}/10 distinct 1B/B journals, case seam 41/9 exact"
    )
    print(
        f"2. Printable A_64 & Prime-7:  {s2['set_quads_count']} Set-Quads, 64/64 8x8 Latin, "
        f"64/64 L!=R & 7/7 lock (vs m=6 {s2['composite_m6_step1_self_locks_hex']} self-locks)"
    )
    print(
        f"3. Linear q_sec vs e_min:     q_sec defects={s3['q_sec_additivity_defects_of_64']}/64 "
        f"vs e_min={s3['e_min_additivity_defects_of_21']}/21; hex R={s3['d59_binary_residuals_hex']}, "
        f"case={s3['d19_case_cocycle_values_hex']}"
    )
    print(
        f"4. Pinned projections: r=3 ({r3_cnt} pairs), r=4 ({r4_cnt} pairs). "
        f"At pins 0,1 the codes 0,15 allow {pinned_sources(8, [(0,0),(1,15)])}. "
        f"Add zero at pin 2 and keep {pinned_sources(8, [(0,0),(1,15),(2,0)])}."
    )
    print(
        f"5. SI Case-Space & LingCode:  Ms/m s separated. Known byte inverts the state, "
        f"unknown byte admits {s5['predecessors_without_input_byte']} predecessors. "
        f"Three-byte scalars recovered={s5['three_byte_scalars_recovered']}, "
        f"U+206x={s5['u2060_u206f_3byte_recovered']}/16, rotation alone={s5['ascii_rotation_only']}/52, "
        f"cosine={s5['cosine_har_segments']}, centers={s5['case_center_16_partition']}. "
        f"At (38,46) twelve bits distinguish {s5['sources_at_shadow_38_and_r_46']} triples."
    )
    print("-" * 88)
    print(f"[PASS] All UTF-8 seam, A_64, linear-section, I(G)^2, SI case-space, and LingCode theorems verified in {report['elapsed_ms']} ms.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
