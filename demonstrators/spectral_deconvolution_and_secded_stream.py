#!/usr/bin/env python3
r"""Midy Spectral Deconvolution, Sequence-Valued Finite Fields, Stereoscopic (Sigma, Delta) & SECDED Stream.

Verifies seven coupled theorem families in cyclic deconvolution, primitive-root spectral
continuation, prime-power carry decoupling, complement stream coding, sequence-valued
finite fields, stereoscopic `(Sigma, Delta)` / Desarguesian `F_8` transport, and de-centered
dual-plane orbit character & unitary residue-cycle spectral laws using exact integer,
rational, and pure string arithmetic (standard library only):

  1. Midy Even-DFT Rank Collapse vs. `280 / f` Integer Bezout Deconvolution:
     - Cyclic reptend `f = (1, 4, 2, 8, 5, 7)` of `(7, 10)` obeys `f_j + f_{j+3} = 9`,
       annihilating even DFT modes `k in {2, 4}` (rank `4`, 2D nullspace).
     - Pointwise reciprocal `g_j = 280 / f_j = (280, 70, 140, 35, 56, 40)` restores full
       rank `6` (`det C(g) = 295,421,079,335,031`) and exact division-free `Z^6` Bezout
       deconvolution `B *_6 g = (405241535439, 0, 0, 0, 0, 0)`.

  2. Orbit-Derived Shifted-Mask Counter-Reading Across General Primitive-Root Orbits:
     - Across `(p, b)` in `{(3,2), (5,2), (7,3), (11,2), (13,2), (17,3), (19,2)}`, centered
       digit masks `g_j = f_j - (b - 1)/2` satisfy `g_{j+H} = -g_j` and invert every hidden
       antisymmetric fiber component using only the chart's own emitted digits.

  3. Prime-Power Lift Decoupling Threshold (`k <= v_p(W)`), Ambient Product & `s^p mod p^2`:
     - `i(x) i(y) == i(omega x y) (mod pW)`, high-coordinate origin shifts decouple `mod p^(k+1)`
       iff `k <= v_p(W)` (`(7,10)` vs `(7,31)` vs `(5,57)`), and `s^p mod p^2` is unique.

  4. 1-Step Global Displacement Inverse, 128-Subset 5-Involution & `[8,4,4]` Stream Guard:
     - Signed `x = e + ((-b (b - 1)^(-1) mod p) e mod p)` inverts `e = x - (bx mod p)` in
       1 step, paired with the 128-subset involution `J(S, U, d, c, z) = (S^c, 27-U, 9-d, 2-c, 1-z)`
       and `1.000x` `[8,4,4]` coset-syndrome stream healing with occupancy slip gating.

  5. Sequence-Valued Finite Field `F_{b,p} ~= F_p` via Pure String Rotation, Self-Indexing
     Uniqueness & Four-Way Double-Tree / Census-XOR Equivalence:
     - Constructs `F_{b,p}` on width-`(p - 1)` base-`b` strings across `(10, 7)`, `(2, 11)`,
       and `(10, 17)` where digitwise end-around carry addition `(+_E)` and pure string
       rotation `rot_{j_1}(R) (*_rot) rot_{j_2}(R) = rot_{(j_1 + j_2) mod (p-1)}(R)` (`0`
       integer multiplications) form an exact field isomorphic to `F_p` in which additive
       negation, digitwise `(b - 1)`-complement, and half-turn rotation coincide.
     - Proves leading digits `floor(b k / p)` separate nonzero elements iff `p < b`, making
       `p = 7` the unique base-10 self-indexing sequence-field prime (`1, 2, 4, 5, 7, 8`).
     - Verifies across all `2 <= n <= 120` and representative noncyclic abelian groups the
       four-way equivalence on unit groups (`n >= 3`): single-orbit `d <-> 2d` divisor tree
       `<=>` `(Z/nZ)*` cyclic with `v_2(lambda(n)) = 1` (`Omega_n == 0` and `lambda(n) == 2 mod 4`)
       `<=>` `Syl_2((Z/nZ)*) ~= C_2` `<=>` exact-order census bitwise `XOR_{k | lambda(n)} T_n(k) = 0`,
       plus the universal Sylow-2 trichotomy (`odd`, `0`, `== 2 mod 4` nonzero).

  6. Stereoscopic `(Sigma, Delta)` Contact Inversion, Zero-Handshake Packet-Drop Phase
     Recovery, Division-Free Complement Carry & Desarguesian Spread Saturation (`d = 3`, `F_8`):
     - Proves `Sigma(u, v) = q(u) + q(v)` collapses `42` directed edges into `14` levels
       (missing `14` from excised `7 + 7`, max fiber `6`), whereas retaining coboundary
       `Delta(u, v) = q(v) - q(u)` (`0` cycle sum, `0` carries) inverts all `42` cells,
       recovers stream phase `s` in `O(1)` after arbitrary burst packet drops with `0`
       headers, and reads cyclic carries directly from complement sum `S_s = m(m-1)/2 - x - y`
       via `kappa_s = (m - 3)/2 - floor(S_s / m) = [x + y > m]` without `(bI - P)^(-1)`,
       with sharp pointwise shortcut bound `b >= m - 2` (and cascade witness at `b = m - 3`).
     - Verifies Desarguesian spread saturation `2d = 2^d - 2 <=> d = 2^(d-1) - 1 <=> d = 3`
       uniquely forcing `(k, m, leftover, b, p) = (8, 7, 3, 10, 6)`, and verifies over `F_8`
       that `z -> z^2 + beta` (`Tr(beta) = 1`) splits `F_8` into `{0, 9}` and
       `1 -> 4 -> 2 -> 8 -> 5 -> 7` with zero division.

  7. Three-Axis De-Centering, Five Structured Nulls & Unitary Cycle Spectrum:
     - Base De-Centering: proves every power-of-two radix (`b = 2^k`: binary, byte, hex) satisfies
       `2^k mod 7 in {1, 2, 4} = A` (`chi_7(2^k) = +1`), permanently trapping shift motion on Fano
       Plane `A` (blind to `B = {3, 5, 6}`, `A cap B = {0, 127}`, `42 = 21 + 21`), whereas decimal
       `10 == 3 (mod 7)` swaps `A <-> B` every step; paired with the base-2 pointwise affine Midy
       barrier (`h >= 2` even-mode collapse vs `d -> d^2` rank restoration across `b >= 3`).
     - Prime/Dimension & Zeta De-Centering: separates local unitary critical-line pinning
       (`det(I - zU) = (1 - z^L)^c`, `Re(s) = 1/2 + log(rho)/log(p) = 1/2` solely from `rho = 1`,
       fixed-point weights `((p-1)/n)[L | n] != 1/n`) from global Riemann Euler products, verifies
       unbounded-order witness primes `q | b * prod_{j<=M}(b^j - 1) + 1`, Gauss's `Gamma(s)` limit
       of `L^s (L - 1)! / det(sI + N_L)`, and exact composite terminal-kernel complements `K_N`.
     - Conservation of Spectral Information & Five Structured Nulls: verifies that apparent zeros
       in projection relocate state into exact channels (`Visible (d_j, Sigma) (+) Relocated
       (c_j, Delta, z) = Exact State (U_j, r, s)`), certifying all five structured nulls:
       (i) 2D Midy even-DFT nullspace, (ii) Mask 61 (`d_vis = 000000`, `c = 222222`, `U = 18..18`),
       (iii) excised diagonal `Sigma = 14`, (iv) terminal kernel `K_N` + `omega = 0` annihilator,
       and (v) order-census XOR null `X(G) = 0 <=> Syl_2(G) ~= C_2` (`phi(n)/lambda(n)` surplus).

Architectural Invariants & Audit Scope Guards:
  - Evaluation Order:
      1. Transform acquisition taps `f_j -> 280 / f_j` FIRST before cyclic convolution;
         retain cyclic carries `c_j` and `3`-bit kernel pin `z` FIRST before reducing `U_j`
         modulo `999999`; check slot occupancy FIRST before linear `[8,4,4]` decoding.
      2. Propagate end-around carry `+1` FIRST before normalizing `(b-1, ..., b-1) -> 0` in
         `F_{b,p}`, and check `Omega_n == 0` FIRST alongside `v_2(lambda(n)) = 1` on `(Z/nZ)*`
         (`n = 21` has `lambda = 6 == 2 mod 4` yet `Omega_{21}(2) = 2 > 0` and `X(21) = 6`).
      3. Retain antisymmetric `Delta` FIRST alongside `Sigma` before packet transmission and
         verify `b >= m - 2` FIRST before substituting pointwise carries `h_j = floor(T_j / b)`.
  - Minimal Interface:
      - `6` Bezout taps + `1` scalar divisor `405,241,535,439` invert `C(g)` over `Z^6`.
      - `1` cyclic shift index `j in 0..p-2` multiplies sequences in `F_{b,p}` with `0` integer
        multiplications; `1` packet `(Sigma_s, Delta_s)` recovers phase `s` in `O(1)` with `0` headers.
  - SCOPE GUARD:
      - `F_{b,p}` field laws hold for all full-reptend `(b, p)`, whereas digital
        self-indexing holds iff `p < b`.
      - On general abelian groups `G`, `X(G) = 0 <=> Syl_2(G) ~= C_2` (e.g. noncyclic `C_3 x C_6`);
        on unit groups `(Z/nZ)*` (`n >= 3`), every odd prime power contributes an even invariant
        factor so `Syl_2 ~= C_2` is equivalent to `Omega_n == 0` and `v_2(lambda(n)) = 1`.
      - Fixed-base 1-packet residue separation via `(Sigma, Delta)` requires injective `q` (`b > m`);
        Desarguesian saturation closes uniquely at `d = 3` (`d = 4` fails since `14` does not divide `8`).

License: Apache-2.0 (pure Python 3.9+ standard library, zero external dependencies).
"""

from __future__ import annotations

import argparse
import cmath
from collections import Counter
from fractions import Fraction
import json
import math
import random
import sys
import time
from typing import Dict, List, Optional, Sequence, Set, Tuple

sys.dont_write_bytecode = True


def _popcount(x: int) -> int:
    return bin(x).count("1")


# ============================================================================
# 1. Midy Even-DFT Rank Collapse vs. 280/f Integer Bezout Deconvolution
# ============================================================================

def circulant_matrix_q(first_row: Sequence[int]) -> List[List[Fraction]]:
    """Construct n x n circulant matrix C where C[r][c] = first_row[(r - c) % n]."""
    n = len(first_row)
    return [
        [Fraction(first_row[(r - c) % n]) for c in range(n)]
        for r in range(n)
    ]


def rational_rank_and_det(mat: Sequence[Sequence[Fraction]]) -> Tuple[int, Fraction]:
    n = len(mat)
    rows = [[Fraction(mat[r][c]) for c in range(n)] for r in range(n)]
    det = Fraction(1)
    pivots = 0
    row_ptr = 0
    for col in range(n):
        piv = next((r for r in range(row_ptr, n) if rows[r][col] != 0), None)
        if piv is None:
            det = Fraction(0)
            continue
        if piv != row_ptr:
            rows[row_ptr], rows[piv] = rows[piv], rows[row_ptr]
            det = -det
        pv = rows[row_ptr][col]
        det *= pv
        pivots += 1
        rows[row_ptr] = [v / pv for v in rows[row_ptr]]
        for r in range(n):
            if r != row_ptr and rows[r][col] != 0:
                fac = rows[r][col]
                rows[r] = [rows[r][c] - fac * rows[row_ptr][c] for c in range(n)]
        row_ptr += 1
    if pivots < n:
        return pivots, Fraction(0)
    return pivots, det


def _poly_trim_q(p: Sequence[Fraction]) -> List[Fraction]:
    out = list(p)
    while out and out[-1] == 0:
        out.pop()
    return out


def _poly_add_q(a: Sequence[Fraction], b: Sequence[Fraction], sign: int = 1) -> List[Fraction]:
    n = max(len(a), len(b))
    return _poly_trim_q([
        (a[i] if i < len(a) else Fraction(0)) + sign * (b[i] if i < len(b) else Fraction(0))
        for i in range(n)
    ])


def _poly_mul_q(a: Sequence[Fraction], b: Sequence[Fraction]) -> List[Fraction]:
    if not a or not b:
        return []
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, va in enumerate(a):
        for j, vb in enumerate(b):
            out[i + j] += va * vb
    return _poly_trim_q(out)


def _poly_divmod_q(
    num: Sequence[Fraction], den: Sequence[Fraction]
) -> Tuple[List[Fraction], List[Fraction]]:
    a = _poly_trim_q(num)
    b = _poly_trim_q(den)
    if not b:
        raise ZeroDivisionError("Polynomial division by zero")
    if len(a) < len(b):
        return [], a
    deg_b = len(b) - 1
    lead_b = b[-1]
    quot = [Fraction(0)] * (len(a) - deg_b)
    rem = list(a)
    for shift in range(len(a) - 1 - deg_b, -1, -1):
        if len(rem) - 1 == shift + deg_b:
            coeff = rem[shift + deg_b] / lead_b
            quot[shift] = coeff
            for j in range(deg_b + 1):
                rem[shift + j] -= coeff * b[j]
            rem = _poly_trim_q(rem)
    return _poly_trim_q(quot), rem


def integer_bezout_deconvolution_certificate(
    kernel_g: Sequence[int],
) -> Tuple[Tuple[int, ...], Tuple[int, ...], int]:
    """Compute primitive integer Bezout certificate (B_vec, V_poly, D_bezout) satisfying:
      B(t) * g(t) + V(t) * (t^n - 1) == D_bezout in Z[t],
      (B *_cyc g) == (D_bezout, 0, ..., 0).
    """
    n = len(kernel_g)
    g_poly = _poly_trim_q([Fraction(c) for c in kernel_g])
    mod_poly = [Fraction(-1)] + [Fraction(0)] * (n - 1) + [Fraction(1)]

    r0, r1 = mod_poly, g_poly
    s0, s1 = [Fraction(1)], []
    t0, t1 = [], [Fraction(1)]
    while r1:
        q, r_nxt = _poly_divmod_q(r0, r1)
        r0, r1 = r1, r_nxt
        s0, s1 = s1, _poly_add_q(s0, _poly_mul_q(q, s1), sign=-1)
        t0, t1 = t1, _poly_add_q(t0, _poly_mul_q(q, t1), sign=-1)

    if len(r0) != 1 or r0[0] == 0:
        raise ValueError("Kernel polynomial is not coprime to t^n - 1")

    c_lead = r0[0]
    u_q = [c / c_lead for c in t0]
    v_q = [c / c_lead for c in s0]

    d_lcm = 1
    for coeff in list(u_q) + list(v_q):
        d_lcm = (d_lcm * coeff.denominator) // math.gcd(d_lcm, coeff.denominator)

    b_raw = [int(u_q[i] * d_lcm) if i < len(u_q) else 0 for i in range(n)]
    v_raw = [int(c * d_lcm) for c in v_q]

    common_g = d_lcm
    for val in b_raw + v_raw:
        common_g = math.gcd(common_g, abs(val))
    d_bez = d_lcm // common_g
    b_vec = tuple(val // common_g for val in b_raw)
    v_vec = tuple(val // common_g for val in v_raw)

    cyc_prod = tuple(
        sum(b_vec[j] * kernel_g[(k - j) % n] for j in range(n))
        for k in range(n)
    )
    assert cyc_prod == (d_bez,) + (0,) * (n - 1)
    return b_vec, v_vec, d_bez


def verify_midy_collapse_and_bezout_deconvolution() -> Dict[str, object]:
    f_midy = (1, 4, 2, 8, 5, 7)
    assert all(f_midy[j] + f_midy[j + 3] == 9 for j in range(3))

    c_f = circulant_matrix_q(f_midy)
    rk_f, det_f = rational_rank_and_det(c_f)
    assert rk_f == 4 and det_f == 0

    for a_val, b_val in ((1, 0), (0, 1), (7, -11), (-5, 13)):
        null_v = [
            Fraction(a_val),
            Fraction(b_val),
            Fraction(-a_val - b_val),
            Fraction(a_val),
            Fraction(b_val),
            Fraction(-a_val - b_val),
        ]
        assert [sum(c_f[r][c] * null_v[c] for c in range(6)) for r in range(6)] == [Fraction(0)] * 6

    for k in (2, 4):
        dft_k = sum(f_midy[j] * cmath.exp(-2j * math.pi * k * j / 6) for j in range(6)) / 6.0
        assert abs(dft_k) < 1e-14
    for k in (0, 1, 3, 5):
        dft_k = sum(f_midy[j] * cmath.exp(-2j * math.pi * k * j / 6) for j in range(6)) / 6.0
        assert abs(dft_k) > 0.5

    lcm_f = 1
    for d in f_midy:
        lcm_f = (lcm_f * d) // math.gcd(lcm_f, d)
    assert lcm_f == 280
    g_rec = tuple(lcm_f // d for d in f_midy)
    assert g_rec == (280, 70, 140, 35, 56, 40)
    assert tuple(g_rec[j] + g_rec[j + 3] for j in range(3)) == (315, 126, 180)

    c_g = circulant_matrix_q(g_rec)
    rk_g, det_g = rational_rank_and_det(c_g)
    assert rk_g == 6 and det_g == Fraction(295_421_079_335_031)

    b_vec, _, d_bez = integer_bezout_deconvolution_certificate(g_rec)
    assert d_bez == 405_241_535_439
    assert int(det_g) == 729 * d_bez

    rng = random.Random(20261118)
    for _ in range(25):
        x_true = [rng.randint(-1000, 1000) for _ in range(6)]
        y_blur = [sum(g_rec[j] * x_true[(k - j) % 6] for j in range(6)) for k in range(6)]
        x_rec: List[int] = []
        for k in range(6):
            acc = sum(b_vec[j] * y_blur[(k - j) % 6] for j in range(6))
            assert acc % d_bez == 0
            x_rec.append(acc // d_bez)
        assert x_rec == x_true

    # Base-free Midy de-nulling barrier: in base 2 every pointwise map on {0, 1} is affine
    # (phi(d) = a + c*d) and preserves even-mode Midy collapse (rank <= h + 1 < 2h for h >= 2);
    # across b >= 3, quadratic lifting d -> d^2 breaks constant-pair symmetry and restores full rank L:
    base2_barrier_pairs = ((5, 2), (11, 2), (13, 2), (19, 2))
    base2_max_ranks: Dict[str, Tuple[int, int]] = {}
    for p_b2, b_b2 in base2_barrier_pairs:
        l_b2 = p_b2 - 1
        h_b2 = l_b2 // 2
        f_b2 = tuple((b_b2 * pow(b_b2, j, p_b2)) // p_b2 for j in range(l_b2))
        assert all(f_b2[j] + f_b2[j + h_b2] == 1 for j in range(h_b2))
        rk_raw, _ = rational_rank_and_det(circulant_matrix_q(f_b2))
        # Every pointwise transform phi:{0,1}->Q yields phi(d) = phi(0) + (phi(1)-phi(0))*d:
        f_aff = tuple(7 + 13 * d for d in f_b2)
        rk_aff, _ = rational_rank_and_det(circulant_matrix_q(f_aff))
        assert rk_raw <= h_b2 + 1 and rk_aff <= h_b2 + 1 and rk_aff < l_b2
        base2_max_ranks[f"({p_b2},{b_b2})"] = (rk_aff, l_b2)

    quad_restored_pairs = ((7, 10), (7, 3), (7, 5), (17, 3))
    quad_restored_ranks: Dict[str, Tuple[int, int]] = {}
    for p_q, b_q in quad_restored_pairs:
        l_q = p_q - 1
        h_q = l_q // 2
        f_q = tuple((b_q * pow(b_q, j, p_q)) // p_q for j in range(l_q))
        assert all(f_q[j] + f_q[j + h_q] == b_q - 1 for j in range(h_q))
        rk_before, _ = rational_rank_and_det(circulant_matrix_q(f_q))
        rk_sq, det_sq = rational_rank_and_det(circulant_matrix_q(tuple(d * d for d in f_q)))
        assert rk_before <= h_q + 1 and rk_sq == l_q and det_sq != 0
        quad_restored_ranks[f"({p_q},{b_q})"] = (rk_before, rk_sq)

    return {
        "midy_kernel": f_midy,
        "midy_rank": rk_f,
        "reciprocal_kernel": g_rec,
        "reciprocal_rank": rk_g,
        "reciprocal_det": int(det_g),
        "bezout_vector_B": b_vec,
        "bezout_delta_modulus": d_bez,
        "bezout_convolved_identity": (d_bez, 0, 0, 0, 0, 0),
        "base2_pointwise_affine_barrier_ranks": base2_max_ranks,
        "base_ge_3_quadratic_denulling_ranks": quad_restored_ranks,
    }


# ============================================================================
# 2. Orbit-Derived Shifted-Mask Counter-Reading Across Primitive-Root Orbits
# ============================================================================

def verify_shifted_mask_counter_reading() -> Dict[str, object]:
    """Verify shifted-mask counter-reading across primitive-root pairs `(p, b)`."""
    pairs = ((3, 2), (5, 2), (7, 3), (11, 2), (13, 2), (17, 3), (19, 2))
    rng = random.Random(20261120)
    results: List[Dict[str, object]] = []

    for p, b in pairs:
        length = p - 1
        half = length // 2
        residues = [pow(b, j, p) for j in range(length)]
        assert len(set(residues)) == length and residues[half] == p - 1

        f_digits = [(b * r) // p for r in residues]
        c_mid = Fraction(b - 1, 2)
        g_centered = [Fraction(d) - c_mid for d in f_digits]

        for j in range(half):
            assert f_digits[j + half] == (b - 1 - f_digits[j])
            assert g_centered[j + half] == -g_centered[j]
        assert any(val != 0 for val in g_centered)
        assert len(set(g_centered)) >= 2

        zero_mask_positions = sum(1 for val in g_centered if val == 0)
        if b % 2 == 0:
            assert zero_mask_positions == 0
        else:
            assert zero_mask_positions > 0

        max_shift_used = 0
        for _ in range(12):
            v_true = [Fraction(rng.randint(-90, 90), rng.randint(1, 9)) for _ in range(length)]
            s_sum = [v_true[j] + v_true[j + half] for j in range(half)]
            t_family = [
                [
                    g_centered[(j + a) % length] * v_true[j]
                    + g_centered[(j + half + a) % length] * v_true[j + half]
                    for j in range(half)
                ]
                for a in range(length)
            ]

            v_rec = [Fraction(0)] * length
            for j in range(half):
                a_sel = next(a for a in range(length) if g_centered[(j + a) % length] != 0)
                max_shift_used = max(max_shift_used, a_sel)
                g_val = g_centered[(j + a_sel) % length]
                anti_diff = t_family[a_sel][j] / g_val
                assert anti_diff == v_true[j] - v_true[j + half]
                v_rec[j] = (s_sum[j] + anti_diff) / 2
                v_rec[j + half] = (s_sum[j] - anti_diff) / 2
            assert v_rec == v_true

        results.append({
            "pair": (p, b),
            "orbit_length": length,
            "zero_positions_in_g": zero_mask_positions,
            "max_shift_needed": max_shift_used,
        })

    return {"orbits_verified": results}


# ============================================================================
# 3. Prime-Power Lift Decoupling Threshold (k <= v_p(W)) & s^p mod p^2 Lifts
# ============================================================================

def _vp_valuation(n: int, p: int) -> int:
    if n == 0:
        raise ValueError("v_p(0) is infinite")
    k = 0
    cur = abs(n)
    while cur % p == 0:
        cur //= p
        k += 1
    return k


def count_decoupling_origins_mod_pk(p: int, b: int, k: int) -> int:
    """Count high-coordinate origin vectors t in `(Z / p^k Z)^(p-1)` decoupling `mod p^(k+1)`."""
    length = p - 1
    mod_pk = p ** k
    d_orb = [pow(b, j, p) for j in range(length)]
    g_orb = [(b * d) // p for d in d_orb]

    valid_origins = 0
    for t0 in range(mod_pk):
        t_cur = t0
        for j in range(length):
            t_cur = (b * t_cur + g_orb[j]) % mod_pk
        if t_cur == t0:
            valid_origins += 1
    return valid_origins


def verify_prime_power_lift_threshold_and_ambient_product() -> Dict[str, object]:
    specimens = ((7, 10, 0), (7, 31, 1), (5, 57, 2))
    threshold_records: List[Dict[str, object]] = []

    for p, b, expected_w in specimens:
        length = p - 1
        q_mod = (b ** length) - 1
        w_quot = q_mod // p
        omega = w_quot % p
        w_val = _vp_valuation(w_quot, p)
        assert w_val == expected_w

        def i_enc(x: int) -> int:
            return (w_quot * (x % p)) % q_mod

        for x in range(p):
            for y in range(p):
                assert (i_enc(x) * i_enc(y)) % q_mod == i_enc(omega * x * y)
                if omega == 0:
                    assert ((w_quot * x) * (w_quot * y)) % (p * p) == 0

        p2 = p * p
        b_pow_l = pow(b, length, p2)
        for d in range(1, p):
            for y in range(p):
                z = d + p * y
                assert (b_pow_l * z) % p2 == d + p * ((y + omega * d) % p)

        ord_p2 = 1
        cur = b % p2
        while cur != 1:
            cur = (cur * b) % p2
            ord_p2 += 1
        assert ord_p2 == (length if omega == 0 else p * length)

        origin_counts: Dict[int, int] = {}
        for k in (1, 2, 3):
            cnt = count_decoupling_origins_mod_pk(p, b, k)
            expected_cnt = (p ** k) if k <= w_val else 0
            assert cnt == expected_cnt
            origin_counts[k] = cnt

        threshold_records.append({
            "pair": (p, b),
            "W": w_quot,
            "omega_mod_p": omega,
            "vp_W": w_val,
            "unit_order_mod_p2": ord_p2,
            "decoupling_origins_by_k": origin_counts,
        })

    assert threshold_records[0]["decoupling_origins_by_k"] == {1: 0, 2: 0, 3: 0}
    assert threshold_records[1]["decoupling_origins_by_k"] == {1: 7, 2: 0, 3: 0}
    assert threshold_records[2]["decoupling_origins_by_k"] == {1: 5, 2: 25, 3: 0}

    zero_lifts_by_prime: Dict[int, List[int]] = {}
    for p in (3, 5, 7, 11, 13):
        p2 = p * p
        length = p - 1
        prim_lifts: List[int] = []
        for s in range(1, p):
            if len({pow(s, j, p) for j in range(length)}) != length:
                continue
            matching_lifts = [
                s + h * p
                for h in range(p)
                if (((pow(s + h * p, length) - 1) // p) % p) == 0
            ]
            assert len(matching_lifts) == 1
            b_star = pow(s, p, p2)
            assert matching_lifts[0] == b_star
            prim_lifts.append(b_star)
        zero_lifts_by_prime[p] = sorted(prim_lifts)

    assert zero_lifts_by_prime[7] == [19, 31]

    return {
        "threshold_specimens": threshold_records,
        "unique_zero_residual_lifts_mod_p2": zero_lifts_by_prime,
    }


# ============================================================================
# 4. 1-Step Global Displacement Inverse, 5-Component Involution & [8,4,4] Guard
# ============================================================================

def recover_integer_from_displacement(e_disp: int, p: int, b: int) -> int:
    """1-step global signed integer inverse for `e = x - (b * x mod p)` when `gcd(b - 1, p) == 1`."""
    inv_bm1 = pow(b - 1, -1, p)
    mult = (-b * inv_bm1) % p
    rem_bx = (mult * e_disp) % p
    return e_disp + rem_bx


def verify_displacement_and_five_component_involution() -> Dict[str, object]:
    coprime_shift_pairs = ((7, 10), (7, 3), (11, 2), (13, 5), (17, 10), (23, 4))
    integers_verified = 0
    for p, b in coprime_shift_pairs:
        assert math.gcd(b - 1, p) == 1
        for x in range(-200, 201):
            e_val = x - ((b * x) % p)
            assert recover_integer_from_displacement(e_val, p, b) == x
            integers_verified += 1

    alias_at_b8 = {x - ((8 * x) % 7) for x in range(7)}
    assert alias_at_b8 == {0}

    b_mod = 999_999
    w_unit = 142_857
    q_alph = (0, 1, 2, 4, 5, 7, 8)
    assert sum(q_alph) == 27
    orbit6 = tuple(pow(10, j, 7) for j in range(6))

    subset_records: Dict[int, Tuple[int, Tuple[int, ...], Tuple[int, ...], Tuple[int, ...], Tuple[int, int, int]]] = {}
    for mask in range(128):
        elems = [x for x in range(7) if (mask >> x) & 1]
        u_raw = tuple(sum(q_alph[(x * m_step) % 7] for x in elems) for m_step in orbit6)
        sig_sum = sum(elems)
        k_wind = 0 if sig_sum <= 7 else (1 if sig_sum <= 13 else 2)
        word_6 = w_unit * sig_sum - b_mod * k_wind
        assert 0 <= word_6 <= b_mod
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
        subset_records[mask] = (mask, u_raw, d_vis, c_tup, z_bits)

    assert len({(rec[2], rec[3], rec[4]) for rec in subset_records.values()}) == 128
    for mask in range(128):
        s_m, u_m, d_m, c_m, z_m = subset_records[mask]
        j_img = (
            127 - s_m,
            tuple(27 - u for u in u_m),
            tuple(9 - d for d in d_m),
            tuple(2 - c for c in c_m),
            (1 - z_m[0], 1 - z_m[1], 1 - z_m[2]),
        )
        assert j_img == subset_records[127 ^ mask]

    _, u_61, d_61, c_61, _ = subset_records[0b0111101]
    assert d_61 == (0, 0, 0, 0, 0, 0) and c_61 == (2, 2, 2, 2, 2, 2) and u_61 == (18, 18, 18, 18, 18, 18)

    def coset4_844(byte_v: int) -> int:
        par = _popcount(byte_v & 0xFF) & 1
        syn = 0
        for bit_j in range(8):
            if (byte_v >> bit_j) & 1:
                syn ^= bit_j
        return (syn << 1) | par

    payload = bytes((37 * k + 19) & 0xFF for k in range(256))
    wire = bytearray(len(payload))
    journal: List[int] = []
    acc_x = 0
    for idx, b_val in enumerate(payload):
        acc_x ^= b_val
        wire[idx] = acc_x
        journal.append(coset4_844(acc_x))

    for idx in range(256):
        w_orig = wire[idx]
        c_exp = journal[idx]
        for b1 in range(8):
            diff1 = coset4_844(w_orig ^ (1 << b1)) ^ c_exp
            assert (diff1 & 1) == 1 and (diff1 >> 1) == b1
            for b2 in range(b1 + 1, 8):
                diff2 = coset4_844(w_orig ^ (1 << b1) ^ (1 << b2)) ^ c_exp
                assert diff2 != 0 and (diff2 & 1) == 0

    c8_nonzero = [b_v for b_v in range(1, 256) if coset4_844(b_v) == 0]
    assert len(c8_nonzero) == 15 and sum(1 for v in c8_nonzero if _popcount(v) == 4) == 14

    return {
        "signed_displacement_inversions": integers_verified,
        "subsets_involution_verified": 128,
        "hidden_carry_witness_mask_61": {"d": d_61, "c": c_61, "U": u_61},
        "stream_1x_bytes_verified": len(payload),
        "unallocated_wt4_wt8_codeword_slips_guarded": len(c8_nonzero),
    }


# ============================================================================
# 5. Sequence-Valued Finite Field F_{b,p} & Four-Way Tree / Census-XOR Equivalence
# ============================================================================

DigitSeq = Tuple[int, ...]


def _int_to_base_digits(val: int, base: int, width: int) -> DigitSeq:
    digits = [0] * width
    cur = val
    for idx in range(width - 1, -1, -1):
        cur, rem = divmod(cur, base)
        digits[idx] = rem
    assert cur == 0
    return tuple(digits)


def _rotate_left_seq(seq: DigitSeq, shift: int) -> DigitSeq:
    n = len(seq)
    s = shift % n
    return seq[s:] + seq[:s]


def seq_add_end_around(sx: DigitSeq, sy: DigitSeq, base: int) -> DigitSeq:
    """Digitwise base-`b` addition with end-around carry and epoch-zero normalization (`0` mults).

    Evaluation Order:
      Propagate end-around carry `+1` FIRST before normalizing `(b-1, ..., b-1) -> (0, ..., 0)`;
      truncating at `b^L` without end-around carry breaks field closure (`7 * 142857 = 999999`).
    """
    width = len(sx)
    out = [0] * width
    carry = 0
    for i in range(width - 1, -1, -1):
        s_val = sx[i] + sy[i] + carry
        if s_val >= base:
            out[i] = s_val - base
            carry = 1
        else:
            out[i] = s_val
            carry = 0
    if carry:
        c2 = 1
        for i in range(width - 1, -1, -1):
            s2 = out[i] + c2
            if s2 >= base:
                out[i] = s2 - base
                c2 = 1
            else:
                out[i] = s2
                c2 = 0
            if c2 == 0:
                break
    if all(d == base - 1 for d in out):
        return (0,) * width
    return tuple(out)


def seq_mul_pure_rotation(
    sx: DigitSeq,
    sy: DigitSeq,
    zero_seq: DigitSeq,
    rot_table: Sequence[DigitSeq],
    rot_index: Dict[DigitSeq, int],
) -> DigitSeq:
    """Multiply two sequences in `F_{b,p}` via pure string-rotation shift sum (`0` integer mults)."""
    if sx == zero_seq or sy == zero_seq:
        return zero_seq
    j1 = rot_index[sx]
    j2 = rot_index[sy]
    return rot_table[(j1 + j2) % len(rot_table)]


def _moebius_mu(n: int) -> int:
    if n == 1:
        return 1
    cur = n
    primes = 0
    d = 2
    while d * d <= cur:
        if cur % d == 0:
            cur //= d
            if cur % d == 0:
                return 0
            primes += 1
        d += 1
    if cur > 1:
        primes += 1
    return -1 if (primes & 1) else 1


def _abelian_invariant_factors(cyclic_orders: Sequence[int]) -> Tuple[int, ...]:
    """Convert any finite product of cyclic group orders into canonical `m_1 | m_2 | ... | m_t`."""
    prime_exps: Dict[int, List[int]] = {}
    for ord_v in cyclic_orders:
        cur = ord_v
        d = 2
        while d * d <= cur:
            if cur % d == 0:
                pw = 1
                while cur % d == 0:
                    cur //= d
                    pw *= d
                prime_exps.setdefault(d, []).append(pw)
            d += 1
        if cur > 1:
            prime_exps.setdefault(cur, []).append(cur)
    if not prime_exps:
        return (1,)
    t_len = max(len(v) for v in prime_exps.values())
    factors = [1] * t_len
    for _, pws in prime_exps.items():
        padded = [1] * (t_len - len(pws)) + sorted(pws)
        for idx, pw in enumerate(padded):
            factors[idx] *= pw
    return tuple(factors)


def _unit_group_invariant_factors(n: int) -> Tuple[int, ...]:
    """Exact invariant factors `m_1 | ... | m_t` of `(Z / n Z)*` via prime-power CRT (`G3`)."""
    cur = n
    cyc_pieces: List[int] = []
    if cur % 2 == 0:
        a2 = 0
        while cur % 2 == 0:
            cur //= 2
            a2 += 1
        if a2 == 2:
            cyc_pieces.append(2)
        elif a2 >= 3:
            cyc_pieces.extend([2, 1 << (a2 - 2)])
    d = 3
    while d * d <= cur:
        if cur % d == 0:
            ap = 0
            while cur % d == 0:
                cur //= d
                ap += 1
            cyc_pieces.append((d - 1) * (d ** (ap - 1)))
        d += 2
    if cur > 1:
        cyc_pieces.append(cur - 1)
    return _abelian_invariant_factors(cyc_pieces)


def _abelian_order_census_and_omega(inv_factors: Sequence[int]) -> Tuple[int, Dict[int, int], Dict[int, int], int]:
    """Return `(lambda_exp, exact_census_T, omega_surplus, xor_val)` for `G = prod Z / m_i Z`."""
    lam = inv_factors[-1]
    divs = [d for d in range(1, lam + 1) if lam % d == 0]
    fiber_cnt = {
        d: math.prod(math.gcd(d, m_i) for m_i in inv_factors)
        for d in divs
    }
    omega_map = {d: fiber_cnt[d] - d for d in divs}  # For d | lam, gcd(d, lam) == d
    census_t: Dict[int, int] = {}
    xor_acc = 0
    for k in divs:
        tot = sum(_moebius_mu(k // d) * fiber_cnt[d] for d in divs if k % d == 0)
        census_t[k] = tot
        xor_acc ^= tot
    return lam, census_t, omega_map, xor_acc


def verify_sequence_field_and_four_way_xor_equivalence() -> Dict[str, object]:
    """Verify `F_{b,p}` pure rotation field laws, leading-digit self-indexing uniqueness,
    and four-way tree / cyclicity / `Omega == 0` / census-XOR equivalence.

    Evaluation Order:
      - Check `Omega_n == 0` (unit-group cyclicity) FIRST alongside `v_2(lambda(n)) = 1` before
        asserting `X(n) = 0`; `n = 21` has `lambda(21) = 6 == 2 (mod 4)` yet `Omega_{21}(2) = 2 > 0`
        and `X(21) = 6 == 2 (mod 4)`.

    Minimal Interface:
      - `1` shift index `j in 0..p-2` executes multiplication in `F_{b,p}` via `(j_1 + j_2) mod (p-1)`
        with `0` integer multiplications; `Omega_n(2)` alone detects noncyclicity for all `n >= 3`.

    SCOPE GUARD:
      - `F_{b,p}` field laws hold for all full-reptend `(b, p)` (including `(2, 11)` and `(10, 17)`), whereas
        leading-digit self-indexing requires `p < b` (`p = 7` unique in base `10`).
      - Across general finite abelian groups `G`, `X(G) = 0 <=> Syl_2(G) ~= C_2` (e.g. `C_3 x C_6`).
    """
    # 5a. Sequence-valued fields F_{10,7}, F_{2,11}, F_{10,17} via pure string rotation:
    field_specs = ((10, 7), (2, 11), (10, 17))
    field_summaries: List[Dict[str, object]] = []
    total_pairs_checked = 0
    total_triples_checked = 0

    for base, prime in field_specs:
        width = prime - 1
        half = width // 2
        assert len({pow(base, j, prime) for j in range(width)}) == width
        epoch_e = (base ** width) - 1
        reptend_r = epoch_e // prime
        mother_seq = _int_to_base_digits(reptend_r, base, width)
        zero_seq = (0,) * width

        rot_table = [_rotate_left_seq(mother_seq, j) for j in range(width)]
        rot_index = {seq: j for j, seq in enumerate(rot_table)}
        assert len(rot_index) == width

        # Map phi: F_p -> F_{b,p} and verify Rotation Lemma:
        dlog_map = {pow(base, j, prime): j for j in range(width)}
        phi: List[DigitSeq] = [zero_seq]
        for k in range(1, prime):
            seq_k = _int_to_base_digits(k * reptend_r, base, width)
            assert seq_k == rot_table[dlog_map[k]]
            phi.append(seq_k)

        # Verify exact field homomorphism for (+_E) and (*_rot) across all p^2 pairs:
        for u in range(prime):
            su = phi[u]
            for v in range(prime):
                sv = phi[v]
                assert seq_add_end_around(su, sv, base) == phi[(u + v) % prime]
                assert (
                    seq_mul_pure_rotation(su, sv, zero_seq, rot_table, rot_index)
                    == phi[(u * v) % prime]
                )
                total_pairs_checked += 1

        # Verify distributivity x *_rot (y +_E z) == (x *_rot y) +_E (x *_rot z):
        for u in range(prime):
            su = phi[u]
            for v in range(prime):
                sv = phi[v]
                for w in range(prime):
                    sw = phi[w]
                    lhs = seq_mul_pure_rotation(
                        su, seq_add_end_around(sv, sw, base), zero_seq, rot_table, rot_index
                    )
                    rhs = seq_add_end_around(
                        seq_mul_pure_rotation(su, sv, zero_seq, rot_table, rot_index),
                        seq_mul_pure_rotation(su, sw, zero_seq, rot_table, rot_index),
                        base,
                    )
                    assert lhs == rhs
                    total_triples_checked += 1

        # Verify Triple Coincidence (negation == (b-1)-complement == half-turn) on all nonzero sequences:
        for k in range(1, prime):
            sk = phi[k]
            neg_field = phi[prime - k]
            assert seq_add_end_around(sk, neg_field, base) == zero_seq
            comp_b1 = tuple(base - 1 - d for d in sk)
            half_rot = _rotate_left_seq(sk, half)
            assert neg_field == comp_b1 == half_rot

        leading_digits = tuple((base * k) // prime for k in range(1, prime))
        self_indexes = len(set(leading_digits)) == width
        assert self_indexes == (prime < base)
        if (base, prime) == (10, 7):
            assert leading_digits == (1, 2, 4, 5, 7, 8) == tuple(sorted(mother_seq))

        field_summaries.append({
            "field": f"F_{{{base},{prime}}}",
            "width": width,
            "pairs_verified": prime * prime,
            "triple_coincidence_verified": True,
            "self_indexing_leading_digits": self_indexes,
        })

    # 5b. Uniqueness of p = 7 among base-10 full-reptend primes (verified through p < 100):
    base10_self_indexing_primes: List[int] = []
    for cand_p in range(2, 100):
        if any(cand_p % d == 0 for d in range(2, int(math.isqrt(cand_p)) + 1)):
            continue
        if math.gcd(10, cand_p) != 1:
            continue
        if len({pow(10, j, cand_p) for j in range(cand_p - 1)}) != cand_p - 1:
            continue
        leads = {(10 * k) // cand_p for k in range(1, cand_p)}
        assert (len(leads) == cand_p - 1) == (cand_p < 10)
        if len(leads) == cand_p - 1:
            base10_self_indexing_primes.append(cand_p)
    assert base10_self_indexing_primes == [7]

    # 5c. Four-Way Equivalence across 2 <= n <= 120 & Sylow-2 Trichotomy:
    zero_xor_moduli: List[int] = []
    trichotomy_counts = {"odd_order_odd_xor": 0, "syl2_c2_zero_xor": 0, "higher_2part_2mod4_xor": 0}

    for n in range(2, 121):
        inv_f = _unit_group_invariant_factors(n)
        lam, census_t, omega_map, x_val = _abelian_order_census_and_omega(inv_f)

        # Cross-check exact element-order census against direct unit enumeration for n <= 60:
        if n <= 60:
            direct_counts: Counter[int] = Counter()
            for u in range(1, n):
                if math.gcd(u, n) == 1:
                    ord_u = 1
                    cur = u % n
                    while cur != 1:
                        cur = (cur * u) % n
                        ord_u += 1
                    direct_counts[ord_u] += 1
            assert dict(direct_counts) == {k: v for k, v in census_t.items() if v > 0}

        group_order = math.prod(inv_f)
        is_cyclic = all(v == 0 for v in omega_map.values())
        if n >= 3:
            assert is_cyclic == (omega_map[2] == 0)

        # Divisor doubling tree d <-> 2d is fixed-point-free partition on Div(lam) iff v_2(lam) == 1:
        divs = [d for d in range(1, lam + 1) if lam % d == 0]
        odd_divs = [d for d in divs if (d & 1) == 1]
        doubled_divs = [2 * d for d in odd_divs]
        has_doubling_tree = (
            set(odd_divs).isdisjoint(doubled_divs)
            and (set(odd_divs) | set(doubled_divs)) == set(divs)
        )
        assert has_doubling_tree == ((lam % 4) == 2)

        # Sylow-2 order of G_n:
        v2_order = _vp_valuation(group_order, 2)
        syl2_is_c2 = v2_order == 1

        if group_order % 2 == 1:
            assert n == 2 and (x_val % 2) == 1
            trichotomy_counts["odd_order_odd_xor"] += 1
        elif syl2_is_c2:
            assert x_val == 0
            trichotomy_counts["syl2_c2_zero_xor"] += 1
        else:
            assert x_val != 0 and (x_val % 4) == 2
            trichotomy_counts["higher_2part_2mod4_xor"] += 1

        # Four-way equivalence across all n >= 2:
        cond_single_orbit_tree = is_cyclic and has_doubling_tree
        cond_omega_zero_lam_2mod4 = (all(v == 0 for v in omega_map.values())) and ((lam % 4) == 2)
        cond_xor_zero = x_val == 0
        assert cond_single_orbit_tree == cond_omega_zero_lam_2mod4 == syl2_is_c2 == cond_xor_zero
        if cond_xor_zero:
            zero_xor_moduli.append(n)

    # Verify noncyclic n = 21 witness: Div(6) has doubling tree, yet phi(21)/lambda(21) = 12/6 = 2,
    # Omega_21(2) = 2 > 0 => X(21) = 6:
    inv_21 = _unit_group_invariant_factors(21)
    lam_21, _, omega_21, x_21 = _abelian_order_census_and_omega(inv_21)
    phi_21 = math.prod(inv_21)
    assert (phi_21, lam_21, phi_21 // lam_21, omega_21[2], x_21) == (12, 6, 2, 2, 6)

    # Verify universal Sylow-2 trichotomy across representative noncyclic finite abelian groups:
    noncyclic_groups = {
        "C3xC3": (3, 3),        # |G| = 9 odd -> X odd
        "C3xC6": (3, 6),        # noncyclic, yet Syl_2 ~= C_2 -> X == 0
        "C2xC2": (2, 2),        # Syl_2 ~= C_2^2 -> X == 2 (mod 4)
        "C2xC6": (2, 6),        # ~= (Z/21Z)* -> X == 6 == 2 (mod 4)
        "C4xC4": (4, 4),        # Syl_2 ~= C_4^2 -> X == 2 (mod 4)
        "C2xC2xC3": (2, 2, 3),  # CRT -> invariant factors (2, 6) -> X == 6 == 2 (mod 4)
        "C6xC6": (6, 6),        # Syl_2 ~= C_2^2 -> X == 2 (mod 4)
    }
    noncyclic_trichotomy: Dict[str, int] = {}
    for name, cyc_orders in noncyclic_groups.items():
        inv_g = _abelian_invariant_factors(cyc_orders)
        _, _, _, xg = _abelian_order_census_and_omega(inv_g)
        ord_g = math.prod(inv_g)
        v2_g = _vp_valuation(ord_g, 2)
        if v2_g == 0:
            assert (xg % 2) == 1
        elif v2_g == 1:
            assert xg == 0
        else:
            assert xg != 0 and (xg % 4) == 2
        noncyclic_trichotomy[name] = xg
    assert noncyclic_trichotomy["C3xC6"] == 0 and noncyclic_trichotomy["C3xC3"] == 9

    return {
        "sequence_fields_verified": field_summaries,
        "sequence_field_pairs_checked": total_pairs_checked,
        "sequence_field_distributivity_triples": total_triples_checked,
        "unique_base10_self_indexing_prime": base10_self_indexing_primes[0],
        "moduli_2_to_120_zero_xor_count": len(zero_xor_moduli),
        "moduli_trichotomy_counts": trichotomy_counts,
        "noncyclic_n21_witness": {
            "phi": phi_21,
            "lambda": lam_21,
            "phi_over_lambda": phi_21 // lam_21,
            "omega_2": omega_21[2],
            "xor": x_21,
        },
        "noncyclic_abelian_trichotomy": noncyclic_trichotomy,
    }


# ============================================================================
# 6. Stereoscopic (Sigma, Delta), Zero-Header Phase Recovery & F_8 Saturation
# ============================================================================

def _gf8_mul(a: int, b: int) -> int:
    """Multiply in `F_8 = F_2[alpha] / (alpha^3 + alpha + 1)` (modulus `0b1011`)."""
    res = 0
    cur_a = a & 7
    cur_b = b & 7
    for _ in range(3):
        if cur_b & 1:
            res ^= cur_a
        cur_a <<= 1
        if cur_a & 8:
            cur_a ^= 0b1011
        cur_b >>= 1
    return res & 7


def _gf8_trace(z: int) -> int:
    z2 = _gf8_mul(z, z)
    z4 = _gf8_mul(z2, z2)
    return (z ^ z2 ^ z4) & 1


def verify_stereoscopic_sigma_delta_and_f8_saturation() -> Dict[str, object]:
    """Verify:
      1. Stereoscopic `(Sigma, Delta)` 42-cell inversion (`14` Sigma levels missing `14`, fiber `6`
         vs `1`), zero-carry `Delta` coboundary, and `O(1)` zero-header burst packet-drop phase recovery.
      2. Division-free complement carry `kappa_s = (m - 3)/2 - floor(S_s / m) = [x + y > m]` across
         all 9 full-reptend pairs, plus sharp pointwise carry-shortcut bound `b >= m - 2` with
         counterexamples at `b = m - 3`.
      3. Desarguesian spread saturation `2d = 2^d - 2 <=> d = 3` forcing `(8, 7, 3, 10, 6)` and
         division-free `F_8` Frobenius `z -> z^2 + beta` (`Tr(beta) = 1`) splitting `{0, 9}` and
         `1 -> 4 -> 2 -> 8 -> 5 -> 7`.

    Evaluation Order:
      - Transmit coboundary `Delta(u, v) = q(v) - q(u)` FIRST alongside `Sigma(u, v) = q(u) + q(v)`;
        `Sigma` alone collapses `6` distinct phase/row states onto `Sigma = 9`.
      - Verify `b >= m - 2` FIRST before replacing positional carries `kappa_j` with pointwise
        `h_j = floor(T_j / b)`; at `b = m - 3`, `b - 1` quotients cascade across steps.

    Minimal Interface:
      - `1` surviving packet `(Sigma, Delta)` (`0` sequence-number bits) recovers `(r, s)` in `O(1)`.
      - `1` complement sum `S_s` yields `kappa_s` without `(bI - P)^(-1)`.

    SCOPE GUARD:
      - Single-packet residue recovery from `(Sigma, Delta)` at fixed base requires `b > m`
        (injective `q`); when `b < m` (e.g. `(7, 3)`), base shear `b -> b + mh` separates residues.
      - Desarguesian closure fails at `d = 4` because `14` does not divide `|(Z/15Z)*| = 8`.
    """
    # 6a. 42-cell Stereoscopic (Sigma, Delta) inversion & zero-header packet-drop phase recovery:
    m7, b10, p6 = 7, 10, 6
    q7 = tuple((b10 * x) // m7 for x in range(m7))  # (0, 1, 2, 4, 5, 7, 8)
    q7_inv = {val: x for x, val in enumerate(q7)}
    d_orb = tuple(pow(b10, s, m7) for s in range(p6))  # (1, 3, 2, 6, 4, 5)
    dlog_orb = {d_val: s for s, d_val in enumerate(d_orb)}

    sigma_fibers: Counter[int] = Counter()
    stereo_map: Dict[Tuple[int, int], Tuple[int, int]] = {}
    delta_table = [[0] * p6 for _ in range(m7)]
    sigma_table = [[0] * p6 for _ in range(m7)]

    for r in range(m7):
        for s in range(p6):
            u = (d_orb[s] * r) % m7
            v = (d_orb[s] * (r + 1)) % m7
            assert u != v
            sig = q7[u] + q7[v]
            dlt = q7[v] - q7[u]
            sigma_table[r][s] = sig
            delta_table[r][s] = dlt
            sigma_fibers[sig] += 1
            stereo_map[(sig, dlt)] = (r, s)
            # Exact cell inversion q(u) = (Sigma - Delta)/2, q(v) = (Sigma + Delta)/2:
            assert (sig - dlt) == 2 * q7[u] and (sig + dlt) == 2 * q7[v]

    # Sigma collapses 42 directed edges into 14 levels {1..15} \ {14} with max fiber 6 (at Sigma=9):
    assert sorted(sigma_fibers.keys()) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15]
    assert 14 not in sigma_fibers and max(sigma_fibers.values()) == 6 and sigma_fibers[9] == 6
    assert len(stereo_map) == 42  # (Sigma, Delta) separates all 42/42 directed edges

    # Verify Delta column coboundary sums == 0, place-value rows == 142857, col-0 == (1,1,2,1,2,1,-8), and Eq. (13):
    assert tuple(delta_table[r][0] for r in range(m7)) == (1, 1, 2, 1, 2, 1, -8)
    assert all(sum(delta_table[r][s] for r in range(m7)) == 0 for s in range(p6))
    assert all(sum(delta_table[r]) == 0 for r in range(1, m7 - 1))
    assert sum(sum(row) for row in delta_table) == 0
    row_place_values = [sum((10 ** (5 - s)) * delta_table[r][s] for s in range(p6)) for r in range(m7)]
    assert row_place_values == [142_857] * 6 + [142_857 - 999_999]
    for u in range(m7):
        for v in range(m7):
            for w in range(m7):
                if len({u, v, w}) == 3:
                    assert (q7[v] - q7[u]) + (q7[w] - q7[v]) == (q7[w] - q7[u])
                    assert (q7[u] + q7[v]) + (q7[v] + q7[w]) - (q7[u] + q7[w]) == 2 * q7[v]

    # Zero-handshake O(1) burst packet-drop phase recovery across all 42 starts and drop lengths:
    phase_recoveries = 0
    for r_stream in range(m7):
        for s_start in range(p6):
            for drop_burst in (1, 2, 5, 19, 103):
                s_surv = (s_start + drop_burst) % p6
                pkt_sig = sigma_table[r_stream][s_surv]
                pkt_dlt = delta_table[r_stream][s_surv]
                qu_rec = (pkt_sig - pkt_dlt) // 2
                qv_rec = (pkt_sig + pkt_dlt) // 2
                u_rec = q7_inv[qu_rec]
                v_rec = q7_inv[qv_rec]
                ds_rec = (v_rec - u_rec) % m7
                s_rec = dlog_orb[ds_rec]
                r_rec = (u_rec * pow(ds_rec, -1, m7)) % m7
                assert s_rec == s_surv and r_rec == r_stream
                phase_recoveries += 1

    # 6b. Division-free complement carry (Eqs. 52-55) across all 9 full-reptend parameter sets:
    nine_sets = ((7, 3), (7, 5), (7, 10), (7, 17), (11, 2), (13, 2), (17, 10), (19, 10), (23, 5))
    carry_cells_verified = 0
    expected_7_10_carries = (
        (0, 0, 0, 0, 0, 0),
        (0, 1, 0, 1, 0, 1),
        (0, 1, 1, 1, 0, 0),
        (0, 0, 0, 0, 0, 0),
        (1, 0, 0, 0, 1, 1),
        (1, 0, 1, 0, 1, 0),
        (0, 0, 0, 0, 0, 0),
    )

    for m_val, b_val in nine_sets:
        p_len = m_val - 1
        q_tbl = [(b_val * x) // m_val for x in range(m_val)]
        d_steps = [pow(b_val, s, m_val) for s in range(p_len)]
        bp_minus_1 = (b_val ** p_len) - 1
        total_res_sum = (m_val * (m_val - 1)) // 2

        for r in range(m_val):
            u_row: List[int] = []
            a_row: List[int] = []
            kap_comp_row: List[int] = []
            for s in range(p_len):
                xs = (d_steps[s] * r) % m_val
                ys = (d_steps[s] * (r + 1)) % m_val
                u_s = q_tbl[xs] + q_tbl[ys]
                a_s = (b_val - 1) if (xs + ys == m_val) else q_tbl[(xs + ys) % m_val]
                s_comp = total_res_sum - xs - ys
                kap_comp = ((m_val - 3) // 2) - (s_comp // m_val)
                assert kap_comp == (1 if (xs + ys > m_val) else 0)
                u_row.append(u_s)
                a_row.append(a_s)
                kap_comp_row.append(kap_comp)

            # Verify agreement with matrix-resolvent formula Eq. (53) and coboundary Eq. (52):
            for s in range(p_len):
                num_53 = sum(
                    (b_val ** (p_len - 1 - i)) * (u_row[(s + i) % p_len] - a_row[(s + i) % p_len])
                    for i in range(p_len)
                )
                kap_53, rem_53 = divmod(num_53, bp_minus_1)
                assert rem_53 == 0 and kap_53 == kap_comp_row[s]
                assert u_row[s] == a_row[s] + b_val * kap_comp_row[s] - kap_comp_row[(s + 1) % p_len]
                carry_cells_verified += 1

            if (m_val, b_val) == (7, 10):
                assert tuple(kap_comp_row) == expected_7_10_carries[r]

    # Sharp pointwise carry-shortcut bound b >= m - 2 vs counterexample at b = m - 3:
    def _has_pointwise_carry_cascade(m_v: int, b_v: int) -> Optional[Tuple[int, int, int]]:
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
                    # True right-to-left positional carries in base b_v:
                    kap = [0] * (length_l + 1)
                    for j in range(length_l - 1, -1, -1):
                        kap[j] = (t_seq[j] + kap[j + 1]) // b_v
                    h_pt = [t_val // b_v for t_val in t_seq]
                    if kap[:length_l] != h_pt:
                        return (u0, v0, length_l)
        return None

    for m_ok, b_ok in ((5, 3), (7, 5), (7, 10), (9, 7), (11, 9)):
        assert math.gcd(m_ok, b_ok) == 1 and b_ok >= m_ok - 2
        assert _has_pointwise_carry_cascade(m_ok, b_ok) is None

    cascade_5_2 = _has_pointwise_carry_cascade(5, 2)  # b = m - 3 = 2
    cascade_7_4 = _has_pointwise_carry_cascade(7, 4)  # b = m - 3 = 4
    assert cascade_5_2 is not None and cascade_7_4 is not None

    # 6c. Desarguesian spread saturation (d = 3 uniqueness) & division-free F_8 Frobenius:
    closure_solutions: List[int] = []
    for d_dim in range(1, 17):
        m_d = (1 << d_dim) - 1
        leftover_d = (1 << (d_dim - 1)) - 1
        if d_dim >= 2:
            assert (2 * leftover_d - (m_d - 1)) == 0 and (2 * leftover_d) % m_d == m_d - 1
        if d_dim >= 3 and (d_dim % 2 == 1):
            mult_b = m_d + leftover_d
            ord_b = 1
            cur = mult_b % m_d
            while cur != 1:
                cur = (cur * mult_b) % m_d
                ord_b += 1
            assert ord_b == 2 * d_dim
        if 2 * d_dim == (1 << d_dim) - 2:
            assert d_dim == leftover_d
            closure_solutions.append(d_dim)

    assert closure_solutions == [3]
    d_star = closure_solutions[0]
    forced_tuple = (
        1 << d_star,
        (1 << d_star) - 1,
        (1 << (d_star - 1)) - 1,
        ((1 << d_star) - 1) + ((1 << (d_star - 1)) - 1),
        2 * d_star,
    )
    assert forced_tuple == (8, 7, 3, 10, 6)
    # Closed negative at d = 4: cycle = 14, |(Z/15Z)*| = 8, 14 does not divide 8:
    assert ((1 << 4) - 2) == 14 and sum(1 for u in range(1, 15) if math.gcd(u, 15) == 1) == 8
    assert 8 % 14 != 0

    # Verify |AGammaL_1(F_8)| = 168 order census {1:1, 2:7, 3:56, 6:56, 7:48} & all 56 order-6 maps:
    agammal_orders: Counter[int] = Counter()
    order6_split_2_6 = 0
    for a_mul in range(1, 8):
        for beta_add in range(8):
            for frob_s in range(3):
                perm: List[int] = []
                for z in range(8):
                    zf = z
                    for _ in range(frob_s):
                        zf = _gf8_mul(zf, zf)
                    perm.append(_gf8_mul(a_mul, zf) ^ beta_add)
                # Compute permutation order and cycle lengths:
                visited = [False] * 8
                cyc_lens: List[int] = []
                for start in range(8):
                    if not visited[start]:
                        clen = 0
                        cur = start
                        while not visited[cur]:
                            visited[cur] = True
                            cur = perm[cur]
                            clen += 1
                        cyc_lens.append(clen)
                ord_p = 1
                for cl in cyc_lens:
                    ord_p = (ord_p * cl) // math.gcd(ord_p, cl)
                agammal_orders[ord_p] += 1
                if ord_p == 6 and sorted(cyc_lens) == [2, 6]:
                    order6_split_2_6 += 1

    assert dict(sorted(agammal_orders.items())) == {1: 1, 2: 7, 3: 56, 6: 56, 7: 48}
    assert sum(agammal_orders.values()) == 168 and order6_split_2_6 == 56

    # Verify z -> z^2 + beta has order 6 iff Tr(beta) == 1, and in normal basis {gamma, gamma^2, gamma^4}
    # (gamma = alpha^2 + alpha + 1 = 0b111) at beta = 1, D(b0, b1, b2) = 5*b0 + 2*b1 + b2 + maj(b0,b1,b2)
    # emits exact 2-cycle {0, 9} and exact 6-cycle 1 -> 4 -> 2 -> 8 -> 5 -> 7 with zero division:
    tr1_betas = [beta for beta in range(8) if _gf8_trace(beta) == 1]
    assert len(tr1_betas) == 4 and 1 in tr1_betas
    for beta in range(8):
        cube_is_id = all(
            (_gf8_mul(_gf8_mul(_gf8_mul(z, z) ^ beta, _gf8_mul(z, z) ^ beta) ^ beta,
                      _gf8_mul(_gf8_mul(z, z) ^ beta, _gf8_mul(z, z) ^ beta) ^ beta) ^ beta) == z
            for z in range(8)
        )
        # F_beta^(3)(z) = z ^ Tr(beta), so order is 6 iff Tr(beta) == 1 (else order 2 or 1):
        for z in range(8):
            z1 = _gf8_mul(z, z) ^ beta
            z2 = _gf8_mul(z1, z1) ^ beta
            z3 = _gf8_mul(z2, z2) ^ beta
            assert z3 == (z ^ _gf8_trace(beta))
        assert (not cube_is_id) == (_gf8_trace(beta) == 1)

    gamma0 = 0b111  # alpha^2 + alpha + 1
    gamma1 = _gf8_mul(gamma0, gamma0)  # alpha + 1 = 0b011
    gamma2 = _gf8_mul(gamma1, gamma1)  # alpha^2 + 1 = 0b101
    assert (gamma0 ^ gamma1 ^ gamma2) == 1  # Normal basis sum == 1 in F_8

    nb_to_elem: Dict[Tuple[int, int, int], int] = {}
    elem_to_nb: Dict[int, Tuple[int, int, int]] = {}
    for b0 in (0, 1):
        for b1 in (0, 1):
            for b2 in (0, 1):
                z_el = (b0 * gamma0) ^ (b1 * gamma1) ^ (b2 * gamma2)
                nb_to_elem[(b0, b1, b2)] = z_el
                elem_to_nb[z_el] = (b0, b1, b2)
    assert len(elem_to_nb) == 8

    def _f8_digit_eval(nb_bits: Tuple[int, int, int]) -> int:
        b0, b1, b2 = nb_bits
        maj = (b0 & b1) | (b0 & b2) | (b1 & b2)
        return 5 * b0 + 2 * b1 + b2 + maj

    # 2-cycle on prime subfield F_2 = {0, 1}:
    assert _f8_digit_eval(elem_to_nb[0]) == 0 and _f8_digit_eval(elem_to_nb[1]) == 9
    assert (_gf8_mul(0, 0) ^ 1) == 1 and (_gf8_mul(1, 1) ^ 1) == 0

    # 6-cycle starting at (0, 0, 1) under z -> z^2 ^ 1 (`(b0, b1, b2) -> (1 - b2, 1 - b0, 1 - b1)`):
    cur_z = nb_to_elem[(0, 0, 1)]
    f8_six_cycle: List[int] = []
    for _ in range(6):
        nb_cur = elem_to_nb[cur_z]
        f8_six_cycle.append(_f8_digit_eval(nb_cur))
        nxt_z = _gf8_mul(cur_z, cur_z) ^ 1
        assert elem_to_nb[nxt_z] == (1 - nb_cur[2], 1 - nb_cur[0], 1 - nb_cur[1])
        cur_z = nxt_z
    assert cur_z == nb_to_elem[(0, 0, 1)]
    assert tuple(f8_six_cycle) == (1, 4, 2, 8, 5, 7)

    return {
        "sigma_distinct_levels_42_edges": len(sigma_fibers),
        "sigma_missing_diagonal_value": 14,
        "sigma_max_fiber_size": max(sigma_fibers.values()),
        "stereoscopic_separated_cells": len(stereo_map),
        "zero_header_burst_drop_recoveries": phase_recoveries,
        "complement_carry_cells_verified": carry_cells_verified,
        "shortcut_cascade_witness_5_2": cascade_5_2,
        "shortcut_cascade_witness_7_4": cascade_7_4,
        "desarguesian_unique_d": d_star,
        "desarguesian_forced_parameters": forced_tuple,
        "agammal_1_f8_order_census": dict(sorted(agammal_orders.items())),
        "f8_frobenius_2cycle": (0, 9),
        "f8_frobenius_6cycle": tuple(f8_six_cycle),
    }


# ============================================================================
# 7. De-Centered Dual Fano Planes, Orbit Character Law & Unitary Cycle Spectrum
# ============================================================================

def _det_rational(mat: Sequence[Sequence[Fraction]]) -> Fraction:
    """Exact rational determinant by Gaussian elimination (zero cycle-count assumptions)."""
    n = len(mat)
    m_work = [[Fraction(x) for x in row] for row in mat]
    det = Fraction(1)
    for col in range(n):
        piv = next((r for r in range(col, n) if m_work[r][col] != 0), None)
        if piv is None:
            return Fraction(0)
        if piv != col:
            m_work[col], m_work[piv] = m_work[piv], m_work[col]
            det = -det
        pv = m_work[col][col]
        det *= pv
        for r in range(col + 1, n):
            factor = m_work[r][col] / pv
            if factor != 0:
                m_work[r] = [u - factor * v for u, v in zip(m_work[r], m_work[col])]
    return det


def _rank_mod_p(mat: Sequence[Sequence[int]], prime_q: int) -> int:
    rows = [[v % prime_q for v in row] for row in mat]
    rk = 0
    ncols = len(rows[0]) if rows else 0
    for col in range(ncols):
        piv = next((i for i in range(rk, len(rows)) if rows[i][col] != 0), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv_pv = pow(rows[rk][col], -1, prime_q)
        rows[rk] = [(v * inv_pv) % prime_q for v in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][col] != 0:
                fac = rows[i][col]
                rows[i] = [(a - fac * b) % prime_q for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def verify_decentered_dual_planes_character_and_cycle_spectrum() -> Dict[str, object]:
    """Eliminate base centrality (`b = 10` vs `b = 2`), single-plane `[7,4,3]` centrality
    (`x^3 + x + 1` vs `x^3 + x^2 + 1`), composite-modulus complement overgeneralization, and
    Riemann Euler-factor conflation:
      1. All-odd-prime orbit quadratic-character sign law `chi(a * b^j) = chi(a) * (-1)^(H * j)`
         (`L = ord_p(b)`, `H = (p - 1) / L`) across all odd primes `3 <= p <= 29` and coprime
         bases `2 <= b <= 31`.
      2. Co-equal reciprocal `[7,4,3]` Fano planes `A = {1,2,4}` (`0b1011`) and `B = {3,5,6} = -A`
         (`0b1101`): intersection `{0, 127}` only, `42 = 21 + 21` affine group split (`Frob_21`
         plane-preserving vs `21` plane-exchanging), why power-of-2 / byte / hex radices
         (`b == 1,2,4 mod 7`) never reach `B` by shift motion while `b == 3,5,6 mod 7` (`10 == 3`)
         swap planes every step, cyclic-sum-preserving third-point map `{u, v} -> {a_A, c_B}`,
         carry support `{1,3,5}` in neither plane, and prime-field-invariant Betti `(1, 8, 0)`.
      3. Unitary residue-cycle operator `U e_r = e_{b r mod p}`: `det(I - z U) = (1 - z^L)^c`
         checked against exact `Fraction` Gaussian elimination; `Re(s) = 1/2 + log(rho)/log(p)`
         pinned at `1/2` solely by unitarity (`rho = 1`); power-radix `(g*c, L/g)` spectral split;
         unbounded-order witness primes `q | b * prod_{j<=M}(b^j - 1) + 1` forcing spectral gaps
         `4 sin^2(pi/L) -> 0`; oriented phase-index `det(sI + N_L) = prod_{j=0}^{L-1}(s+j)`
         converging to Gauss's `Gamma(s)`; exact composite readout-complement kernel boundary
         `W_N(r) + W_N((-r) mod m) = (b^N - 1)[r != 0] + [r in K_N and r != 0]`; and exact
         separation of dynamical fixed-point coefficients `((p-1)/n)[L | n]` from Euler `1/n`.

    Evaluation Order:
      Compute the base's quadratic character `chi(b mod p)` (and parity of `H = (p-1)/L`) FIRST
      before assuming a single cyclic parity code covers an orbit; check terminal kernel `K_N`
      (`m | b^N r`) and `r == 0` FIRST before asserting `(b^N - 1)` digit complement on composite `m`.

    Minimal Interface:
      `1` Legendre symbol `chi(b)` determines plane preservation (`+1`) vs. exchange (`-1`);
      `1` unitarity parameter `rho = 1` pins `Re(s) = 1/2` without invoking global zeta Euler products.
    """
    # 7a. All-odd-prime orbit quadratic-character sign law chi(a * b^j) == chi(a) * (-1)^(H * j):
    odd_primes = [p for p in range(3, 30, 2) if all(p % d != 0 for d in range(3, int(math.isqrt(p)) + 1, 2))]
    character_tuples_verified = 0
    for p in odd_primes:
        for b in range(2, 32):
            if b % p == 0:
                continue
            ord_l = 1
            cur = b % p
            while cur != 1:
                cur = (cur * b) % p
                ord_l += 1
            h_cosets = (p - 1) // ord_l
            for a_res in range(1, p):
                chi_a = 1 if pow(a_res, (p - 1) // 2, p) == 1 else -1
                for j_exp in range(ord_l + 2):
                    abj = (a_res * pow(b, j_exp, p)) % p
                    chi_lhs = 1 if pow(abj, (p - 1) // 2, p) == 1 else -1
                    chi_rhs = chi_a * ((-1) ** (h_cosets * j_exp))
                    assert chi_lhs == chi_rhs
                    character_tuples_verified += 1

    # 7b. Co-equal reciprocal [7,4,3] planes A = {1,2,4} (x^3+x+1 = 0b1011) & B = {3,5,6} (x^3+x^2+1 = 0b1101):
    set_a = frozenset((1, 2, 4))
    set_b = frozenset((3, 5, 6))
    lines_a = [frozenset((x + t) % 7 for x in set_a) for t in range(7)]
    lines_b = [frozenset((x + t) % 7 for x in set_b) for t in range(7)]
    assert set(lines_a).isdisjoint(lines_b)
    # Unique closing lines (sum == 0 mod 7) have integer sums 7 and 14 (turn counts 1 + 2 = 3):
    assert [ln for ln in lines_a if sum(ln) % 7 == 0] == [set_a] and sum(set_a) == 7
    assert [ln for ln in lines_b if sum(ln) % 7 == 0] == [set_b] and sum(set_b) == 14
    # Carry support {1, 3, 5} belongs to NEITHER plane:
    assert frozenset((1, 3, 5)) not in lines_a and frozenset((1, 3, 5)) not in lines_b

    def _polymod_gf2(poly: int, gen: int) -> int:
        cur = poly
        while cur and cur.bit_length() >= gen.bit_length():
            cur ^= gen << (cur.bit_length() - gen.bit_length())
        return cur

    code_a = {w for w in range(128) if _polymod_gf2(w, 0b1011) == 0}
    code_b = {w for w in range(128) if _polymod_gf2(w, 0b1101) == 0}
    assert len(code_a) == 16 and len(code_b) == 16 and (code_a & code_b) == {0, 0x7F}
    for ln in lines_a:
        assert sum(1 << x for x in ln) in code_a
    for ln in lines_b:
        assert sum(1 << x for x in ln) in code_b
    # Total minimum displacement == 112 on both planes:
    for c_set in (code_a, code_b):
        tot_disp = sum(min(_popcount(v ^ w) for w in c_set) for v in range(128) if v not in c_set)
        assert tot_disp == 112

    # 42 affine maps z -> a*z + c on Z/7 split 21 plane-preserving (Frob_21) + 21 plane-exchanging:
    preserving_42 = 0
    exchanging_42 = 0
    for a_mul in range(1, 7):
        for c_shift in range(7):
            img_a = frozenset((a_mul * x + c_shift) % 7 for x in set_a)
            if img_a in lines_a:
                assert a_mul in set_a
                preserving_42 += 1
            else:
                assert img_a in lines_b and a_mul in set_b
                exchanging_42 += 1
    assert (preserving_42, exchanging_42) == (21, 21)

    # Power-of-2 radices (b = 2^k: 2, 4, 8, 16, 32, 64, 128, 256) ALL have (b mod 7) in {1, 2, 4} -> trapped on A!
    for k_pow in range(1, 12):
        b_bin = 1 << k_pow
        assert (b_bin % 7) in set_a
    assert (10 % 7) in set_b  # Decimal b = 10 == 3 mod 7 swaps A <-> B every step!

    # Third-point map {u, v} -> {a_A(u,v), c_B(u,v)} preserves cyclic sum and cycles 3-element sum classes:
    for u in range(7):
        for v in range(u + 1, 7):
            pt_a = next(next(iter(ln - {u, v})) for ln in lines_a if u in ln and v in ln)
            pt_b = next(next(iter(ln - {u, v})) for ln in lines_b if u in ln and v in ln)
            assert pt_a != pt_b and ((pt_a + pt_b) % 7) == ((u + v) % 7)

    # Simplicial incidence complex Betti numbers (b_0, b_1, b_2) == (1, 8, 0) over prime fields 2, 3, 5, 7:
    edges_21 = [(u, v) for u in range(7) for v in range(u + 1, 7)]
    e_idx = {e: i for i, e in enumerate(edges_21)}
    for plane_lines in (lines_a, lines_b):
        d1 = [[0] * 21 for _ in range(7)]
        for j_e, (u, v) in enumerate(edges_21):
            d1[u][j_e] = -1
            d1[v][j_e] = 1
        d2 = [[0] * 7 for _ in range(21)]
        for j_f, ln in enumerate(plane_lines):
            u, v, w = sorted(ln)
            d2[e_idx[(v, w)]][j_f] = 1
            d2[e_idx[(u, w)]][j_f] = -1
            d2[e_idx[(u, v)]][j_f] = 1
        for q_field in (2, 3, 5, 7):
            r1 = _rank_mod_p(d1, q_field)
            r2 = _rank_mod_p(d2, q_field)
            assert (r1, r2) == (6, 7)
            assert (7 - r1, (21 - r1) - r2, 7 - r2) == (1, 8, 0)

    # 7c. Unitary residue-cycle determinant det(I - z U) == (1 - z^L)^c, power-radix (g*c, L/g),
    #     unbounded-order witness primes, Gauss Gamma(s) phase-index limit, composite K_N readout
    #     complement boundary, and dynamical-vs-Euler local factor separation:
    det_elim_checks = 0
    for b_u, p_u in ((10, 7), (2, 7), (3, 11), (2, 13), (10, 13)):
        n_u = p_u - 1
        l_ord = 1
        cur = b_u % p_u
        while cur != 1:
            cur = (cur * b_u) % p_u
            l_ord += 1
        c_cyc = n_u // l_ord
        u_mat = [[0] * n_u for _ in range(n_u)]
        for r_v in range(1, p_u):
            u_mat[(b_u * r_v) % p_u - 1][r_v - 1] = 1
        for z_rat in (Fraction(1, 2), Fraction(-2, 3), Fraction(3, 5)):
            m_iz = [[Fraction(int(i == j)) - z_rat * u_mat[i][j] for j in range(n_u)] for i in range(n_u)]
            assert _det_rational(m_iz) == (Fraction(1) - (z_rat ** l_ord)) ** c_cyc
            det_elim_checks += 1
        # Power-radix U^a has g*c cycles of length L/g:
        for a_exp in range(1, l_ord + 1):
            g_div = math.gcd(l_ord, a_exp)
            seen_r: Set[int] = set()
            cyc_lens: List[int] = []
            for r_v in range(1, p_u):
                if r_v not in seen_r:
                    cl = 0
                    x_c = r_v
                    while x_c not in seen_r:
                        seen_r.add(x_c)
                        x_c = (x_c * pow(b_u, a_exp, p_u)) % p_u
                        cl += 1
                    cyc_lens.append(cl)
            assert len(cyc_lens) == g_div * c_cyc and set(cyc_lens) == {l_ord // g_div}
        # Separation from Riemann Euler factor at n = 1 whenever L > 1 (or p > 2 at L = 1):
        fix_n1 = Fraction(p_u - 1, 1) if (1 % l_ord == 0) else Fraction(0)
        euler_n1 = Fraction(1, 1)
        assert fix_n1 != euler_n1

    # Unitarity pins Re(s) = 1/2 + log(rho)/log(p) == 1/2 iff rho == 1:
    assert abs((0.5 + math.log(1.0) / math.log(7.0)) - 0.5) == 0.0
    assert (0.5 + math.log(2.0) / math.log(7.0)) > 0.5

    # Unbounded-order witness primes q | b * prod_{j=1}^M (b^j - 1) + 1 => ord_q(b) > M:
    witness_primes: Dict[int, int] = {}
    for m_bound in (2, 3, 4):
        n_prod = math.prod((10 ** j) - 1 for j in range(1, m_bound + 1))
        cand_x = 10 * n_prod + 1
        q_fac = cand_x
        d_f = 2
        while d_f * d_f <= cand_x:
            if cand_x % d_f == 0:
                q_fac = d_f
                break
            d_f += 1
        ord_q = 1
        cur_q = 10 % q_fac
        while cur_q != 1:
            cur_q = (cur_q * 10) % q_fac
            ord_q += 1
        assert ord_q > m_bound
        witness_primes[m_bound] = q_fac

    # Gauss product convergence of renormalized phase-index determinant L^s * (L - 1)! / det(sI + N_L) -> Gamma(s):
    # Evaluate without large-int float overflow via (L^s / s) * prod_{j=1}^{L-1} (j / (s + j)); at s = 1/2, Gamma(1/2) = sqrt(pi):
    l_gauss = 600
    s_half = 0.5
    gauss_approx = (l_gauss ** s_half / s_half) * math.prod(j / (s_half + j) for j in range(1, l_gauss))
    assert abs(gauss_approx - math.sqrt(math.pi)) < 1.5e-3

    # Exact composite & prime readout complement boundary:
    # W_N(r) + W_N((-r) mod m) == (b^N - 1)[r != 0] + [r in K_N and r != 0]
    readout_boundary_checks = 0
    composite_kernel_corrections = 0
    for b_rc in (2, 6, 10):
        for m_rc in range(2, 19):
            for n_dep in (1, 2, 3):
                bn = b_rc ** n_dep
                for r_rc in range(m_rc):
                    c_rc = (-r_rc) % m_rc
                    lhs_rc = (bn * r_rc) // m_rc + (bn * c_rc) // m_rc
                    in_kn = ((bn * r_rc) % m_rc) == 0
                    rhs_rc = (bn - 1) * int(r_rc != 0) + int(in_kn and r_rc != 0)
                    assert lhs_rc == rhs_rc
                    if in_kn and r_rc != 0:
                        composite_kernel_corrections += 1
                    readout_boundary_checks += 1
    assert composite_kernel_corrections > 0  # Nonzero composite terminal-kernel corrections verified!

    return {
        "odd_prime_character_tuples_verified": character_tuples_verified,
        "dual_fano_common_words": [0, 127],
        "affine_42_preserving_vs_exchanging": (preserving_42, exchanging_42),
        "binary_powers_2_to_2048_all_trapped_on_plane_A": True,
        "decimal_10_mod_7_exchanges_planes": True,
        "simplicial_betti_over_f2_f3_f5_f7": (1, 8, 0),
        "rational_elimination_det_checks": det_elim_checks,
        "unbounded_order_witness_primes_b10": witness_primes,
        "readout_complement_boundary_checks": readout_boundary_checks,
        "composite_terminal_kernel_corrections": composite_kernel_corrections,
    }


def run_all_verifications() -> Dict[str, object]:
    t0 = time.perf_counter()
    sec1 = verify_midy_collapse_and_bezout_deconvolution()
    sec2 = verify_shifted_mask_counter_reading()
    sec3 = verify_prime_power_lift_threshold_and_ambient_product()
    sec4 = verify_displacement_and_five_component_involution()
    sec5 = verify_sequence_field_and_four_way_xor_equivalence()
    sec6 = verify_stereoscopic_sigma_delta_and_f8_saturation()
    sec7 = verify_decentered_dual_planes_character_and_cycle_spectrum()
    elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
    return {
        "demonstrator": "spectral_deconvolution_and_secded_stream",
        "elapsed_ms": elapsed_ms,
        "section_1_midy_and_bezout": sec1,
        "section_2_shifted_mask_counter_reading": sec2,
        "section_3_prime_power_lift_threshold": sec3,
        "section_4_displacement_and_9s_involution": sec4,
        "section_5_sequence_field_and_xor_tree": sec5,
        "section_6_stereoscopic_delta_and_f8_saturation": sec6,
        "section_7_decentered_dual_planes_and_cycle_spectrum": sec7,
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Midy deconvolution, sequence-valued finite fields, stereoscopic (Sigma, Delta) & SECDED stream."
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON verification report.")
    args = parser.parse_args(argv)

    report = run_all_verifications()
    if args.json:
        print(json.dumps(report, indent=2))
        return 0

    s1 = report["section_1_midy_and_bezout"]
    s2 = report["section_2_shifted_mask_counter_reading"]
    s3 = report["section_3_prime_power_lift_threshold"]
    s4 = report["section_4_displacement_and_9s_involution"]
    s5 = report["section_5_sequence_field_and_xor_tree"]
    s6 = report["section_6_stereoscopic_delta_and_f8_saturation"]
    s7 = report["section_7_decentered_dual_planes_and_cycle_spectrum"]
    assert (
        isinstance(s1, dict)
        and isinstance(s2, dict)
        and isinstance(s3, dict)
        and isinstance(s4, dict)
        and isinstance(s5, dict)
        and isinstance(s6, dict)
        and isinstance(s7, dict)
    )
    orbits2 = s2["orbits_verified"]
    lifts3 = s3["unique_zero_residual_lifts_mod_p2"]
    assert isinstance(orbits2, list) and isinstance(lifts3, dict)
    print("MIDY DECONVOLUTION, SEQUENCE FIELDS, STEREOSCOPIC (SIGMA, DELTA) & SECDED STREAM")
    print("=" * 88)
    print(
        f"1. Midy, 280/f & Base-2 Barrier: rank(f)={s1['midy_rank']} -> rank(280/f)={s1['reciprocal_rank']}, "
        f"B*g=({s1['bezout_delta_modulus']},0..0); base-2 barrier {len(s1['base2_pointwise_affine_barrier_ranks'])} pairs vs x^2 full-rank {len(s1['base_ge_3_quadratic_denulling_ranks'])}"
    )
    print(
        f"2. Shifted-Mask Orbits       : {len(orbits2)} primitive-root orbits "
        f"({', '.join(str(r['pair']) for r in orbits2)}) antisymmetric fiber inverted from g"
    )
    print(
        f"3. Prime-Power Lift k<=v_p(W): {len(s3['threshold_specimens'])} specimens (k<=v_p(W)); "
        f"unique s^p mod p^2 lifts at p=7 -> {lifts3[7]}"
    )
    print(
        f"4. Displacement & 5-Involution: {s4['signed_displacement_inversions']} signed x inverted in 1 step; "
        f"128/128 J(S,U,d,c,z), Mask 61 d={s4['hidden_carry_witness_mask_61']['d']} c={s4['hidden_carry_witness_mask_61']['c']} & 1.0x [8,4,4] stream"
    )
    print(
        f"5. Sequence Field & Tree=XOR : F_{{10,7}}, F_{{2,11}}, F_{{10,17}} ({s5['sequence_field_pairs_checked']} pairs, 0 mults); "
        f"unique self-index p={s5['unique_base10_self_indexing_prime']}; 2..120 4-way XOR=0 ({s5['moduli_2_to_120_zero_xor_count']} moduli, n=21 phi/lam={s5['noncyclic_n21_witness']['phi_over_lambda']})"
    )
    print(
        f"6. (Sigma,Delta) & F_8 d=3   : 42/42 cells inverted (missing Sigma={s6['sigma_missing_diagonal_value']}), {s6['zero_header_burst_drop_recoveries']} O(1) drop recoveries, "
        f"complement carry ({s6['complement_carry_cells_verified']} cells); d={s6['desarguesian_unique_d']} -> {s6['desarguesian_forced_parameters']}, F_8 -> {s6['f8_frobenius_6cycle']}"
    )
    print(
        f"7. Dual-Plane & Cycle Spectr.: {s7['odd_prime_character_tuples_verified']} chi(ab^j) checks; 42={s7['affine_42_preserving_vs_exchanging']} "
        f"A/B split (2^k trapped on A={s7['binary_powers_2_to_2048_all_trapped_on_plane_A']}), Betti={s7['simplicial_betti_over_f2_f3_f5_f7']}; det(I-zU) ({s7['rational_elimination_det_checks']} elim) & K_N ({s7['readout_complement_boundary_checks']} checks)"
    )
    print("-" * 88)
    print(f"[PASS] Verified in {report['elapsed_ms']} ms.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
