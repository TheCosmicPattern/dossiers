#!/usr/bin/env python3
r"""Situated Five-Class Target Determination, Torsion, H+Prime Unimodular, Dyadic/ROX & Carry-Fiber Inverse.

Standalone exact-integer and rational verification of situated linear/feedback target
determination without source recovery, carry-interval intersection, composed ambiguity
boundaries, division-free 16-address H + prime valuation unimodular inversion, nega-cyclic
Walsh dyadic orbit inversion, torsion-safe ROX overlap reconstruction, and nonunit carry-fiber
moment divisibility:

  1. Situated Five-Class Target Determination Without Source Recovery & Singular Feedback:
     - Exact unimodular diagonalization U * A * V = D (det(U) = +-1, det(V) = +-1) resolves
       any integer system A*x = b with target functional/reading into 5 distinct classes:
         (i)   FORCED_WITHOUT_SOURCE_RECOVERY: dim ker_Z(A) > 0 leaves source x free, yet
               t in row(A) forces t^T*x to a singleton; likewise in singular hidden feedback
               (I - D)*y = C*x, o = A_dir*x + B*y with det(I - D) = 0, B * ker(I - D) = 0
               forces output o uniquely without recovering hidden state y;
         (ii)  UNIQUE_SOURCE: ker_Z(A) = {0} and D | U*b uniquely fix both x and t^T*x;
         (iii) PROGRESSION: consistent A*x = b with g = gcd(t^T * ker_Z(A)) > 0 yields
               exact lattice v_0 + g*Z and integer step witness w in ker_Z(A) with t^T*w = g;
         (iv)  INCONSISTENT: strictly separates Q-inconsistency (u^T*A = 0, u^T*b != 0) from
               Q-feasible Bockstein/Smith modular torsion (u^T*A === 0 mod d, u^T*b !== 0 mod d),
               demonstrated on cyclic Fano incidence (|det| = 24 = 3 * 2^3, invariant factors
               [1, 1, 1, 1, 2, 2, 6]) with explicit 2-torsion and 3-torsion saturation gaps;
         (v)   UNDEFINED_PARTIAL_DOMAIN: partial target q(x) = (n^T*x)/(d^T*x) is undefined
               on A^(-1)(b) whenever 0 lies in the attained denominator progression d^T * A^(-1)(b),
               even if a chosen particular representative x_0 has d^T*x_0 != 0.

  2. Two-Bound Carry-Interval Reduction, Diophantine Intersection & Composed Ambiguity B_{R o p}(E):
     - Any finite compatible family of carry readings floor((u + h_i)/m_i) = q_i reduces to
       at most two extreme observations [L, U]; intersecting 2*x - 3*y = 1, u = x + y in 3 + 5*Z
       with Phi_7(u)_4 = 3 and Phi_5(u)_0 = 3 pins u = 18 and (x, y) = (11, 7) uniquely.
     - Composed Ambiguity Boundary law across all 256 subsets E of K (|K| = 8):
         B_{R o p}(E) == exists_R(B_p(E)) U (exists_R(forall_p(E)) ^ exists_R(forall_p(K \ E))),
       proving how two individually zero-ambiguity stages (B_p(E) = empty) generate downstream
       ambiguity when universal pure-fiber images collide under R.

  3. Division-Free Unimodular 16-Address Integer H + Prime Valuation Inverse (det = +-1):
     - On V = (1, ..., 15, 0) (with 0 carrying no fabricated prime valuation), the 4 integer
       bit-column sums (t_0..t_3) + 6 prime valuation sums (e_2, e_3, e_5, e_7, e_11, e_13) +
       6 retained weights (w_9, w_10, w_12, w_14, w_15, w_0) form an exact 16x16 unimodular
       matrix (det = +-1) reconstructing arbitrary signed integer weights with zero divisions;
     - Conditioned on S = (4, 5, 6, 7, 8, 9), (t_0..t_3, e_5, e_7) form a 6x6 unimodular
       matrix (det = +-1) with exact dependent prime image laws
         e_2 = 2*t_2 - t_1 + 3*t_3 - 3*t_0 + e_5 + 2*e_7,   e_3 = 2*t_0 + t_1 - 2*e_5 - 3*e_7.

  4. Nega-Cyclic Walsh Dyadic Orbit Solver, Torsion-Safe ROX Inverse & Nonunit Carry Moment:
     - For N = 2*m = 16 (m = 8), L_+ = H*E_+*H/8 and L_- = H*E_-*H/8 preserve H*Z^8 with
       det(I - t*L_+) = 1 - t^8, det(I - t*L_-) = 1 + t^8, and exact polynomial resolvent
       (I - t*L_-)^(-1) = (1 + t^8)^(-1) * sum_{j=0}^7 t^j L_-^j; nega-cyclic multipliers in
       Z[X]/(X^(2^k) + 1) + antipodal_return parity residuals reconstruct Z^16 from 8 + 4 + 2 + 1 = 15
       scalar orbit samples with zero Gaussian matrix inversion.
     - Origin-free torsion-safe ROX overlap inverse: over finite torsion abelian groups
       Z/12Z and (Z/6Z)^2 on cyclic length N = 6k, BOTH 2-sum (I + S) and 3-sum (I + S + S^2)
       are singular, yet (I + S + S^2) - S(I + S) = I => x_i = z_i - y_{i+1} reconstructs every x_i
       with zero divisions, zero origin, and zero torsion loss alongside (lambda - (-1)^n) x_0 closing.
     - Nonunit carry-fiber moment divisibility (eq. 2e): when d = gcd(b, m) > 1 (ell = m/d),
       (M - sum_{j=0}^{ell-1} g(x_j) S_j) / (b/d) = sum_{j,k} k * w_{x_j + k*ell} decides signed-integer
       vs nonnegative-integer attainment ([0, (d - 1)*s]), catching fractional-moment impostors whose
       observed carry profile Y and total mass s are all nonnegative integers.

Architectural Notes:
  - Evaluation Order:
      1. Partial-domain availability (0 not in d^T * A^(-1)(b)) and Smith modular divisibility
         MUST be tested on the full affine fiber BEFORE evaluating a target at one particular
         representative x_0 or solving over Q; otherwise poles on x_0 + ker_Z(A) and prime-power
         Bockstein obstructions are silently missed.
      2. In composed maps R o p, retaining both pure universal images (forall_p(E), forall_p(K \ E))
         alongside B_p(E) MUST precede applying R; pushing B_p(E) forward alone predicts empty
         ambiguity on E = {0, 1, 4, 5} where true B_{R o p}(E) = {0, 1}.
      3. In nonunit carry profiles d = gcd(b, m) > 1, checking (b/d)-divisibility and [0, (d-1)*s]
         bounds on the within-class carry moment MUST follow residue-sum chain inversion; integer Y
         and nonnegative integer S_j alone admit fractional-moment rational impostors.
  - Minimal Interface:
      Reducing N carry observations requires at most 2 extreme bounds; completing 4 integer H
      columns + 6 prime valuations on V = (1..15, 0) requires 6 residual weights; reconstructing
      any centered Z^16 orbit state requires 8 + 4 + 2 + 1 = 15 scalar samples; local torsion-safe
      ROX recovery requires 1 adjacent triple sum z_i and 1 shifted pair sum y_{i+1}.
  - SCOPE GUARD:
      Unimodular diagonalization certifies linear Z-modules; dyadic antipodal_return requires both
      Walsh-image divisibility by m = 8 and opposed-channel parity compatibility s_a === d_a (mod 2);
      twisted pair-only closing (lambda - (-1)^n) x_0 leaves a 1-parameter shift or torsion kernel
      whenever lambda - (-1)^n vanishes or shares a divisor with the group exponent.

License: Apache-2.0 (pure Python 3.9+ standard library, zero external dependencies).
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
import math
import sys
from typing import Any, Dict, FrozenSet, List, Mapping, Optional, Sequence, Tuple

sys.dont_write_bytecode = True

IntMat = List[List[int]]
IntVec = List[int]
QVec = List[Fraction]


# ---------------------------------------------------------------------------
# Exact Matrix & Unimodular Diagonalization Engine (Zero Textbook Wrappers)
# ---------------------------------------------------------------------------


def mat_mul_z(a: Sequence[Sequence[int]], b: Sequence[Sequence[int]]) -> IntMat:
    """Exact integer matrix multiplication."""
    return [[sum(a[r][k] * b[k][c] for k in range(len(b))) for c in range(len(b[0]))] for r in range(len(a))]


def mat_vec_z(a: Sequence[Sequence[int]], x: Sequence[int]) -> IntVec:
    """Exact integer matrix-vector product."""
    return [sum(a[r][c] * x[c] for c in range(len(x))) for r in range(len(a))]


def det_z(mat: Sequence[Sequence[int]]) -> int:
    """Exact integer determinant via fraction-free/rational pivot elimination."""
    n = len(mat)
    work = [[Fraction(v) for v in row] for row in mat]
    acc = Fraction(1)
    for col in range(n):
        piv = next((r for r in range(col, n) if work[r][col] != 0), None)
        if piv is None:
            return 0
        if piv != col:
            work[col], work[piv] = work[piv], work[col]
            acc = -acc
        pv = work[col][col]
        acc *= pv
        for r in range(col + 1, n):
            if work[r][col] != 0:
                fac = work[r][col] / pv
                for c in range(col + 1, n):
                    work[r][c] -= fac * work[col][c]
    assert acc.denominator == 1
    return int(acc)


def integer_diagonalization(
    matrix: Sequence[Sequence[int]],
    enforce_divisibilitychain: bool = False,
) -> Dict[str, Any]:
    """Compute unimodular U, V (det = +-1) and diagonal D = U * A * V over Z.

    When enforce_divisibilitychain=True, additionally enforces Smith divisibility
    d_1 | d_2 | ... | d_r > 0 across diagonal pivots.
    """
    m = len(matrix)
    n = len(matrix[0]) if m else 0
    d = [[int(matrix[r][c]) for c in range(n)] for r in range(m)]
    u = [[int(r == c) for c in range(m)] for r in range(m)]
    v = [[int(r == c) for c in range(n)] for r in range(n)]

    def swap_row(i: int, j: int) -> None:
        if i != j:
            d[i], d[j] = d[j], d[i]
            u[i], u[j] = u[j], u[i]

    def swap_col(i: int, j: int) -> None:
        if i != j:
            for mat in (d, v):
                for row in mat:
                    row[i], row[j] = row[j], row[i]

    def add_row(target: int, src: int, scale: int) -> None:
        if scale != 0:
            d[target] = [a + scale * b for a, b in zip(d[target], d[src])]
            u[target] = [a + scale * b for a, b in zip(u[target], u[src])]

    def add_col(target: int, src: int, scale: int) -> None:
        if scale != 0:
            for mat in (d, v):
                for row in mat:
                    row[target] += scale * row[src]

    k = 0
    while k < min(m, n):
        candidates = [(abs(d[r][c]), r, c) for r in range(k, m) for c in range(k, n) if d[r][c] != 0]
        if not candidates:
            break
        _, pi, pj = min(candidates)
        swap_row(k, pi)
        swap_col(k, pj)

        while True:
            row_hit = next((r for r in range(k + 1, m) if d[r][k] != 0), None)
            if row_hit is not None:
                q, rem = divmod(d[row_hit][k], d[k][k])
                add_row(row_hit, k, -q)
                if rem != 0:
                    swap_row(row_hit, k)
                continue
            col_hit = next((c for c in range(k + 1, n) if d[k][c] != 0), None)
            if col_hit is not None:
                q, rem = divmod(d[k][col_hit], d[k][k])
                add_col(col_hit, k, -q)
                if rem != 0:
                    swap_col(col_hit, k)
                continue
            if enforce_divisibilitychain:
                bad = next(
                    ((r, c) for r in range(k + 1, m) for c in range(k + 1, n) if d[r][c] % d[k][k] != 0),
                    None,
                )
                if bad is not None:
                    add_row(k, bad[0], 1)
                    continue
            break

        if d[k][k] < 0:
            d[k] = [-x for x in d[k]]
            u[k] = [-x for x in u[k]]
        k += 1

    return {"U": u, "D": d, "V": v, "rank": k, "pivots": [d[i][i] for i in range(k)]}


def rational_nullspace_solve(
    matrix: Sequence[Sequence[int | Fraction]],
    rhs: Sequence[int | Fraction],
) -> Dict[str, Any]:
    """Exact rational affine solver returning particular + nullspace basis or inconsistency dual."""
    m = len(matrix)
    n = len(matrix[0]) if m else 0
    rows = [[Fraction(v) for v in row] for row in matrix]
    w_dual = [[Fraction(int(i == j)) for j in range(m)] for i in range(m)]
    pivots: List[int] = []
    for col in range(n):
        at = len(pivots)
        piv = next((r for r in range(at, m) if rows[r][col] != 0), None)
        if piv is None:
            continue
        rows[at], rows[piv] = rows[piv], rows[at]
        w_dual[at], w_dual[piv] = w_dual[piv], w_dual[at]
        sc = rows[at][col]
        rows[at] = [v / sc for v in rows[at]]
        w_dual[at] = [v / sc for v in w_dual[at]]
        for r in range(m):
            if r != at and rows[r][col] != 0:
                fac = rows[r][col]
                rows[r] = [a - fac * b for a, b in zip(rows[r], rows[at])]
                w_dual[r] = [a - fac * b for a, b in zip(w_dual[r], w_dual[at])]
        pivots.append(col)

    rhs_trans = [sum((w_dual[r][c] * Fraction(rhs[c]) for c in range(m)), Fraction(0)) for r in range(m)]
    for r in range(len(pivots), m):
        if rhs_trans[r] != 0:
            return {"status": "inconsistent", "dual_witness": w_dual[r], "residual": rhs_trans[r]}

    part = [Fraction(0)] * n
    for idx, col in enumerate(pivots):
        part[col] = rhs_trans[idx]
    basis: List[QVec] = []
    for free in range(n):
        if free not in pivots:
            vec = [Fraction(int(j == free)) for j in range(n)]
            for idx, col in enumerate(pivots):
                vec[col] = -rows[idx][free]
            basis.append(vec)
    return {"status": "unique" if not basis else "family", "particular": part, "basis": basis}


# ---------------------------------------------------------------------------
# Section 1: Situated Five-Class Target Solver & Singular Hidden Feedback
# ---------------------------------------------------------------------------


def situated_target_determination(
    matrix: Sequence[Sequence[int]],
    rhs: Sequence[int],
    target_num: Sequence[int],
    target_den: Optional[Sequence[int]] = None,
) -> Dict[str, Any]:
    """Classify target q(x) = t^T*x (or partial ratio (t^T*x)/(d^T*x) when target_den is given)
    on the integer fiber {x in Z^n : A*x = b} into one of the five situated classes:
      1. FORCED_WITHOUT_SOURCE_RECOVERY
      2. UNIQUE_SOURCE
      3. PROGRESSION
      4. INCONSISTENT (subtyped into INCONSISTENT_RATIONAL vs INCONSISTENT_MODULAR_TORSION)
      5. UNDEFINED_PARTIAL_DOMAIN
    """
    m, n = len(matrix), len(matrix[0])
    diag = integer_diagonalization(matrix, enforce_divisibilitychain=True)
    u_mat, d_mat, v_mat, rank, pivots = (
        diag["U"],
        diag["D"],
        diag["V"],
        diag["rank"],
        diag["pivots"],
    )
    b_tilde = mat_vec_z(u_mat, rhs)

    # First check Q-consistency (zero rows i >= rank) BEFORE checking modular torsion (i < rank)
    for i in range(rank, m):
        if b_tilde[i] != 0:
            return {
                "outcome": "INCONSISTENT",
                "inconsistency_kind": "INCONSISTENT_RATIONAL",
                "witness_row": u_mat[i],
                "lhs_annihilated": mat_vec_z([list(col) for col in zip(*matrix)], u_mat[i]),
                "rhs_discrepancy": b_tilde[i],
            }

    for i in range(rank):
        d_i = pivots[i]
        if b_tilde[i] % d_i != 0:
            z_q = [Fraction(b_tilde[j], pivots[j]) if j < rank else Fraction(0) for j in range(n)]
            x_q = [sum((Fraction(v_mat[r][c]) * z_q[c] for c in range(n)), Fraction(0)) for r in range(n)]
            return {
                "outcome": "INCONSISTENT",
                "inconsistency_kind": "INCONSISTENT_MODULAR_TORSION",
                "modulus": d_i,
                "witness_row": u_mat[i],
                "rational_solution": x_q,
                "rhs_residue_mod_d": b_tilde[i] % d_i,
            }

    z_int = [b_tilde[i] // pivots[i] if i < rank else 0 for i in range(n)]
    x0 = mat_vec_z(v_mat, z_int)
    ker_basis = [[v_mat[r][c] for r in range(n)] for c in range(rank, n)]

    # Partial-domain check MUST precede value return: does d^T*x vanish anywhere on x0 + ker_Z(A)?
    if target_den is not None:
        den_at_x0 = sum(target_den[j] * x0[j] for j in range(n))
        if not ker_basis:
            if den_at_x0 == 0:
                return {"outcome": "UNDEFINED_PARTIAL_DOMAIN", "pole_witness": x0, "value_at_x0": None}
        else:
            den_steps = [sum(target_den[j] * kb[j] for j in range(n)) for kb in ker_basis]
            den_diag = integer_diagonalization([den_steps])
            g_den = den_diag["pivots"][0] if den_diag["rank"] == 1 else 0
            if den_at_x0 == 0 or (g_den > 0 and den_at_x0 % g_den == 0):
                weights_den = [
                    den_diag["U"][0][0] * den_diag["V"][r_idx][0] for r_idx in range(len(ker_basis))
                ]
                step_vec = [
                    sum(weights_den[r_idx] * ker_basis[r_idx][c_idx] for r_idx in range(len(ker_basis)))
                    for c_idx in range(n)
                ]
                mult = 0 if den_at_x0 == 0 else -(den_at_x0 // g_den)
                pole_x = [x0[c_idx] + mult * step_vec[c_idx] for c_idx in range(n)]
                assert sum(target_den[j] * pole_x[j] for j in range(n)) == 0
                return {
                    "outcome": "UNDEFINED_PARTIAL_DOMAIN",
                    "pole_witness": pole_x,
                    "spurious_at_x0": (
                        Fraction(sum(target_num[j] * x0[j] for j in range(n)), den_at_x0)
                        if den_at_x0 != 0
                        else None
                    ),
                }

    base_val = sum(target_num[j] * x0[j] for j in range(n))
    if not ker_basis:
        return {
            "outcome": "UNIQUE_SOURCE",
            "value": base_val if target_den is None else Fraction(base_val, sum(target_den[j] * x0[j] for j in range(n))),
            "particular_source": x0,
            "kernel_rank": 0,
        }

    # Project kernel basis onto target_num via 1 x r unimodular diagonalization
    proj_vals = [sum(target_num[j] * kb[j] for j in range(n)) for kb in ker_basis]
    proj_diag = integer_diagonalization([proj_vals])
    if proj_diag["rank"] == 0:
        return {
            "outcome": "FORCED_WITHOUT_SOURCE_RECOVERY",
            "value": base_val,
            "particular_source": x0,
            "kernel_basis": ker_basis,
            "kernel_rank": len(ker_basis),
        }

    g_step = proj_diag["pivots"][0]
    k_weights = [proj_diag["U"][0][0] * proj_diag["V"][r_idx][0] for r_idx in range(len(ker_basis))]
    step_witness = [
        sum(k_weights[r_idx] * ker_basis[r_idx][c_idx] for r_idx in range(len(ker_basis)))
        for c_idx in range(n)
    ]
    return {
        "outcome": "PROGRESSION",
        "base_value": base_val % g_step,
        "value_at_x0": base_val,
        "step": g_step,
        "step_witness": step_witness,
        "particular_source": x0,
        "kernel_basis": ker_basis,
    }


def singular_feedback_response(
    direct_a: Sequence[Sequence[int | Fraction]],
    hidden_to_out_b: Sequence[Sequence[int | Fraction]],
    in_to_hidden_c: Sequence[Sequence[int | Fraction]],
    feedback_d: Sequence[Sequence[int | Fraction]],
    source_x: Sequence[int | Fraction],
) -> Dict[str, Any]:
    """Solve singular hidden feedback (I - D)*y = C*x, o = A*x + B*y over Q,
    retaining hidden nullspace ker(I - D) while testing B * ker(I - D) == 0.
    """
    k_dim = len(feedback_d)
    x_q = [Fraction(v) for v in source_x]
    i_minus_d = [
        [Fraction(int(r == c)) - Fraction(feedback_d[r][c]) for c in range(k_dim)]
        for r in range(k_dim)
    ]
    cx = [sum((Fraction(in_to_hidden_c[r][c]) * x_q[c] for c in range(len(x_q))), Fraction(0)) for r in range(k_dim)]
    hid = rational_nullspace_solve(i_minus_d, cx)
    if hid["status"] == "inconsistent":
        return {"status": "INCONSISTENT_FEEDBACK", "hidden": hid}

    ax = [sum((Fraction(direct_a[r][c]) * x_q[c] for c in range(len(x_q))), Fraction(0)) for r in range(len(direct_a))]
    by0 = [
        sum((Fraction(hidden_to_out_b[r][c]) * hid["particular"][c] for c in range(k_dim)), Fraction(0))
        for r in range(len(direct_a))
    ]
    out_part = [a + b for a, b in zip(ax, by0)]
    out_gens = [
        [sum((Fraction(hidden_to_out_b[r][c]) * kv[c] for c in range(k_dim)), Fraction(0)) for r in range(len(direct_a))]
        for kv in hid["basis"]
    ]
    forced = all(all(v == 0 for v in gen) for gen in out_gens)
    return {
        "status": "FORCED_OUTPUT_SINGULAR_HIDDEN" if (forced and hid["basis"]) else ("FORCED_UNIQUE_HIDDEN" if forced else "UNFORCED_OUTPUT_FAMILY"),
        "output_particular": out_part,
        "output_generators": out_gens,
        "hidden_kernel_dim": len(hid["basis"]),
        "hidden_particular": hid["particular"],
    }


def verify_section1_five_classes_and_feedback() -> Dict[str, Any]:
    """Verify all 5 situated target outcomes + singular hidden feedback + cyclic Fano 2 & 3 torsion."""
    # (i) FORCED_WITHOUT_SOURCE_RECOVERY: A = [[1, 2, -1], [2, 4, -2]]? Better: rank-2 in Z^3
    a_under = [[1, 1, 1], [1, -1, 3]]  # ker_Z spanned by (-2, 1, 1)
    b_under = [6, 4]
    # Target t = [2, 0, 4] = [1,1,1] + [1,-1,3] annihilates (-2, 1, 1): 2*(-2) + 0 + 4*1 = 0
    r_forced = situated_target_determination(a_under, b_under, [2, 0, 4])
    assert r_forced["outcome"] == "FORCED_WITHOUT_SOURCE_RECOVERY"
    assert r_forced["value"] == 10 and r_forced["kernel_rank"] == 1
    for z_mul in (-3, 0, 5):
        x_alt = [r_forced["particular_source"][j] + z_mul * r_forced["kernel_basis"][0][j] for j in range(3)]
        assert mat_vec_z(a_under, x_alt) == b_under
        assert sum(t * xv for t, xv in zip([2, 0, 4], x_alt)) == 10

    # Singular hidden feedback: I - D = [[1, -1], [-1, 1]] (det == 0, ker spanned by (1, 1)),
    # C = [[1, 0], [-1, 0]], B = [[3, -3]] so B * (1, 1)^T == 0 -> output uniquely forced
    fb_res = singular_feedback_response(
        direct_a=[[2, 1]],
        hidden_to_out_b=[[3, -3]],
        in_to_hidden_c=[[1, 0], [-1, 0]],
        feedback_d=[[0, 1], [1, 0]],
        source_x=[4, -1],
    )
    assert fb_res["status"] == "FORCED_OUTPUT_SINGULAR_HIDDEN"
    assert fb_res["hidden_kernel_dim"] == 1 and fb_res["output_particular"] == [Fraction(19)]

    # (ii) UNIQUE_SOURCE: full-rank unimodular/invertible integer system
    a_uniq = [[2, 1], [5, 3]]
    r_uniq = situated_target_determination(a_uniq, [7, 19], [3, -2])
    assert r_uniq["outcome"] == "UNIQUE_SOURCE" and r_uniq["particular_source"] == [2, 3] and r_uniq["value"] == 0

    # (iii) PROGRESSION: target t = [1, 2, 0] on a_under*x = b_under -> step |-2 + 2|? Pick t = [1, 0, 1]:
    # (-2, 1, 1) . (1, 0, 1) = -1 -> pick a system with non-unit progression step g = 6:
    a_prog = [[1, 2, 3]]  # ker_Z has rank 2
    r_prog = situated_target_determination(a_prog, [10], [4, 8, 6])
    # Note (4,8,6) = 4*(1,2,3) - (0,0,6) -> mod 6 fixed to 4*10 = 40 === 4 (mod 6), step = 6
    assert r_prog["outcome"] == "PROGRESSION" and r_prog["step"] == 6 and r_prog["base_value"] == 4
    assert mat_vec_z(a_prog, r_prog["step_witness"]) == [0]
    assert sum(t * w for t, w in zip([4, 8, 6], r_prog["step_witness"])) == 6

    # (iv-a) INCONSISTENT_RATIONAL: contradictory equations x + y = 3, 2x + 2y = 7
    r_inc_q = situated_target_determination([[1, 1], [2, 2]], [3, 7], [1, 0])
    assert r_inc_q["outcome"] == "INCONSISTENT" and r_inc_q["inconsistency_kind"] == "INCONSISTENT_RATIONAL"
    assert r_inc_q["lhs_annihilated"] == [0, 0] and r_inc_q["rhs_discrepancy"] != 0

    # (iv-b) INCONSISTENT_MODULAR_TORSION on cyclic Fano incidence (|det| = 24 = 3 * 2^3)
    fano_row = [1, 1, 0, 1, 0, 0, 0]
    l_fano = [[fano_row[(r - c) % 7] for c in range(7)] for r in range(7)]
    fano_diag = integer_diagonalization(l_fano, enforce_divisibilitychain=True)
    assert abs(det_z(l_fano)) == 24
    assert fano_diag["pivots"] == [1, 1, 1, 1, 2, 2, 6]
    assert mat_mul_z(mat_mul_z(fano_diag["U"], l_fano), fano_diag["V"]) == fano_diag["D"]

    # Bockstein 2-torsion witness: a_2 = [0, 1, 1, 1, 0, 1, 0] in ker_{F_2}(L_Fano), b_2 = (L_Fano * a_2) // 2
    a_fano_2 = [0, 1, 1, 1, 0, 1, 0]
    b_fano_2 = [v // 2 for v in mat_vec_z(l_fano, a_fano_2)]
    r_fano_2 = situated_target_determination(l_fano, b_fano_2, [1, 0, 0, 0, 0, 0, 0])
    assert r_fano_2["outcome"] == "INCONSISTENT"
    assert r_fano_2["inconsistency_kind"] == "INCONSISTENT_MODULAR_TORSION"
    assert r_fano_2["modulus"] in (2, 6) and r_fano_2["modulus"] % 2 == 0

    # Bockstein 3-torsion witness: a_3 = [1, 1, 1, 1, 1, 1, 1] in ker_{F_3}(L_Fano), b_3 = (L_Fano * a_3) // 3
    a_fano_3 = [1, 1, 1, 1, 1, 1, 1]
    b_fano_3 = [v // 3 for v in mat_vec_z(l_fano, a_fano_3)]
    r_fano_3 = situated_target_determination(l_fano, b_fano_3, [1, 0, 0, 0, 0, 0, 0])
    assert r_fano_3["outcome"] == "INCONSISTENT"
    assert r_fano_3["inconsistency_kind"] == "INCONSISTENT_MODULAR_TORSION"
    assert r_fano_3["modulus"] == 6 and r_fano_3["rhs_residue_mod_d"] % 3 != 0

    # (v) UNDEFINED_PARTIAL_DOMAIN: on a_under*x = b_under, x_0 has d^T*x_0 != 0,
    # yet another member pole_witness in A^(-1)(b) hits denominator d^T*pole_witness == 0
    # Here x_0 for a_under=[1,1,1],[1,-1,3], b=[6,4]: ker_Z = [(-2, 1, 1)].
    # Choose denominator d = [1, 2, 0]: on (-2, 1, 1), d . k = -2 + 2 = 0? No, choose d = [0, 1, 0]:
    # d . (-2, 1, 1) = 1, so y = x_1 sweeps all of Z, hitting x_1 == 0 at pole_witness = (8, 0, -2)
    r_undef = situated_target_determination(a_under, b_under, [2, 0, 4], target_den=[0, 1, 0])
    assert r_undef["outcome"] == "UNDEFINED_PARTIAL_DOMAIN"
    assert mat_vec_z(a_under, r_undef["pole_witness"]) == b_under
    assert r_undef["pole_witness"][1] == 0 and r_undef["spurious_at_x0"] is not None

    return {
        "outcomes_verified": [
            r_forced["outcome"],
            r_uniq["outcome"],
            r_prog["outcome"],
            r_fano_2["inconsistency_kind"],
            r_fano_3["inconsistency_kind"],
            r_undef["outcome"],
        ],
        "singular_feedback_status": fb_res["status"],
        "fano_invariant_factors": fano_diag["pivots"],
        "partial_domain_pole_witness": r_undef["pole_witness"],
    }


# ---------------------------------------------------------------------------
# Section 2: Two-Bound Carry Reduction, Diophantine Intersection & B_{R o p}(E)
# ---------------------------------------------------------------------------


def reduce_carry_observations(observations: Sequence[Tuple[int, int, int]]) -> Dict[str, Any]:
    """Reduce an arbitrary finite list of carry readings (m_i, h_i, q_i) representing
    floor((u + h_i) / m_i) == q_i to [L, U] certified by at most 2 extreme observations.
    """
    low_val: Optional[int] = None
    high_val: Optional[int] = None
    low_idx: Optional[int] = None
    high_idx: Optional[int] = None
    for idx, (m_i, h_i, q_i) in enumerate(observations):
        if m_i < 1 or not (0 <= h_i < m_i):
            raise ValueError("Carry reading requires m_i >= 1 and 0 <= h_i < m_i")
        lo = m_i * q_i - h_i
        hi = m_i * (q_i + 1) - h_i - 1
        if low_val is None or lo > low_val:
            low_val, low_idx = lo, idx
        if high_val is None or hi < high_val:
            high_val, high_idx = hi, idx
    assert low_val is not None and high_val is not None
    cert_indices = tuple(dict.fromkeys(i for i in (low_idx, high_idx) if i is not None))
    assert len(cert_indices) <= 2
    count = max(0, high_val - low_val + 1)
    return {
        "interval": (low_val, high_val),
        "count": count,
        "extreme_certificate_indices": cert_indices,
    }


def intersect_progression_with_interval(
    prog_record: Mapping[str, Any],
    lower: int,
    upper: int,
) -> Dict[str, Any]:
    """Intersect progression v_at_x0 + step * Z with [lower, upper] and lift source witnesses."""
    v_x0 = int(prog_record["value_at_x0"])
    step = int(prog_record["step"])
    k_lo = -((-(lower - v_x0)) // step)  # ceil((lower - v_x0) / step)
    k_hi = (upper - v_x0) // step        # floor((upper - v_x0) / step)
    if k_lo > k_hi:
        return {"count": 0, "values": [], "source_witnesses": []}
    values = [v_x0 + k * step for k in range(k_lo, k_hi + 1)]
    x0 = prog_record["particular_source"]
    w_step = prog_record["step_witness"]
    witnesses = [[x0[j] + k * w_step[j] for j in range(len(x0))] for k in range(k_lo, k_hi + 1)]
    return {"count": len(values), "values": values, "source_witnesses": witnesses}


def composed_ambiguity_boundary(
    p_map: Sequence[int],
    r_map: Sequence[int],
    subset_e: FrozenSet[int],
) -> Tuple[Tuple[int, ...], Tuple[int, ...], Tuple[int, ...]]:
    """Return (direct B_{R o p}(E), formula RHS, naive exists_R(B_p(E))) on finite K."""
    k_dom = frozenset(range(len(p_map)))
    comp_e = k_dom - subset_e
    rp_map = [r_map[p_map[x]] for x in range(len(p_map))]

    def exists_img(mp: Sequence[int], sub: FrozenSet[int]) -> FrozenSet[int]:
        return frozenset(mp[x] for x in sub)

    def forall_img(mp: Sequence[int], dom: FrozenSet[int], sub: FrozenSet[int]) -> FrozenSet[int]:
        cod = frozenset(mp[x] for x in dom)
        return frozenset(y for y in cod if all(x in sub for x in dom if mp[x] == y))

    direct_b = exists_img(rp_map, subset_e) & exists_img(rp_map, comp_e)
    b_p = exists_img(p_map, subset_e) & exists_img(p_map, comp_e)
    naive_push = exists_img(r_map, b_p)
    rhs_b = naive_push | (
        exists_img(r_map, forall_img(p_map, k_dom, subset_e))
        & exists_img(r_map, forall_img(p_map, k_dom, comp_e))
    )
    return tuple(sorted(direct_b)), tuple(sorted(rhs_b)), tuple(sorted(naive_push))


def verify_section2_carry_progression_and_ambiguity() -> Dict[str, Any]:
    """Verify 2-bound carry reduction, 2x - 3y = 1 intersection -> u = 18, (11, 7),
    and exhaustive Composed Ambiguity Boundary law across all 256 subsets of |K| = 8.
    """
    # 1. Diophantine 2x - 3y = 1, target u = x + y in 3 + 5*Z, carries Phi_7(u)_4 = 3 & Phi_5(u)_0 = 3
    prog_u = situated_target_determination([[2, -3]], [1], [1, 1])
    assert prog_u["outcome"] == "PROGRESSION"
    assert prog_u["base_value"] == 3 and prog_u["step"] == 5

    two_carries = reduce_carry_observations([(7, 4, 3), (5, 0, 3)])
    assert two_carries["interval"] == (17, 19)
    assert len(two_carries["extreme_certificate_indices"]) == 2

    # Also verify a 7-observation family reduces to <= 2 extreme indices and matches [L, U]
    seven_obs = [(7, 4, 3), (5, 0, 3), (9, 2, 2), (11, 5, 2), (6, 1, 3), (12, 7, 2), (10, 8, 2)]
    many_carries = reduce_carry_observations(seven_obs)
    assert many_carries["interval"] == (17, 19) and len(many_carries["extreme_certificate_indices"]) <= 2
    ext_pair = [seven_obs[i] for i in many_carries["extreme_certificate_indices"]]
    assert reduce_carry_observations(ext_pair)["interval"] == many_carries["interval"]

    inter = intersect_progression_with_interval(prog_u, *two_carries["interval"])
    assert inter["count"] == 1 and inter["values"] == [18] and inter["source_witnesses"] == [[11, 7]]
    x_sol, y_sol = inter["source_witnesses"][0]
    assert 2 * x_sol - 3 * y_sol == 1 and x_sol + y_sol == 18
    assert (18 + 4) // 7 == 3 and (18 + 0) // 5 == 3

    # 2. Exhaustive Composed Ambiguity Boundary law across all 2^8 = 256 subsets of K = {0..7}
    p_map = [0, 0, 1, 1, 2, 2, 3, 3]
    r_map = [0, 0, 1, 1]
    collision_defect_count = 0
    for mask in range(1 << 8):
        sub_e = frozenset(i for i in range(8) if (mask >> i) & 1)
        lhs_b, rhs_b, naive_b = composed_ambiguity_boundary(p_map, r_map, sub_e)
        assert lhs_b == rhs_b
        if naive_b != lhs_b:
            collision_defect_count += 1

    # Pure-fiber collision canary E = {0, 1, 4, 5}: B_p(E) == (), yet B_{R o p}(E) == (0, 1)
    canary_lhs, canary_rhs, canary_naive = composed_ambiguity_boundary(
        p_map, r_map, frozenset({0, 1, 4, 5})
    )
    assert canary_naive == () and canary_lhs == canary_rhs == (0, 1)
    assert collision_defect_count > 0

    return {
        "carry_interval": two_carries["interval"],
        "pinned_u": inter["values"][0],
        "pinned_xy": inter["source_witnesses"][0],
        "ambiguity_subsets_verified": 256,
        "pure_fiber_collision_defects_caught": collision_defect_count,
        "canary_pure_collision_boundary": list(canary_lhs),
    }


# ---------------------------------------------------------------------------
# Section 3: Division-Free Unimodular 16-Address H + Prime Valuation Inverse
# ---------------------------------------------------------------------------


def vp_int(n: int, p: int) -> int:
    """Exact prime exponent v_p(n) for positive integer n >= 1."""
    assert n >= 1
    cnt = 0
    cur = n
    while cur % p == 0:
        cur //= p
        cnt += 1
    return cnt


def build_16_address_h_prime_matrix() -> Tuple[Tuple[int, ...], IntMat]:
    """Construct the 16 x 16 integer matrix on V = (1, 2, ..., 15, 0):
    Rows 0..3   : integer bit-column sums t_0..t_3;
    Rows 4..9   : prime valuation sums e_p for p in (2, 3, 5, 7, 11, 13) on 1..15 (0 at v=0);
    Rows 10..15 : retained coordinates (w_9, w_10, w_12, w_14, w_15, w_0).
    """
    v_addrs = (*range(1, 16), 0)
    primes = (2, 3, 5, 7, 11, 13)
    retained = (9, 10, 12, 14, 15, 0)
    rows: IntMat = []
    for bit_j in range(4):
        rows.append([((v >> bit_j) & 1) for v in v_addrs])
    for p in primes:
        rows.append([vp_int(v, p) if v >= 1 else 0 for v in v_addrs])
    for ret_v in retained:
        rows.append([int(v == ret_v) for v in v_addrs])
    return v_addrs, rows


def division_free_16_inverse(readings_16: Sequence[int]) -> IntVec:
    """Division-free integer reconstruction of w on V = (1, ..., 15, 0) from
    (t_0..t_3, e_2..e_13, w_9, w_10, w_12, w_14, w_15, w_0).
    """
    t0, t1, t2, t3 = readings_16[0:4]
    e2, e3, e5, e7, e11, e13 = readings_16[4:10]
    w: Dict[int, int] = dict(zip((9, 10, 12, 14, 15, 0), readings_16[10:16]))
    w[5] = e5 - w[10] - w[15]
    w[7] = e7 - w[14]
    w[11] = e11
    w[13] = e13
    u36 = e3 - 2 * w[9] - w[12] - w[15]
    w[8] = t3 - (w[9] + w[10] + w[11] + w[12] + w[13] + w[14] + w[15])
    v46 = t2 - (w[5] + w[7] + w[12] + w[13] + w[14] + w[15])
    w[2] = t1 - u36 - (w[7] + w[10] + w[11] + w[14] + w[15])
    z46 = e2 - w[2] - 3 * w[8] - w[10] - 2 * w[12] - w[14]
    w[4] = z46 - v46
    w[6] = 2 * v46 - z46
    w[3] = u36 - w[6]
    w[1] = t0 - (w[3] + w[5] + w[7] + w[9] + w[11] + w[13] + w[15])
    return [w[v] for v in (*range(1, 16), 0)]


def verify_section3_16address_and_6address_unimodular() -> Dict[str, Any]:
    """Verify det(M_16) == +-1 on V = (1..15, 0), division-free signed reconstruction,
    and the 6x6 unimodular restriction on S = (4, 5, 6, 7, 8, 9) with dependent e_2, e_3 laws.
    """
    v_addrs, m16 = build_16_address_h_prime_matrix()
    det_m16 = det_z(m16)
    assert abs(det_m16) == 1
    diag16 = integer_diagonalization(m16, enforce_divisibilitychain=True)
    assert diag16["pivots"] == [1] * 16

    # Verify division-free inverse across all 16 unit vectors and signed test weights
    test_vectors_16 = [
        [int(i == j) for j in range(16)] for i in range(16)
    ] + [
        [3, -5, 2, 7, -1, 4, 0, -6, 8, -2, 5, -3, 1, 9, -4, 11],
        # Collision pair 2^2 * 4 * 9 = 144 vs 3 * 6 * 8 = 144 (identical H totals & prime marks)
        [0, 2, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
    ]
    for w_vec in test_vectors_16:
        y16 = mat_vec_z(m16, w_vec)
        assert division_free_16_inverse(y16) == w_vec

    # Confirm 2^2*4*9 and 3*6*8 share all 10 H+prime readings (rows 0..9) and differ in w_9
    y_144_a = mat_vec_z(m16, test_vectors_16[-2])
    y_144_b = mat_vec_z(m16, test_vectors_16[-1])
    assert y_144_a[:10] == y_144_b[:10] and y_144_a[10:] != y_144_b[10:]

    # 6-address restriction S = (4, 5, 6, 7, 8, 9) -> readings (t_0, t_1, t_2, t_3, e_5, e_7)
    s_addrs = (4, 5, 6, 7, 8, 9)
    m6: IntMat = [
        [((v >> bit_j) & 1) for v in s_addrs] for bit_j in range(4)
    ] + [
        [vp_int(v, 5) for v in s_addrs],
        [vp_int(v, 7) for v in s_addrs],
    ]
    det_m6 = det_z(m6)
    assert abs(det_m6) == 1

    for w6 in (
        [2, -3, 5, -1, 4, -2],
        [2, 0, 0, 0, 0, 2],  # 4^2 * 9^2 = 1296
        [0, 0, 4, 0, 0, 0],  # 6^4 = 1296
    ):
        t0, t1, t2, t3, e5, e7 = mat_vec_z(m6, w6)
        e2 = sum(vp_int(s_addrs[i], 2) * w6[i] for i in range(6))
        e3 = sum(vp_int(s_addrs[i], 3) * w6[i] for i in range(6))
        assert e2 == 2 * t2 - t1 + 3 * t3 - 3 * t0 + e5 + 2 * e7
        assert e3 == 2 * t0 + t1 - 2 * e5 - 3 * e7
        rec_w6 = [
            t2 - t1 - e5,
            e5,
            t1 - e7,
            e7,
            t3 - t0 + e5 + e7,
            t0 - e5 - e7,
        ]
        assert rec_w6 == w6

    return {
        "addresses_V": list(v_addrs),
        "det_M16": det_m16,
        "det_M6_on_4_to_9": det_m6,
        "collision_144_shared_h_prime_10": y_144_a[:10],
    }


# ---------------------------------------------------------------------------
# Section 4: Nega-Cyclic Walsh Dyadic Solver, ROX Torsion Inverse & Carry (2e)
# ---------------------------------------------------------------------------


def walsh8(vec: Sequence[int]) -> IntVec:
    """8-point Walsh-Hadamard transform H * vec (H^2 = 8 * I_8)."""
    return [
        sum(((-1) if (bin(a & t).count("1") & 1) else 1) * vec[t] for t in range(8))
        for a in range(8)
    ]


def antipodal_return(symmetric_u: Sequence[int], antisymmetric_v: Sequence[int]) -> IntVec:
    """Exact integer Walsh-image and opposed-channel parity-residual inverse (readers.py):
    Reconstructs x in Z^16 from U = H*(x_a + x_{a+8}) and V = H*(x_a - x_{a+8}), rejecting
    both non-divisible Walsh preimages and opposed-channel parity mismatches s_a !== d_a (mod 2).
    """
    if len(symmetric_u) != 8 or len(antisymmetric_v) != 8:
        raise ValueError("Require 8-element symmetric and antisymmetric Walsh channels")
    hu = walsh8(symmetric_u)
    hv = walsh8(antisymmetric_v)
    if any(val % 8 != 0 for val in hu + hv):
        raise ValueError("Walsh inverse lies outside the integer lattice image")
    sums = [val // 8 for val in hu]
    diffs = [val // 8 for val in hv]
    if any((s_a - d_a) % 2 != 0 for s_a, d_a in zip(sums, diffs)):
        raise ValueError("Opposed Walsh channels violate parity residual s_a === d_a (mod 2)")
    out = [(s_a + d_a) // 2 for s_a, d_a in zip(sums, diffs)] + [
        (s_a - d_a) // 2 for s_a, d_a in zip(sums, diffs)
    ]
    assert walsh8([out[a] + out[a + 8] for a in range(8)]) == list(symmetric_u)
    assert walsh8([out[a] - out[a + 8] for a in range(8)]) == list(antisymmetric_v)
    return out


def _negacyclic_mul_z(a: Sequence[int], b: Sequence[int]) -> IntVec:
    """Multiply two polynomials in Z[X] / (X^m + 1) with zero divisions."""
    m = len(a)
    assert len(b) == m
    res = [0] * m
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            if i + j < m:
                res[i + j] += ai * bj
            else:
                res[i + j - m] -= ai * bj
    return res


def _negacyclic_thue_morse_inverse(obs_slice: Sequence[int]) -> IntVec:
    """Invert m-step Thue-Morse nega-cyclic channel in Z[X]/(X^m + 1) (m = 2^k in {2, 4, 8})
    using exact polynomial identity:
        [(-1)^(k+1) * X * prod_{s=0}^{k-1} (1 - X^(2^s))]
        * [((-1)^k * X^(m-1)) * prod_{s=0}^{k-1} (1 + X^(2^s))^(s+1)] === m  (mod X^m + 1),
    with ZERO matrix inversion.
    """
    m = len(obs_slice)
    assert m >= 2 and (m & (m - 1)) == 0
    k_log = m.bit_length() - 1
    psi = [obs_slice[0], *[-obs_slice[m - k] for k in range(1, m)]]
    # Multiply by (-1)^k * X^(m - 1) mod (X^m + 1)
    signed_xm1 = [0] * (m - 1) + [(-1) ** k_log]
    cur = _negacyclic_mul_z(psi, signed_xm1)
    s_bit = 0
    while (1 << s_bit) < m:
        step_deg = 1 << s_bit
        fac = [0] * m
        fac[0] = 1
        fac[step_deg] = 1
        for _ in range(s_bit + 1):
            cur = _negacyclic_mul_z(cur, fac)
        s_bit += 1
    if any(val % m != 0 for val in cur):
        raise ValueError("Nega-cyclic channel fails integer divisibility by block size")
    return [val // m for val in cur]


def dyadic16_orbit_readings(x_state: Sequence[int]) -> IntVec:
    """Return [total] + 8 steps of V_7 + 4 steps of U_7 + 2 steps of U_3 + 1 step of U_1
    (total + (8 + 4 + 2 + 1) = 16 scalar readings) under forward cyclic rotation of Z^16.
    """
    assert len(x_state) == 16
    cur = list(x_state)
    u_hist: List[IntVec] = []
    v_hist: List[IntVec] = []
    for _ in range(8):
        sums = [cur[a] + cur[a + 8] for a in range(8)]
        diffs = [cur[a] - cur[a + 8] for a in range(8)]
        u_hist.append(walsh8(sums))
        v_hist.append(walsh8(diffs))
        cur = [cur[-1], *cur[:-1]]

    readings = [
        sum(x_state),
        *[v_hist[t][7] for t in range(8)],   # 8 successive steps of 8th antisymmetric
        *[u_hist[t][7] for t in range(4)],   # 4 successive steps of 8th symmetric
        *[u_hist[t][3] for t in range(2)],   # 2 successive steps of 4th symmetric
        u_hist[0][1],                        # 1 step of 2nd symmetric
    ]
    assert len(readings) == 1 + (8 + 4 + 2 + 1) == 16
    return readings


def dyadic16_walsh_resolvent_return(readings_16: Sequence[int]) -> IntVec:
    """Reconstruct x in Z^16 from [total] + (8 + 4 + 2 + 1) dyadic orbit readings via
    nega-cyclic cyclotomic multipliers in Z[X]/(X^(2^k) + 1), dyadic butterfly unfolding,
    and antipodal_return parity-residual verification (zero Gaussian elimination).
    """
    if len(readings_16) != 16:
        raise ValueError("Require 16 dyadic orbit readings")
    tot = readings_16[0]
    d0 = _negacyclic_thue_morse_inverse(readings_16[1:9])
    s_minus_4 = _negacyclic_thue_morse_inverse(readings_16[9:13])
    q_minus_2 = _negacyclic_thue_morse_inverse(readings_16[13:15])
    u1_val = readings_16[15]

    if (tot + u1_val) % 2 != 0:
        raise ValueError("DC total and alternating U_1 violate mod-2 parity")
    q_plus_2 = [(tot + u1_val) // 2, (tot - u1_val) // 2]

    if any((qp + qm) % 2 != 0 for qp, qm in zip(q_plus_2, q_minus_2)):
        raise ValueError("Quarter-fold symmetric channels violate mod-2 parity")
    s_plus_4 = (
        [(q_plus_2[b] + q_minus_2[b]) // 2 for b in range(2)]
        + [(q_plus_2[b] - q_minus_2[b]) // 2 for b in range(2)]
    )

    if any((sp + sm) % 2 != 0 for sp, sm in zip(s_plus_4, s_minus_4)):
        raise ValueError("Half-fold symmetric channels violate mod-2 parity")
    s0 = (
        [(s_plus_4[b] + s_minus_4[b]) // 2 for b in range(4)]
        + [(s_plus_4[b] - s_minus_4[b]) // 2 for b in range(4)]
    )

    x_rec = antipodal_return(walsh8(s0), walsh8(d0))
    if dyadic16_orbit_readings(x_rec) != list(readings_16):
        raise ValueError("Orbit readings failed exact regeneration")
    return x_rec


def rox_overlap_torsion_inverse_mod(
    pair_sums_y: Sequence[int],
    triple_sums_z: Sequence[int],
    modulus: int,
) -> IntVec:
    """Origin-free torsion-safe ROX overlap inverse over Z / modulus Z:
    Both (I + S) and (I + S + S^2) are singular on cyclic length N = 6*k, yet
    (I + S + S^2) - S*(I + S) == I recovers x_i = (z_i - y_{(i + 1) mod N}) mod modulus
    with zero divisions, zero origin, and zero torsion loss.
    """
    n_len = len(pair_sums_y)
    assert len(triple_sums_z) == n_len and n_len >= 3
    return [(triple_sums_z[i] - pair_sums_y[(i + 1) % n_len]) % modulus for i in range(n_len)]


def nonunit_carry_fiber_attainment(
    m: int,
    b: int,
    profile_y: Sequence[int],
    total_mass: int,
) -> Dict[str, Any]:
    """Nonunit carry-fiber chain inverse & moment divisibility test:
    For d = gcd(b, m) > 1 and ell = m // d:
      1. Inverts residue-class sums S_j (j = 1..ell-1) by unimodular chain subtraction
         Y(m - d*j) - Y(m - d*j - 1) and S_0 = s - sum_{j>0} S_j, checking full Y regeneration;
      2. Computes within-class carry moment residual Delta_M = M - sum_{j=0}^{ell-1} g(x_j)*S_j;
      3. Decides signed-integer attainment ((b/d) | Delta_M) vs nonnegative-integer attainment
         (S_j >= 0 and 0 <= Delta_M / (b/d) <= (d - 1)*s), constructing explicit integer witnesses
         when attainable and rejecting fractional-moment rational impostors.
    """
    if m < 2 or b < 1 or len(profile_y) != m:
        raise ValueError("Require m >= 2, b >= 1, and length-m carry profile Y")
    d = math.gcd(b, m)
    ell = m // d
    b_over_d = b // d
    g_vec = [(b * x) // m for x in range(m)]
    r_vec = [(b * x) % m for x in range(m)]

    # Unique base representatives x_j in 0..ell-1 with r(x_j) == d * j
    base_rep = {r_vec[x]: x for x in range(ell)}
    assert len(base_rep) == ell

    m_zero = profile_y[0]
    s_classes = [0] * ell
    for j in range(1, ell):
        threshold_h = m - d * j
        s_classes[j] = profile_y[threshold_h] - profile_y[threshold_h - 1]
    s_classes[0] = total_mass - sum(s_classes[1:])

    # Verify (2c) profile regeneration Y(h) == M + sum_{j: d*j + h >= m} S_j
    regen_y = [
        m_zero + sum(s_classes[j] for j in range(1, ell) if d * j + h >= m)
        for h in range(m)
    ]
    if regen_y != list(profile_y):
        return {"status": "INCONSISTENT_PROFILE", "regenerated": regen_y}

    base_moment = sum(g_vec[base_rep[d * j]] * s_classes[j] for j in range(ell))
    delta_moment = m_zero - base_moment

    if d == 1:
        ok_z = delta_moment == 0
        ok_nn = ok_z and all(sj >= 0 for sj in s_classes)
        witness = [s_classes[r_vec[x] // d] for x in range(m)] if ok_z else None
        return {
            "status": "ATTAINED_NONNEGATIVE_Z" if ok_nn else ("ATTAINED_SIGNED_Z" if ok_z else "IMPOSSIBLE_Z"),
            "class_sums": s_classes,
            "moment_quotient": Fraction(0) if ok_z else Fraction(delta_moment, b_over_d),
            "witness": witness,
        }

    if delta_moment % b_over_d != 0:
        return {
            "status": "REJECTED_FRACTIONAL_CARRY_MOMENT",
            "class_sums": s_classes,
            "moment_residual": delta_moment,
            "required_divisor": b_over_d,
            "fractional_moment": Fraction(delta_moment, b_over_d),
            "witness": None,
        }

    q_mom = delta_moment // b_over_d
    # Construct signed-Z witness: place S_j at base_rep[d*j], then shift q_mom units 0 -> ell
    w_signed = [0] * m
    for j in range(ell):
        w_signed[base_rep[d * j]] = s_classes[j]
    w_signed[0] -= q_mom
    w_signed[ell] += q_mom

    nonneg_ok = all(sj >= 0 for sj in s_classes) and (0 <= q_mom <= (d - 1) * total_mass)
    if not nonneg_ok:
        return {
            "status": "ATTAINED_SIGNED_Z_ONLY",
            "class_sums": s_classes,
            "moment_quotient": q_mom,
            "nonneg_interval": (0, (d - 1) * total_mass),
            "signed_witness": w_signed,
        }

    # Construct explicit nonnegative integer witness w_nn in Z_{>= 0}^m by greedy height allocation
    w_nn = [0] * m
    rem_height = q_mom
    for j in range(ell):
        xj = base_rep[d * j]
        for _ in range(s_classes[j]):
            k_ht = min(d - 1, rem_height)
            w_nn[xj + k_ht * ell] += 1
            rem_height -= k_ht
    assert rem_height == 0 and all(v >= 0 for v in w_nn)
    return {
        "status": "ATTAINED_NONNEGATIVE_Z",
        "class_sums": s_classes,
        "moment_quotient": q_mom,
        "nonneg_interval": (0, (d - 1) * total_mass),
        "witness": w_nn,
    }


def verify_section4_dyadic_rox_and_carry_moment() -> Dict[str, Any]:
    """Verify:
      1. L_+ / L_- determinants (1 - t^8, 1 + t^8), exact operator polynomial resolvent
         (I - t*L_-)^(-1) == (1 + t^8)^(-1) * sum_{j=0}^7 t^j L_-^j, nega-cyclic Z^16 orbit
         reconstruction from 8 + 4 + 2 + 1 = 15 scalar readings (zero Gaussian elimination),
         and opposed-channel parity-residual rejection.
      2. Origin-free torsion-safe ROX overlap inverse x_i = z_i - y_{i+1} over Z/12Z
         and (Z/6Z)^2 on cyclic lengths N = 6, 12 where both (I + S) and (I + S + S^2) are
         singular, plus twisted (lambda - (-1)^n) x_0 closing.
      3. Nonunit carry-fiber moment divisibility (eqs. 2b-2e) on (m, b) = (6, 4) and (12, 9),
         catching integer-profile / integer-mass fractional-moment impostors.
    """
    h_mat = [[(-1) if (bin(a & t).count("1") & 1) else 1 for t in range(8)] for a in range(8)]
    e_plus = [[int((a - 1) % 8 == b) for b in range(8)] for a in range(8)]
    e_minus = [[-1 if (a == 0 and b == 7) else int(a > 0 and b == a - 1) for b in range(8)] for a in range(8)]

    he_plus_h = mat_mul_z(mat_mul_z(h_mat, e_plus), h_mat)
    he_minus_h = mat_mul_z(mat_mul_z(h_mat, e_minus), h_mat)
    l_plus_q = [[Fraction(he_plus_h[r][c], 8) for c in range(8)] for r in range(8)]
    l_minus_q = [[Fraction(he_minus_h[r][c], 8) for c in range(8)] for r in range(8)]

    # Verify L_+ and L_- preserve H*Z^8 and satisfy exact polynomial resolvent (1 + t^8)^(-1) sum_{j=0}^7 t^j L_-^j
    for col_j in range(8):
        hj = [Fraction(h_mat[r][col_j]) for r in range(8)]
        lp_hj = [sum((l_plus_q[r][c] * hj[c] for c in range(8)), Fraction(0)) for r in range(8)]
        lm_hj = [sum((l_minus_q[r][c] * hj[c] for c in range(8)), Fraction(0)) for r in range(8)]
        assert lp_hj == [Fraction(v) for v in walsh8([e_plus[r][col_j] for r in range(8)])]
        assert lm_hj == [Fraction(v) for v in walsh8([e_minus[r][col_j] for r in range(8)])]

    # Precompute powers L_-^0 .. L_-^8 and verify L_-^8 == -I_8 and exact polynomial resolvent:
    def mat_mul_q8(ma: List[QVec], mb: List[QVec]) -> List[QVec]:
        return [
            [sum((ma[r][k] * mb[k][c] for k in range(8)), Fraction(0)) for c in range(8)]
            for r in range(8)
        ]

    ident8_q = [[Fraction(int(r == c)) for c in range(8)] for r in range(8)]
    lm_powers: List[List[QVec]] = [ident8_q]
    for _ in range(8):
        lm_powers.append(mat_mul_q8(lm_powers[-1], l_minus_q))
    assert lm_powers[8] == [[-ident8_q[r][c] for c in range(8)] for r in range(8)]

    for t_val in (Fraction(1, 2), Fraction(-2, 3), Fraction(3, 2)):
        i_minus_t_lm = [[ident8_q[r][c] - t_val * l_minus_q[r][c] for c in range(8)] for r in range(8)]
        scale_res = Fraction(1) / (1 + (t_val ** 8))
        resolvent_m = [
            [
                scale_res * sum(((t_val ** j) * lm_powers[j][r][c] for j in range(8)), Fraction(0))
                for c in range(8)
            ]
            for r in range(8)
        ]
        assert mat_mul_q8(i_minus_t_lm, resolvent_m) == ident8_q

    # Verify det(I - t*L_+) == 1 - t^8 and det(I - t*L_-) == 1 + t^8 across 9 distinct t values
    for t_val in (
        Fraction(0), Fraction(1), Fraction(-1), Fraction(1, 2), Fraction(-1, 2),
        Fraction(2), Fraction(-2), Fraction(1, 3), Fraction(3, 2),
    ):
        for mat_l, expected_poly in ((l_plus_q, 1 - (t_val ** 8)), (l_minus_q, 1 + (t_val ** 8))):
            work = [[ident8_q[r][c] - t_val * mat_l[r][c] for c in range(8)] for r in range(8)]
            det_acc = Fraction(1)
            for col in range(8):
                piv = next((r for r in range(col, 8) if work[r][col] != 0), None)
                if piv is None:
                    det_acc = Fraction(0)
                    break
                if piv != col:
                    work[col], work[piv] = work[piv], work[col]
                    det_acc = -det_acc
                pv = work[col][col]
                det_acc *= pv
                for r in range(col + 1, 8):
                    if work[r][col] != 0:
                        fac = work[r][col] / pv
                        for c in range(col + 1, 8):
                            work[r][c] -= fac * work[col][c]
            assert det_acc == expected_poly

    # Reconstruct centered & general Z^16 states from 8+4+2+1=15 readings via nega-cyclic + antipodal_return
    centered_states = [
        [3, -1, 4, -2, 5, -5, 2, -6, 7, -3, 1, -4, 8, -9, 6, -6],
        [1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [10, -4, -3, 7, -2, 5, -8, 1, -6, 9, -11, 2, 4, -7, 3, 0],
    ]
    for x_true in centered_states:
        assert sum(x_true) == 0
        obs_15 = dyadic16_orbit_readings(x_true)[1:]
        assert dyadic16_walsh_resolvent_return([0, *obs_15]) == x_true

    # Verify both failure layers: (a) +1 on V_7(0) fails nega-cyclic mod-8 divisibility;
    # (b) shifting d_0 by +1 while keeping s fixed passes BOTH 8-point Walsh inversions yet fails
    #     antipodal_return's opposed-channel parity residual s_0 === d_0 (mod 2):
    caught_div = False
    bad_obs = [0, *(dyadic16_orbit_readings(centered_states[0])[1:])]
    bad_obs[1] += 1
    try:
        dyadic16_walsh_resolvent_return(bad_obs)
    except ValueError:
        caught_div = True
    assert caught_div

    caught_parity = False
    s_valid = [centered_states[0][a] + centered_states[0][a + 8] for a in range(8)]
    d_parity_mismatch = [centered_states[0][a] - centered_states[0][a + 8] for a in range(8)]
    d_parity_mismatch[0] += 1  # Valid integer Walsh vector H*d, but s_0 - d_0 is now odd
    try:
        antipodal_return(walsh8(s_valid), walsh8(d_parity_mismatch))
    except ValueError:
        caught_parity = True
    assert caught_parity

    # 4b. Origin-Free Torsion-Safe ROX Overlap Inverse over Z/12Z (N = 6, 12) and (Z/6Z)^2 (N = 6)
    rox_trials = 0
    for n_cyc, x_mod12 in (
        (6, [7, 11, 0, 6, 3, 9]),
        (12, [5, 2, 11, 6, 8, 1, 0, 9, 4, 3, 7, 10]),
    ):
        y_mod12 = [(x_mod12[i] + x_mod12[(i + 1) % n_cyc]) % 12 for i in range(n_cyc)]
        z_mod12 = [(x_mod12[i] + x_mod12[(i + 1) % n_cyc] + x_mod12[(i + 2) % n_cyc]) % 12 for i in range(n_cyc)]
        # Prove (I + S) is singular (killed by alternating (g, -g, ...)) and (I + S + S^2) is singular (period-3):
        x_alt_alias = [(x_mod12[i] + ((-1) ** i) * 5) % 12 for i in range(n_cyc)]
        x_tri_alias = [(x_mod12[i] + (3, 4, -7)[i % 3]) % 12 for i in range(n_cyc)]
        assert x_alt_alias != x_mod12 and x_tri_alias != x_mod12
        assert [(x_alt_alias[i] + x_alt_alias[(i + 1) % n_cyc]) % 12 for i in range(n_cyc)] == y_mod12
        assert [
            (x_tri_alias[i] + x_tri_alias[(i + 1) % n_cyc] + x_tri_alias[(i + 2) % n_cyc]) % 12
            for i in range(n_cyc)
        ] == z_mod12
        # Yet z_i - y_{i+1} reconstructs x_mod12 uniquely with 0 divisions and 0 torsion loss:
        assert rox_overlap_torsion_inverse_mod(y_mod12, z_mod12, 12) == x_mod12
        # Periodic even-N closing compatibility sum_{j=0}^{N-1} (-1)^(N-1-j) y_j === 0 (mod 12):
        alt_y_sum = sum(((-1) ** (n_cyc - 1 - j)) * y_mod12[j] for j in range(n_cyc)) % 12
        assert alt_y_sum == 0
        rox_trials += 1

    # Product torsion group (Z/6Z)^2 on N = 6 (both 2-torsion and 3-torsion in every coordinate):
    x_z6_sq = [(5, 3), (2, 0), (4, 5), (1, 2), (0, 4), (3, 1)]
    y_z6_sq = [
        ((x_z6_sq[i][0] + x_z6_sq[(i + 1) % 6][0]) % 6, (x_z6_sq[i][1] + x_z6_sq[(i + 1) % 6][1]) % 6)
        for i in range(6)
    ]
    z_z6_sq = [
        (
            (x_z6_sq[i][0] + x_z6_sq[(i + 1) % 6][0] + x_z6_sq[(i + 2) % 6][0]) % 6,
            (x_z6_sq[i][1] + x_z6_sq[(i + 1) % 6][1] + x_z6_sq[(i + 2) % 6][1]) % 6,
        )
        for i in range(6)
    ]
    rec_z6_sq = [
        ((z_z6_sq[i][0] - y_z6_sq[(i + 1) % 6][0]) % 6, (z_z6_sq[i][1] - y_z6_sq[(i + 1) % 6][1]) % 6)
        for i in range(6)
    ]
    assert rec_z6_sq == x_z6_sq
    rox_trials += 1

    # Twisted closing law (lambda - (-1)^n) x_0 == sum_{j=0}^{n-1} (-1)^(n-1-j) y_j:
    # On Z/12Z with odd n = 5 and periodic lambda = 1, 2*x_0 === RHS (mod 12) leaves 2-torsion {x_0, x_0 + 6},
    # whereas one local overlap z_0 - y_1 resolves the exact 2-torsion representative:
    x_odd5 = [7, 4, 11, 2, 9]
    y_odd5 = [(x_odd5[i] + x_odd5[(i + 1) % 5]) % 12 for i in range(5)]
    rhs_odd5 = sum(((-1) ** (4 - j)) * y_odd5[j] for j in range(5)) % 12
    assert (2 * x_odd5[0]) % 12 == rhs_odd5
    torsion_candidates_x0 = [c for c in range(12) if (2 * c) % 12 == rhs_odd5]
    assert torsion_candidates_x0 == [1, 7]  # 2-torsion ambiguity under pair sums alone
    z0_odd5 = (x_odd5[0] + x_odd5[1] + x_odd5[2]) % 12
    assert (z0_odd5 - y_odd5[1]) % 12 == 7 == x_odd5[0]

    # 4c. Nonunit Carry-Fiber Moment Divisibility (eqs. 2b-2e)
    # Specimen 1 (m = 6, b = 4 -> d = 2, ell = 3, b/d = 2):
    # Distinct sources (1,1,1,1,1,1) and (2,1,0,0,1,2) share mass 6 and Y = (8,8,10,10,12,12)
    c_6_4 = [[(4 * x + h) // 6 for h in range(6)] for x in range(6)]
    w_a = [1, 1, 1, 1, 1, 1]
    w_b = [2, 1, 0, 0, 1, 2]
    y_shared = [sum(w_a[x] * c_6_4[x][h] for x in range(6)) for h in range(6)]
    assert y_shared == [8, 8, 10, 10, 12, 12]
    assert [sum(w_b[x] * c_6_4[x][h] for x in range(6)) for h in range(6)] == y_shared
    att_6_4 = nonunit_carry_fiber_attainment(6, 4, y_shared, total_mass=6)
    assert att_6_4["status"] == "ATTAINED_NONNEGATIVE_Z" and att_6_4["moment_quotient"] == 3
    w_wit = att_6_4["witness"]
    assert sum(w_wit) == 6 and [sum(w_wit[x] * c_6_4[x][h] for x in range(6)) for h in range(6)] == y_shared

    # Verify Q-rank law (2d) on (m, b) = (6, 4) (ell = 3, d = 2 > 1 -> rank(C) = 3, rank(w -> (Y, s)) = 4):
    c_transpose = [[c_6_4[x][h] for x in range(6)] for h in range(6)]
    assert integer_diagonalization(c_transpose)["rank"] == 3
    assert integer_diagonalization([*c_transpose, [1] * 6])["rank"] == 4

    # Specimen 2 (m = 12, b = 9 -> d = 3, ell = 4, b/d = 3):
    # Rational impostor w_q = (2/3, 0, 0, 0, 1/3, 0, ..., 0) produces INTEGER Y = (1,...,1) and
    # nonnegative INTEGER mass s = 1 and class sums S = [1, 0, 0, 0], yet Delta_M = 1 is NOT divisible by 3:
    impostor_res = nonunit_carry_fiber_attainment(12, 9, [1] * 12, total_mass=1)
    assert impostor_res["status"] == "REJECTED_FRACTIONAL_CARRY_MOMENT"
    assert impostor_res["class_sums"] == [1, 0, 0, 0]
    assert impostor_res["fractional_moment"] == Fraction(1, 3)

    # Specimen 3: Signed-Z attainable but outside nonnegative [0, (d-1)*s] bound (M = 9 on s = 1 -> q_mom = 3 > 2):
    signed_only_res = nonunit_carry_fiber_attainment(12, 9, [9] * 12, total_mass=1)
    assert signed_only_res["status"] == "ATTAINED_SIGNED_Z_ONLY" and signed_only_res["moment_quotient"] == 3
    w_sgn = signed_only_res["signed_witness"]
    c_12_9 = [[(9 * x + h) // 12 for h in range(12)] for x in range(12)]
    assert sum(w_sgn) == 1 and [sum(w_sgn[x] * c_12_9[x][h] for x in range(12)) for h in range(12)] == [9] * 12

    return {
        "dyadic_readings_partition": [8, 4, 2, 1],
        "dyadic_readings_total_centered": 15,
        "polynomial_resolvent_verified": True,
        "parity_residual_mismatch_caught": caught_parity,
        "rox_torsion_groups_verified": rox_trials,
        "rox_odd5_torsion_pair_unblinded": torsion_candidates_x0,
        "carry_impostor_fractional_moment": str(impostor_res["fractional_moment"]),
    }


def run_all_verifications() -> Dict[str, Any]:
    """Execute all four verification suites and return structured summary dictionary."""
    sec1 = verify_section1_five_classes_and_feedback()
    sec2 = verify_section2_carry_progression_and_ambiguity()
    sec3 = verify_section3_16address_and_6address_unimodular()
    sec4 = verify_section4_dyadic_rox_and_carry_moment()
    return {
        "demonstrator": "integer_lattice_torsion_solver",
        "section1_five_classes_and_feedback": sec1,
        "section2_carry_progression_and_ambiguity": sec2,
        "section3_16address_and_6address_unimodular": sec3,
        "section4_dyadic_rox_and_carry_moment": sec4,
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify situated five-class target determination, torsion, 16-address H+prime unimodular inverse, dyadic nega-cyclic solver, ROX torsion inverse, and carry moment divisibility."
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON verification summary.")
    args = parser.parse_args(argv)

    results = run_all_verifications()
    if args.json:
        print(json.dumps(results, indent=2))
        return 0

    s1 = results["section1_five_classes_and_feedback"]
    s2 = results["section2_carry_progression_and_ambiguity"]
    s3 = results["section3_16address_and_6address_unimodular"]
    s4 = results["section4_dyadic_rox_and_carry_moment"]

    print("SITUATED TARGET DETERMINATION, TORSION, H+PRIME, DYADIC/ROX & CARRY MOMENT")
    print("=" * 84)
    print(
        f"1. Situated 5-class solver & singular feedback (B*ker(I-D)=0)    : "
        f"Fano SNF={s1['fano_invariant_factors']} (p=2,3 torsion), feedback={s1['singular_feedback_status']}"
    )
    print(
        f"2. 2-bound carry [L,U] ^ (2x-3y=1) & Composed Ambiguity B_{{Rop}} : "
        f"[L,U]={s2['carry_interval']} -> u={s2['pinned_u']}, (x,y)={tuple(s2['pinned_xy'])}; "
        f"256/256 E exact (canary={s2['canary_pure_collision_boundary']})"
    )
    print(
        f"3. Division-free 16-address V=(1..15,0) H+Prime unimodular inv.  : "
        f"det(M_16)={s3['det_M16']}, det(M_6)={s3['det_M6_on_4_to_9']} (zero divisions)"
    )
    print(
        f"4. Nega-cyclic 8+4+2+1=15 dyadic, ROX z_i-y_{{i+1}} & carry (2e) : "
        f"resolvent=True, ROX={s4['rox_torsion_groups_verified']} torsion rings, impostor={s4['carry_impostor_fractional_moment']} caught"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
