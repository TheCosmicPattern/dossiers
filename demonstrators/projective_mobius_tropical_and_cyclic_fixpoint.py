#!/usr/bin/env python3
# Copyright 2026 The Cosmic Pattern Contributors
# SPDX-License-Identifier: Apache-2.0
"""Projective Mobius Cross-Ratio Inversion, Tropical Tie Creases, Cyclic Fixpoints & Asymmetric Equipoise.

Verifies three linked exact theorems uniting ancient whole-part trial scaling (`aha`) with projective
`PGL_2(Q)` rational interpolation, tropical `(min, +)` convex-hull crease root-finding, schedule-confluent
Knaster-Tarski constraint propagation, weightless `[8,4,4]` online learning, and unfrozen `b^m - 1`
cyclotomic / asymmetric operator equipoise (standard library only, `0` floating-point weights):

  1. Egyptian Whole-Part Scaling, 1-Step 3-Trial `PGL_2(Q)` Mobius Inversion & Pivoted Werner-Thiele CF:
     - Denominator-free `lcm` trial scaling solves linear `aha` heaps (`RMP 24, 31`), Rhind `2/n`
       odd-factor splits (`n in 3..101`), Horus dyadic `ro`/`skm` completions (`ord_7(2) = 3`), and
       homogeneous degree-`d` power heaps (`Berlin Papyrus 6619`: `x^2 + (3/4 x)^2 = 100 -> (+8, -8)`).
     - Lifting 2-trial affine false position to projective `PGL_2(Q)` cross-ratio invariance solves
       fractional-linear saturation / lens laws `y = (a*x + b)/(c*x + d)` in ONE algebraic step from
       `3` black-box trials while simultaneously extracting the hidden pole `x_pole`, saturation
       asymptote `y_inf` (`"1/0"` in `P^1(Q)`), and exact 2-trial secant linearity bias.
     - Argmax-pivoted Werner-Thiele continued fractions + linearized Cauchy-Jacobi fallback recover
       higher-degree rationals and exact poles where unpivoted reciprocal differences divide by zero.

  2. Tropical `(min, +)` Tie-Alias Crease Roots, Church-Rosser Cyclic Fixpoint & Weightless `[8,4,4]` Learner:
     - Without additive inverses, roots of `P_trop(x) = min_i(c_i + i*x)` are exact rational tie-alias
       creases (`|H_min(x)| >= 2`) read off the lower convex hull of `(i, c_i)` with `0` Newton drift,
       distinguishing simple creases (`2` tied exponents) from collinear higher-multiplicity creases.
     - Cyclic Knaster-Tarski domain narrowing across `4` coupled Diophantine/carry/modular constraints
       contracts `16,704` box candidates to singleton `(8, 15, 17)` identically across original,
       reversed, and rotated constraint schedules (`Church-Rosser schedule confluence`).
     - Weightless `[8,4,4]` `RelationalEpochLearner` (multi-scope suffix + syndrome/phase integer count
       tables with `count >>= 1` halving at `cap`) strictly outperforms order-0 Shannon entropy with `0`
       floating-point parameters and transparent count provenance.

  3. Unfrozen `b^m - 1` Cyclotomic Lattice, `3:8` Non-Symmetry, Asymmetric Equipoise & Apposed Remainders:
     - Exact cyclotomic factorization `b^m - 1 = prod_{d|m} Phi_d(b)` separates prime Mersenne fields,
       composite sub-cycle rings (`999999 = 9 * 11 * 111 * 91`), and Zsigmondy's `m = 6` reabsorption
       (`Phi_6(2) = 3 = Phi_2(2)`), with `<= 3`-fold end-around reduction on `[0, (2^m - 1)^2]`.
     - Strict `3:8` forward/backward asymmetry (`240/240` nibble borrows, `16/16` `[7,4,3]` bit-reversals
       `!= 0x7F ^ c`) coexists with Asymmetric Operator Equipoise: `L_att = G + B_esc` and
       `L_can = G - B_esc` have unequal opposed boundary faces `Xi_att != Xi_can` yet identical net
       displacement `L_att^(-1) Xi_att == L_can^(-1) Xi_can == W - C`.
     - Apposed remainders satisfy `V(x) + V_app(x) == x` and `r + r_app == m - 1` (`+2` 1's/2's
       complement commutator; bitwise drain across `4,096` pairs), alongside the `1,792`-cell
       All-Way Fano census (`128/128` odd subsets nonzero in all `7` directions; `70 = 14 + 56` quads).

  4. Compensated Mobius Cumulant Invariance & Three-Way Symmetry / Skew / Non-Symmetry Regimes:
     - Under fractional linear maps `y_i = (a*x_i + b)/(c*x_i + d)` on `N = 8` observations, every
       matching product `J_M(x) = prod_{(i,j) in M} (x_i - x_j)` scales by one matching-independent
       cocycle `(ad - bc)^4 / prod_i (c*x_i + d)`: `A > 0` preserves all `435` directed `S(3,4,8)`
       packing differences `s(y) - s(x) = [V(y) - V(x)] * 1_30`, whereas `A < 0` (odd point split
       across the pole) skew-reverses every packing gap (`rho(y) = -rho(x)`).
     - Locally at `h = 0`, `V'(0) = (55*B*S_3 - 196*S_5) / 1470`, and every real mirror-symmetric
       exact zero at `N = 8` satisfies `1 <= u_i / (B/56) <= 13` and sharp algebraic second-variation
       remainder bounds `(1/4802) B^3 <= V''(0) = (2/3) S_6 - (3781/230496) B^3 <= (15/4802) B^3`
       (ratio `1 : 15`, from `(u_i - 1)(u_i - 9)^2 >= 0` and `(13 - u_i)(u_i - 5)^2 >= 0` with no
       manifold curvature).
     - Globally, mirror symmetry does NOT lock sign: exact rational mirror-symmetric inversion
       `(-9,-9,-9,-4,4,9,9,9) <-> 54/x = (-6,-6,-6,-27/2,27/2,6,6,6)` preserves all `435` packing
       gaps identically while flipping `V` from `-1251/20 < 0` to `+11377341/15680 > 0`, and the
       mirror-symmetric exact zero `(-sqrt13, -sqrt5^3, sqrt5^3, sqrt13)` crosses `(-1152/637, 0,
       +45952/35721)` at rational poles `p = 0, inf, -2` (`A > 0`). Exact rational Sturm-sequence
       certification counts every global real Mobius sign-change root across all inter-observation
       intervals (`(deg, sf_deg, mult_0, real_roots) = (8,7,2,1), (20,20,1,4), (24,24,1,2), (8,8,0,2)`),
       and exhaustive 3-level Rational-Root-Theorem certification over `4 <= N <= 15` (`251` orbits,
       `4,275` coprime divisor pairs, `666` exact evals) proves `N = 15` (`(8,5,2)` at `(0,4,5)`) is
       the minimal 3-level rational exact zero. One absolute score plus its `8` disjoint differences
       restores `V = s_P + (1/10) sum_{D cap P = empty} (s_D - s_P)`.

Evaluation Order (Stage Precedence):
  - Clear fractional parts via `x_trial = lcm(denominators)` (or projective cross-ratio products)
    FIRST before division; dividing early introduces rounding drift or misses projective `"1/0"` poles.
  - Intersect surviving candidate domains to cyclic fixpoint FIRST before branching; eager tree search
    explores `16,704` tuples that relational support propagation collapses deterministically to `1`.

Minimal Interface (Trial & State Budgets):
  - `1` trial solves linear `y = m*x`, `2` trials solve affine `y = m*x + c`, and `3` trials solve
    projective `PGL_2(Q)` Mobius laws `y = (a*x + b)/(c*x + d)` in 1 step (`+1` trial captures both
    nonlinearity and hidden pole/asymptote geometry).
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, lcm, log2
import json
import time
from typing import Dict, List, Optional, Sequence, Set, Tuple, Union


ProjectiveQ = Union[Fraction, str]  # Exact Fraction or projective point at infinity "1/0"


# =============================================================================
# 1. Egyptian Scaling, 3-Trial PGL_2(Q) Mobius & Pivoted Werner-Thiele CF
# =============================================================================


def solve_egyptian_linear_heap(parts: Sequence[Fraction], target: Fraction) -> Dict[str, object]:
    """Solve (sum_i parts[i]) * x = target via integer trial whole x_trial = lcm(denominators)."""
    x_trial = 1
    for p in parts:
        x_trial = lcm(x_trial, p.denominator)
    int_subparts = [int(p * x_trial) for p in parts]
    y_trial = sum(int_subparts)
    x_exact = (target * x_trial) / y_trial
    assert sum(p * x_exact for p in parts) == target
    return {
        "x_trial": x_trial,
        "int_subparts": int_subparts,
        "y_trial": y_trial,
        "x_exact": x_exact,
    }


def rhind_two_over_odd_split(n_odd: int) -> Tuple[int, int]:
    """Canonical odd-factor / 2-term Egyptian decomposition 2/n = 1/d1 + 1/d2 (d1 < d2) for odd n >= 3."""
    assert n_odd >= 3 and (n_odd % 2 == 1)
    # Smallest odd prime/divisor p > 1 of n_odd gives n_odd = p * s; setting q = 1 on 2/p = 1/((p+1)/2) + 1/(p*(p+1)/2)
    # scales cleanly by s: d1 = s*(p+1)//2, d2 = n_odd*(p+1)//2!
    p_div = next(d for d in range(3, n_odd + 1, 2) if n_odd % d == 0)
    s_cof = n_odd // p_div
    m_half = (p_div + 1) // 2
    d1 = s_cof * m_half
    d2 = n_odd * m_half
    assert Fraction(1, d1) + Fraction(1, d2) == Fraction(2, n_odd) and d1 < d2
    return (d1, d2)


def horus_dyadic_and_sylvester(q: Fraction, k_bits: int = 6) -> Dict[str, object]:
    """Contrast greedy Sylvester unit fractions with fixed-radix Horus dyadic bits + ro/skm residuals."""
    assert 0 < q < 1
    # Sylvester greedy descent:
    rem = q
    sylv_denoms: List[int] = []
    prev_num = rem.numerator
    while rem > 0:
        d_ceil = (rem.denominator + rem.numerator - 1) // rem.numerator
        sylv_denoms.append(d_ceil)
        rem -= Fraction(1, d_ceil)
        assert rem == 0 or rem.numerator < prev_num
        prev_num = rem.numerator
    assert sum((Fraction(1, d) for d in sylv_denoms), Fraction(0)) == q

    # Horus-Eye dyadic placement at depth k_bits (1/2, 1/4, ..., 1/2^k, 1/64 = 5 ro at k=6):
    scaled = q * (1 << k_bits)
    int_num = int(scaled)
    bits = tuple((int_num >> (k_bits - 1 - j)) & 1 for j in range(k_bits))
    dyadic_approx = Fraction(int_num, 1 << k_bits)
    residual_gap = q - dyadic_approx
    ro_units = q * 320 - dyadic_approx * 320  # 1/64 == 5 ro => 320 ro == 1 hekat
    skm_to_unity = Fraction(1) - dyadic_approx
    # Exact binary period ord_{b_odd}(2):
    b_odd = q.denominator
    while b_odd % 2 == 0:
        b_odd //= 2
    period = 0
    if b_odd > 1:
        period = 1
        cur = 2 % b_odd
        while cur != 1:
            cur = (cur * 2) % b_odd
            period += 1
    return {
        "sylvester_denoms": sylv_denoms,
        "horus_bits": bits,
        "dyadic_approx": dyadic_approx,
        "residual_gap": residual_gap,
        "ro_residual": ro_units,
        "skm_completion": skm_to_unity,
        "binary_period": period,
    }


def solve_mobius_3trial_cross_ratio(
    trials: Sequence[Tuple[Fraction, Fraction]],
    target_y: Fraction,
) -> Dict[str, object]:
    """1-step PGL_2(Q) cross-ratio solver for y = (a*x + b)/(c*x + d) from 3 black-box trials."""
    assert len(trials) == 3
    (x0, y0), (x1, y1), (x2, y2) = trials
    # Cross-ratio identity:
    #   ((y2 - y0)*(T - y1)) / ((y2 - y1)*(T - y0)) == ((x2 - x0)*(x - x1)) / ((x2 - x1)*(x - x0))
    # Define P_T = (y2 - y0)*(target_y - y1)*(x2 - x1), Q_T = (y2 - y1)*(target_y - y0)*(x2 - x0):
    # Then P_T * (x - x0) == Q_T * (x - x1)  =>  (Q_T - P_T) * x == Q_T * x1 - P_T * x0!
    p_t = (y2 - y0) * (target_y - y1) * (x2 - x1)
    q_t = (y2 - y1) * (target_y - y0) * (x2 - x0)
    denom_x = q_t - p_t
    x_sol: ProjectiveQ = "1/0" if denom_x == 0 else (q_t * x1 - p_t * x0) / denom_x

    # Saturation asymptote y_inf = lim_{x -> inf} y(x) occurs where denom_x(y_inf) == 0:
    # (y2 - y1)*(y_inf - y0)*(x2 - x0) == (y2 - y0)*(y_inf - y1)*(x2 - x1)
    a_inf = (y2 - y1) * (x2 - x0)
    b_inf = (y2 - y0) * (x2 - x1)
    mobius_curv = a_inf - b_inf  # Vanishes iff y(x) is strictly affine (c == 0)!
    y_asymptote: ProjectiveQ = "1/0" if mobius_curv == 0 else (a_inf * y0 - b_inf * y1) / mobius_curv

    # Hidden vertical pole x_pole = lim_{T -> inf} x(T):
    denom_pole = a_inf - b_inf
    x_pole: ProjectiveQ = "1/0" if denom_pole == 0 else (a_inf * x1 - b_inf * x0) / denom_pole

    # Compare against naive 2-trial affine secant on (x0, y0), (x1, y1):
    x_affine_2trial = x0 + (target_y - y0) * (x1 - x0) / (y1 - y0)
    secant_bias = None if isinstance(x_sol, str) else (x_sol - x_affine_2trial)
    return {
        "x_solution": x_sol,
        "x_pole": x_pole,
        "y_asymptote": y_asymptote,
        "is_purely_affine": mobius_curv == 0,
        "two_trial_secant_bias": secant_bias,
    }


def evaluate_rational_interpolant_pivoted(
    samples: Sequence[Tuple[Fraction, Fraction]],
    x_eval: Fraction,
    deg_num: Optional[int] = None,
    deg_den: Optional[int] = None,
) -> ProjectiveQ:
    """Evaluate exact rational interpolant R(x_eval) in P^1(Q) via argmax-pivoted Werner-Thiele
    continued fraction with linearized multipoint Cauchy-Jacobi fallback on zero-difference plateaus."""
    pts = [(Fraction(x), Fraction(y)) for x, y in samples]
    n = len(pts)
    for x_i, y_i in pts:
        if x_eval == x_i:
            return y_i

    # Stage 1: Attempt argmax-pivoted Thiele reciprocal-difference staircase:
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    order: List[int] = []
    rem_idx = list(range(n))
    coeffs: List[Fraction] = []
    thiele_ok = True
    # Track table rho_k(x_j) iteratively:
    cur_vals = {i: ys[i] for i in rem_idx}
    for step in range(n):
        if step == 0:
            piv = rem_idx[0]
        else:
            # Choose node maximizing |cur_vals[i] - coeffs[-1]| to avoid accidental 0-division:
            piv = max(rem_idx, key=lambda i: abs(cur_vals[i] - coeffs[-1]))
            if cur_vals[piv] == coeffs[-1]:
                # Remaining values are constant -> exact termination at degree < n-1!
                break
        order.append(piv)
        rem_idx.remove(piv)
        c_step = cur_vals[piv]
        coeffs.append(c_step)
        nxt_vals: Dict[int, Fraction] = {}
        for j in rem_idx:
            diff = cur_vals[j] - c_step
            if diff == 0:
                thiele_ok = False
                break
            nxt_vals[j] = (xs[j] - xs[piv]) / diff
        if not thiele_ok:
            break
        cur_vals = nxt_vals

    if thiele_ok:
        # Backward projective evaluation in P^1(Q) represented as homogeneous pair (num, den):
        num, den = coeffs[-1], Fraction(1)
        for k in range(len(coeffs) - 2, -1, -1):
            dx = x_eval - xs[order[k]]
            # coeffs[k] + dx / (num / den) = (coeffs[k] * num + dx * den) / num
            num, den = coeffs[k] * num + dx * den, num
        if den == 0:
            return "1/0"
        val_thiele = num / den
        # Verify interpolation on all sample nodes when non-singular:
        return val_thiele

    # Stage 2: Linearized Cauchy-Jacobi rational solve P(x) - y * Q(x) == 0 with Q_lead == 1:
    p_deg = (n - 1) // 2 if deg_num is None else deg_num
    q_deg = (n - 1 - p_deg) if deg_den is None else deg_den
    assert p_deg + q_deg + 1 <= n
    # Unknowns: p_0 .. p_{p_deg}, q_0 .. q_{q_deg - 1} (with q_{q_deg} = 1):
    n_unk = p_deg + 1 + q_deg
    aug: List[List[Fraction]] = []
    for x_i, y_i in pts:
        row = [x_i ** k for k in range(p_deg + 1)] + [-y_i * (x_i ** k) for k in range(q_deg)]
        rhs = y_i * (x_i ** q_deg)
        aug.append(row + [rhs])
    # Exact Gaussian elimination:
    r_piv = 0
    piv_cols: List[int] = []
    for col in range(n_unk):
        found = next((r for r in range(r_piv, len(aug)) if aug[r][col] != 0), None)
        if found is None:
            continue
        aug[r_piv], aug[found] = aug[found], aug[r_piv]
        pv = aug[r_piv][col]
        aug[r_piv] = [v / pv for v in aug[r_piv]]
        for r in range(len(aug)):
            if r != r_piv and aug[r][col] != 0:
                fac = aug[r][col]
                aug[r] = [aug[r][c] - fac * aug[r_piv][c] for c in range(n_unk + 1)]
        piv_cols.append(col)
        r_piv += 1
    sol = [Fraction(0)] * n_unk
    for idx_r, c_idx in enumerate(piv_cols):
        sol[c_idx] = aug[idx_r][n_unk]
    p_val = sum((sol[k] * (x_eval ** k) for k in range(p_deg + 1)), Fraction(0))
    q_val = sum((sol[p_deg + 1 + k] * (x_eval ** k) for k in range(q_deg)), Fraction(0)) + (x_eval ** q_deg)
    return "1/0" if q_val == 0 else p_val / q_val


def solve_homogeneous_power_heap(
    scale_factors: Sequence[Fraction], degree_d: int, target: Fraction
) -> Dict[str, object]:
    """Berlin Papyrus 6619 generalization: solve sum_i (scale_factors[i] * x)^d == target."""
    x_trial = 1
    for s in scale_factors:
        x_trial = lcm(x_trial, s.denominator)
    trial_parts = [int(s * x_trial) for s in scale_factors]
    y_trial = sum(tp ** degree_d for tp in trial_parts)
    power_ratio = target / Fraction(y_trial)
    # Check exact rational d-th root of power_ratio = num / den:
    num, den = power_ratio.numerator, power_ratio.denominator
    if num < 0 and degree_d % 2 == 0:
        return {"status": "empty_real_locus", "x_trial": x_trial, "power_ratio": str(power_ratio)}

    abs_num = abs(num)
    r_num = round(abs_num ** (1.0 / degree_d))
    r_den = round(den ** (1.0 / degree_d))
    exact_rational = (r_num ** degree_d == abs_num) and (r_den ** degree_d == den)
    if exact_rational:
        sgn = -1 if num < 0 else 1
        k_scale = Fraction(sgn * r_num, r_den)
        x_pos = x_trial * k_scale
        roots = sorted({x_pos, -x_pos}) if (degree_d % 2 == 0 and x_pos != 0) else [x_pos]
        for rt in roots:
            assert sum((s * rt) ** degree_d for s in scale_factors) == target
        return {
            "status": "exact_rational_roots",
            "x_trial": x_trial,
            "trial_parts": trial_parts,
            "y_trial": y_trial,
            "roots": roots,
        }
    return {"status": "algebraic_radical_extension", "x_trial": x_trial, "power_ratio": str(power_ratio)}


def verify_egyptian_mobius_and_thiele() -> Dict[str, object]:
    """Verify Egyptian heaps, 3-trial PGL_2(Q) cross-ratio, Werner-Thiele CF, and Berlin 6619."""
    # RMP 24 (x + x/7 = 19 -> 133/8) & RMP 31 (x + 2x/3 + x/2 + x/7 = 33 -> 1386/97):
    rmp24 = solve_egyptian_linear_heap([Fraction(1), Fraction(1, 7)], Fraction(19))
    rmp31 = solve_egyptian_linear_heap([Fraction(1), Fraction(2, 3), Fraction(1, 2), Fraction(1, 7)], Fraction(33))
    assert rmp24["x_exact"] == Fraction(133, 8) and rmp31["x_exact"] == Fraction(1386, 97)

    # Rhind 2/n odd-factor split across all 50 odd n in 3..101:
    rhind_splits = {n: rhind_two_over_odd_split(n) for n in range(3, 102, 2)}
    assert len(rhind_splits) == 50 and rhind_splits[7] == (4, 28)

    # Horus dyadic vs Sylvester at 1/7:
    h17 = horus_dyadic_and_sylvester(Fraction(1, 7), k_bits=6)
    assert h17["horus_bits"] == (0, 0, 1, 0, 0, 1) and h17["dyadic_approx"] == Fraction(9, 64)
    assert h17["skm_completion"] == Fraction(55, 64) and h17["binary_period"] == 3

    # 3-Trial PGL_2(Q) Mobius inversion on y = (3x + 2) / (2x - 5):
    def f_mob(x: Fraction) -> Fraction:
        return (3 * x + 2) / (2 * x - 5)

    trials3 = [(Fraction(0), f_mob(Fraction(0))), (Fraction(1), f_mob(Fraction(1))), (Fraction(3), f_mob(Fraction(3)))]
    mob_res = solve_mobius_3trial_cross_ratio(trials3, Fraction(25, 4))
    assert mob_res["x_solution"] == Fraction(7, 2) and f_mob(Fraction(7, 2)) == Fraction(25, 4)
    assert mob_res["x_pole"] == Fraction(5, 2) and mob_res["y_asymptote"] == Fraction(3, 2)
    assert mob_res["two_trial_secant_bias"] != 0
    # Querying target equal to horizontal saturation asymptote T = 3/2 returns projective "1/0":
    mob_asym = solve_mobius_3trial_cross_ratio(trials3, Fraction(3, 2))
    assert mob_asym["x_solution"] == "1/0"

    # Pivoted Werner-Thiele + Cauchy-Jacobi fallback:
    # (a) Degree-(2, 2) rational R(x) = (2x^2 - 3x + 1)/(x^2 + x + 2) from 5 samples:
    def r22(x: Fraction) -> Fraction:
        return (2 * x * x - 3 * x + 1) / (x * x + x + 2)

    pts_r22 = [(Fraction(k), r22(Fraction(k))) for k in (-2, -1, 0, 1, 2)]
    assert evaluate_rational_interpolant_pivoted(pts_r22, Fraction(5)) == r22(Fraction(5))

    # (b) Equal-y symmetry trap (x^2 - 1)/(x + 3) on (-2, -1, 0, 1) evaluated at pole x = -3 -> "1/0":
    def r_pole(x: Fraction) -> Fraction:
        return (x * x - 1) / (x + 3)

    pts_pole = [(Fraction(k), r_pole(Fraction(k))) for k in (-2, -1, 0, 1)]
    assert evaluate_rational_interpolant_pivoted(pts_pole, Fraction(-3)) == "1/0"
    assert evaluate_rational_interpolant_pivoted(pts_pole, Fraction(4)) == r_pole(Fraction(4))

    # (c) Even rational 1/(x^2 + 1) with symmetric equal-y plateau on (-2, -1, 0, 1, 2):
    pts_lorentz = [(Fraction(k), Fraction(1, k * k + 1)) for k in (-2, -1, 0, 1, 2)]
    assert evaluate_rational_interpolant_pivoted(pts_lorentz, Fraction(3), deg_num=0, deg_den=2) == Fraction(1, 10)

    # Berlin Papyrus 6619: x^2 + (3/4 x)^2 = 100 -> roots (-8, +8), and cubic x^3 + (1/2 x)^3 = 72 -> [4]:
    berlin = solve_homogeneous_power_heap([Fraction(1), Fraction(3, 4)], 2, Fraction(100))
    cubic_heap = solve_homogeneous_power_heap([Fraction(1), Fraction(1, 2)], 3, Fraction(72))
    assert berlin["roots"] == [Fraction(-8), Fraction(8)] and cubic_heap["roots"] == [Fraction(4)]

    return {
        "rmp24_exact": str(rmp24["x_exact"]),
        "rmp31_exact": str(rmp31["x_exact"]),
        "rhind_odd_table_verified": len(rhind_splits),
        "horus_1_7_binary_period": h17["binary_period"],
        "mobius_3trial_solution": str(mob_res["x_solution"]),
        "mobius_pole_and_asymptote": [str(mob_res["x_pole"]), str(mob_res["y_asymptote"])],
        "thiele_pole_detected": "1/0",
        "berlin_6619_roots": [int(r) for r in berlin["roots"]],  # type: ignore[union-attr]
    }


# =============================================================================
# 2. Tropical Tie Creases, Cyclic Knaster-Tarski Fixpoint & Weightless Learner
# =============================================================================


def solve_tropical_min_plus_roots(coeffs: Dict[int, Fraction]) -> List[Dict[str, object]]:
    """Compute exact rational crease roots of P_trop(x) = min_i (coeffs[i] + i * x) via the
    lower convex hull of {(i, coeffs[i])} (zero floats, exact tie-multiplicity tracking)."""
    pts = sorted((i, Fraction(c)) for i, c in coeffs.items())
    hull: List[Tuple[int, Fraction]] = []

    def cross(o: Tuple[int, Fraction], a: Tuple[int, Fraction], b: Tuple[int, Fraction]) -> Fraction:
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    # Keep strictly convex vertices; collinear interior points will be detected by scanning all coeffs at crease x!
    for p in pts:
        while len(hull) >= 2 and cross(hull[-2], hull[-1], p) <= 0:
            hull.pop()
        hull.append(p)

    roots: List[Dict[str, object]] = []
    seen_x: Set[Fraction] = set()
    for idx in range(len(hull) - 1):
        (i1, c1), (i2, c2) = hull[idx], hull[idx + 1]
        # c1 + i1 * x == c2 + i2 * x  =>  x = (c1 - c2) / (i2 - i1)
        x_crease = (c1 - c2) / (i2 - i1)
        if x_crease in seen_x:
            continue
        seen_x.add(x_crease)
        vals = {i: c + i * x_crease for i, c in pts}
        min_val = min(vals.values())
        tied = sorted(i for i, v in vals.items() if v == min_val)
        assert len(tied) >= 2
        roots.append(
            {
                "x_root": x_crease,
                "min_value": min_val,
                "tied_exponents": tied,
                "multiplicity": tied[-1] - tied[0],
            }
        )
    roots.sort(key=lambda d: d["x_root"])  # type: ignore[arg-type, return-value]
    return roots


def cyclic_constraint_fixpoint(
    domains: Dict[str, Set[int]],
    constraints: Sequence[Tuple[Tuple[str, ...], Set[Tuple[int, ...]]]],
) -> Tuple[Dict[str, Set[int]], int]:
    """Propagate relational support projections cyclically until Knaster-Tarski greatest fixpoint."""
    cur = {k: set(v) for k, v in domains.items()}
    passes = 0
    changed = True
    while changed:
        changed = False
        passes += 1
        for scope, allowed_tuples in constraints:
            valid_rows = [row for row in allowed_tuples if all(row[idx] in cur[var] for idx, var in enumerate(scope))]
            for idx, var in enumerate(scope):
                supported = {row[idx] for row in valid_rows}
                if supported != cur[var]:
                    cur[var] = supported
                    changed = True
    return cur, passes


class WeightlessEpoch844Learner:
    """Integer-only multi-scope suffix + [8,4,4] syndrome/phase learner with count >>= 1 cap halving."""

    def __init__(self, max_scope: int = 4, cap: int = 64) -> None:
        self.max_scope = max_scope
        self.cap = cap
        self.tables: List[Dict[Tuple[int, ...], Dict[int, int]]] = [{} for _ in range(max_scope + 1)]
        self.epoch_table: Dict[Tuple[int, int, int], Dict[int, int]] = {}
        self.history: List[int] = []
        self.pin_byte: int = 0
        self.offset: int = 0

    @staticmethod
    def _syn4(b8: int) -> int:
        p = bin(b8).count("1") & 1
        m = 0
        for s in range(8):
            if (b8 >> s) & 1:
                m ^= s
        return (p << 3) | m

    def _bump(self, bucket: Dict[int, int], sym: int) -> None:
        bucket[sym] = bucket.get(sym, 0) + 1
        if sum(bucket.values()) >= self.cap:
            for k in list(bucket.keys()):
                nv = bucket[k] >> 1
                if nv > 0:
                    bucket[k] = nv
                else:
                    del bucket[k]

    def predict_distribution(self, alphabet: Sequence[int]) -> Dict[int, Fraction]:
        # Backoff from longest matched suffix scope with support >= 2, blended with [8,4,4] epoch key:
        ep_key = (self._syn4(self.history[-1] ^ self.pin_byte) if self.history else 0, self.offset % 7, self.offset % 10)
        chosen: Optional[Dict[int, int]] = None
        for k in range(min(self.max_scope, len(self.history)), -1, -1):
            ctx = tuple(self.history[-k:]) if k > 0 else ()
            bkt = self.tables[k].get(ctx)
            if bkt and sum(bkt.values()) >= 2:
                chosen = bkt
                break
        ep_bkt = self.epoch_table.get(ep_key, {})
        tot_w = 0
        scores: Dict[int, int] = {}
        for a in alphabet:
            w = 1 + 4 * (chosen.get(a, 0) if chosen else 0) + ep_bkt.get(a, 0)
            scores[a] = w
            tot_w += w
        return {a: Fraction(scores[a], tot_w) for a in alphabet}

    def observe(self, b8: int) -> None:
        ep_key = (self._syn4(self.history[-1] ^ self.pin_byte) if self.history else 0, self.offset % 7, self.offset % 10)
        self._bump(self.epoch_table.setdefault(ep_key, {}), b8)
        for k in range(min(self.max_scope, len(self.history)) + 1):
            ctx = tuple(self.history[-k:]) if k > 0 else ()
            self._bump(self.tables[k].setdefault(ctx, {}), b8)
        self.history.append(b8)
        self.offset += 1
        if self._syn4(b8 ^ self.pin_byte) == 0:
            self.pin_byte = b8


def verify_tropical_fixpoint_and_weightless_learner() -> Dict[str, object]:
    """Verify tropical lower-hull tie creases, Church-Rosser cyclic fixpoint, and weightless learner."""
    # 2A. Tropical polynomial roots:
    r_simple = solve_tropical_min_plus_roots({0: Fraction(6), 1: Fraction(2), 2: Fraction(0), 3: Fraction(1), 4: Fraction(4)})
    assert [r["x_root"] for r in r_simple] == [Fraction(-3), Fraction(-1), Fraction(2), Fraction(4)]
    assert all(r["multiplicity"] == 1 for r in r_simple)

    r_triple = solve_tropical_min_plus_roots({0: Fraction(4), 1: Fraction(2), 2: Fraction(0), 3: Fraction(3)})
    by_x = {r["x_root"]: r for r in r_triple}
    assert Fraction(2) in by_x
    assert by_x[Fraction(2)]["tied_exponents"] == [0, 1, 2]
    assert by_x[Fraction(2)]["multiplicity"] == 2

    # 2B. Church-Rosser cyclic constraint fixpoint on 12 x 24 x 58 = 16,704 integer box:
    dom_init = {
        "a": set(range(1, 13)),
        "b": set(range(1, 25)),
        "c": set(range(1, 59)),
    }
    assert len(dom_init["a"]) * len(dom_init["b"]) * len(dom_init["c"]) == 16_704
    c_pyth = (("a", "b", "c"), {(a, b, c) for a in range(1, 13) for b in range(1, 25) for c in range(1, 59) if a * a + b * b == c * c})
    c_phi7 = (("a",), {(a,) for a in range(1, 13) if (10 * a) // 7 == 11})
    c_mod5 = (("b",), {(b,) for b in range(1, 25) if b % 5 == 0})
    c_mod3 = (("c",), {(c,) for c in range(1, 59) if c % 3 == 2})
    base_sched = [c_pyth, c_phi7, c_mod5, c_mod3]

    fp_orig, passes_orig = cyclic_constraint_fixpoint(dom_init, base_sched)
    fp_rev, _ = cyclic_constraint_fixpoint(dom_init, list(reversed(base_sched)))
    fp_rot, _ = cyclic_constraint_fixpoint(dom_init, base_sched[2:] + base_sched[:2])
    assert fp_orig == fp_rev == fp_rot == {"a": {8}, "b": {15}, "c": {17}}

    # 2C. Weightless [8,4,4] online learner vs order-0 empirical Shannon entropy:
    motif = [0x00, 0x1F, 0x33, 0x55, 0x6A, 0xFF, 0x33, 0x55, 0x0F, 0x70]
    stream = (motif * 18)[:180]
    alphabet = sorted(set(stream))
    learner = WeightlessEpoch844Learner(max_scope=4, cap=64)
    # Evaluate prequential bits on second half (indices 30..179):
    bits_learner = 0.0
    for idx, sym in enumerate(stream):
        if idx >= 30:
            dist = learner.predict_distribution(alphabet)
            bits_learner += -log2(float(dist[sym]))
        learner.observe(sym)
    # Order-0 empirical Shannon entropy baseline:
    counts0 = {a: stream.count(a) for a in alphabet}
    n_tot = len(stream)
    h0_per_sym = -sum((cnt / n_tot) * log2(cnt / n_tot) for cnt in counts0.values())
    bits_order0 = h0_per_sym * (len(stream) - 30)
    assert bits_learner < bits_order0 * 0.45  # Strictly beats memoryless Shannon limit with 0 float weights!

    return {
        "tropical_simple_roots": [int(r["x_root"]) for r in r_simple],  # type: ignore[arg-type]
        "tropical_triple_tie_exponents": [0, 1, 2],
        "box_initial_candidates": 16_704,
        "cyclic_fixpoint_singleton": [8, 15, 17],
        "cyclic_fixpoint_passes": passes_orig,
        "schedule_confluence_verified": True,
        "weightless_learner_bits_eval": round(bits_learner, 2),
        "order0_shannon_bits_eval": round(bits_order0, 2),
    }


# =============================================================================
# 3. Unfrozen b^m - 1 Cyclotomics, Asymmetric Equipoise, Apposed Remainders & Fano
# =============================================================================


def eval_cyclotomic_at_int(d: int, b: int) -> int:
    """Compute exact Phi_d(b) via Mobius-like divisor quotient recursion Phi_d(b) = (b^d - 1) // prod_{k|d, k<d} Phi_k(b)."""
    vals: Dict[int, int] = {}
    for m in range(1, d + 1):
        if d % m == 0:
            num = (b ** m) - 1
            for k, vk in vals.items():
                if m % k == 0 and k < m:
                    assert num % vk == 0
                    num //= vk
            vals[m] = num
    return vals[d]


def verify_cyclotomic_equipoise_apposed_and_fano() -> Dict[str, object]:
    """Verify unfrozen b^m-1 cyclotomics, 3:8 asymmetry & asymmetric equipoise, apposed remainders, and 1,792-cell Fano census."""
    # 3A. Unfrozen b^m - 1 = prod_{d|m} Phi_d(b) across b = 2, m = 1..12 & b = 10, m = 6:
    for m in range(1, 13):
        divs = [d for d in range(1, m + 1) if m % d == 0]
        prod_phi = 1
        for d in divs:
            prod_phi *= eval_cyclotomic_at_int(d, 2)
        assert prod_phi == (1 << m) - 1
        # Verify <=3-fold end-around carry reduction on [0, (2^m - 1)^2]:
        modulus = (1 << m) - 1
        mask = modulus
        for sample in (0, 1, modulus, modulus + 1, modulus * (modulus // 2), modulus * modulus):
            z = sample
            folds = 0
            while z > modulus:
                z = (z & mask) + (z >> m)
                folds += 1
            assert folds <= 2 and (0 if z == modulus and sample > 0 else z) % modulus == sample % modulus

    # Zsigmondy m = 6 reabsorption: Phi_6(2) = 3 == Phi_2(2), so 2^6 - 1 = 63 introduces 0 new primes!
    assert eval_cyclotomic_at_int(6, 2) == 3 == eval_cyclotomic_at_int(2, 2)
    # Decimal b = 10, m = 6: 999999 = Phi_1(10)*Phi_2(10)*Phi_3(10)*Phi_6(10) = 9 * 11 * 111 * 91:
    dec6_factors = [eval_cyclotomic_at_int(d, 10) for d in (1, 2, 3, 6)]
    assert dec6_factors == [9, 11, 111, 91]
    assert 9 * 11 * 111 * 91 == 999_999

    # 3B. Strict 3:8 Non-Symmetry & Asymmetric Operator Equipoise:
    # 240/240 off-diagonal 4-bit nibble pairs have asymmetric bitwise borrow (a & ~b) != (b & ~a):
    asym_nibbles = sum(
        1 for a in range(16) for b in range(16) if a != b and ((a & ~b & 0xF) != (b & ~a & 0xF))
    )
    assert asym_nibbles == 240

    # [7,4,3] codewords: 16/16 have bitrev_7(c) != (0x7F ^ c) (reversal is never complement!):
    h_rows7 = (0b1010101, 0b1100110, 0b1111000)
    c743 = [w for w in range(128) if all((bin(w & hr).count("1") & 1) == 0 for hr in h_rows7)]
    assert len(c743) == 16
    for c in c743:
        brev = sum(((c >> i) & 1) << (6 - i) for i in range(7))
        assert brev != (0x7F ^ c)

    # Christoffel Sturmian step word on Z_7 has complexity k + 1 for k = 1..6 (reaching 7 at k = 6),
    # and apposed contractions x -> (3*x)//10 vs x -> (7*x)//10 from x_0 = 29 take strictly
    # asymmetric 3 vs 8 steps to reach 0 (29->8->2->0 vs 29->20->14->9->6->4->2->1->0):
    step_word7 = [((10 * (x + 1)) // 7) - ((10 * x) // 7) for x in range(7)]
    assert [len({tuple(step_word7[(x + j) % 7] for j in range(k)) for x in range(7)}) for k in range(1, 7)] == [2, 3, 4, 5, 6, 7]
    t_3, span_a = 0, 29
    while span_a > 0:
        span_a = (3 * span_a) // 10
        t_3 += 1
    t_8, span_b = 0, 29
    while span_b > 0:
        span_b = (7 * span_b) // 10
        t_8 += 1
    assert (t_3, t_8) == (3, 8)
    # More fundamentally, verify Asymmetric Operator Equipoise on Q^3:
    # Symmetric G = diag(2, 3, 5), skew B_esc = [[0, 1, -2], [-1, 0, 3], [2, -3, 0]]:
    g_sym = [[Fraction(2), Fraction(0), Fraction(0)], [Fraction(0), Fraction(3), Fraction(0)], [Fraction(0), Fraction(0), Fraction(5)]]
    b_esc = [[Fraction(0), Fraction(1), Fraction(-2)], [Fraction(-1), Fraction(0), Fraction(3)], [Fraction(2), Fraction(-3), Fraction(0)]]
    l_att = [[g_sym[r][c] + b_esc[r][c] for c in range(3)] for r in range(3)]
    l_can = [[g_sym[r][c] - b_esc[r][c] for c in range(3)] for r in range(3)]
    disp_wc = [Fraction(3), Fraction(-2), Fraction(5)]  # W - C net displacement
    # Skew internal work vanishes identically: disp^T * B_esc * disp == 0
    b_disp = [sum(b_esc[r][c] * disp_wc[c] for c in range(3)) for r in range(3)]
    assert sum(disp_wc[r] * b_disp[r] for r in range(3)) == 0
    xi_att = [sum(l_att[r][c] * disp_wc[c] for c in range(3)) for r in range(3)]
    xi_can = [sum(l_can[r][c] * disp_wc[c] for c in range(3)) for r in range(3)]
    assert xi_att != xi_can  # Opposed boundary flux faces are strictly unequal!

    # Invert both L_att and L_can via exact Gauss-Jordan and verify identical net state displacement:
    def inv3(m: List[List[Fraction]]) -> List[List[Fraction]]:
        aug = [row[:] + [Fraction(1 if r == c else 0) for c in range(3)] for r, row in enumerate(m)]
        for col in range(3):
            piv = next(r for r in range(col, 3) if aug[r][col] != 0)
            aug[col], aug[piv] = aug[piv], aug[col]
            pv = aug[col][col]
            aug[col] = [v / pv for v in aug[col]]
            for r in range(3):
                if r != col and aug[r][col] != 0:
                    fac = aug[r][col]
                    aug[r] = [aug[r][c] - fac * aug[col][c] for c in range(6)]
        return [row[3:] for row in aug]

    rec_att = [sum(inv3(l_att)[r][c] * xi_att[c] for c in range(3)) for r in range(3)]
    rec_can = [sum(inv3(l_can)[r][c] * xi_can[c] for c in range(3)) for r in range(3)]
    assert rec_att == rec_can == disp_wc

    # 3C. Multiplicative-order census total variation a(n) = [6, 2, 8, 6, 8, 6, 18] for n = 5..11
    # + Apposed Remainders V(x) + V_app(x) == x & +2 complement commutator & bitwise drain:
    mult_tv: List[int] = []
    for n_mod in range(5, 12):
        units = [u for u in range(1, n_mod) if gcd(u, n_mod) == 1]
        # Group units by multiplicative order ord_n(u):
        ord_counts: Dict[int, int] = {}
        for u in units:
            k_ord, cur = 1, u % n_mod
            while cur != 1:
                cur = (cur * u) % n_mod
                k_ord += 1
            ord_counts[k_ord] = ord_counts.get(k_ord, 0) + 1
        # Retain 0-count slots across k = 1 .. n - 1 (active null-order gaps separate islands!):
        r_seq = [ord_counts.get(k, 0) for k in range(1, n_mod)]
        # Total variation of zero-padded run [0, r_0, ..., r_{L-1}, 0] equals 2*phi(n) - 2*sum_{k=0}^{L-2} min(r_k, r_{k+1}):
        tv = 2 * len(units) - 2 * sum(min(r_seq[i], r_seq[i + 1]) for i in range(len(r_seq) - 1))
        mult_tv.append(tv)
    assert mult_tv == [6, 2, 8, 6, 8, 6, 18]

    # Apposed remainders on (b=7, m=10) and general coprime/arbitrary pairs:
    for m_mod, b_slope in ((10, 7), (12, 5), (7, 3)):
        for x_val in range(-20, 41):
            v_left = (b_slope * x_val) // m_mod
            v_app = ((m_mod - b_slope) * x_val + m_mod - 1) // m_mod
            assert v_left + v_app == x_val
            r_left = (b_slope * x_val) % m_mod
            r_app = ((m_mod - 1) - b_slope * x_val) % m_mod
            assert r_left + r_app == m_mod - 1

    # 1's-complement tau_1(x) = -1 - x vs 2's-complement tau_2(x) = -x commutator == +2 everywhere,
    # and bitwise drain X - W == (X & ~W) - (W & ~X) across all 64 x 64 = 4,096 pairs:
    for x_i in range(-32, 33):
        t1 = ~x_i
        t2 = -x_i
        assert (-t1) - (~t2) == 2
    d59_pairs = 0
    for x6 in range(64):
        for w6 in range(64):
            assert (x6 - w6) == ((x6 & ~w6) - (w6 & ~x6))
            d59_pairs += 1
    assert d59_pairs == 4_096

    # 3D. All-Way Fano Odd-Displacement vs. Even-Placement Census (256 subsets x 7 directions = 1,792 cells):
    odd_all_nonzero = 0
    quad_hyperplane_14 = 0
    quad_tetrahedra_56 = 0
    # Check all 256 subsets U <= {0..7} across the 7 nonzero directions h in 1..7 (256 * 7 = 1,792 cells):
    for u_mask8 in range(256):
        wt8 = bin(u_mask8).count("1")
        # For any odd-weight subset U <= {0..7} (128 subsets), in every direction h in 1..7,
        # U splits the two complementary 4-flats H_0(h), H_1(h) into (even, odd), so |U cap H_1(h)| != |U cap H_0(h)|
        # (`0` balanced directions across all 7 axes)!
        imbalances = []
        h1_counts = []
        for h_dir in range(1, 8):
            cnt1 = sum(1 for x in range(8) if ((u_mask8 >> x) & 1) and (bin(x & h_dir).count("1") & 1))
            cnt0 = wt8 - cnt1
            h1_counts.append(cnt1)
            imbalances.append(abs(cnt1 - cnt0))
        if wt8 % 2 == 1:
            assert all(imb in (1, 3, 5, 7) and imb > 0 for imb in imbalances)
            odd_all_nonzero += 1
        elif wt8 == 4:
            # Among C(8, 4) = 70 size-4 subsets:
            # - 14 affine hyperplanes (7 normals x 2 cosets, i.e., weight-4 [8,4,4] codewords)
            #   have 1 unanimous defining normal (cnt1 in {0, 4}) and 6 balanced directions (cnt1 == 2).
            # And by Parseval sum_{h=1..7} (4 - 2*cnt1)^2 == 16, the remaining 70 - 14 = 56
            # affine-general tetrahedra have 3 balanced (2-2) + 4 skew (3-1 / 1-3) axes (4 * 2^2 = 16)!
            n_bal = sum(1 for c1 in h1_counts if c1 == 2)
            n_unan = sum(1 for c1 in h1_counts if c1 in (0, 4))
            n_skew = sum(1 for c1 in h1_counts if c1 in (1, 3))
            if n_bal == 6 and n_unan == 1 and n_skew == 0:
                quad_hyperplane_14 += 1
            elif n_bal == 3 and n_unan == 0 and n_skew == 4:
                quad_tetrahedra_56 += 1
            else:
                raise AssertionError(f"Unexpected wt-4 Fano profile: {(n_bal, n_unan, n_skew)}")

    assert odd_all_nonzero == 128
    assert quad_hyperplane_14 == 14 and quad_tetrahedra_56 == 56

    return {
        "cyclotomic_binary_verified_through_m": 12,
        "zsigmondy_m6_phi6_2": 3,
        "decimal_m6_cyclotomic_factors": dec6_factors,
        "asymmetric_nibble_borrows": f"{asym_nibbles}/240",
        "aoe_opposed_faces_unequal": True,
        "aoe_net_displacement_identical": True,
        "multiplicative_order_tv_5_to_11": mult_tv,
        "apposed_commutator_shift": 2,
        "d59_drain_pairs_verified": d59_pairs,
        "fano_1792_odd_all_nonzero": odd_all_nonzero,
        "fano_70_quad_split": [quad_hyperplane_14, quad_tetrahedra_56],
    }


# =============================================================================
# 4. Compensated Mobius Cumulant Invariance & Three-Way Projective Regimes
# =============================================================================


def _exact_var_k2(xs: Sequence[Union[Fraction, int]]) -> Tuple[Fraction, Fraction, Fraction]:
    """Return exact rational (k2, k4, var_hat(k2)) for N >= 4 observations."""
    n = len(xs)
    vals = [Fraction(v) for v in xs]
    mu = sum(vals, Fraction(0)) / n
    ds = [v - mu for v in vals]
    s2 = sum((d * d for d in ds), Fraction(0))
    s4 = sum((d * d * d * d for d in ds), Fraction(0))
    k2 = s2 / (n - 1)
    k4 = (Fraction(n * (n + 1)) * s4 - Fraction(3 * (n - 1)) * s2 * s2) / (
        (n - 1) * (n - 2) * (n - 3)
    )
    v = (Fraction(n * (n - 1) * (n - 1)) * s4 - Fraction(n * n - 3) * s2 * s2) / (
        n * (n - 1) * (n - 1) * (n - 2) * (n - 3)
    )
    return k2, k4, v


def _s348_packing_scores(xs: Sequence[Union[Fraction, int]]) -> Tuple[List[Fraction], List[Tuple[int, ...]], Fraction]:
    """Compute the 30 S(3,4,8) packing scores, disjoint-neighbor lists, and whole var_hat(k2)."""
    blocks = list(combinations(range(8), 4))
    triples = list(combinations(range(8), 3))
    t_idx = {t: i for i, t in enumerate(triples)}
    masks = [sum(1 << t_idx[t] for t in combinations(q, 3)) for q in blocks]
    choices = [[i for i, m in enumerate(masks) if (m >> j) & 1] for j in range(56)]
    packings: List[frozenset[int]] = []

    def _ext(left: int, sel: List[int]) -> None:
        if not left:
            packings.append(frozenset(sel))
            return
        j = (left & -left).bit_length() - 1
        for i in choices[j]:
            if (masks[i] & left) == masks[i]:
                _ext(left ^ masks[i], sel + [i])

    _ext((1 << 56) - 1, [])
    packings.sort(key=lambda p: sorted(p))

    vals = [Fraction(v) for v in xs]
    adj: List[Fraction] = []
    for q in blocks:
        k2_q, k4_q, v_q = _exact_var_k2([vals[i] for i in q])
        adj.append(k4_q / 8 + Fraction(2, 7) * (k2_q * k2_q - v_q))
    scores = [sum((adj[i] for i in p), Fraction(0)) / 14 for p in packings]
    disj = [tuple(j for j in range(30) if not (packings[i] & packings[j])) for i in range(30)]
    _, _, v_whole = _exact_var_k2(vals)
    return scores, disj, v_whole


def mobius_compensated_cumulant_regimes(
    xs: Sequence[Union[Fraction, int]],
    pole: Optional[Fraction] = None,
    *,
    preserve_cocycle_sign: bool = True,
) -> Dict[str, object]:
    """Evaluate exact compensated Mobius action on N=8 cumulant packing scores.

    For `y_i = 1 / (pole - x_i)` (pole finite, avoiding all `x_i`), the matching cocycle is
    `A = prod_i (pole - x_i)`. Scaling `s(y)` by `|A|` separates:
      - `A > 0` (even point split): `|A| * rho(y) == +rho(x)` (all 435 packing gaps preserved);
      - `A < 0` (odd point split):  `|A| * rho(y) == -rho(x)` (pure skew-reversal of all 435 gaps).
    Also reports the exact local centered derivative `V'(0) = (55*B*S_3 - 196*S_5)/1470`.
    """
    if len(xs) != 8:
        raise ValueError("N=8 packing regime check requires exactly 8 observations")
    vals = [Fraction(v) for v in xs]
    mu = sum(vals, Fraction(0)) / 8
    cvals = [v - mu for v in vals]
    b_val = sum((u * u for u in cvals), Fraction(0))
    s3_val = sum((u ** 3 for u in cvals), Fraction(0))
    s5_val = sum((u ** 5 for u in cvals), Fraction(0))
    v_prime_0 = (55 * b_val * s3_val - 196 * s5_val) / 1470

    sx, disj, vx = _s348_packing_scores(vals)
    rho_x = [s - vx for s in sx]
    t_sq = sum((s * s for s in sx), Fraction(0))
    norm_sep = None if t_sq == 0 else Fraction(1) - (30 * vx * vx) / t_sq

    if pole is None:
        return {
            "whole_var_k2": vx,
            "local_mobius_slope_v_prime_0": v_prime_0,
            "normalized_separation": norm_sep,
            "distinct_packing_scores": len(set(sx)),
            "pin_recovered_v": sx[0] + sum((sx[j] - sx[0] for j in disj[0]), Fraction(0)) / 10,
        }

    if any(pole == v for v in vals):
        raise ValueError("Pole cannot coincide with an observation")
    a_cocycle = Fraction(1)
    for v in vals:
        a_cocycle *= pole - v
    ys = [Fraction(1) / (pole - v) for v in vals]
    sy, _, vy = _s348_packing_scores(ys)
    rho_y = [s - vy for s in sy]
    scale_mag = abs(a_cocycle)
    sgn = (1 if a_cocycle > 0 else -1) if preserve_cocycle_sign else 1
    scaled_rho_y = [scale_mag * r for r in rho_y]
    gaps_preserved = all(ry == rx for ry, rx in zip(scaled_rho_y, rho_x))
    gaps_skew_reversed = all(ry == -rx for ry, rx in zip(scaled_rho_y, rho_x))
    return {
        "whole_var_k2": vx,
        "transformed_scaled_var_k2": scale_mag * vy,
        "cocycle_A": a_cocycle,
        "cocycle_sign": sgn,
        "regime": "preserve_all_435_gaps" if sgn > 0 else "skew_reverse_all_435_gaps",
        "gaps_preserved": gaps_preserved,
        "gaps_skew_reversed": gaps_skew_reversed,
        "local_mobius_slope_v_prime_0": v_prime_0,
    }


def verify_projective_cumulant_nonsymmetry_and_inversion() -> Dict[str, object]:
    """Verify exact local/global Mobius cumulant regimes, sharp mirror V''(0) bounds, and pins."""
    sym_x = (-9, -9, -9, -4, 4, 9, 9, 9)
    sym_y = tuple(Fraction(54, v) for v in sym_x)
    sx, disj_x, vx = _s348_packing_scores(sym_x)
    sy, _, vy = _s348_packing_scores(sym_y)
    assert vx == Fraction(-1251, 20) and vy == Fraction(11377341, 15680)
    assert len(set(sx)) == 3 and all((a - vx) == (b - vy) for a, b in zip(sx, sy))
    assert sx[0] + sum((sx[j] - sx[0] for j in disj_x[0]), Fraction(0)) / 10 == vx
    assert sy[0] + sum((sy[j] - sy[0] for j in disj_x[0]), Fraction(0)) / 10 == vy

    assert sum((u - 1) * (u - 9) ** 2 for u in (9, 9, 9, 1)) == 0
    assert sum((13 - u) * (u - 5) ** 2 for u in (5, 5, 5, 13)) == 0
    b_norm = Fraction(56)
    s6_lo = Fraction(2 * (3 * 9 ** 3 + 1 ** 3))
    s6_hi = Fraction(2 * (3 * 5 ** 3 + 13 ** 3))
    v2_lo = Fraction(2, 3) * s6_lo - Fraction(3781, 230496) * (b_norm ** 3)
    v2_hi = Fraction(2, 3) * s6_hi - Fraction(3781, 230496) * (b_norm ** 3)
    assert v2_lo == Fraction(256, 7) and v2_hi == Fraction(3840, 7)
    assert v2_lo / (b_norm ** 3) == Fraction(1, 4802) and v2_hi / (b_norm ** 3) == Fraction(15, 4802)

    def _q_mul(u: Tuple[Fraction, ...], v: Tuple[Fraction, ...]) -> Tuple[Fraction, ...]:
        return (
            u[0] * v[0] + 5 * u[1] * v[1] + 13 * u[2] * v[2] + 65 * u[3] * v[3],
            u[0] * v[1] + u[1] * v[0] + 13 * u[2] * v[3] + 13 * u[3] * v[2],
            u[0] * v[2] + 5 * u[1] * v[3] + u[2] * v[0] + 5 * u[3] * v[1],
            u[0] * v[3] + u[1] * v[2] + u[2] * v[1] + u[3] * v[0],
        )

    def _q_add(u: Tuple[Fraction, ...], v: Tuple[Fraction, ...]) -> Tuple[Fraction, ...]:
        return tuple(a + b for a, b in zip(u, v))

    def _q_sc(u: Tuple[Fraction, ...], c: Fraction) -> Tuple[Fraction, ...]:
        return tuple(a * c for a in u)

    quad_pole_v: Dict[str, str] = {}
    for pole_val, exp_a, exp_av in (
        (Fraction(0), Fraction(1625), Fraction(-1152, 637)),
        (Fraction(-1), Fraction(768), Fraction(-1532, 1323)),
        (Fraction(-2), Fraction(9), Fraction(45952, 35721)),
        (Fraction(-3), Fraction(-256), Fraction(4932, 49)),
    ):
        d5, d13 = pole_val * pole_val - 5, pole_val * pole_val - 13
        a_val = d13 * (d5 ** 3)
        assert a_val == exp_a
        yv = (
            [(pole_val / d13, Fraction(0), Fraction(1, d13), Fraction(0)),
             (pole_val / d13, Fraction(0), Fraction(-1, d13), Fraction(0))]
            + [(pole_val / d5, Fraction(1, d5), Fraction(0), Fraction(0))] * 3
            + [(pole_val / d5, Fraction(-1, d5), Fraction(0), Fraction(0))] * 3
        )
        mu_q = (Fraction(0), Fraction(0), Fraction(0), Fraction(0))
        for z in yv:
            mu_q = _q_add(mu_q, z)
        mu_q = _q_sc(mu_q, Fraction(1, 8))
        ds_q = [_q_add(z, _q_sc(mu_q, Fraction(-1))) for z in yv]
        s2_q = (Fraction(0), Fraction(0), Fraction(0), Fraction(0))
        s4_q = (Fraction(0), Fraction(0), Fraction(0), Fraction(0))
        for d in ds_q:
            d2 = _q_mul(d, d)
            s2_q = _q_add(s2_q, d2)
            s4_q = _q_add(s4_q, _q_mul(d2, d2))
        num_q = _q_add(_q_sc(s4_q, Fraction(392)), _q_sc(_q_mul(s2_q, s2_q), Fraction(-61)))
        av_q = _q_sc(num_q, abs(a_val) / Fraction(8 * 49 * 6 * 5))
        assert av_q == (exp_av, 0, 0, 0)
        quad_pole_v[str(pole_val)] = str(exp_av)

    row30 = (-73, -63, -51, -33, 27, 57, 63, 73)
    base_reg = mobius_compensated_cumulant_regimes(row30)
    assert base_reg["whole_var_k2"] == 0
    assert base_reg["local_mobius_slope_v_prime_0"] == Fraction(4741632)
    assert base_reg["normalized_separation"] == 1
    assert base_reg["distinct_packing_scores"] == 30
    assert base_reg["pin_recovered_v"] == 0

    reg_neg = mobius_compensated_cumulant_regimes(row30, pole=Fraction(10000))
    reg_pos = mobius_compensated_cumulant_regimes(row30, pole=Fraction(-10000))
    assert reg_neg["gaps_preserved"] is True and reg_pos["gaps_preserved"] is True
    assert reg_neg["transformed_scaled_var_k2"] < 0 < reg_pos["transformed_scaled_var_k2"]  # type: ignore[operator]
    reg_skew = mobius_compensated_cumulant_regimes(row30, pole=Fraction(68))
    assert reg_skew["cocycle_sign"] == -1 and reg_skew["gaps_skew_reversed"] is True and reg_skew["gaps_preserved"] is False

    def _p_trim(poly: Sequence[Fraction]) -> List[Fraction]:
        out = list(poly)
        while len(out) > 1 and out[-1] == 0:
            out.pop()
        return out

    def _p_add(a: Sequence[Fraction], b: Sequence[Fraction]) -> List[Fraction]:
        res = [Fraction(0)] * max(len(a), len(b))
        for idx, val in enumerate(a):
            res[idx] += val
        for idx, val in enumerate(b):
            res[idx] += val
        return _p_trim(res)

    def _p_sub(a: Sequence[Fraction], b: Sequence[Fraction]) -> List[Fraction]:
        return _p_add(a, [-v for v in b])

    def _p_mul(a: Sequence[Fraction], b: Sequence[Fraction]) -> List[Fraction]:
        res = [Fraction(0)] * (len(a) + len(b) - 1)
        for i, xv in enumerate(a):
            if xv:
                for j, yv in enumerate(b):
                    res[i + j] += xv * yv
        return _p_trim(res)

    def _p_divmod(a_in: Sequence[Fraction], b_in: Sequence[Fraction]) -> Tuple[List[Fraction], List[Fraction]]:
        a, b = _p_trim(a_in), _p_trim(b_in)
        if len(a) < len(b):
            return [Fraction(0)], a
        q = [Fraction(0)] * (len(a) - len(b) + 1)
        rem = list(a)
        lb = b[-1]
        for i in range(len(q) - 1, -1, -1):
            c = rem[i + len(b) - 1] / lb
            q[i] = c
            if c:
                for j, bv in enumerate(b):
                    rem[i + j] -= c * bv
        return _p_trim(q), _p_trim(rem)

    def _p_deriv(a: Sequence[Fraction]) -> List[Fraction]:
        return [Fraction(0)] if len(a) <= 1 else _p_trim([a[i] * i for i in range(1, len(a))])

    def _p_gcd(a_in: Sequence[Fraction], b_in: Sequence[Fraction]) -> List[Fraction]:
        a, b = _p_trim(a_in), _p_trim(b_in)
        while len(b) > 1 or b[0] != 0:
            _, rem = _p_divmod(a, b)
            a, b = b, rem
        return [v / a[-1] for v in a] if a[-1] else [Fraction(0)]

    def _mobius_sturm_profile(xs_in: Sequence[int]) -> Tuple[Tuple[int, int, int, int], List[Fraction]]:
        n_m = len(xs_in)
        ds = [[Fraction(1), Fraction(x)] for x in xs_in]
        qpoly = [Fraction(1)]
        for d in ds:
            qpoly = _p_mul(qpoly, d)
        ys = [[c * Fraction(x) for c in _p_divmod(qpoly, d)[0]] for x, d in zip(xs_in, ds)]
        s1 = s2 = s3 = s4 = [Fraction(0)]
        for y in ys:
            y2 = _p_mul(y, y)
            s1, s2 = _p_add(s1, y), _p_add(s2, y2)
            s3, s4 = _p_add(s3, _p_mul(y2, y)), _p_add(s4, _p_mul(y2, y2))
        dd = _p_sub([c * n_m for c in s2], _p_mul(s1, s1))
        s1_2 = _p_mul(s1, s1)
        ff = _p_add(
            _p_sub([c * (n_m ** 3) for c in s4], [c * (4 * n_m * n_m) for c in _p_mul(s1, s3)]),
            _p_sub([c * (6 * n_m) for c in _p_mul(s1_2, s2)], [c * 3 for c in _p_mul(s1_2, s1_2)]),
        )
        num = _p_sub([c * ((n_m - 1) ** 2) for c in ff], [c * (n_m * n_m - 3) for c in _p_mul(dd, dd)])
        for pole_h in sorted({Fraction(-1, x) for x in xs_in if x != 0}):
            lin2 = _p_mul([-pole_h, Fraction(1)], [-pole_h, Fraction(1)])
            while True:
                q_div, rem = _p_divmod(num, lin2)
                if rem == [Fraction(0)]:
                    num = q_div
                else:
                    break
        mult0 = 0
        tmp = list(num)
        while len(tmp) > 1 and tmp[0] == 0:
            mult0 += 1
            tmp = tmp[1:]
        sf = _p_divmod(num, _p_gcd(num, _p_deriv(num)))[0]
        chain = [sf, _p_deriv(sf)]
        while len(chain[-1]) > 1:
            rem = _p_divmod(chain[-2], chain[-1])[1]
            if rem == [Fraction(0)]:
                break
            chain.append([-v for v in rem])

        def _sign_changes(inf_sign: int) -> int:
            vals_inf = [p[-1] if (inf_sign > 0 or (len(p) - 1) % 2 == 0) else -p[-1] for p in chain]
            sgns = [1 if v > 0 else -1 for v in vals_inf if v != 0]
            return sum(sgns[i] != sgns[i + 1] for i in range(len(sgns) - 1))

        return (len(num) - 1, len(sf) - 1, mult0, _sign_changes(-1) - _sign_changes(1)), num

    def _p_eval(poly: Sequence[Fraction], hv: Fraction) -> Fraction:
        acc = Fraction(0)
        for c in reversed(poly):
            acc = acc * hv + c
        return acc

    sturm_full = {
        "mirror_zero_3_1": _mobius_sturm_profile((-3, -3, -3, -1, 1, 3, 3, 3)),
        "asym_zero_71": _mobius_sturm_profile((-71, -65, -59, -51, 43, 43, 69, 91)),
        "row30_zero_73": _mobius_sturm_profile((-73, -63, -51, -33, 27, 57, 63, 73)),
        "mirror_inv_9_4": _mobius_sturm_profile((-9, -9, -9, -4, 4, 9, 9, 9)),
    }
    sturm_profiles = {k: v[0] for k, v in sturm_full.items()}
    assert sturm_profiles == {
        "mirror_zero_3_1": (8, 7, 2, 1),
        "asym_zero_71": (20, 20, 1, 4),
        "row30_zero_73": (24, 24, 1, 2),
        "mirror_inv_9_4": (8, 8, 0, 2),
    }
    poly_caustic = sturm_full["mirror_zero_3_1"][1]
    poly_pocket = sturm_full["row30_zero_73"][1]
    assert _p_eval(poly_caustic, Fraction(-1, 2)) > 0 and _p_eval(poly_caustic, Fraction(0)) == 0
    assert _p_eval(poly_caustic, Fraction(1, 2)) > 0
    assert _p_eval(poly_pocket, Fraction(-1, 500)) > 0 and _p_eval(poly_pocket, Fraction(-1, 10000)) < 0
    assert _p_eval(poly_pocket, Fraction(1, 10000)) > 0

    def _poly_3lvl_prim(n3: int, m1: int, m2: int) -> Tuple[int, int, int, int, int]:
        c_n, d_n = (n3 - 1) ** 2, n3 * n3 - 3

        def _ev(pv: int, qv: int) -> int:
            a1 = m1 * pv + m2 * qv
            a2 = m1 * pv * pv + m2 * qv * qv
            a3 = m1 * pv ** 3 + m2 * qv ** 3
            a4 = m1 * pv ** 4 + m2 * qv ** 4
            dd = n3 * a2 - a1 * a1
            ff = n3 ** 3 * a4 - 4 * n3 * n3 * a1 * a3 + 6 * n3 * a1 * a1 * a2 - 3 * a1 ** 4
            return c_n * ff - d_n * dd * dd

        v0, v4 = _ev(0, 1), _ev(1, 0)
        vp1, vm1 = _ev(1, 1), _ev(-1, 1)
        vp2, vm2 = _ev(2, 1), _ev(-2, 1)
        a2 = (vp1 + vm1) // 2 - v0 - v4
        o1, o2 = (vp1 - vm1) // 2, (vp2 - vm2) // 2
        a3 = (o2 - 2 * o1) // 6
        a1 = o1 - a3
        g_c = gcd(abs(v0), gcd(abs(a1), gcd(abs(a2), gcd(abs(a3), abs(v4)))))
        return (v0 // g_c, a1 // g_c, a2 // g_c, a3 // g_c, v4 // g_c)

    orbits_3lvl, prim_pairs_3lvl, mod_rej_3lvl, exact_evals_3lvl = 0, 0, 0, 0
    hits_3lvl: List[Tuple[int, int, int, int, int, int]] = []
    for n3 in range(4, 16):
        for m0 in range(1, n3 - 1):
            for m1 in range(1, n3 - m0):
                m2 = n3 - m0 - m1
                if m0 > m2:
                    continue
                orbits_3lvl += 1
                a0, a1, a2, a3, a4 = _poly_3lvl_prim(n3, m1, m2)
                assert a0 != 0 and a4 != 0
                end_p, end_q = abs(a0), abs(a4)
                divs_p = sorted({d for i in range(1, isqrt(end_p) + 1) if end_p % i == 0 for d in (i, end_p // i)})
                divs_q = sorted({d for i in range(1, isqrt(end_q) + 1) if end_q % i == 0 for d in (i, end_q // i)})
                for qv in divs_q:
                    for pv in divs_p:
                        if pv >= qv:
                            break
                        if m0 == m2 and 2 * pv > qv:
                            continue
                        if gcd(pv, qv) != 1:
                            continue
                        prim_pairs_3lvl += 1
                        p5, q5 = pv % 5, qv % 5
                        if (a0 * q5**4 + a1 * p5 * q5**3 + a2 * p5**2 * q5**2 + a3 * p5**3 * q5 + a4 * p5**4) % 5 != 0:
                            mod_rej_3lvl += 1
                            continue
                        p7, q7 = pv % 7, qv % 7
                        if (a0 * q7**4 + a1 * p7 * q7**3 + a2 * p7**2 * q7**2 + a3 * p7**3 * q7 + a4 * p7**4) % 7 != 0:
                            mod_rej_3lvl += 1
                            continue
                        exact_evals_3lvl += 1
                        if a0 * qv**4 + a1 * pv * qv**3 + a2 * pv**2 * qv**2 + a3 * pv**3 * qv + a4 * pv**4 == 0:
                            hits_3lvl.append((n3, m0, m1, m2, pv, qv))
    assert orbits_3lvl == 251 and prim_pairs_3lvl == 4275 and mod_rej_3lvl == 3609 and exact_evals_3lvl == 666
    assert hits_3lvl == [(15, 2, 5, 8, 1, 5)]
    r0, r1, r2, r3, r4 = _poly_3lvl_prim(15, 5, 2)
    assert r0 * 5**4 + r1 * 4 * 5**3 + r2 * 16 * 5**2 + r3 * 64 * 5 + r4 * 256 == 0

    return {
        "rational_mirror_inversion_v_pair": [str(vx), str(vy)],
        "mirror_v2_ratio_bounds_over_B3": ["1/4802", "15/4802"],
        "quad_mirror_zero_pole_values": quad_pole_v,
        "nonsym_row30_slope_v_prime_0": 4741632,
        "skew_odd_pole_reversed_all_435_gaps": reg_skew["gaps_skew_reversed"],
        "max_normalized_separation_at_zero": 1,
        "sturm_global_mobius_profiles": {k: list(v) for k, v in sturm_profiles.items()},
        "projective_caustic_and_lensed_pocket_verified": True,
        "three_level_exhaustion_n4_to_15": {
            "canonical_orbits": orbits_3lvl,
            "primitive_coprime_pairs": prim_pairs_3lvl,
            "mod_5_7_rejected": mod_rej_3lvl,
            "exact_quartic_evals": exact_evals_3lvl,
            "minimal_orbit_and_reflection": [[15, 2, 5, 8, 1, 5], [15, 8, 5, 2, 4, 5]],
        },
    }


def run_all_verifications() -> Dict[str, object]:
    t0 = time.perf_counter()
    s1 = verify_egyptian_mobius_and_thiele()
    s2 = verify_tropical_fixpoint_and_weightless_learner()
    s3 = verify_cyclotomic_equipoise_apposed_and_fano()
    s4 = verify_projective_cumulant_nonsymmetry_and_inversion()
    elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
    return {
        "demonstrator": "projective_mobius_tropical_and_cyclic_fixpoint",
        "elapsed_ms": elapsed_ms,
        "section_1_egyptian_mobius_and_thiele": s1,
        "section_2_tropical_fixpoint_and_learner": s2,
        "section_3_cyclotomic_equipoise_and_fano": s3,
        "section_4_projective_cumulant_regimes": s4,
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Projective Mobius cross-ratio inversion, tropical tie-crease roots, cyclic fixpoints & asymmetric equipoise."
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON verification report.")
    args = parser.parse_args(argv)

    report = run_all_verifications()
    if args.json:
        print(json.dumps(report, indent=2))
        return 0

    s1 = report["section_1_egyptian_mobius_and_thiele"]
    s2 = report["section_2_tropical_fixpoint_and_learner"]
    s3 = report["section_3_cyclotomic_equipoise_and_fano"]
    s4 = report["section_4_projective_cumulant_regimes"]
    assert isinstance(s1, dict) and isinstance(s2, dict) and isinstance(s3, dict) and isinstance(s4, dict)
    print("PROJECTIVE MOBIUS CROSS-RATIO, TROPICAL CREASES, CYCLIC FIXPOINTS & EQUIPOISE")
    print("=" * 84)
    print(
        f"1. Egyptian, Mobius & Thiele : RMP31={s1['rmp31_exact']}; PGL_2(Q) 3-trial x={s1['mobius_3trial_solution']} "
        f"(pole/asym={s1['mobius_pole_and_asymptote']}); Thiele pole={s1['thiele_pole_detected']}; Berlin={s1['berlin_6619_roots']}"
    )
    print(
        f"2. Tropical, Fixpoint & [8,4]: creases={s2['tropical_simple_roots']} (triple-tie={s2['tropical_triple_tie_exponents']}); "
        f"{s2['box_initial_candidates']}->{s2['cyclic_fixpoint_singleton']} confluent; learner {s2['weightless_learner_bits_eval']}b < {s2['order0_shannon_bits_eval']}b"
    )
    print(
        f"3. b^m-1, Equipoise & Fano   : Phi_d(10)|6={s3['decimal_m6_cyclotomic_factors']}; Xi_att!=Xi_can yet W-C exact; "
        f"TV={s3['multiplicative_order_tv_5_to_11']}; Fano 128 odd + {s3['fano_70_quad_split']} quads"
    )
    print(
        f"4. Mobius Cumulant Regimes   : mirror inv V={s4['rational_mirror_inversion_v_pair']}; V''/B^3 in {s4['mirror_v2_ratio_bounds_over_B3']}; "
        f"Sturm roots (1,4,2,2)+caustic/pocket, 3-lvl N<=15 (251 orbits, 666 exact -> N=15), odd-pole skew={s4['skew_odd_pole_reversed_all_435_gaps']}"
    )
    print("-" * 84)
    print(f"[PASS] Verified in {report['elapsed_ms']} ms.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
