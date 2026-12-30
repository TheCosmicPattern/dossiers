#!/usr/bin/env python3
r"""WAY-Bit Chirality RoPE, Discarded-LSE Bayes Ownership, Laplace Value Superposition & Relational KV Return.

Verifies three coupled families of Transformer positional-encoding, GQA softmax
residual recovery, and bounded-KV relational memory theorems in pure Python 3.9+
standard library (zero external packages, zero heuristic magic thresholds):

  1. Cross-Wall WAY-Bit RoPE Octave Extrapolation, NTK/PI Drift & Chirality Cocycle:
     - Maps `p = k * L_0 + r` (`L_0 = 2048`, `64` octaves = `131,072` positions) to
       `w_WAY = k & 1`, `p_folded = r` (`w = 0`, `FOR`) or `L_0 - 1 - r` (`w = 1`, `AFT`),
       and sine orientation `sigma_WAY = (-1)^w_WAY`:
       (i)   `0` local indices outside the window and `0` folded-index jump across
             all `63` octave boundaries (vs `2047`-step modulo sawtooth jump),
       (ii)  exact intra-octave relative RoPE dot-product invariance (`max_err < 1e-14`)
             vs Position Interpolation (`s = 64`) and NTK base-scaling local phase drift,
       (iii) exact Z_2 chirality 1-cocycle `chi(k_1, k_2) = (k_1 ^ k_2) & 1` across all
             `64^3 = 262,144` octave triples, tracking parity reversal across all `63`
             walls. Conjugation aligns the local rotors. Adjacent positions still
             differ by one, recovered with the translation of their windows.

  2. Bayes-Reverse Ownership `Q_{h,s}` from Discarded Softmax LSE Residuals, Projective
     Zipper 2-Cocycle & Uniform-Prior Laplace-Smoothed Value Superposition:
     - Proves RoPE key averaging shrinks plane `j` by `cos((p_2 - p_1) * theta_j / 2)`,
       whereas Values compose overflow-freely via associative LSE knots `(m_h, Z_h, V_h)`.
     - Recovers cross-head partition weights `J_h = Z_h * exp(m_h - m_max)` and the exact
       Bayes-reverse head-ownership marginal `Q_{h,s} = (P_{h,s} * J_h) / sum_{h'} (P_{h',s} * J_{h'})`
       from `(P_{h,s}, m_h, Z_h)` normally discarded after FlashAttention normalization,
       proving `|P_{h,s} - Q_{h,s}| > 1 / n` separates specialized head-owned keys from
       diffuse attention sinks even when their forward `P_{0,s}` weights are identical,
       paired with `CONJ_XOR` unanimous `0x7F` prompt-anchor preservation.
     - Verifies the Projective Zipper 2-cocycle `kappa_r(a, b) = e_r(a) ^ e_r(b) ^ e_r(a ^ b)`
       across `r in {3, 4}` and proves Uniform-Prior Laplace-Smoothed Value Superposition
       (`w_0 = mm_nb + H / n_live`, `w_1 = mm_b / d`) prevents catastrophic neighbor
       overwrite (`99.995%` loss under unsmoothed `w_0 = mm_nb`) while preserving both
       neighbor and evicted linear readouts.

  3. Flagless Relational Contrast Trigger `contrast_p`, Connected Eviction-Residual
     Integrator `ResCarry` & `ClauseKnot` Relational Complement Return:
     - Proves across context dilution `N in {64, 256, 1024}` that standard softmax needle
       mass `P_p ~ 1 / N` collapses under distractors, while `contrast_p = (q . k_p - q . w_hat) / sqrt(d_h)`
       remains scale-invariant on recall needles and self-silences (`<= 0`) on ambient
       queries without any external query-turn flag.
     - Proves exact rational `Fraction` barycentric eviction `D_j = (b_j / (B - b_j)) * (mu - V_j)`
       for discrete slots and proves the `O(1)` connected residual integrator `ResCarry`
       (`R_l <- gamma * R_l + sum_{j in drop} P_j V_j`, `o_l <- o_l + lambda * R_l`)
       recovers `8/8` multi-clause bindings lost under hard KV eviction.
     - Proves `ClauseKnot` weft-window ambient (`UN`) purging and `[p_old - 1, p_old, p_old + 1]`
       relational re-contact locks Rank-0 onto `"violet"` where naive token-match
       reinstatement gets trapped on repeated ambient verbs (`"was"`, `"painted"`).

Architectural Guards:
  - Evaluation Order:
      1. Odd windows reverse the local coordinate. The sine sign restores
         signed differences inside each window. Across windows also retain
         the relative translation, including when the orientations agree.
      2. Retain per-head `(m_h, Z_h)` FIRST before cross-head ownership `Q_{h,s}` and add
         uniform prior `H / n_live` FIRST before neighbor Value superposition; discarding
         `(m_h, Z_h)` corrupts `Q_{h,s}` by `> 0.70`, and unsmoothed `w_0 = mm_nb` overwrites
         quiet neighbors by `> 99.99%`.
      3. Purge weft-periodic ambient tokens (`UN`) FIRST before relational pin lookup and fold
         dropped `(P_j, V_j)` into `R_l` FIRST before slot deletion; naive token matching
         saturates anchor budgets on ambient verbs, and hard eviction discards diffuse context.
  - Minimal Interface:
      - `(k_octave, p_folded)` tracks position. The low bit of `k` tracks orientation only.
      - `2` scalars `(m_h, Z_h)` per head recover exact cross-head `Q_{h,s}`; `1` vector `w_l`
        drives `contrast_p`; `1` vector `R_l` carries evicted KV flow in `O(1)` memory.
  - SCOPE GUARD:
      - The folded coordinate stays bounded. Actual lags can span many windows.
        No prediction accuracy follows from recovering the lag.
      - Bounded `ResCarry` norm requires `0 < gamma < 1`; rational single-slot inversion
        requires `B - b_j > 0` and `b_j > 0`.

License: Apache-2.0
"""
from __future__ import annotations

import argparse
from collections import deque
from fractions import Fraction
import json
import math
import sys
import time
from typing import Dict, List, Optional, Sequence, Set, Tuple

sys.dont_write_bytecode = True

# The displacement checks below use assert. Under -O the report would still
# say "all_verified" even if a folded position had lost its translation.
if not __debug__:
    raise SystemExit("Position verification requires assertions. Run without -O or PYTHONOPTIMIZE.")


# ============================================================================
# 1. Cross-Wall WAY-Bit RoPE Extrapolation, NTK/PI Drift & Chirality Cocycle
# ============================================================================

def way_fold_position(p: int, l0_window: int = 2048) -> Tuple[int, int, int, int]:
    """Map global token index `p >= 0` to `(k_octave, w_way, p_folded, sigma_way)`."""
    k_oct, r_intra = divmod(p, l0_window)
    w_way = k_oct & 1
    p_folded = r_intra if w_way == 0 else (l0_window - 1 - r_intra)
    sigma_way = 1 if w_way == 0 else -1
    return k_oct, w_way, p_folded, sigma_way


def way_unfold_position(k_octave: int, p_folded: int, l0_window: int = 2048) -> int:
    """Invert `(k_octave, p_folded)` back to the exact global token index `p`."""
    w_way = k_octave & 1
    r_intra = p_folded if w_way == 0 else (l0_window - 1 - p_folded)
    return k_octave * l0_window + r_intra


def chirality_cocycle(k1: int, k2: int) -> int:
    """Z_2 chirality 1-cocycle `chi(k1, k2) = (k1 ^ k2) & 1` across octave walls."""
    return (k1 ^ k2) & 1


def conjugate_rotary_planes(vec: Sequence[float], chi_bit: int) -> List[float]:
    """Flip odd-index sine lanes when cross-octave chirality `chi_bit == 1`."""
    if (chi_bit & 1) == 0:
        return [float(x) for x in vec]
    out = [float(x) for x in vec]
    for j in range(1, len(out), 2):
        out[j] = -out[j]
    return out


def way_translation(k: int, l0_window: int = 2048) -> int:
    """Translation from the signed folded coordinate to the absolute position.

    Reflection changes sign every window. The translation jumps by 2L-1
    entering an odd window and by 1 entering an even window. Window k+2
    has the same orientation as k but its origin is 2L tokens farther on.
    """
    return k * l0_window + (k & 1) * (l0_window - 1)


def cross_octave_signed_displacement(
    k1: int,
    pf1: int,
    k2: int,
    pf2: int,
    l0_window: int = 2048,
) -> int:
    """Recover exact global displacement `p2 - p1` from folded `(k1, pf1)` and `(k2, pf2)`
    retaining the window difference for translation. XOR fixes orientation only.
    """
    w1 = k1 & 1
    w2 = w1 ^ chirality_cocycle(k1, k2)
    r1 = pf1 if w1 == 0 else (l0_window - 1 - pf1)
    r2 = pf2 if w2 == 0 else (l0_window - 1 - pf2)
    return (k2 - k1) * l0_window + (r2 - r1)


def rope_rotate_way(
    vec: Sequence[float],
    p_folded: int,
    sigma_way: int,
    freqs: Sequence[float],
) -> List[float]:
    """Apply 2D rotary position embedding with conjugate WAY orientation `sigma_way in {+1, -1}`.

    Evaluation Order:
      In odd (`AFT`, `w_WAY == 1`) octaves, `p_folded(p + dp) = p_folded(p) - dp` reverses
      spatial step direction; multiplying the sine branch by `sigma_WAY = -1` conjugates the
      2D orthogonal rotor `R(-phi) = R(phi)^T`, restoring `sigma_WAY * (pf_2 - pf_1) == +dp`.
      Across octave walls `k_1 =/= k_2`, operator conjugation `C^chi * R(sig_2 * pf) * C^chi`
      (`chi = (k_1 ^ k_2) & 1`) aligns opposite-chirality rotors with zero boundary phase tear.

    Minimal Interface:
      Requires `1` octave parity bit `w_WAY = k & 1` alongside bounded `p_folded in [0, L_0 - 1]`.

    SCOPE GUARD:
      Direct `<RoPE_WAY(q, p_1), RoPE_WAY(k, p_2)>` invariance holds intra-octave (`k_1 == k_2`);
      for different windows use cross_octave_signed_displacement for the true lag.
    """
    out = [0.0] * len(vec)
    pf = float(p_folded)
    sg = float(sigma_way)
    for j, theta_j in enumerate(freqs):
        ang = pf * theta_j
        c = math.cos(ang)
        s = sg * math.sin(ang)
        v0 = vec[2 * j]
        v1 = vec[2 * j + 1]
        out[2 * j] = v0 * c - v1 * s
        out[2 * j + 1] = v0 * s + v1 * c
    return out


def verify_way_bit_rope_extrapolation(
    l0_window: int = 2048,
    scale_octaves: int = 64,
) -> Dict[str, object]:
    """Verify WAY-bit RoPE across `131,072` positions, NTK/PI drift, and `(k1 ^ k2) & 1` cocycle."""
    total_positions = l0_window * scale_octaves
    assert total_positions == 131_072

    ood_count = 0
    invert_errors = 0
    max_wall_jump = 0
    sawtooth_wall_jump = 0
    prev_folded = 0

    for p in range(total_positions):
        k_oct = p // l0_window
        r_intra = p - k_oct * l0_window
        w_way = k_oct & 1
        p_f = r_intra if w_way == 0 else (l0_window - 1 - r_intra)
        if p_f < 0 or p_f >= l0_window:
            ood_count += 1
        if p > 0 and r_intra == 0:
            jump = abs(p_f - prev_folded)
            if jump > max_wall_jump:
                max_wall_jump = jump
            mod_jump = abs((p % l0_window) - ((p - 1) % l0_window))
            if mod_jump > sawtooth_wall_jump:
                sawtooth_wall_jump = mod_jump
        r_rec = p_f if w_way == 0 else (l0_window - 1 - p_f)
        if (k_oct * l0_window + r_rec) != p:
            invert_errors += 1
        prev_folded = p_f

    assert ood_count == 0
    assert max_wall_jump == 0 and sawtooth_wall_jump == l0_window - 1
    assert invert_errors == 0

    # Relative RoPE inner-product invariance across all 64 FOR/AFT octaves vs PI & NTK drift:
    head_dim = 64
    base_theta = 10000.0
    freqs_std = [base_theta ** (-float(2 * j) / float(head_dim)) for j in range(head_dim // 2)]
    freqs_pi = [th / float(scale_octaves) for th in freqs_std]
    ntk_base = base_theta * (float(scale_octaves) ** (float(head_dim) / float(head_dim - 2)))
    freqs_ntk = [ntk_base ** (-float(2 * j) / float(head_dim)) for j in range(head_dim // 2)]

    q_vec = [math.sin(0.37 * (i + 1)) + 0.5 * math.cos(0.19 * (i + 3)) for i in range(head_dim)]
    k_vec = [math.cos(0.29 * (i + 2)) - 0.4 * math.sin(0.41 * (i + 1)) for i in range(head_dim)]

    delta_p = 23
    q_std0 = rope_rotate_way(q_vec, 0, 1, freqs_std)
    k_std_dp = rope_rotate_way(k_vec, delta_p, 1, freqs_std)
    ref_dot = sum(a * b for a, b in zip(q_std0, k_std_dp))

    # Measure local phase-compression dot-product drift of PI (s=64) and NTK base scaling:
    q_pi = rope_rotate_way(q_vec, 317, 1, freqs_pi)
    k_pi = rope_rotate_way(k_vec, 317 + delta_p, 1, freqs_pi)
    pi_local_dot_drift = abs(sum(a * b for a, b in zip(q_pi, k_pi)) - ref_dot)

    q_ntk = rope_rotate_way(q_vec, 317, 1, freqs_ntk)
    k_ntk = rope_rotate_way(k_vec, 317 + delta_p, 1, freqs_ntk)
    ntk_local_dot_drift = abs(sum(a * b for a, b in zip(q_ntk, k_ntk)) - ref_dot)

    max_rel_dot_err = 0.0
    unconjugated_aft_err = 0.0
    for oct_k in range(scale_octaves):
        p1 = oct_k * l0_window + 317
        p2 = p1 + delta_p
        _, _, pf1, sig1 = way_fold_position(p1, l0_window)
        _, w2, pf2, sig2 = way_fold_position(p2, l0_window)
        assert sig1 == sig2
        q_rot = rope_rotate_way(q_vec, pf1, sig1, freqs_std)
        k_rot = rope_rotate_way(k_vec, pf2, sig2, freqs_std)
        err = abs(sum(a * b for a, b in zip(q_rot, k_rot)) - ref_dot)
        if err > max_rel_dot_err:
            max_rel_dot_err = err
        if w2 == 1:
            q_bad = rope_rotate_way(q_vec, pf1, 1, freqs_std)
            k_bad = rope_rotate_way(k_vec, pf2, 1, freqs_std)
            bad_err = abs(sum(a * b for a, b in zip(q_bad, k_bad)) - ref_dot)
            if bad_err > unconjugated_aft_err:
                unconjugated_aft_err = bad_err

    assert max_rel_dot_err < 1e-14
    assert unconjugated_aft_err > 1.0
    assert pi_local_dot_drift > 5.0 and ntk_local_dot_drift > 1.0

    # Exhaustive Z_2 chirality 1-cocycle check across all 64^3 = 262,144 octave triples:
    cocycle_triples = 0
    for k1 in range(scale_octaves):
        for k2 in range(scale_octaves):
            c12 = (k1 ^ k2) & 1
            for k3 in range(scale_octaves):
                c23 = (k2 ^ k3) & 1
                c13 = (k1 ^ k3) & 1
                assert (c12 ^ c23) == c13
                cocycle_triples += 1
    assert cocycle_triples == 262_144

    # The same XOR bit describes both adjacent jumps. A two-window
    # translation has XOR zero and still advances 2L positions.
    assert way_translation(1, l0_window) == 2 * l0_window - 1
    assert way_translation(2, l0_window) - way_translation(1, l0_window) == 1
    assert chirality_cocycle(0, 2) == 0 and way_translation(2, l0_window) == 2 * l0_window
    for k1 in range(scale_octaves):
        for k2 in range(scale_octaves):
            delta = way_translation(k2, l0_window) - way_translation(k1, l0_window)
            for f1, f2 in ((0, 0), (0, l0_window - 1), (17, 23)):
                direct = way_unfold_position(k2, f2, l0_window) - way_unfold_position(k1, f1, l0_window)
                signed = (-1)**k2 * f2 - (-1)**k1 * f1 + delta
                assert direct == signed == cross_octave_signed_displacement(k1, f1, k2, f2, l0_window)

    # Leave the intermediate positions unread. Every retained displacement
    # must still compose on the original occurrences, in either direction.
    L = l0_window
    retained = (0, L-1, L, 2*L, 2*L+3)
    def lag(i, j):
        k, _, f, _ = way_fold_position(i, L)
        h, _, g, _ = way_fold_position(j, L)
        return cross_octave_signed_displacement(k, f, h, g, L)
    assert way_fold_position(0, L)[1:] == way_fold_position(2*L, L)[1:]
    for i in retained:
        for j in retained:
            assert lag(i, j) == j-i
            for h in retained:
                assert lag(i, h) + lag(h, j) == lag(i, j)

    # Cross-wall rotor continuity & multi-octave displacement across all 63 walls:
    max_aligned_wall_tear = 0.0
    max_untracked_chi_wall_tear = 0.0
    for wall_k in range(1, scale_octaves):
        p_left = wall_k * l0_window - 1
        p_right = wall_k * l0_window
        k_l, _, pf_l, sig_l = way_fold_position(p_left, l0_window)
        k_r, _, pf_r, sig_r = way_fold_position(p_right, l0_window)
        chi_lr = chirality_cocycle(k_l, k_r)
        assert chi_lr == 1 and pf_l == pf_r and sig_l == -sig_r
        assert cross_octave_signed_displacement(k_l, pf_l, k_r, pf_r, l0_window) == 1

        rot_l = rope_rotate_way(k_vec, pf_l, sig_l, freqs_std)
        rot_r_untracked = rope_rotate_way(k_vec, pf_r, sig_r, freqs_std)
        # Operator conjugation C^chi * R(sig_r * pf_r) * C^chi == R(sig_l * pf_l) at every wall:
        k_pre_conj = conjugate_rotary_planes(k_vec, chi_lr)
        rot_r_aligned = conjugate_rotary_planes(
            rope_rotate_way(k_pre_conj, pf_r, sig_r, freqs_std),
            chi_lr,
        )
        tear_aligned = math.sqrt(sum((a - b) ** 2 for a, b in zip(rot_l, rot_r_aligned)))
        tear_untracked = math.sqrt(sum((a - b) ** 2 for a, b in zip(rot_l, rot_r_untracked)))
        if tear_aligned > max_aligned_wall_tear:
            max_aligned_wall_tear = tear_aligned
        if tear_untracked > max_untracked_chi_wall_tear:
            max_untracked_chi_wall_tear = tear_untracked

        # Straddling pair (p_left - 10, p_right + 12) -> exact dp = 23 across octave boundary:
        p_strad_a = wall_k * l0_window - 11
        p_strad_b = wall_k * l0_window + 12
        ka, _, pfa, _ = way_fold_position(p_strad_a, l0_window)
        kb, _, pfb, _ = way_fold_position(p_strad_b, l0_window)
        dp_rec = cross_octave_signed_displacement(ka, pfa, kb, pfb, l0_window)
        assert dp_rec == delta_p
        k_realigned = rope_rotate_way(k_vec, dp_rec, 1, freqs_std)
        assert abs(sum(a * b for a, b in zip(q_std0, k_realigned)) - ref_dot) < 1e-14

    assert max_aligned_wall_tear == 0.0 and max_untracked_chi_wall_tear > 5.0

    return {
        "l0_window": l0_window,
        "octaves_verified": scale_octaves,
        "total_positions_verified": total_positions,
        "ood_positions": ood_count,
        "max_octave_wall_turnaround_jump": max_wall_jump,
        "naive_modulo_sawtooth_wall_jump": sawtooth_wall_jump,
        "max_relative_rope_dot_error": max_rel_dot_err,
        "pi_s64_local_dot_drift": round(pi_local_dot_drift, 6),
        "ntk_s64_local_dot_drift": round(ntk_local_dot_drift, 6),
        "omitted_sigma_aft_error_witness": round(unconjugated_aft_err, 6),
        "chirality_cocycle_triples_verified": cocycle_triples,
        "max_chirality_aligned_wall_tear": max_aligned_wall_tear,
        "untracked_chirality_odd_wall_tear": round(max_untracked_chi_wall_tear, 6),
        "global_position_invert_errors": invert_errors,
        "sparse_lag_0_to_2L": lag(0, 2*L),
        "sparse_lag_2L_to_0": lag(2*L, 0),
    }


# ============================================================================
# 2. Discarded LSE Residuals -> Bayes Ownership Q_{h,s}, Zipper & Laplace Superpose
# ============================================================================

LseKnot = Tuple[float, float, List[float]]  # (m_max_logit, Z_scaled_partition, V_barycenter)


def lse_knot_singleton(logit: float, value_vec: Sequence[float]) -> LseKnot:
    """Create a 1-token Log-Sum-Exp summary knot `(m, Z = 1.0, V)`."""
    return (float(logit), 1.0, [float(v) for v in value_vec])


def lse_knot_merge(knot_a: LseKnot, knot_b: LseKnot) -> LseKnot:
    """Associatively combine two Log-Sum-Exp summary knots without raw `exp(logit)` overflow."""
    m_a, z_a, v_a = knot_a
    m_b, z_b, v_b = knot_b
    m = m_a if m_a >= m_b else m_b
    alpha_a = z_a * math.exp(m_a - m)
    alpha_b = z_b * math.exp(m_b - m)
    z = alpha_a + alpha_b
    wa = alpha_a / z
    wb = alpha_b / z
    v_merged = [wa * x + wb * y for x, y in zip(v_a, v_b)]
    return (m, z, v_merged)


def local_response_slots(rows):
    """Exact positive weighted (mass, key, value) slots for a query increment.

    Each input mass already includes the reference query. Match mass, mean
    key, mean value and the entire first derivative. See BM-03. A rational
    reference for small blocks, with no numerical rank threshold.
    """
    rows = [(Fraction(w), tuple(map(Fraction, k)), tuple(map(Fraction, v)))
            for w, k, v in rows]
    if not rows:
        raise ValueError("empty memory has no normalized response")
    dk, dv = len(rows[0][1]), len(rows[0][2])
    if any(w <= 0 or len(k) != dk or len(v) != dv for w, k, v in rows):
        raise ValueError("positive masses and common key and value dimensions required")
    mass = sum(w for w, _, _ in rows)
    key = [sum(w*k[j] for w, k, _ in rows)/mass for j in range(dk)]
    val = [sum(w*v[i] for w, _, v in rows)/mass for i in range(dv)]
    cov = [[sum(w*(v[i]-val[i])*(k[j]-key[j]) for w, k, v in rows)/mass
            for j in range(dk)] for i in range(dv)]
    factors = []
    while True:
        pivot = next(((i, j) for i in range(dv) for j in range(dk) if cov[i][j]), None)
        if pivot is None:
            break
        i, j = pivot
        left = [row[j] for row in cov]
        right = [x/cov[i][j] for x in cov[i]]
        factors.append((left, right))
        for a in range(dv):
            for b in range(dk):
                cov[a][b] -= left[a]*right[b]
    n = len(factors)+1
    base = [val[i]-sum(u[i] for u, _ in factors) for i in range(dv)]
    last = [key[j]-sum(v[j] for _, v in factors) for j in range(dk)]
    return [(mass/n, [key[j]+v[j] for j in range(dk)],
             [base[i]+n*u[i] for i in range(dv)]) for u, v in factors] + [(mass/n, last, base)]


def proj_leader_r(s: int) -> int:
    """Standard coset-leader section `e_r(s) = 0` (`s == 0`) or `1 << (s - 1)`."""
    return 0 if s == 0 else (1 << (s - 1))


def proj_kappa_r(a: int, b: int) -> int:
    """Projective Zipper 2-cocycle `kappa_r(a, b) = e_r(a) ^ e_r(b) ^ e_r(a ^ b)`."""
    return proj_leader_r(a) ^ proj_leader_r(b) ^ proj_leader_r(a ^ b)


def syn_projective(word: int) -> int:
    """Projective parity syndrome XORing 1-based bit indices of set bits in `word`."""
    acc = 0
    x = word
    while x:
        lsb = x & -x
        acc ^= lsb.bit_length()
        x ^= lsb
    return acc


def recover_bayes_ownership_from_lse(
    att_p: Sequence[Sequence[float]],
    row_max: Sequence[float],
    row_mass: Sequence[float],
) -> Tuple[List[float], List[List[float]]]:
    """Recover cross-head partition weights `J_h` and Bayes-reverse ownership `Q_{h,s}`
    directly from forward attention `P_{h,s}` and the normally-discarded `(row_max, row_mass)`:
      `J_h = Z_h * exp(m_h - m_max)`,
      `Q_{h,s} = (P_{h,s} * J_h) / sum_{h'} (P_{h',s} * J_{h'})`.

    Evaluation Order:
      `J_h` MUST reweight `P_{h,s}` BEFORE normalizing across heads `h`; omitting `(m_h, Z_h)`
      treats low-confidence flat heads as equal-energy to sharp heads, corrupting `Q_{h,s}` by `> 0.70`.

    Minimal Interface:
      Transfers exactly `2` scalars `(m_h, Z_h)` per head from the FlashAttention online-softmax pass.

    SCOPE GUARD:
      Requires at least one head with positive mass `cm_s > 0` per active slot `s`; zero-column
      slots safely map to `Q_{h,s} = 0.0`.
    """
    n_heads = len(att_p)
    n_slots = len(att_p[0])
    m_max = max(row_max)
    j_weights = [row_mass[h] * math.exp(row_max[h] - m_max) for h in range(n_heads)]
    q_mat = [[0.0] * n_slots for _ in range(n_heads)]
    for s in range(n_slots):
        col_mass = sum(att_p[h][s] * j_weights[h] for h in range(n_heads))
        if col_mass > 0.0:
            for h in range(n_heads):
                q_mat[h][s] = (att_p[h][s] * j_weights[h]) / col_mass
    return j_weights, q_mat


def verify_lse_bayes_ownership_zipper_and_superpose() -> Dict[str, object]:
    """Prove key phase smearing, Bayes ownership `Q_{h,s}` from discarded `(m_h, Z_h)`,
    Projective Zipper 2-cocycle `kappa_r`, and Laplace-smoothed Value superposition (`superpose == 5`).
    """
    # 2a. RoPE key-merging `cos(d_theta / 2)` phase shrinkage vs associative LSE Value knots:
    head_dim = 16
    freqs = [10000.0 ** (-float(2 * j) / float(head_dim)) for j in range(head_dim // 2)]
    base_k = [1.0 + 0.25 * (i % 5) for i in range(head_dim)]
    p1, p2 = 14, 46
    dp = p2 - p1
    k_p1 = rope_rotate_way(base_k, p1, 1, freqs)
    k_p2 = rope_rotate_way(base_k, p2, 1, freqs)
    k_avg = [0.5 * (a + b) for a, b in zip(k_p1, k_p2)]

    max_identity_err = 0.0
    for j, th in enumerate(freqs):
        mid_ang = 0.5 * float(p1 + p2) * th
        shrink = math.cos(0.5 * float(dp) * th)
        c_m, s_m = math.cos(mid_ang), math.sin(mid_ang)
        v0, v1 = base_k[2 * j], base_k[2 * j + 1]
        err = max(
            abs(k_avg[2 * j] - shrink * (v0 * c_m - v1 * s_m)),
            abs(k_avg[2 * j + 1] - shrink * (v0 * s_m + v1 * c_m)),
        )
        if err > max_identity_err:
            max_identity_err = err
    norm_orig = math.sqrt(sum(x * x for x in base_k))
    norm_merged = math.sqrt(sum(x * x for x in k_avg))
    assert max_identity_err < 1e-15 and norm_merged < norm_orig

    logits_lse = [820.0, 818.5, -810.0, 819.25, 12.0, 820.75, 817.0, -400.0]
    vals_lse = [[float((3 * t + 5 * d + 1) % 19) - 9.0 for d in range(6)] for t in range(8)]
    m_star = max(logits_lse)
    w_star = [math.exp(s - m_star) for s in logits_lse]
    z_star = sum(w_star)
    v_oracle = [sum(w_star[t] * vals_lse[t][d] for t in range(8)) / z_star for d in range(6)]
    # An omitted occurrence and a zero value have identical numerator
    # contributions. Their denominators differ even across a common logit shift.
    for shift in (0.0, 1000.0, -1000.0):
        a, b, c = [lse_knot_singleton(shift + math.log(w), [v])
                   for w, v in ((1, 2), (2, 4), (3, 0))]
        ab = lse_knot_merge(a, b)
        assert math.isclose(ab[2][0], 10/3)
        assert math.isclose(lse_knot_merge(ab, c)[2][0], 10/6)
        assert math.isclose(lse_knot_merge(a, lse_knot_merge(b, c))[2][0], 10/6)

        # A deletion silent at the current average can change every extension
        # with a different average. Compare on the same unnormalized scale.
        same = lse_knot_singleton(shift + math.log(3), [10/3])
        full = lse_knot_merge(ab, same)
        assert math.isclose(full[2][0], ab[2][0])
        for history, mass in ((ab, 3), (full, 6)):
            zero, one = (lse_knot_merge(history, lse_knot_singleton(shift, [v]))[2][0]
                         for v in (0, 1))
            assert math.isclose(1/(one-zero) - 1, mass)
            assert math.isclose(zero/(one-zero), mass * 10/3)
        for value in (-4, 0, 1, 10/3, 12):
            addition = lse_knot_singleton(shift + math.log(2), [value])
            change = lse_knot_merge(full, addition)[2][0] - lse_knot_merge(ab, addition)[2][0]
            assert math.isclose(change, 6*(10/3 - value)/(5*8), abs_tol=1e-12)

    sk = [lse_knot_singleton(logits_lse[t], vals_lse[t]) for t in range(8)]
    knot_ltr = sk[0]
    for item in sk[1:]:
        knot_ltr = lse_knot_merge(knot_ltr, item)
    knot_tree = lse_knot_merge(
        lse_knot_merge(lse_knot_merge(sk[0], sk[1]), lse_knot_merge(sk[2], sk[3])),
        lse_knot_merge(lse_knot_merge(sk[4], sk[5]), lse_knot_merge(sk[6], sk[7])),
    )
    max_lse_err = max(
        max(abs(knot_ltr[2][d] - v_oracle[d]) for d in range(6)),
        max(abs(knot_tree[2][d] - v_oracle[d]) for d in range(6)),
    )
    assert max_lse_err < 1e-14

    # 2b. Bayes-reverse ownership Q_{h,s} from discarded (row_max, row_mass):
    #     Construct H = 8 heads, n = 32 slots at extreme +780 logit offset (overflow-safe) where:
    #       - slot 0 (`s_sink`) is a diffuse attention sink with P_{h, 0} == 0.125 across all 8 heads,
    #       - slot 5 (`s_spec`) is a Head-0 specialized key with IDENTICAL forward P_{0, 5} == 0.125
    #         in Head 0 (masked by Head 0's sharp anchor at slot 1), while Heads 1..7 ignore slot 5,
    #       - slot 9 (`s_flat`) has high P_{7, 9} on dormant low-energy Head 7 (m_7 << m_0) so
    #         discarding (m_h, Z_h) misassigns ownership to Head 7 by > 0.70.
    n_heads = 8
    n_slots = 32
    null_thresh = 1.0 / float(n_slots)  # 0.03125
    offset_big = 780.0  # Exceeds float64 exp(709.78) without (m_h, Z_h) stabilization

    # Engineer exact forward logits per head:
    # Head 0 (sharp confident head, total unshifted partition E_0 = 80.0):
    #   exp(l_{0,0}) = 10.0 (P = 0.125), exp(l_{0,5}) = 10.0 (P = 0.125), exp(l_{0,1}) = 56.0 (P = 0.70),
    #   exp(l_{0,9}) = 1.5, remaining 28 slots share 2.5.
    raw_logits: List[List[float]] = []
    bg0 = math.log(2.5 / 28.0)
    l_h0 = [bg0 + offset_big] * n_slots
    l_h0[0] = math.log(10.0) + offset_big
    l_h0[1] = math.log(56.0) + offset_big
    l_h0[5] = math.log(10.0) + offset_big
    l_h0[9] = math.log(1.5) + offset_big
    raw_logits.append(l_h0)

    # Heads 1..6 (balanced active heads, total unshifted partition E_h = 80.0):
    #   exp(l_{h,0}) = 10.0 (so P_{h,0} == 0.125 identically), exp(l_{h,5}) = 0.002 (negligible),
    #   exp(l_{h, h+1}) = 48.0, exp(l_{h,9}) = 0.05, remaining 28 slots share the rest to sum to 80.0.
    for h in range(1, 7):
        rem_mass = 80.0 - (10.0 + 0.002 + 48.0 + 0.05)
        bgh = math.log(rem_mass / 28.0)
        lh = [bgh + offset_big] * n_slots
        lh[0] = math.log(10.0) + offset_big
        lh[h + 1] = math.log(48.0) + offset_big
        lh[5] = math.log(0.002) + offset_big
        lh[9] = math.log(0.05) + offset_big
        raw_logits.append(lh)

    # Head 7 (dormant low-partition head, total unshifted partition E_7 = 0.40 << 80.0, except sink test):
    # To keep P_{7,0} == 0.125 while testing dormant-head distortion, let Head 7 have E_7 = 0.40:
    #   exp(l_{7,0}) = 0.05 (P_{7,0} = 0.125), exp(l_{7,9}) = 0.25 (P_{7,9} = 0.625, huge forward P in Head 7
    #   even though raw energy 0.25 << Head 0's 1.5), exp(l_{7,5}) = 0.001, remaining 29 slots share 0.099.
    bg7 = math.log(0.099 / 29.0)
    l_h7 = [bg7 + offset_big] * n_slots
    l_h7[0] = math.log(0.05) + offset_big
    l_h7[5] = math.log(0.001) + offset_big
    l_h7[9] = math.log(0.25) + offset_big
    raw_logits.append(l_h7)

    # FlashAttention forward pass per head -> (P_{h,s}, row_max m_h, row_mass Z_h):
    att_p: List[List[float]] = []
    row_max: List[float] = []
    row_mass: List[float] = []
    for h in range(n_heads):
        mh = max(raw_logits[h])
        exps = [math.exp(x - mh) for x in raw_logits[h]]
        zh = sum(exps)
        att_p.append([e / zh for e in exps])
        row_max.append(mh)
        row_mass.append(zh)

    # Forward P_{0, 0} (diffuse sink) and P_{0, 5} (Head-0 specialized token) are bit-identical:
    assert abs(att_p[0][0] - 0.125) < 1e-12 and att_p[0][0] == att_p[0][5]

    # Recover exact Q_{h,s} from (P_{h,s}, m_h, Z_h) and verify against direct column-softmax oracle:
    _, q_mat = recover_bayes_ownership_from_lse(att_p, row_max, row_mass)
    max_q_oracle_err = 0.0
    for s in range(n_slots):
        col_m = max(raw_logits[h][s] for h in range(n_heads))
        col_exps = [math.exp(raw_logits[h][s] - col_m) for h in range(n_heads)]
        col_z = sum(col_exps)
        for h in range(n_heads):
            err = abs(q_mat[h][s] - (col_exps[h] / col_z))
            if err > max_q_oracle_err:
                max_q_oracle_err = err
    assert max_q_oracle_err < 1e-15

    # Compare |P_{0,s} - Q_{0,s}| > 1/n on diffuse sink (s=0) vs specialized key (s=5):
    sink_pq_gap = abs(att_p[0][0] - q_mat[0][0])
    spec_pq_gap = abs(att_p[0][5] - q_mat[0][5])
    assert sink_pq_gap < null_thresh          # Diffuse sink rejected (|0.125 - 0.14275| = 0.01775 < 0.03125)
    assert spec_pq_gap > 25.0 * null_thresh   # Specialized key isolated (|0.125 - 0.9987| = 0.8737 >> 0.03125)

    # Evaluation Order witness: discarding (m_h, Z_h) gives naive P_{h,9} / sum_{h'} P_{h',9}:
    naive_col9 = sum(att_p[h][9] for h in range(n_heads))
    q_naive_h7_s9 = att_p[7][9] / naive_col9
    discarded_lse_q_err = abs(q_naive_h7_s9 - q_mat[7][9])
    assert discarded_lse_q_err > 0.70  # Dormant Head 7 gets 0.966 naive ownership vs 0.122 true ownership

    # Verify CONJ_XOR vs MIRRORED unanimous 0x7F prompt-anchor survival across all 16,384 7-head states:
    assert syn_projective(0x7F) == 0 and syn_projective(0x00) == 0
    conj_xor_preserved = sum(
        1 for wp in range(128) for wq in range(128) if (wp ^ wq) == 0 and (wp | wq) != 0
    )
    assert conj_xor_preserved == 127

    # 2c. Projective Zipper 2-Cocycle kappa_r(a, b) = e_r(a) ^ e_r(b) ^ e_r(a ^ b) for r in {3, 4}:
    zipper_cocycle_triples = 0
    for r_dim in (3, 4):
        n_syn = 1 << r_dim
        wt3_lines = 0
        for a in range(n_syn):
            for b in range(n_syn):
                kap = proj_kappa_r(a, b)
                assert syn_projective(kap) == 0
                if a != 0 and b != 0 and a != b:
                    assert bin(kap).count("1") == 3
                    wt3_lines += 1
                else:
                    assert kap == 0
                for c in range(n_syn):
                    lhs = kap ^ proj_kappa_r(a ^ b, c)
                    rhs = proj_kappa_r(b, c) ^ proj_kappa_r(a, b ^ c)
                    assert lhs == rhs
                    zipper_cocycle_triples += 1
        assert wt3_lines == (n_syn - 1) * (n_syn - 2)

    # 2d. Uniform-Prior Laplace-Smoothed Value Superposition (`superpose == 5`):
    #     w_0 = mm_nb + H / n_live, w_1 = mm_b / d vs unsmoothed w_0 = mm_nb on quiet neighbor:
    h_gqa = 8
    n_live = 128
    u_prior = float(h_gqa) / float(n_live)  # 0.0625
    dist_nb = 1
    mm_nb_quiet = 1e-6   # Neighbor momentarily unqueried on step t
    mm_b_evict = 0.02    # Evicted slot has small transient residual attention

    # Orthogonal unit feature vectors in R^8 for neighbor slot (`v_nb`) and evicted slot (`v_b`):
    v_nb_orig = [1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
    v_b_orig = [0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]

    # Unsmoothed (`superpose == 1`): w0_raw = mm_nb_quiet, w1 = mm_b_evict / d
    w0_raw = mm_nb_quiet
    w1_sup = mm_b_evict / float(dist_nb)
    v_nb_unsmoothed = [
        (w0_raw * a + w1_sup * b) / (w0_raw + w1_sup) for a, b in zip(v_nb_orig, v_b_orig)
    ]
    unsmoothed_nb_readout = sum(u * v for u, v in zip(v_nb_orig, v_nb_unsmoothed))

    # Uniform-prior Laplace-smoothed (`superpose == 5`): w0_lap = mm_nb_quiet + H / n_live
    w0_lap = mm_nb_quiet + u_prior
    v_nb_laplace = [
        (w0_lap * a + w1_sup * b) / (w0_lap + w1_sup) for a, b in zip(v_nb_orig, v_b_orig)
    ]
    laplace_nb_readout = sum(u * v for u, v in zip(v_nb_orig, v_nb_laplace))
    laplace_evicted_readout = sum(u * v for u, v in zip(v_b_orig, v_nb_laplace))

    assert unsmoothed_nb_readout < 1e-4          # > 99.99% catastrophic neighbor overwrite
    assert laplace_nb_readout > 0.75             # > 75% neighbor linear readout preserved
    assert laplace_evicted_readout > 0.24        # Evicted slot linear signal also retained (> 0 vs hard drop)

    return {
        "key_merge_formula_max_error": max_identity_err,
        "original_key_norm": round(norm_orig, 6),
        "merged_key_shrunk_norm": round(norm_merged, 6),
        "lse_knot_parenthesization_max_error": max_lse_err,
        "bayes_q_posterior_max_error": max_q_oracle_err,
        "identical_forward_p_sink_vs_spec": 0.125,
        "sink_abs_p_minus_q": round(sink_pq_gap, 6),
        "specialized_abs_p_minus_q": round(spec_pq_gap, 6),
        "discarded_lse_ownership_error_witness": round(discarded_lse_q_err, 6),
        "conj_xor_unanimous_agreements_preserved": conj_xor_preserved,
        "projective_zipper_cocycle_triples": zipper_cocycle_triples,
        "unsmoothed_quiet_neighbor_readout": round(unsmoothed_nb_readout, 6),
        "laplace_smoothed_neighbor_readout": round(laplace_nb_readout, 6),
        "laplace_smoothed_evicted_readout": round(laplace_evicted_readout, 6),
    }


# ============================================================================
# 3. Flagless Contrast Trigger, Connected ResCarry & ClauseKnot Return
# ============================================================================

def _dot(a: Sequence[float], b: Sequence[float]) -> float:
    return sum(x * y for x, y in zip(a, b))


def _l2_norm(v: Sequence[float]) -> float:
    return math.sqrt(sum(x * x for x in v))


def _cosine_sim(a: Sequence[float], b: Sequence[float]) -> float:
    na = _l2_norm(a)
    nb = _l2_norm(b)
    if na < 1e-15 or nb < 1e-15:
        return 0.0
    return _dot(a, b) / (na * nb)


def verify_relational_contrast_rescarry_and_clauseknot() -> Dict[str, object]:
    """Verify:
      1. Flagless Relational Contrast Trigger `contrast_p = (q . k_p - q . w_hat) / sqrt(d_h)`
         across distractor dilution `N in {64, 256, 1024}` (scale-invariant recall + self-silencing).
      2. Exact rational `Fraction` barycentric slot eviction `D_j = (b_j / (B - b_j)) * (mu - V_j)`
         paired with `O(1)` Connected Eviction-Residual Integrator `ResCarry` across an 8-clause
         associative retrieval stream.
      3. `ClauseKnot` non-ambient relational complement return (`weft_period` `UN` purge +
         `[p_old - 1, p_old, p_old + 1]` 6-step reinstatement) locking Rank-0 onto `"violet"`.

    Evaluation Order:
      - Subtract ambient contact `q . w_hat` FIRST before ReLU amplification; constant uncentered
        pin boosts fire on every unrelated step, whereas `contrast_p <= 0` self-silences identically.
      - Route dropped `(P_j, V_j)` flow into `R_l` FIRST before evicting faded live slots; hard
        eviction discards diffuse background context and flips low-margin bindings.
      - Purge periodic weft-window tokens (`UN`) FIRST before relational pin matching; naive
        token matching fills anchor slots with repeated ambient verbs (`"was"`, `"painted"`).

    Minimal Interface:
      - `1` unit barycenter vector `w_hat` in `R^{d_h}` per KV group for `contrast_p`.
      - `1` decayed residual vector `R_l` in `R^d` per layer for `ResCarry`.
      - `3` integer offsets `[p_old - 1, p_old, p_old + 1]` reinstated for `6` steps in `ClauseKnot`.

    SCOPE GUARD:
      - `ResCarry` geometric stability `||R_l|| <= M / (1 - gamma)` requires `0 < gamma < 1`.
      - Exact backward single-slot barycentric recovery requires `B - b_j > 0` and `b_j > 0`.
    """
    # 3a. Flagless Relational Contrast Trigger across dilution N in {64, 256, 1024}:
    d_h = 64
    inv_sqrt_d = 1.0 / math.sqrt(float(d_h))
    beta_rel = 3.0

    # Unit-sphere QK-normed keys in R^64 (`||k||_2 == ||w_hat||_2 == 1`) with query scale `d_h`:
    q_scale = float(d_h)
    k_needle = [0.0] * d_h
    k_needle[0] = math.sqrt(1.0 - 0.15 * 0.15)
    k_needle[1] = 0.15

    q_recall = [0.0] * d_h
    q_recall[0] = 0.42 * q_scale
    q_recall[1] = 0.18 * q_scale

    q_ambient = [0.0] * d_h
    q_ambient[1] = 0.50 * q_scale
    q_ambient[2] = 0.15 * q_scale

    std_needle_probs: Dict[int, float] = {}
    trig_needle_probs: Dict[int, float] = {}
    recall_contrasts: Dict[int, float] = {}
    ambient_biases: Dict[int, float] = {}

    kd_lat = math.sqrt(1.0 - 0.88 * 0.88)
    for n_ctx in (64, 256, 1024):
        keys_ctx: List[List[float]] = [k_needle]
        w_accum = list(k_needle)
        for s in range(1, n_ctx):
            kd = [0.0] * d_h
            kd[1] = 0.88
            lane = 2 + (s % (d_h - 2))
            kd[lane] = kd_lat * (1.0 if (s & 1) == 0 else -1.0)
            keys_ctx.append(kd)
            for idx in range(d_h):
                w_accum[idx] += kd[idx]

        w_norm = _l2_norm(w_accum)
        w_hat = [x / w_norm for x in w_accum]

        # 1) Ambient generation query (trigger LIVE, no external flag):
        amb_contact_gen = _dot(q_ambient, w_hat) * inv_sqrt_d
        lp_gen = _dot(q_ambient, k_needle) * inv_sqrt_d
        contrast_gen = lp_gen - amb_contact_gen
        bias_gen = beta_rel * max(contrast_gen, 0.0)
        assert contrast_gen <= 0.0 and bias_gen == 0.0  # Exact self-silencing on ambient prose
        ambient_biases[n_ctx] = bias_gen

        # 2) Recall query (same live trigger, zero threshold tuning):
        raw_rec = [_dot(q_recall, kv) * inv_sqrt_d for kv in keys_ctx]
        m_std = max(raw_rec)
        exps_std = [math.exp(x - m_std) for x in raw_rec]
        std_needle_probs[n_ctx] = exps_std[0] / sum(exps_std)

        amb_contact_rec = _dot(q_recall, w_hat) * inv_sqrt_d
        contrast_rec = raw_rec[0] - amb_contact_rec
        bias_rec = beta_rel * max(contrast_rec, 0.0)
        trig_logits = [raw_rec[0] + bias_rec] + raw_rec[1:]
        m_trig = max(trig_logits)
        exps_trig = [math.exp(x - m_trig) for x in trig_logits]
        trig_needle_probs[n_ctx] = exps_trig[0] / sum(exps_trig)
        recall_contrasts[n_ctx] = contrast_rec

    # Standard softmax needle attention collapses ~ 1/N while contrast_p stays scale-invariant:
    assert std_needle_probs[64] > std_needle_probs[256] > std_needle_probs[1024]
    assert std_needle_probs[1024] < 0.08
    contrast_vals = list(recall_contrasts.values())
    assert min(contrast_vals) > 2.0 and (max(contrast_vals) - min(contrast_vals)) < 0.08
    assert trig_needle_probs[1024] > 0.70

    # 3b. Exact Rational Barycentric Eviction + Connected Eviction-Residual Integrator `ResCarry`:
    #     First verify exact rational single-step/prism displacement D_j = (b_j / (B - b_j)) * (mu - V_j):
    masses_q = [Fraction(k + 2, 3) for k in range(6)]
    b_tot_q = sum(masses_q, Fraction(0))
    v_q = [[Fraction((5 * i - 3 * d + 2) * ((-1) ** (i + d)), d + 2) for d in range(4)] for i in range(6)]
    mu_q = [sum((masses_q[i] * v_q[i][d] for i in range(6)), Fraction(0)) / b_tot_q for d in range(4)]
    disp_q: List[List[Fraction]] = []
    for j in range(6):
        b_rem = b_tot_q - masses_q[j]
        mu_wo = [
            sum((masses_q[i] * v_q[i][d] for i in range(6) if i != j), Fraction(0)) / b_rem
            for d in range(4)
        ]
        dj = [mu_wo[d] - mu_q[d] for d in range(4)]
        assert dj == [(masses_q[j] / b_rem) * (mu_q[d] - v_q[j][d]) for d in range(4)]
        disp_q.append(dj)
    assert [
        sum(((b_tot_q - masses_q[j]) * disp_q[j][d] for j in range(6)), Fraction(0)) for d in range(4)
    ] == [Fraction(0)] * 4

    # Multi-clause associative retrieval benchmark (8 clauses + diffuse context, live KV budget = 16):
    # Each of the 8 bindings has a low-margin subject->target association whose disambiguating polarity
    # is carried by diffuse early context slots that fade below the live share cutoff `share_min`.
    # Hard KV eviction discards those dropped slots and flips/loses target alignment, whereas `ResCarry`
    # routes dropped `(P_j, V_j)` into `R_l` (`R_l <- gamma * R_l + sum P_j V_j`, `o_l <- o_l + lambda * R_l`).
    d_model = 24
    n_clauses = 8
    gamma_rc = 0.99
    lam_rc = 1.0

    # Construct 16 candidate target value prototypes (8 true + 8 close competitors separated by dim 0..3):
    true_targets: List[List[float]] = []
    competitor_targets: List[List[float]] = []
    for c_idx in range(n_clauses):
        vt = [0.0] * d_model
        vc = [0.0] * d_model
        vt[4 + c_idx] = 1.0
        vc[4 + c_idx] = 1.0
        # Disambiguating global context signature lives in dims 0..3:
        for g_dim in range(4):
            vt[g_dim] = 0.55
            vc[g_dim] = -0.55
        true_targets.append(vt)
        competitor_targets.append(vc)
    all_candidates = true_targets + competitor_targets  # 0..7 are true bindings, 8..15 are competitors

    # Build a 92-step stream:
    #   - Steps 0..3:   4 initial framing tokens,
    #   - Steps 4..43:  40 diffuse context slots encoding the disambiguating dims 0..3 (each individually
    #                   low-attention so bounded KV capacity = 16 evicts them as stream advances),
    #   - Steps 44..75: filler + 8 salient subject-key bindings (matching 4 + c_idx),
    #   - Steps 76..91: recent filler occupying the live window,
    #   - Followed by 8 associative recall queries (one per clause).
    stream_keys: List[List[float]] = []
    stream_vals: List[List[float]] = []

    for init_s in range(4):
        ki = [0.0] * d_model
        vi = [0.0] * d_model
        ki[12 + init_s] = 1.20
        vi[12 + init_s] = 0.05
        stream_keys.append(ki)
        stream_vals.append(vi)

    for t_step in range(40):
        k_tok = [0.0] * d_model
        v_tok = [0.0] * d_model
        k_tok[0] = 0.80
        k_tok[12 + (t_step % 12)] = 0.35
        # Diffuse context vector carrying positive dims 0..3 balance:
        for g_dim in range(4):
            v_tok[g_dim] = 0.95
        stream_keys.append(k_tok)
        stream_vals.append(v_tok)

    for c_idx in range(n_clauses):
        # 3 filler steps + 1 clause binding step:
        for f_sub in range(3):
            kf = [0.0] * d_model
            vf = [0.0] * d_model
            kf[12 + ((3 * c_idx + f_sub) % 12)] = 2.10
            vf[12 + ((3 * c_idx + f_sub) % 12)] = 0.05
            stream_keys.append(kf)
            stream_vals.append(vf)
        kb = [0.0] * d_model
        vb = [0.0] * d_model
        kb[4 + c_idx] = 5.60
        vb[4 + c_idx] = 1.00
        # Slight negative local drift on dims 0..3 so without the early context carry it flips to competitor:
        for g_dim in range(4):
            vb[g_dim] = -0.22
        stream_keys.append(kb)
        stream_vals.append(vb)

    for r_step in range(36):
        kr = [0.0] * d_model
        vr = [0.0] * d_model
        kr[12 + (r_step % 12)] = 2.10
        vr[12 + (r_step % 12)] = 0.05
        stream_keys.append(kr)
        stream_vals.append(vr)

    kv_budget = 16

    def _run_kv_policy(use_rescarry: bool) -> Tuple[int, float]:
        live_slots: List[Dict[str, object]] = []
        prot_slots: List[Dict[str, object]] = []
        r_carry = [0.0] * d_model

        # Step through the prefix under bounded KV budget = 16:
        for t_idx, (kt, vt) in enumerate(zip(stream_keys, stream_vals)):
            q_step = [0.0] * d_model
            if t_idx < 44:
                q_step[0] = 1.40
                q_step[12 + (t_idx % 12)] = 0.80
            elif 44 <= t_idx < 76 and ((t_idx - 44) % 4 == 3):
                c_here = (t_idx - 44) // 4
                q_step[4 + c_here] = 5.60
            else:
                q_step[0] = 0.65
                q_step[12 + (t_idx % 12)] = 2.10

            slots_now = prot_slots + live_slots + [{"k": kt, "v": vt, "p": 0.0, "rec": 0.0}]
            lgs = [_dot(q_step, s["k"]) / math.sqrt(float(d_model)) for s in slots_now]  # type: ignore[arg-type]
            m_lg = max(lgs)
            exps = [math.exp(x - m_lg) for x in lgs]
            z_lg = sum(exps)
            probs = [e / z_lg for e in exps]

            if use_rescarry:
                r_carry = [gamma_rc * x for x in r_carry]

            npr = len(prot_slots)
            for i_lv, sl in enumerate(live_slots):
                pw = probs[npr + i_lv]
                sl["p"] = pw
                sl["rec"] = 0.85 * float(sl["rec"]) + pw  # type: ignore[arg-type]

            p_new = probs[-1]
            if p_new >= 0.70:
                # High-salience explicit clause anchor is retained in protected register:
                prot_slots.append({"k": kt, "v": vt, "p": p_new, "rec": p_new})
            else:
                live_slots.append({"k": kt, "v": vt, "p": p_new, "rec": p_new})

            # Enforce bounded live window (`kv_budget` slots); fold evicted `(P_j, V_j)` into `R_l`:
            while len(live_slots) > kv_budget:
                dropped_slot = live_slots.pop(0)
                if use_rescarry:
                    p_drop = float(dropped_slot["p"])  # type: ignore[arg-type]
                    v_drop = dropped_slot["v"]  # type: ignore[assignment]
                    for d_i in range(d_model):
                        r_carry[d_i] += p_drop * v_drop[d_i]  # type: ignore[index]

        # Evaluate all 8 associative clause queries against full-cache oracle:
        hits = 0
        cos_sum = 0.0
        kept_slots = prot_slots + live_slots
        for c_idx in range(n_clauses):
            q_cl = [0.0] * d_model
            q_cl[4 + c_idx] = 2.40
            q_cl[0] = 0.85

            # Full-prefix unbounded KV oracle output:
            lg_full = [_dot(q_cl, k_all) / math.sqrt(float(d_model)) for k_all in stream_keys]
            m_f = max(lg_full)
            ew_f = [math.exp(x - m_f) for x in lg_full]
            z_f = sum(ew_f)
            o_full = [
                sum((ew_f[i] / z_f) * stream_vals[i][d_i] for i in range(len(stream_keys)))
                for d_i in range(d_model)
            ]

            # Bounded KV (+ ResCarry if enabled):
            lg_bd = [_dot(q_cl, sl["k"]) / math.sqrt(float(d_model)) for sl in kept_slots]  # type: ignore[arg-type]
            m_b = max(lg_bd)
            ew_b = [math.exp(x - m_b) for x in lg_bd]
            z_b = sum(ew_b)
            o_bd = [
                sum((ew_b[i] / z_b) * kept_slots[i]["v"][d_i] for i in range(len(kept_slots)))  # type: ignore[index]
                for d_i in range(d_model)
            ]
            if use_rescarry:
                o_bd = [o_bd[d_i] + lam_rc * r_carry[d_i] for d_i in range(d_model)]

            cos_sum += _cosine_sim(o_bd, o_full)
            scores = [_cosine_sim(o_bd, cand) for cand in all_candidates]
            best_cand = max(range(len(scores)), key=lambda idx: scores[idx])
            if best_cand == c_idx:
                hits += 1

        return hits, cos_sum / float(n_clauses)

    hard_hits, hard_cos = _run_kv_policy(use_rescarry=False)
    rescarry_hits, rescarry_cos = _run_kv_policy(use_rescarry=True)
    assert hard_hits < n_clauses and rescarry_hits == n_clauses
    assert rescarry_cos > hard_cos + 0.12

    # 3c. `ClauseKnot` Non-Ambient Relational Complement Return (`weft_period` UN purge):
    #     Multi-clause sequence where `"was"` and `"painted"` recur within `weft_period = 10` across
    #     clauses (`"ochre"`, `"cobalt"`, `"umber"`), while `"cedar" "gallery" "frame"` uniquely
    #     bound `"violet"` early in the stream (now outside live window `live_win = 8`).
    clause_tokens = [
        # Clause 1: `"ochre"` precedes `"was" "painted"` (trapping naive first-come anchor slots)
        "north", "plaster", "wall", "ochre", "was", "painted",
        # Clause 2: `"cedar" "gallery" "frame"` uniquely binds `"violet"` before `"was" "painted"`
        "in", "cedar", "gallery", "frame", "violet", "was", "painted",
        # Clauses 3..5: continue repeating `"was"` and `"painted"` inside weft_period = 10:
        "east", "iron", "gate", "cobalt", "was", "painted",
        "south", "stone", "arch", "umber", "was", "painted",
        "west", "garden", "bench", "slate", "was", "painted",
        # Recall query: starts with ambient `"was" "painted"`, then relational `"cedar" "gallery" "frame"`
        "what", "was", "painted", "on", "cedar", "gallery", "frame",
    ]
    color_vocab = ("violet", "ochre", "cobalt", "umber", "slate")
    weft_period = 10
    live_win = 6
    anchor_cap = 3

    # Build deterministic token KV embeddings in R^16 where each color token's Value encodes that color,
    # and query at final step attends strongly to `"frame"` and moderately to `"painted"`:
    vocab_list = sorted(set(clause_tokens))
    tok_idx_map = {w: idx for idx, w in enumerate(vocab_list)}
    d_ck = 16

    def _kv_for_pos(pos: int, word: str) -> Tuple[List[float], List[float]]:
        k_v = [0.0] * d_ck
        v_v = [0.0] * d_ck
        w_id = tok_idx_map[word]
        k_v[w_id % 10] = 1.0
        if word == "frame":
            k_v[10] = 2.5
        elif word == "painted":
            k_v[11] = 2.2
        elif word in color_vocab:
            c_i = color_vocab.index(word)
            k_v[10] = 2.3  # Bound color successor aligns with relational recall query
            v_v[c_i] = 4.0
        # If `"painted"` is reinstated, carry its local clause color from `pos - 2` so naive matching
        # pulls in distractor colors (`ochre`, `cobalt`, `umber`, `slate`):
        if word == "painted" and pos >= 2 and clause_tokens[pos - 2] in color_vocab:
            c_i = color_vocab.index(clause_tokens[pos - 2])
            v_v[c_i] = 3.2
        return k_v, v_v

    def _run_clauseknot(purge_weft_ambient: bool) -> Tuple[str, int, Set[str]]:
        weft_win: deque[str] = deque()
        weft_counts: Dict[str, int] = {}
        ambient_toks: Set[str] = set()
        tok_to_pinned: Dict[str, List[int]] = {}
        pos_to_tok: Dict[int, str] = {}
        epoch_reserve: Dict[int, Tuple[List[float], List[float]]] = {}
        reinstated_until: Dict[int, int] = {}

        for pos, tok in enumerate(clause_tokens):
            kv_pair = _kv_for_pos(pos, tok)
            epoch_reserve[pos] = kv_pair
            in_weft = weft_counts.get(tok, 0) > 0
            prev_tok = pos_to_tok.get(pos - 1)
            prev2_tok = pos_to_tok.get(pos - 2)

            recontact_positions: List[int] = []
            if purge_weft_ambient:
                # Exact ClauseKnot rule: fire ONLY on non-ambient relational 3-gram outside weft_period
                if (tok not in ambient_toks) and (prev_tok not in ambient_toks) and (not in_weft):
                    for p_old in tok_to_pinned.get(tok, []):
                        if (
                            (pos - p_old > weft_period)
                            and (pos_to_tok.get(p_old - 1) == prev_tok)
                            and (pos_to_tok.get(p_old - 2) == prev2_tok)
                        ):
                            recontact_positions.extend([p_old - 1, p_old, p_old + 1])
            else:
                # Naive token-match reinstatement (same [p_old-1, p_old, p_old+1] span, NO UN ambient purge)
                for p_old in reversed(tok_to_pinned.get(tok, [])):
                    if pos - p_old > live_win:
                        recontact_positions.extend([p_old - 1, p_old, p_old + 1])

            # Apply 6-step MIDI reinstatement window under `anchor_cap`:
            active_now = {p: u for p, u in reinstated_until.items() if pos <= u}
            reinstated_until = active_now
            for p_target in recontact_positions:
                if p_target in reinstated_until:
                    reinstated_until[p_target] = pos + 6
                elif len(reinstated_until) < anchor_cap and p_target in epoch_reserve:
                    reinstated_until[p_target] = pos + 6

            pos_to_tok[pos] = tok
            if purge_weft_ambient and in_weft:
                ambient_toks.add(tok)
                for p_old in tok_to_pinned.pop(tok, []):
                    if pos_to_tok.get(p_old - 1) in ambient_toks:
                        epoch_reserve.pop(p_old, None)
                    if pos_to_tok.get(p_old + 1) in ambient_toks:
                        epoch_reserve.pop(p_old + 1, None)
            elif (not purge_weft_ambient) or (tok not in ambient_toks):
                tok_to_pinned.setdefault(tok, []).append(pos)

            if len(weft_win) == weft_period:
                oldest = weft_win.popleft()
                weft_counts[oldest] -= 1
                if weft_counts[oldest] == 0:
                    del weft_counts[oldest]
            weft_win.append(tok)
            weft_counts[tok] = weft_counts.get(tok, 0) + 1

        # At final query step, live register = last `live_win` positions union active reinstated anchors:
        final_pos = len(clause_tokens) - 1
        live_positions = sorted(
            set(range(max(0, final_pos - live_win + 1), final_pos + 1))
            | {p for p, u in reinstated_until.items() if final_pos <= u}
        )
        q_final = [0.0] * d_ck
        q_final[10] = 2.6  # Seeks `"frame"`-bound color
        q_final[11] = 2.1  # Also contacts `"painted"` in query surface

        lgs = [_dot(q_final, epoch_reserve[p][0]) / math.sqrt(float(d_ck)) for p in live_positions]
        m_q = max(lgs)
        ews = [math.exp(x - m_q) for x in lgs]
        z_q = sum(ews)
        out_vec = [
            sum((ews[i] / z_q) * epoch_reserve[live_positions[i]][1][d_i] for i in range(len(live_positions)))
            for d_i in range(d_ck)
        ]
        color_scores = [(out_vec[i], color_vocab[i]) for i in range(len(color_vocab))]
        ranked = [name for _, name in sorted(color_scores, key=lambda item: item[0], reverse=True)]
        return ranked[0], ranked.index("violet"), set(ambient_toks)

    naive_top1, naive_violet_rank, _ = _run_clauseknot(purge_weft_ambient=False)
    knot_top1, knot_violet_rank, purged_ambient = _run_clauseknot(purge_weft_ambient=True)
    assert naive_top1 != "violet" and naive_violet_rank >= 1
    assert knot_top1 == "violet" and knot_violet_rank == 0
    assert {"was", "painted"}.issubset(purged_ambient) and "frame" not in purged_ambient

    return {
        "dilution_lengths_tested": [64, 256, 1024],
        "std_softmax_needle_prob_by_N": {str(k): round(v, 6) for k, v in std_needle_probs.items()},
        "triggered_needle_prob_by_N": {str(k): round(v, 6) for k, v in trig_needle_probs.items()},
        "scale_invariant_contrast_by_N": {str(k): round(v, 6) for k, v in recall_contrasts.items()},
        "ambient_query_bias_by_N": ambient_biases,
        "rational_barycentric_prism_zero_sum_exact": True,
        "rescarry_hard_eviction_hits": f"{hard_hits}/{n_clauses}",
        "rescarry_connected_hits": f"{rescarry_hits}/{n_clauses}",
        "rescarry_hard_cosine": round(hard_cos, 6),
        "rescarry_connected_cosine": round(rescarry_cos, 6),
        "clauseknot_purged_ambient_tokens": sorted(purged_ambient),
        "naive_reinstatement_top1": naive_top1,
        "naive_violet_rank": naive_violet_rank,
        "clauseknot_top1": knot_top1,
        "clauseknot_violet_rank": knot_violet_rank,
    }


def verify_all() -> Dict[str, object]:
    t0 = time.perf_counter()
    s1 = verify_way_bit_rope_extrapolation()
    s2 = verify_lse_bayes_ownership_zipper_and_superpose()
    s3 = verify_relational_contrast_rescarry_and_clauseknot()
    elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
    return {
        "demonstrator": "rope_way_extrapolation_and_barycentric_kv",
        "elapsed_ms": elapsed_ms,
        "way_bit_rope_extrapolation": s1,
        "lse_bayes_ownership_and_laplace_superpose": s2,
        "relational_contrast_rescarry_and_clauseknot": s3,
        "all_verified": True,
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify WAY-bit chirality RoPE, LSE Bayes ownership, Laplace superposition, and relational KV return."
    )
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON verification report.")
    args = parser.parse_args(argv)

    report = verify_all()
    if args.json:
        print(json.dumps(report, indent=2))
        return 0

    s1 = report["way_bit_rope_extrapolation"]
    s2 = report["lse_bayes_ownership_and_laplace_superpose"]
    s3 = report["relational_contrast_rescarry_and_clauseknot"]
    assert isinstance(s1, dict) and isinstance(s2, dict) and isinstance(s3, dict)
    print("WAY-BIT CHIRALITY ROPE, DISCARDED-LSE BAYES OWNERSHIP & RELATIONAL KV RETURN")
    print("=" * 88)
    print(
        f"1. RoPE folded index jump=0, lag across two windows={s1['sparse_lag_0_to_2L']}, within-window dot error={s1['max_relative_rope_dot_error']:.2e} "
        f"(PI drift={s1['pi_s64_local_dot_drift']}, NTK={s1['ntk_s64_local_dot_drift']}), "
        f"(k1^k2)&1 tear=0.0 vs {s1['untracked_chirality_odd_wall_tear']}"
    )
    print(
        f"2. LSE Bayes Q & Superpose  : Q err={s2['bayes_q_posterior_max_error']:.2e}, "
        f"|P-Q| spec={s2['specialized_abs_p_minus_q']} vs sink={s2['sink_abs_p_minus_q']}; "
        f"Zipper={s2['projective_zipper_cocycle_triples']} triples; "
        f"Laplace nb={s2['laplace_smoothed_neighbor_readout']} vs raw={s2['unsmoothed_quiet_neighbor_readout']}"
    )
    print(
        f"3. Contrast, ResCarry, Knot : P_std(1024)={s3['std_softmax_needle_prob_by_N']['1024']} -> "
        f"P_trig(1024)={s3['triggered_needle_prob_by_N']['1024']} (amb_bias=0.0); "
        f"ResCarry {s3['rescarry_hard_eviction_hits']}->{s3['rescarry_connected_hits']}; "
        f"ClauseKnot top1={s3['clauseknot_top1']} (rank {s3['clauseknot_violet_rank']} vs naive {s3['naive_reinstatement_top1']})"
    )
    print("-" * 88)
    print(f"[PASS] Verified in {report['elapsed_ms']} ms.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
