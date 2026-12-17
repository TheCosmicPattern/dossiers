#!/usr/bin/env python3
"""Standalone Zero-Dependency Verifier for `dossiers/org_constellation/ascii-hamming-silicon`.

Verifies in pure standard-library Python (3.9+):
  1. 7-Bit `0x7F` ASCII Operator, Datum & Numeral Involution Mirrors.
  2. Unique Cyclic-Equivariant Linear Section out of all 16^3 = 4096 linear [7,4,3] sections.
  3. Binary [7,4,3], [8,4,4] and quaternary [10,6,4] across decimal exclusions &
     Extended Hamming [8,4,4] Ternary Coset Sums (7696, 3600, 4080) via K = (-8)^4 = 4096.
  4. Multiply-Free GF(2^3) 3-Bit Coset Dot-Product Contraction (0 inner-loop multiplications),
     Chiral Coset Multiplier, ASCII `[ , ]` Closed Fano Line (`5 ^ 1 ^ 4 == 0`), and
     4-Qubit `256 = 136 + 120` Symplectic Pauli Boson-Fermion Split.

Architectural invariants documented inline:
  - Evaluation Order: Bucket activations by 3-bit coset BEFORE codebook scaling; evaluate
    `[7,4,3]` syndrome BEFORE reading chiral sign bit `p = syn - 1`.
  - Minimal Interface: `7` nonzero coset accumulators (`0` inner multiplies); `8` symplectic
    phase-space bits `(x_4, alpha_4)` partitioning `256 = 136 + 120`.
"""
from __future__ import annotations

import itertools
import json
from typing import Dict, List, Sequence, Set, Tuple

if not __debug__:
    raise SystemExit("This verifier requires assertions. Run without -O or PYTHONOPTIMIZE.")


def popcount(x: int) -> int:
    return bin(x).count("1")


def rot7(w: int) -> int:
    return ((w << 1) & 0x7F) | ((w >> 6) & 1)


def diff_m7(w: int) -> int:
    return w ^ rot7(w)


def syn8(b8: int) -> Tuple[int, int]:
    mom = 0
    for seat in range(8):
        if (b8 >> seat) & 1:
            mom ^= seat
    return (popcount(b8) & 1, mom)


def compatible_populations(k):
    """All loads behind k times the eight signed reports, with unordered decompositions.

    Counts in a decomposition refer to A, B, C, D in the residual transport proof.
    No contact order, clock or independence of contributors is assumed.
    """
    if type(k) is not int or k < 1:
        raise ValueError("positive integer multiplicity required")
    for j in range(k+1):
        for a in range(2*j+1):
            b = 2*j-a
            h = k-j
            loads = (a,k+a,k+a,h,k+b,k+b,b,h,h,h)
            ways = tuple((h,(a-c)//2,c,(b-c)//2)
                         for c in range(a%2, min(a,b)+1, 2))
            yield loads, ways


def recover_contributors(loads, carry):
    """Invert the full first binary carry total on exactly the reported family."""
    if (len(loads)!=10 or type(carry) is not int or carry<0 or
            any(type(n) is not int or n<0 for n in loads)):
        raise ValueError("nonnegative integer loads and carry required")
    a,b,h = loads[0],loads[6],loads[3]
    k = loads[1]-a
    if (k<1 or a+b+2*h!=2*k or
            tuple(loads)!=(a,k+a,k+a,h,k+b,k+b,b,h,h,h)):
        raise ValueError("outside the eight-report family")
    c = 2*(k+h)-carry-sum(n%2 for n in loads)//2
    if not 0<=c<=min(a,b) or (a-c)%2:
        raise ValueError("carry incompatible with the loads")
    return h,(a-c)//2,c,(b-c)//2


def column_carries(inputs, base):
    """Outgoing magnitudes, including every propagated column, low digit first."""
    values = tuple(inputs)
    if (type(base) is not int or base<2 or
            any(type(n) is not int or n<0 for n in values)):
        raise ValueError("integer base >= 2 and nonnegative integer loads required")
    carry = 0
    result = []
    while carry or any(values):
        carry = (carry+sum(n%base for n in values))//base
        result.append(carry)
        values = tuple(n//base for n in values)
    return tuple(result)


def recover_signed_incidence(observe, bound, *, signed=False):
    """Inverse on attainable profiles with every input and result in [-bound,bound].

    A missing measurement is never a zero. The instrument receives only
    the positive multiplier and width. Return nonzero net multiplicities.
    """
    if type(bound) is not int or bound<1:
        raise ValueError("positive integer magnitude bound required")
    def measurement(d,m):
        v = observe(d,m)
        if type(v) is not int or (v<0 and not signed):
            raise ValueError("integer measurements required, nonnegative for ordinary carries")
        return v
    negative = measurement(1,2*bound)
    answer = {}
    for q in range(bound,1,-1):
        def residual(d):
            m = 2*bound*q
            return measurement(d,m)-negative+sum(
                c*((n*d)//m + int(n<0)) for n,c in answer.items())
        at = residual(2*bound)
        right = residual(2*bound+1)
        if at:
            answer[q] = -at
        if right != at:
            answer[-q] = right-at
    answer[-1] = negative-sum(c for n,c in answer.items() if n<0)
    answer[1] = -sum(n*c for n,c in answer.items())
    return {n:c for n,c in answer.items() if c}


def substitution_carries(scale, base):
    """B + D minus C + C at each power of the base through the input digits."""
    if type(scale) is not int or scale<1 or type(base) is not int or base<2:
        raise ValueError("positive integer scale and integer base at least two required")
    width = base
    profile = {}
    while width <= 3*scale:
        r = scale%width
        x,y = 2*r//width,3*r//width
        profile[width] = (-x,2*x-y,2*x-y,0,2*x-y,2*x-y,-x,0,0,0)
        width *= base
    return profile


def verify_decimal_returns() -> Set[Tuple[int, ...]]:
    for k in range(1,10):
        solutions = dict(compatible_populations(k))
        assert len(solutions) == (k+1)**2
        refs = (9,2,7,4,3,5,1,8)
        for loads, decompositions in solutions.items():
            reports = tuple(sum(x if (i+t)%10 in (3,6,9) else -x
                                for i,x in enumerate(loads)) for t in refs)
            assert reports == tuple(k*r for r in (-4,-2,-4,-2,-6,-2,-2,-2))
            assert len(decompositions) == 1+min(loads[0],loads[6])//2
            for mask in range(1024):
                parity = sum(x for i,x in enumerate(loads) if mask >> i & 1) % 2
                flipped = sum(1-x%2 for i,x in enumerate(loads) if mask >> i & 1) % 2
                assert parity ^ flipped == popcount(mask)%2
    for h in range(2, 101):
        B = 3*h+1
        gap = set(range(B)) - {B*i//(B-3) for i in range(B-3)}
        assert gap == {h, 2*h, 3*h}
        reflected = {B-1-i for i in gap}
        assert gap & reflected == {h, 2*h}
        assert gap ^ reflected == {0, 3*h}
        # For each digit keep all the starts excluding it. The cyclic
        # displacement between such records determines the digit difference.
        excluded_at = {d: frozenset((d-g) % B for g in gap) for d in range(B)}
        assert len(set(excluded_at.values())) == B
        for d, starts in excluded_at.items():
            assert (sum(starts) + sum(gap)) % B == (3*d) % B
        if B == 10:
            # Contract each entire translated arrangement, complements included.
            def margins(omissions):
                return tuple(sum((i-s) % 10 in omissions for i in range(r,10,d))
                             for d in (1,2,5) for s in range(10) for r in range(d))
            same = [v for v in itertools.combinations(range(10),3) if margins(v)==margins(gap)]
            assert same == [(1,3,4), (1,8,9), (3,6,9)]
            assert [v for v in same if all((i+1)%10 not in v for i in v)] == [(3,6,9)]
            assert len({margins(set(range(10))-set(v)) for v in same}) == 1
            for start, direction in itertools.product(range(10), (1,-1)):
                records = set()
                for v in same:
                    shifts = [direction*(x-start) for x in v]
                    joint = set()
                    for z in shifts:
                        q,u = divmod(z,5)
                        assert (q+u)%2 == z%2
                        assert divmod(-z,5) == ((-q,0) if u==0 else (-q-1,5-u))
                        joint.add((q%2,u))
                    assert {(start+direction*(5*b+u))%10 for b,u in joint} == set(v)
                    assert sum(shifts)//5 == sum(z//5 for z in shifts)+sum(z%5 for z in shifts)//5
                    records.add(frozenset(joint))
                assert len(records)==3
            assert excluded_at[3] == {0, 4, 7} and excluded_at[6] == {0, 3, 7}
            assert len({tuple(d in {(g+s)%B for g in gap} for s in range(B))
                        for d in range(B)}) == 10
    for width, gaps, expected in ((9, {0,3,6}, 3), (20, {3,6,9,13,16,19}, 10),
                                  (20, {3,6,9}, 20)):
        assert len({frozenset((d-g) % width for g in gaps) for d in range(width)}) == expected
    slots = [10*i//7 for i in range(8)]
    assert [9]+slots[:-1]+[3,6] == [9,0,1,2,4,5,7,8,3,6]
    assert 999999-142857 == 857142
    jumps = [i for i in range(1,8) if slots[i]-slots[i-1]==2]
    assert [slots[i-1]+1 for i in jumps] == [3,6,9]
    z = sum(1<<i for i in jumps)
    assert syn8(z) == (1,1)
    assert (z ^ 2 ^ 254) == 84 and syn8(84) == (1,0)
    assert (z ^ 2) >> 1 == ord("H") ^ ord("X") ^ ord("E") == 8 ^ 93 == 85
    assert (z ^ 2 ^ 254) >> 1 == 42
    def syndrome(v):
        return syn8((v & 127) << 1)[1]
    assert [v for v in range(128) if syndrome(v)==4 and
            f"{v:07b}"==f"{v:07b}"[::-1]]==[8,34,93,119]
    assert [syndrome(v) for v in (66,67,35)]==[5,4,5]
    assert chr(0x3c2).upper()==chr(0x3c3).upper()==chr(0x3a3)
    from math import comb
    lower = list(range(0x3b1,0x3ca))
    upper = sorted({ord(chr(x).upper()) for x in lower})
    assert len(upper)==24
    for letters,want in ((lower,(17,294)), (lower+upper,(220,2324))):
        labels = list(map(syndrome,letters))
        triples = list(itertools.combinations(labels,3))
        same = sum(a==b==c for a,b,c in triples)
        zero = sum((a^b^c)==0 for a,b,c in triples)
        assert (same,zero)==want
        if letters==lower:
            assert sum((a^b^c)==0 and 0 in (a,b,c) for a,b,c in triples)==58
        weights = [sum(popcount(s&a)%2 for s in labels) for a in range(8)]
        assert 8*zero==sum((-1)**j*comb(w,j)*comb(len(labels)-w,3-j)
                           for w in weights for j in range(4))
    binary = {v for v in range(256) if syn8(v) == (0,0)}
    for v in binary:
        assert (v^255) in binary
        assert [syn8(v^(1<<i)) for i in range(1,8)] == [(1,i) for i in range(1,8)]
    assert 64*10 > 2**9
    for n in (10,11):
        words = [v for v in range(1,1<<n) if popcount(v)%2==0 and
                 all(sum((v>>i)&1 for i in range(n) if i&(1<<j))%2==0 for j in range(4))]
        assert len(words)+1 == 2**(n-5) and min(map(popcount, words)) == 4

    # Encode u+a*v by the integer u+2*v. Addition is XOR.
    times_a = (0,2,3,1)
    code = set()
    subfield = set()
    for free in itertools.product(range(4), repeat=6):
        b,c,d,e,p,q = free
        w = [0,b^c^e^p,b^d^e^times_a[p]^q,b,c^d^e^times_a[q],c,d,e,p,q]
        for value in w[1:8]:
            w[0] ^= value
        check = [0]*4
        for i, value in enumerate(w[:8]):
            for row, coefficient in enumerate((1,i&1,(i>>1)&1,i>>2)):
                if coefficient:
                    check[row] ^= value
        assert check == [0,p,times_a[p]^q,times_a[q]]
        assert tuple(w[i] for i in (3,5,6,7,8,9)) == free
        code.add(tuple(w))
        if max(w)<2:
            assert p==q==0
            subfield.add(sum(x<<i for i,x in enumerate(w)))
    assert len(code)==4096 and subfield==binary and len(binary)==16
    assert min(sum(x!=0 for x in w) for w in code if any(w)) == 4
    return code


def verify_all() -> Dict[str, object]:
    decimal_words = verify_decimal_returns()
    # 1. 7-bit 0x7F keyboard mirrors
    assert [chr(0x7F ^ ord(c)) for c in "QRPT"] == [".", "-", "/", "+"]
    assert [chr(0x7F ^ ord(c)) for c in "ABC"] == [">", "=", "<"]
    assert [chr(0x7F ^ ord(c)) for c in "0123456789"] == list("ONMLKJIHGF")
    assert chr(0x7F ^ ord("_")) == " " and chr(0x7F ^ ord("^")) == "!" and chr(0x7F ^ ord("%")) == "Z"

    # 2. Cyclic [7,4,3] code generated by g(x) = x^3 + x + 1 (0b1011)
    k_cyclic: Set[int] = {0}
    for k in range(4):
        g = (0b1011 << k) & 0x7F
        k_cyclic |= {c ^ g for c in list(k_cyclic)}
    assert len(k_cyclic) == 16 and 0x7F in k_cyclic

    dual_s = sorted(u for u in range(128) if all(popcount(u & c) % 2 == 0 for c in k_cyclic))
    assert len(dual_s) == 8
    h_rows = (dual_s[1], dual_s[2], dual_s[4])

    def h_cyc(w: int) -> int:
        return (popcount(w & h_rows[0]) & 1) | ((popcount(w & h_rows[1]) & 1) << 1) | ((popcount(w & h_rows[2]) & 1) << 2)

    by_syn: Dict[int, List[int]] = {u: [] for u in range(8)}
    for w in range(128):
        by_syn[h_cyc(w)].append(w)
    assert all(len(v) == 16 for v in by_syn.values())

    A_basis = {b: h_cyc(diff_m7(by_syn[b][0])) for b in (1, 2, 4)}

    def apply_A(u: int) -> int:
        return (A_basis[1] if u & 1 else 0) ^ (A_basis[2] if u & 2 else 0) ^ (A_basis[4] if u & 4 else 0)

    total_sections = 0
    equivariant_sections: List[Dict[int, int]] = []
    for w1 in by_syn[1]:
        mw1 = diff_m7(w1)
        for w2 in by_syn[2]:
            mw2 = diff_m7(w2)
            for w4 in by_syn[4]:
                total_sections += 1
                s_map = (0, w1, w2, w1 ^ w2, w4, w1 ^ w4, w2 ^ w4, w1 ^ w2 ^ w4)
                if mw1 == s_map[A_basis[1]] and mw2 == s_map[A_basis[2]] and diff_m7(w4) == s_map[A_basis[4]]:
                    assert all(diff_m7(s_map[u]) == s_map[apply_A(u)] for u in range(8))
                    equivariant_sections.append({u: s_map[u] for u in range(8)})
    assert total_sections == 4096 and len(equivariant_sections) == 1
    assert [h_cyc(1 << i) for i in range(7)] == [3,6,7,5,1,2,4]
    assert [apply_A(b) for b in (1,2,4)] == [3,6,7]
    def poly(w):
        m2 = diff_m7(diff_m7(w))
        return w ^ m2 ^ diff_m7(m2)
    kernel = [0]*16
    for j in range(16):
        for i in range(4):
            if (j>>i)&1:
                kernel[j] ^= 11<<i
    assert set(kernel) == k_cyclic
    assert [poly(11<<i) for i in range(4)] == [69,11,22,44]
    inverse = {poly(v):v for v in kernel}
    assert set(inverse)==k_cyclic
    sec = equivariant_sections[0]
    for w in range(128):
        assert w ^ inverse[poly(w)] == sec[h_cyc(w)]
    sections = set()
    for word in decimal_words:
        free = [word[i] for i in (3,5,6,7,8,9)]
        triple = tuple(sec[1<<i]^kernel[4*free[2*i]+free[2*i+1]] for i in range(3))
        assert [h_cyc(v) for v in triple] == [1,2,4]
        recovered = []
        for i,v in enumerate(triple):
            recovered.extend(divmod(kernel.index(v^sec[1<<i]),4))
        assert recovered==free
        sections.add(triple)
    assert len(sections) == total_sections
    q_sec_hex = [f"0x{equivariant_sections[0][u]:02X}" for u in range(8)]

    # 3. {3, 6, 9} cuts & [8,4,4] ternary coset sums (7696, 3600, 4080) via K = (-8)^4 = 4096
    attained_7_10 = {10 * x // 7 for x in range(7)}
    omitted_7_10 = sorted(set(range(10)) - attained_7_10)
    assert omitted_7_10 == [3, 6, 9]

    coset_sums: Dict[Tuple[int, int], int] = {}
    for b8 in range(256):
        k = syn8(b8)
        coset_sums[k] = coset_sums.get(k, 0) + (3 ** popcount(b8))
    K_844 = (-8) ** 4
    Wd = 256
    assert K_844 == 4096
    assert coset_sums[(0, 0)] == (Wd * (Wd + 1) + 14 * K_844) // 16 == 7696
    assert coset_sums[(0, 1)] == (Wd * (Wd + 1) - 2 * K_844) // 16 == 3600
    assert coset_sums[(1, 0)] == (Wd * (Wd - 1)) // 16 == 4080

    # 4. Multiply-free 3-bit coset dot-product contraction
    activations = [13, -7, 29, 4, -19, 8, 11, -3, 22, 5, -14, 17]
    tags_3bit = [3, 0, 5, 3, 7, 1, 5, 2, 7, 3, 0, 6]
    codebook = {0: 0.0, 1: -1.75, 2: -0.5, 3: 0.25, 4: 0.875, 5: 1.5, 6: 2.25, 7: 3.125}
    direct_dot = sum(x * codebook[t] for x, t in zip(activations, tags_3bit))
    buckets = {c: 0 for c in range(1, 8)}
    for x, t in zip(activations, tags_3bit):
        if t:
            buckets[t] += x
    coset_dot = sum(codebook[c] * buckets[c] for c in range(1, 8))
    assert direct_dot == coset_dot

    # 5. S_7 (5,040) column-permutation split: 30 F_2 kernels vs 840 rational Q projectors
    q8 = [tuple(4 * popcount(a & b) - popcount(a) * popcount(b) for b in range(8)) for a in range(8)]
    f2_duals: Set[frozenset] = set()
    q_projs: Set[Tuple[int, ...]] = set()
    for p in itertools.permutations(range(1, 8)):
        q_projs.add(tuple(q8[a][b] for i, a in enumerate(p) for b in p[i:]))
        r0 = sum((1 << idx) for idx, c in enumerate(p) if c & 1)
        r1 = sum((1 << idx) for idx, c in enumerate(p) if c & 2)
        r2 = sum((1 << idx) for idx, c in enumerate(p) if c & 4)
        f2_duals.add(frozenset((r0, r1, r2, r0 ^ r1, r0 ^ r2, r1 ^ r2, r0 ^ r1 ^ r2)))
    assert len(f2_duals) == 30 and len(q_projs) == 840

    # 6. ASCII `[` `,` `]` closed Fano line (`5 ^ 1 ^ 4 == 0`) & 4-qubit `256 = 136 + 120` Pauli split:
    h_std = (0x55, 0x66, 0x78)
    syn_delim = [
        (popcount((ord(ch) & 0x7F) & h_std[0]) & 1)
        | ((popcount((ord(ch) & 0x7F) & h_std[1]) & 1) << 1)
        | ((popcount((ord(ch) & 0x7F) & h_std[2]) & 1) << 2)
        for ch in "[,]"
    ]
    assert syn_delim == [5, 1, 4] and (syn_delim[0] ^ syn_delim[1] ^ syn_delim[2]) == 0
    pauli_boson = sum(1 for x in range(16) for a in range(16) if (popcount(x & a) & 1) == 0)
    pauli_fermi = 256 - pauli_boson
    assert (pauli_boson, pauli_fermi) == (136, 120)

    # 7. 1.000x (1B/B) self-pinned [8,4,4] stream bijection (0x9655330F) & chiral coset multiplication:
    # Evaluation Order: Form surface = whole ^ pin BEFORE [8,4,4] projection, and advance pin <- whole
    # AFTER emitting journal byte j8 whenever syn4 == 0 (otherwise all 16 codewords collapse to 0x00).
    # The next byte needs only the previous surface after resetting at a codeword.
    def cw8_from_info4(i4: int) -> int:
        out = 0
        for row_idx in range(4):
            if (i4 >> row_idx) & 1:
                out ^= (0x9655330F >> (8 * row_idx)) & 0xFF
        return out

    cw8_set = {cw8_from_info4(i4): i4 for i4 in range(16)}
    assert len(cw8_set) == 16
    syn4_map: Dict[int, Tuple[int, int]] = {}
    lead_for_syn4: Dict[int, int] = {0: 0}
    for pos in range(8):
        b_err = 1 << pos
        p_b, m_b = syn8(b_err)
        s4 = (p_b << 3) | m_b
        lead_for_syn4[s4] = b_err
    for s4_rem in range(16):
        if s4_rem not in lead_for_syn4:
            for i_pos in range(1, 8):
                cand = 1 | (1 << i_pos)
                p_c, m_c = syn8(cand)
                if ((p_c << 3) | m_c) == s4_rem:
                    lead_for_syn4[s4_rem] = cand
                    break
    assert len(lead_for_syn4) == 16
    for y8 in range(256):
        p_y, m_y = syn8(y8)
        s4_y = (p_y << 3) | m_y
        c_y = y8 ^ lead_for_syn4[s4_y]
        syn4_map[y8] = (cw8_set[c_y], s4_y)

    payload = [((37 * k + 91) ^ (k >> 1)) & 0xFF for k in range(128)]
    w_enc, p_enc = 0, 0
    journal: List[int] = []
    for b_in in payload:
        w_enc ^= b_in
        y_surf = w_enc ^ p_enc
        i4_y, s4_y = syn4_map[y_surf]
        journal.append((i4_y << 4) | s4_y)
        if s4_y == 0:
            p_enc = w_enc
    w_dec, p_dec = 0, 0
    recovered: List[int] = []
    for j_byte in journal:
        i4_j, s4_j = (j_byte >> 4) & 0xF, j_byte & 0xF
        y_rec = cw8_from_info4(i4_j) ^ lead_for_syn4[s4_j]
        w_next = y_rec ^ p_dec
        recovered.append(w_next ^ w_dec)
        w_dec = w_next
        if s4_j == 0:
            p_dec = w_dec
    assert len(journal) == len(payload) and recovered == payload
    def surface(j):
        return cw8_from_info4(j >> 4) ^ lead_for_syn4[j & 15]

    def byte_at(previous, current):
        return surface(current) ^ (surface(previous) if previous & 15 else 0)

    assert [byte_at(journal[i-1] if i else 0, j) for i,j in enumerate(journal)] == payload
    assert {surface(j) for j in range(256)} == set(range(256))
    # Every initial byte is reachable. Test every following byte, including
    # all 16 reset cases, against a fresh two-step encoding from zero.
    for prev in range(256):
        i, s = syn4_map[prev]
        pinned = prev if syn8(prev) == (0, 0) else 0
        for value in range(256):
            ii, ss = syn4_map[prev ^ value ^ pinned]
            assert byte_at(16*i+s, 16*ii+ss) == value
    assert len({byte_at(j,0) for j in range(256)}) == 241

    # Chiral 7-bit coset multiplication a * b == c_a*c_b + s_b*(c_a << p_b) + s_a*(b << p_a) on all 16,384 pairs:
    def chiral_decomp(m7: int) -> Tuple[int, int, int]:
        s7 = (
            (popcount(m7 & h_std[0]) & 1)
            | ((popcount(m7 & h_std[1]) & 1) << 1)
            | ((popcount(m7 & h_std[2]) & 1) << 2)
        )
        if s7 == 0:
            return m7, 0, 0
        p7 = s7 - 1
        c7 = m7 ^ (1 << p7)
        s_sign = 1 if ((m7 >> p7) & 1) else -1
        return c7, s_sign, p7

    decomp7 = [chiral_decomp(m7) for m7 in range(128)]
    for a7 in range(128):
        ca, sa, pa = decomp7[a7]
        for b7 in range(128):
            cb, sb, pb = decomp7[b7]
            assert a7 * b7 == ca * cb + sb * (ca << pb) + sa * (b7 << pa)

    # 8. GF(8) trace product, codeword changes and two-byte packing.
    # Evaluation Order: Evaluate (s, t) in GF(8) trace coordinates BEFORE bitwise AND contraction
    # (0 word rebuilds); inspect predecessor residual un = cur ^ prev BEFORE [8,4,4] syndrome check.
    def gf8_mul(u3: int, v3: int) -> int:
        res = 0
        for bit_i in range(3):
            if (v3 >> bit_i) & 1:
                res ^= u3 << bit_i
        for hi_b in (4, 3):
            if (res >> hi_b) & 1:
                res ^= 0b1011 << (hi_b - 3)
        return res & 0x7

    def gf8_sq(v3: int) -> int:
        v = v3 & 7
        return (v & 1) | ((v & 4) >> 1) | ((((v >> 1) ^ (v >> 2)) & 1) << 2)

    def rx_comp(s: int, t: int, a: int, u: int, v: int, b: int) -> int:
        s2, t2, u2, v2 = gf8_sq(s), gf8_sq(t), gf8_sq(u), gf8_sq(v)
        s4, t4, u4, v4 = gf8_sq(s2), gf8_sq(t2), gf8_sq(u2), gf8_sq(v2)
        return (
            (u if (a & 1) else 0)
            ^ (s if (b & 1) else 0)
            ^ gf8_mul(s2, v)
            ^ gf8_mul(t4, v2)
            ^ gf8_mul(s4, u4)
            ^ gf8_mul(t2, v4)
            ^ gf8_mul(t, u2)
        ) & 7

    trace_from_w7: List[Tuple[int, int, int]] = []
    w7_from_trace: Dict[Tuple[int, int, int], int] = {}
    for w7 in range(128):
        s_acc, t_acc, p_acc = 0, 0, 0
        p_el, q_el = 1, 1
        for j_seat in range(7):
            if (w7 >> j_seat) & 1:
                s_acc ^= p_el
                t_acc ^= q_el
                p_acc ^= 1
            p_el = gf8_mul(p_el, 2)
            q_el = gf8_mul(q_el, 5)
        coord = (s_acc, t_acc, p_acc)
        trace_from_w7.append(coord)
        w7_from_trace[coord] = w7
    assert len(w7_from_trace) == 128

    for u7 in range(128):
        su, tu, au = trace_from_w7[u7]
        for v7 in range(128):
            sv, tv, av = trace_from_w7[v7]
            sp = rx_comp(su, tu, au, sv, tv, av)
            tp = rx_comp(tu, su, au, tv, sv, av)
            ap = (au & av) ^ ((gf8_mul(su, tv) ^ gf8_mul(tu, sv)) & 1)
            assert w7_from_trace[(sp, tp, ap)] == (u7 & v7)

    nonzero_cw8 = [cw8_from_info4(i4) for i4 in range(1, 16)]
    # Same visible predecessor and arrival. Was a change intended?
    # Keep every allowed intended word and the error it would require.
    blind_changes = 0
    for prev_w, cur_w in itertools.product(cw8_set, repeat=2):
        assert syn8(cur_w) == syn8(prev_w)
        possible = {(goal, cur_w ^ goal) for goal in cw8_set if cur_w ^ goal in cw8_set}
        assert len(possible) == 16
        assert (cur_w, 0) in possible and (prev_w, cur_w ^ prev_w) in possible
        if prev_w != cur_w:
            blind_changes += 1
            assert cur_w ^ prev_w in nonzero_cw8
            assert {goal for goal, err in possible if err} == set(cw8_set) - {cur_w}
    assert blind_changes == 240

    def pext8(val: int, mask: int) -> int:
        out_b, bit_pos = 0, 0
        for idx_b in range(8):
            if (mask >> idx_b) & 1:
                out_b |= ((val >> idx_b) & 1) << bit_pos
                bit_pos += 1
        return out_b

    def pdep8(val: int, mask: int) -> int:
        out_b, bit_pos = 0, 0
        for idx_b in range(8):
            if (mask >> idx_b) & 1:
                out_b |= ((val >> bit_pos) & 1) << idx_b
                bit_pos += 1
        return out_b

    packed_only = [0]*256
    for x8 in range(256):
        for y8 in range(256):
            k8 = x8 ^ y8
            comp_k8 = (~k8) & 0xFF
            w_sh = popcount(comp_k8)
            packed8 = pext8(x8, comp_k8) | (pext8(x8, k8) << w_sh)
            assert 0 <= packed8 <= 255
            packed_only[packed8] += 1
            sh_rec = pdep8(packed8 & ((1 << w_sh) - 1), comp_k8)
            sx_rec = pdep8(packed8 >> w_sh, k8)
            assert (sh_rec ^ sx_rec) == x8 and (sh_rec ^ (k8 ^ sx_rec)) == y8
    assert set(packed_only) == {256}

    # 9. Co-Equal Reciprocal [7,4,3] Planes (A: 0b1011, B: 0b1101), Seating Reading Delta `rd`,
    #    and 7-Port Free-vs.-Conserved `77 / 140 / 168` Arbitrage (`792 / 1,232` Port Uniformity):
    k_recip_b: Set[int] = {0}
    for k_sh in range(4):
        gb = (0b1101 << k_sh) & 0x7F
        k_recip_b |= {c ^ gb for c in list(k_recip_b)}
    assert len(k_recip_b) == 16 and (k_cyclic & k_recip_b) == {0, 0x7F}

    keep_plane, swap_plane = 0, 0
    for mult_a in range(1, 7):
        for sh_b in range(7):
            mapped_a = {
                sum(((w >> i) & 1) << ((mult_a * i + sh_b) % 7) for i in range(7))
                for w in k_cyclic
            }
            if mapped_a == k_cyclic:
                keep_plane += 1
            elif mapped_a == k_recip_b:
                swap_plane += 1
            else:
                raise AssertionError("Unexpected affine image of cyclic [7,4,3]")
    assert (keep_plane, swap_plane) == (21, 21)

    alpha_cols = [1]
    for _ in range(6):
        nxt_c = alpha_cols[-1] << 1
        if nxt_c & 8:
            nxt_c ^= 0b1011
        alpha_cols.append(nxt_c)
    rd_zero_cnt, rd_five_cnt = 0, 0
    for w7 in range(128):
        syn_c = 0
        for i_s, col_c in enumerate(alpha_cols):
            if (w7 >> i_s) & 1:
                syn_c ^= col_c
        rev_c = (((syn_c >> 0) & 1) << 2) | (((syn_c >> 1) & 1) << 1) | ((syn_c >> 2) & 1)
        rd_val = syn_c ^ rev_c
        if rd_val == 0:
            rd_zero_cnt += 1
        elif rd_val == 0b101:
            rd_five_cnt += 1
        else:
            raise AssertionError(f"Unexpected rd={rd_val}")
    assert (rd_zero_cnt, rd_five_cnt) == (64, 64)

    lines_743 = [c for c in k_cyclic if popcount(c) == 3]
    quads_743 = [c for c in k_cyclic if popcount(c) == 4]
    assert len(lines_743) == 7 and len(quads_743) == 7

    def _gf2_rank(rows_m: Sequence[int]) -> int:
        basis: List[int] = []
        for r_v in rows_m:
            v = r_v
            for b_v in basis:
                if (v ^ b_v) < v:
                    v ^= b_v
            if v:
                basis.append(v)
                basis.sort(reverse=True)
        return len(basis)

    # Exact 14 parity-monitor columns in F_2^4 (free) and F_2^5 (conserved) over Fano columns h_1..h_7:
    h7_cols = list(range(1, 8))
    cols4 = [h | 0 for h in h7_cols] + [h | 8 for h in h7_cols]  # 14 columns in F_2^4: 7 with bit3=0, 7 with bit3=1
    cols5 = [h | 8 for h in h7_cols] + [h | 16 for h in h7_cols]  # 14 columns in F_2^5: sum of each 7-block has bit3/bit4 parity

    def _min_circuits(cols: Sequence[int], max_w: int) -> Set[int]:
        found: Set[int] = set()
        n_c = len(cols)
        for w_sz in range(1, max_w + 1):
            for comb in itertools.combinations(range(n_c), w_sz):
                mask = sum(1 << i for i in comb)
                if any((mask & f) == f for f in found):
                    continue
                xor_s = 0
                for i in comb:
                    xor_s ^= cols[i]
                if xor_s == 0:
                    found.add(mask)
        return found

    c_free = _min_circuits(cols4, 6)
    c_cons = _min_circuits(cols5, 6)
    inv_4 = len(c_free & c_cons)
    lost_odd = len(c_free - c_cons)
    gained_6 = len(c_cons - c_free)
    assert (inv_4, lost_odd, gained_6) == (77, 140, 168)

    all14_mask = (1 << 14) - 1
    suff_9 = [
        all14_mask ^ sum(1 << i_c for i_c in c5)
        for c5 in itertools.combinations(range(14), 5)
        if _gf2_rank([cols5[i_c] for i_c in c5]) == 5
    ]
    assert len(suff_9) == 1232
    freq_14 = [sum(1 for mask_9 in suff_9 if (mask_9 >> r_i) & 1) for r_i in range(14)]
    assert set(freq_14) == {792}

    return {
        "status": "PASS",
        "linear_sections_checked": total_sections,
        "unique_equivariant_743_section": q_sec_hex,
        "reciprocal_planes_42_split": [keep_plane, swap_plane],
        "seating_rd_zero_vs_five": [rd_zero_cnt, rd_five_cnt],
        "conservation_arbitrage_inv_lost_gained": [inv_4, lost_odd, gained_6],
        "port_uniform_9_families": [792, len(suff_9)],
        "s7_f2_kernels": len(f2_duals),
        "s7_rational_q_projectors": len(q_projs),
        "omitted_7_10_cuts": omitted_7_10,
        "hamming_844_ternary_coset_sums": {
            "code_coset_00": coset_sums[(0, 0)],
            "even_noncode_coset": coset_sums[(0, 1)],
            "odd_coset": coset_sums[(1, 0)],
        },
        "multiply_free_dot_exact_match": coset_dot,
        "pauli_4qubit_boson_fermion_split": [pauli_boson, pauli_fermi],
        "epoch_844_stream_bytes_verified": len(journal),
        "chiral_coset_products_verified": 16384,
        "non_reconstructing_gf8_trace_products": 16384,
        "codeword_changes_invisible_to_syndrome": blind_changes,
        "compatible_intended_words_with_unknown_change": len(possible),
        "previous_contexts_for_one_journal_byte": len({byte_at(j,0) for j in range(256)}),
        "byte_pairs_per_packed_byte_without_mask": packed_only[0],
        "pext8_orthogonal_pairs_verified": 65536,
    }


if __name__ == "__main__":
    print(json.dumps(verify_all(), indent=2))
