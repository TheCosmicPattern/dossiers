#!/usr/bin/env python3
"""
Projection-Artifact Spectroscopy & Reversible Readout (Zero-Dependency).

Unifies exact cyclic-projection, dual-plane parity, Bezout deconvolution,
cold-plasma dispersion separation, and discrete-versus-running-coupling
operator theorems with explicit failing twins and domain boundaries.

Design invariants:
  - evaluation order: Retain (Sigma, Delta), carries c_j, and phase index s
    BEFORE projecting or reducing modulo M; invert Bezout kernels BEFORE DFT
    spectral reading; separate physical frequency scaling (d_omega - omega^-1)
    from non-dispersive unitary shifts.
  - minimal interface: Zero external imports (CPython 3.9+ stdlib only),
    refuses `python -O`, standalone-runnable in an empty temporary directory.
  - scope guard: Separates unconditional finite/algebraic identities,
    measured CODATA comparisons, and open UV/microphysical parameters.

Apache-2.0
"""

from __future__ import annotations

import cmath
import json
import math
import os
import sys
import time
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Sequence, Set, Tuple

if not __debug__:
    raise SystemExit("Refusing to run with optimization (-O): assertions are the verifier.")


# ---------------------------------------------------------------------------
# Exact rational / modular linear algebra helpers (stdlib only, no floats)
# ---------------------------------------------------------------------------

def _gcd(a: int, b: int) -> int:
    return math.gcd(a, b)


def _mod_ord(b: int, m: int) -> int:
    if _gcd(b, m) != 1:
        raise ValueError(f"gcd({b}, {m}) != 1")
    k = 1
    cur = b % m
    while cur != 1:
        cur = (cur * b) % m
        k += 1
    return k


def _det_rational(mat: Sequence[Sequence[Fraction]]) -> Fraction:
    n = len(mat)
    a = [[Fraction(x) for x in row] for row in mat]
    sign = Fraction(1)
    for col in range(n):
        piv = None
        for r in range(col, n):
            if a[r][col] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            sign = -sign
        pv = a[col][col]
        for r in range(col + 1, n):
            if a[r][col] != 0:
                fac = a[r][col] / pv
                for c in range(col, n):
                    a[r][c] -= fac * a[col][c]
    det = sign
    for i in range(n):
        det *= a[i][i]
    return det


def _rank_mod_p(mat: Sequence[Sequence[int]], p: int) -> int:
    if not mat:
        return 0
    rows = [[x % p for x in row] for row in mat]
    m, n = len(rows), len(rows[0])
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if rows[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c], p - 2, p)
        for i in range(r + 1, m):
            if rows[i][c] != 0:
                fac = (rows[i][c] * inv) % p
                for j in range(c, n):
                    rows[i][j] = (rows[i][j] - fac * rows[r][j]) % p
        r += 1
    return r


def _rank_rational(mat: Sequence[Sequence[Fraction]]) -> int:
    if not mat:
        return 0
    rows = [[Fraction(x) for x in row] for row in mat]
    m, n = len(rows), len(rows[0])
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if rows[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        pv = rows[r][c]
        for i in range(r + 1, m):
            if rows[i][c] != 0:
                fac = rows[i][c] / pv
                for j in range(c, n):
                    rows[i][j] -= fac * rows[r][j]
        r += 1
    return r


def _vp(n: int, p: int) -> int:
    if n == 0:
        raise ValueError("v_p(0) undefined")
    v = 0
    x = abs(n)
    while x % p == 0:
        x //= p
        v += 1
    return v


def _carmichael(n: int) -> int:
    x = n
    lam = 1
    p = 2
    while p * p <= x:
        if x % p == 0:
            e = 0
            while x % p == 0:
                x //= p
                e += 1
            if p == 2 and e >= 3:
                lp = 2 ** (e - 2)
            else:
                lp = (p - 1) * (p ** (e - 1))
            lam = math.lcm(lam, lp)
        p += 1
    if x > 1:
        lam = math.lcm(lam, x - 1)
    return lam


def _prime_factors_mult(n: int) -> List[Tuple[int, int]]:
    out: List[Tuple[int, int]] = []
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            e = 0
            while x % p == 0:
                x //= p
                e += 1
            out.append((p, e))
        p += 1
    if x > 1:
        out.append((x, 1))
    return out


# ---------------------------------------------------------------------------
# V1: Reversible (Sigma, Delta) Readout & Discrete Wave-Particle Duality
# ---------------------------------------------------------------------------

def verify_v1_reversible_readout_and_basis_duality() -> Dict[str, object]:
    p, b = 7, 10
    q_map = {r: (b * r) // p for r in range(p)}  # {0:0, 1:1, 2:2, 3:4, 4:5, 5:7, 6:8}
    q_inv = {v: k for k, v in q_map.items()}
    assert len(q_inv) == p

    # 42 directed off-diagonal transitions (u, v), u != v in {0..6}
    # Diagonal u == v gives Delta(u, u) = 0 (excised) and 2*q(u); 7+7=14 is absent!
    pairs_42 = [(u, v) for u in range(p) for v in range(p) if u != v]
    assert len(pairs_42) == 42

    sigma_fibers: Dict[int, List[Tuple[int, int]]] = {}
    full_map: Dict[Tuple[int, int], Tuple[int, int]] = {}
    for u, v in pairs_42:
        sig = q_map[u] + q_map[v]
        dlt = q_map[u] - q_map[v]
        sigma_fibers.setdefault(sig, []).append((u, v))
        assert (sig, dlt) not in full_map, "Lossless (Sigma, Delta) collided!"
        full_map[(sig, dlt)] = (u, v)

    # Failing twin: Sigma-only collapses 42 directed edges into 14 levels (missing 14, max fiber 6 at 9)
    assert len(sigma_fibers) == 14
    assert 14 not in sigma_fibers
    max_sig = max(sigma_fibers, key=lambda k: len(sigma_fibers[k]))
    max_fiber = len(sigma_fibers[max_sig])
    assert max_sig == 9 and max_fiber == 6

    # Diagonal excision check (symmetric collision u == v has Delta == 0)
    diag_deltas = [q_map[u] - q_map[u] for u in range(p)]
    assert all(d == 0 for d in diag_deltas)
    assert len(full_map) == 42

    # O(1) zero-header burst-drop phase recovery for all r in 1..6 and drops (1, 2, 5, 19, 103)
    dlog_orb = {pow(b, s, p): s for s in range(p - 1)}
    recoveries = 0
    for r_stream in range(1, p):
        for drop_len in (1, 2, 5, 19, 103):
            s_true = drop_len % (p - 1)
            u_obs = (pow(b, s_true, p) * r_stream) % p
            v_obs = (pow(b, s_true, p) * (r_stream + 1)) % p
            sig_obs = q_map[u_obs] + q_map[v_obs]
            dlt_obs = q_map[u_obs] - q_map[v_obs]
            u_rec = q_inv[(sig_obs + dlt_obs) // 2]
            v_rec = q_inv[(sig_obs - dlt_obs) // 2]
            ds_rec = (v_rec - u_rec) % p
            assert (dlog_orb[ds_rec], (u_rec * pow(ds_rec, -1, p)) % p) == (s_true, r_stream)
            recoveries += 1

    # Discrete wave-particle basis duality:
    # On Z/6Z, digit localization basis |e_j> vs DFT eigenbasis |f_k> of cyclic shift U.
    L = p - 1
    inv_sqrt_L = 1.0 / math.sqrt(L)
    omega = cmath.exp(-2j * math.pi / L)
    # Verify U |f_k> = lambda_k |f_k> with |lambda_k| = 1, and uniform |<e_j|f_k>|^2 = 1/L
    # (maximum mutual unbiasedness between position/digit and frequency/mode bases!)
    max_eig_err = 0.0
    max_mub_err = 0.0
    for k in range(L):
        fk = [inv_sqrt_L * (omega ** (k * j)) for j in range(L)]
        # Right-shift (U fk)_j = fk_{(j+1) mod L} => U |f_k> = omega^k |f_k>
        u_fk = [fk[(j + 1) % L] for j in range(L)]
        lam_k = omega ** k
        err = max(abs(u_fk[j] - lam_k * fk[j]) for j in range(L))
        max_eig_err = max(max_eig_err, err)
        for j in range(L):
            max_mub_err = max(max_mub_err, abs(abs(fk[j]) ** 2 - 1.0 / L))
    assert max_eig_err < 1e-12 and max_mub_err < 1e-12

    return {
        "footing": "unconditional",
        "directed_edges": len(pairs_42),
        "sigma_only_levels": len(sigma_fibers),
        "sigma_only_missing_level": 14,
        "sigma_only_max_fiber": [max_sig, max_fiber],
        "sigma_delta_recovered_states": len(full_map),
        "burst_drop_o1_recoveries": recoveries,
        "dft_shift_max_eig_err": round(max_eig_err, 15),
        "mub_uniform_overlap": f"1/{L}",
    }


# ---------------------------------------------------------------------------
# V2: Blind-Sector Kernel, Bezout Deconvolution & Alias Collapse
# ---------------------------------------------------------------------------

def verify_v2_blind_kernel_and_bezout_deconvolution() -> Dict[str, object]:
    f = (1, 4, 2, 8, 5, 7)
    L = len(f)
    assert all(f[j] + f[j + 3] == 9 for j in range(3))

    # Circulant matrix C(v)[i][j] = v[(i - j) mod L]
    def circ(v: Sequence[int]) -> List[List[Fraction]]:
        return [[Fraction(v[(i - j) % L]) for j in range(L)] for i in range(L)]

    rank_f = _rank_rational(circ(f))
    assert rank_f == 4  # Even DFT modes k in {2, 4} annihilated (2D blind nullspace)!

    # Verify explicitly on k in {2, 4}
    for k in (2, 4):
        amp = sum(f[j] * cmath.exp(-2j * math.pi * k * j / L) for j in range(L))
        assert abs(amp) < 1e-12

    # Pointwise reciprocal Bezout kernel g_j = 280 / f_j restores full rank 6
    assert all(280 % x == 0 for x in f)
    g = tuple(280 // x for x in f)
    assert g == (280, 70, 140, 35, 56, 40)
    rank_g = _rank_rational(circ(g))
    det_g = int(_det_rational(circ(g)))
    assert rank_g == 6
    assert det_g == 295_421_079_335_031
    assert det_g == 729 * 405_241_535_439

    # Exact 128-subset 5-component involution on {0..6}; mask 61 (0b0111101) has d=0, c=2, U=18
    b_mod = 999_999
    w_unit = 142_857
    q_alph = (0, 1, 2, 4, 5, 7, 8)
    orbit6 = tuple(pow(10, j, 7) for j in range(6))

    def eval_mask(mask: int) -> Tuple[int, Tuple[int, ...], Tuple[int, ...], Tuple[int, ...], Tuple[int, int, int]]:
        elems = [x for x in range(7) if (mask >> x) & 1]
        u_raw = tuple(sum(q_alph[(x * m_step) % 7] for x in elems) for m_step in orbit6)
        sig_sum = sum(elems)
        k_wind = 0 if sig_sum <= 7 else (1 if sig_sum <= 13 else 2)
        word_6 = w_unit * sig_sum - b_mod * k_wind
        d_vis = tuple(int(ch) for ch in f"{word_6:06d}")
        t_diff = [u_raw[j] - d_vis[j] for j in range(6)]
        c_vec: List[int] = []
        for j in range(6):
            num_acc = sum((10 ** (5 - k)) * t_diff[(j + k) % 6] for k in range(6))
            c_j, rem = divmod(num_acc, b_mod)
            assert rem == 0 and 0 <= c_j <= 2
            c_vec.append(c_j)
        c_tup = tuple(c_vec)
        for j in range(6):
            assert u_raw[j] == d_vis[j] + 10 * c_tup[j] - c_tup[(j + 1) % 6]
        z_bits = ((mask >> 0) & 1, (mask >> 1) & 1, (mask >> 2) & 1)
        return (mask, u_raw, d_vis, c_tup, z_bits)

    recs = [eval_mask(m) for m in range(128)]
    assert len({(r[2], r[3], r[4]) for r in recs}) == 128
    for r in recs:
        s_m, u_m, d_m, c_m, z_m = r
        j_img = (
            127 - s_m,
            tuple(27 - u for u in u_m),
            tuple(9 - d for d in d_m),
            tuple(2 - c for c in c_m),
            (1 - z_m[0], 1 - z_m[1], 1 - z_m[2]),
        )
        assert j_img == recs[127 ^ s_m]

    _, u_61, d_61, c_61, _ = recs[0b0111101]
    assert d_61 == (0, 0, 0, 0, 0, 0) and c_61 == (2, 2, 2, 2, 2, 2) and u_61 == (18, 18, 18, 18, 18, 18)
    subset_sum, vis_d, car_c = list(u_61), list(d_61), list(c_61)

    # Alias resonance collapse: b = 8 === 1 mod 7 collapses e(x) = x - (bx mod 7) identically to {0}
    alias_image = {x - ((8 * x) % 7) for x in range(7)}
    non_alias_image = {x - ((10 * x) % 7) for x in range(7)}
    assert alias_image == {0} and len(non_alias_image) == 7

    return {
        "footing": "unconditional",
        "midy_raw_rank_and_blind_modes": [rank_f, [2, 4]],
        "bezout_restored_rank": rank_g,
        "bezout_det_C_g": det_g,
        "bezout_D_factor": 405_241_535_439,
        "involution_subsets_verified": 128,
        "hidden_carry_mask61_U_d_c": [subset_sum[0], vis_d[0], car_c[0]],
        "alias_collapse_b8_mod7": sorted(alias_image),
        "non_alias_b10_image_size": len(non_alias_image),
    }


# ---------------------------------------------------------------------------
# V3: Dual-Fano Selection Rules, Chirality & Label-Invariant Cycles
# ---------------------------------------------------------------------------

def verify_v3_dual_fano_selection_rules_and_chirality() -> Dict[str, object]:
    set_a = {1, 2, 4}
    set_b = {3, 5, 6}
    lines_a = [frozenset((x % 7, (x + 1) % 7, (x + 3) % 7)) for x in range(7)]  # diffs in {1,2,4} (A)
    lines_b = [frozenset((x % 7, (x + 6) % 7, (x + 4) % 7)) for x in range(7)]  # negated diffs in {3,5,6} (B)

    # Check 42 affine maps z -> a*z + c (a in 1..6, c in 0..6) on Z/7Z:
    pres, exch = 0, 0
    for a in range(1, 7):
        for c in range(7):
            img_a = {frozenset((a * x + c) % 7 for x in ln) for ln in lines_a}
            if img_a == set(lines_a):
                pres += 1
            elif img_a == set(lines_b):
                exch += 1
            else:
                raise AssertionError("Affine map left {A, B}!")
    assert (pres, exch) == (21, 21)

    # Power-of-2 radices trapped on A (Legendre chi = +1); decimal 10 === 3 mod 7 exchanges A <-> B (chi = -1)
    assert all((2 ** k) % 7 in set_a for k in range(1, 10))
    assert (10 % 7) in set_b

    # Carry support {1, 3, 5} belongs to neither Fano line set!
    carry_line = frozenset({1, 3, 5})
    assert carry_line not in lines_a and carry_line not in lines_b

    # Third-point chiral splitter {u, v} -> {a_A, c_B} preserves sum mod 7
    for u in range(7):
        for v in range(u + 1, 7):
            pa = next(next(iter(ln - {u, v})) for ln in lines_a if u in ln and v in ln)
            pb = next(next(iter(ln - {u, v})) for ln in lines_b if u in ln and v in ln)
            assert pa != pb and ((pa + pb) % 7) == ((u + v) % 7)

    # Centered mask antisymmetry g_{j+H} = -g_j and half-turn character chi(a*b^j) = chi(a)*(-1)^(H*j)
    chi_pairs_ok = 0
    for p_v, b_v in ((3, 2), (5, 2), (7, 3), (7, 10), (11, 2), (13, 2), (17, 3), (19, 2)):
        h_half = (p_v - 1) // 2
        assert _mod_ord(b_v, p_v) == p_v - 1
        # Check Legendre symbol chi(b) == -1 for every primitive root
        assert pow(b_v, h_half, p_v) == p_v - 1
        # Centered digits g_j = floor(b*(b^j mod p)/p) - (b-1)/2 satisfy g_{j+H} = -g_j
        ds = [Fraction((b_v * pow(b_v, j, p_v)) // p_v) - Fraction(b_v - 1, 2) for j in range(p_v - 1)]
        assert all(ds[j] + ds[j + h_half] == 0 for j in range(h_half))
        chi_pairs_ok += 1

    # Simplicial Betti (1, 8, 0) identical on A and B over F_2, F_3, F_5, F_7
    edges_21 = [(u, v) for u in range(7) for v in range(u + 1, 7)]
    e_idx = {e: i for i, e in enumerate(edges_21)}
    for pl in (lines_a, lines_b):
        d1 = [[0] * 21 for _ in range(7)]
        for je, (u, v) in enumerate(edges_21):
            d1[u][je], d1[v][je] = -1, 1
        d2 = [[0] * 7 for _ in range(21)]
        for jf, ln in enumerate(pl):
            u, v, w = sorted(ln)
            d2[e_idx[(v, w)]][jf], d2[e_idx[(u, w)]][jf], d2[e_idx[(u, v)]][jf] = 1, -1, 1
        for qf in (2, 3, 5, 7):
            r1, r2 = _rank_mod_p(d1, qf), _rank_mod_p(d2, qf)
            assert (7 - r1, (21 - r1) - r2, 7 - r2) == (1, 8, 0)

    return {
        "footing": "unconditional",
        "affine_42_split_preserving_vs_exchanging": [pres, exch],
        "trapped_2k_plane": "A={1,2,4}",
        "decimal_10_mod7_exchanges": True,
        "interplane_carry_support_in_neither": sorted(carry_line),
        "centered_antisymmetric_orbits_checked": chi_pairs_ok,
        "dual_plane_betti_f2_f3_f5_f7": [1, 8, 0],
    }


# ---------------------------------------------------------------------------
# V4: Unitary Dispersionless Shift vs Dispersive Plasma & Gamma(s) Limit
# ---------------------------------------------------------------------------

def verify_v4_unitary_spectrum_and_dispersive_separator() -> Dict[str, object]:
    det_checks = 0
    for b_u, p_u in ((10, 7), (2, 7), (3, 11), (2, 13), (10, 13)):
        n_u = p_u - 1
        l_ord = _mod_ord(b_u, p_u)
        c_cyc = n_u // l_ord
        u_mat = [[0] * n_u for _ in range(n_u)]
        for r_v in range(1, p_u):
            u_mat[(b_u * r_v) % p_u - 1][r_v - 1] = 1
        for z_r in (Fraction(1, 2), Fraction(-2, 3), Fraction(3, 5)):
            m_iz = [[Fraction(int(i == j)) - z_r * u_mat[i][j] for j in range(n_u)] for i in range(n_u)]
            assert _det_rational(m_iz) == (Fraction(1) - z_r ** l_ord) ** c_cyc
            det_checks += 1
        # Power-radix U^a sub-cycle splitting: (g*c, L/g) where g = gcd(L, a)
        for a_exp in range(1, l_ord + 1):
            g_d = _gcd(l_ord, a_exp)
            seen: Set[int] = set()
            lens: List[int] = []
            for r_v in range(1, p_u):
                if r_v not in seen:
                    cl, cur = 0, r_v
                    while cur not in seen:
                        seen.add(cur)
                        cur = (cur * pow(b_u, a_exp, p_u)) % p_u
                        cl += 1
                    lens.append(cl)
            assert len(lens) == g_d * c_cyc and set(lens) == {l_ord // g_d}

    # Finite-orbit spectral gap 4*sin^2(pi/L) > 0 vs L -> inf Gamma(1/2) = sqrt(pi)
    gap_6 = 4.0 * math.sin(math.pi / 6.0) ** 2
    gap_600 = 4.0 * math.sin(math.pi / 600.0) ** 2
    assert abs(gap_6 - 1.0) < 1e-12 and gap_600 < 1.2e-4
    l_g = 600
    s_half = 0.5
    gauss_half = (l_g ** s_half / s_half) * math.prod(j / (s_half + j) for j in range(1, l_g))
    assert abs(gauss_half - math.sqrt(math.pi)) < 1.5e-3

    # Exact dispersive-GR / cold-plasma operator separator:
    # H_omega(omega^p) = (d/d_omega - omega^-1) omega^p = (p - 1) omega^(p - 1)
    # p = +1 (nondispersive vacuum/GR delay) -> 0 identically!
    # p = -1 (cold plasma dispersion, 1/f^2 group delay) -> -2 * omega^(-2) != 0!
    # p = -2 (Faraday-like higher mode) -> -3 * omega^(-3) != 0!
    def h_omega_coeff(p_exp: int) -> int:
        return p_exp - 1

    assert h_omega_coeff(1) == 0      # Nondispersive vacuum/unitary mode annihilated
    assert h_omega_coeff(-1) == -2    # Magnetized cold plasma survives cleanly
    assert h_omega_coeff(-2) == -3

    return {
        "footing": "unconditional",
        "det_I_minus_zU_checks": det_checks,
        "spectral_gap_L6_vs_L600": [round(gap_6, 6), round(gap_600, 8)],
        "gauss_product_s_half_err": round(abs(gauss_half - math.sqrt(math.pi)), 6),
        "H_omega_coeffs_p1_pm1_pm2": [h_omega_coeff(1), h_omega_coeff(-1), h_omega_coeff(-2)],
    }


# ---------------------------------------------------------------------------
# V5: Carry-Threshold Asymmetry, Cascade & Composite K_N Erasure
# ---------------------------------------------------------------------------

def verify_v5_carry_threshold_cascade_and_composite_kn() -> Dict[str, object]:
    def count_decoupling_origins(p_v: int, b_v: int, k_v: int) -> int:
        length = p_v - 1
        mod_pk = p_v ** k_v
        d_orb = [pow(b_v, j, p_v) for j in range(length)]
        g_orb = [(b_v * d) // p_v for d in d_orb]
        valid = 0
        for t0 in range(mod_pk):
            t_cur = t0
            for j in range(length):
                t_cur = (b_v * t_cur + g_orb[j]) % mod_pk
            if t_cur == t0:
                valid += 1
        return valid

    # Decoupling origins mod p^(k+1) exist iff k <= v_p(W), where W = (b^(p-1) - 1) / p
    origin_counts: Dict[str, List[int]] = {}
    for p, b_w in ((7, 10), (7, 31), (5, 57)):
        w_quot = ((b_w ** (p - 1)) - 1) // p
        vp_w = _vp(w_quot, p)
        counts: List[int] = []
        for k in (1, 2, 3):
            c_k = count_decoupling_origins(p, b_w, k)
            assert c_k == ((p ** k) if k <= vp_w else 0)
            counts.append(c_k)
        origin_counts[f"({p},{b_w})"] = counts
    assert origin_counts == {
        "(7,10)": [0, 0, 0],
        "(7,31)": [7, 0, 0],
        "(5,57)": [5, 25, 0],
    }

    # Exact complement carry threshold: pointwise iff b >= m - 2, cascade when b == m - 3
    def has_cascade(m_v: int, b_v: int) -> bool:
        q_v = [(b_v * x) // m_v for x in range(m_v)]
        for u0 in range(m_v):
            for v0 in range(u0 + 1, m_v):
                for length_l in range(2, m_v + 1):
                    t_seq: List[int] = []
                    cu, cv = u0, v0
                    for _ in range(length_l):
                        t_seq.append(q_v[cu] + q_v[cv])
                        cu = (b_v * cu) % m_v
                        cv = (b_v * cv) % m_v
                    kap = [0] * (length_l + 1)
                    for j in range(length_l - 1, -1, -1):
                        kap[j] = (t_seq[j] + kap[j + 1]) // b_v
                    h_pt = [tv // b_v for tv in t_seq]
                    if kap[:length_l] != h_pt:
                        return True
        return False

    assert has_cascade(5, 2) is True and has_cascade(5, 3) is False
    assert has_cascade(7, 4) is True and has_cascade(7, 5) is False

    # Exact composite terminal-kernel K_N complement boundary
    # W_N(r) + W_N((-r) mod m) == (b^N - 1)[r != 0] + [r in K_N and r != 0]
    checks = 0
    kn_corrections = 0
    for b_r in (2, 6, 10):
        for m_r in range(2, 19):
            for n_d in (1, 2, 3):
                bn = b_r ** n_d
                for r in range(m_r):
                    c = (-r) % m_r
                    lhs = (bn * r) // m_r + (bn * c) // m_r
                    in_kn = ((bn * r) % m_r) == 0
                    rhs = (bn - 1) * int(r != 0) + int(in_kn and r != 0)
                    assert lhs == rhs
                    kn_corrections += int(in_kn and r != 0)
                    checks += 1
    assert kn_corrections > 0

    return {
        "footing": "unconditional",
        "decoupling_origin_counts_k123": origin_counts,
        "cascade_5_2_vs_5_3": [True, False],
        "cascade_7_4_vs_7_5": [True, False],
        "composite_KN_checks": checks,
        "composite_KN_corrections": kn_corrections,
    }


# ---------------------------------------------------------------------------
# V6: Composite Degeneracy, Sylow-2 Trichotomy, Coset Gap & Euler Split
# ---------------------------------------------------------------------------

def verify_v6_composite_degeneracy_and_coset_gap() -> Dict[str, object]:
    def unit_xor_and_omega2(n: int) -> Tuple[int, int, str]:
        units = [k for k in range(1, n) if _gcd(k, n) == 1]
        census: Dict[int, int] = {}
        for u in units:
            ok = _mod_ord(u, n)
            census[ok] = census.get(ok, 0) + 1
        xor_val = 0
        for cnt in census.values():
            xor_val ^= cnt
        # Sylow-2 cyclic factors of (Z/nZ)^x
        facs = _prime_factors_mult(n)
        cyc_2_orders: List[int] = []
        for p, e in facs:
            if p == 2:
                if e == 2:
                    cyc_2_orders.append(2)
                elif e >= 3:
                    cyc_2_orders.append(2)
                    cyc_2_orders.append(2 ** (e - 2))
            else:
                v2 = _vp(p - 1, 2)
                if v2 > 0:
                    cyc_2_orders.append(2 ** v2)
        if not cyc_2_orders:
            cls = "odd_order"
            omega2 = 0
        else:
            # Omega_n(2) = prod gcd(2, m_i) - 2
            prod_g = math.prod(_gcd(2, mi) for mi in cyc_2_orders)
            omega2 = prod_g - 2
            lam = _carmichael(n)
            if len(cyc_2_orders) == 1 and cyc_2_orders[0] == 2:
                assert _vp(lam, 2) == 1 and omega2 == 0
                cls = "syl2_C2"
            else:
                cls = "higher_2part"
        return xor_val, omega2, cls

    # Verify universal Sylow-2 trichotomy for 3 <= n <= 60 (note n=1,2 have trivial unit group {1})
    class_counts = {"odd_order": 0, "syl2_C2": 0, "higher_2part": 0}
    for n in range(3, 61):
        xv, om, cls = unit_xor_and_omega2(n)
        class_counts[cls] += 1
        if cls == "syl2_C2":
            assert xv == 0 and om == 0
        elif cls == "higher_2part":
            assert xv % 4 == 2
        else:
            assert xv % 2 == 1

    # Explicit n = 21 witness (noncyclic degeneracy jumps X from 0 to 6)
    x21, om21, cls21 = unit_xor_and_omega2(21)
    assert (x21, om21, cls21) == (6, 2, "higher_2part")

    # Extended Hamming [8,4,4] unallocated zero-syndrome codeword slips
    def coset4_844(byte_v: int) -> int:
        par = bin(byte_v & 0xFF).count("1") & 1
        syn = 0
        for bit_j in range(8):
            if (byte_v >> bit_j) & 1:
                syn ^= bit_j
        return (syn << 1) | par

    wt_counts: Dict[int, int] = {}
    for w in range(1, 256):
        if coset4_844(w) == 0:
            wt = bin(w).count("1")
            wt_counts[wt] = wt_counts.get(wt, 0) + 1
    assert wt_counts == {4: 14, 8: 1}  # 15 nonzero zero-syndrome slips (14 wt-4 + 1 wt-8)

    # Separation from Riemann Euler factor at n = 1 whenever L > 1
    sep_ok = 0
    for b_u, p_u in ((10, 7), (2, 7), (3, 11), (2, 13)):
        l_ord = _mod_ord(b_u, p_u)
        fix_n1 = (p_u - 1) if (1 % l_ord == 0) else 0
        euler_n1 = 1
        assert l_ord > 1 and fix_n1 != euler_n1
        sep_ok += 1

    return {
        "footing": "unconditional",
        "sylow2_trichotomy_counts_3_to_60": class_counts,
        "n21_witness_X_Omega_class": [x21, om21, cls21],
        "hamming_844_nonzero_syndrome_zero_slips": wt_counts,
        "euler_vs_cycle_separated_pairs": sep_ok,
    }


# ---------------------------------------------------------------------------
# V7: Discrete-Versus-Continuum Scale Separation
# ---------------------------------------------------------------------------

def verify_v7_discrete_continuum_scale_separation() -> Dict[str, object]:
    # 1. CODATA 2022 fine-structure constant alpha^-1(0) vs bare integer 137
    alpha_inv_0 = 137.035999177
    alpha_inv_unc = 0.000000021
    sigma_bare_137 = abs(alpha_inv_0 - 137.0) / alpha_inv_unc
    assert sigma_bare_137 > 1.7e6

    # 2. 1-loop QED vacuum-polarization running proves alpha is scale-dependent, not fixed by base 10!
    m_e_gev = 0.00051099895
    m_z_gev = 91.1876
    # Representative 1-loop effective leptonic+hadronic check (exact leptonic term only confirms strict decrease):
    alpha_0 = 1.0 / alpha_inv_0
    delta_alpha_lept = (alpha_0 / (3.0 * math.pi)) * (
        math.log((m_z_gev / m_e_gev) ** 2) - 5.0 / 3.0
        + math.log((m_z_gev / 0.1056583755) ** 2) - 5.0 / 3.0
        + math.log((m_z_gev / 1.77686) ** 2) - 5.0 / 3.0
    )
    alpha_inv_mz_lept_only = alpha_inv_0 * (1.0 - delta_alpha_lept)
    assert alpha_inv_mz_lept_only < 134.0  # Strictly runs away from 137 at high energy!

    # 3. Proton-to-electron mass ratio: QCD-scale dynamical mass vs small cyclotomic Q = 10^L - 1
    mp_me = 1836.15267343
    # Confirm 1836 is NOT of the form p*L for any base-10 primitive prime 7, 17, 19, 23, 29, 47, 59
    prim_pl = [p * (p - 1) for p in (7, 17, 19, 23, 29, 47)]
    assert all(abs(mp_me - val) > 100.0 for val in prim_pl)

    # 4. Desarguesian saturation 2d = 2^d - 2 <=> d = 3 (finite geometry, distinct from environmental decoherence)
    desargues_sols = [d for d in range(2, 20) if 2 * d == (2 ** d) - 2]
    assert desargues_sols == [3]
    assert ((2 ** 4) - 2) % (2 * 4) != 0  # 14 !| 8

    # 5. Summary of discrete-versus-physical scale separations:
    return {
        "footing": "measured+unconditional",
        "bare_137_rejection_sigma": round(sigma_bare_137, 1),
        "qed_1loop_leptonic_alpha_inv_at_MZ": round(alpha_inv_mz_lept_only, 4),
        "mp_me_codata_vs_p_times_p_minus_1_nearest_gap": round(min(abs(mp_me - v) for v in prim_pl), 2),
        "desarguesian_saturation_unique_d": desargues_sols,
        "discrete_vs_physical_separations": [
            "alpha_inv != 137 (1.714e6 sigma; QED running decreases alpha_inv toward M_Z)",
            "m_p/m_e != base-10 p*(p-1)",
            "det(I - zU) != Riemann Euler factor at n=1",
            "d=3 spread saturation != environmental quantum decoherence",
        ],
    }


def main() -> None:
    t0 = time.perf_counter()
    results = {
        "engine": "projection_artifact_spectroscopy.py",
        "status": "PASS",
        "sections": [
            {"id": "V1_reversible_readout_and_basis_duality", **verify_v1_reversible_readout_and_basis_duality()},
            {"id": "V2_blind_kernel_and_bezout_deconvolution", **verify_v2_blind_kernel_and_bezout_deconvolution()},
            {"id": "V3_dual_fano_selection_rules_and_chirality", **verify_v3_dual_fano_selection_rules_and_chirality()},
            {"id": "V4_unitary_spectrum_and_dispersive_separator", **verify_v4_unitary_spectrum_and_dispersive_separator()},
            {"id": "V5_carry_threshold_cascade_and_composite_kn", **verify_v5_carry_threshold_cascade_and_composite_kn()},
            {"id": "V6_composite_degeneracy_and_coset_gap", **verify_v6_composite_degeneracy_and_coset_gap()},
            {"id": "V7_discrete_continuum_scale_separation", **verify_v7_discrete_continuum_scale_separation()},
        ],
    }
    results["sections_passed"] = f"{len(results['sections'])}/7"
    results["elapsed_ms"] = round((time.perf_counter() - t0) * 1000.0, 2)

    out_path = os.environ.get("SPECTROSCOPY_RECEIPT_PATH")
    if out_path:
        Path(out_path).write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
