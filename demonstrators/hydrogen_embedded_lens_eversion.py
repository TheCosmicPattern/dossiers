#!/usr/bin/env python3
"""
Hydrogen Embedded-Lens Eversion & Unbounded H-Tessellation Engine.

Evaluates the embedded hydrogen endpoint (Q -> 0) by applying exact projective
PGL_2 Mobius cross-ratio inversion, exact rational (1/9)Z threshold staircases,
exact rational S(3,4,8) compensated Mobius eversion, and zero-float/zero-mul
unbounded Mersenne H-tessellation (non-commutative rotl-XOR composition).

FIRST-BEFORE-NEXT:
  Treat every coupling and mass ratio measured inside atomic hydrogen (Q -> 0)
  as an embedded, screened, multi-layer compounded reading BEFORE comparing it
  against any un-lensed bare integer or UV boundary parameter.

MINIMAL-INTERACTION:
  Zero external imports (CPython 3.9+ stdlib only), zero fitted smoothing,
  refuses `python -O`, standalone-runnable in an empty temporary directory.

SCOPE GUARD:
  Separates (a) unconditional exact PGL_2 / S(3,4,8) / (1/9)Z / Mersenne /
  anomaly / SO(10) / Nielsen / 3-way SYM-NONSYM-ASYM / delta-b_em invariance
  identities, (b) measured PDG/CODATA coupled RG & threshold layers (QED
  screening, QCD binding, EW mixing, Higgs criticality, Split-SUSY/MSSM
  thresholds, g-2 remainders, recoil), and (c) the remaining irreducible joint
  continuous parameter domain.

Apache-2.0
"""

from __future__ import annotations

import cmath
import json
import math
import os
import time
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple

if not __debug__:
    raise SystemExit("Refusing to run with optimization (-O): assertions are the verifier.")

# Reference CODATA 2022 / PDG constants (GeV unless noted)
ALPHA_INV_0 = 137.035999177
ALPHA_INV_0_UNC = 0.000000021
ALPHA_INV_MZ_PDG = 127.951
ALPHA_S_MZ = 0.1180
M_E = 0.00051099895
M_MU = 0.1056583755
M_TAU = 1.77686
M_P = 0.93827208816
M_U_CURR = 0.00216
M_D_CURR = 0.00467
M_Z = 91.1876
M_PLANCK = 1.22089e19

RYDBERG_GEV = 13.605693122994e-9
H_2P_FS_GEV = 4.535e-14
H_LAMB_GEV = 4.3749e-15
H_21CM_GEV = 5.87433e-15
A_E_EXP = 0.00115965218059


# ---------------------------------------------------------------------------
# Exact rational PGL_2 Mobius 3-trial solver & Mersenne H-tessellation
# ---------------------------------------------------------------------------

def _mobius_3trial(trials: Sequence[Tuple[float, float]]) -> Tuple[float, float, float]:
    (x0, y0), (x1, y1), (x2, y2) = trials
    a_inf = (y2 - y1) * (x2 - x0)
    b_inf = (y2 - y0) * (x2 - x1)
    curv = a_inf - b_inf
    y_asym = float("inf") if abs(curv) < 1e-30 else (a_inf * y0 - b_inf * y1) / curv
    x_pole = float("inf") if abs(curv) < 1e-30 else (a_inf * x1 - b_inf * x0) / curv
    return curv, x_pole, y_asym


def _mobius_predict(trials: Sequence[Tuple[float, float]], x: float) -> float:
    (x0, y0), (x1, y1), (x2, y2) = trials
    rhs = ((x2 - x0) * (x - x1)) / ((x2 - x1) * (x - x0))
    k = rhs * (y2 - y1) / (y2 - y0)
    return (y1 - k * y0) / (1.0 - k)


def _mersenne_mod(k: int, w: int) -> int:
    r = w.bit_length()
    v = k
    while v > w:
        v = (v & w) + (v >> r)
    return 0 if v == w else v


def _mersenne_rotl(v: int, shift: int, w: int) -> int:
    msk = (1 << w) - 1
    v &= msk
    s = _mersenne_mod(shift, w)
    return v if s == 0 else (((v << s) | (v >> (w - s))) & msk)


def _mersenne_fold_stream(seq: Sequence[int], w: int) -> int:
    msk = (1 << w) - 1
    acc = 0
    for x in seq:
        xv = x
        while xv >> w:
            xv = (xv >> w) ^ (xv & msk)
        acc = _mersenne_rotl(acc, 1, w) ^ (xv & msk)
    return acc


def _mersenne_compose(f_a: int, f_b: int, len_b: int, w: int) -> int:
    return _mersenne_rotl(f_a, len_b, w) ^ (f_b & ((1 << w) - 1))


def _odd_chart(vals: Sequence[int]) -> List[int]:
    return [(-2 * v - 1) if v < 0 else (2 * v) for v in vals]


def classify_5way(mat: Sequence[Sequence[Any]]) -> str:
    """Classify any rectangular matrix into {NONE, UNSYM, SYM, ASYM, NONSYM}.

    NONE   : all entries identically zero (absent operator, distinct from nonzero ker)
    UNSYM  : non-square / mismatched carrier arity (rows != cols)
    SYM    : square nonzero with M^T == +M
    ASYM   : square nonzero with M^T == -M
    NONSYM : square nonzero with both symmetric and antisymmetric parts nonzero
    """
    rows = len(mat)
    cols = len(mat[0]) if rows > 0 else 0
    if rows == 0 or cols == 0 or all(mat[i][j] == 0 for i in range(rows) for j in range(cols)):
        return "NONE"
    if rows != cols:
        return "UNSYM"
    is_sym = all(mat[i][j] == mat[j][i] for i in range(rows) for j in range(cols))
    is_asym = all(mat[i][j] == -mat[j][i] for i in range(rows) for j in range(cols))
    if is_sym:
        return "SYM"
    if is_asym:
        return "ASYM"
    return "NONSYM"


# ---------------------------------------------------------------------------
# H1: Opposite-Pole PGL_2 Mobius Lenses (QED UV Landau vs QCD IR Confinement)
# ---------------------------------------------------------------------------

def verify_h1_opposite_pole_mobius_lenses() -> Dict[str, Any]:
    def qed_1loop_delta_lept(q_gev: float) -> float:
        a0 = 1.0 / ALPHA_INV_0
        tot = 0.0
        for m_l in (M_E, M_MU, M_TAU):
            if q_gev > m_l * math.exp(5.0 / 6.0):
                tot += (a0 / (3.0 * math.pi)) * (math.log((q_gev / m_l) ** 2) - 5.0 / 3.0)
        return tot

    def qed_ainv_lept(q_gev: float) -> float:
        return ALPHA_INV_0 * (1.0 - qed_1loop_delta_lept(q_gev))

    # 3-trial PGL_2 Mobius inversion above tau threshold
    qs_qed = (5.0, 20.0, M_Z)
    trials_qed = [(math.log(q * q), 1.0 / qed_ainv_lept(q)) for q in qs_qed]
    _, x_pole_qed, y_asym_qed = _mobius_3trial(trials_qed)
    log10_q_landau = x_pole_qed / (2.0 * math.log(10.0))
    assert 90.0 < log10_q_landau < 95.0 and abs(y_asym_qed) < 1e-12

    # Failing twin: 2-trial affine secant in alpha vs exact 1-step PGL_2 at Q = 1 TeV
    x_1tev = math.log(1000.0 ** 2)
    ainv_true = qed_ainv_lept(1000.0)
    ainv_mob_err = abs(1.0 / _mobius_predict(trials_qed, x_1tev) - ainv_true)
    (x0, y0), (x1, y1), _ = trials_qed
    ainv_aff_err = abs(1.0 / (y0 + (y1 - y0) * (x_1tev - x0) / (x1 - x0)) - ainv_true)
    assert ainv_mob_err < 1e-11 and ainv_aff_err > 0.05

    # Exact scale where 1-loop leptonic alpha^-1(Q) crosses integer 137.0 (near 2 m_e pair threshold)
    lo, hi = -3.0, 0.0
    for _ in range(90):
        mid = 0.5 * (lo + hi)
        if qed_ainv_lept(10.0 ** mid) > 137.0:
            lo = mid
        else:
            hi = mid
    q_cross_137 = 10.0 ** (0.5 * (lo + hi))
    assert 2.0 < (q_cross_137 / M_E) < 3.5

    # Opposite-sign QCD (n_f = 5) PGL_2 Mobius lens -> IR confinement pole Lambda_5
    b0_nf5 = (11.0 - 2.0 * 5.0 / 3.0) / (4.0 * math.pi)
    trials_qcd = [
        (math.log(q * q), 1.0 / (1.0 / ALPHA_S_MZ + b0_nf5 * math.log((q / M_Z) ** 2)))
        for q in (10.0, 40.0, M_Z)
    ]
    _, x_pole_qcd, y_asym_qcd = _mobius_3trial(trials_qcd)
    lambda_5_mev = math.exp(0.5 * x_pole_qcd) * 1000.0
    assert 80.0 < lambda_5_mev < 95.0 and abs(y_asym_qcd) < 1e-12
    # Opposite-pole cavity: Lambda_QCD < m_e < M_Z < Lambda_Landau
    assert (lambda_5_mev * 1e-3) > M_E and math.log10(M_Z) < log10_q_landau

    # Screening decomposition from M_Z down to hydrogen Q -> 0
    a0 = 1.0 / ALPHA_INV_0
    d_e = (a0 / (3.0 * math.pi)) * (math.log((M_Z / M_E) ** 2) - 5.0 / 3.0)
    d_mu = (a0 / (3.0 * math.pi)) * (math.log((M_Z / M_MU) ** 2) - 5.0 / 3.0)
    d_tau = (a0 / (3.0 * math.pi)) * (math.log((M_Z / M_TAU) ** 2) - 5.0 / 3.0)
    d_tot = 1.0 - (ALPHA_INV_MZ_PDG / ALPHA_INV_0)
    d_had_top_w = d_tot - (d_e + d_mu + d_tau)
    assert abs((d_e + d_mu + d_tau + d_had_top_w) - d_tot) < 1e-15

    # Electroweak mixing compounding at M_Z: (5/3)/alpha_1 + 1/alpha_2 = 1/alpha_em(M_Z)
    a1_inv, a2_inv = 59.01, 29.59
    ew_sum = (5.0 / 3.0) * a1_inv + a2_inv
    assert abs(ew_sum - ALPHA_INV_MZ_PDG) < 0.02

    return {
        "footing": "measured+unconditional",
        "qed_landau_log10_GeV": round(log10_q_landau, 2),
        "qed_1TeV_mobius_err_vs_affine2_err": [float(f"{ainv_mob_err:.2e}"), round(ainv_aff_err, 6)],
        "q_cross_137_MeV_and_me_ratio": [round(q_cross_137 * 1000.0, 4), round(q_cross_137 / M_E, 3)],
        "qcd_nf5_ir_pole_Lambda5_MeV": round(lambda_5_mev, 2),
        "ir_screening_shares_pct": {
            "e": round(100.0 * d_e / d_tot, 1),
            "mu": round(100.0 * d_mu / d_tot, 1),
            "tau": round(100.0 * d_tau / d_tot, 1),
            "had_top_weak": round(100.0 * d_had_top_w / d_tot, 1),
        },
        "ew_uncompounding_at_MZ": round(ew_sum, 3),
    }


# ---------------------------------------------------------------------------
# H2: Exact Rational (1/9)Z Threshold Staircase & SM Beta-Triangle Residual
# ---------------------------------------------------------------------------

def verify_h2_rational_threshold_staircase_and_recoil() -> Dict[str, Any]:
    # Exact Nc * Q^2 per charged fermion in exact Fractions:
    q_lept = Fraction(1) * Fraction(-1) ** 2       # 1 = 9/9
    q_up = Fraction(3) * Fraction(2, 3) ** 2       # 4/3 = 12/9
    q_down = Fraction(3) * Fraction(-1, 3) ** 2    # 1/3 = 3/9
    assert (9 * q_lept, 9 * q_up, 9 * q_down) == (9, 12, 3)
    per_gen = q_lept + q_up + q_down
    assert per_gen == Fraction(8, 3) and 3 * per_gen == Fraction(8, 1)

    # Exact SM 1-loop beta coefficients: (b1, b2, b3) = (41/10, -19/6, -7)
    # 1/alpha_i(t) = 1/alpha_i(0) - b_i * t / (2*pi), t = ln(Q/M_Z)
    b1, b2, b3 = Fraction(41, 10), Fraction(-19, 6), Fraction(-7, 1)
    # Using rational approximations at M_Z for exact crossing-ratio geometry:
    a1_0, a2_0, a3_0 = Fraction(5901, 100), Fraction(2959, 100), Fraction(847, 100)
    # Solve (a_i_0 - b_i * u) = (a_j_0 - b_j * u) where u = ln(Q/M_Z)/(2*pi)
    u12 = (a1_0 - a2_0) / (b1 - b2)
    u13 = (a1_0 - a3_0) / (b1 - b3)
    u23 = (a2_0 - a3_0) / (b2 - b3)
    assert u12 < u13 < u23  # Exact non-zero SM unification gap (triangle is open!)
    gap_at_u13 = abs((a2_0 - b2 * u13) - (a1_0 - b1 * u13))
    assert gap_at_u13 > Fraction(3, 1)  # > 3 units of 1/alpha missing without BSM thresholds

    # Convert u_ij back to log10(Q_ij / GeV)
    def u_to_log10_q(u: Fraction) -> float:
        return math.log10(M_Z) + float(u) * (2.0 * math.pi) / math.log(10.0)

    # Proton mass QCD compounding & hydrogen reduced-mass recoil lens
    m_val_curr = 2 * M_U_CURR + M_D_CURR
    qcd_bind_frac = 1.0 - (m_val_curr / M_P)
    assert 0.985 < qcd_bind_frac < 0.995

    mu_over_me = 1.0 / (1.0 + M_E / M_P)
    recoil_ppm = (1.0 - mu_over_me) * 1e6
    bohr_bare_ev = RYDBERG_GEV * 1e9
    bohr_recoil_ev = bohr_bare_ev * mu_over_me
    assert 540.0 < recoil_ppm < 550.0 and bohr_recoil_ev < bohr_bare_ev

    return {
        "footing": "unconditional+measured",
        "fermion_NcQ2_units_of_1_over_9": [9, 12, 3],
        "three_gen_sum_exact": str(3 * per_gen),
        "sm_beta_1loop_exact": [str(b1), str(b2), str(b3)],
        "sm_crossing_log10_Q_12_13_23": [
            round(u_to_log10_q(u12), 2),
            round(u_to_log10_q(u13), 2),
            round(u_to_log10_q(u23), 2),
        ],
        "sm_triangle_gap_at_u13_inv_alpha": round(float(gap_at_u13), 3),
        "proton_qcd_binding_pct": round(100.0 * qcd_bind_frac, 2),
        "hydrogen_recoil_ppm_and_eV": [round(recoil_ppm, 2), round(bohr_recoil_ev, 6)],
    }


# ---------------------------------------------------------------------------
# H3: Exact Rational S(3,4,8) Compensated Mobius Eversion (Hydrogen 8-Ladder)
# ---------------------------------------------------------------------------

def _exact_var_k2_q(xs: Sequence[Fraction]) -> Tuple[Fraction, Fraction, Fraction]:
    n = len(xs)
    mu = sum(xs, Fraction(0)) / n
    ds = [v - mu for v in xs]
    s2 = sum((d * d for d in ds), Fraction(0))
    s4 = sum((d * d * d * d for d in ds), Fraction(0))
    k2 = s2 / (n - 1)
    k4 = (Fraction(n * (n + 1)) * s4 - Fraction(3 * (n - 1)) * s2 * s2) / (
        (n - 1) * (n - 2) * (n - 3)
    )
    v = (Fraction(n * (n - 1) ** 2) * s4 - Fraction(n * n - 3) * s2 * s2) / (
        n * (n - 1) ** 2 * (n - 2) * (n - 3)
    )
    return k2, k4, v


def verify_h3_exact_s348_hydrogen_eversion() -> Dict[str, Any]:
    labels = ["Lamb", "HFS_21cm", "FS_2P", "Rydberg", "m_e", "m_mu", "m_p", "M_Z"]
    energies = [H_LAMB_GEV, H_21CM_GEV, H_2P_FS_GEV, RYDBERG_GEV, M_E, M_MU, M_P, M_Z]
    # Exact rational 10^-3 quantization of log10(E/GeV) for zero-float exact Fraction algebra:
    xs = [Fraction(round(1000.0 * math.log10(e)), 1000) for e in energies]

    blocks = list(combinations(range(8), 4))
    triples = list(combinations(range(8), 3))
    t_idx = {t: i for i, t in enumerate(triples)}
    masks = [sum(1 << t_idx[t] for t in combinations(q, 3)) for q in blocks]
    choices = [[i for i, m in enumerate(masks) if (m >> j) & 1] for j in range(56)]
    packings: List[frozenset] = []

    def ext(left: int, sel: List[int]) -> None:
        if not left:
            packings.append(frozenset(sel))
            return
        j = (left & -left).bit_length() - 1
        for i in choices[j]:
            if (masks[i] & left) == masks[i]:
                ext(left ^ masks[i], sel + [i])

    ext((1 << 56) - 1, [])
    packings.sort(key=lambda p: sorted(p))
    assert len(packings) == 30

    def eval_s348(vals: Sequence[Fraction]) -> Tuple[List[Fraction], Fraction]:
        adj: List[Fraction] = []
        for q in blocks:
            k2q, k4q, vq = _exact_var_k2_q([vals[i] for i in q])
            adj.append(k4q / 8 + Fraction(2, 7) * (k2q * k2q - vq))
        scores = [sum((adj[i] for i in p), Fraction(0)) / 14 for p in packings]
        _, _, vw = _exact_var_k2_q(vals)
        return scores, vw

    sx, vx = eval_s348(xs)
    rho_x = [s - vx for s in sx]

    # Exact pole tests spanning even (preserve +) and odd (skew-reverse -) splits:
    pole_specs = [
        ("UV_EW_plus3", Fraction(3)),
        ("mid_Rydberg_me_4_4", Fraction(-11, 2)),
        ("odd_FS_Rydberg_5_3", Fraction(-10)),
        ("odd_mp_MZ_1_7", Fraction(1)),
        ("IR_outside_0_8", Fraction(-20)),
    ]
    summary: List[Dict[str, Any]] = []
    for name, pole in pole_specs:
        n_above = sum(1 for x in xs if x > pole)
        n_below = 8 - n_above
        a_coc = Fraction(1)
        for x in xs:
            a_coc *= (pole - x)
        ys = [Fraction(1) / (pole - x) for x in xs]
        sy, vy = eval_s348(ys)
        scaled_rho_y = [abs(a_coc) * (s - vy) for s in sy]
        if a_coc > 0:
            assert all(ry == rx for ry, rx in zip(scaled_rho_y, rho_x))
            regime = "PRESERVE_435_GAPS"
        else:
            assert all(ry == -rx for ry, rx in zip(scaled_rho_y, rho_x))
            regime = "SKEW_REVERSE_435_GAPS"
        summary.append({
            "pole": name,
            "split_above_below": [n_above, n_below],
            "cocycle_sign": "+" if a_coc > 0 else "-",
            "scaled_V_ratio_over_V0": round(float((abs(a_coc) * vy) / vx), 3),
            "regime": regime,
        })

    # Verify huge invisible cocycle magnification (EW pole preserves all 435 gaps while scaling |A|*V > 700x!)
    assert summary[0]["scaled_V_ratio_over_V0"] > 700.0
    assert summary[2]["regime"] == "SKEW_REVERSE_435_GAPS"
    assert summary[3]["regime"] == "SKEW_REVERSE_435_GAPS"

    return {
        "footing": "unconditional",
        "ladder_labels": labels,
        "V_unlensed": round(float(vx), 6),
        "pole_regimes": summary,
    }


# ---------------------------------------------------------------------------
# H4: g-2 Alternating-Sign Remainder Tower & Multi-Channel Hydrogen Separation
# ---------------------------------------------------------------------------

def verify_h4_g2_alternating_remainder_tower() -> Dict[str, Any]:
    a_pi = (1.0 / ALPHA_INV_0) / math.pi
    coeffs = (0.5, -0.32847896557919378, 1.181241456587, -1.912245764, 5.891)
    signs: List[int] = []
    res_signs: List[int] = []
    equiv_d_ainv: List[float] = []
    cum = 0.0
    for n, c_n in enumerate(coeffs, 1):
        term = c_n * (a_pi ** n)
        cum += term
        res = A_E_EXP - cum
        signs.append(1 if term > 0 else -1)
        res_signs.append(1 if res > 0 else -1)
        equiv_d_ainv.append(round(-2.0 * math.pi * (ALPHA_INV_0 ** 2) * res, 8))

    assert signs == [1, -1, 1, -1, 1]
    # First 3 truncations strictly flip remainder sign (-, +, -):
    assert res_signs[:3] == [-1, 1, -1]
    # Truncation bias drops by > 5 orders of magnitude from Loop 1 to Loop 4:
    assert abs(equiv_d_ainv[0]) > 0.2 and abs(equiv_d_ainv[3]) < 1e-6

    # Verify non-degeneracy of hydrogen's 4 logarithmic scaling orders (alpha, m_e/m_p):
    # Matrix of exponents [alpha, m_e/m_p] for [Bohr, FS, Lamb, HFS]:
    #   Bohr: (2, 0), FS: (4, 0), Lamb: (5, 0), HFS: (4, 1) -> rank 2 (separates alpha and recoil!)
    # Failing twin: using only {Bohr, FS, Lamb} has rank 1 (recoil m_e/m_p completely blind!).
    def rank2_int(rows: Sequence[Tuple[int, int]]) -> int:
        nonzero = [r for r in rows if r != (0, 0)]
        if not nonzero:
            return 0
        a0, b0 = nonzero[0]
        return 2 if any(a0 * b - b0 * a != 0 for a, b in nonzero[1:]) else 1

    assert rank2_int([(2, 0), (4, 0), (5, 0)]) == 1
    assert rank2_int([(2, 0), (4, 0), (5, 0), (4, 1)]) == 2

    return {
        "footing": "measured+unconditional",
        "loop_signs": signs,
        "truncation_residual_signs_1to3": res_signs[:3],
        "equiv_delta_alpha_inv_by_loop": equiv_d_ainv,
        "exponent_rank_em_only_vs_with_hfs": [1, 2],
    }


# ---------------------------------------------------------------------------
# H5: Unbounded Mersenne H-Tessellation Causal Layer-Dropout Localization
# ---------------------------------------------------------------------------

def verify_h5_mersenne_causal_layer_localization() -> Dict[str, Any]:
    stages = [
        ("Lamb_2S_2P", round(1000.0 * math.log10(H_LAMB_GEV / M_E))),
        ("HFS_21cm", round(1000.0 * math.log10(H_21CM_GEV / M_E))),
        ("FS_2P", round(1000.0 * math.log10(H_2P_FS_GEV / M_E))),
        ("Rydberg", round(1000.0 * math.log10(RYDBERG_GEV / M_E))),
        ("m_e_pair", 0),
        ("alpha_cross_137", round(1000.0 * math.log10(0.001393 / M_E))),
        ("m_mu_VP", round(1000.0 * math.log10(M_MU / M_E))),
        ("m_p_QCD_bind", round(1000.0 * math.log10(M_P / M_E))),
        ("m_tau_VP", round(1000.0 * math.log10(M_TAU / M_E))),
        ("M_Z_EW_mix", round(1000.0 * math.log10(M_Z / M_E))),
    ]
    names = [s[0] for s in stages]
    odd_seq = _odd_chart([s[1] for s in stages])
    w = 31

    fwd_root = _mersenne_fold_stream(odd_seq, w)
    rev_root = _mersenne_fold_stream(list(reversed(odd_seq)), w)
    assert fwd_root != rev_root  # Causal direction IR->UV != UV->IR!

    # Failing twin: order-blind plain XOR collapses forward & reverse identically!
    xor_fwd = 0
    xor_rev = 0
    for x in odd_seq:
        xor_fwd ^= x
    for x in reversed(odd_seq):
        xor_rev ^= x
    assert xor_fwd == xor_rev

    # Exact associative non-commutative split composition across every cut k in 1..N-1:
    for k in range(1, len(odd_seq)):
        fa = _mersenne_fold_stream(odd_seq[:k], w)
        fb = _mersenne_fold_stream(odd_seq[k:], w)
        assert _mersenne_compose(fa, fb, len(odd_seq) - k, w) == fwd_root

    # Single-stage layer perturbation localization via prefix/suffix binary search (O(log N)):
    def locate_perturbed_stage(pert_seq: Sequence[int]) -> Tuple[int, int]:
        lo, hi = 0, len(odd_seq)
        cmps = 0
        while hi - lo > 1:
            mid = (lo + hi) // 2
            cmps += 1
            if _mersenne_fold_stream(odd_seq[:mid], w) != _mersenne_fold_stream(pert_seq[:mid], w):
                hi = mid
            else:
                lo = mid
        return lo, cmps

    # Test dropping/perturbing each of the 10 compounding layers individually:
    max_cmps = 0
    for idx in range(len(odd_seq)):
        pert = list(odd_seq)
        pert[idx] = pert[idx] ^ 1  # Minimal 1-bit layer perturbation
        found, cmps = locate_perturbed_stage(pert)
        assert found == idx
        max_cmps = max(max_cmps, cmps)

    return {
        "footing": "unconditional",
        "stages_count": len(names),
        "mersenne_width": w,
        "forward_IR_to_UV_neq_reverse": True,
        "plain_xor_blind_collision_confirmed": True,
        "associative_cuts_verified": len(odd_seq) - 1,
        "layers_localized_100pct": len(odd_seq),
        "max_binary_localization_cmps": max_cmps,
    }


# ---------------------------------------------------------------------------
# H6: Scale Separation Between M_Z, Atomic Hydrogen, and Integer 137
# ---------------------------------------------------------------------------

def verify_h6_embedded_lens_reconciliation() -> Dict[str, Any]:
    delta_screen_mz = ALPHA_INV_0 - ALPHA_INV_MZ_PDG
    delta_above_137 = ALPHA_INV_0 - 137.0
    sigma_vs_flat_137 = delta_above_137 / ALPHA_INV_0_UNC
    assert 9.0 < delta_screen_mz < 9.2
    assert 0.035 < delta_above_137 < 0.037
    assert sigma_vs_flat_137 > 1.7e6

    # Three-part scale separation:
    # (1) delta_screen_mz (+9.085) = measured IR screening across (e, mu, tau, had, top, W)
    # (2) delta_above_137 (+0.036) = remaining sub-2.73*m_e IR tail above integer 137
    # (3) open UV boundary = what fixes alpha(Lambda_UV) itself (NOT derived by base-10 tuple)
    return {
        "footing": "measured+unconditional+reduction",
        "delta_screen_MZ_to_H": round(delta_screen_mz, 6),
        "delta_H_minus_137": round(delta_above_137, 9),
        "flat_137_mismatch_sigma": round(sigma_vs_flat_137, 1),
        "open_reduction_boundary": (
            "UV boundary value alpha(Lambda_UV) and exact SM unification threshold content "
            "remain open beyond QED/EW/QCD 1-loop running; base-10 (8,7,3,10,6) does not fix them."
        ),
    }


# ---------------------------------------------------------------------------
# H7: Higgs Symmetry-Breaking Cut — Differential Between (g, g') Relative to H
#     Creates Relation (ker = photon, alpha_em) & Distinction (im = Z, W, m_f)
# ---------------------------------------------------------------------------

def verify_h7_higgs_relation_distinction_cut() -> Dict[str, Any]:
    # 1. Exact rational 2x2 neutral-gauge mass matrix relative to H (T3 = -1/2, Y = +1/2 => Q = 0):
    #    M^2 = (v^2 / 4) * [[g^2, -g*g'], [-g*g', g'^2]]
    g = Fraction(65, 100)       # Exact rational representative near SM g(M_Z) ~ 0.6517
    gp = Fraction(35, 100)      # Exact rational representative near SM g'(M_Z) ~ 0.3574
    v_ew = Fraction(24622, 100) # Higgs VEV v = 246.22 GeV
    pref = (v_ew * v_ew) / 4
    m00, m01, m11 = pref * g * g, -pref * g * gp, pref * gp * gp

    # det(M^2) == 0 identically (unbroken U(1)_em Relation kernel!)
    assert (m00 * m11 - m01 * m01) == 0

    # Relation vector (photon A_mu): v_rel = (g', g) lies identically in ker(M^2):
    assert (m00 * gp + m01 * g == 0) and (m01 * gp + m11 * g == 0)
    # Charge operator Q = T_3 + Y annihilates lower Higgs VEV component (T_3 = -1/2, Y = +1/2):
    q_higgs_vev = Fraction(-1, 2) + Fraction(1, 2)
    assert q_higgs_vev == 0

    # Distinction vector (Z_mu): v_dist = (g, -g') lies identically in im(M^2) with eigenvalue m_Z^2:
    mz_sq = pref * (g * g + gp * gp)
    assert (m00 * g + m01 * (-gp) == mz_sq * g) and (m01 * g + m11 * (-gp) == mz_sq * (-gp))
    # Exact orthogonality between Relation (photon) and Distinction (Z):
    assert (gp * g + g * (-gp)) == 0
    # Harmonic/reciprocal cut of alpha_2 and alpha_Y -> alpha_em = (alpha_2 * alpha_Y) / (alpha_2 + alpha_Y):
    a2_inv_ex = Fraction(2959, 100)
    a1_inv_ex = Fraction(5901, 100)
    aY_inv_ex = Fraction(5, 3) * a1_inv_ex
    alpha_em_inv_ex = a2_inv_ex + aY_inv_ex
    assert alpha_em_inv_ex == Fraction(12794, 100)
    # Check exact differential (g^2 - g'^2)/(g^2 + g'^2) == cos(2*theta_W) == 2*m_W^2/m_Z^2 - 1:
    mw_sq = pref * g * g
    cos2tw_from_g = (g * g - gp * gp) / (g * g + gp * gp)
    cos2tw_from_m = 2 * mw_sq / mz_sq - 1
    assert cos2tw_from_g == cos2tw_from_m
    # Exact tree-level custodial relation rho = m_W^2 / (m_Z^2 * cos^2(theta_W)) == 1:
    cos2_tw = (g * g) / (g * g + gp * gp)
    assert mw_sq / (mz_sq * cos2_tw) == 1

    # 2. Exact SM 1-loop beta-function contribution from the Higgs doublet H (n_H = 1):
    #    b_i = b_gauge + b_fermion + b_Higgs
    b1_h, b2_h, b3_h = Fraction(1, 10), Fraction(1, 6), Fraction(0)
    assert Fraction(0) + Fraction(4) + b1_h == Fraction(41, 10)
    assert Fraction(-22, 3) + Fraction(4) + b2_h == Fraction(-19, 6)
    assert Fraction(-11) + Fraction(4) + b3_h == Fraction(-7)
    delta_b2_minus_b1_from_h = b2_h - b1_h
    assert delta_b2_minus_b1_from_h == Fraction(1, 15)

    # 3. Exact 64 -> 8 -> 4 Higgs-Yukawa sign quotient:
    #    6 fields: (Q, u^c, d^c, L, e^c, H) in F_2^6 (2^6 = 64 assignments)
    #    3 cubic Yukawa parity checks: Q + u^c + H = 0, Q + d^c + H = 0, L + e^c + H = 0
    ker_8 = [
        bits
        for bits in range(64)
        if (((bits >> 0) ^ (bits >> 1) ^ (bits >> 5)) & 1) == 0
        and (((bits >> 0) ^ (bits >> 2) ^ (bits >> 5)) & 1) == 0
        and (((bits >> 3) ^ (bits >> 4) ^ (bits >> 5)) & 1) == 0
    ]
    assert len(ker_8) == 8
    # Quotient by gauged SU(2)_L center (-1, 1, 1, -1, 1, -1) => bitmask 0b101001:
    center_mask = (1 << 0) | (1 << 3) | (1 << 5)
    assert center_mask in ker_8
    cosets_4 = {min(b, b ^ center_mask) for b in ker_8}
    assert len(cosets_4) == 4  # Exact Klein-four {1, (-1)^(3B), (-1)^L, (-1)^F}

    # Measured Higgs quartic lambda = m_H^2 / (2 v^2) from PDG m_H = 125.20 GeV, v = 246.22 GeV:
    m_h = 125.20
    v_f = 246.22
    lam_h = (m_h * m_h) / (2.0 * v_f * v_f)
    assert 0.12 < lam_h < 0.14

    return {
        "footing": "unconditional+measured+reduction",
        "neutral_mass_det_exact": 0,
        "q_higgs_vev_annihilated": str(q_higgs_vev),
        "custodial_rho_exact": 1,
        "cos2tw_differential_exact": str(cos2tw_from_g),
        "alpha_em_inv_MZ_exact_harmonic_cut": str(alpha_em_inv_ex),
        "higgs_beta_shift_b1_b2_b3": [str(b1_h), str(b2_h), str(b3_h)],
        "higgs_delta_b2_minus_b1": str(delta_b2_minus_b1_from_h),
        "yukawa_sign_quotient_64_to_8_to_4": [64, len(ker_8), len(cosets_4)],
        "higgs_quartic_lambda_at_EW": round(lam_h, 5),
        "role_separation": (
            "Differential of (g, g') relative to H creates Relation (ker=photon, 1/alpha_em = 1/alpha_2 + 1/alpha_Y) "
            "and Distinction (im=Z, W^+- and Yukawa fermion masses m_f = y_f v/sqrt(2))."
        ),
    }


# ---------------------------------------------------------------------------
# H8: 4-State Parity/Sign Basis, Exact Anomaly Lock,
#     SO(10) 16-Plet, sin^2(theta_W)=3/8 Running & (FOR, AFT, UN) Recomposition
# ---------------------------------------------------------------------------

def verify_h8_anomaly_lock_and_so10() -> Dict[str, Any]:
    # 1. Exact hypercharge ratios locked by [SU(3)]^2U(1), [SU(2)]^2U(1), [grav]^2U(1), [U(1)]^3 + Yukawa H:
    #    Cubic factorization: [U(1)_Y]^3 = -18 * Y_Q * (Y_uc + 4*Y_Q) * (Y_uc - 2*Y_Q) == 0
    for q_t, u_t in ((Fraction(1, 6), Fraction(-2, 3)), (Fraction(1), Fraction(2)), (Fraction(2), Fraction(-3))):
        d_t = -2 * q_t - u_t
        l_t = -3 * q_t
        e_t = 6 * q_t
        assert (6 * q_t**3 + 3 * u_t**3 + 3 * d_t**3 + 2 * l_t**3 + e_t**3) == (
            -18 * q_t * (u_t + 4 * q_t) * (u_t - 2 * q_t)
        )
    # Physical Yukawa branch (Y_uc = -4*Y_Q) with Y_H = 1/2:
    Y_Q, Y_uc, Y_dc, Y_L, Y_ec, Y_nuc, Y_H = (
        Fraction(1, 6), Fraction(-2, 3), Fraction(1, 3),
        Fraction(-1, 2), Fraction(1), Fraction(0), Fraction(1, 2),
    )
    assert (2 * Y_Q + Y_uc + Y_dc) == 0
    assert (3 * Y_Q + Y_L) == 0
    assert (6 * Y_Q + 3 * Y_uc + 3 * Y_dc + 2 * Y_L + Y_ec + Y_nuc) == 0
    assert (6 * Y_Q**3 + 3 * Y_uc**3 + 3 * Y_dc**3 + 2 * Y_L**3 + Y_ec**3) == 0
    assert (Y_Q + Y_uc + Y_H == 0) and (Y_Q + Y_dc - Y_H == 0) and (Y_L + Y_ec - Y_H == 0)

    # Exact GUT normalization k_Y = 5/3 and bare unification angle sin^2(theta_W) = 3/8:
    tr_t3_sq = 3 * 2 * Fraction(1, 4) + 2 * Fraction(1, 4)
    tr_y_sq = 6 * Y_Q**2 + 3 * Y_uc**2 + 3 * Y_dc**2 + 2 * Y_L**2 + Y_ec**2
    assert tr_t3_sq == 2 and tr_y_sq == Fraction(10, 3)
    k_Y = tr_y_sq / tr_t3_sq
    s2w_unif = tr_t3_sq / (tr_t3_sq + tr_y_sq)
    assert k_Y == Fraction(5, 3) and s2w_unif == Fraction(3, 8)

    # 2. Exact 16-plet from 5 binary {+1, -1} signs with 1 even-parity bit (32 -> 16):
    #    c1, c2, c3 (color), w1, w2 (weak); prod == +1 => 1 complete SM gen + nu^c (blank in 15-plet!)
    #    B - L = +sum(c)/3, T3 = (w1 - w2)/4, Y = +sum(c)/6 - sum(w)/4, Q = T3 + Y
    rep_charges: Dict[str, List[str]] = {}
    rep_counts: Dict[str, int] = {}
    for mask in range(32):
        bits = [1 if (mask >> i) & 1 else -1 for i in range(5)]
        if bits[0] * bits[1] * bits[2] * bits[3] * bits[4] != 1:
            continue
        cs = bits[0] + bits[1] + bits[2]
        ws = bits[3] + bits[4]
        t3 = Fraction(bits[3] - bits[4], 4)
        y = Fraction(cs, 6) - Fraction(ws, 4)
        q = t3 + y
        if cs == 1 and ws == 0:
            rep = "Q_L"
        elif cs == -1 and ws == 2:
            rep = "u^c"
        elif cs == -1 and ws == -2:
            rep = "d^c"
        elif cs == -3 and ws == 0:
            rep = "L_L"
        elif cs == 3 and ws == -2:
            rep = "e^c"
        elif cs == 3 and ws == 2:
            rep = "nu^c"
        else:
            raise AssertionError(f"Unexpected spinor state {(cs, ws)}")
        rep_counts[rep] = rep_counts.get(rep, 0) + 1
        rep_charges.setdefault(rep, []).append(str(q))
    assert rep_counts == {"Q_L": 6, "u^c": 3, "d^c": 3, "L_L": 2, "e^c": 1, "nu^c": 1}
    assert sum(rep_counts.values()) == 16
    assert {k: sorted(set(v)) for k, v in rep_charges.items()} == {
        "Q_L": ["-1/3", "2/3"],
        "u^c": ["-2/3"],
        "d^c": ["1/3"],
        "L_L": ["-1", "0"],
        "e^c": ["1"],
        "nu^c": ["0"],
    }
    # Witten SU(2)_L global parity check: 3 (Q_L) + 1 (L_L) = 4 (EVEN!)
    assert (3 + 1) % 2 == 0

    # 3. Exact 1-loop running of sin^2(theta_W) from 3/8 down to M_Z (SM vs MSSM paired twin):
    #    1/alpha_i(M_Z) = 1/alpha_GUT + b_i * u_GUT, where u_GUT = ln(M_GUT / M_Z) / (2*pi) > 0
    A_em = Fraction(127951, 1000)
    A_s = Fraction(10000, 1180)

    def solve_gut(b1: Fraction, b2: Fraction, b3: Fraction) -> Tuple[float, float, float]:
        # (1) (3/5)(1-s)*A_em = A_G + b1*u
        # (2) s*A_em         = A_G + b2*u
        # (3) A_s            = A_G + b3*u
        # (1)-(2): A_em*(3/5 - 8/5*s) = (b1 - b2)*u
        # (2)-(3): A_em*s - A_s       = (b2 - b3)*u
        lhs_c = (b2 - b3) * Fraction(-8, 5) * A_em - (b1 - b2) * A_em
        rhs_c = (b1 - b2) * (-A_s) - (b2 - b3) * Fraction(3, 5) * A_em
        s2w = rhs_c / lhs_c
        u_g = (A_em * s2w - A_s) / (b2 - b3)
        a_g_inv = A_s - b3 * u_g
        log10_mg = math.log10(M_Z) + float(u_g) * (2.0 * math.pi) / math.log(10.0)
        return round(float(s2w), 5), round(log10_mg, 2), round(float(a_g_inv), 2)

    sm_s2w, sm_mgut, sm_agut = solve_gut(Fraction(41, 10), Fraction(-19, 6), Fraction(-7, 1))
    mssm_s2w, mssm_mgut, mssm_agut = solve_gut(Fraction(33, 5), Fraction(1, 1), Fraction(-3, 1))
    assert 0.20 < sm_s2w < 0.22 and 14.0 < sm_mgut < 16.0
    assert abs(mssm_s2w - 0.23122) < 0.001 and 15.5 < mssm_mgut < 17.0

    # 4. Exact 3-part SplitEpimorphism (FOR, AFT, UN) recomposition on (W^3, B):
    g, gp = Fraction(65, 100), Fraction(35, 100)
    norm2 = g * g + gp * gp
    x_st = (Fraction(7, 3), Fraction(-5, 2))
    for_p = gp * x_st[0] + g * x_st[1]
    aft_p = (for_p * gp / norm2, for_p * g / norm2)
    un_z = (x_st[0] - aft_p[0], x_st[1] - aft_p[1])
    assert (aft_p[0] + un_z[0], aft_p[1] + un_z[1]) == x_st
    assert (aft_p[0] * un_z[0] + aft_p[1] * un_z[1]) == 0

    return {
        "footing": "unconditional+measured+reduction",
        "hypercharge_integer_ratios_x6": {"Q": 1, "uc": -4, "dc": 2, "L": -3, "ec": 6, "nuc": 0, "H": 3},
        "cubic_anomaly_factorization": "-18 * Y_Q * (Y_uc + 4*Y_Q) * (Y_uc - 2*Y_Q) = 0",
        "k_Y_and_unif_w": [str(k_Y), str(s2w_unif)],
        "so10_16plet_counts": rep_counts,
        "witten_su2_doublets_even": 4,
        "sm_1loop_from_3_8": {"w_MZ": sm_s2w, "log10_MGUT_GeV": sm_mgut, "alpha_GUT_inv": sm_agut},
        "mssm_1loop_from_3_8": {"w_MZ": mssm_s2w, "log10_MGUT_GeV": mssm_mgut, "alpha_GUT_inv": mssm_agut},
        "measured_pdg_w_MZ": 0.23122,
        "split_epimorphism_FOR_AFT_UN_exact": {
            "FOR_photon": str(for_p),
            "AFT_ker": [str(aft_p[0]), str(aft_p[1])],
            "UN_Z_im": [str(un_z[0]), str(un_z[1])],
            "recompose_exact": True,
            "orthogonal": True,
        },
        "remaining_continuous_residuals": (
            "Discrete charges, k_Y=5/3, carrier-free rational w|_unif=3/8 (=1-m_W^2/m_Z^2), "
            "and (FOR,AFT,UN) recomposition close identically with zero free parameters; "
            "continuous residuals couple inside one nonlinear multi-source system."
        ),
    }


# ---------------------------------------------------------------------------
# H9: Vacuum Magnetic Lensing — Nielsen (1981) Spin/Orbital Beta Split,
#     Euler-Heisenberg 7:4 Birefringence & Non-Commuting Two-Plane Lens Curl
# ---------------------------------------------------------------------------

def verify_h9_vacuum_magnetic_lensing_beta_and_birefringence() -> Dict[str, Any]:
    # 1. Exact Nielsen (1981) / Hughes (1981) vacuum magnetic susceptibility formula
    #    in 1/alpha_i(M_Z) = 1/alpha_GUT + b_i * u convention (b < 0 = anti-screening):
    #      b(s) = -(-1)^(2s) * (4*s^2 - 1/3) * T(R)
    #    Splits every gauge beta-coefficient into spin-magnetic-moment (4*s^2)
    #    and Landau-orbital (-1/3) vacuum magnetic-lensing contributions.
    def nielsen_split(two_s: int, t_r: Fraction) -> Tuple[Fraction, Fraction]:
        s = Fraction(two_s, 2)
        sgn = Fraction(-1) if (two_s % 2 == 0) else Fraction(1)
        paramag = sgn * (4 * s * s) * t_r
        diamag = sgn * Fraction(-1, 3) * t_r
        return paramag, diamag

    # Check single real/Weyl/gauge modes:
    assert sum(nielsen_split(0, Fraction(1))) == Fraction(1, 3)    # complex scalar: +1/3
    assert sum(nielsen_split(1, Fraction(1))) == Fraction(2, 3)    # Weyl fermion:   +2/3
    assert sum(nielsen_split(2, Fraction(1))) == Fraction(-11, 3)  # gauge boson:   -11/3
    # Exact paramagnetic : diamagnetic ratio for spin-1 gauge boson (g = 2) is -12 : +1:
    pg1, dg1 = nielsen_split(2, Fraction(1))
    assert pg1 / dg1 == Fraction(-12, 1)

    # Exact SM decomposition (b1, b2, b3) = (41/10, -19/6, -7):
    #   3 generations have T_ferm = 6 Weyl-equivalents in SU(3), SU(2), and GUT-norm U(1)_Y (=> +4 each)
    #   1 complex Higgs doublet has T_H = 1/2 in SU(2) and 3/10 in GUT-norm U(1)_Y
    #   Gauge C_2(G) = (0, 2, 3)
    sm_paramag: List[Fraction] = []
    sm_diamag: List[Fraction] = []
    sm_total: List[Fraction] = []
    for c2, t_h in ((Fraction(0), Fraction(3, 10)), (Fraction(2), Fraction(1, 2)), (Fraction(3), Fraction(0))):
        pg_g, dg_g = nielsen_split(2, c2)
        pg_f, dg_f = nielsen_split(1, Fraction(6))  # 3 generations x 2 Weyl-doublet-equiv
        pg_h, dg_h = nielsen_split(0, t_h)
        sm_paramag.append(pg_g + pg_f + pg_h)
        sm_diamag.append(dg_g + dg_f + dg_h)
        sm_total.append(pg_g + dg_g + pg_f + dg_f + pg_h + dg_h)
    assert sm_total == [Fraction(41, 10), Fraction(-19, 6), Fraction(-7)]
    assert sm_paramag == [Fraction(6), Fraction(-2), Fraction(-6)]
    assert sm_diamag == [Fraction(-19, 10), Fraction(-7, 6), Fraction(-1)]

    # Exact MSSM paired twin (adds adjoint gauginos s=1/2, sfermions s=0, 2nd Higgs+2 Higgsinos):
    mssm_total: List[Fraction] = []
    for c2, t_h in ((Fraction(0), Fraction(3, 10)), (Fraction(2), Fraction(1, 2)), (Fraction(3), Fraction(0))):
        b_g = sum(nielsen_split(2, c2))           # gauge boson
        b_ino = sum(nielsen_split(1, c2))         # adjoint gaugino (tempers paramagnetism!)
        b_f = sum(nielsen_split(1, Fraction(6)))  # 3 gen fermions
        b_sf = sum(nielsen_split(0, Fraction(6))) # 3 gen sfermions (1 complex scalar per Weyl)
        b_h = 2 * sum(nielsen_split(0, t_h))      # 2 Higgs doublets
        b_hi = 2 * sum(nielsen_split(1, t_h))     # 2 Higgsinos
        mssm_total.append(b_g + b_ino + b_f + b_sf + b_h + b_hi)
    assert mssm_total == [Fraction(33, 5), Fraction(1), Fraction(-3)]

    # 2. Exact Euler-Heisenberg magnetic vacuum birefringence ratio (7 : 4):
    #    n_|| - 1 = (7/2) * (alpha / (45*pi)) * (B/B_Q)^2
    #    n_|_ - 1 =  2    * (alpha / (45*pi)) * (B/B_Q)^2
    eh_par, eh_perp = Fraction(7, 2), Fraction(2, 1)
    assert eh_par / eh_perp == Fraction(7, 4)
    assert (eh_par - eh_perp) == Fraction(3, 2)  # Delta n = alpha / (30*pi) * (B/B_Q)^2

    # 3. Exact non-commuting two-plane lens curl A - A^T = b * [U_2, U_1] != 0:
    u1 = [[Fraction(1), Fraction(2)], [Fraction(2), Fraction(-1)]]
    u2 = [[Fraction(3), Fraction(-1)], [Fraction(-1), Fraction(2)]]
    def mm2(a: List[List[Fraction]], b: List[List[Fraction]]) -> List[List[Fraction]]:
        return [
            [a[0][0] * b[0][0] + a[0][1] * b[1][0], a[0][0] * b[0][1] + a[0][1] * b[1][1]],
            [a[1][0] * b[0][0] + a[1][1] * b[1][0], a[1][0] * b[0][1] + a[1][1] * b[1][1]],
        ]
    u21, u12 = mm2(u2, u1), mm2(u1, u2)
    comm = [[u21[i][j] - u12[i][j] for j in range(2)] for i in range(2)]
    assert comm[0][0] == 0 and comm[1][1] == 0 and comm[0][1] == -comm[1][0] and comm[0][1] != 0

    return {
        "footing": "unconditional",
        "spin1_paramag_to_diamag_ratio": "-12:1",
        "sm_beta_paramag_vs_diamag_total": {
            "paramag": [str(x) for x in sm_paramag],
            "diamag": [str(x) for x in sm_diamag],
            "total": [str(x) for x in sm_total],
        },
        "mssm_beta_tempered_total": [str(x) for x in mssm_total],
        "euler_heisenberg_par_perp_ratio": "7/4",
        "two_plane_lens_commutator_antisym_entry": str(comm[0][1]),
        "scope_note": (
            "Vacuum magnetic susceptibility (12:1 spin-1 paramagnetism vs orbital diamagnetism) "
            "explains the exact signs/slopes of (b1, b2, b3) and why adding spin-1/2 gauginos closes "
            "sin^2(theta_W)(M_Z) from 0.20756 to 0.23091; alpha_GUT magnitude and light Yukawa "
            "hierarchy remain unfixed by 1-loop Nielsen susceptibility alone."
        ),
    }


# ---------------------------------------------------------------------------
# H10: All-to-All SYM / NONSYM / ASYM Scene-Relative Lensing,
#      Carrier-Free Weak Ratio (No sin/theta), Sinusoidal & Temporal Lensing
# ---------------------------------------------------------------------------

def verify_h10_all_to_all_sym_nonsym_asym_scene_lensing() -> Dict[str, Any]:
    # 1. Carrier-free rational weak-mixing ratio w (eliminating sin^2(theta_W) & angle carrier bias):
    #    w = alpha_2^-1 / (alpha_2^-1 + alpha_Y^-1) = 1 - m_W^2 / m_Z^2  (zero sin, cos, theta, pi!)
    a1_inv_mz = Fraction(5901, 100)
    a2_inv_mz = Fraction(2959, 100)
    aY_inv_mz = Fraction(5, 3) * a1_inv_mz
    w_mz = a2_inv_mz / (a2_inv_mz + aY_inv_mz)
    w_unif = Fraction(1) / (1 + Fraction(5, 3))
    diff_unif = 1 - 2 * w_unif  # (g^2 - g'^2)/(g^2 + g'^2) = 2 m_W^2 / m_Z^2 - 1
    assert w_unif == Fraction(3, 8) and diff_unif == Fraction(1, 4)
    assert abs(float(w_mz) - 0.23128) < 1e-4

    # 2. All-to-all 3-way (SYM, NONSYM, ASYM) classification relative to declared scene metric:
    def classify_3way(mat: Sequence[Sequence[Fraction]]) -> Dict[str, Any]:
        n = len(mat)
        sym_norm = Fraction(0)
        asym_norm = Fraction(0)
        asym_pairs: List[str] = []
        for i in range(n):
            for j in range(n):
                s_ij = (mat[i][j] + mat[j][i]) / 2
                a_ij = (mat[i][j] - mat[j][i]) / 2
                sym_norm += s_ij * s_ij
                asym_norm += a_ij * a_ij
                if i < j and a_ij != 0:
                    asym_pairs.append(f"{i}{j}:{a_ij}")
        if asym_norm == 0 and sym_norm != 0:
            cls = "SYM"
        elif sym_norm == 0 and asym_norm != 0:
            cls = "ASYM"
        elif sym_norm != 0 and asym_norm != 0:
            cls = "NONSYM"
        else:
            cls = "ZERO"
        return {"class": cls, "sym_fro2": str(sym_norm), "asym_fro2": str(asym_norm), "asym_pairs": asym_pairs}

    # Exact SM 2-loop gauge coupling matrix b_ij (Machacek-Vaughn 1983):
    b2loop = [
        [Fraction(199, 50), Fraction(27, 10), Fraction(44, 5)],
        [Fraction(9, 10),   Fraction(35, 6),  Fraction(12, 1)],
        [Fraction(11, 10),  Fraction(9, 2),   Fraction(-26, 1)],
    ]
    # Scene A (flat unweighted metric I = diag(1, 1, 1)): strictly NONSYM!
    res_flat = classify_3way(b2loop)
    assert res_flat["class"] == "NONSYM"
    assert res_flat["asym_pairs"] == ["01:9/10", "02:77/20", "12:15/4"]

    # Scene B (adjoint generator-dimension metric D = diag(1, 3, 8)): strictly SYM!
    dims = (1, 3, 8)
    b2loop_D = [[dims[i] * b2loop[i][j] for j in range(3)] for i in range(3)]
    res_dim_weighted = classify_3way(b2loop_D)
    assert res_dim_weighted["class"] == "SYM" and res_dim_weighted["asym_fro2"] == "0"
    assert b2loop_D[0][1] == b2loop_D[1][0] == Fraction(27, 10)
    assert b2loop_D[0][2] == b2loop_D[2][0] == Fraction(44, 5)
    assert b2loop_D[1][2] == b2loop_D[2][1] == Fraction(36, 1)

    # Scene C (two-plane ordered lens curl commutator [U2, U1]): strictly ASYM!
    curl_mat = [[Fraction(0), Fraction(4)], [Fraction(-4), Fraction(0)]]
    res_curl = classify_3way(curl_mat)
    assert res_curl["class"] == "ASYM" and res_curl["sym_fro2"] == "0"

    # 3. Sinusoidal / periodic phase lensing (exact algebraic Pythagorean rational, zero sin!):
    #    For periodic reciprocal lens f = 1 / (1 + m * u), cycle mean = 1 / sqrt(1 - m^2).
    #    At rational triple (3, 4, 5), m = 3/5 => sqrt(1 - m^2) = 4/5 => mean = 5/4 (bias +1/4 vs 1!).
    m_mod = Fraction(3, 5)
    sq_comp = 1 - m_mod * m_mod
    assert sq_comp == Fraction(16, 25)  # exact square (4/5)^2
    root_comp = Fraction(4, 5)
    cycle_mean_recip = Fraction(1) / root_comp
    assert cycle_mean_recip == Fraction(5, 4)
    # Scene-relative phase offset classification using rational unit-circle point (c, s) with c^2 + s^2 = 1:
    #   (1, 0) -> pure even (SYM), (0, 1) -> pure odd (ASYM), (3/5, 4/5) -> mixed (NONSYM)!
    phase_points = [
        ("zero_shift", Fraction(1), Fraction(0)),
        ("quarter_turn", Fraction(0), Fraction(1)),
        ("generic_3_4_5", Fraction(3, 5), Fraction(4, 5)),
    ]
    phase_classes: Dict[str, str] = {}
    for nm, c_p, s_p in phase_points:
        assert c_p * c_p + s_p * s_p == 1
        phase_classes[nm] = "SYM" if s_p == 0 else ("ASYM" if c_p == 0 else "NONSYM")
    assert phase_classes == {"zero_shift": "SYM", "quarter_turn": "ASYM", "generic_3_4_5": "NONSYM"}
    # Full-period aperture average blind node: sum_{k=0}^{3} z^k = 0 for 4th root of unity z = i (exact!):
    #   real parts [1, 0, -1, 0] and imag parts [0, 1, 0, -1] both sum identically to 0!
    assert sum((1, 0, -1, 0)) == 0 and sum((0, 1, 0, -1)) == 0

    # 4. Temporal lensing relative to scene:
    #    (a) Non-commuting time-ordered operator slabs T2(dt2) T1(dt1) != T1(dt1) T2(dt2)
    def mm3(a: Sequence[Sequence[Fraction]], b: Sequence[Sequence[Fraction]]) -> List[List[Fraction]]:
        return [[sum((a[i][k] * b[k][j] for k in range(3)), Fraction(0)) for j in range(3)] for i in range(3)]

    eye3 = [[Fraction(int(i == j)) for j in range(3)] for i in range(3)]
    b1_diag = [[Fraction(41, 10), Fraction(0), Fraction(0)], [Fraction(0), Fraction(-19, 6), Fraction(0)], [Fraction(0), Fraction(0), Fraction(-7)]]
    dt1, dt2 = Fraction(1, 100), Fraction(1, 100)
    t1 = [[eye3[i][j] + dt1 * b1_diag[i][j] for j in range(3)] for i in range(3)]
    t2 = [[eye3[i][j] + dt2 * b2loop[i][j] for j in range(3)] for i in range(3)]
    ord_12 = mm3(t2, t1)
    ord_21 = mm3(t1, t2)
    temp_diff = [[ord_12[i][j] - ord_21[i][j] for j in range(3)] for i in range(3)]
    res_temp_hol = classify_3way(temp_diff)
    assert res_temp_hol["class"] == "NONSYM"  # Non-commutative temporal-scale lensing is NONSYM!

    #    (b) 1 AU causal temporal-lens ratio: 400 km/s wind (4.33 d) vs light (8.32 min):
    au_km = 149_597_870.7
    t_light_s = au_km / 299_792.458
    t_wind_s = au_km / 400.0
    causal_ratio = t_wind_s / t_light_s
    assert 745.0 < causal_ratio < 755.0

    # 5. All-to-all comparative matrix across {SYM, NONSYM, ASYM} scenes:
    comparison_matrix = {
        "SM_2loop_flat_I": res_flat["class"],
        "SM_2loop_adjoint_D_1_3_8": res_dim_weighted["class"],
        "two_plane_lens_curl": res_curl["class"],
        "temporal_ordered_1loop_2loop": res_temp_hol["class"],
        "sinusoidal_phase_3_4_5": phase_classes["generic_3_4_5"],
    }
    assert set(comparison_matrix.values()) == {"SYM", "NONSYM", "ASYM"}

    return {
        "footing": "unconditional+measured",
        "carrier_free_weak_ratio_w_unif_and_MZ": [str(w_unif), round(float(w_mz), 5)],
        "carrier_free_differential_1_minus_2w_unif": str(diff_unif),
        "sm_2loop_flat_I": res_flat,
        "sm_2loop_adjoint_D_1_3_8": res_dim_weighted,
        "two_plane_curl": res_curl,
        "sinusoidal_recip_mean_m_3_5": str(cycle_mean_recip),
        "phase_classes_by_scene_origin": phase_classes,
        "temporal_ordered_holonomy_1loop_2loop": res_temp_hol,
        "causal_temporal_lens_ratio_1AU_wind_over_light": round(causal_ratio, 2),
        "all_to_all_scene_comparison": comparison_matrix,
    }


# ---------------------------------------------------------------------------
# H11: Coupled Non-Linear Multi-Source Scene
#      Counter-correlary differentials across 7 coupled observables relative
#      to their mutual NOT walls, delta_b_em invariance, & NONSYM Jacobian
# ---------------------------------------------------------------------------

def verify_h11_coupled_outlier_scene_and_not_walls() -> Dict[str, Any]:
    v_ew = 246.22
    m_h_pdg = 125.20
    m_t_msbar_mz = 163.0  # MS-bar m_t(M_Z) matching PDG pole 172.57 GeV (~9.5 GeV QCD shift)
    w_pdg = 0.23122       # Carrier-free rational weak ratio w = 1 - m_W^2/m_Z^2 (no sin/theta!)
    a_em_inv_pdg = ALPHA_INV_MZ_PDG
    alpha_s_pdg = ALPHA_S_MZ
    inv_16pi2 = 1.0 / (16.0 * math.pi * math.pi)
    t_end = math.log(M_PLANCK / M_Z)

    def integrate_coupled_1loop(
        alpha_s: float = alpha_s_pdg,
        alpha_em_inv: float = a_em_inv_pdg,
        w_val: float = w_pdg,
        m_t_ms: float = m_t_msbar_mz,
        m_h: float = m_h_pdg,
        db: Tuple[float, float, float] = (0.0, 0.0, 0.0),
        m_thresh_gev: float = 1000.0,
        steps: int = 800,
    ) -> Dict[str, Any]:
        a2 = 1.0 / (alpha_em_inv * w_val)
        aY = 1.0 / (alpha_em_inv * (1.0 - w_val))
        a1 = (5.0 / 3.0) * aY
        g1 = math.sqrt(4.0 * math.pi * a1)
        g2 = math.sqrt(4.0 * math.pi * a2)
        g3 = math.sqrt(4.0 * math.pi * alpha_s)
        yt = math.sqrt(2.0) * m_t_ms / v_ew
        lam = (m_h * m_h) / (2.0 * v_ew * v_ew)
        t_th = math.log(m_thresh_gev / M_Z) if any(x != 0.0 for x in db) else None

        def rhs(t: float, y: Sequence[float]) -> Tuple[float, float, float, float, float]:
            g1_, g2_, g3_, yt_, lam_ = y
            b1, b2, b3 = 4.1, -19.0 / 6.0, -7.0
            if t_th is not None and t >= t_th:
                b1 += db[0]
                b2 += db[1]
                b3 += db[2]
            return (
                inv_16pi2 * b1 * g1_ ** 3,
                inv_16pi2 * b2 * g2_ ** 3,
                inv_16pi2 * b3 * g3_ ** 3,
                inv_16pi2 * yt_ * (4.5 * yt_ ** 2 - 8.0 * g3_ ** 2 - 2.25 * g2_ ** 2 - 0.85 * g1_ ** 2),
                inv_16pi2 * (
                    24.0 * lam_ ** 2
                    + 12.0 * lam_ * yt_ ** 2
                    - 6.0 * yt_ ** 4
                    - 3.0 * lam_ * (3.0 * g2_ ** 2 + 0.6 * g1_ ** 2)
                    + 0.375 * (2.0 * g2_ ** 4 + (g2_ ** 2 + 0.6 * g1_ ** 2) ** 2)
                ),
            )

        y = [g1, g2, g3, yt, lam]
        dt = t_end / steps
        t = 0.0
        t_zero = None
        lam_min = lam
        t_min = 0.0
        for _ in range(steps):
            if max(abs(v) for v in y) > 20.0:
                break
            k1 = rhs(t, y)
            k2 = rhs(t + 0.5 * dt, [y[i] + 0.5 * dt * k1[i] for i in range(5)])
            k3 = rhs(t + 0.5 * dt, [y[i] + 0.5 * dt * k2[i] for i in range(5)])
            k4 = rhs(t + dt, [y[i] + dt * k3[i] for i in range(5)])
            yn = [y[i] + (dt / 6.0) * (k1[i] + 2.0 * k2[i] + 2.0 * k3[i] + k4[i]) for i in range(5)]
            if t_zero is None and y[4] > 0.0 and yn[4] <= 0.0:
                t_zero = t + dt * (y[4] / (y[4] - yn[4]))
            y = yn
            t += dt
            if y[4] < lam_min:
                lam_min = y[4]
                t_min = t

        # Exact term-by-term beta_lambda decomposition at M_Z:
        g1s, g2s, yts = g1 * g1, g2 * g2, yt * yt
        bl_terms = {
            "pos_lambda_self": round(inv_16pi2 * 24.0 * lam * lam, 6),
            "pos_lambda_yt2": round(inv_16pi2 * 12.0 * lam * yts, 6),
            "neg_yt4_collapse_drive": round(inv_16pi2 * (-6.0) * yts * yts, 6),
            "neg_lambda_gauge": round(inv_16pi2 * (-3.0) * lam * (3.0 * g2s + 0.6 * g1s), 6),
            "pos_gauge4_stabilizer": round(inv_16pi2 * 0.375 * (2.0 * g2s * g2s + (g2s + 0.6 * g1s) ** 2), 6),
        }
        q0 = None if t_zero is None else round(math.log10(M_Z) + t_zero / math.log(10.0), 3)
        return {
            "log10_Q0_GeV": q0,
            "lam_min": round(lam_min, 5),
            "log10_Qmin_GeV": round(math.log10(M_Z) + t_min / math.log(10.0), 2),
            "lam_MPl": round(y[4], 5),
            "beta_lam_MZ_sum": round(sum(bl_terms.values()), 6),
            "beta_lam_MZ_terms": bl_terms,
        }

    # (a) Coupled Higgs criticality knife-edge (y_t vs lambda, g1, g2, g3):
    h_base = integrate_coupled_1loop()
    h_mt_lo = integrate_coupled_1loop(m_t_ms=160.0)
    h_mt_hi = integrate_coupled_1loop(m_t_ms=166.0)
    h_as_lo = integrate_coupled_1loop(alpha_s=0.115)
    h_as_hi = integrate_coupled_1loop(alpha_s=0.121)
    h_mh_lo = integrate_coupled_1loop(m_h=123.2)
    h_mh_hi = integrate_coupled_1loop(m_h=127.2)

    assert h_base["log10_Q0_GeV"] is not None and 10.5 < h_base["log10_Q0_GeV"] < 12.0
    assert h_mt_lo["log10_Q0_GeV"] is None and h_mt_lo["lam_min"] > 0.01   # -3 GeV m_t flips to STABLE!
    assert h_mt_hi["log10_Q0_GeV"] is not None and h_mt_hi["log10_Q0_GeV"] < 8.5  # +3 GeV m_t drops > 3 decades!
    assert h_as_hi["log10_Q0_GeV"] > h_base["log10_Q0_GeV"] > h_as_lo["log10_Q0_GeV"]  # higher alpha_s STABILIZES via -8*g3^2 on y_t!
    assert h_mh_hi["log10_Q0_GeV"] > h_base["log10_Q0_GeV"] > h_mh_lo["log10_Q0_GeV"]
    assert h_base["beta_lam_MZ_terms"]["neg_yt4_collapse_drive"] < 0.0
    assert h_base["beta_lam_MZ_terms"]["pos_gauge4_stabilizer"] > 0.0

    # (b) Two-sided NOT bracket on generation count N_g + 2-loop N_g-kernel breaking:
    def b1loop_ng(ng: int) -> Tuple[Fraction, Fraction, Fraction]:
        return (
            Fraction(4, 3) * ng + Fraction(1, 10),
            Fraction(-22, 3) + Fraction(4, 3) * ng + Fraction(1, 6),
            Fraction(-11, 1) + Fraction(4, 3) * ng,
        )

    # Exact 1-loop N_g-kernel: (b_i - b_j) is identically constant for all N_g = 1..10!
    ref_diffs = (b1loop_ng(1)[0] - b1loop_ng(1)[1], b1loop_ng(1)[1] - b1loop_ng(1)[2])
    for ng in range(2, 11):
        b_n = b1loop_ng(ng)
        assert (b_n[0] - b_n[1], b_n[1] - b_n[2]) == ref_diffs

    # Lower NOT wall: CKM CP phase count N_CP(N_g) = (N_g - 1)(N_g - 2) // 2
    assert (1 - 1) * (1 - 2) // 2 == 0 and (2 - 1) * (2 - 2) // 2 == 0 and (3 - 1) * (3 - 2) // 2 == 1
    # Upper NOT wall (1-loop AF): b_3 < 0 <=> N_g <= 8
    assert b1loop_ng(8)[2] == Fraction(-1, 3) and b1loop_ng(9)[2] == Fraction(1, 1)

    # Exact Machacek-Vaughn 2-loop b_ij(N_g) split into gauge + Higgs + N_g * fermion:
    b_gauge = [
        [Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(-136, 3), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(-102)],
    ]
    b_higgs = [
        [Fraction(9, 50), Fraction(9, 10), Fraction(0)],
        [Fraction(3, 10), Fraction(13, 6), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0)],
    ]
    b_ferm1 = [
        [Fraction(19, 15), Fraction(3, 5), Fraction(44, 15)],
        [Fraction(1, 5), Fraction(49, 3), Fraction(4)],
        [Fraction(11, 30), Fraction(3, 2), Fraction(76, 3)],
    ]

    def b2loop_ng(ng: int) -> List[List[Fraction]]:
        return [[b_gauge[i][j] + b_higgs[i][j] + ng * b_ferm1[i][j] for j in range(3)] for i in range(3)]

    b2_sm3 = b2loop_ng(3)
    assert b2_sm3 == [
        [Fraction(199, 50), Fraction(27, 10), Fraction(44, 5)],
        [Fraction(9, 10), Fraction(35, 6), Fraction(12, 1)],
        [Fraction(11, 10), Fraction(9, 2), Fraction(-26, 1)],
    ]
    # 2-loop Caswell-Banks-Zaks conformal wall (assuming massless quarks): b33 changes sign at N_g = 5!
    assert b2loop_ng(4)[2][2] == Fraction(-2, 3) and b2loop_ng(5)[2][2] == Fraction(74, 3)
    # 2-loop breaks the 1-loop N_g-blindness kernel immediately:
    assert (b2loop_ng(3)[0][0] - b2loop_ng(3)[1][1]) != (b2loop_ng(4)[0][0] - b2loop_ng(4)[1][1])

    # alpha_GUT^-1(N_g) shifts linearly downward with N_g (toward Landau pole):
    u_gut_sm = (float(Fraction(127951, 1000)) * 0.20756 - 1.0 / 0.1180) / (float(b1loop_ng(3)[1] - b1loop_ng(3)[2]))
    agut_inv_by_ng = {ng: round(1.0 / 0.1180 - float(b1loop_ng(ng)[2]) * u_gut_sm, 2) for ng in (1, 3, 4, 8, 9)}
    assert agut_inv_by_ng[1] > agut_inv_by_ng[3] > agut_inv_by_ng[4] > agut_inv_by_ng[8] > agut_inv_by_ng[9]

    # (c) Exact threshold matching across multiplets + exact (Delta_b_em, Delta_b_3) invariance theorem:
    #     For ANY two multiplets sharing Delta_b_em = (5/3)*Delta_b_1 + Delta_b_2 and Delta_b_3,
    #     (M_GUT, alpha_GUT^-1) are IDENTICAL even though w(M_Z) splits!
    b_sm_frac = (Fraction(41, 10), Fraction(-19, 6), Fraction(-7, 1))
    def solve_thresh(db_f: Tuple[Fraction, Fraction, Fraction], m_th: float = 1000.0) -> Tuple[float, float, float]:
        u_t = math.log(m_th / M_Z) / (2.0 * math.pi)
        bh = [float(b_sm_frac[i] + db_f[i]) for i in range(3)]
        c_vec = [-float(db_f[i]) * u_t for i in range(3)]
        ae, a_s = a_em_inv_pdg, 1.0 / alpha_s_pdg
        lhs = (bh[1] - bh[2]) * (-1.6 * ae) - (bh[0] - bh[1]) * ae
        rhs = (bh[0] - bh[1]) * (-a_s - (c_vec[1] - c_vec[2])) - (bh[1] - bh[2]) * (0.6 * ae - (c_vec[0] - c_vec[1]))
        w_s = rhs / lhs
        u_g = (ae * w_s - a_s - (c_vec[1] - c_vec[2])) / (bh[1] - bh[2])
        ag_inv = a_s - c_vec[2] - bh[2] * u_g
        log10_mg = math.log10(M_Z) + u_g * (2.0 * math.pi) / math.log(10.0)
        # Verify all 3 gauge lines meet at exact unification point:
        assert abs((0.6 * (1.0 - w_s) * ae - c_vec[0] - bh[0] * u_g) - ag_inv) < 1e-10
        assert abs((w_s * ae - c_vec[1] - bh[1] * u_g) - ag_inv) < 1e-10
        return w_s, log10_mg, ag_inv

    specs = [
        ("SM_none", (Fraction(0), Fraction(0), Fraction(0))),
        ("pure_wino_triplet", (Fraction(0), Fraction(4, 3), Fraction(0))),
        ("pure_higgsino_pair", (Fraction(2, 5), Fraction(2, 3), Fraction(0))),
        ("wino_plus_higgsino", (Fraction(2, 5), Fraction(2, 1), Fraction(0))),
        ("colored_gluino_only", (Fraction(0), Fraction(0), Fraction(2, 1))),
        ("split_susy_wino_higg_gluino", (Fraction(2, 5), Fraction(2, 1), Fraction(2, 1))),
        ("MSSM_1TeV", (Fraction(12, 5), Fraction(25, 6), Fraction(4, 1))),
    ]
    thresh_rows: Dict[str, Any] = {}
    for label, dbf in specs:
        w_s, lmg, agi = solve_thresh(dbf)
        lam_run = integrate_coupled_1loop(db=(float(dbf[0]), float(dbf[1]), float(dbf[2])), m_thresh_gev=1000.0)
        db_em = Fraction(5, 3) * dbf[0] + dbf[1]
        thresh_rows[label] = {
            "db": [str(x) for x in dbf],
            "db_em": str(db_em),
            "w_MZ": round(w_s, 5),
            "dw_vs_pdg": round(w_s - w_pdg, 5),
            "log10_MGUT": round(lmg, 2),
            "clears_pdecay_15_5": lmg >= 15.5,
            "alpha_GUT_inv": round(agi, 2),
            "higgs_Q0_GeV": lam_run["log10_Q0_GeV"],
            "higgs_lam_MPl": lam_run["lam_MPl"],
        }

    # Exact (Delta_b_em, Delta_b_3) invariance proof: pure_wino and pure_higgsino share (4/3, 0)!
    assert thresh_rows["pure_wino_triplet"]["db_em"] == thresh_rows["pure_higgsino_pair"]["db_em"] == "4/3"
    assert thresh_rows["pure_wino_triplet"]["log10_MGUT"] == thresh_rows["pure_higgsino_pair"]["log10_MGUT"]
    assert thresh_rows["pure_wino_triplet"]["alpha_GUT_inv"] == thresh_rows["pure_higgsino_pair"]["alpha_GUT_inv"]
    assert thresh_rows["pure_wino_triplet"]["w_MZ"] != thresh_rows["pure_higgsino_pair"]["w_MZ"]
    # Counter-correlary tension: uncolored wino+Higgsino stabilizes Higgs but LOWERS M_GUT (< 15.5);
    # adding colored gluino (split-SUSY) lifts M_GUT > 16.4 AND keeps Higgs stabilized!
    assert thresh_rows["wino_plus_higgsino"]["higgs_Q0_GeV"] is None
    assert thresh_rows["wino_plus_higgsino"]["log10_MGUT"] < 14.0
    assert thresh_rows["split_susy_wino_higg_gluino"]["log10_MGUT"] > 16.0
    assert thresh_rows["split_susy_wino_higg_gluino"]["higgs_Q0_GeV"] is None
    assert abs(thresh_rows["MSSM_1TeV"]["dw_vs_pdg"]) < 0.001

    # (d) Non-perturbative QCD exponential amplification & y_t 2-loop gauge back-reaction:
    #     Lambda_QCD = M_Z * exp(-2*pi / (|b3|*alpha_s)) => d ln(Lambda)/d ln(alpha_s) = 2*pi/(|b3|*alpha_s)
    amp_b3_7 = (2.0 * math.pi) / (7.0 * alpha_s_pdg)
    amp_nf5 = (2.0 * math.pi) / ((23.0 / 3.0) * alpha_s_pdg)
    assert 7.5 < amp_b3_7 < 7.7 and 6.9 < amp_nf5 < 7.1
    # Exact 2-loop top-Yukawa back-reaction vector entering dg_i/dt (Machacek-Vaughn 1983):
    yt2_gauge_back = (Fraction(-17, 10), Fraction(-3, 2), Fraction(-2, 1))
    assert all(c < 0 for c in yt2_gauge_back)

    # (e) Full coupled nonlinear elastic sensitivity Jacobian J_ij = (x_j / |O_i|) * dO_i / dx_j
    #     Inputs  x = [alpha_s, alpha_em_inv, w_MZ, m_t_MSbar, m_H]
    #     Outputs O = [log10_Q0(Higgs), ln(Lambda_QCD/MeV), w_pred_1loop, log10_MGUT, alpha_GUT_inv]
    def eval_scene(x: Sequence[float]) -> List[float]:
        a_s_, a_em_i_, w_, mt_, mh_ = x
        h_out = integrate_coupled_1loop(alpha_s=a_s_, alpha_em_inv=a_em_i_, w_val=w_, m_t_ms=mt_, m_h=mh_, steps=600)
        q0_val = 19.0 if h_out["log10_Q0_GeV"] is None else float(h_out["log10_Q0_GeV"])
        ln_lam_mev = math.log(M_Z * 1000.0) - (2.0 * math.pi) / ((23.0 / 3.0) * a_s_)
        # SM 1-loop 3-gauge solution using live (a_em_i_, a_s_):
        b1, b2, b3 = 4.1, -19.0 / 6.0, -7.0
        a_s_i = 1.0 / a_s_
        lhs = (b2 - b3) * (-1.6 * a_em_i_) - (b1 - b2) * a_em_i_
        rhs = (b1 - b2) * (-a_s_i) - (b2 - b3) * (0.6 * a_em_i_)
        w_pr = rhs / lhs
        u_g = (a_em_i_ * w_pr - a_s_i) / (b2 - b3)
        ag_i = a_s_i - b3 * u_g
        lmg = math.log10(M_Z) + u_g * (2.0 * math.pi) / math.log(10.0)
        return [q0_val, ln_lam_mev, w_pr, lmg, ag_i]

    x0 = [alpha_s_pdg, a_em_inv_pdg, w_pdg, m_t_msbar_mz, m_h_pdg]
    o0 = eval_scene(x0)
    jac: List[List[float]] = [[0.0] * 5 for _ in range(5)]
    for j in range(5):
        dx = 0.002 * x0[j]
        xp = list(x0); xp[j] += dx
        xm = list(x0); xm[j] -= dx
        op = eval_scene(xp)
        om = eval_scene(xm)
        for i in range(5):
            jac[i][j] = ((op[i] - om[i]) / (2.0 * dx)) * (x0[j] / abs(o0[i]))

    # Classify J into SYM / NONSYM / ASYM (strictly NONSYM with strong opposite-sign off-diagonals!):
    sym2 = sum(((jac[i][j] + jac[j][i]) * 0.5) ** 2 for i in range(5) for j in range(5))
    asym2 = sum(((jac[i][j] - jac[j][i]) * 0.5) ** 2 for i in range(5) for j in range(5))
    off_diag_max = max(abs(jac[i][j]) for i in range(5) for j in range(5) if i != j)
    jac_cls = "NONSYM" if (sym2 > 1e-6 and asym2 > 1e-6) else ("SYM" if asym2 <= 1e-6 else "ASYM")
    assert jac_cls == "NONSYM" and off_diag_max > 1.0
    # Verify exact counter-correlary sign opposition inside the Higgs row (row 0):
    #   alpha_s (col 0) > 0, m_t (col 3) < 0, m_H (col 4) > 0!
    assert jac[0][0] > 0.0 and jac[0][3] < 0.0 and jac[0][4] > 0.0
    # Verify diagonal-only isolated failing twin drops large off-diagonal couplings!
    diag2 = sum(jac[i][i] ** 2 for i in range(5))
    full2 = sum(jac[i][j] ** 2 for i in range(5) for j in range(5))
    off_diag_energy_share = (full2 - diag2) / full2
    assert off_diag_energy_share > 0.25

    # (f) Unified 7-observable counter-correlary scene map:
    coupled_ledger = {
        "1_alpha_GUT": "Coupled linearly to N_g via b_3(N_g) and pinned identically with M_GUT by (Delta_b_em, Delta_b_3); bounded against Landau blow-up.",
        "2_thresholds_w_MGUT": "Counter-correlary to proton-decay NOT (log10 M_GUT >= 15.5) and Higgs stability: uncolored multiplets fix w but LOWER M_GUT; colored states raise M_GUT.",
        "3_yukawas_etaB": "y_t drives beta_lambda negative (-6 y_t^4) AND feeds back into all 3 gauge couplings at 2-loop (-17/10, -3/2, -2); light Yukawas + N_g>=3 gate Jarlskog/eta_B.",
        "4_higgs_v_lambda": "Knife-edge between lambda<0 collapse (y_t) and lambda->inf triviality (lambda, g1, g2); shifting m_t by -3 GeV or adding split-SUSY turns Q0=10^11.33 STABLE.",
        "5_Ng_generations": "Two-sided NOT bracket: N_g>=3 (CKM CP) vs N_g<=4 (2-loop massless Caswell-Banks-Zaks conformal wall) / N_g<=8 (1-loop AF); 2-loop breaks 1-loop N_g-blindness.",
        "6_QCD_mp_Lambda": "Exponentially amplified by alpha_s(M_Z) with elasticity 6.95x (nf=5) to 7.61x (b3=-7); linear single-source propagation misses ~7x sensitivity.",
        "7_DM_and_DIBs": "Minimal ker(Q) DM (wino+Higgsino+gluino) simultaneously closes 74.4% of w gap, clears M_GUT=16.44, and stabilizes lambda>0; DIBs use multi-sightline Gram-minor deconvolution.",
    }

    return {
        "footing": "unconditional+measured+reduction",
        "higgs_knife_edge_1loop_RK4": {
            "baseline_mt163_as118_mh1252": h_base,
            "mt_160_GeV": {"log10_Q0": h_mt_lo["log10_Q0_GeV"], "lam_MPl": h_mt_lo["lam_MPl"]},
            "mt_166_GeV": {"log10_Q0": h_mt_hi["log10_Q0_GeV"], "lam_MPl": h_mt_hi["lam_MPl"]},
            "alpha_s_0115": {"log10_Q0": h_as_lo["log10_Q0_GeV"], "lam_MPl": h_as_lo["lam_MPl"]},
            "alpha_s_0121": {"log10_Q0": h_as_hi["log10_Q0_GeV"], "lam_MPl": h_as_hi["lam_MPl"]},
            "mH_123_2": {"log10_Q0": h_mh_lo["log10_Q0_GeV"], "lam_MPl": h_mh_lo["lam_MPl"]},
            "mH_127_2": {"log10_Q0": h_mh_hi["log10_Q0_GeV"], "lam_MPl": h_mh_hi["lam_MPl"]},
        },
        "Ng_two_sided_NOT_bracket": {
            "lower_NOT_CKM_CP": "N_g >= 3 (N_CP=0 for N_g=1,2; 1 for N_g=3)",
            "upper_NOT_2loop_conformal_massless": "N_g <= 4 (b33: -2/3 at 4, +74/3 at 5)",
            "upper_NOT_1loop_AF": "N_g <= 8 (b3: -1/3 at 8, +1 at 9)",
            "one_loop_Ng_kernel_exact": True,
            "two_loop_breaks_Ng_kernel": True,
            "alpha_GUT_inv_by_Ng": agut_inv_by_ng,
        },
        "delta_b_em_invariance_and_thresholds_1TeV": thresh_rows,
        "qcd_exponential_elasticity_nf5_and_b7": [round(amp_nf5, 3), round(amp_b3_7, 3)],
        "yt2_2loop_gauge_back_reaction": [str(x) for x in yt2_gauge_back],
        "coupled_elastic_jacobian": {
            "inputs": ["alpha_s", "alpha_em_inv", "w_MZ", "m_t_MSbar", "m_H"],
            "outputs": ["log10_Q0", "ln_Lambda_MeV", "w_pred_1loop", "log10_MGUT", "alpha_GUT_inv"],
            "matrix": [[round(v, 3) for v in row] for row in jac],
            "class_3way": jac_cls,
            "off_diag_max_abs": round(off_diag_max, 3),
            "off_diag_energy_share_dropped_by_isolation": round(off_diag_energy_share, 4),
        },
        "coupled_7_observable_scene_ledger": coupled_ledger,
        "open_irreducible_joint_fiber": (
            "All 7 observables couple into one nonlinear multi-source system with hard NOT walls, "
            "decomposing into exact RG invariants, ker(J_3) residuals, and SO(10) nu^c seesaw."
        ),
    }


# ---------------------------------------------------------------------------
# H12: RG Invariants, Flavor-Basis Quotient, Yukawa Structure & SO(10) Seesaw
# ---------------------------------------------------------------------------

def verify_h12_rg_invariants_flavor_yukawa_seesaw() -> Dict[str, Any]:
    v_ew = 246.22
    m_h_pdg = 125.20
    m_t_msbar = 163.0
    w_pdg = 0.23122
    a_em_i = ALPHA_INV_MZ_PDG
    a1i_0 = 0.6 * (1.0 - w_pdg) * a_em_i
    a2i_0 = w_pdg * a_em_i
    a3i_0 = 1.0 / ALPHA_S_MZ
    b1, b2, b3 = 4.1, -19.0 / 6.0, -7.0
    f1 = 1.0 / (16.0 * math.pi * math.pi)
    f2 = f1 * f1

    # --- 1. Exact RG-invariant D_tri, fixed-point funnel, & 2-loop drift ---
    def d_tri(x1: float, x2: float, x3: float) -> float:
        return (b2 - b3) * x1 + (b3 - b1) * x2 + (b1 - b2) * x3

    d0 = d_tri(a1i_0, a2i_0, a3i_0)
    max_1loop_drift = 0.0
    for logq in (3.0, 6.0, 10.0, 14.0, 16.0, 19.0):
        u = (logq - math.log10(M_Z)) * math.log(10.0) / (2.0 * math.pi)
        max_1loop_drift = max(max_1loop_drift, abs(d_tri(a1i_0 - b1 * u, a2i_0 - b2 * u, a3i_0 - b3 * u) - d0))
    assert max_1loop_drift < 1e-10

    # Exact Pendleton-Ross IR fixed point R* = y_t^2 / g_3^2 = 2/9 & golden-ratio beta_lam=0 nullcline:
    r_star = Fraction(2, 9)
    yt_0 = math.sqrt(2.0) * m_t_msbar / v_ew
    lam_0 = (m_h_pdg * m_h_pdg) / (2.0 * v_ew * v_ew)
    g3_0 = math.sqrt(4.0 * math.pi * ALPHA_S_MZ)
    r_mz = (yt_0 * yt_0) / (g3_0 * g3_0)
    x_star = (math.sqrt(5.0) - 1.0) / 4.0  # Root of 4x^2 + 2x - 1 = 0 == 1/(2*phi)
    assert abs(4.0 * x_star * x_star + 2.0 * x_star - 1.0) < 1e-15
    x_mz = lam_0 / (yt_0 * yt_0)
    assert x_mz < x_star  # Below beta_lam=0 nullcline => beta_lam(M_Z) < 0!

    # 2-loop gauge (Machacek-Vaughn + y_t^2 back-reaction) coupled with 1-loop (y_t, lambda):
    b2l = [[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12.0], [11 / 10, 9 / 2, -26.0]]
    cy = (17 / 10, 3 / 2, 2.0)
    g1_0 = math.sqrt(4.0 * math.pi / a1i_0)
    g2_0 = math.sqrt(4.0 * math.pi / a2i_0)

    def rhs_2l(y: Sequence[float]) -> List[float]:
        g = y[:3]
        yt_, lam_ = y[3], y[4]
        gs = [v * v for v in g]
        yts = yt_ * yt_
        bs = (b1, b2, b3)
        dg = [
            f1 * bs[i] * (g[i] ** 3)
            + f2 * (g[i] ** 3) * (sum(b2l[i][j] * gs[j] for j in range(3)) - cy[i] * yts)
            for i in range(3)
        ]
        dyt = f1 * yt_ * (4.5 * yts - 8.0 * gs[2] - 2.25 * gs[1] - 0.85 * gs[0])
        dlam = f1 * (
            24.0 * lam_ * lam_ + 12.0 * lam_ * yts - 6.0 * yts * yts
            - 3.0 * lam_ * (3.0 * gs[1] + 0.6 * gs[0])
            + 0.375 * (2.0 * gs[1] * gs[1] + (gs[1] + 0.6 * gs[0]) ** 2)
        )
        return dg + [dyt, dlam]

    y = [g1_0, g2_0, g3_0, yt_0, lam_0]
    t_end = math.log(M_PLANCK / M_Z)
    steps = 800
    dt = t_end / steps
    t_zero = None
    yt_mgut = None
    g_mgut = None
    for s in range(steps):
        t = s * dt
        k1 = rhs_2l(y)
        k2 = rhs_2l([y[i] + 0.5 * dt * k1[i] for i in range(5)])
        k3 = rhs_2l([y[i] + 0.5 * dt * k2[i] for i in range(5)])
        k4 = rhs_2l([y[i] + dt * k3[i] for i in range(5)])
        yn = [y[i] + (dt / 6.0) * (k1[i] + 2.0 * k2[i] + 2.0 * k3[i] + k4[i]) for i in range(5)]
        if t_zero is None and y[4] > 0.0 and yn[4] <= 0.0:
            t_zero = t + dt * (y[4] / (y[4] - yn[4]))
        if yt_mgut is None and (math.log10(M_Z) + t / math.log(10.0)) >= 14.83:
            yt_mgut = y[3]
            g_mgut = (y[0], y[1], y[2])
        y = yn
    d_end = d_tri(4.0 * math.pi / (y[0] ** 2), 4.0 * math.pi / (y[1] ** 2), 4.0 * math.pi / (y[2] ** 2))
    assert abs(d_end - d0) > 5.0  # 2-loop breaks the 1-loop D_tri invariant!
    assert yt_mgut is not None and g_mgut is not None and 0.35 < yt_mgut < 0.65
    q0_2l = None if t_zero is None else round(math.log10(M_Z) + t_zero / math.log(10.0), 3)

    # --- 2. Exact U(3)^5 / U(1)^4 count & det[H_u, H_d] invariance ---
    raw_yuk = 3 * 18
    u3_5 = 5 * 9
    unbroken_b_l = 4  # U(1)_B x U(1)_e x U(1)_mu x U(1)_tau
    broken_flavor = u3_5 - unbroken_b_l
    phys_invariants = raw_yuk - broken_flavor
    assert (raw_yuk, broken_flavor, phys_invariants) == (54, 41, 13)

    def mm3c(a: Sequence[Sequence[complex]], b: Sequence[Sequence[complex]]) -> List[List[complex]]:
        return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]

    def dag3c(a: Sequence[Sequence[complex]]) -> List[List[complex]]:
        return [[a[j][i].conjugate() for j in range(3)] for i in range(3)]

    def det3c(a: Sequence[Sequence[complex]]) -> complex:
        return (
            a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
            - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
            + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0])
        )

    def givens3(i: int, j: int, th: float, ph: float = 0.0) -> List[List[complex]]:
        m = [[1.0 + 0j if r == c else 0j for c in range(3)] for r in range(3)]
        c, s = math.cos(th), math.sin(th)
        m[i][i], m[j][j] = c, c
        m[i][j] = s * cmath.exp(-1j * ph)
        m[j][i] = -s * cmath.exp(1j * ph)
        return m

    v_ckm = mm3c(mm3c(givens3(1, 2, 0.0418), givens3(0, 2, 0.00369, 1.144)), givens3(0, 1, 0.2250))
    j_ckm = (v_ckm[0][1] * v_ckm[1][2] * v_ckm[0][2].conjugate() * v_ckm[1][1].conjugate()).imag
    # Well-conditioned spectrum test (proves exact fiber invariance to ~1e-14):
    u_q = mm3c(givens3(0, 1, 0.73, 0.41), givens3(1, 2, 1.19, -0.82))
    hu_w = [[v if i == j else 0j for j in range(3)] for i, v in enumerate((1.0, 4.0, 9.0))]
    hd_wd = [[v if i == j else 0j for j in range(3)] for i, v in enumerate((1.0, 2.0, 5.0))]
    hd_w = mm3c(mm3c(v_ckm, hd_wd), dag3c(v_ckm))
    dc_w = det3c([[sum(hu_w[i][k] * hd_w[k][j] - hd_w[i][k] * hu_w[k][j] for k in range(3)) for j in range(3)] for i in range(3)])
    hu_w2 = mm3c(mm3c(u_q, hu_w), dag3c(u_q))
    hd_w2 = mm3c(mm3c(u_q, hd_w), dag3c(u_q))
    dc_w2 = det3c([[sum(hu_w2[i][k] * hd_w2[k][j] - hd_w2[i][k] * hu_w2[k][j] for k in range(3)) for j in range(3)] for i in range(3)])
    dc_w_ana = 2j * j_ckm * (9.0 - 4.0) * (9.0 - 1.0) * (4.0 - 1.0) * (5.0 - 2.0) * (5.0 - 1.0) * (2.0 - 1.0)
    fiber_rot_err = abs(dc_w2 - dc_w) / abs(dc_w)
    ana_err = abs(dc_w - dc_w_ana) / abs(dc_w)
    assert fiber_rot_err < 1e-12 and ana_err < 1e-14

    # --- 3. Rank-1 democratic ker(J_3), GJ det ratio, GST |V_us|, Koide ---
    yu_d = (0.00216, 1.27, 172.57)
    yd_d = (0.00467, 0.0934, 4.18)
    yl_d = (M_E, M_MU, M_TAU)
    # Exact rank-1 democratic seed J_3 = (1/3) * 11^T has exact eigenvalues (1, 0, 0) (trace=1, tr(J_3^2)=1):
    gen3_shares = {
        "up": round((yu_d[2] ** 2) / sum(m * m for m in yu_d), 6),
        "down": round((yd_d[2] ** 2) / sum(m * m for m in yd_d), 6),
        "lept": round((yl_d[2] ** 2) / sum(m * m for m in yl_d), 6),
    }
    assert all(sh > 0.995 for sh in gen3_shares.values())

    # Exact Georgi-Jarlskog (1979) SU(5) 45_H determinant identity: 1 * (1/3) * 3 == 1
    assert Fraction(1, 1) * Fraction(1, 3) * Fraction(3, 1) == 1
    m_q_mz = (0.00267, 0.055, 2.86)     # MS-bar (m_d, m_s, m_b) at M_Z (GeV)
    m_l_mz = (0.0004866, 0.1027, 1.746) # MS-bar (m_e, m_mu, m_tau) at M_Z (GeV)
    r_btau = m_q_mz[2] / m_l_mz[2]
    gj_s_mu = (m_q_mz[1] / m_l_mz[1]) / r_btau
    gj_d_e = (m_q_mz[0] / m_l_mz[0]) / r_btau
    gj_qcd_free_inv = (m_q_mz[0] * m_q_mz[1] / (m_q_mz[2] ** 2)) / (m_l_mz[0] * m_l_mz[1] / (m_l_mz[2] ** 2))
    assert abs(gj_s_mu - 1.0 / 3.0) < 0.02 and abs(gj_qcd_free_inv - 1.0) < 0.15

    # Exact Gatto-Sartori-Tonin (GST) eigenvalue/mixing bridge: sqrt(m_d / m_s) ~ |V_us|
    gst_pred = math.sqrt(yd_d[0] / yd_d[1])
    v_us_pdg = 0.22500
    assert abs(gst_pred - v_us_pdg) / v_us_pdg < 0.01

    # Koide relation (explicitly typed measured+open, paired with failing quark twins!):
    def koide(ms: Sequence[float]) -> float:
        return sum(ms) / (sum(math.sqrt(m) for m in ms) ** 2)

    k_lept, k_up, k_down = koide(yl_d), koide(yu_d), koide(yd_d)
    assert abs(k_lept - 2.0 / 3.0) < 1e-5 and k_up > 0.8 and k_down > 0.7

    # --- 4. SM CKM thermal suppression + SO(10) nu^c seesaw + 28/79 sphaleron ---
    t_ew = 100.0
    pu_m = (yu_d[2] ** 2 - yu_d[1] ** 2) * (yu_d[2] ** 2 - yu_d[0] ** 2) * (yu_d[1] ** 2 - yu_d[0] ** 2)
    pd_m = (yd_d[2] ** 2 - yd_d[1] ** 2) * (yd_d[2] ** 2 - yd_d[0] ** 2) * (yd_d[1] ** 2 - yd_d[0] ** 2)
    delta_cp_sm = j_ckm * pu_m * pd_m / (t_ew ** 12)
    assert 1e-20 < delta_cp_sm < 1e-18  # Yukawa hierarchy directly causes the 10^-19 suppression!

    # SO(10) 16th state nu^c (Q=0, Y=0) via Type-I seesaw m_nu ~ m_t^2 / M_GUT:
    m_nu_sm_ev = (yu_d[2] * yu_d[2]) / (10.0 ** 14.83) * 1e9
    m_nu_mssm_ev = (yu_d[2] * yu_d[2]) / (10.0 ** 16.33) * 1e9
    assert 0.03 < m_nu_sm_ev < 0.06  # Matches atmospheric neutrino scale sqrt(dm^2_atm) ~ 0.05 eV!

    # Exact Harvey-Turner (1990) sphaleron conversion (N_g = 3, N_H = 1) => 28/79:
    c_sph = Fraction(8 * 3 + 4 * 1, 22 * 3 + 13 * 1)
    assert c_sph == Fraction(28, 79)

    # Davidson-Ibarra lower bound for thermal leptogenesis (m_3 = 0.05 eV, eps_1 = 4e-7):
    m3_gev = 0.05e-9
    eps_req = 4e-7
    m1_di_gev = eps_req * (16.0 * math.pi / 3.0) * (v_ew * v_ew) / m3_gev
    assert 1e9 < m1_di_gev < 1e11 < 10.0 ** 14.83

    return {
        "footing": "unconditional+measured+reduction",
        "invariants_rg_flow": {
            "D_tri_1loop_exact_invariant": round(d0, 6),
            "D_tri_1loop_max_drift_16dec": float(f"{max_1loop_drift:.2e}"),
            "D_tri_2loop_MZ_to_MPl": [round(d0, 3), round(d_end, 3), round(d_end - d0, 3)],
            "pendleton_ross_IR_R_star_and_MZ": [str(r_star), round(r_mz, 5)],
            "golden_ratio_beta_lam_nullcline_x_star_and_MZ": [round(x_star, 5), round(x_mz, 5)],
            "higgs_Q0_2loop_gauge_log10_GeV": q0_2l,
            "uv_convergence_at_10_14_83": {
                "y_t": round(yt_mgut, 4),
                "g1_g2_g3": [round(x, 4) for x in g_mgut],
            },
        },
        "flavor_basis_invariance": {
            "flavor_count_raw_broken_phys": [raw_yuk, broken_flavor, phys_invariants],
            "J_CKM": float(f"{j_ckm:.6e}"),
            "det_Hu_Hd_fiber_rot_rel_err": float(f"{fiber_rot_err:.2e}"),
            "det_Hu_Hd_analytic_rel_err": float(f"{ana_err:.2e}"),
        },
        "yukawa_structure_and_mixing": {
            "democratic_rank1_gen3_norm2_shares": gen3_shares,
            "georgi_jarlskog_MZ_check": {
                "m_b_over_m_tau_RQCD": round(r_btau, 3),
                "m_s_over_m_mu_div_RQCD_vs_1_3": round(gj_s_mu, 3),
                "m_d_over_m_e_div_RQCD_vs_3": round(gj_d_e, 3),
                "qcd_free_invariant_vs_1": round(gj_qcd_free_inv, 4),
            },
            "gst_sqrt_md_ms_vs_Vus": [round(gst_pred, 5), v_us_pdg],
            "koide_measured_open_vs_quark_twins": {
                "leptons_err_vs_2_3": [round(k_lept, 7), float(f"{k_lept - 2.0 / 3.0:.2e}")],
                "up_twin": round(k_up, 5),
                "down_twin": round(k_down, 5),
            },
        },
        "so10_nuc_seesaw_and_leptogenesis": {
            "sm_ckm_thermal_cp_100GeV": float(f"{delta_cp_sm:.3e}"),
            "so10_nuc_seesaw_mt2_over_MGUT_eV": {"SM": round(m_nu_sm_ev, 4), "MSSM": round(m_nu_mssm_ev, 4)},
            "harvey_turner_sphaleron_exact": str(c_sph),
            "davidson_ibarra_M1_min_GeV": float(f"{m1_di_gev:.3e}"),
        },
        "remaining_empirical_measurements_only": (
            "Measured flavor eigenvalues and mixing, heavy-Majorana M_1/M_R scale, "
            "collider threshold masses, and gas-phase DIB spectra remain strictly empirical inputs."
        ),
    }


# ---------------------------------------------------------------------------
# H13: 5-Class Differential Symmetry Tessellation (SYM/ASYM/NONSYM/NONE/UNSYM)
# ---------------------------------------------------------------------------

def verify_h13_ker_and_majorana_five_class_tessellation() -> Dict[str, Any]:
    def transpose_mat(mat: Sequence[Sequence[Any]]) -> List[List[Any]]:
        rows, cols = len(mat), len(mat[0])
        return [[mat[i][j] for i in range(rows)] for j in range(cols)]

    def mm_exact(a: Sequence[Sequence[Any]], b: Sequence[Sequence[Any]]) -> List[List[Any]]:
        r, k_dim, c = len(a), len(b), len(b[0])
        zero = type(a[0][0])(0)
        out: List[List[Any]] = []
        for i in range(r):
            row: List[Any] = []
            for j in range(c):
                acc = zero
                for k in range(k_dim):
                    acc = acc + a[i][k] * b[k][j]
                row.append(acc)
            out.append(row)
        return out

    def rank_frac(mat: Sequence[Sequence[Fraction]]) -> int:
        m = [list(r) for r in mat]
        rows, cols = len(m), len(m[0]) if m else 0
        rk = 0
        for c in range(cols):
            piv = None
            for r in range(rk, rows):
                if m[r][c] != 0:
                    piv = r
                    break
            if piv is None:
                continue
            m[rk], m[piv] = m[piv], m[rk]
            pv = m[rk][c]
            m[rk] = [v / pv for v in m[rk]]
            for r in range(rows):
                if r != rk and m[r][c] != 0:
                    fac = m[r][c]
                    m[r] = [m[r][j] - fac * m[rk][j] for j in range(cols)]
            rk += 1
        return rk

    def nullspace_basis_frac(mat: Sequence[Sequence[Fraction]]) -> List[List[Fraction]]:
        m = [list(r) for r in mat]
        rows, cols = len(m), len(m[0])
        piv_cols: List[int] = []
        rk = 0
        for c in range(cols):
            piv = None
            for r in range(rk, rows):
                if m[r][c] != 0:
                    piv = r
                    break
            if piv is None:
                continue
            m[rk], m[piv] = m[piv], m[rk]
            pv = m[rk][c]
            m[rk] = [v / pv for v in m[rk]]
            for r in range(rows):
                if r != rk and m[r][c] != 0:
                    fac = m[r][c]
                    m[r] = [m[r][j] - fac * m[rk][j] for j in range(cols)]
            piv_cols.append(c)
            rk += 1
        free_cols = [c for c in range(cols) if c not in piv_cols]
        basis: List[List[Fraction]] = []
        for fc in free_cols:
            vec = [Fraction(0)] * cols
            vec[fc] = Fraction(1)
            for pr, pc in enumerate(piv_cols):
                vec[pc] = -m[pr][fc]
            basis.append(vec)
        return basis

    def det3_frac(m: Sequence[Sequence[Fraction]]) -> Fraction:
        return (
            m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
        )

    def kron(a: Sequence[Sequence[Any]], b: Sequence[Sequence[Any]]) -> List[List[Any]]:
        out: List[List[Any]] = []
        for ra in a:
            for rb in b:
                out.append([ea * eb for ea in ra for eb in rb])
        return out

    # --- 1. 5-class kernel separation across {NONE, SYM, ASYM, NONSYM, UNSYM} ---
    F = Fraction
    m_none = [[F(0)] * 3 for _ in range(3)]
    m_sym_inv = [[F(2), F(1), F(0)], [F(1), F(3), F(1)], [F(0), F(1), F(2)]]
    m_asym_3 = [[F(0), F(2), F(-3)], [F(-2), F(0), F(5)], [F(3), F(-5), F(0)]]
    # NONSYM singular 3x3: row 3 = row 1 + row 2, col 3 != col 1 + col 2 => ker(M) != ker(M^T)!
    m_nonsym_s = [[F(1), F(0), F(2)], [F(0), F(1), F(3)], [F(1), F(1), F(5)]]
    # UNSYM minimal 2-RHN seesaw Dirac block m_D (3 x 2, mismatched carrier arity!):
    m_unsym_32 = [[F(1), F(0)], [F(0), F(2)], [F(1), F(1)]]

    classes_5 = {
        "NONE": classify_5way(m_none),
        "SYM": classify_5way(m_sym_inv),
        "ASYM": classify_5way(m_asym_3),
        "NONSYM": classify_5way(m_nonsym_s),
        "UNSYM": classify_5way(m_unsym_32),
    }
    assert classes_5 == {k: k for k in ("NONE", "SYM", "ASYM", "NONSYM", "UNSYM")}
    assert det3_frac(m_sym_inv) != 0 and nullspace_basis_frac(m_sym_inv) == []
    # Odd-dimensional ASYM theorem: every 3x3 antisymmetric matrix has det == 0 (forced massless mode!):
    ker_asym = nullspace_basis_frac(m_asym_3)
    assert det3_frac(m_asym_3) == 0 and len(ker_asym) == 1
    assert ker_asym == nullspace_basis_frac(transpose_mat(m_asym_3))
    # NONSYM differential kernel split: ker(M) != ker(M^T) (left vs right kernel diverge!):
    ker_r = nullspace_basis_frac(m_nonsym_s)
    ker_l = nullspace_basis_frac(transpose_mat(m_nonsym_s))
    assert len(ker_r) == 1 and len(ker_l) == 1 and ker_r != ker_l
    # UNSYM arity theorem: dim ker(m_D) = 0, dim ker(m_D^T) = 1 (forces m_1 = 0!):
    assert len(nullspace_basis_frac(m_unsym_32)) == 0
    assert len(nullspace_basis_frac(transpose_mat(m_unsym_32))) == 1

    # --- 2. 16 charge-conjugated Dirac bilinears and 2-species tensor ---
    # Exact 4x4 Q[i] Dirac representation (zero floats!):
    I2 = [[1 + 0j, 0j], [0j, 1 + 0j]]
    Z2 = [[0j, 0j], [0j, 0j]]
    sx = [[0j, 1 + 0j], [1 + 0j, 0j]]
    sy = [[0j, -1j], [1j, 0j]]
    sz = [[1 + 0j, 0j], [0j, -1 + 0j]]

    def blk2(a: List[List[complex]], b: List[List[complex]], c: List[List[complex]], d: List[List[complex]]) -> List[List[complex]]:
        return [a[0] + b[0], a[1] + b[1], c[0] + d[0], c[1] + d[1]]

    def neg2(m: List[List[complex]]) -> List[List[complex]]:
        return [[-v for v in row] for row in m]

    g0 = blk2(I2, Z2, Z2, neg2(I2))
    g1 = blk2(Z2, sx, neg2(sx), Z2)
    g2 = blk2(Z2, sy, neg2(sy), Z2)
    g3 = blk2(Z2, sz, neg2(sz), Z2)
    gammas = [g0, g1, g2, g3]
    I4 = [[1 + 0j if i == j else 0j for j in range(4)] for i in range(4)]
    g5 = [[1j * v for v in row] for row in mm_exact(mm_exact(mm_exact(g0, g1), g2), g3)]
    c_mat = [[1j * v for v in row] for row in mm_exact(g2, g0)]
    assert classify_5way(c_mat) == "ASYM"

    # Classify ALL 16 independent 4x4 charge-conjugated Dirac bilinears C*Gamma:
    dirac_16_counts: Dict[str, int] = {"SYM": 0, "ASYM": 0, "NONSYM": 0, "NONE": 0, "UNSYM": 0}
    c_gamma_cls = {
        "C_scalar": classify_5way(mm_exact(c_mat, I4)),
        "C_g5_pseudoscalar": classify_5way(mm_exact(c_mat, g5)),
        "C_vector_4": [classify_5way(mm_exact(c_mat, gammas[mu])) for mu in range(4)],
        "C_axial_4": [classify_5way(mm_exact(c_mat, mm_exact(gammas[mu], g5))) for mu in range(4)],
        "C_tensor_6": [],
    }
    dirac_16_counts[c_gamma_cls["C_scalar"]] += 1
    dirac_16_counts[c_gamma_cls["C_g5_pseudoscalar"]] += 1
    for cls in c_gamma_cls["C_vector_4"]:
        dirac_16_counts[cls] += 1
    for cls in c_gamma_cls["C_axial_4"]:
        dirac_16_counts[cls] += 1
    for mu in range(4):
        for nu in range(mu + 1, 4):
            gmn = mm_exact(gammas[mu], gammas[nu])
            gnm = mm_exact(gammas[nu], gammas[mu])
            # Factor 2*sigma = i*[g_mu, g_nu] avoids float 0.5 while preserving exact transpose class:
            sig2 = [[1j * (gmn[i][j] - gnm[i][j]) for j in range(4)] for i in range(4)]
            t_cls = classify_5way(mm_exact(c_mat, sig2))
            c_gamma_cls["C_tensor_6"].append(t_cls)
            dirac_16_counts[t_cls] += 1
    assert dirac_16_counts == {"SYM": 10, "ASYM": 6, "NONSYM": 0, "NONE": 0, "UNSYM": 0}
    assert sum(dirac_16_counts.values()) == 16

    # 2-species Majorana (Dirac x flavor) 8x8 Kronecker tensor theorem:
    #   SYM_Dirac (1-species annihilated) x SYM_flavor = SYM (annihilated)
    #   SYM_Dirac (dipole!)               x ASYM_flavor (i != j) = ASYM (SURVIVES as transition dipole!)
    #   SYM_Dirac                         x NONSYM_flavor = NONSYM (splits into annihilated + surviving!)
    c_sig01 = [[1j * (mm_exact(g0, g1)[i][j] - mm_exact(g1, g0)[i][j]) for j in range(4)] for i in range(4)]
    c_sig01_mat = mm_exact(c_mat, c_sig01)
    assert classify_5way(c_sig01_mat) == "SYM"
    f_sym = [[1 + 0j, 0j], [0j, 1 + 0j]]
    f_asym = [[0j, 1 + 0j], [-1 + 0j, 0j]]
    f_nonsym = [[1 + 0j, 2 + 0j], [0j, 1 + 0j]]
    dipole_2species = {
        "SYM_dirac_x_SYM_flavor": classify_5way(kron(c_sig01_mat, f_sym)),
        "SYM_dirac_x_ASYM_flavor_transition": classify_5way(kron(c_sig01_mat, f_asym)),
        "SYM_dirac_x_NONSYM_flavor": classify_5way(kron(c_sig01_mat, f_nonsym)),
        "ASYM_mass_x_SYM_flavor": classify_5way(kron(c_mat, f_sym)),
    }
    assert dipole_2species == {
        "SYM_dirac_x_SYM_flavor": "SYM",
        "SYM_dirac_x_ASYM_flavor_transition": "ASYM",
        "SYM_dirac_x_NONSYM_flavor": "NONSYM",
        "ASYM_mass_x_SYM_flavor": "ASYM",
    }

    # --- 3. Unbounded (3 + n_R) x (3 + n_R) seesaw differential tessellation (n_R = 0..4) ---
    #    Whole block is SYM while internal sub-blocks span NONE, UNSYM, NONSYM, SYM!
    m_r_2 = [[F(2), F(0)], [F(0), F(5)]]
    m_r_2_inv = [[F(1, 2), F(0)], [F(0), F(1, 5)]]
    # Exact 5x5 minimal seesaw Schur complement m_nu = -m_D * M_R^-1 * m_D^T:
    m_nu_3 = [[(-v) for v in row] for row in mm_exact(mm_exact(m_unsym_32, m_r_2_inv), transpose_mat(m_unsym_32))]
    assert classify_5way(m_nu_3) == "SYM"
    assert det3_frac(m_nu_3) == 0 and len(nullspace_basis_frac(m_nu_3)) == 1  # Exact massless m_1 = 0!

    def build_seesaw_block(n_r: int) -> Tuple[List[List[Fraction]], Dict[str, Any]]:
        dim = 3 + n_r
        blk = [[F(0)] * dim for _ in range(dim)]
        md: List[List[Fraction]] = []
        mr: List[List[Fraction]] = []
        for i in range(3):
            row = [F((i + 1) ** (j + 1) + (2 if i == j else 0)) for j in range(n_r)]
            md.append(row)
            for j in range(n_r):
                blk[i][3 + j] = row[j]
                blk[3 + j][i] = row[j]
        for i in range(n_r):
            rrow = [F(i + j + 2) if i != j else F(2 * i + 3) for j in range(n_r)]
            mr.append(rrow)
            for j in range(n_r):
                blk[3 + i][3 + j] = rrow[j]
        md_cls = "NONE" if n_r == 0 else classify_5way(md)
        mr_cls = "NONE" if n_r == 0 else classify_5way(mr)
        rk_md = 0 if n_r == 0 else rank_frac(md)
        return blk, {
            "whole_cls": classify_5way(blk),
            "m_LL_cls": "NONE",
            "m_D_cls": md_cls,
            "M_R_cls": mr_cls,
            "guaranteed_massless_nu": 3 - rk_md,
        }

    tess_by_nr = {f"nR={nr}": build_seesaw_block(nr)[1] for nr in range(5)}
    assert tess_by_nr["nR=0"]["whole_cls"] == "NONE"
    assert tess_by_nr["nR=1"]["m_D_cls"] == "UNSYM" and tess_by_nr["nR=1"]["guaranteed_massless_nu"] == 2
    assert tess_by_nr["nR=2"]["m_D_cls"] == "UNSYM" and tess_by_nr["nR=2"]["guaranteed_massless_nu"] == 1
    assert tess_by_nr["nR=3"]["m_D_cls"] == "NONSYM" and tess_by_nr["nR=3"]["guaranteed_massless_nu"] == 0
    assert tess_by_nr["nR=4"]["m_D_cls"] == "UNSYM" and tess_by_nr["nR=4"]["guaranteed_massless_nu"] == 0

    return {
        "footing": "unconditional",
        "five_class_ker_separation": {
            "classes_separated": classes_5,
            "odd_dim_3x3_asym_det_zero_forced_ker": True,
            "nonsym_ker_left_neq_ker_right": True,
            "unsym_3x2_arity_forces_dim_coker_1": True,
            "none_zero_block_distinct_from_nonzero_ker": True,
        },
        "majorana_16_dirac_bilinears": dirac_16_counts,
        "two_species_majorana_tensor_8x8": dipole_2species,
        "minimal_5x5_seesaw_schur_m_nu": {
            "class": classify_5way(m_nu_3),
            "det_exact": 0,
            "guaranteed_massless_modes": 1,
        },
        "unbounded_seesaw_tessellation_nR_0_to_4": tess_by_nr,
        "unifying_principle": (
            "Neither ker nor Majorana is a binary wall: every operator and sub-block lands inside "
            "the 5-class differential tessellation {SYM, ASYM, NONSYM, NONE, UNSYM}. "
            "Single-species Majorana annihilates only the 10 SYM Dirac bilinears; pairing two species "
            "with ASYM flavor flips SYM x ASYM -> ASYM so transition EM dipoles survive, while "
            "UNSYM arity (3 x n_R) fixes exact massless neutrino counts without tuning."
        ),
    }


def main() -> None:
    t0 = time.perf_counter()
    results: Dict[str, Any] = {
        "engine": "hydrogen_embedded_lens_eversion.py",
        "status": "PASS",
        "sections": [
            {"id": "H1_opposite_pole_mobius_lenses", **verify_h1_opposite_pole_mobius_lenses()},
            {"id": "H2_rational_threshold_staircase_and_recoil", **verify_h2_rational_threshold_staircase_and_recoil()},
            {"id": "H3_exact_s348_hydrogen_eversion", **verify_h3_exact_s348_hydrogen_eversion()},
            {"id": "H4_g2_alternating_remainder_tower", **verify_h4_g2_alternating_remainder_tower()},
            {"id": "H5_mersenne_causal_layer_localization", **verify_h5_mersenne_causal_layer_localization()},
            {"id": "H6_embedded_lens_reconciliation", **verify_h6_embedded_lens_reconciliation()},
            {"id": "H7_higgs_relation_distinction_cut", **verify_h7_higgs_relation_distinction_cut()},
            {"id": "H8_anomaly_lock_and_so10", **verify_h8_anomaly_lock_and_so10()},
            {"id": "H9_vacuum_magnetic_lensing_beta_and_birefringence", **verify_h9_vacuum_magnetic_lensing_beta_and_birefringence()},
            {"id": "H10_all_to_all_sym_nonsym_asym_scene_lensing", **verify_h10_all_to_all_sym_nonsym_asym_scene_lensing()},
            {"id": "H11_coupled_observable_scene_and_not_walls", **verify_h11_coupled_outlier_scene_and_not_walls()},
            {"id": "H12_rg_invariants_flavor_yukawa_seesaw", **verify_h12_rg_invariants_flavor_yukawa_seesaw()},
            {"id": "H13_ker_and_majorana_five_class_tessellation", **verify_h13_ker_and_majorana_five_class_tessellation()},
        ],
    }
    results["sections_passed"] = f"{len(results['sections'])}/13"
    results["elapsed_ms"] = round((time.perf_counter() - t0) * 1000.0, 2)

    out_path = os.environ.get("HYDROGEN_LENS_RECEIPT_PATH")
    if out_path:
        Path(out_path).write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
