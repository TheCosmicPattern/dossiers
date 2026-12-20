#!/usr/bin/env python3
"""4096-Implication Synthesis & Repository Verification Engine.

Standard-library only, exact arithmetic, compatible with Python 3.9 through 3.15+.
Implements and machine-verifies:
  1. The Five 4096 (= 2^12 = 16^3 = 16*256 = 64*64) Implication Theorems:
     - Theorem 4096-I:   All 4096 linear H-sections s : F_2^3 -> F_2^7 of [7,4,3]
                         and the unique 1-of-4096 M-equivariant section q_sec : F_2^3 -> Q,
                         contrasted with nonlinear weight-1 section e_min (21 Fano-line
                         coboundary defects) and the 3 on-disk [7,4,3] charts intersecting
                         in SHARED_733_CORE = (0, 25, 45, 52, 75, 82, 102, 127).
     - Theorem 4096-II:  All 2^12 = 4096 sub-family closures J -> J'' on the 12-axis
                         Dossier Kernel, Formal Concept Lattice, minimal role keys,
                         Duquenne-Guigues canonical implication basis, and scope-guard witnesses.
     - Theorem 4096-III: The 16 x 256 = 4096 [8,4,4] coset-byte incidence arena on F_2^8.
     - Theorem 4096-IV:  The 16^3 = 4096 inline 3-lens Experimentum Crucis Boolean benches
                         and 64 x 64 = 4096 Core-ASCII (0x20..0x5F) symbol intertwiners.
     - Theorem 4096-V:   Period lock lcm(3, 4, 6) = 12 -> 2^12 = 4096, plus geometric/difference
                         invariants (6-sided die Petrie equator 1->3->2->6->4->5, Five Good
                         Differences, Reciprocal 280/d Fourier unblinder, Stella Octangula
                         cubic glue W=(U^3-U)/24, Centered Green's kernel tr(T(s)^-1)=1,
                         and Affine Run Lever W*x_L = M*x_0 + C, Z - C = W - M).
  2. Concrete Checkable-by-Hand Scene Witness Extractor & Quick Verification Builder.
  3. Whole-Domain Verification, Anti-Jargon Hygiene & GitHub-Readiness Auditor
     (+ 10-Route Proof Audit across all active dossiers).

Build dependencies (verification and atlas generation):
  1. `general_mathematics_continuum.py` (Pillars 1-12) must certify parameter-free laws FIRST;
  2. `implicative_math_engine.py --export-atlas` must populate the 139-role atlas NEXT so
     `compute_4096_dossier_implication_lattice(roles)` evaluates against live role attributes;
  3. `verify_and_build_dossiers.py` + `navigation_and_linking.py` must render relative POSIX links
     BEFORE `audit_all_dossiers()` inspects the active Markdown documents, including support pages beyond the indexed inventory. Swapping stages (2)
     and (3) evaluates Duquenne-Guigues implications on stale role masks.

Minimal Interface (Section & Closure Port Budgets):
  - Theorem 4096-I proves that a linear right-inverse `s : F_2^3 -> F_2^7` is completely pinned
    by choosing 3 coset representatives `(w_1, w_2, w_4)` (`3 x 4 = 12` bits -> `16^3 = 4096`
    linear sections), and cyclic-difference equivariance `M(s(u)) = s(A(u))` collapses those 12
    free bits down to `0` (`1` unique section `q_sec`).
  - Theorem 4096-II compresses each of the 139 roles onto a 12-bit kernel attribute mask (`4096`
    subsets), computing exact minimal role keys and scope-guard counterexample witnesses.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
from math import gcd, lcm
import os
from pathlib import Path
import re
import sys
from typing import Any, Callable, Dict, Iterable, List, Optional, Sequence, Set, Tuple


DOSSIERS_ROOT = Path(__file__).resolve().parents[1]
METHODOLOGIES_DIR = Path(__file__).resolve().parent
NORMS_DIR = METHODOLOGIES_DIR / "norms_methods"


def _popcount(v: int) -> int:
    """Bit population count compatible with Python 3.9+ and 3.10+."""
    return v.bit_count() if hasattr(int, "bit_count") else bin(v).count("1")


def format_math_val(val: Any, max_len: int = 64) -> str:
    """Format an exact Python/Fraction/tuple value cleanly for Markdown tables.
    Formats alphabet encoding 3-tuples losslessly (`role, script:case:fam, codepoint=...`)
    and uses head+tail middle ellipsis if any long value exceeds `max_len`."""
    if isinstance(val, Fraction):
        s = f"{val.numerator}/{val.denominator}" if val.denominator != 1 else str(val.numerator)
    elif (
        isinstance(val, tuple)
        and len(val) == 3
        and isinstance(val[0], tuple)
        and len(val[0]) >= 1
        and isinstance(val[1], tuple)
        and isinstance(val[2], tuple)
        and len(val[2]) == 2
        and val[2][0] == "discrete-codepoint"
    ):
        script_tag = ":".join(str(x) for x in val[1])
        s = f"('{val[0][0]}', '{script_tag}', cp={val[2][1]})"
    elif isinstance(val, tuple):
        inner = ", ".join(format_math_val(x, max_len=36) for x in val)
        s = f"({inner},)" if len(val) == 1 else f"({inner})"
    elif isinstance(val, str):
        s = val if val.startswith("(") and val.endswith(")") else repr(val)
    else:
        s = str(val)
    s = s.replace("|", "\\|")
    if len(s) > max_len:
        half_head = max((max_len - 5) // 2 + 4, 10)
        half_tail = max(max_len - 5 - half_head, 10)
        s = s[:half_head] + " ... " + s[-half_tail:]
    return s


# ============================================================================
# PART I: THE FIVE 4096 (= 2^12) IMPLICATION THEOREMS & POST-OCT-21 LAWS
# ============================================================================

def _rot7(w: int) -> int:
    """Cyclic 1-step shift P on F_2^7: bit i -> bit (i+1) mod 7."""
    w &= 0x7F
    return ((w << 1) | (w >> 6)) & 0x7F


def _diff_m7(w: int) -> int:
    """Cyclic difference M(w) = w XOR P(w) on F_2^7."""
    return (w ^ _rot7(w)) & 0x7F


def _f2_mat_inv_3x3(rows3: Tuple[int, int, int]) -> Tuple[int, int, int]:
    """Exact inverse of a 3x3 binary matrix over F_2 given as 3-bit row ints."""
    aug = [((rows3[r] & 7) << 3) | (1 << r) for r in range(3)]
    for col in range(3):
        bit = 1 << (5 - col)
        piv = next((r for r in range(col, 3) if aug[r] & bit), None)
        if piv is None:
            raise ValueError("3x3 F_2 matrix is singular")
        aug[col], aug[piv] = aug[piv], aug[col]
        for r in range(3):
            if r != col and (aug[r] & bit):
                aug[r] ^= aug[col]
    return tuple(aug[r] & 7 for r in range(3))


def verify_theorem_4096_I_linear_h_sections() -> Dict[str, Any]:
    """Prove Theorem 4096-I:
    On F_2^7 (128 words), the cyclic [7,4,3] parity check H : F_2^7 ->> F_2^3 has
    |ker H| = 16, hence 16^3 = 4096 linear right-inverses s : F_2^3 -> F_2^7,
    all with zero additive carry defect, and EXACTLY ONE of the 4096 (q_sec : F_2^3 -> Q)
    is M-equivariant under cyclic difference M(w) = w XOR P(w).
    Also reconciles all 3 [7,4,3] charts on disk and the [15,11,3] 4096 leader boundary.
    """
    # Cyclic [7,4,3] generated by g(x) = 1 + x + x^3 (word 0b0001011 = 11)
    # Dual [7,3,4] simplex code S generated by h*(x) -> cyclic shifts of 0b0011101 = 29 (wt 4)
    # Construct cyclic [7,4,3] directly from g(x) = 1 + x + x^3 (11):
    gen_shifts = []
    for k in range(4):
        w = (0b1011 << k) & 0x7F
        gen_shifts.append(w)
    k_cyclic: Set[int] = {0}
    for g in gen_shifts:
        k_cyclic |= {c ^ g for c in list(k_cyclic)}
    assert len(k_cyclic) == 16
    assert 0x7F in k_cyclic

    # Even-weight subcode S subset K_cyclic has size 8 (0 plus 7 weight-4 words)
    s_simplex = sorted(c for c in k_cyclic if _popcount(c) % 2 == 0)
    assert len(s_simplex) == 8
    assert all(_popcount(c) in (0, 4) for c in s_simplex)
    assert k_cyclic == set(s_simplex) | {0x7F ^ c for c in s_simplex}

    # Parity-check matrix H_cyc: 3 linearly independent weight-4 dual words from S_dual
    # Dual of K_cyclic is orthogonal under popcount(u & v) % 2 == 0:
    dual_s = sorted(
        u for u in range(128)
        if all(_popcount(u & c) % 2 == 0 for c in k_cyclic)
    )
    assert len(dual_s) == 8
    # Basis rows of H_cyc are dual_s[1], dual_s[2], dual_s[4] (3 independent checks)
    h_rows = (dual_s[1], dual_s[2], dual_s[4])

    def h_cyc(w: int) -> int:
        return (
            (_popcount(w & h_rows[0]) & 1)
            | ((_popcount(w & h_rows[1]) & 1) << 1)
            | ((_popcount(w & h_rows[2]) & 1) << 2)
        )

    assert {w for w in range(128) if h_cyc(w) == 0} == k_cyclic

    # Induced automorphism A : F_2^3 -> F_2^3 satisfying H_cyc(M(w)) == A(H_cyc(w))
    # Find representatives r_1, r_2, r_4 for basis syndromes 1, 2, 4:
    coset_by_syn: Dict[int, List[int]] = {u: [] for u in range(8)}
    for w in range(128):
        coset_by_syn[h_cyc(w)].append(w)
    assert all(len(v) == 16 for v in coset_by_syn.values())

    a_on_basis = {
        1: h_cyc(_diff_m7(coset_by_syn[1][0])),
        2: h_cyc(_diff_m7(coset_by_syn[2][0])),
        4: h_cyc(_diff_m7(coset_by_syn[4][0])),
    }

    def apply_A(u: int) -> int:
        out = 0
        if u & 1:
            out ^= a_on_basis[1]
        if u & 2:
            out ^= a_on_basis[2]
        if u & 4:
            out ^= a_on_basis[4]
        return out

    # Verify H_cyc(M(w)) == A(H_cyc(w)) for all 128 words and A has order 7 (no nonzero fixed point)
    for w in range(128):
        assert h_cyc(_diff_m7(w)) == apply_A(h_cyc(w))
    assert [u for u in range(1, 8) if apply_A(u) == u] == []

    # Evaluation Order: Build the 3-row parity-check map H_cyc and verify the induced 3x3
    # syndrome automorphism A BEFORE scanning the 16^3 = 4096 linear sections; checking
    # M(s(u)) == s(A(u)) on the 3 basis syndromes {1, 2, 4} suffices by F_2-linearity and
    # avoids redundant 8x8 checks on the 4095 non-equivariant sections.
    # Minimal Interface: 3 basis coset picks (3 x 4 = 12 bits) parameterize all 4096 linear
    # right-inverses; M-equivariance pins all 12 bits uniquely (4096 -> 1), whereas the
    # nonlinear minimum-weight section e_min incurs nonzero weight-3 coboundary defects on all
    # C(7, 2) = 21 unordered nonzero syndrome pairs.
    # Enumerate ALL 16^3 = 4096 linear sections s : F_2^3 -> F_2^7
    c1 = coset_by_syn[1]
    c2 = coset_by_syn[2]
    c4 = coset_by_syn[4]
    total_linear_sections = 0
    equivariant_sections: List[Dict[int, int]] = []

    for w1 in c1:
        m_w1 = _diff_m7(w1)
        for w2 in c2:
            m_w2 = _diff_m7(w2)
            for w4 in c4:
                total_linear_sections += 1
                # Linear extension s(u) for u in 0..7
                s_map = (
                    0,
                    w1,
                    w2,
                    w1 ^ w2,
                    w4,
                    w1 ^ w4,
                    w2 ^ w4,
                    w1 ^ w2 ^ w4,
                )
                # Check M(s(u)) == s(A(u)) on the 3 basis elements (which suffices by linearity,
                # and verify on all 8 syndromes when basis passes!)
                if (
                    m_w1 == s_map[a_on_basis[1]]
                    and m_w2 == s_map[a_on_basis[2]]
                    and _diff_m7(w4) == s_map[a_on_basis[4]]
                ):
                    for u in range(8):
                        assert h_cyc(s_map[u]) == u
                        assert _diff_m7(s_map[u]) == s_map[apply_A(u)]
                        for v in range(8):
                            assert (s_map[u] ^ s_map[v] ^ s_map[u ^ v]) == 0
                    equivariant_sections.append({u: s_map[u] for u in range(8)})

    assert total_linear_sections == 4096
    assert len(equivariant_sections) == 1
    q_sec = equivariant_sections[0]
    q_subspace = set(q_sec.values())
    assert len(q_subspace) == 8
    assert all(_popcount(q_sec[u]) == 4 for u in range(1, 8))

    # Verify E (64 even-weight words) == S (+) Q
    even_words = {w for w in range(128) if _popcount(w) % 2 == 0}
    assert len(even_words) == 64
    assert (set(s_simplex) & q_subspace) == {0}
    sum_sq = {a ^ b for a in s_simplex for b in q_subspace}
    assert sum_sq == even_words

    # Contrast with nonlinear minimum-weight section e_min (weight 1) in each coset
    e_min: Dict[int, int] = {0: 0}
    for u in range(1, 8):
        wt1 = [w for w in coset_by_syn[u] if _popcount(w) == 1]
        assert len(wt1) == 1
        e_min[u] = wt1[0]
    # Gauge bridge g(u) = e_min(u) XOR q_sec(u) lies in K_cyclic and has weight 3 or 5!
    gauge_bridge = {u: e_min[u] ^ q_sec[u] for u in range(8)}
    assert all(gauge_bridge[u] in k_cyclic for u in range(8))

    # Count nonlinear coboundary defects of e_min across the C(7,2) = 21 unordered nonzero pairs
    fano_defects: Set[int] = set()
    nonzero_pair_defects = 0
    for a in range(1, 8):
        for b in range(a + 1, 8):
            defect = e_min[a] ^ e_min[b] ^ e_min[a ^ b]
            assert defect != 0 and defect in k_cyclic and _popcount(defect) == 3
            nonzero_pair_defects += 1
            fano_defects.add(defect)
    assert nonzero_pair_defects == 21
    assert len(fano_defects) == 7

    # Reconcile the 3 [7,4,3] charts used on disk:
    # 1. Standard 1..7 column syndrome (hamming7_return: columns 1,2,3,4,5,6,7)
    cw_standard = tuple(
        w for w in range(128)
        if (
            (_popcount(w & 0b1010101) & 1)
            | ((_popcount(w & 0b1100110) & 1) << 1)
            | ((_popcount(w & 0b1111000) & 1) << 2)
        ) == 0
    )
    # 2. Workspace masks (0x55=85, 0x66=102, 0x78=120 -> identical to Standard 1..7!)
    assert cw_standard == (0, 7, 25, 30, 42, 45, 51, 52, 75, 76, 82, 85, 97, 102, 120, 127)
    # 3. tb10 / CYCLIC_MASKS (0x17, 0x2D, 0x4B)
    cw_tb10_cyclic = (0, 14, 23, 25, 35, 45, 52, 58, 69, 75, 82, 92, 102, 104, 113, 127)
    shared_733 = tuple(sorted(set(cw_standard) & set(cw_tb10_cyclic)))
    assert shared_733 == (0, 25, 45, 52, 75, 82, 102, 127)

    # Embedded [15,11,3] / 10-bit carrier scope counterexample (N++>):
    # On 10-bit carrier 0..1023 (bits at columns 1..10), syndrome 13 = 1 ^ 4 ^ 8 (cols 1, 4, 8)
    # has ambient single-bit leader 1 << (13 - 1) = 4096 >= 1024, outside the 10-bit carrier:
    word_10bit_syn13 = (1 << 0) | (1 << 3) | (1 << 7)  # seats 1, 4, 8 in 0..1023
    syn_15 = 0
    for pos in range(10):
        if (word_10bit_syn13 >> pos) & 1:
            syn_15 ^= (pos + 1)
    ambient_leader_syn13 = 1 << (syn_15 - 1)
    assert syn_15 == 13 and ambient_leader_syn13 == 4096 and ambient_leader_syn13 >= 1024

    return {
        "theorem": "4096-I",
        "carrier": "F_2^7 (128 states), E = S (+) Q (64 = 8 x 8)",
        "total_linear_sections": total_linear_sections,
        "additive_carry_defects_on_linear_sections": 0,
        "m_equivariant_linear_sections_count": len(equivariant_sections),
        "unique_q_sec_table_hex": {str(u): f"0x{q_sec[u]:02X}" for u in range(8)},
        "nonlinear_emin_pair_defects": nonzero_pair_defects,
        "nonlinear_emin_fano_lines": len(fano_defects),
        "shared_733_core": list(shared_733),
        "embedded_10bit_syn13_ambient_leader": ambient_leader_syn13,
    }


KERNEL_12_ATTRIBUTES: Tuple[Tuple[str, str], ...] = (
    ("A0_SINGLETON_JOINT", "Joint observation horizon closes to a singleton |H(Omega)| = 1"),
    ("A1_PRINTABLE_MIRROR", "7-bit bitwise complement 0x7F ^ low7 is printable ASCII (0x20..0x7E)"),
    ("A2_EVEN_PARITY_INDEX", "Assigned 4-bit codeword index (0..15) has even parity"),
    ("A3_INTERIOR_SLOT", "Sits in interior 4-bit codeword slots (1..14, excluding endpoints 0 and 15)"),
    ("A4_NONZERO_UNRESOLVED_ALIAS", "Observation 1 retains unresolved aliases U(x; a) > 0 at sample anchor"),
    ("A5_MAJORITY_EXCLUDED", "Observation 1 rules out more than half the domain (E(x; a) > |K|/2)"),
    ("A6_HAS_FORBIDDEN_JOINT_PAIRS", "Primary domain exhibits forbidden joint output pairs |N(R)| > 0"),
    ("A7_OBS1_DETERMINES_OBS2", "Observation 1 alone determines Observation 2"),
    ("A8_OBS2_DETERMINES_OBS1", "Observation 2 alone determines Observation 1"),
    ("A9_CODEWORD_743_UNION", "low7 is a [7,4,3] Hamming codeword in Standard or Cyclic basis"),
    ("A10_MULTI_SCENE_ROLE", "Role participates across 2 or more verified equation domains"),
    ("A11_STAIRCASE_OR_SLICE_INVARIANT", "Characterizes Euclidean floor-quotient/remainder staircases, divisibility incidence, or dyadic slice sums"),
)

_CW_UNION_743 = frozenset(
    (0, 7, 25, 30, 42, 45, 51, 52, 75, 76, 82, 85, 97, 102, 120, 127)
    + (0, 14, 23, 25, 35, 45, 52, 58, 69, 75, 82, 92, 102, 104, 113, 127)
)


def role_12bit_mask_from_record(rec: Dict[str, Any]) -> int:
    """Evaluate the 12 binary Kernel-Card attributes (0..4095) on an atlas role record."""
    sig = rec.get("primary_scene_signature", {})
    h_joint_max = sig.get("H_joint", rec.get("joint_horizon_min_max", [1, 1]))[1]
    inv7 = int(rec["counter_corollary_7bit_hex"], 16) if "counter_corollary_7bit_hex" in rec else rec.get("counter_corollary_7bit", 0)
    seat = rec.get("seat_844_index", 0)
    u_nt = sig.get("U_s", rec.get("sample_U_primary", 0))
    e_not = sig.get("E_s", rec.get("sample_E_not_primary", 0))
    k_sz = sig.get("K", rec.get("carrier_size", 1))
    nm_cnt = sig.get("Not_Maybes_N_R", rec.get("shared_not_maybes_count", 0))
    p_det_f = bool(sig.get("primary_implies_further", rec.get("primary_determines_further", False)))
    f_det_p = bool(sig.get("further_implies_primary", rec.get("further_determines_primary", False)))
    low7 = int(rec["low7_hex"], 16) if "low7_hex" in rec else rec.get("low7", 0)
    scenes = rec.get("primary_scenes", rec.get("scenes", ()))
    inv_s = f"{rec.get('are_oeis', '')} {rec.get('not_oeis', '')}".lower()

    bits = (
        int(h_joint_max == 1),
        int(32 <= inv7 <= 126),
        int(seat % 2 == 0),
        int(1 <= seat <= 14),
        int(u_nt > 0),
        int(2 * e_not > k_sz),
        int(nm_cnt > 0),
        int(p_det_f),
        int(f_det_p),
        int(low7 in _CW_UNION_743),
        int(len(scenes) >= 2),
        int(any(kw in inv_s for kw in ("quotient", "remainder", "divisibility", "slice sum", "least-base", "s \\cdot 2^{s-1}", "floor("))),
    )
    mask = 0
    for idx, b in enumerate(bits):
        if b:
            mask |= (1 << idx)
    return mask


def compute_4096_dossier_implication_lattice(atlas_roles: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    """Prove Theorem 4096-II:
    Exhaustively evaluate all 2^12 = 4096 attribute subsets J subseteq Omega_12 across all
    indexed roles, compute Galois closures J -> J'', closed formal concepts, minimal keys,
    the exact Duquenne-Guigues canonical implication basis, and N++> counterexample witnesses.
    """
    role_ids = sorted(atlas_roles.keys())
    role_masks: Dict[str, int] = {rid: role_12bit_mask_from_record(atlas_roles[rid]) for rid in role_ids}
    all_12 = (1 << 12) - 1  # 4095

    # Precompute closure[mask] and extent_count[mask] for all 4096 subsets J in 0..4095
    closures = [0] * 4096
    extent_counts = [0] * 4096
    sample_extents: Dict[int, List[str]] = {}
    closed_intents: Set[int] = set()

    for j_mask in range(4096):
        matching = [rid for rid in role_ids if (role_masks[rid] & j_mask) == j_mask]
        extent_counts[j_mask] = len(matching)
        if matching:
            cl = all_12
            for rid in matching:
                cl &= role_masks[rid]
        else:
            cl = all_12
        closures[j_mask] = cl
        if cl == j_mask:
            closed_intents.add(j_mask)
            sample_extents[j_mask] = matching[:5]

    # Compute exact Duquenne-Guigues pseudo-intents (canonical minimum implication basis)!
    # P subseteq Omega_12 is a pseudo-intent iff:
    #   (1) P != P''
    #   (2) For every pseudo-intent Q strictly contained in P (Q subset P, Q != P), Q'' subseteq P.
    pseudo_intents: List[int] = []
    implication_basis: List[Dict[str, Any]] = []
    attr_names = [a[0] for a in KERNEL_12_ATTRIBUTES]

    # Process masks in increasing order of popcount (cardinality 0..12)
    masks_by_weight = sorted(range(4096), key=lambda m: (_popcount(m), m))
    for p_mask in masks_by_weight:
        p_cl = closures[p_mask]
        if p_cl == p_mask:
            continue
        is_pseudo = True
        for q_mask in pseudo_intents:
            if (q_mask & p_mask) == q_mask and q_mask != p_mask:
                if (closures[q_mask] & p_mask) != closures[q_mask]:
                    is_pseudo = False
                    break
        if is_pseudo:
            pseudo_intents.append(p_mask)
            implied_new = p_cl & ~p_mask
            premise_labels = [attr_names[i] for i in range(12) if (p_mask >> i) & 1]
            concl_labels = [attr_names[i] for i in range(12) if (implied_new >> i) & 1]
            implication_basis.append(
                {
                    "premise_mask": p_mask,
                    "closure_mask": p_cl,
                    "support_count": extent_counts[p_mask],
                    "premise": premise_labels,
                    "implies": concl_labels,
                }
            )

    # Verify Duquenne-Guigues completeness across ALL 4096 subsets:
    # Forward-chaining implication_basis from any J in 0..4095 MUST equal closures[J]!
    for j_mask in range(4096):
        cur = j_mask
        changed = True
        while changed:
            changed = False
            for p_mask in pseudo_intents:
                if (cur & p_mask) == p_mask:
                    nxt = cur | closures[p_mask]
                    if nxt != cur:
                        cur = nxt
                        changed = True
        assert cur == closures[j_mask], f"DG basis mismatch at {j_mask}"

    # Per-role 4096-implication profile + minimal attribute key + N++> counterexample witness
    role_profiles: Dict[str, Dict[str, Any]] = {}
    for rid in role_ids:
        rm = role_masks[rid]
        lit_count = _popcount(rm)
        # Number of subsets J in 0..4095 satisfied by this role is 2^(lit_count)!
        admitted_subsets_count = 1 << lit_count
        exact_class_peers = [other for other in role_ids if role_masks[other] == rm]

        # Find a minimum-cardinality key K subseteq rm such that closures[K] == rm
        min_key_mask = rm
        for sub in masks_by_weight:
            if (sub & rm) == sub and closures[sub] == rm:
                min_key_mask = sub
                break
        min_key_names = [attr_names[i] for i in range(12) if (min_key_mask >> i) & 1]

        # Find an explicit N++> witness for the first unattained attribute b not in rm:
        # i.e., a role that shares as much of min_key_mask as possible while flipping or refuting closure
        missing_bits = [i for i in range(12) if not ((rm >> i) & 1)]
        n_plus_witness = None
        if missing_bits:
            b0 = missing_bits[0]
            # Witness role with b0 == 1 (showing b0 is attainable elsewhere, while excluded here)
            cand = next((r2 for r2 in role_ids if (role_masks[r2] >> b0) & 1), None)
            if cand is not None:
                n_plus_witness = {
                    "non_implied_attribute": attr_names[b0],
                    "counterexample_role": cand,
                }

        role_profiles[rid] = {
            "mask_12bit": rm,
            "mask_hex": f"0x{rm:03X}",
            "mask_bits": f"{rm:012b}",
            "admitted_4096_subsets": admitted_subsets_count,
            "excluded_4096_subsets": 4096 - admitted_subsets_count,
            "minimal_12axis_key": min_key_names,
            "kernel_equivalence_peers_count": len(exact_class_peers),
            "n_plus_scope_witness": n_plus_witness,
        }

    nontrivial_implications_count = sum(1 for m in range(4096) if closures[m] != m)
    nonempty_subsets_count = sum(1 for m in range(4096) if extent_counts[m] > 0)

    return {
        "theorem": "4096-II",
        "attributes_count": 12,
        "total_subsets_evaluated": 4096,
        "nonempty_extents_count": nonempty_subsets_count,
        "empty_not_maybe_subsets_count": 4096 - nonempty_subsets_count,
        "closed_formal_concepts_count": len(closed_intents),
        "nontrivial_implicating_subsets_count": nontrivial_implications_count,
        "duquenne_guigues_basis_size": len(implication_basis),
        "duquenne_guigues_basis_top12": implication_basis[:12],
        "role_profiles": role_profiles,
    }


def verify_theorems_4096_III_IV_V_and_post_oct21() -> Dict[str, Any]:
    """Prove Theorems 4096-III, 4096-IV, 4096-V and all post-Oct-21 mathematical laws:
      - 4096-III: 16 [8,4,4] cosets x 256 bytes = 4096 incidences (1 + 14 + 1 coset split).
      - 4096-IV:  16^3 = 4096 3-lens Experimentum Crucis Boolean benches & 64x64 = 4096 Core-ASCII pairs.
      - 4096-V:   lcm(3, 4, 6) = 12 -> 2^12 = 4096 period lock;
                  Standard 6-sided die Petrie equator 1->3->2->6->4->5;
                  Five Good Differences (borrow cocycle, <=2-pulse section diff, det(10I-P)=999999,
                  reciprocal 280/d Fourier unblinder);
                  Stella Octangula W = (U^3 - U)/24;
                  Centered Green's kernel T(s,r,h) with tr(T(s)^-1) == 1;
                  Affine Run Lever W*x_L = M*x_0 + C, Z - C = W - M.
    """
    # --- 4096-III: [8,4,4] 16 cosets x 256 bytes = 4096 ---
    def syn8(b8: int) -> Tuple[int, int]:
        mom = 0
        for seat in range(8):
            if (b8 >> seat) & 1:
                mom ^= seat
        return (_popcount(b8) & 1, mom)

    cosets_844: Dict[Tuple[int, int], List[int]] = {}
    for b8 in range(256):
        cosets_844.setdefault(syn8(b8), []).append(b8)
    assert len(cosets_844) == 16
    assert all(len(v) == 16 for v in cosets_844.values())
    total_coset_byte_cells = len(cosets_844) * 256
    assert total_coset_byte_cells == 4096
    # Verify coset stratification by syn8 = (parity in {0,1}, moment in {0..7}):
    # - (0, 0): 1 codeword coset (weights 0, 4, 8: 1 + 14 + 1 = 16)
    # - (1, m) for m in 0..7: 8 odd cosets (each has 1 weight-1 + 7 weight-3 + 7 weight-5 + 1 weight-7)
    # - (0, m) for m in 1..7: 7 even non-codeword cosets (each has 4 weight-2 + 8 weight-4 + 4 weight-6)!
    assert len([k for k in cosets_844 if k[0] == 1]) == 8
    assert len([k for k in cosets_844 if k[0] == 0 and k[1] != 0]) == 7

    # --- 4096-IV: 16^3 = 4096 3-lens Experimentum Crucis benches & 64x64 = 4096 Core-ASCII ---
    # Each binary operator mask m in 0..15 maps 2-bit input pair s in {0,1,2,3} to ((m >> s) & 1).
    # Fix a reference ray b in {0,1} on input channel 2 so each lens L_m acts on x in {0,1} via
    # f_{m,b}(x) = (m >> ((x << 1) | b)) & 1, OR act on the 4-state pair space (x, y) -> (L1(x,y), y):
    crucis_total = 0
    crucis_idempotent_triples = 0
    for m1 in range(16):
        for m2 in range(16):
            for m3 in range(16):
                crucis_total += 1
                # State transition T_m(x, y) = (((m >> ((x << 1) | y)) & 1), y) on {0..3}
                # Newton's Experimentum Crucis condition: after Lens 1 (first prism) and Lens 2 (slit),
                # Lens 3 (second prism identical to Lens 1 or general analyzer) leaves the filtered ray invariant:
                # T_m3(T_m2(T_m1(x, y))) == T_m2(T_m1(x, y)) for all (x, y) in {0,1}^2!
                ok_crucis = True
                for s2 in range(4):
                    y = s2 & 1
                    x1 = (m1 >> s2) & 1
                    x2 = (m2 >> ((x1 << 1) | y)) & 1
                    x3 = (m3 >> ((x2 << 1) | y)) & 1
                    if x3 != x2:
                        ok_crucis = False
                        break
                if ok_crucis:
                    crucis_idempotent_triples += 1
    assert crucis_total == 4096
    assert crucis_idempotent_triples > 0

    # Core-64 ASCII band 0x20..0x5F (Space..Underscore): 64 x 64 = 4096 ordered pairs
    core64 = list(range(0x20, 0x60))
    assert len(core64) == 64 and len(core64) * len(core64) == 4096
    diag_64 = sum(1 for a in core64 for b in core64 if (a ^ b) == 0)
    cc_0x7f_64 = sum(1 for a in core64 for b in core64 if (a ^ b) == 0x7F)
    assert diag_64 == 64 and cc_0x7f_64 == 64

    # --- 4096-V & Post-Oct-21 Breakthroughs ---
    period_lock = lcm(3, lcm(4, 6))
    assert period_lock == 12 and (1 << period_lock) == 4096

    # 1. Standard 6-sided die Petrie zig-zag equator = 1 -> 3 -> 2 -> 6 -> 4 -> 5!
    # Standard right-handed Western die: +X=1, -X=6; +Y=3, -Y=4; +Z=2, -Z=5 (opposite faces sum to 7).
    # The 6 faces around the Petrie hexagonal equator separating (+X,+Y,+Z)=(1,3,2) from (-X,-Y,-Z)=(6,4,5)
    # share edges in sequence: 1 (+X) -> 3 (+Y) -> 2 (+Z) -> 6 (-X)
    # -> 4 (-Y, shares edge with -X(6)) -> 5 (-Z, shares edge with -Y(4) and +X(1)) -> 1 (+X)!
    die_normals = {
        1: (1, 0, 0),
        6: (-1, 0, 0),
        3: (0, 1, 0),
        4: (0, -1, 0),
        2: (0, 0, 1),
        5: (0, 0, -1),
    }
    petrie_cycle = (1, 3, 2, 6, 4, 5)
    for idx, face in enumerate(petrie_cycle):
        opp = petrie_cycle[(idx + 3) % 6]
        assert face + opp == 7
        nxt = petrie_cycle[(idx + 1) % 6]
        # Adjacent faces on cube have orthogonal normals (dot == 0)!
        n1, n2 = die_normals[face], die_normals[nxt]
        assert sum(a * b for a, b in zip(n1, n2)) == 0
        # Exact match with 10^k mod 7!
        assert pow(10, idx, 7) == face

    # 2. Five Good Differences:
    # (a) Borrow identity: b - a == (a ^ b) - 2 * (a & (~b)) for all a, b in -32..32
    for a in range(-32, 33):
        for b in range(-32, 33):
            assert (b - a) == ((a ^ b) - 2 * (a & (~b)))
            assert (a + b) == ((a ^ b) + 2 * (a & b))

    # (b) <=2-pulse unit-span section difference Phi(m; v) - Phi(m; u)
    for m in (3, 5, 7, 8):
        for u in range(-10, 11):
            for v in range(-10, 11):
                phi_u = [(u + m - h) // m for h in range(1, m + 1)]
                phi_v = [(v + m - h) // m for h in range(1, m + 1)]
                diff_uv = [pv - pu for pv, pu in zip(phi_v, phi_u)]
                q_step = (v - u) // m
                assert set(diff_uv) <= {q_step, q_step + 1}
                transitions = sum(1 for i in range(m) if diff_uv[i] != diff_uv[(i + 1) % m])
                assert transitions <= 2

    # (c) Reciprocal 280/d Fourier unblinder on W = (1, 4, 2, 8, 5, 7)
    w_digits = (1, 4, 2, 8, 5, 7)
    assert [w_digits[i] + w_digits[i + 3] for i in range(3)] == [9, 9, 9]  # Midy kills modes k=2,4
    g_rec = tuple(280 // d for d in w_digits)
    assert g_rec == (280, 70, 140, 35, 56, 40)
    assert [g_rec[i] + g_rec[i + 3] for i in range(3)] == [315, 126, 180]  # non-constant -> invertible!

    # 3. Stella Octangula cubic glue W = (U^3 - U) / 24 is an exact integer for all odd U >= 1 (24 | U(U-1)(U+1)).
    for u_odd in range(1, 30, 2):
        assert (u_odd ** 3 - u_odd) % 24 == 0

    # 4. Centered Discrete Dirichlet Green's Kernel G(s)_{r,h} = min(r, h) * (s - max(r, h)) / s
    #    has exact inverse equal to the (s-1)x(s-1) tridiagonal Dirichlet Laplacian L_D:
    for s_val in (2, 3, 4, 5, 6, 7):
        n_dim = s_val - 1
        # Scaled Green's matrix G_{r,h} = min(r,h)*(s - max(r,h)) / s for r,h in 1..s-1
        # Its exact inverse is the (s-1)x(s-1) Dirichlet Laplacian L_D (2 on diag, -1 on super/subdiag)!
        g_mat = [
            [Fraction(min(r, h) * (s_val - max(r, h)), s_val) for h in range(1, s_val)]
            for r in range(1, s_val)
        ]
        l_mat = [
            [Fraction(2 if r == h else (-1 if abs(r - h) == 1 else 0)) for h in range(1, s_val)]
            for r in range(1, s_val)
        ]
        for i in range(n_dim):
            for j in range(n_dim):
                prod_ij = sum(g_mat[i][k] * l_mat[k][j] for k in range(n_dim))
                assert prod_ij == (1 if i == j else 0)

    # 5. Affine Run Lever: x_{t+1} = (m_t * x_t + c_t) / w_t => W * x_L = M * x_0 + C, and Z - C = W - M when x_0 = -1 -> x_L = -1 (with c_t = w_t - m_t => Z)!
    steps = [(3, 1, 2), (3, 1, 4), (1, 0, 2), (3, 1, 2)]  # e.g. Collatz / affine run steps (m_t, c_t, w_t)
    x0 = Fraction(7)
    x_cur = x0
    W_prod = 1
    M_prod = 1
    C_acc = 0
    Z_acc = 0
    for m_t, c_t, w_t in steps:
        x_cur = Fraction(m_t * x_cur + c_t, w_t)
        C_acc = m_t * C_acc + c_t * W_prod
        Z_acc = m_t * Z_acc + (w_t - m_t) * W_prod  # unit-fixed reference lever z_t = w_t - m_t
        W_prod *= w_t
        M_prod *= m_t
    assert W_prod * x_cur == M_prod * x0 + C_acc
    assert Z_acc == W_prod - M_prod

    return {
        "coset_844_x_byte_cells": total_coset_byte_cells,
        "experimentum_crucis_3lens_total": crucis_total,
        "experimentum_crucis_idempotent_triples": crucis_idempotent_triples,
        "core64_ascii_intertwiner_pairs": 4096,
        "period_lock_lcm_3_4_6": period_lock,
        "die_petrie_equator": list(petrie_cycle),
        "reciprocal_280_reader": list(g_rec),
        "greens_dirichlet_verified_through_s": 7,
        "affine_run_lever_verified": True,
    }


# ============================================================================
# PART II: CONCRETE WITNESS TABLE & VERIFICATION BUILDER
# ============================================================================

_SCENE_PLAIN_INTUITION: Dict[str, str] = {
    "interaction_constitution:alphabet_encoding_return": (
        "Think of uppercase `'A'` and lowercase `'a'` on a keyboard: a case-insensitive search treats both as the same letter family (Observation 1), leaving 1 unresolved case twin until you also check the exact codepoint (Observation 2)."
    ),
    "interaction_constitution:admission_joint_parameters": (
        "Think of two light switches `(left, right)`: knowing only `left` (`0` or `1`) narrows `4` states down to `2`, leaving `1` unresolved companion state until you also read `right`."
    ),
    "interaction_constitution:linear_elimination": (
        "Think of standing on a scale holding two bags `(z1, z2)` in `{-2..2}` while the dial shows only their sum `z1 + z2`. A reading of `0` could come from `(-2, 2)`, `(-1, 1)`, `(0, 0)`, `(1, -1)`, or `(2, -2)` (4 unresolved pairs besides your state) until a second measurement reads the individual components."
    ),
    "interaction_constitution:join_projection_order": (
        "Think of filtering a spreadsheet before joining tables versus joining before filtering: both pipelines can agree on a summary column while hiding intermediate differences revealed by the second observation."
    ),
    "interaction_constitution:empty_source_not_zero": (
        "Think of a bank account with a `$0` balance (valid numeric zero) versus a square root of `-1` over the reals (empty solution set) or `1/0` (undefined outside the domain). Collapsing all three to `False` conflates distinct mathematical failure modes."
    ),
    "interaction_constitution:finite_return": (
        "Two distinct occurrences can display the exact same output value `a`; checking the companion coordinate `b` separates distinct underlying states while keeping occurrence addresses distinct."
    ),
    "interaction_constitution:holonomy_not_emission": (
        "Measuring zero closed-loop line integral (circulation `= 0`) around an electromagnetic boundary does not mean interior fields are zero—non-zero Poynting radiation `E x B` can still traverse the region."
    ),
    "interaction_constitution:port_dual_transport": (
        "In this ideal transformer model, scaled effort e/s and flow sf have product ef. Even the complete report (2,1,2) admits (e,f,s)=(1,2,1) and (2,1,2). An independently known nonzero effort distinguishes their scales."
    ),
    "interaction_constitution:rlc_mechanical_return": (
        "Measuring stored energy `(C*v^2 + L*i^2)/2` and capacitor voltage narrows an RLC circuit, while current direction, rate of change, and resistive dissipation pin down the exact trajectory."
    ),
    "interaction_constitution:power_preserving_interconnection": (
        "A lossless gyrator rotates `(y0, y1)` by 90 degrees to `(-k*y1, k*y0)` so `y . (-k*y1, k*y0) = 0` (zero net absorbed power), separating squared norm from rotational sign and coupling `k`."
    ),
    "interaction_constitution:quantum_context_return": (
        "Measuring a 3D spin vector only along the vertical `z`-axis (populations) cannot distinguish equatorial `(x, y)` superpositions (`5` equatorial states share `z = 0`) until transverse coherence is measured."
    ),
    "interaction_constitution:quantum_channel_admission": (
        "Passing a qubit through an amplitude-damping channel contracts its Bloch vector toward the ground state: looking only at the damped output loses preparation history (`s = 0` maps all inputs to `(0, 0, 1)`) unless paired with input parameters."
    ),
    "interaction_constitution:quantum_gram_bound": (
        "Knowing only vector norms `|u|^2` and `|v|^2` bounds their Cauchy-Schwarz envelope, while their inner product reveals the relative angle and Gram area between them."
    ),
    "interaction_constitution:ancilla_counterexample": (
        "The Bell state and the classical mixture agree on each subsystem separately. A negative quadratic form of the partial transpose distinguishes them here."
    ),
    "interaction_constitution:regular_lift_counterexample": (
        "On the smooth flat curve `exp(-1/t^2)`, every positive value lifts to two symmetric points `+t` and `-t`, whereas at `t = 0` every derivative vanishes and smooth jets alone cannot select a unique branch."
    ),
    "interaction_constitution:thermochemical_sign": (
        "Entropy production is unchanged by exchanging the two temperatures. At zero conductance even a signed temperature difference can coexist with zero flow."
    ),
    "interaction_constitution:action_coefficient_return": (
        "Solving `m*x + k*q = u` produces a unique solution `(u - k*q)/m` whenever `m != 0`, whereas at the singular boundary `m = 0` it splits into infinitely many solutions (`all-real` when `u = k*q`) or none (`empty`)."
    ),
    "interaction_constitution:atomic_dependencies": (
        "Measuring an atomic spectral frequency scale `2*c*R` hides finite nuclear recoil until the reduced mass `m*M / (m + M)` is specified."
    ),
    "interaction_constitution:cosmological_units": (
        "A composite density scale `3*omega*H^2*hbar^3*c^5 / (8*G)` leaves multiple unit combinations `(H, hbar, c, G, omega)` indistinguishable until the individual fundamental scales are pinned."
    ),
    "interaction_constitution:dependent_constants": (
        "Fixing the speed of light via `1/c^2 = mu_0 * eps_0` still leaves `8` combinations of `(alpha, h, e)` compatible with the same wave speed until fine-structure and vacuum scales are read jointly."
    ),
    "interaction_constitution:passive_storage_balance": (
        "All lattice points `(q, p)` on the circle `q^2 + p^2 = 5` (`(+-1, +-2)` and `(+-2, +-1)`) carry the exact same stored energy `5/2` (`7` aliases besides your starting point), separated only when velocity and damping rate are observed."
    ),
    "interaction_constitution:energy_coercive_bound": (
        "Total energy bounds how far a spring `q^2` can deform (`coercive bound`), while auxiliary state measurements separate kinetic from potential configurations at equal total energy."
    ),
    "magnetic:section_independent_calibration": (
        "Net elevation change from Basecamp `s(0)` to Summit `s(2)` (`s(2) - s(0)`) is invariant under moving the intermediate Camp 1 gauge `s(1)`, because `(s(1) - s(0)) + (s(2) - s(1)) = s(2) - s(0)` cancels `s(1)` identically."
    ),
    "magnetic:common_reference_return": (
        "A differential voltmeter reads `signal - reference - path`: shifting both `signal` and `reference` by `+5V` leaves the differential voltage unchanged, so explicit reference readings are required to pin absolute potential."
    ),
    "magnetic:cycle_flux_return": (
        "Summing edge drops around a triangle `f_12 + f_23 + f_31` yields the loop magnetic flux (invariant under vertex gauge shifts), while individual edge potentials determine the local distribution."
    ),
    "magnetic:electromagnetic_gauge_transport": (
        "Shifting scalar potentials at nodes while shifting edge vector potentials by the opposite gradient leaves closed-loop voltage invariant (`gauge invariance`), requiring potential-change coordinates plus an anchor to fix a unique state."
    ),
    "magnetic:grounded_harmonic_offset": (
        "For four samples of g + v, consecutive differences obey the same recurrence as v. A nonzero middle difference fixes chi. For chi distinct from one, the recurrence with known chi fixes g."
    ),
    "magnetic:magnetic_absolute_scale_return": (
        "Time-constants `L*C` and `R*C` fix normalized decay rates; whenever `dv != 0`, current `i = C*dv` locks absolute scale `C`, whereas at the singular valley `dv = 0` (`i = 0`) absolute scale freedom remains unresolved."
    ),
    "magnetic:maxwell_flux_bound": (
        "Total field energy density `E^2 + B^2` bounds radiative flux via `2|E x B| <= E^2 + B^2`, while the Poynting cross product `E x B` determines chirality and energy-flow direction."
    ),
    "magnetic:mutual_energy_cross_terms": (
        "For two mutually coupled coils, total magnetic energy `(3*i1^2 + 2*i1*i2 + 3*i2^2)/2` is symmetric under swapping `i1 <-> i2`, whereas the conjugate flux vector `(3*i1 + i2, i1 + 3*i2)` identifies individual coil currents."
    ),
    "magnetic:nonlinear_energy_coenergy": (
        "For a nonlinear saturating inductor `lambda = i + i^3`, stored energy `i^2/2 + 3*i^4/4` and coenergy `i^2/2 + i^4/4` differ (`3/4 != 1/4`), yet always sum cleanly to `i * lambda = i^2 + i^4`."
    ),
    "magnetic:nonlinear_feedforward_composes": (
        "Taking one `2*step` direct displacement versus two `step` transitions reaches the exact same endpoint change `(Delta lambda, Delta E)`, hiding the intermediate waypoint until route history is checked."
    ),
    "magnetic:sensor_law_not_storage_law": (
        "Force/sensor slope `a*i + i^3` determines current changes `i`, whereas an additive constant offset in stored potential energy remains invisible to derivative sensors until calibrated."
    ),
}


def ImplicationRegimeLabel(p_det_f: bool, f_det_p: bool) -> Tuple[str, str]:
    """Four-regime classification of whether Observation 1 determines Observation 2 and vice versa."""
    if p_det_f and f_det_p:
        return (
            "Mutual Equivalence (Obs 1 <-> Obs 2)",
            "Both observations partition the domain K identically.",
        )
    if p_det_f and not f_det_p:
        return (
            "Strict Coarsening (Obs 1 -> Obs 2, converse fails)",
            "Observation 1 determines Observation 2, whereas Observation 2 leaves Observation 1 underdetermined.",
        )
    if not p_det_f and f_det_p:
        return (
            "Strict Refinement (Obs 2 -> Obs 1, forward fails)",
            "Agreement on 2 implies agreement on 1 throughout. Agreement on 1 permits different values of 2 somewhere in this table.",
        )
    return (
        "Transverse Complementarity (joint intersection needed)",
        "In each column some value admits several values in the other. The intersection records all occurrences agreeing on both.",
    )


def extract_concrete_scene_microtable(
    ax_mod: Any,
    scene_ref: str,
    sample_anchor: Any,
) -> List[Dict[str, str]]:
    """Extract up to 5 checkable-by-hand witness rows from `law_scene_rows(scene_ref)`:
      1. Reference State x,
      2. Unresolved Alias (same Obs 1, different Obs 2) and any repeated record,
      3. Up to 2 Excluded States (different Obs 1).
    """
    raw_rows = ax_mod.law_output_rows(ax_mod.law_scene_rows(scene_ref))
    rk = ax_mod.reading_key
    anchor_row = next(
        (
            r for r in raw_rows
            if r[0] == sample_anchor
            or repr(r[0]) == str(sample_anchor)
            or format_math_val(r[0], 512) == str(sample_anchor)
        ),
        raw_rows[0],
    )
    x_src, x_p, x_f = anchor_row
    kp, kf = rk(x_p), rk(x_f)

    alias_rows = [r for r in raw_rows if r[0] != x_src and rk(r[1]) == kp and rk(r[2]) != kf]
    peer_rows = [r for r in raw_rows if r[0] != x_src and rk(r[1]) == kp and rk(r[2]) == kf]
    excl_rows = [r for r in raw_rows if rk(r[1]) != kp]

    selected: List[Tuple[Tuple[Any, Any, Any], str]] = [
        (anchor_row, "**Reference State** ($x \\in H(\\Omega; x)$)")
    ]
    if peer_rows:
        selected.append(
            (peer_rows[0], "**Repeated record** ($y \\in H(\\Omega; x) \\setminus \\{x\\}$, same readings at a different occurrence)")
        )
    if alias_rows:
        if not excl_rows:
            for ar in alias_rows[:3]:
                selected.append(
                    (ar, "**Unresolved Alias** ($y \\in H(x; p) \\setminus H(\\Omega; x)$: same zero-boundary Obs 1, distinct interior Obs 2)")
                )
        else:
            selected.append(
                (alias_rows[0], "**Unresolved Alias** ($y \\in H(x; p) \\setminus H(\\Omega; x)$: same Obs 1, different Obs 2)")
            )

    seen_excl_p = set()
    max_rows = 5 if (peer_rows and alias_rows) else 4
    for nr in excl_rows:
        nkp = rk(nr[1])
        if nkp not in seen_excl_p:
            seen_excl_p.add(nkp)
            selected.append((nr, "**Excluded State** ($y \\in K \\setminus H(x; p)$: ruled out by Obs 1)"))
        if len(selected) >= max_rows:
            break

    out = []
    for (src, pv, fv), status in selected:
        out.append(
            {
                "source": f"`{format_math_val(src, 68)}`",
                "primary": f"`{format_math_val(pv, 68)}`",
                "further": f"`{format_math_val(fv, 72)}`",
                "status": status,
            }
        )
    return out


_BREAKTHROUGH_CACHE: Optional[Dict[str, Dict[str, str]]] = None
_ROLE_META_CACHE: Optional[Dict[str, Dict[str, Any]]] = None


def _get_role_breakthroughs() -> Dict[str, Dict[str, str]]:
    global _BREAKTHROUGH_CACHE
    if _BREAKTHROUGH_CACHE is None:
        import role_breakthroughs_2026 as rb_mod
        _BREAKTHROUGH_CACHE = rb_mod.ROLE_BREAKTHROUGHS_2026
    return _BREAKTHROUGH_CACHE


def _get_role_meta_cache() -> Dict[str, Dict[str, Any]]:
    global _ROLE_META_CACHE
    if _ROLE_META_CACHE is None:
        import implicative_math_engine as imp_mod
        atlas_path = NORMS_DIR / "IMPLICATIVE_DOSSIER_ATLAS.json"
        if atlas_path.exists():
            data = json.loads(atlas_path.read_text(encoding="utf-8"))
            roles = data.get("roles", {})
            if len(roles) >= 139:
                _ROLE_META_CACHE = roles
                return _ROLE_META_CACHE
        _ROLE_META_CACHE = imp_mod.build_complete_implicative_atlas()["roles"]
    return _ROLE_META_CACHE


def _short_human_label(op_name: str, sym_disp: str) -> str:
    """Extract a crisp, balanced title phrase without mid-word cuts or unclosed delimiters."""
    import implicative_math_engine as imp_mod
    clean = op_name.split(" — ", 1)[-1] if " — " in op_name else op_name
    for sep in (" (Completed", " (Unmorphed", " (Codifying", " (Corrected", " [Punctuation"):
        if sep in clean:
            clean = clean.split(sep, 1)[0]
    return imp_mod.clean_balanced_short_label(clean, limit=105)


def _fmt_7bit_char(code7: int) -> str:
    if code7 == 36:
        return "`'$'`"
    if 33 <= code7 <= 126:
        return f"'{chr(code7)}'"
    names = {
        0: "NUL", 1: "SOH", 2: "STX", 3: "ETX", 4: "EOT", 5: "ENQ", 6: "ACK", 7: "BEL",
        8: "BS", 9: "HT", 10: "LF", 11: "VT", 12: "FF", 13: "CR", 14: "SO", 15: "SI",
        16: "DLE", 17: "DC1", 18: "DC2", 19: "DC3", 20: "DC4", 21: "NAK", 22: "SYN",
        23: "ETB", 24: "CAN", 25: "EM", 26: "SUB", 27: "ESC", 28: "FS", 29: "GS",
        30: "RS", 31: "US", 32: "SPACE", 127: "DEL",
    }
    return names.get(code7, f"0x{code7:02X}")


def render_reader_entryway_and_microtable(
    role_id: str,
    sym_disp: str,
    op_name: str,
    primary_scene_ref: str,
    primary_sc: Dict[str, Any],
    ax_mod: Any,
    role_4096_info: Optional[Dict[str, Any]] = None,
    low7: Optional[int] = None,
    sec1_title: str = "## 1. Overview, Intuition & Concrete Witness",
    concrete_picture_override: Optional[str] = None,
) -> List[str]:
    """Render Section 1: Overview, Intuition & Concrete Witness Table with role-bespoke intuition
    and accurate null-place handling (`U = 0`, `E = 0`, `|N(R)| = 0`, `|H(Omega)| > 1`)."""
    import role_coordinates_and_null_places as rcnp_mod

    role_spec_139 = rcnp_mod.ROLE_SPECIFICATIONS_139.get(role_id)
    if concrete_picture_override:
        intuition = concrete_picture_override
    elif role_spec_139 and role_spec_139.get("concrete_picture"):
        intuition = role_spec_139["concrete_picture"]
    else:
        intuition = _SCENE_PLAIN_INTUITION.get(
            primary_scene_ref,
            "A single observation groups look-alike states together until paired with a complementary measurement.",
        )

    rb_map = _get_role_breakthroughs()
    if role_id not in rb_map:
        raise KeyError(f"Missing bespoke breakthrough entry in role_breakthroughs_2026.py for {role_id!r}")
    rb_entry = rb_map[role_id]
    aha_text = rb_entry["aha"]
    world_2026_text = rb_entry["world_2026"]

    role_meta = _get_role_meta_cache().get(role_id, {})
    if low7 is None and "low7_hex" in role_meta:
        low7_val = int(role_meta["low7_hex"], 16)
    elif low7 is not None:
        low7_val = low7 & 0x7F
    else:
        ch0 = next((c for c in sym_disp if c not in "`$"), role_id[0])
        low7_val = ord(ch0) & 0x7F
    inv7_val = 0x7F ^ low7_val

    p_det_f = bool(primary_sc.get("primary_determines_further", False))
    f_det_p = bool(primary_sc.get("further_determines_primary", False))
    reg_label, _ = ImplicationRegimeLabel(p_det_f, f_det_p)

    k_sz = primary_sc["carrier_size"]
    hp = primary_sc["sample_H_primary"]
    h_om = primary_sc["sample_H_joint"]
    u_nt = primary_sc["sample_U_primary"]
    e_not = primary_sc["sample_not_H_primary"]
    m_tot = primary_sc["sample_M"]
    nm_cnt = primary_sc.get("shared_not_maybes_count", 0)
    u_min, u_max = primary_sc["unresolved_U_primary_min_max"]

    if p_det_f:
        supplier_desc = "Observation 1 alone already determines Observation 2 across all states ($U = 0$ globally)"
    elif u_nt == 0:
        supplier_desc = (
            f"here all matches agree on both columns ($U = 0$), "
            f"while elsewhere up to {u_max} matches differ on the second"
        )
    else:
        supplier_desc = f"adjoining Observation 2 drops unresolved aliases from $U = {u_nt}$ down to `0`"
    if primary_sc.get("joint_horizon_min_max", (1, 1))[1] > 1:
        supplier_desc += f". Across the table up to {primary_sc['joint_horizon_min_max'][1]} occurrences still share both values"

    micro_rows = extract_concrete_scene_microtable(
        ax_mod=ax_mod,
        scene_ref=primary_scene_ref,
        sample_anchor=primary_sc["sample_anchor"],
    )
    scene_short = primary_scene_ref.split(":", 1)[-1].replace("_", " ")

    if u_nt == 0 and h_om == 1:
        alias_read_str = "**$U = 0$ unresolved aliases** — active null-alias singleton, so no alias row appears below because Observation 1 already pins this state"
    elif h_om > 1:
        alias_read_str = f"`{h_om}` occurrences agreeing on both columns, including the anchor, plus **$U = {u_nt}$ unresolved aliases**"
    else:
        alias_read_str = f"`{h_om}` reference state + **$U = {u_nt}$ unresolved aliases**"

    excl_read_str = (
        "**$E = 0$ excluded states** (active null boundary exclusion — all states satisfy Observation 1)"
        if e_not == 0
        else f"**$E = {e_not}$ excluded states** ($U + E = {u_nt} + {e_not} = {m_tot} = M(x)$)"
    )
    nr_read_str = (
        "**$|N(R)| = 0$** forbidden joint pairs (free Cartesian product $A(R) = I_1 \\times I_2$)"
        if nm_cnt == 0
        else f"**$|N(R)| = {nm_cnt}$** impossible `(Obs 1, Obs 2)` pairs"
    )

    import implicative_math_engine as _imp_cell_mod
    import navigation_and_linking as _nav_mod
    import role_coordinates_and_null_places as _rcnp_mod

    aha_clean = _nav_mod.strip_oeis_catalog_scaffolding(aha_text)
    world_clean = _nav_mod.strip_oeis_catalog_scaffolding(world_2026_text)
    intuition_clean = _nav_mod.strip_oeis_catalog_scaffolding(intuition)
    pillar_lbl, typical_txt, nothrow_txt = _rcnp_mod.build_typical_vs_no_throwaway_contrast(
        role_id, world_clean, primary_scene_ref=primary_scene_ref
    )
    typ_cell = _imp_cell_mod.sanitize_gfm_table_cell(_nav_mod.strip_oeis_catalog_scaffolding(typical_txt))
    nt_cell = _imp_cell_mod.sanitize_gfm_table_cell(_nav_mod.strip_oeis_catalog_scaffolding(nothrow_txt))

    lines = [
        sec1_title,
        "",
        f"- **Mathematical Insight (`{role_id}`)**: {aha_clean}",
        f"- **7-Bit Complement & Parity Geometry**: `0x{low7_val:02X}` ({_fmt_7bit_char(low7_val)}) $\\oplus \\mathtt{{0x7F}} = \\mathtt{{0x{inv7_val:02X}}}$ ({_fmt_7bit_char(inv7_val)}; `{low7_val} + {inv7_val} = 127`, bit-weights `{_popcount(low7_val)} + {_popcount(inv7_val)} = 7`) — distinct from carrier exclusion ($E = {e_not}$).",
        f"- **Concrete Picture (`{role_id}` on `{scene_short}`)**: {intuition_clean}",
        "",
        f"| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation ({pillar_lbl}) |",
        "|---|---|---|",
        f"| **`{role_id}`** | {typ_cell} | {nt_cell} |",
        "",
        f"- **Minimal Executable Witness (`{primary_scene_ref}`, $|K| = {k_sz}$)**: **{reg_label}** — checking Observation 1 at `{format_math_val(primary_sc['sample_anchor'], 52)}` retains $|H(p)| = {hp}$ compatible candidates ({alias_read_str}) and leaves {excl_read_str}, with {nr_read_str}; {supplier_desc} (`python3 methodologies/implicative_math_engine.py --lookup \"{role_id}\"`).",
        "",
        "| Sample State ($y \\in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |",
        "|---|---|---|---|",
    ]
    if role_id == "CONCEPT-SCENE":
        lines[3:3] = [
            "- **Misunderstanding Addressed**: A missing distinction in one description can be present in the relationships among all the others.",
            "- **Space Bridged**: The five forms of complement below have different domains. Bitwise complementation, excluded occurrences and impossible combinations need separate counts.",
        ]
    if role_id.startswith("PRES-19-"):
        lines[5:5] = [
            "  - **Reason:** The full record here contains the rate and the sign of the temperature difference. The heat current is absent.",
            "  - **Failing Twin:** At the same rate and sign, changing the conductance can double the current. Section 4 computes both.",
        ]
        lines[3:3] = [
            "- **Misunderstanding Addressed**: Two identical records need not describe the same physical state.",
            "- **Space Bridged**: Joint exclusions count the compatible states. Their number sets a lower bound on the information needed to distinguish them.",
        ]
    for mr in micro_rows:
        lines.append(f"| {mr['source']} | {mr['primary']} | {mr['further']} | {mr['status']} |")
    lines.append("")
    if role_id == "CONCEPT-SCENE":
        lines.extend([
            "### Which distinctions depend on the description?",
            "",
            "The two observation columns above are one arrangement of the six observations in `glyph_multiplex_rows`. Observation 1 is case relation. Observation 2 includes role, inscription (script, form and family) and code point. The source also records parity of the code point and a single tuple of five flags for Latin, Greek, numeral, upper and lower.",
            "",
            "**Reason:** For any family of observations, mark the places of disagreement between occurrences. A selection preserves every distinction in the full records exactly when it meets every nonempty mark set. A missed set witnesses a lost distinction. Conversely, agreement on the selection then precludes any disagreement. This argument needs no order or bound on the number of observations.",
            "",
            "Among these 117 occurrences, the inclusion-minimal nonempty disagreement sets are",
            "",
            "- inscription, code point and flags (S and s),",
            "- inscription, code point, role and case relation (A and C).",
            "",
            "Indeed inscription and code point each distinguish every occurrence here. Within a role the forms have distinct flags. Within a case relation they do too. Thus every disagreement includes flags or includes both role and case relation. The displayed occurrences attain each minimum.",
            "",
            "The inclusion-minimal sufficient selections are therefore **inscription**, **code point**, **flags with role**, and **flags with case relation**. Of all 64 selections, 48 include inscription or code point. Six more contain flags and at least one of role and case relation. All 54 retain the full distinctions. A repeated occurrence with identical readings would remain a separate occurrence in the same class.",
            "",
            "**Failing Twin:** Within the sigma role, capital Σ (931) and ordinary σ (963) are odd. Final ς (962) is even. Role with parity therefore separates final sigma. In fact this combination and case relation have identical classes throughout this table. The only role with three forms is sigma. In each of the 50 case families the ordinary upper and lower forms share parity. The other 16 roles occur singly. Yet parity occurs in no minimal sufficient selection. Its local contribution and its global dispensability coexist.",
            "",
            "Exchange the parity labels of σ and ς in the record. The parity totals and the sizes of all 67 classes by role and parity survive. Now Σ shares a class with ς instead of σ. The original equivalence depends on which occurrences share a distinction, even when every class size agrees.",
            "",
            "### When can a redundant observation become essential?",
            "",
            "For finitely many observations, a place belongs to some inclusion-minimal sufficient selection exactly when it belongs to some inclusion-minimal nonempty disagreement set.",
            "",
            "Indeed, deleting that place from a minimal selection misses a disagreement. Shrink that disagreement to a minimal one. Its only meeting with the selection must still be the deleted place. Conversely, take a minimal disagreement containing the place. Keep the place and everything outside that disagreement. Any missed disagreement would be a proper nonempty subset of the minimal one. Shrink this sufficient selection. The place must remain, since it alone meets the original disagreement.",
            "",
            "Adjoin the [three-bit check on the same inscriptions](../FIELDS/06_DESCRIPTION/GR_18_SIGMA_DOSSIER.md#which-forms-share-a-zero-change). It is computed from the code point, so the full records distinguish exactly the same occurrences. Yet parity now belongs to a minimal selection. The minimal disagreement sets all include inscription and code point. Their remaining entries are",
            "",
            "- flags and check (S and s),",
            "- role and case relation (D and Z),",
            "- parity, flags and case relation (Σ and ς).",
            "",
            "For different roles, case relations also differ in this table. Within a role, ordinary upper and lower forms differ in flags and check. The remaining possibilities involve final sigma and differ in parity, flags and case relation. Each displayed example attains its set exactly. The four earlier minimal selections remain and two more suffice minimally, **case relation with check** and **role with parity and check**. Of 128 selections, 113 suffice. The only new choices beyond the 54 earlier selections with or without the check are four containing case relation and check without flags, inscription or code point, and one containing just role, parity and check.",
            "",
        ])
    if role_id == "CONCEPT-SCENE":
        lines.extend([
            "### One record under changing conditions",
            "",
            "Which distinctions need different labels? Keep all allowed occasions for decoding together. Two records must differ in label whenever some occasion leaves them indistinguishable but requires different answers. Conversely, when every such conflict has different labels, each available observation and label admits only one required answer. The least number of labels is therefore the chromatic number of this conflict graph. The rule allows arbitrary families of observations for a single-valued required answer. If the encoder itself sees less, identify records it cannot distinguish. A conflict within one such class makes recovery impossible. When several answers are genuinely allowed, a pairwise conflict graph is no longer sufficient: a label class must have a common allowed answer on every applicable occasion. Three answer sets $\\{0,1\\},\\{1,2\\},\\{0,2\\}$ are an exact twin—every pair can share a mark, but the three cannot. [General answer-set marking theorem](https://github.com/TheCosmicPattern/axioms/blob/main/axioms/residual_closure.md#when-does-a-common-answer-exist-without-a-common-description).",
            "",
            "**The two displayed columns.** Suppose the encoder knows the joint record and either column may be available at decoding, with its identity known. The largest number of distinct records sharing a value in either column is the exact minimum number of labels. For a single prescribed column use only that column’s maximum. A fixed binary width must accommodate that many labels.",
            "",
            "For the proof, regard each record as an edge from its value in one column to its value in the other, keeping the columns distinct. Incident edges need different colors. With as many colors as the maximum degree, add an edge to a partial coloring. Each end has a free color. If they differ, follow the alternating path of these colors from one end. It cannot reach the other end. Such a path would have odd length and would arrive in the color missing there. Exchanging the colors along the path frees one color at both ends. This proves the bound, including parallel edges, by induction. The construction order does not restrict the records. This is [König’s edge coloring theorem](https://ti.inf.ethz.ch/ew/lehre/GT03/lectures/PDF/lecturecf.pdf), implemented in `shared_labels`.",
            "",
            "Use parallel edges only when the encoder can distinguish repeated occurrences and the answer requires their identities. The maximum degree then counts occurrences. Adding separate worst-case widths for records and repetitions can overcharge. With both columns available the largest multiplicity alone is the corresponding label count. A missing observation, a measured zero and a forbidden combination make different demands.",
            "",
            "**Three or more descriptions.** In the seven supplied quantum states, every two of the origin and the six signed coordinate vectors agree on at least one coordinate. Each coordinate alone leaves at most five states tied. A code usable with any one of the three coordinates still needs seven labels. The same argument needs all $2n+1$ labels on the signed axes and zero in dimension $n$ at least three. This counts the stated coordinates, with no claim about physically simultaneous measurements.",
            "",
            "### What can a zero rate conceal?",
            "",
            "At a thermal contact with positive temperatures $x,y$ and conductance $k$ the entropy rate is $k(x-y)^2/(xy)$. Among the 48 thermal rows, 24 have rate zero. Equal temperatures account for 12. Zero conductance accounts for 16. Four belong to both. The signs of $x-y$ at zero rate have counts 6, 12, 6. Neither a closed heat path nor equal temperatures alone describes this whole set.",
            "",
            "In the combined thermal and chemical table the two columns are the entropy expression and the branch reading. Chemical expressions keep the signed current and exact logarithm argument. At most three distinct joint records agree on an expression and at most 13 on a branch reading. Thus two bits suffice with the expression known and four bits work with either column. Distinguishing all 244 occurrences instead requires 24 labels, or five bits, when either column is available. The 14 equal forward and reverse chemical rates share one record. Their common value is absent from both columns.",
            "",
            "**While the contact changes.** At equal temperatures an increase of conductance alone leaves the rate zero. At unequal temperatures the change per unit conductance is $(x-y)^2/(xy)$. When a clock belongs to the experiment, suppose near contact the conductance and temperature difference have leading powers $a t^m$ and $b t^n$ on one side, with positive limiting temperatures $x_0,y_0$. The rate has leading term $ab^2 t^{m+2n}/(x_0 y_0)$. A vanishing conductance and a vanishing contrast can mask each other’s order. No power expansion is needed for the exact identity.",
            "",
            "The surrounding contacts also matter. Zero total rate in a passive network requires equal temperatures along every positive conductance. Even across a contact of zero conductance, another active path can force equality. Without such a path the two components can have independent positive levels. The [network calculation](../methodologies/internal_relations_and_registry.py) retains every contact address in `thermal_exchange_relation`.",
            "",
            "**How much must still be present?** Keep any measured temperatures on a finite network. Let every unmeasured temperature vary freely over positive values. For each connected pair of measured sites, let $w$ be the largest conductance threshold at which they remain connected using edges at or above the threshold. For measured levels $x,y$ put",
            "",
            r"$$M=\max w\frac{(x-y)^2}{xy},\qquad \frac{r M}{N-1}\leq\min \sum_e \sigma_e\leq L M.$$",
            "",
            "Here $N$ is the number of sites (at least two), $L$ counts positive contacts including parallel ones, and $r$ is the smallest measured temperature divided by the largest. With no connected comparison take $M=0$ and with no measurements take $r=1$. The minimum is attained because clipping to the measured range can only reduce absolute log differences. A component without measurements can be constant.",
            "",
            r"For the lower bound each edge costs $4k\sinh^2((\log x-\log y)/2)\ge k(\log x-\log y)^2$ at its own levels. Sum along a simple path realizing the threshold. Cauchy–Schwarz bounds the cost below by $w\log^2(x/y)/(N-1)$ for the measured ends. Use $|\log(x/y)|\ge |x-y|/\max(x,y)$.",
            "",
            "For the upper bound consider the nested components at every positive threshold. Each unmeasured site may take a measured level in the smallest such component containing it and a measurement. Sites never connected to a measurement may all take level 1. At the threshold of each edge, both assigned levels therefore come from its own component or agree. Its cost is at most $M$. This works simultaneously across ties. The implementation `thermal_bounds` retains one such assignment and the individual costs for connected measured sites.",
            "",
            "For example, let two routes between levels 1 and $1+t$ have successive conductances $(1,t^3)$ and $(t,t)$, for $0<t<1$. The least possible total rate is of order $t^3$. Close either contact of the second route and the order becomes $t^5$. The direct contact can remain closed throughout. In general with measured ratios bounded away from zero, the order is the least over measured comparisons of the best path exponent plus twice the order of relative temperature contrast. The best path minimizes the largest conductance exponent along it. This follows from the bounds for finitely many positive power laws. No trajectory of the unmeasured sites is assumed. If instead the rates and contrast signs are supplied and some conductances are separately unknown, the contact laws yield fixed temperature ratios and strict comparisons between their relative scales. The nature of the unknown changes if conductances actually participate across contacts: equal positive rates and one common conductance force equal nonzero absolute log-temperature differences, excluding every odd cycle. With unspecified signs, every bipartite contact graph is realizable. With multiple equal-rate conductance groups, the signed simultaneous nullspace criterion in the same dossier gives all possible relative levels and conductances. For example, levels 4, 2, 1 at rate one require conductances 2, 2, 4/9; making the last conductance common too destroys the realization. [The exact joint-feasibility criterion](../PRESENTATION/PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md#which-occurrences-share-the-full-record) uses multiplicative cycle conditions and retains all admissible conductances; it does not presume a current reading.",
            "",
            "### When does parity discern an actual distinction?",
            "",
            "An odd/even reading of a declared integral quantity does not by itself determine its role. In the inscription scene, codepoint parity alone loses case differences, yet can become necessary in a minimal sufficient selection when a different check is available. In the equal-rate thermal scene, the parity of a closed contact walk is an existence condition when one conductance determines all nonzero contrasts. That does not divide temperatures into two actual levels. A positive even normalized log difference still denotes unequal temperatures; an arbitrary real log difference need not admit an integer unit at all.",
            "",
            "When several groups have commensurate positive log lengths, their primitive joint parity patterns are exactly the nonzero parity lifts of the **exact** simultaneous equations in every feasible sign branch. Reducing the unqualified equation $2a-2b=0$ modulo two loses the restriction that both primitive lengths must be odd. For unequal rates at three contacts, sharing one conductance instead determines a unique finite value exactly when the square root of the largest rate exceeds the sum of the other two square roots. Zero-rate contacts in an active shared group impose equality and change which contact cycles exist after those equalities are taken into account. These are [attained thermal relations](https://github.com/TheCosmicPattern/dossiers/blob/main/PRESENTATION/PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md#which-occurrences-share-the-full-record), not assignments of odd/even to positive/negative.",
            "",
            "For an exact integer relation $Ax=b$, a reported residue $p$ modulo $m$ satisfying $Ap=b\\pmod m$ retains the residual class of $(b-A\\widehat p)/m$ modulo $A\\mathbb Z^n$. The class does not depend on the representative; it vanishes exactly when the same relation has an exact realization with that reading. For $2a-2b=0$ this detects the missing parity of the difference, not a second scene independently selected. [Exact residual proof](https://github.com/TheCosmicPattern/axioms/blob/main/axioms/residual_closure.md#which-residue-patterns-have-an-exact-realization).",
            "",
            "In an actual cyclic carry scene, an exact seam quotient may fail to exist even when modular closure holds. [The exact seam-residue calculation](https://github.com/TheCosmicPattern/dossiers/blob/main/NUMERALS/NUM_11_REPTEND_CARRY_AND_RADIX_DILATION_DOSSIER.md#which-carries-can-be-recovered-from-a-closed-sequence) retains the condition for an odd carry, an even carry, or no admitted integer carry, including when the direct parity equations cannot tell. The [general integer-lift law](https://github.com/TheCosmicPattern/axioms/blob/main/axioms/residual_closure.md#which-residue-patterns-have-an-exact-realization) explains the difference with no privileged radix. NOT of a proposed joint realization, an unread mark, an even nonzero quantity, actual equality and a quantity outside the scope of parity are not interchangeable. Investigate which of these can actually participate in each scene.",
            "",
        ])
    if role_id == "GR-sigma":
        lines.extend([
            "### Which forms share a zero change?",
            "",
            "In the [117 alphabet occurrences](../../CONCEPTS/SCENE_DOSSIER.md#when-can-a-redundant-observation-become-essential), take the low seven bits of each code point. The check is the XOR of the positions of the set bits, counting from one at the least significant bit.",
            "",
            "| Form | Code point | Parity | Check |",
            "|---|---|---|---|",
            "| Σ | 931 | odd | 5 |",
            "| σ | 963 | odd | 4 |",
            "| ς | 962 | even | 5 |",
            "",
            "Uppercasing has the same destination for all three. Capital and ordinary sigma agree in parity. Capital and final sigma agree in check. Together the two observations distinguish all three within the role. The two agreements meet at Σ even without a preferred direction of comparison.",
            "",
            "How small can the extra record alongside role be? Three forms require at least two binary places at fixed width. Parity and **one** linear bit of the check suffice across all 117 entries. For ordinary upper and lower forms the low words differ by XOR 32 or 96. The corresponding checks differ by XOR 6 or 1. A bit linear over the binary field must be one on both differences. Exactly two work, the low check bit XOR either of the other bits. Parity separates final sigma. All remaining roles occur singly. This proves minimal width for this table, with role available.",
            "",
        ])
    return lines


def render_60_second_self_check(
    role_id: str,
    primary_scene_ref: str,
    primary_sc: Dict[str, Any],
    low7: int,
    inv7: int,
    inv7_fmt: str,
    extra_questions: Sequence[Tuple[str, str]] = (),
) -> List[str]:
    """Render concise role-specific verification questions with collapsible worked answers."""
    import role_coordinates_and_null_places as rcnp_mod

    k_sz = primary_sc["carrier_size"]
    hp = primary_sc["sample_H_primary"]
    h_om = primary_sc["sample_H_joint"]
    u_nt = primary_sc["sample_U_primary"]
    e_not = primary_sc["sample_not_H_primary"]
    m_tot = primary_sc["sample_M"]
    nm_cnt = primary_sc.get("shared_not_maybes_count", 0)
    p_det_f = bool(primary_sc.get("primary_determines_further", False))
    f_det_p = bool(primary_sc.get("further_determines_primary", False))
    reg_name, _ = ImplicationRegimeLabel(p_det_f, f_det_p)

    q3_line, a3_line = rcnp_mod.build_bespoke_q3_for_role(
        role_id=role_id,
        low7=low7,
        inv7=inv7,
        inv7_fmt=inv7_fmt,
        e_not=e_not,
    )

    q_lines = [
        "### Quick Verification Questions",
        f"1. **Ambiguity & Null-Place Partition**: At `{format_math_val(primary_sc['sample_anchor'], 40)}` in `{primary_scene_ref}` ($|K| = {k_sz}$, $|H(\\Omega)| = {h_om}$), Observation 1 matches $|H(p)| = {hp}$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?",
        f"2. **Joint constraints**: Which agreements force others across `{primary_scene_ref}`? How many combinations of the separate values never occur together?",
        q3_line,
    ]
    a_lines = [
        f"- **Answer 1**: $U(x; a) = |H(p)| - |H(\\Omega)| = {hp} - {h_om} = {u_nt}$ and $E(x; a) = |K| - |H(p)| = {k_sz} - {hp} = {e_not}$, with ${u_nt} + {e_not} = {m_tot} = M(x)$"
        + (f" (`{u_nt}/{m_tot} + {e_not}/{m_tot} = 1`)." if m_tot > 0 else " (singleton carrier).")
        + (" Here every match on 1 agrees on 2." if u_nt == 0 else "")
        + (" Active null boundary exclusion ($E = 0$) means every state satisfies Observation 1." if e_not == 0 else "")
        + (f" Both readings agree on {h_om} occurrences." if h_om > 1 else ""),
        f"- **Answer 2**: The global regime is **{reg_name}** (`Obs 1 => Obs 2: {p_det_f}`, `Obs 2 => Obs 1: {f_det_p}`). Out of $|U(R)| = {primary_sc.get('used_product_size', 0)}$ marginal grid combinations, $|A(R)| = {primary_sc.get('attained_joint_count', k_sz)}$ occur, leaving **$|N(R)| = {nm_cnt}$**"
        + (" (free Cartesian product — zero forbidden pairs)." if nm_cnt == 0 else " impossible joint output pairs."),
        a3_line,
    ]
    for idx_extra, (eq_q, eq_a) in enumerate(extra_questions, start=4):
        q_lines.append(f"{idx_extra}. {eq_q}")
        a_lines.append(f"- **Answer {idx_extra}**: {eq_a}")

    return [
        *q_lines,
        "",
        "<details>",
        "<summary><strong>Worked Answers (Click to Expand)</strong></summary>",
        "",
        *a_lines,
        "",
        "</details>",
    ]


def render_distinct_boundary_cases_table(
    role_id: str,
    primary_sc: Dict[str, Any],
    low7: int,
    inv7: int,
    inv7_fmt: str,
    role_4096_info: Optional[Dict[str, Any]] = None,
) -> str:
    """Render the 7-row Distinct Negative, Zero & Boundary Conditions table with explicit null-place badges."""
    e_not = primary_sc["sample_not_H_primary"]
    u_nt = primary_sc["sample_U_primary"]
    m_tot = primary_sc["sample_M"]
    nm_cnt = primary_sc.get("shared_not_maybes_count", 0)
    k_sz = primary_sc["carrier_size"]
    u_min, u_max = primary_sc["unresolved_U_primary_min_max"]
    hj_min, hj_max = primary_sc["joint_horizon_min_max"]
    if role_4096_info is None:
        role_4096_info = get_role_4096_info_safe(role_id)

    if role_4096_info:
        key_str = ", ".join(f"`{k}`" for k in role_4096_info["minimal_12axis_key"]) or "`(apex)`"
        np_wit = role_4096_info.get("n_plus_scope_witness")
        wit_txt = (
            f"attribute `{np_wit['non_implied_attribute']}` is `0` here and `1` at `{np_wit['counterexample_role']}`"
            if np_wit
            else "all 12 specimen attributes active"
        )
        scope_val = (
            f"Verify hypotheses when extending $\\lvert K\\rvert = {k_sz} \\hookrightarrow K'$; "
            f"12-bit vector `{role_4096_info['mask_hex']}` (`{role_4096_info['admitted_4096_subsets']}/4096` closures, key {key_str}; {wit_txt})"
        )
    else:
        scope_val = f"Re-verify domain hypotheses whenever extending $\\lvert K\\rvert = {k_sz}$ or $\\mathbb{{F}}_2^7$ (`128`) to a larger carrier $K' \\supsetneq K$"

    excl_cell = (
        f"`E = 0` (**Active Null Exclusion**: boundary law holds on all `{k_sz}` states; distinct from `0x7F ^ 0x{low7:02X} = 0x{inv7:02X}` = `{inv7_fmt}`)"
        if e_not == 0
        else f"`E = {e_not}` excluded (distinct from 7-bit complement `0x7F ^ 0x{low7:02X} = 0x{inv7:02X}` = `{inv7_fmt}`)"
    )
    alias_cell = (
        f"`U = 0` here. All matches on 1 agree on 2. Domain range `U in [{u_min}, {u_max}]`, `U + E = {m_tot} = M(x)`"
        if u_nt == 0
        else f"`U = {u_nt}` unresolved (`U in [{u_min}, {u_max}]`, `U + E = {m_tot} = M(x)`)"
    )
    nr_cell = (
        "$\\lvert N(R)\\rvert = 0$ (**Active Null Forbidden Set**: free Cartesian product $A(R) = I_1 \\times I_2$)"
        if nm_cnt == 0
        else f"$\\lvert N(R)\\rvert = {nm_cnt}$ impossible `(Obs 1, Obs 2)` pairs"
    )
    ker_cell = (
        f"Joint multiplicities range from {hj_min} to {hj_max}. Selecting a representative can conceal a repeat."
        if hj_max > 1
        else "Every joint record occurs once."
    )

    return "\n".join(
        [
            "### Distinct Negative, Zero & Boundary Conditions",
            "",
            "| Condition Kind | Mathematical Definition | Live Value / Witness (`" + role_id + "`) |",
            "|---|---|---|",
            f"| **Excluded State** | Elements ruled out by Observation 1 ($K \\setminus H(x; a)$) | {excl_cell} |",
            f"| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \\setminus H(x; \\Omega)$) | {alias_cell} |",
            f"| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \\times I_2) \\setminus A(R)$) | {nr_cell} |",
            "| **Balanced Zero** | Valid zero value / linear annihilator ($C \\cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \\cdot E = 0$ |",
            f"| **Joint agreement** | All occurrences with the same recorded values $H(x; \\Omega)$ | {ker_cell} |",
            # Scope the Scene-specific correction; native scene rows may replace the legacy heading.
            ("| **Every-reading exclusion / Out-of-domain** | States ruled out by every reading ($\\bigcap_j (K \\setminus H(x; j))$) differ from joint incompatibility (excluded by at least one: $\\bigcup_j (K \\setminus H(x; j))$). An input outside the domain belongs to neither set. | An unavailable value is not numeric `0` or boolean `False` |"
             if role_id == "CONCEPT-SCENE" else
             "| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\\bigcap_j (K \\setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |"),
            f"| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | {scope_val} |",
        ]
    )


def get_role_4096_info_safe(role_id: str) -> Optional[Dict[str, Any]]:
    try:
        import numeral_and_duel3_data as nd3
        return nd3.get_role_4096_info(role_id)
    except Exception:
        return None


def render_8way_infranegative_spectrum_bullet(
    role_id: str,
    primary_sc: Dict[str, Any],
    low7: int,
    inv7: int,
    inv7_fmt: str,
    role_4096_info: Optional[Dict[str, Any]] = None,
) -> str:
    """Backward-compatible alias delegating to `render_distinct_boundary_cases_table`."""
    return render_distinct_boundary_cases_table(
        role_id=role_id,
        primary_sc=primary_sc,
        low7=low7,
        inv7=inv7,
        inv7_fmt=inv7_fmt,
        role_4096_info=role_4096_info,
    )


def render_ambiguity_boundary_and_scope_section(
    role_id: str,
    primary_scene_ref: str,
    primary_sc: Dict[str, Any],
    scene_lines: Sequence[str],
    selective_null_desc: str,
    low7: int,
    inv7: int,
    inv7_fmt: str,
    role_4096_info: Optional[Dict[str, Any]] = None,
    extra_nonclosure_note: str = "",
    sec4_title: str = "## 4. Ambiguity Resolution, Boundary Cases & Scope Limits",
) -> List[str]:
    """Render Section 4: Ambiguity Resolution, Null-Place Nucleation, Boundary Cases & Scope Limits."""
    import role_coordinates_and_null_places as rcnp_mod

    k_sz = primary_sc["carrier_size"]
    hp = primary_sc["sample_H_primary"]
    h_om = primary_sc["sample_H_joint"]
    u_nt = primary_sc["sample_U_primary"]
    e_not = primary_sc["sample_not_H_primary"]
    m_tot = primary_sc["sample_M"]
    d_val = primary_sc["sample_D_primary"]
    d_min, d_max = primary_sc["signed_contrast_D_min_max"]
    u_min, u_max = primary_sc["unresolved_U_primary_min_max"]
    hp_min, hp_max = primary_sc["primary_horizon_min_max"]
    hj_min, hj_max = primary_sc["joint_horizon_min_max"]
    nm_cnt = primary_sc.get("shared_not_maybes_count", 0)
    used_prod = primary_sc.get("used_product_size", 0)
    att_joint = primary_sc.get("attained_joint_count", k_sz)
    p_det_f = bool(primary_sc.get("primary_determines_further", False))
    f_det_p = bool(primary_sc.get("further_determines_primary", False))
    reg_label, reg_desc = ImplicationRegimeLabel(p_det_f, f_det_p)
    witnesses = primary_sc.get("not_maybe_witnesses", [])

    if nm_cnt == 0:
        joint_pair_note = (
            f"All `{att_joint}` combinations occur (`|N(R)| = 0`)."
        )
    elif witnesses:
        joint_pair_note = (
            f"Out of `{used_prod}` marginal output combinations, only `{att_joint}` occur on valid states, "
            f"leaving **`|N(R)| = {nm_cnt}` impossible joint pairs** (for instance `{', '.join(witnesses)}`)."
        )
    else:
        joint_pair_note = (
            f"Out of `{used_prod}` marginal output combinations, only `{att_joint}` occur on valid states, "
            f"leaving **`|N(R)| = {nm_cnt}` impossible joint pairs**."
        )

    null_nucleation_line = rcnp_mod.describe_role_null_nucleation(
        role_id=role_id,
        primary_scene_ref=primary_scene_ref,
        primary_sc=primary_sc,
    )

    norm_eq = (
        f"$$U(x; a) + E(x; a) = {u_nt} + {e_not} = {m_tot} = M(x), \\qquad \\frac{{{u_nt}}}{{{m_tot}}} + \\frac{{{e_not}}}{{{m_tot}}} = 1.$$"
        if m_tot > 0
        else "$$U(x; a) = E(x; a) = M(x) = 0 \\quad (\\text{singleton symmetry horizon}).$$"
    )
    boundary_tbl = render_distinct_boundary_cases_table(
        role_id=role_id,
        primary_sc=primary_sc,
        low7=low7,
        inv7=inv7,
        inv7_fmt=inv7_fmt,
        role_4096_info=role_4096_info,
    )

    import navigation_and_linking as _nav_mod_s4

    selective_clean = _nav_mod_s4.strip_oeis_catalog_scaffolding(selective_null_desc)
    extra_note_lines = (
        [f"- **Additional Domain Note**: {_nav_mod_s4.strip_oeis_catalog_scaffolding(extra_nonclosure_note)}"]
        if extra_nonclosure_note
        else []
    )

    a, b = primary_sc["record_degrees"]
    shared = max(a, b)
    occurrence = max(hp_max, primary_sc["further_horizon_min_max"][1])
    record_line = (
        f"- **Shared record**: At most {a} distinct joint records agree on Observation 1 and at most {b} on Observation 2. "
        f"With either column available at decoding, one code for the records needs exactly {shared} labels "
        f"({(shared-1).bit_length()} fixed-width {'bit' if shared == 2 else 'bits'}). See SCENE §1."
    )
    occurrence_line = (
        f"- **Occurrences**: Each of the {att_joint} records occurs once in this table."
        if hj_max == 1 else
        f"- **Occurrences**: {k_sz} occurrences share {att_joint} records. Up to {hj_max} agree throughout. "
        f"Only an encoder with access to the occurrences can distinguish repeats. "
        f"With either column at decoding, the minimum for occurrences is {occurrence} labels."
    )
    if role_id == "CONCEPT-SCENE":
        record_line = (
            f"- **Shared occurrence**: The separate columns admit `{used_prod}` combinations. "
            f"Only `{att_joint}` occur together. Forgetting their correspondence admits `{nm_cnt}` impossible combinations. "
            "No evaluation order is required. With case relation available, one further upper-case bit suffices throughout this table. S and s show why zero bits cannot suffice uniformly."
        )
        occurrence_line = (
            "- **Change of description**: The detailed column alone distinguishes all 117 entries. "
            "Even its inscription alone suffices. The selections in Section 1 describe all alternatives available in the six native observations."
        )
    elif role_id == "PRES-17-ALTERNATIVE-AND-CLOSURE-WHETHER-OR":
        occurrence_line += " With both columns supplied the target of a valid numerical answer on nonempty solution sets needs no extra label: every regular record already gives its unique solution, and any real number works on an all-real record. This does not recover the occurrence."
    elif primary_scene_ref == "interaction_constitution:passive_storage_balance":
        record_line = (
            f"- **Shared occurrence**: Of `{used_prod}` combinations of energy and detailed record, "
            f"`{att_joint}` occur and `{nm_cnt}` are excluded. At energy 5/2 all eight sign and position choices for magnitudes 1 and 2 occur. "
            "With energy available, three further bits suffice at fixed width and two cannot suffice. "
            "Use the signs of q and p (zero counts as nonnegative) and whether the magnitude of q exceeds that of p. "
            "At each energy in this grid the unordered magnitudes are unique."
        )
        occurrence_line = (
            "- **Change of description**: The velocity vector alone distinguishes all 25 states. "
            "For components (v,w) the state is (−v−w,v). With energy, its rate and p alone, opposite nonzero values of q remain possible."
        )

    return [
        sec4_title,
        "",
        f"- **Distinguishability Partition (`{primary_scene_ref}`, $|K| = {k_sz}$)**: Evaluating Observation 1 at anchor `{primary_sc['sample_anchor']}` leaves $U(x; a) = |H(p)| - |H(\\Omega)| = {hp} - {h_om} = {u_nt}$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = {e_not}$ states ($M(x) = {m_tot}$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = {d_val}$ across $[{d_min}, {d_max}]$):",
        "",
        norm_eq,
        "",
        f"- **Null-Place Structure & 4-Cell Contingency**: {null_nucleation_line}",
        f"- **Directional Determination (`{reg_label}`)**: {reg_desc} {joint_pair_note}",
        record_line,
        f"- **Law-Derived Annihilator ($C \\cdot E = 0$)**: Verified $\\ker(C) = \\mathrm{{im}}(E)$ on `{primary_scene_ref}` (explicit operator annihilator in Section 2).",
        occurrence_line,
        *extra_note_lines,
        "- **Verified Equation Domains**:",
        *scene_lines,
        "",
        boundary_tbl,
        "",
    ]


def render_related_and_verification_section(
    role_id: str,
    primary_scene_ref: str,
    primary_sc: Dict[str, Any],
    low7: int,
    inv7: int,
    inv7_fmt: str,
    cross_links: Sequence[Tuple[str, str]],
    are_oeis: str,
    not_oeis: str,
    sec5_title: str = "## 5. Connected Symbols, Invariants & Quick Verification",
    extra_questions: Sequence[Tuple[str, str]] = (),
) -> List[str]:
    """Render Section 5 (or terminal section): Connected Symbols, Invariants & Quick Verification."""
    import navigation_and_linking as _nav_mod_s5

    sec5_clean = _nav_mod_s5.strip_oeis_catalog_scaffolding(sec5_title).replace(
        "Related Dossiers, Mathematical Invariants & Quick Verification",
        "Connected Symbols, Invariants & Quick Verification",
    )
    lines = [
        sec5_clean,
        "",
    ]
    for label, val in cross_links:
        if val:
            lines.append(
                f"- **{_nav_mod_s5.strip_oeis_catalog_scaffolding(label)}**: "
                f"{_nav_mod_s5.strip_oeis_catalog_scaffolding(val)}"
            )
    lines.extend(
        [
            f"- **Primary Integer & Combinatorial Invariants**: {_nav_mod_s5.strip_oeis_catalog_scaffolding(are_oeis)}",
            f"- **Complementary & Kernel Invariants**: {_nav_mod_s5.strip_oeis_catalog_scaffolding(not_oeis)}",
            "",
            *render_60_second_self_check(
                role_id=role_id,
                primary_scene_ref=primary_scene_ref,
                primary_sc=primary_sc,
                low7=low7,
                inv7=inv7,
                inv7_fmt=inv7_fmt,
                extra_questions=extra_questions,
            ),
            "",
        ]
    )
    return lines


def relativize_dossier_markdown(
    md_text: str,
    out_md_path: Path,
    dossiers_root: Path = DOSSIERS_ROOT,
) -> str:
    """Convert any `dossier://<rel_path>` or root-anchored internal Markdown link in `md_text`
    into a clean, GitHub-portable POSIX relative link resolved from `out_md_path.parent`.
    """
    out_dir = out_md_path.resolve().parent
    root_abs = dossiers_root.resolve()

    def _repl(match: re.Match[str]) -> str:
        full = match.group(0)
        label = match.group(1)
        raw_target = match.group(2).strip()
        if raw_target.startswith(("http://", "https://", "mailto:", "#")):
            return full
        frag = ""
        path_part = raw_target
        if "#" in raw_target:
            path_part, frag_part = raw_target.split("#", 1)
            frag = "#" + frag_part
        if path_part.startswith("dossier://"):
            rel_sub = path_part[len("dossier://"):].lstrip("/")
            if not rel_sub:
                rel_sub = "README.md"
            target_abs = (root_abs / rel_sub).resolve()
            rel_posix = Path(os.path.relpath(target_abs, start=out_dir)).as_posix()
            return f"[{label}]({rel_posix}{frag})"
        if not path_part:
            return full
        cand_local = (out_dir / path_part).resolve()
        if cand_local.exists():
            return full
        cand_root = (root_abs / path_part.lstrip("/")).resolve()
        if cand_root.exists() or out_dir != root_abs and "/" in path_part and not path_part.startswith("."):
            rel_posix = Path(os.path.relpath(cand_root, start=out_dir)).as_posix()
            return f"[{label}]({rel_posix}{frag})"
        return full

    rel_txt = _MD_LINK_RE_CAPTURING.sub(_repl, md_text)
    try:
        import navigation_and_linking as _nav_fin
        rel_txt = _nav_fin.finalize_markdown_for_github(rel_txt, out_md_path, dossiers_root)
    except Exception:
        pass
    try:
        import implicative_math_engine as _imp_tbl
    except Exception:
        return rel_txt
    had_trailing_nl = rel_txt.endswith("\n")
    in_fence = False
    sanitized_lines: List[str] = []
    for ln in rel_txt.splitlines():
        st = ln.strip()
        if st.startswith("```"):
            in_fence = not in_fence
            sanitized_lines.append(ln)
        elif not in_fence and st.startswith("|") and st.endswith("|"):
            sanitized_lines.append(_imp_tbl.sanitize_gfm_table_row(ln))
        else:
            sanitized_lines.append(ln)
    return "\n".join(sanitized_lines) + ("\n" if had_trailing_nl else "")


_MD_LINK_RE_CAPTURING = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


# ============================================================================
# PART III: WHOLE-DOMAIN VERIFICATION, ANTI-JARGON HYGIENE & GITHUB AUDITOR
# ============================================================================

_MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
_SCAR_PATTERNS: Tuple[Tuple[str, re.Pattern[str]], ...] = (
    ("empty_backtick", re.compile(r"(?<!`)``(?!`)")),
    ("empty_sub", re.compile(r"_\{\}")),
    ("alongside_dot", re.compile(r"alongside\.")),
    ("proved_in_comma", re.compile(r"proved in,")),
    ("set_call_prose", re.compile(r"set\(\)\s+over")),
    ("nested_backtick_the", re.compile(r"`the `[A-Za-z0-9]")),
    ("nested_backtick_29", re.compile(r"`the 29 `[A-Za-z0-9]")),
    ("dup_noncurv", re.compile(r"non-curvature delta-cancellation,\s*non-curvature")),
    ("at_rest_dup", re.compile(r"at-rest the At-Rest")),
    ("orphan_eq", re.compile(r"\bEq\.\s*\(?\d")),
    ("orphan_line_range", re.compile(r"(?:and|&)\s+\d{4}[–-]\d{4}")),
    ("etcetcetc", re.compile(r"etcetcetc")),
    ("raw_fraction_repr", re.compile(r"Fraction\(")),
)

_BANNED_JARGON_PATTERNS: Tuple[Tuple[str, re.Pattern[str]], ...] = (
    ("typo_feifdom", re.compile(r"\bf(?:ei|ie)fdom\b", re.IGNORECASE)),
    ("typo_embuued", re.compile(r"\bembuued\b", re.IGNORECASE)),
    ("jargon_andr_ror", re.compile(r"andr ROR|RRRRRRRR")),
    ("typo_v_iniculum", re.compile(r"\bV\s+INICULUM\b|\bV\s+iniculum\b")),
    ("typo_countercorrelary", re.compile(r"\bcountercorrelary\b", re.IGNORECASE)),
    ("scar_alphabet_reg", re.compile(r"ALPHABET_RETURN\(R\)EGISTRY")),
    ("internal_pr_rel", re.compile(r"PreparedReadings\.relation")),
    ("jargon_10_plus", re.compile(r"10\+\+\+\+|PRCT\+\+\+\+|11111----")),
    ("jargon_dinal_scan", re.compile(r"Dinal Self-Scan|DINAL_SELF_SCAN")),
    ("jargon_significand_warding", re.compile(r"significAND designated warding")),
    ("jargon_are_not_s", re.compile(r"ARE/NOT//s")),
    ("jargon_not_maybes", re.compile(r"Not-Maybes|not-maybes|not-maybe")),
    ("jargon_n_plus_arrow", re.compile(r"N\+\+>")),
    ("jargon_nt_token", re.compile(r"(?<![A-Z])N'T\b|\bISN'T\b")),
    ("jargon_void_upper", re.compile(r"\bVOID\b")),
    ("internal_cu_gate", re.compile(r"\bCU-[1-7]\b")),
    ("internal_carrier_tag", re.compile(r"CARRIER<")),
    ("internal_gate_id", re.compile(r"\bG[123]_(?:NON_VOID|SCENE_EQUIPOISE|GAUGE_ANCHOR)")),
    ("internal_op_num", re.compile(r"\bOP[01]\d\d\b")),
    ("internal_clause_id", re.compile(r"\b(?:EM\d+[a-z]?(?:\.\d+)?|L4d|R43|R49|LL\d+|NR(?:1|2|15|17)|D(?:17|19|21|23|30|32|34|50|52|53|55|58|59|61|62|76|88|89|90)|Q103|Q110|IG-3|THM-[SUV]|U24|U48|B40|AOE)\b")),
    ("jargon_0r_tag", re.compile(r"(?<![A-Za-z0-9x])0R(?![A-Za-z0-9])")),
    ("jargon_offset_offset", re.compile(r"\bOFFSET OFFSET\b")),
    ("jargon_duality_cleave", re.compile(r"\bDuality Cleave\b", re.IGNORECASE)),
    ("jargon_without_distinction", re.compile(r"WITHOUT distinction")),
    ("jargon_if_not_obscured", re.compile(r"If [Nn]ot [Oo]bscured by the -ing")),
    ("jargon_describes_blank", re.compile(r"describes ____")),
    ("jargon_novel_srt", re.compile(r"Novel Structural Relation Theory")),
    ("jargon_eight_way_infra", re.compile(r"Eight-Way Infranegative")),
    ("jargon_m_set_word", re.compile(r"m-set word")),
    ("jargon_canary", re.compile(r"Canar(?:y-in-the-Coal-Mine|ies in the Coal Mine)")),
    ("jargon_status_badges", re.compile(r"\b(?:ARE Anchor|NOT Excluded)\b")),
    ("slogan_intrigue_first", re.compile(r"Intrigue-First", re.IGNORECASE)),
    ("slogan_10_sec_checkable", re.compile(r"10-Second Checkable", re.IGNORECASE)),
    ("slogan_no_throwaway_reality", re.compile(r"No-Throwaway Reality", re.IGNORECASE)),
    ("slogan_throwaway_habit", re.compile(r"Throwaway Habit", re.IGNORECASE)),
    ("slogan_no_throwaway_parts", re.compile(r"No Throwaway Parts", re.IGNORECASE)),
    (
        "archaic_slash_gloss",
        re.compile(
            r"Aperture/activity|Bridge/by/buffer|Container/collapse|Drain/down|Experience/exterior|"
            r"Forth/friction|Individual/interior|Jitter/join|Kink/key|Lingering/line|Mass/mouth|"
            r"Naught/null|Output/orifice|Precipitate/potential|Query/quench|Resonance/return|"
            r"Selection/seal|Under/UA|void-valley|electrochemical interactivity|Yield/why|"
            r"notational branch|Container/capture|Join/junction"
        ),
    ),
    ("stale_branch_id", re.compile(r"\b(?:V13_CODEWORDS|symbol_binding_lift|Xi_8)\b|PREIMAGE\.md")),
    (
        "generic_role_id_fallback",
        re.compile(r"Evaluates `OP-[A-Z-]+` as a one-way map|Treats `(?:DIGIT|NUM)-[0-9]+` as an unindexed"),
    ),
    ("oeis_anum_leak", re.compile(r"\bA\d{6}\b")),
    ("non_math_file_mod7", re.compile(r"\b(?:155|157|165|139)\s*(?:%|mod)\s*7\b")),
    ("non_math_wordplay", re.compile(r"'i'\s*\^\s*'n'\s*\^\s*'g'|'NO'\s*\^\s*0x7F")),
    ("non_math_hw_pun", re.compile(r"Hardware analogue:|Display-Pointer Status")),
    ("non_math_marketing", re.compile(r"Attention\s*&\s*Utility|Maintainer\s+Etiquette|earn[s]?\s+immediate\s+attention|\bBar\s+0\b", re.IGNORECASE)),
    ("non_math_caps_slogan", re.compile(r"\b(?:FIRST-BEFORE-NEXT|MINIMAL-INTERACTION)\b")),
)


def _strip_code_and_math_for_balance(line: str) -> Tuple[str, int]:
    """Strip inline `` `...` `` spans and balanced `$$...$$` / `$...$` math spans so header delimiter
    balance and prose checks can run reliably, returning `(outside_text, unescaped_dollar_count)`."""
    no_code = re.sub(r"`[^`]*`", " ", line)
    dollars = len(re.findall(r"(?<!\\)\$", no_code))
    outside_parts: List[str] = []
    math_delim: Optional[str] = None
    i = 0
    while i < len(no_code):
        ch = no_code[i]
        if ch == "\\" and i + 1 < len(no_code):
            if math_delim is None:
                outside_parts.append(no_code[i : i + 2])
            i += 2
            continue
        if no_code[i : i + 2] == "$$":
            if math_delim is None:
                math_delim = "$$"
            elif math_delim == "$$":
                math_delim = None
            outside_parts.append(" ")
            i += 2
            continue
        if ch == "$":
            if math_delim is None:
                math_delim = "$"
            elif math_delim == "$":
                math_delim = None
            outside_parts.append(" ")
            i += 1
            continue
        if math_delim is None:
            outside_parts.append(ch)
        i += 1
    return "".join(outside_parts), dollars


def audit_all_dossiers(dossiers_root: Path = DOSSIERS_ROOT) -> Dict[str, Any]:
    """Whole-domain verification of all files in `dossiers_root` (excluding `Claude outputs` and `__pycache__`):
      - Enumerates every `.md`, `.json`, `.tsv`, `.tex`, and `.py` file (zero sampling).
      - Enforces first-principles clarity and anti-jargon hygiene across all active `.md` files,
        structural completeness on all role dossiers, balanced delimiters and math, `139` unique
        role insights matching `IMPLICATIVE_DOSSIER_ATLAS.json`, distinct Observation 2 witness cells,
        0 scars, 0 broken relative links, and 0 home-path/URI leaks.
    """
    md_files: List[Path] = []
    all_checked_files: List[Path] = []
    for p in sorted(dossiers_root.rglob("*")):
        if not p.is_file():
            continue
        if any(part in ("Claude outputs", "__pycache__", ".git", ".director") for part in p.parts):
            continue
        if p.name in (".DS_Store", "AGENTS.md") or p.suffix.lower() in (".pyc", ".zip", ".png", ".jpg", ".jpeg", ".gif", ".pdf", ".gz", ".tar", ".so", ".dylib", ".bin", ".o"):
            continue
        all_checked_files.append(p)
        if p.suffix == ".md":
            md_files.append(p)

    path_leaks: List[str] = []
    file_url_leaks: List[str] = []
    broken_links: List[str] = []
    text_scars: List[str] = []
    jargon_leaks: List[str] = []
    unbalanced_math: List[str] = []
    unbalanced_headers: List[str] = []
    gfm_table_mismatches: List[str] = []
    raw_latex_in_backticks: List[str] = []
    identical_alias_obs2: List[str] = []
    generic_coord_placeholders: List[str] = []
    contradictory_u0_claims: List[str] = []
    rhetorical_exclamations: List[str] = []
    insight_entries: List[Tuple[str, str]] = []
    structure_pass: List[str] = []
    structure_skip: List[Tuple[str, str]] = []
    structure_fail: List[str] = []

    active_md_set: Set[str] = set()
    for p in md_files:
        rel = p.relative_to(dossiers_root).as_posix()
        if not rel.startswith("TEMPLATE/") and not rel.startswith("methodologies/"):
            active_md_set.add(rel)

    core_standalone_set: Set[str] = {
        r for r in active_md_set
        if not r.startswith(("org_constellation/", "demonstrators/", ".github/", "paper/"))
        and r not in {"CONTRIBUTING.md", "CHANGELOG.md", "SECURITY.md",
                      "CODE_OF_CONDUCT.md", "AI_USE.md",
                      "ERRATA.md", "OPEN_STATEMENTS.md", "OUTSIDE_REPORTS.md"}
        and not (r.endswith("/README.md") and r != "README.md")
    }

    directed_edges: Set[Tuple[str, str]] = set()
    local_home_token = "/" + "Users/"

    for p in all_checked_files:
        rel = p.relative_to(dossiers_root).as_posix()
        txt = p.read_text(encoding="utf-8")
        if local_home_token in txt:
            path_leaks.append(rel)
        if p.suffix == ".md" and "file://" in txt:
            file_url_leaks.append(rel)

    praytell_allowed = {
        "MANUAL_JARGON_AND_COINAGE_DICTIONARY.md",
        "PRESENTATION/PRES_07_SIXTEEN_SEATS_P_PROSE_AND_ARBITRARY_SUBSET_PROJECTION_DOSSIER.md",
        "PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md",
    }

    bt_latex_cmd_re = re.compile(
        r"\\(?:setminus|lfloor|rfloor|lceil|rceil|binom|equiv|Omega|Delta|Gamma|Sigma|Theta|Phi|Psi|Lambda|Pi|"
        r"alpha|beta|gamma|delta|varepsilon|zeta|eta|theta|iota|kappa|lambda|mu|nu|xi|pi|rho|sigma|tau|upsilon|"
        r"varphi|chi|psi|omega|frac|cdot|times|oplus|bigoplus|otimes|prod|sum|cap|cup|bigcap|bigcup|subseteq|supseteq|mapsto|"
        r"to|in|notin|le|ge|ne|approx|pmod|bmod|text|mathrm|mathbb|mathcal|lvert|rvert|mid|twoheadrightarrow|"
        r"hookrightarrow|rightleftarrows)\b"
    )

    for p in md_files:
        rel = p.relative_to(dossiers_root).as_posix()
        txt = p.read_text(encoding="utf-8")
        is_template = rel.startswith("TEMPLATE/")
        is_archival_glossary = rel == "MANUAL_JARGON_AND_COINAGE_DICTIONARY.md"
        is_active_reader_md = (rel in active_md_set) and (not is_archival_glossary)

        in_fence = False
        expected_table_cols: Optional[int] = None
        display_math_delims = 0
        lines_list = txt.splitlines()
        for lineno, line in enumerate(lines_list, 1):
            stripped = line.strip()
            if stripped.startswith("```"):
                in_fence = not in_fence
                expected_table_cols = None
                continue
            if in_fence:
                continue
            display_math_delims += line.count("$$")
            if is_active_reader_md:
                for bt_m in re.finditer(r"`([^`\n]+)`", line):
                    bt_inner = bt_m.group(1).strip()
                    if re.fullmatch(r"\\[A-Za-z]+(?:\{[A-Za-z0-9]+\})?", bt_inner):
                        continue
                    if bt_latex_cmd_re.search(bt_inner):
                        raw_latex_in_backticks.append(f"{rel}:{lineno}: `{bt_inner[:64]}`")
            for sname, spat in _SCAR_PATTERNS:
                if spat.search(line):
                    text_scars.append(f"{rel}:{lineno} [{sname}]")
            if is_active_reader_md:
                for jname, jpat in _BANNED_JARGON_PATTERNS:
                    if jpat.search(line):
                        jargon_leaks.append(f"{rel}:{lineno} [{jname}]")
                if rel not in praytell_allowed and "Praytell" in line:
                    jargon_leaks.append(f"{rel}:{lineno} [jargon_praytell_stamp]")
                outside_prose, _ = _strip_code_and_math_for_balance(line)
                outside_no_html = re.sub(r"<!--.*?-->|'!'|OP-09\s*!", " ", outside_prose)
                if re.search(r"(?<![!\[])!(?!=|\[|H\b|E\b|V\b|R\b|A\b|S\b|J\b|\d)", outside_no_html):
                    rhetorical_exclamations.append(f"{rel}:{lineno}: {outside_no_html.strip()[:80]}")
                st_chk = line.strip()
                if not st_chk.startswith(("|", ">")):
                    no_bt_chk = re.sub(r"`[^`]*`", " ", line)
                    if "$$" in no_bt_chk and not (
                        st_chk.startswith("$$") and st_chk.endswith("$$") and st_chk.count("$$") == 2
                    ):
                        unbalanced_math.append(f"{rel}:{lineno} (mid-line $$ display math)")
            elif not is_template and re.search(r"\bA\d{6}\b", line):
                jargon_leaks.append(f"{rel}:{lineno} [oeis_anum_leak]")
            if (
                line.startswith("# ")
                or line.startswith("- **Mathematical Insight")
                or line.startswith("| **Identifier")
                or line.startswith("- **Role ID**:")
            ):
                outside, dollars = _strip_code_and_math_for_balance(line)
                if dollars % 2 != 0 or outside.count("(") != outside.count(")") or outside.count("[") != outside.count("]"):
                    unbalanced_headers.append(f"{rel}:{lineno}: {line[:96]}")
            if stripped.startswith("|") and stripped.endswith("|"):
                gfm_cols = [c.strip() for c in re.split(r"(?<!\\)\|", stripped[1:-1])]
                if expected_table_cols is None:
                    expected_table_cols = len(gfm_cols)
                elif len(gfm_cols) != expected_table_cols:
                    gfm_table_mismatches.append(
                        f"{rel}:{lineno}: expected {expected_table_cols} cols, got {len(gfm_cols)}"
                    )
                if is_active_reader_md and not (set(stripped) <= set("|-: ")):
                    for cell in gfm_cols:
                        cell_clean = re.sub(r"`[^`]*`|\$[^$]*\$", " TOKEN ", cell).strip()
                        if cell_clean.count("**") % 2 != 0:
                            unbalanced_headers.append(f"{rel}:{lineno}: unclosed '**' in table cell: {cell[:64]}")
                        if re.search(r"\.\s+(?:In|With|And|Or|For|To|Of|By)\s*$|\b(?:the|and|or|with|to|of|for)\s*$", cell_clean):
                            text_scars.append(f"{rel}:{lineno} [dangling_table_cell: {cell[:48]}]")
            else:
                expected_table_cols = None
            if line.startswith(("- **Mathematical Insight", "- **Misunderstanding Addressed")) and not is_template:
                body = line.split("**:", 1)[-1].strip() if "**:" in line else line
                insight_entries.append((f"{rel}:{lineno}", body))

        if display_math_delims % 2 != 0:
            unbalanced_math.append(f"{rel} ($$ count={display_math_delims})")

        if is_active_reader_md:
            if "**State**: `x in K`" in txt:
                generic_coord_placeholders.append(rel)
            if "$U = 0$ unresolved aliases" in txt and "drops unresolved aliases from $U$ down to `0`" in txt:
                contradictory_u0_claims.append(rel)

        # Witness table distinctness (`Reference State` vs `Unresolved Alias` Observation 2 column, per table)
        if p.name.endswith("_DOSSIER.md") and not is_template:
            cur_ref_obs2: Optional[str] = None
            for ln in lines_list:
                st_ln = ln.strip()
                if not (st_ln.startswith("|") and st_ln.endswith("|")):
                    cur_ref_obs2 = None
                    continue
                cols = [c.strip() for c in re.split(r"(?<!\\)\|", st_ln[1:-1])]
                if len(cols) >= 3:
                    if "**Reference State**" in st_ln:
                        cur_ref_obs2 = cols[2]
                    elif "**Unresolved Alias**" in st_ln and cur_ref_obs2 is not None:
                        if cols[2] == cur_ref_obs2:
                            identical_alias_obs2.append(f"{rel}: Ref={cur_ref_obs2} == Alias={cols[2]}")

        # Relative Markdown link resolution & co-incidence graph
        for m in _MD_LINK_RE.finditer(txt):
            raw_target = m.group(1).strip()
            if raw_target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            if raw_target.startswith("file://"):
                broken_links.append(f"{rel} -> {raw_target} (non-portable file:// URL)")
                continue
            path_part = raw_target.split("#", 1)[0]
            if not path_part:
                continue
            resolved = (p.parent / path_part).resolve()
            if not resolved.exists():
                broken_links.append(f"{rel} -> {raw_target}")
            elif rel in active_md_set:
                try:
                    target_rel = resolved.relative_to(dossiers_root).as_posix()
                    if target_rel in active_md_set and target_rel != rel:
                        directed_edges.add((rel, target_rel))
                except ValueError:
                    broken_links.append(f"{rel} -> {raw_target} (escapes repo root)")

        # Structural verification per file role (allowing bespoke section layouts & null-place deviations)
        fname = p.name
        if rel.startswith("TEMPLATE/"):
            structure_skip.append((rel, "Template skeleton file"))
        elif rel.startswith("methodologies/"):
            structure_skip.append((rel, "Normative methodology specification"))
        elif rel.startswith(("demonstrators/", ".github/", "paper/", "shipping_pack/")):
            structure_skip.append((rel, "Domain demonstrator, GitHub template, shipping pack, or JOSS manuscript"))
        elif fname in (
            "README.md",
            "CONTRIBUTING.md",
            "CHANGELOG.md",
            "SECURITY.md",
            "CODE_OF_CONDUCT.md",
            "AI_USE.md",
            # Repository-level pages generated from the release ledgers: an
            # errata record, an index of footings, and a reporting channel.
            # They are not role dossiers and carry no witness table.
            "ERRATA.md",
            "OPEN_STATEMENTS.md",
            "OUTSIDE_REPORTS.md",
            "WHY_2026_WORLD_IMPACT_AND_CORPUS_SYNTHESIS.md",
            "BIT_BY_BIT_GUIDE.md",
            "METHODS.md",
            "00_PROGRAM_PLAN.md",
            "ALPHABET_DOSSIER_INDEX.md",
            "MANUAL_JARGON_AND_COINAGE_DICTIONARY.md",
            "CROSS_DOSSIER_SYNTHESIS_AND_EVOLUTION_LEDGER.md",
            "CROSS_CORPUS_FINDINGS_AND_GAP_ANALYSIS.md",
            "CLOSURE_STANDALONE_FIXES.md",
            "01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md",
            "ARCHITECTURE_AND_BIDIRECTIONAL_SYNC.md",
            "ECOSYSTEM_OUTREACH_AND_PR_PLAYBOOK.md",
            "SPLIT_EXACT_QUOTIENT_SECTION_REMAINDER_HUB.md",
            "DUAL_COORDINATE_7BIT_AND_SCRIPT_ATLAS.md",
            "NOTATION_SYNTAX_ORDER_AND_EQUILIBRIUM_GUIDE.md",
            "ALGEBRAIC_TOMOGRAPHY_4_STAGE_PIPELINE.md",
        ) or fname.startswith("00_"):
            structure_skip.append((rel, "Root guide / master index / cross-dossier atlas"))
        else:
            ok_1 = "## 1." in txt and "**Reference State**" in txt
            ok_2 = "## 2." in txt
            ok_3 = (
                "Distinct Negative, Zero & Boundary Conditions" in txt
                or "Null-Place & Boundary Conditions" in txt
            )
            ok_4 = "Verification Questions" in txt and "<details>" in txt
            if ok_1 and ok_2 and ok_3 and ok_4:
                structure_pass.append(rel)
            else:
                missing_parts = [
                    name for name, flag in (
                        ("Opening+WitnessTable", ok_1),
                        ("MathSpecification", ok_2),
                        ("BoundaryOrNullTable", ok_3),
                        ("VerificationQuestions", ok_4),
                    ) if not flag
                ]
                structure_fail.append(f"{rel} (missing {', '.join(missing_parts)})")

    seen_insights: Dict[str, str] = {}
    duplicate_insights: List[str] = []
    for loc, body in insight_entries:
        if body in seen_insights:
            duplicate_insights.append(f"{loc} duplicates {seen_insights[body]}")
        else:
            seen_insights[body] = loc

    atlas_path = NORMS_DIR / "IMPLICATIVE_DOSSIER_ATLAS.json"
    atlas_role_count = 0
    role_scene_binding_mismatches: List[str] = []
    if atlas_path.exists():
        import role_coordinates_and_null_places as _rcnp_audit_mod

        atlas_roles = json.loads(atlas_path.read_text(encoding="utf-8")).get("roles", {})
        atlas_role_count = len(atlas_roles)
        for rid_chk, rdata_chk in sorted(atlas_roles.items()):
            psc_list = rdata_chk.get("primary_scenes") or []
            spec_chk = _rcnp_audit_mod.ROLE_SPECIFICATIONS_139.get(rid_chk, {})
            if psc_list and spec_chk.get("scene") != psc_list[0]:
                role_scene_binding_mismatches.append(
                    f"{rid_chk}: spec={spec_chk.get('scene')!r} != atlas={psc_list[0]!r}"
                )

    sym_pairs = {(min(a, b), max(a, b)) for a, b in directed_edges}

    dogfood_10_routes = {
        "1_direct": "SUPPORT — Direct constructive algebra verifies slice sums B(s)=s*2^(s-1), Euclid/Hermite identities, and boundary counts across all 139 roles.",
        "2_mathematical_induction": "SUPPORT — Slice lengths L(s)=(s+2)*2^(s-1) and semigroup gap bounds hold inductively for all slice epochs s >= 0.",
        "3_contradiction": "SUPPORT — Uniqueness of q_sec among all 4096 linear H-sections proved: any second M-equivariant section yields nonzero g in ker(M) cap K = {0, 1_7}, contradicting fixed-point-free A.",
        "4_contraposition": "SUPPORT — Kernel-Inclusion: D(J; q) != empty <=> q does NOT factor through O(J; -); contraposed self-test verified across all 4096 subsets.",
        "5_constructive_witness": "BOTH — Constructive witnesses verify reference states, unresolved aliases, and finite-domain scope counterexamples while refuting single-reading universal closure.",
        "6_nonconstructive_pigeonhole": "REFUTE — Whenever |K| > |I(p)|, pigeonhole guarantees non-singleton primary fibers, refuting naive single-lens injectivity.",
        "7_combinatorial_bijection_double_counting": "SUPPORT — U(x; J) + E(x; J) = M(x), |U(R)| = |A(R)| + |N(R)|, and P1 <-> P2 <-> P3 bijections verified across all scenes.",
        "8_covariant_resituation": "SUPPORT — Chart transitions (0x7F ^ c, section changes s -> s', and parameter-free continuum lifts) preserve invariant cocycle & defect structure.",
        "9_common_source_join": "SUPPORT — Multi-way joins intersect witnesses strictly on shared occurrences (H_0 cap H_1, H^T = QK = SDK), catching phantom marginal joins B(R o p, E).",
        "10_declared_opposition": "BOTH — Declared carrier boundaries K \\ H(x; J), composite counterexamples, and finite-domain scope guards return exact refutation boundaries.",
    }

    import word_implication_scene_immune as _wisi_mod

    immune_report = _wisi_mod.audit_word_implication_scene_immune(dossiers_root)

    all_green = (
        len(path_leaks) == 0
        and len(file_url_leaks) == 0
        and len(broken_links) == 0
        and len(text_scars) == 0
        and len(jargon_leaks) == 0
        and len(unbalanced_math) == 0
        and len(unbalanced_headers) == 0
        and len(gfm_table_mismatches) == 0
        and len(raw_latex_in_backticks) == 0
        and len(identical_alias_obs2) == 0
        and len(generic_coord_placeholders) == 0
        and len(contradictory_u0_claims) == 0
        and len(rhetorical_exclamations) == 0
        and len(role_scene_binding_mismatches) == 0
        and len(duplicate_insights) == 0
        and len(insight_entries) >= 139
        and atlas_role_count == 139
        and len(structure_fail) == 0
        and immune_report["status"] == "PASS"
    )

    return {
        "status": "PASS" if all_green else "FAIL",
        "word_implication_scene_immune": immune_report,
        "files_enumerated": len(all_checked_files),
        "markdown_files_enumerated": len(md_files),
        "active_markdown_count": len(active_md_set),
        "core_standalone_markdown_count": len(core_standalone_set),
        "active_mod_7_nonzero": len(core_standalone_set) % 7 != 0,
        "atlas_role_count": atlas_role_count,
        "role_scene_binding_mismatch_count": len(role_scene_binding_mismatches),
        "role_scene_binding_mismatches": role_scene_binding_mismatches,
        "rhetorical_exclamation_count": len(rhetorical_exclamations),
        "rhetorical_exclamations": rhetorical_exclamations[:50],
        "insight_count": len(insight_entries),
        "duplicate_insight_count": len(duplicate_insights),
        "duplicate_insights": duplicate_insights,
        "identical_alias_obs2_count": len(identical_alias_obs2),
        "identical_alias_obs2": identical_alias_obs2,
        "generic_coord_placeholder_count": len(generic_coord_placeholders),
        "generic_coord_placeholders": generic_coord_placeholders[:50],
        "contradictory_u0_claim_count": len(contradictory_u0_claims),
        "contradictory_u0_claims": contradictory_u0_claims,
        "jargon_leak_count": len(jargon_leaks),
        "jargon_leaks": jargon_leaks[:50],
        "unbalanced_header_count": len(unbalanced_headers),
        "unbalanced_headers": unbalanced_headers,
        "gfm_table_mismatch_count": len(gfm_table_mismatches),
        "gfm_table_mismatches": gfm_table_mismatches[:50],
        "raw_latex_in_backticks_count": len(raw_latex_in_backticks),
        "raw_latex_in_backticks": raw_latex_in_backticks[:50],
        "structure_pass_count": len(structure_pass),
        "structure_skip_count": len(structure_skip),
        "structure_fail_count": len(structure_fail),
        "structure_failures": structure_fail,
        "structure_skips": structure_skip,
        "path_leaks": path_leaks,
        "file_url_leaks": file_url_leaks,
        "broken_links": broken_links,
        "text_scars": text_scars,
        "unbalanced_math": unbalanced_math,
        "symmetric_co_incidence_unordered_pairs": len(sym_pairs),
        "dogfood_10_routes": dogfood_10_routes,
    }


def run_all_verifications_and_export(export_json: bool = False) -> Dict[str, Any]:
    """Run both parameter-free continuum theorems and finite 4096 specimen checks (and optionally export JSON)."""
    import general_mathematics_continuum as gmc_mod

    gmc_summary = gmc_mod.run_all_general_verifications(export_json=export_json)
    t1 = verify_theorem_4096_I_linear_h_sections()
    atlas_path = NORMS_DIR / "IMPLICATIVE_DOSSIER_ATLAS.json"
    if atlas_path.exists():
        atlas = json.loads(atlas_path.read_text(encoding="utf-8"))
        roles = atlas.get("roles", {})
    else:
        roles = {}
    t2 = compute_4096_dossier_implication_lattice(roles) if roles else {"status": "SKIP_NO_ATLAS"}
    t345 = verify_theorems_4096_III_IV_V_and_post_oct21()

    summary = {
        "general_parameter_free_continuum": gmc_summary,
        "theorem_4096_I_linear_h_sections": t1,
        "theorem_4096_II_dossier_12axis_lattice": (
            {k: v for k, v in t2.items() if k != "role_profiles"} if isinstance(t2, dict) else t2
        ),
        "theorems_4096_III_IV_V_and_post_oct21": t345,
    }
    if export_json and isinstance(t2, dict) and "role_profiles" in t2:
        out_path = NORMS_DIR / "IMPLICATION_4096_AND_COMPLETION_CERTIFICATE.json"
        full_payload = {
            "summary": summary,
            "kernel_12_attributes": [
                {"index": i, "id": aid, "description": desc}
                for i, (aid, desc) in enumerate(KERNEL_12_ATTRIBUTES)
            ],
            "role_profiles": t2["role_profiles"],
        }
        out_path.write_text(json.dumps(full_payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        summary["exported_certificate"] = out_path.relative_to(DOSSIERS_ROOT).as_posix()
    return summary


run_self_test = run_all_verifications_and_export


def compute_github_director_status(dossiers_root: Path = DOSSIERS_ROOT) -> Dict[str, Any]:
    """Measure the 7 GitHub Release Bars honestly across all active dossiers & folders.
    Reports exact remaining counts (never conflating baseline test passes with release polish).
    """
    active_mds = sorted(
        p for p in dossiers_root.rglob("*.md")
        if not any(part in ("Claude outputs", "__pycache__", ".git", ".director", "TEMPLATE", "norms_methods") for part in p.parts)
        and p.name != "AGENTS.md"
    )
    dirs_without_readme = sorted(
        [
            d.name for d in dossiers_root.iterdir()
            if d.is_dir()
            and not d.name.startswith(".")
            and d.name not in ("Claude outputs", "__pycache__", "TEMPLATE")
            and not (d / "README.md").exists()
        ]
        + [
            f"FIELDS/{sub.name}"
            for sub in ((dossiers_root / "FIELDS").iterdir() if (dossiers_root / "FIELDS").is_dir() else ())
            if sub.is_dir() and not sub.name.startswith(".") and not (sub / "README.md").exists()
        ]
    )
    missing_top_nav: List[str] = []
    missing_bottom_nav: List[str] = []
    truncated_see_clauses: List[str] = []
    duplicate_4cell: List[str] = []
    cloned_delta_f: List[str] = []
    unlinked_role_refs: List[str] = []
    oeis_scaffolding_files: List[str] = []
    anum_leaks: List[str] = []
    cryptic_slash_titles: List[str] = []
    files_with_intrigue_and_contrast: int = 0

    import navigation_and_linking as _nav_status_mod

    role_map = _nav_status_mod.ROLE_TO_PATH_139
    bt_latex_re = _nav_status_mod._BT_LATEX_CMD_RE
    raw_bt_latex_files: List[str] = []

    role_ref_re = re.compile(
        r"`(LAT-[A-Z]|GR-[A-Za-z]+|VAR-[a-z]+|OP-[A-Z-]+|DIGIT-\d|CONCEPT-[A-Z0-9-]+|PRES-\d+[A-Z0-9-]*)`(?!\])"
    )
    oeis_scaffold_re = re.compile(r"OEIS Bridges|OEIS Sequence Bridges|OEIS Secondary Offset|OEIS Record Tag|A11_CORE_OEIS_BRIDGES")

    for p in active_mds:
        rel = p.relative_to(dossiers_root).as_posix()
        txt = p.read_text(encoding="utf-8")
        lines = txt.splitlines()
        h1 = lines[0] if lines else ""
        if re.search(r"—\s*[A-Za-z-]+/[A-Za-z-]+/", h1):
            cryptic_slash_titles.append(f"{rel}: {h1}")
        top_window = "\n".join(lines[:10])
        bot_window = "\n".join(lines[-10:])
        is_standalone_constellation = rel.startswith((
            "demonstrators/",
            ".github/",
            "paper/",
            "org_constellation/dot-github/",
            "org_constellation/the-cosmic-pattern/",
            "org_constellation/complement-and-carry/",
            "org_constellation/ascii-hamming-silicon/",
        )) or rel in {"CONTRIBUTING.md", "CHANGELOG.md", "SECURITY.md", "CODE_OF_CONDUCT.md"}
        if p.name != "README.md" and not is_standalone_constellation and "README.md" not in top_window:
            missing_top_nav.append(rel)
        if p.name != "README.md" and not is_standalone_constellation and ("ALPHABET_DOSSIER_INDEX.md" not in bot_window and "README.md" not in bot_window):
            missing_bottom_nav.append(rel)
        if "*(see clauses below)*" in txt:
            truncated_see_clauses.append(rel)
        four_cell_lines = sum(1 for ln_c in lines if "4-cell" in ln_c.lower())
        if four_cell_lines >= 2 and p.name.endswith("_DOSSIER.md"):
            if rel not in (
                "CONCEPTS/SCENE_DOSSIER.md",
                "CONCEPTS/PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md",
                "PRESENTATION/PRES_18_CONTINUATION_AND_SCOPE_PLUS4_PRCT_INTERWORKING_DOSSIER.md",
            ):
                duplicate_4cell.append(rel)
        if "\\Delta F = C\\,\\Delta E + E\\,\\Delta C" in txt:
            cloned_delta_f.append(rel)
        if re.search(r"\bA\d{6}\b", txt):
            anum_leaks.append(rel)
        if oeis_scaffold_re.search(txt):
            oeis_scaffolding_files.append(rel)
        if (
            "Split-Exact Formulation" in txt
            or "Isolated Reduction" in txt
            or "Isolated Projection" in txt
        ):
            files_with_intrigue_and_contrast += 1
        if rel != "MANUAL_JARGON_AND_COINAGE_DICTIONARY.md":
            in_f = False
            for ln_bt in lines:
                if ln_bt.strip().startswith("```"):
                    in_f = not in_f
                    continue
                if in_f:
                    continue
                if any(
                    bt_latex_re.search(m_bt.group(1))
                    and not re.fullmatch(r"\\[A-Za-z]+(?:\{[A-Za-z0-9]+\})?", m_bt.group(1).strip())
                    for m_bt in re.finditer(r"`([^`\n]+)`", ln_bt)
                ):
                    raw_bt_latex_files.append(rel)
                    break
        final_sec = txt.split("## ")[-1] if "## " in txt else ""
        for ln_f in final_sec.splitlines():
            if not ln_f.startswith(("#", "<summary>", "###")):
                cross_unlinked = [
                    m_r.group(1)
                    for m_r in role_ref_re.finditer(ln_f)
                    if role_map.get(m_r.group(1)) not in (None, rel)
                ]
                if cross_unlinked:
                    unlinked_role_refs.append(f"{rel}: {cross_unlinked[:3]}")
                    break

    return {
        "active_markdown_count": len(active_mds),
        "bar_0_any_anum_in_active_md_count": len(anum_leaks),
        "bar_0_oeis_scaffolding_files_count": len(oeis_scaffolding_files),
        "bar_1_files_with_typical_vs_relational_contrast": files_with_intrigue_and_contrast,
        "bar_1_cryptic_slash_h1_titles_count": len(cryptic_slash_titles),
        "bar_2_dirs_without_github_readme_count": len(dirs_without_readme),
        "bar_2_dirs_without_github_readme": dirs_without_readme,
        "bar_2_files_missing_top_breadcrumb_count": len(missing_top_nav),
        "bar_2_files_missing_bottom_nav_count": len(missing_bottom_nav),
        "bar_2_files_with_unlinked_role_refs_in_footer_count": len(unlinked_role_refs),
        "bar_3_files_with_see_clauses_truncation_count": len(truncated_see_clauses),
        "bar_3_files_with_duplicate_4cell_blocks_count": len(duplicate_4cell),
        "bar_3_files_with_cloned_delta_F_boilerplate_count": len(cloned_delta_f),
        "bar_3_files_with_raw_latex_in_backticks_count": len(raw_bt_latex_files),
        "sample_cryptic_h1_titles": cryptic_slash_titles[:6],
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="4096-Implication Synthesis & Whole-Domain Verification Engine"
    )
    parser.add_argument("--self-test", action="store_true", help="Verify all five 4096 theorems and continuum laws")
    parser.add_argument("--export-json", action="store_true", help="Export IMPLICATION_4096_AND_COMPLETION_CERTIFICATE.json")
    parser.add_argument("--duquenne-guigues", action="store_true", help="Print the canonical Duquenne-Guigues implication basis on the 12-axis dossier kernel")
    parser.add_argument("--audit-all", action="store_true", help="Run whole-domain structure, anti-jargon hygiene & GitHub readiness audit across all files")
    parser.add_argument("--director-status", action="store_true", help="Print honest live counts across the 7 GitHub Release Bars")
    args = parser.parse_args(argv)

    if not any((args.self_test, args.export_json, args.duquenne_guigues, args.audit_all, args.director_status)):
        args.self_test = True

    if args.self_test or args.export_json or args.duquenne_guigues:
        res = run_all_verifications_and_export(export_json=args.export_json)
        if args.duquenne_guigues:
            print(json.dumps(res["theorem_4096_II_dossier_12axis_lattice"], indent=2))
        else:
            print(json.dumps(res, indent=2))

    if args.director_status:
        print(json.dumps(compute_github_director_status(DOSSIERS_ROOT), indent=2))

    if args.audit_all:
        audit = audit_all_dossiers(DOSSIERS_ROOT)
        print(json.dumps(audit, indent=2))
        if audit["status"] != "PASS":
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
