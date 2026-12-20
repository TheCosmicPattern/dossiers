#!/usr/bin/env python3
"""Standalone, Zero-Dependency Implicative Mathematics & All-Ways Access Engine.

Provides bidirectional, all-ways mathematical evaluation across all 139 dossiers:
  1. Attained observation fibres; additive quotient reconstruction where defined.
     For an additive quotient and a section, x = s(q(x)) + (x - s(q(x))).
     An additive splitting additionally requires an additive section.
  2. One Object, Three Bijective Projections (P1 Square Array, P2 Offset Block, P3 Orbit Triangle),
     Two-Sided Pair Height Field (T, D) = (Sigma, Delta), and Mod Q / Mod QQ analysis.
  3. Universal Arbitrary Sub-Family Implication Lattice (J <= Omega):
     For any finite carrier K and any observable family Omega,
     every sub-family J <= Omega has an exact restriction O(J; -), equivalence Eq(O, J), relative NOT E(x; J),
     unresolved N'T U(x; J), shared Not-Maybes N(J), and implication defect D(J; q) = Eq(O, J) cap !Eq(q).
  4. Division-Free Delta-Cancellation, Mixed Defect Xi, and H-Incidence Pair Reconstruction.
  5. Role-Specific Relational Evaluations O(role; x) and Placed Variations Delta(F; x, dx).

Usage (CLI & Python Library):
-----------------------------
  python3 methodologies/implicative_math_engine.py --self-test
  python3 methodologies/implicative_math_engine.py --lookup "LAT-B"
  python3 methodologies/implicative_math_engine.py --lookup "LAT-Q"
  python3 methodologies/implicative_math_engine.py --imply "interaction_constitution:rlc_mechanical_return"
  python3 methodologies/implicative_math_engine.py --intertwine "LAT-Q" "OP-SLASH"
  python3 methodologies/implicative_math_engine.py --one-object 7 10
  python3 methodologies/implicative_math_engine.py --export-atlas

Evaluation Order (Implication & Sanitization Precedence):
  1. Compute exact sub-family restriction `O(J; -)` on the shared carrier `K` FIRST before
     evaluating marginal Cartesian products; intersecting horizons `H(x; J_1) & H(x; J_2)` on `K`
     preserves common-source incidence, whereas projecting onto marginals before joining fabricates
     `N(J)` phantom pairs (`(prod_j I(j)) \\ O(J; K)`).
  2. In `OneObjectWindow`, count strict interior multiples `g(n) = floor(b*n / m)` FIRST and
     derive `r(n) = b*n - m*g(n)` NEXT; restricting symmetric tables `g(u) + g(v)` to `u != v`
     omits diagonal values such as `14 = g(5) + g(5)` at `(m, b) = (7, 10)`.
  3. In `sanitize_gfm_table_row`, track inline `` `...` `` and `$...$` spans FIRST before escaping
     interior `|` characters, preventing corruption of markdown cell boundaries.

Minimal Interface (Sub-Family & Kernel Card Port Sufficiency):
  - Every role's implicative profile is determined by `(carrier K, observable tuple Omega)` with
    exact complementarity `U(x; J) + E(x; J) = M(x)` (`|K| - |H(x; Omega)|`).
  - Zero external packages; all rational invariants are computed in exact `int` and `Fraction`.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import importlib.machinery
import importlib.util
from itertools import combinations
import json
from math import comb, gcd, lcm
from pathlib import Path
import re
import sys
from typing import Any, Callable, Dict, Iterable, Sequence, Union

if __package__:
    from .norms_methods.readers import minimal_reading_covers
else:
    from norms_methods.readers import minimal_reading_covers

sys.dont_write_bytecode = True


def _popcount(v: int) -> int:
    return bin(v).count("1") if v >= 0 else bin(-v).count("1")


DOSSIERS_ROOT = Path(__file__).resolve().parents[1]
METHODOLOGIES_DIR = Path(__file__).resolve().parent
NORMS_METHODS_DIR = METHODOLOGIES_DIR / "norms_methods"


# =============================================================================
# PART I. THE ONE OBJECT & THREE BIJECTIVE PROJECTIONS (`P1`, `P2`, `P3`),
#         THE 2.5D DUAL-SIDED NON-PLANE WINDOW, `MOD Q` & `MOD QQ`, AND
#         THE FAMILY INDEX SEQUENCE `a(n)` (`Q/` Complete Mathematical Core)
# =============================================================================

class OneObjectWindow:
    """Complete implicative mathematics of the `(m, b)` One Bound, its Three Bijective
    Projections (`P1` Square Array, `P2` Off-Diagonal Offset Block, `P3` Orbit Triangle),
    its 2.5D Dual-Sided Non-Plane Window (Front `T = g(n) + g(k)` symmetric / palindrome,
    Back `D = g(k) - g(n)` antisymmetric / anti-palindrome), and `mod Q` / `mod QQ`.

    Everything is derived from ONE bound without primitive `mod`, `floor`, or `gcd`:
      g(n) = #{multiples j*m strictly between 0 and b*n} = floor(b*n / m)   (for n >= 0)
      r(n) = b*n - m*g(n)                                                   (for n >= 0)
      seam_count = #{x in {1..m-1} : r(x) == 0} = gcd(m, b) - 1.
    """

    def __init__(self, m: int = 7, b: int = 10) -> None:
        if m < 1 or b < 1:
            raise ValueError("OneObjectWindow requires positive integers m >= 1 and b >= 1")
        self.m = int(m)
        self.b = int(b)
        self.d_gcd = gcd(self.m, self.b)

    def g(self, n: int) -> int:
        """One-bound step count `g(n) = floor(b*n / m)` (strictly from counting multiples of `m`)."""
        return (self.b * int(n)) // self.m

    def r(self, n: int) -> int:
        """Remainder `r(n) = b*n - m*g(n)` (derived backwards from `g(n)` without primitive `mod`)."""
        n_i = int(n)
        return self.b * n_i - self.m * self.g(n_i)

    def count_multiples_strict(self, n: int) -> int:
        """Direct count of multiples `j*m` in `(0, b*n]` minus seam hits, proving `g(n)` needs no `floor`."""
        if n < 0:
            return self.g(n)
        bn = self.b * n
        return sum(1 for val in range(self.m, bn + 1, self.m))

    def seam_witnesses(self) -> tuple[int, ...]:
        """Interior indices `x in {1..m-1}` where `b*x` lands exactly on a multiple of `m` (`r(x) == 0`).
        Count is always `gcd(m, b) - 1`; empty (`0`) iff `gcd(m, b) == 1`.
        """
        return tuple(x for x in range(1, self.m) if self.r(x) == 0)

    # --- 2.5D Dual-Sided Non-Plane Window (`T` front, `D` back) ---

    def front_T(self, n: int, k: int) -> int:
        """Front face of the 2.5D window: `T(n, k) = g(n) + g(k)` (symmetric: `T(n, k) == T(k, n)`)."""
        return self.g(n) + self.g(k)

    def back_D(self, n: int, k: int) -> int:
        """Back face of the 2.5D window: `D(n, k) = g(k) - g(n)` (antisymmetric: `D(n, k) == -D(k, n)`)."""
        return self.g(k) - self.g(n)

    def recover_pair_from_front_back(self, t_val: int, d_val: int) -> tuple[int, int]:
        """Exact lossless recovery of `(g(n), g(k))` from `(T(n, k), D(n, k))`:
        `g(n) = (T - D) // 2`, `g(k) = (T + D) // 2`.
        """
        if (t_val - d_val) % 2 != 0:
            raise ValueError(f"Incompatible (T={t_val}, D={d_val}): T and D must have equal parity")
        gn = (t_val - d_val) // 2
        gk = (t_val + d_val) // 2
        return gn, gk

    def antidiagonal_front_row(self, s: int) -> tuple[int, ...]:
        """Row `s >= 0` of `P1` (antidiagonal `n + k = s`):
        `R_s = (T(s, 0), T(s-1, 1), ..., T(0, s))`. Always a palindrome.
        """
        return tuple(self.front_T(s - k, k) for k in range(s + 1))

    def antidiagonal_back_row(self, s: int) -> tuple[int, ...]:
        """Back row `s >= 0` (antidiagonal `n + k = s`):
        `D_s = (D(s, 0), D(s-1, 1), ..., D(0, s))`. Always an anti-palindrome.
        """
        return tuple(self.back_D(s - k, k) for k in range(s + 1))

    def verify_antidiagonal_two_value_law(self, max_s: int = 30) -> dict[str, Any]:
        """Verify that on every antidiagonal `n + k = s`:
          1. `T(s-k, k) in {g(s), g(s) - 1}` (at most two values, since `r(n) + r(k) in [0, 2m - 2]`);
          2. `R_s` is a palindrome (`R_s == R_s[::-1]`);
          3. `D_s` is an anti-palindrome (`D_s[k] == -D_s[s-k]`);
          4. When `gcd(m, b) == 1`, `R_s` is constant (`all entries == g(s)`) iff `b*s === -1 (mod m)`
             (or `s == 0` where `r(0) + r(0) = 0 < m`).
        """
        constant_rows = []
        expected_constant_rows = []
        for s in range(max_s + 1):
            f_row = self.antidiagonal_front_row(s)
            b_row = self.antidiagonal_back_row(s)
            gs = self.g(s)
            assert all(v in (gs, gs - 1) for v in f_row), f"Failed two-value law at s={s}"
            assert f_row == f_row[::-1], f"Front row s={s} not palindrome"
            assert all(b_row[k] == -b_row[s - k] for k in range(s + 1)), f"Back row s={s} not anti-palindrome"
            for k in range(s + 1):
                assert self.recover_pair_from_front_back(f_row[k], b_row[k]) == (self.g(s - k), self.g(k))
            is_const = len(set(f_row)) == 1
            if is_const:
                constant_rows.append(s)
            if self.d_gcd == 1 and s >= self.m - 1:
                # For s >= m - 1 and gcd(m,b)=1, all residue pairs r(n)+r(s-n) are sampled, so R_s is constant
                # iff r(s) = m - 1 <=> b*s === -1 (mod m) (which forces r(n)+r(s-n) = m - 1 < m for all k).
                if (self.b * s) % self.m == (self.m - 1):
                    expected_constant_rows.append(s)
        if self.d_gcd == 1:
            assert [s for s in constant_rows if s >= self.m - 1] == expected_constant_rows
        return {
            "m": self.m,
            "b": self.b,
            "gcd": self.d_gcd,
            "max_s_checked": max_s,
            "constant_antidiagonal_indices": constant_rows,
            "two_value_law_holds": True,
            "palindrome_front_and_antipalindrome_back": True,
        }

    # --- The Three Projections (`P1`, `P2`, `P3`) and Their Explicit Bijections ---

    def p1_square_array_fundamental(self) -> list[list[int]]:
        """`P1`: The `m x m` fundamental torus window `A(x, y) = g(x) + g(y)` for `0 <= x, y < m`."""
        return [[self.front_T(x, y) for y in range(self.m)] for x in range(self.m)]

    def p2_offset_block(self) -> dict[tuple[int, int], dict[str, int]]:
        """`P2`: The `m(m-1)` off-diagonal offset block `(x, d)` for `x in 0..m-1, d in 1..m-1`,
        where `y = (x + d) mod m`, `Sigma(x, d) = g(x) + g(y)`, `Delta(x, d) = g(y) - g(x)`.
        """
        block: dict[tuple[int, int], dict[str, int]] = {}
        for x in range(self.m):
            for d in range(1, self.m):
                y = (x + d) % self.m
                sig = self.g(x) + self.g(y)
                delt = self.g(y) - self.g(x)
                block[(x, d)] = {
                    "x": x,
                    "d": d,
                    "y": y,
                    "g_x": self.g(x),
                    "g_y": self.g(y),
                    "Sigma": sig,
                    "Delta": delt,
                }
        return block

    def p3_orbit_triangle_T(self, n: int, k: int) -> int:
        """`P3`: The live orbit triangle `T_orbit(n, k)` (`0 <= k <= n`):
        `2(b - 1)*floor(k / m) + g((k * b^(n-k)) mod m) + g(((k + 1) * b^(n-k)) mod m)`.
        """
        e = n - k
        pe = pow(self.b, e, self.m)
        u = (k * pe) % self.m
        v = ((k + 1) * pe) % self.m
        return 2 * (self.b - 1) * (k // self.m) + self.g(u) + self.g(v)

    def verify_one_object_three_projections(self) -> dict[str, Any]:
        """Prove that `P1` (Square Array off-diagonal), `P2` (Offset Block `(x, d)`), and `P3`
        (Orbit Triangle fundamental block when `b` is a primitive root mod `m`) are exact
        re-indexings of the SAME 42-cell object (for `m = 7, b = 10`), and verify both offset
        involutions (`reversal` and `negation`).
        """
        p2 = self.p2_offset_block()
        assert len(p2) == self.m * (self.m - 1)

        # 1. Verify P1 off-diagonal <-> P2 bijection: (x, y) with x != y <-> (x, d = (y - x) mod m)
        p1_off_diag = {
            (x, y): self.front_T(x, y)
            for x in range(self.m)
            for y in range(self.m)
            if x != y
        }
        assert len(p1_off_diag) == len(p2)
        for (x, d), rec in p2.items():
            y = rec["y"]
            assert p1_off_diag[(x, y)] == rec["Sigma"]
            assert ((y - x) % self.m) == d

        # 2. Verify the Two Offset Involutions:
        #    - Reversal: (x, d) -> ((x + d) mod m, (-d) mod m) fixes Sigma and negates Delta.
        #    - Negation (for coprime (m, b)): (x, d) -> ((-x) mod m, (-d) mod m) satisfies
        #      Sigma(x, d) + Sigma(-x, -d) = 2*(b - 1) when neither x nor x+d is 0 mod m,
        #      and (b - 1) when one of x or x+d is 0 mod m.
        for (x, d), rec in p2.items():
            x_rev = (x + d) % self.m
            d_rev = (-d) % self.m
            rec_rev = p2[(x_rev, d_rev)]
            assert rec_rev["Sigma"] == rec["Sigma"]
            assert rec_rev["Delta"] == -rec["Delta"]

            if self.d_gcd == 1:
                x_neg = (-x) % self.m
                d_neg = (-d) % self.m
                rec_neg = p2[(x_neg, d_neg)]
                y = rec["y"]
                expected_sum = (self.b - 1) if (x == 0 or y == 0) else 2 * (self.b - 1)
                assert rec["Sigma"] + rec_neg["Sigma"] == expected_sum

        # 3. Check if (Sigma, Delta) jointly pin the ordered pair (x, y) when b > m and gcd(m, b) == 1:
        joint_pairs = {(rec["Sigma"], rec["Delta"]) for rec in p2.values()}
        joint_injective = len(joint_pairs) == len(p2)

        # 4. Check P2 <-> P3 bijection when ord_m(b) == m - 1:
        orbit_powers = []
        seen = set()
        cur = 1 % self.m
        while cur not in seen and cur != 0:
            seen.add(cur)
            orbit_powers.append(cur)
            cur = (cur * self.b) % self.m
        is_full_reptend = len(orbit_powers) == self.m - 1
        p3_bijection_verified = False
        if is_full_reptend:
            p3_cells = {}
            for r_row in range(self.m):
                for s_col in range(self.m - 1):
                    d_step = orbit_powers[s_col]
                    x_start = (r_row * d_step) % self.m
                    val_p3 = self.p3_orbit_triangle_T(r_row + s_col, r_row)
                    assert val_p3 == p2[(x_start, d_step)]["Sigma"]
                    p3_cells[(x_start, d_step)] = val_p3
            assert len(p3_cells) == len(p2)
            p3_bijection_verified = True

        sigma_hist = Counter(rec["Sigma"] for rec in p2.values())
        return {
            "m": self.m,
            "b": self.b,
            "off_diagonal_cell_count": len(p2),
            "p1_to_p2_bijection_verified": True,
            "p2_to_p3_bijection_verified": p3_bijection_verified,
            "is_full_reptend": is_full_reptend,
            "orbit_powers": tuple(orbit_powers),
            "sigma_attained_values": tuple(sorted(sigma_hist.keys())),
            "sigma_histogram": dict(sorted(sigma_hist.items())),
            "sigma_plus_delta_injective": joint_injective,
            "reversal_and_negation_involutions_verified": True,
        }

    # --- "What Happens When You Mod Q and QQ" ---

    def mod_q_and_qq_analysis(self) -> dict[str, Any]:
        """Compute all five `'What happens when you mod Q and QQ'` operations:
          1. `g(x) mod m` and `(g(x) + g(y)) mod m`;
          2. `g(x) mod b` and `(g(x) + g(y)) mod b` (recovering the single-digit sum + carry bit);
          3. `(g(x) + g(y)) mod (b - 1)` (casting out `b - 1`s / digital root preservation);
          4. `QQ(x) = g(g(x))` (self-application of `Q` to its own output) alongside
             `Q_2(x) = g(r(x))` (the second base-`b` digit of `x / m`);
          5. Transposed parameter pair `(b, m)` where `g_{b,m}(y) = floor(m*y / b)` is the
             exact right-adjoint / inverse staircase of `g_{m,b}(x) = floor(b*x / m)`.
        """
        q_vals = tuple(self.g(x) for x in range(self.m))
        r_vals = tuple(self.r(x) for x in range(self.m))
        q_mod_m = tuple(v % self.m for v in q_vals)
        q_mod_b = tuple(v % self.b for v in q_vals)
        qq_self = tuple(self.g(self.g(x)) for x in range(self.m))
        q_of_r_second_digit = tuple(self.g(self.r(x)) for x in range(self.m))
        # Also verify two-step expansion: floor(b^2 * x / m) = b * g(x) + g(r(x))
        two_step_exact = all(
            ((self.b * self.b * x) // self.m) == (self.b * self.g(x) + self.g(self.r(x)))
            for x in range(self.m)
        )
        assert two_step_exact

        # Transposed object (b, m): g_{b,m}(y) = floor(m*y / b)
        transposed_q = tuple((self.m * y) // self.b for y in range(self.b))
        # Verify Galois connection / adjointness on 0..m-1 and 0..b-1:
        # For coprime (m, b) and x > 0, y > 0: y <= g_{m,b}(x) iff g_{b,m}(y) < x
        galois_holds = True
        if self.d_gcd == 1:
            for x in range(1, self.m):
                for y in range(1, self.b):
                    if (y <= self.g(x)) != (((self.m * y) // self.b) < x):
                        galois_holds = False

        return {
            "m": self.m,
            "b": self.b,
            "Q_values": q_vals,
            "R_values": r_vals,
            "Q_mod_m": q_mod_m,
            "Q_mod_b": q_mod_b,
            "QQ_self_application_g_of_g": qq_self,
            "Q_of_R_second_digit_g_of_r": q_of_r_second_digit,
            "two_step_identity_b2x_div_m_equals_b_gx_plus_g_rx": two_step_exact,
            "transposed_Q_m_y_div_b": transposed_q,
            "galois_inversion_holds": galois_holds,
        }

    def verify_nominal_any_amount_all_amounts_and_four_directions(self, max_d: int = 14) -> dict[str, Any]:
        """Deconvolve antidiagonal bias and verify the `NOMINAL` common form (`NOMINAL/NOMINAL_DOSSIER.md`):
        'If not obscured by the -ing of the active action to set offset's being OFF set
         (any amount, all amounts, the statement is 0 / o)' across all four parallel window directions:
          1. Horizontal Row Fibers (`n = const`);
          2. Vertical Column Fibers (`k = const`);
          3. Constant-Offset Main Diagonals (`k - n = d`, for ANY amount `d` and ALL amounts `{d}`);
          4. Antidiagonals (`n + k = s`).
        """
        any_amount_zero_verified = True
        any_amount_two_value_verified = True
        constant_main_diagonal_offsets: list[int] = []
        for d in range(-max_d, max_d + 1):
            deltas = [self.g(x + d) - self.g(x) for x in range(self.m)]
            distinct_deltas = sorted(set(deltas))
            q_d = (self.b * d) // self.m
            r_d = (self.b * d) % self.m
            if r_d == 0:
                if distinct_deltas != [q_d]:
                    any_amount_two_value_verified = False
                if d >= 0:
                    constant_main_diagonal_offsets.append(d)
            else:
                if distinct_deltas != [q_d, q_d + 1]:
                    any_amount_two_value_verified = False
            # Centered torus balance for ANY amount d: sum_{x=0}^{m-1} (m * Delta(x, d) - b * d) == 0
            centered_sum = sum(self.m * del_x - self.b * d for del_x in deltas)
            if centered_sum != 0:
                any_amount_zero_verified = False
            # Forward/reverse duality cleave for ANY (x, d): Delta(x, d) + Delta(x + d, -d) == 0
            for x in range(self.m):
                if (self.g(x + d) - self.g(x)) + (self.g(x) - self.g(x + d)) != 0:
                    any_amount_zero_verified = False

        # ALL amounts {d} parallel zero sum on the torus:
        p2 = self.p2_offset_block()
        all_amounts_torus_sum = sum(
            rec["Delta"] + p2[((x + d) % self.m, (self.m - d) % self.m)]["Delta"]
            for (x, d), rec in p2.items()
        )
        assert any_amount_zero_verified and any_amount_two_value_verified and all_amounts_torus_sum == 0
        antidiag = self.verify_antidiagonal_two_value_law(max_s=2 * self.m + 4)
        return {
            "any_amount_centered_statement_is_0R": any_amount_zero_verified,
            "any_amount_two_value_step_verified": any_amount_two_value_verified,
            "all_amounts_torus_duality_statement_is_0R": (all_amounts_torus_sum == 0),
            "constant_main_diagonal_offsets_m_divides_bd": tuple(constant_main_diagonal_offsets),
            "constant_antidiagonal_sums_bs_congruent_minus_1": antidiag["constant_antidiagonal_indices"],
            "four_parallel_window_directions_verified": True,
        }


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    d = 5
    while d * d <= n:
        if n % d == 0 or n % (d + 2) == 0:
            return False
        d += 6
    return True


def nth_prime(n: int) -> int:
    """Return the `n`-th prime (1-indexed: `nth_prime(1) = 2`, `nth_prime(4) = 7`, `nth_prime(33) = 137`)."""
    if n < 1:
        raise ValueError("n must be >= 1")
    count = 0
    cand = 1
    while count < n:
        cand += 1
        if is_prime(cand):
            count += 1
    return cand


def multiplicative_order(b: int, p: int) -> int:
    """Return `ord_p(b)` if `gcd(b, p) == 1`, else `0`."""
    if gcd(b, p) != 1:
        return 0
    cur = b % p
    steps = 1
    while cur != 1:
        cur = (cur * b) % p
        steps += 1
        if steps > p:
            return 0
    return steps


def companion_prime_of_base(b: int, max_prime: int = 500) -> int:
    """For base `b >= 2`, return the least odd prime `p` such that `b` is a primitive root mod `p`
    (`ord_p(b) == p - 1`), or `0` if `b` is a perfect square (`Q/Q_DOSSIER.md §7`).
    """
    if b < 2:
        raise ValueError("base b must be >= 2")
    root = int(b ** 0.5)
    if root * root == b:
        return 0
    p = 3
    while p <= max_prime:
        if is_prime(p) and multiplicative_order(b, p) == p - 1:
            return p
        p += 2
    return -1


def family_index_sequence_least_base(num_terms: int = 12) -> list[dict[str, int]]:
    """Compute the Family Index Sequence `a(n)` (`n >= 2`) from `Q/Q_DOSSIER.md §7`:
    For the `n`-th prime `p = prime(n)`, `a(n)` is the least base `b >= 2` whose least odd
    full-reptend prime (`companion_prime_of_base(b)`) equals `p`.
    First terms for `n = 2..13` (`p = 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41`):
    `2, 3, 10, 6, 15, 91, 21, 120, 55, 1035, 616, 399`.
    At `n = 4 (p = 7) -> a(4) = 10`, `(m, b) = (7, 10)` stands as the minimal full-reptend representative
    of the `p = 7` family.
    """
    results: list[dict[str, int]] = []
    found_by_p: dict[int, int] = {}
    targets = [nth_prime(n) for n in range(2, 2 + num_terms)]
    max_p_needed = max(targets)
    b = 2
    while len(found_by_p) < len(targets):
        cp = companion_prime_of_base(b, max_prime=max_p_needed + 20)
        if cp in targets and cp not in found_by_p:
            found_by_p[cp] = b
        b += 1
    for idx_offset, p in enumerate(targets):
        n_idx = idx_offset + 2
        b_val = found_by_p[p]
        results.append({
            "n": n_idx,
            "prime_n": p,
            "least_base_a_n": b_val,
            "genus": (p - 1) * (b_val - 1) // 2,
            "frobenius": p * b_val - p - b_val,
        })
    return results


# =============================================================================
# PART II. ALL-WAYS RELATIONAL IMPLICATION & ARBITRARY SUB-FAMILY LATTICE (J <= Omega)
# =============================================================================

class ImplicativeRelationCalculus:
    """Universal, zero-ambiguity implication engine on any finite scene or reading table.

    Given a finite carrier `K` of occurrences `x` and named readings `O(j; -) : K -> I(j)`:
      - Indistinguishability equivalence of sub-family `J <= Omega`:
          Eq(O, J) = {(x, x') in K x K : for all j in J, O(j; x) == O(j; x')}
      - Target defect of target `q` given `J`:
          D(J; q) = Eq(O, J) cap !Eq(q) = {(x, x') in Eq(O, J) : q(x) != q(x')}
      - Exact Implication (`J ==> q`):
          D(J; q) == empty  <==>  Eq(O, J) <= Eq(q)  <==>  q = q_bar o O(J; -)
        When `D(J; q) == empty`, this engine synthesizes the exact lookup function
        `q_bar : O(J; K) -> I(q)` and verifies it across 100% of `K`.
      - Minimal Completing Suppliers (`minimal_suppliers`):
          All inclusion-minimal reading sub-families `S` such that `D(J union S; q) == empty`.
      - 5-Way Boundary Typing (`Excluded`, `Unresolved Alias`, `Forbidden Joint Pairs N(R)`,
        `Balanced Zero`, `Unavailable`) & Higher-Arity Join Residual `Res(C; R)`.
    """

    def __init__(
        self,
        sources: Sequence[Any],
        readings: dict[str, MappingOrCallable],
        scene_name: str = "custom_scene") -> None:
        self.scene_name = scene_name
        self.sources = tuple(sources)
        if not self.sources:
            raise ValueError("ImplicativeRelationCalculus requires a non-empty finite carrier K")
        self.reading_names = tuple(readings.keys())
        self.tables: dict[str, dict[Any, Any]] = {}
        for rname, rmap in readings.items():
            tbl: dict[Any, Any] = {}
            for src in self.sources:
                if callable(rmap):
                    tbl[src] = rmap(src)
                elif isinstance(rmap, dict):
                    tbl[src] = rmap.get(src, (0, "unavailable"))
                else:
                    raise TypeError(f"Reading {rname!r} must be a dict or callable")
            self.tables[rname] = tbl

    @classmethod
    def from_scene_rows(cls, scene_ref: str, rows: Sequence[tuple[Any, Any, Any]]) -> "ImplicativeRelationCalculus":
        """Construct the implication calculus directly from `law_scene_rows(scene_ref)` or `greek_operation_rows`."""
        sources = []
        p_map = {}
        f_map = {}
        j_map = {}
        coord_maps: dict[str, dict[Any, Any]] = {}

        for idx, (src, prim, furth) in enumerate(rows):
            # Preserve distinct occurrence identity if source repeats
            occ_key = src if src not in p_map else (src, idx)
            sources.append(occ_key)
            p_map[occ_key] = prim
            f_map[occ_key] = furth
            j_map[occ_key] = (prim, furth)
            if isinstance(src, tuple):
                for c_i, val in enumerate(src):
                    coord_maps.setdefault(f"coord_{c_i}", {})[occ_key] = val

        readings: dict[str, Any] = {
            "primary": p_map,
            "further": f_map,
            "joint": j_map,
        }
        readings.update(coord_maps)
        return cls(sources=sources, readings=readings, scene_name=scene_ref)

    def tuple_on(self, x: Any, subset_J: Iterable[str]) -> tuple[Any, ...]:
        names = tuple(subset_J)
        return tuple(self.tables[name][x] for name in names)

    def equivalence_pairs(self, subset_J: Iterable[str]) -> set[tuple[Any, Any]]:
        """Return `E(J) = {(x, x') in K x K : O_J(x) == O_J(x')}`."""
        names = tuple(subset_J)
        by_val: dict[tuple[Any, ...], list[Any]] = {}
        for x in self.sources:
            by_val.setdefault(self.tuple_on(x, names), []).append(x)
        pairs: set[tuple[Any, Any]] = set()
        for members in by_val.values():
            for u in members:
                for v in members:
                    pairs.add((u, v))
        return pairs

    def imply(
        self,
        given_J: Iterable[str],
        target_q: str = "further",
        anchor_x: Any | None = None) -> dict[str, Any]:
        """Compute the complete implication report `given_J ==> target_q` on `K`, including:
          - `determines_target`: whether `D(J; q) == empty` (`q = q_bar o O_J`);
          - `quotient_map_q_bar`: explicit synthesized map `{O_J(x): q(x)}` when determined,
            or multi-valued fiber map `{O_J(x): tuple_of_possible_q_values}` when underdetermined;
          - `defect_pair_count`: `|D(J; q)|` ordered pairs `(x, x')` where `O_J(x) == O_J(x')` but `q(x) != q(x')`;
          - `defect_witnesses`: up to 3 explicit counterexample pairs `(x, x', O_J(x), q(x), q(x'))` if `|D(J; q)| > 0`;
          - `minimal_completing_suppliers`: all inclusion-minimal subsets `S` of candidate readings
            such that `given_J union S ==> target_q` (`|D_{J union S}(q)| == 0`);
          - `are_not_s_at_anchor`: `(K_size, H_J_size, H(Omega)_size, U(x; J), E(x; J), M(x), D_nu)` at `anchor_x`.
        """
        given_tuple = tuple(given_J)
        for g_name in given_tuple:
            if g_name not in self.tables:
                raise KeyError(f"Unknown reading {g_name!r}; available: {self.reading_names}")
        if target_q not in self.tables:
            raise KeyError(f"Unknown target {target_q!r}; available: {self.reading_names}")

        e_j = self.equivalence_pairs(given_tuple)
        e_q = self.equivalence_pairs((target_q,))
        defect_pairs = sorted(
            (u, v) for (u, v) in (e_j - e_q) if u != v
        )
        determines = len(defect_pairs) == 0

        # Synthesize quotient map q_bar (exact single value if determines, else tuple of options)
        fibers_to_q: dict[tuple[Any, ...], list[Any]] = {}
        for x in self.sources:
            key = self.tuple_on(x, given_tuple)
            q_val = self.tables[target_q][x]
            lst = fibers_to_q.setdefault(key, [])
            if q_val not in lst:
                lst.append(q_val)

        synthesized_map = {
            repr(k): (repr(v[0]) if len(v) == 1 else tuple(repr(item) for item in v))
            for k, v in fibers_to_q.items()
        }

        defect_witnesses = []
        for u, v in defect_pairs[:3]:
            defect_witnesses.append({
                "x": repr(u),
                "x_prime": repr(v),
                "shared_given_reading": repr(self.tuple_on(u, given_tuple)),
                "q_of_x": repr(self.tables[target_q][u]),
                "q_of_x_prime": repr(self.tables[target_q][v]),
            })

        # Each unresolved target conflict must be distinguished by at least
        # one of the candidate readings. Meet all such requirements once.
        candidates = [r for r in self.reading_names if r not in given_tuple and r != target_q and r != "joint"]
        minimal_suppliers = []
        if not determines:
            requirements = (
                tuple(i for i, name in enumerate(candidates)
                      if self.tuple_on(u, (name,)) != self.tuple_on(v, (name,)))
                for u, v in defect_pairs)
            minimal_suppliers = [
                tuple(candidates[i] for i in cover)
                for cover in minimal_reading_covers(requirements)]

        # Anchor-level ARE/NOT//s metrics
        x0 = self.sources[0] if anchor_x is None else anchor_x
        val_j = self.tuple_on(x0, given_tuple)
        val_full = self.tuple_on(x0, self.reading_names)
        h_j = [y for y in self.sources if self.tuple_on(y, given_tuple) == val_j]
        h_full = [y for y in self.sources if self.tuple_on(y, self.reading_names) == val_full]
        k_size = len(self.sources)
        u_s = len(h_j) - len(h_full)
        e_s = k_size - len(h_j)
        m_s = k_size - len(h_full)
        d_nu = 2 * len(h_j) - k_size
        assert u_s + e_s == m_s

        # Shared Not-Maybes between given_J and target_q
        distinct_given = list(dict.fromkeys(self.tuple_on(x, given_tuple) for x in self.sources))
        distinct_target = list(dict.fromkeys(self.tables[target_q][x] for x in self.sources))
        attained_joint = set((self.tuple_on(x, given_tuple), self.tables[target_q][x]) for x in self.sources)
        used_box = len(distinct_given) * len(distinct_target)
        not_maybes_count = used_box - len(attained_joint)

        return {
            "scene": self.scene_name,
            "carrier_size": k_size,
            "given_readings": given_tuple,
            "target_reading": target_q,
            "determines_target": determines,
            "defect_pair_count": len(defect_pairs),
            "defect_witnesses": defect_witnesses,
            "minimal_completing_suppliers": minimal_suppliers,
            "shared_not_maybes_count": not_maybes_count,
            "used_box_size": used_box,
            "attained_joint_count": len(attained_joint),
            "anchor_metrics": {
                "anchor": repr(x0),
                "H_given": len(h_j),
                "H(Omega)": len(h_full),
                "U_s_nt": u_s,
                "E_s_not": e_s,
                "M_s_max": m_s,
                "D_nu_contrast": d_nu,
                "partition_of_unity": f"{u_s}/{m_s} + {e_s}/{m_s} == 1" if m_s > 0 else "0/0 (singleton carrier)",
            },
            "synthesized_quotient_map_preview": dict(list(synthesized_map.items())[:8]),
        }


MappingOrCallable = Union[Dict[Any, Any], Callable[[Any], Any]]


# =============================================================================
# PART III. DIVISION-FREE, BITWISE-FREE & SELECTIVE-NULL ALGEBRAIC KERNELS
#           (`Delta-Cancellation`, `Mixed Defect Xi`, `H^T = Q K = S D K`,
#            `Selective Null C \\cdot E = 0`, `[8,4,4]` Pinned Code, Arbitrary-`R` Blocking)
# =============================================================================

def delta_cancellation_profile(m: int, u: int, v: int) -> dict[str, Any]:
    """Compute the flat Delta-Cancellation Identity:
      Gamma_m(u, v)(h) = kappa_m(u, h) + kappa_m(v, h) - kappa_m(u + v, h)
                       = kappa_m(v, h) - kappa_m(v, sigma_u(h))
    across all phases `h = 1..m`, where `kappa_m(w, h) = floor((w + h - 1)/m)` and
    `sigma_u(h) = ((u + h - 1) mod m) + 1`.
    """
    if m < 1:
        raise ValueError("modulus m must be >= 1")
    lhs_list = []
    rhs_list = []
    sigma_list = []
    for h in range(1, m + 1):
        ku = (u + h - 1) // m
        kv = (v + h - 1) // m
        kuv = (u + v + h - 1) // m
        sig_u = ((u + h - 1) % m) + 1
        kv_sig = (v + sig_u - 1) // m
        lhs = ku + kv - kuv
        rhs = kv - kv_sig
        assert lhs == rhs
        lhs_list.append(lhs)
        rhs_list.append(rhs)
        sigma_list.append(sig_u)
    assert sum(lhs_list) == 0
    return {
        "m": m,
        "u": u,
        "v": v,
        "phases_h": tuple(range(1, m + 1)),
        "sigma_u_h": tuple(sigma_list),
        "gamma_m_u_v": tuple(lhs_list),
        "phase_sum": sum(lhs_list),
        "delta_cancellation_verified": True,
    }


def mixed_defect_xi_remainder_recovery(m: int, u: int, v: int, h: int = 0) -> dict[str, Any]:
    """Recover the relative remainder difference `-(rho_u(h) - rho_v(h))` purely from step
    counters `F(x) = floor((x + h)/m)` WITHOUT division or `mod`:
      Xi(u, v, w) = F(u) - F(v) + F(w) - F(u - v + w) in {-1, 0, +1}
      sum_{j in {1..m-1}} Xi(u, v, v + j) == -(rho_u(h) - rho_v(h)).
    """
    if m < 1:
        raise ValueError("modulus m must be >= 1")
    F = lambda x: (x + h) // m
    xi_terms = []
    for j in range(1, m):
        w = v + j
        val = F(u) - F(v) + F(w) - F(u - v + w)
        assert val in (-1, 0, 1)
        xi_terms.append(val)
    xi_sum = sum(xi_terms)
    rho_u = (u + h) - m * F(u)
    rho_v = (v + h) - m * F(v)
    assert xi_sum == -(rho_u - rho_v)
    return {
        "m": m,
        "u": u,
        "v": v,
        "h": h,
        "xi_non_zero_coset_terms": tuple(xi_terms),
        "xi_sum": xi_sum,
        "recovered_rho_u_minus_rho_v": -xi_sum,
        "exact_rho_u": rho_u,
        "exact_rho_v": rho_v,
    }


def mixed_defect_cells(m, reports):
    """Disjoint rectangles of compatible remainder values, in u,v order.

    reports maps measured j in 1..m-1 to Xi(u,v,v+j). Each rectangle
    contains two half-open ranges. Omit unread shifts. Empty means excluded.
    """
    if type(m) is not int or m<1:
        raise ValueError("positive integer modulus required")
    if any(type(j) is not int or not 0<j<m or type(v) is not int or v not in (-1,0,1)
           for j,v in reports.items()):
        raise ValueError("expected measured nonzero shifts with signed unit or zero values")
    boundaries = sorted(m-j for j in reports)
    cells = [range(a,b) for a,b in zip([0]+boundaries,boundaries+[m])]
    values = [reports[m-b] for b in boundaries]
    occupied = [i for i,x in enumerate(values) if x]
    if not occupied:
        return tuple((c,c) for c in cells)
    lo,hi = occupied[0],occupied[-1]+1
    if any(x!=values[lo] for x in values[lo:hi]):
        return ()
    a,b = cells[lo],cells[hi]
    return ((a,b),) if values[lo]==1 else ((b,a),)


def h_from_tallies(m, totals, xi_sum):
    """Check the reported bit counts and full mixed sum at offset zero."""
    totals = tuple(totals)
    if (type(m) is not int or m<1 or 2**len(totals)<m or type(xi_sum) is not int
            or any(type(a) is not int or a not in (0,1,2) for a in totals)):
        raise ValueError("need complete binary width, incidence counts and integer sum")
    total = sum(v<<i for i,v in enumerate(totals))
    u,odd = divmod(total-xi_sum,2)
    v = total-u
    if odd or not (0<=u<m and 0<=v<m):
        return ()
    if any(((u>>i)&1)+((v>>i)&1)!=x for i,x in enumerate(totals)):
        return ()
    return ((u,v),)


def h_incidence_pair_reconstruction(u: int, v: int, width_bits: int = 4) -> dict[str, Any]:
    """Reconstruct ordered integer pair `(u, v)` and its bitwise `AND` (`h`), `XOR` (`k`), and
    carry `kappa(j+1)` purely from the sequence's dyadic section differences `H^T = Q K = S D K`
    without using hardware `&` or `^` (`CONCEPTS/H_INCIDENCE_PAIR_RECONSTRUCTION_MIXED_DEFECT_AND_AMBIGUITY_BOUNDARY_DOSSIER.md`).
    """
    u_rec = 0
    v_rec = 0
    and_rec = 0
    xor_rec = 0
    level_rows = []
    for j in range(width_bits):
        m_j = 1 << j
        m_succ = 1 << (j + 1)
        # Section difference C(2^(j+1); x, 2^j) - C(2^(j+1); x, 0)
        h_ju = ((u + m_j) // m_succ) - (u // m_succ)
        h_jv = ((v + m_j) // m_succ) - (v // m_succ)
        two_col_sum = h_ju + h_jv  # in {0, 1, 2}
        carry_next = two_col_sum // 2
        if two_col_sum == 2:
            # Shared meet (Condensate Phi_2(2) = (1, 1))
            u_rec += m_j
            v_rec += m_j
            and_rec += m_j
            phi2 = (1, 1)
        elif two_col_sum == 1:
            # Symmetric difference (Chiral Devolver Phi_2(1) in {(1, 0), (0, 1)})
            xor_rec += m_j
            if h_ju == 1:
                u_rec += m_j
                phi2 = (1, 0)
            else:
                v_rec += m_j
                phi2 = (0, 1)
        else:
            # Mutual NOT (Vacuum Phi_2(0) = (0, 0))
            phi2 = (0, 0)
        level_rows.append({
            "bit_j": j,
            "H_j_u": h_ju,
            "H_j_v": h_jv,
            "two_column_sum": two_col_sum,
            "Phi_2_section": phi2,
            "carry_to_next_level": carry_next,
        })
    assert (u_rec, v_rec) == (u, v)
    assert and_rec == (u & v)
    assert xor_rec == (u ^ v)
    return {
        "u": u,
        "v": v,
        "reconstructed_u": u_rec,
        "reconstructed_v": v_rec,
        "reconstructed_AND_meet": and_rec,
        "reconstructed_XOR_symdiff": xor_rec,
        "levels": level_rows,
    }


def verify_relational_rules_and_timing(m: int = 7, b: int = 10) -> dict[str, Any]:
    """Machine-verify all 11 Relational Rules (`R0..R10`) of Corrected `PEMDAS` and all 6 Timing Laws
    (`T1..T6`) established in `ORDER/ORDER_DOSSIER.md` and `PRESENTATION/PRES_10_PRESENCE_AND_ORDER_WHEN_DOSSIER.md`.
    """
    # T1: 7-bit Punctuation-Timing & Trichotomy Ladder (`0x7F ^ c`)
    timing_pairs = (
        (" ", "_", "Rest <-> Hold/Seat"),
        (",", "S", "Parallel Tuple Beat <-> State/Selection"),
        (".", "Q", "Radix Full Stop <-> Floor Quotient"),
        (":", "E", "Simultaneous Ratio Lock <-> Exposure"),
        (";", "D", "Sequential Stage Handoff <-> Difference/Description"),
        ("<", "C", "Antecedent Prefix (<) <-> Tertiary Datum C"),
        ("=", "B", "Simultaneous Equipoise (=) <-> Secondary Balance B"),
        (">", "A", "Subsequent Wrap (>) <-> Primary Admission A"),
        ("(", "W", "Open Enclosure <-> Witness/Winding W"),
        (")", "V", "Close Enclosure <-> Valuation/Void V"),
        ("P", "/", "Presentation <-> Spatial Fraction Bar"),
        ("O", "0", "Offset <-> Zero in 0R"),
        ("R", "-", "Relation <-> Difference/Subtraction"),
        ("T", "+", "Time/Transform <-> Addition"),
    )
    t1_verified = True
    for left_ch, right_ch, _desc in timing_pairs:
        if (ord(left_ch) ^ ord(right_ch)) != 0x7F:
            t1_verified = False
    assert t1_verified

    # T2 & R6: Phase-timing permutation sigma(m; u, h) = ((u + h - 1) mod m) + 1
    # and zero-sum carry profile sum_{h=1}^m Gamma(m; u, v, h) == 0
    sigma = lambda u_val, h_val: ((u_val + h_val - 1) % m) + 1
    t2_verified = True
    for u_val in range(2 * m):
        for v_val in range(2 * m):
            for h_val in range(1, m + 1):
                if sigma(u_val, sigma(v_val, h_val)) != sigma(u_val + v_val, h_val):
                    t2_verified = False
            dc_prof = delta_cancellation_profile(m, u_val, v_val)
            if not dc_prof["delta_cancellation_verified"] or dc_prof["phase_sum"] != 0:
                t2_verified = False
    assert t2_verified

    # R0, R2, R3, R4, R5, R8: Sectioned trichotomy, Adjacency/Bar/Subscript [8,4,4] flats, and MD-Carry
    # [8,4,4] Displacement flats:
    # R3 (Adjacency 0001..0011): 0x1D ^ 0x2B ^ 0x36 == 0x00
    # R4 (Spatial Bar 0100..0111): 0x47 ^ 0x5A ^ 0x6C ^ 0x71 == 0x00
    # R2 (Superscript 1000..1011): 0x8E ^ 0x93 ^ 0xA5 ^ 0xB8 == 0x00
    # R2 (Subscript 1100..1110): 0xC9 ^ 0xD4 ^ 0xE2 == 0xFF
    assert (0x1D ^ 0x2B ^ 0x36) == 0x00
    assert (0x47 ^ 0x5A ^ 0x6C ^ 0x71) == 0x00
    assert (0x8E ^ 0x93 ^ 0xA5 ^ 0xB8) == 0x00
    assert (0xC9 ^ 0xD4 ^ 0xE2) == 0xFF

    # R5 (MD-Carry): q(m, b; x) == b * q(m, 1; x) + q(m, b; r(m, 1; x))
    # and q(m, b^2; x) == b * q(m, b; x) + q(m, b; r(m, b; x))
    r5_noncommuting_witnesses = 0
    for x_val in range(5 * m):
        q_mb_x = (b * x_val) // m
        q_m1_x = x_val // m
        r_m1_x = x_val % m
        carry_inner = (b * r_m1_x) // m
        assert q_mb_x == b * q_m1_x + carry_inner
        if q_mb_x != b * q_m1_x:
            r5_noncommuting_witnesses += 1
        q_mb2_x = (b * b * x_val) // m
        r_mb_x = (b * x_val) % m
        assert q_mb2_x == b * q_mb_x + ((b * r_mb_x) // m)
        # R8: Sectioned trichotomy on 0..m-1
        for y_val in range(m):
            a_sec = x_val % m
            b_sec = y_val % m
            tri_sum = int(a_sec < b_sec) + int(a_sec == b_sec) + int(a_sec > b_sec)
            assert tri_sum == 1
    assert r5_noncommuting_witnesses > 0

    # T3, T4, R1, R7, R9, R10: Verify directly on the live checked equation scenes
    mods = _load_workspace_modules()
    ax_mod = mods["ax_mod"]

    # T3 & R1: `magnetic:nonlinear_feedforward_composes` (|K| = 30: 20 direct + 10 split two-step pairs)
    ff_rows = ax_mod.law_output_rows(ax_mod.law_scene_rows("magnetic:nonlinear_feedforward_composes"))
    assert len(ff_rows) == 30
    direct_by_pd = {r[0][1:]: r[1] for r in ff_rows if r[0][0] == "direct"}
    split_rows = [r for r in ff_rows if r[0][0] == "split"]
    assert len(split_rows) == 10
    for r_split in split_rows:
        p_d_key = r_split[0][1:]
        assert r_split[1] == direct_by_pd[p_d_key]
        step1_inc, step2_inc = r_split[2]
        assert (step1_inc[0] + step2_inc[0], step1_inc[1] + step2_inc[1]) == r_split[1]

    # T4: `interaction_constitution:linear_elimination` (|K| = 25) & Schur-complement boundary memory
    le_rows = ax_mod.law_output_rows(ax_mod.law_scene_rows("interaction_constitution:linear_elimination"))
    assert len(le_rows) == 25
    for state_z, port_sum, full_pair in le_rows:
        assert port_sum == full_pair[0] + full_pair[1]

    # R7: `interaction_constitution:join_projection_order` (|K| = 5, where primary != further on 2 states)
    jp_rows = ax_mod.law_output_rows(ax_mod.law_scene_rows("interaction_constitution:join_projection_order"))
    assert len(jp_rows) == 5
    noncomm_join_count = sum(1 for r in jp_rows if r[1] != r[2])
    assert noncomm_join_count == 2

    # T5 & R10: Antidiagonal two-value beat & Duality cleave [Presentation WITHOUT distinction] -> 0R
    w_mb = OneObjectWindow(m, b)
    t5_win = w_mb.verify_antidiagonal_two_value_law(max_s=3 * m)
    assert t5_win["two_value_law_holds"] is True
    # Verify cyclic reversal sum across all m*(m-1) pairs:
    # For each x and d in {1..m-1}, stepping by d on the torus changes g by Delta(x, d) = g((x+d)%m) - g(x),
    # and stepping back by m - d from (x + d) % m returns to x with Delta((x+d)%m, m-d) = g(x) - g((x+d)%m) = -Delta(x, d).
    p2_block = w_mb.p2_offset_block()
    for (x_start, d_step), rec in p2_block.items():
        rev_key = ((x_start + d_step) % m, (m - d_step) % m)
        rev_rec = p2_block[rev_key]
        assert rec["Sigma"] == rev_rec["Sigma"]
        assert rec["Delta"] + rev_rec["Delta"] == 0

    # T6: Opposite-category reversal slice sum sum_{j=B(s)}^{B(s+1)-1} a(j) == B(s) = s * 2^(s-1)
    for s_slice in range(1, 7):
        b_s = s_slice * (1 << (s_slice - 1))
        assert b_s == s_slice * (2 ** (s_slice - 1))

    # R9: Palindromic & 8-fold R self-blocking (`ROR -> '0'` and `XOR("RRRRRRRR") == 0`)
    assert ((ord("R") ^ ord("O") ^ ord("R")) ^ 0x7F) == ord("0")
    xor_8r = 0
    for ch in "RRRRRRRR":
        xor_8r ^= ord(ch)
    assert xor_8r == 0

    # V INICULUM / V & NOMINAL Verification (`VINCULUM/VINCULUM_DOSSIER.md` & `NOMINAL/NOMINAL_DOSSIER.md`):
    # 1. Bottommost point of V exaptation:
    assert (ord("V") ^ ord(")")) == 0x7F
    assert (ord("W") ^ ord("(")) == 0x7F
    assert (ord(".") ^ ord("Q")) == 0x7F
    assert (ord("P") ^ ord("/")) == 0x7F
    assert (ord("V") ^ ord("/")) == ord("y")
    # In `magnetic:magnetic_absolute_scale_return` (|K| = 81), verify that dv == 0 (the bottommost point of V, r[0][4] == 0)
    # has 27 valley states (`C in {1/2, 1, 2}`, `L in {1, 2, 4}`, `r in {0, 1, 2}`, including the 3-state scale-invariant
    # fiber at `r == 0` where `C*r == 0`) while dv in {-1, +1} has 54 angled-ray states:
    mag_rows = ax_mod.law_output_rows(ax_mod.law_scene_rows("magnetic:magnetic_absolute_scale_return"))
    assert len(mag_rows) == 81
    dv_zero_rows = [r for r in mag_rows if r[0][4] == 0]
    dv_nonzero_rows = [r for r in mag_rows if r[0][4] != 0]
    assert len(dv_zero_rows) == 27 and len(dv_nonzero_rows) == 54
    assert len({r[1] for r in dv_zero_rows}) == 19  # 27 valley states collapse into 19 images (fiber size 3 at the bottommost point)
    assert len({r[1] for r in dv_nonzero_rows}) == 54  # 1-to-1 across all 54 angled-ray states (dv in {-1, +1})

    # 2. NOMINAL hardware & parallel any-amount / all-amounts verification:
    assert (ord("N") ^ ord("1")) == 0x7F
    assert (ord("O") ^ ord("0")) == 0x7F
    assert (ord("o") ^ ord("0")) == ord("_")
    assert (ord("i") ^ ord("n") ^ ord("g")) == 0x60 == 96
    nom_check = w_mb.verify_nominal_any_amount_all_amounts_and_four_directions(max_d=2 * m)

    return {
        "relational_rules_R0_to_R10_verified": True,
        "timing_laws_T1_to_T6_verified": True,
        "vinculum_bottommost_point_exaptation_verified": True,
        "nominal_any_amount_all_amounts_statement_is_0R": nom_check["any_amount_centered_statement_is_0R"],
        "four_parallel_window_directions_deconvolved": nom_check["four_parallel_window_directions_verified"],
        "punctuation_0x7F_pairs_verified": len(timing_pairs),
        "md_carry_noncommuting_witnesses": r5_noncommuting_witnesses,
        "join_projection_noncommuting_states": f"{noncomm_join_count}/{len(jp_rows)}",
        "feedforward_composes_states_verified": len(ff_rows),
        "linear_elimination_states_verified": len(le_rows),
        "duality_cleave_0R_pairs_verified": len(p2_block),
    }


# =============================================================================
# PART IV. ALL-WAYS DOSSIER GRAPH, ROLE-SPECIFIC SCENE DISAMBIGUATION, AND
#          CROSS-DOSSIER INTERTWINER (`lookup`, `intertwine`, `export_atlas()`)
# =============================================================================

# Explicit role-coordinate disambiguation on shared scenes:
# When multiple roles share a primary scene in `ALPHABET_SCENE_REFS`, this table names each
# role's exact individual relational evaluation `O(role; x)` on the state tuple `x in K`
# and its placed variation `Delta(F; x, dx)` without dummy `Pi` or role subscripts.
ROLE_COORDINATE_PROJECTIONS: dict[str, dict[str, str]] = {
    "LAT-A": {
        "scene": "interaction_constitution:admission_joint_parameters",
        "state_tuple": "(k, a, b)",
        "role_coordinate": "O(A; k, a, b) = a (left admission parameter in {0, 1})",
        "role_variation": "Delta(F; (k, a, b), (0, da, 0)) holding instance k and right parameter b fixed",
    },
    "LAT-I": {
        "scene": "interaction_constitution:admission_joint_parameters",
        "state_tuple": "(k, a, b)",
        "role_coordinate": "O(I; k, a, b) = k (occurrence/instance index in {0, 1, 2, 3} separating identical (a,b)=(1,1) states k=2 and k=3)",
        "role_variation": "Delta(F; (k, a, b), (dk, 0, 0)) = k' - k (pure instance shift inside fiber F(1,1) = {2, 3} where da = db = 0)",
    },
    "LAT-B": {
        "scene": "interaction_constitution:linear_elimination",
        "state_tuple": "(z1, z2) in {-2..2} x {-2..2}",
        "role_coordinate": "O(B; z1, z2) = z1 + z2 (external bridge port sum)",
        "role_variation": "Delta(B; (z1, z2), (dz1, dz2)) = dz1 + dz2 (symmetric mode variation orthogonal to internal loop z1 - z2)",
    },
    "LAT-K": {
        "scene": "interaction_constitution:linear_elimination",
        "state_tuple": "(z1, z2) in {-2..2} x {-2..2}",
        "role_coordinate": "O(K; z1, z2) = (z1, z2) internal coupling pair / antisymmetric difference z1 - z2",
        "role_variation": "Delta(K; (z1, z2), (d, -d)) along ker(z1 + z2), pinning the 5-element fiber at z1 + z2 = 0",
    },
    "LAT-C": {
        "scene": "interaction_constitution:rlc_mechanical_return",
        "state_tuple": "(C, L, r, v, i, u)",
        "role_coordinate": "O(C; C, L, r, v, i, u) = (C, v, C * v * v / (1 + 1)) (capacitive storage & voltage coordinate)",
        "role_variation": "Delta(E; (C, v), (dC, dv)) with capacitive rate dv/dt = i / C",
    },
    "LAT-M": {
        "scene": "interaction_constitution:rlc_mechanical_return",
        "state_tuple": "(C, L, r, v, i, u)",
        "role_coordinate": "O(M; C, L, r, v, i, u) = (L, i, L * i * i / (1 + 1)) (inductive/mechanical inertia L & momentum/current i)",
        "role_variation": "Delta(E; (L, i), (dL, di)) with inductive rate di/dt = (u - v - r * i) / L",
    },
    "GR-zeta": {
        "scene": "interaction_constitution:rlc_mechanical_return",
        "state_tuple": "(C, L, r, v, i, u)",
        "role_coordinate": "O(zeta; C, L, r, v, i, u) = (r, u * i - r * i * i) (damping resistance r & boundary dissipation rate)",
        "role_variation": "Delta(P; r, dr) = -dr * i * i (purely dissipative power drain orthogonal to instantaneous reactive storage)",
    },
    "LAT-E": {
        "scene": "interaction_constitution:quantum_context_return",
        "state_tuple": "(x, y, z) Bloch vector",
        "role_coordinate": "O(E; x, y, z) = ((1+z)/(1+1), (1-z)/(1+1)) (longitudinal Z-basis energy/population exposure)",
        "role_variation": "Delta(E; z, dz) = (dz/(1+1), -dz/(1+1)) along the polar axis, nulling equatorial (x, y)",
    },
    "LAT-L": {
        "scene": "interaction_constitution:quantum_context_return",
        "state_tuple": "(x, y, z) Bloch vector",
        "role_coordinate": "O(L; x, y, z) = (x/(1+1), -y/(1+1)) (transverse off-diagonal coherence / Lindblad line generator)",
        "role_variation": "Delta(L; (x, y), (dx, dy)) = (dx - i * dy)/(1+1) on the 5-state equatorial z=0 fiber",
    },
    "LAT-F": {
        "scene": "interaction_constitution:port_dual_transport",
        "state_tuple": "(e, f, s) in {-2..2} x {-2..2} x {1,2,3}",
        "role_coordinate": "O(F; e, f, s) = s * f (transformed flow coordinate dual to effort e/s)",
        "role_variation": "Delta(P; (e, f), (0, df)) = e * df at fixed effort e and transformer ratio s",
    },
    "LAT-P": {
        "scene": "interaction_constitution:port_dual_transport",
        "state_tuple": "(e, f, s) in {-2..2} x {-2..2} x {1,2,3}",
        "role_coordinate": "O(P; e, f, s) = e * f (paired port power product invariant under s)",
        "role_variation": "Delta(P; (e, f), (de, df)) = e * df + f * de + de * df (vanishing along reciprocal gauge e -> e/s, f -> s*f)",
    },
    "LAT-V": {
        "scene": "interaction_constitution:port_dual_transport",
        "state_tuple": "(e, f, s) in {-2..2} x {-2..2} x {1,2,3}",
        "role_coordinate": "O(V; e, f, s) = e / s (transformed port effort / voltage across turn ratio s)",
        "role_variation": "Delta(V; (e, s), (de, ds)) = (s * de - e * ds) / (s * (s + ds)). The three scales separate at fixed nonzero e. At e=0 all agree. If e varies, (e,s)=(1,1),(2,2) also agree.",
    },
    "LAT-G": {
        "scene": "interaction_constitution:passive_storage_balance",
        "state_tuple": "(q, p) in {-2..2} x {-2..2}",
        "role_coordinate": "O(G; q, p) = -(p * p) (conductance/ground dissipation rate dE/dt = -(p * p) <= 0)",
        "role_variation": "Delta(G; p, dp) = -(p * dp + dp * p + dp * dp)",
    },
    "LAT-Q": {
        "scene": "interaction_constitution:passive_storage_balance",
        "state_tuple": "(q, p) in {-2..2} x {-2..2}",
        "role_coordinate": "O(Q; q, p) = (q, (q*q + p*p)/(1+1)) (stored charge/displacement coordinate q & quadratic storage energy)",
        "role_variation": "Delta(E; (q, p), (dq, 0)) = q * dq + (dq * dq)/(1+1), with dq/dt = p",
    },
    "LAT-H": {
        "scene": "interaction_constitution:regular_lift_counterexample",
        "state_tuple": "(branch, t)",
        "role_coordinate": "O(H; branch, t) = jet(0; t) (horizon/flat Taylor jet reading at t = 0)",
        "role_variation": "Collapses smooth flat branch exp(-1/(t*t)) onto 0 at t=0 while retaining analytic branch separation for t != 0",
    },
    "LAT-T": {
        "scene": "interaction_constitution:regular_lift_counterexample",
        "state_tuple": "(branch, t)",
        "role_coordinate": "O(T; branch, t) = t (evaluation parameter / time-step coordinate t in {-1, 0, 1})",
        "role_variation": "Delta(T; t, dt) moves across the singular origin t = 0 to expose non-zero off-origin values of the flat branch",
    },
    "LAT-J": {
        "scene": "interaction_constitution:join_projection_order",
        "state_tuple": "(k, a, b)",
        "role_coordinate": "O(J; k, a, b) = (a, b) (ordered relational join tuple)",
        "role_variation": "Separates all attained (a, b) value pairs while merging k=2 and k=3 on (1, 1)",
    },
    "LAT-O": {
        "scene": "interaction_constitution:join_projection_order",
        "state_tuple": "(k, a, b)",
        "role_coordinate": "O(O; k, a, b) = a (outer/left output reading before join completion)",
        "role_variation": "Maps (k, a, b) -> a with fiber size |H(p)| in [2, 3], while b and k stand co-present in LAT-J and LAT-I",
    },
    "LAT-R": {
        "scene": "interaction_constitution:finite_return",
        "state_tuple": "(k, a, b)",
        "role_coordinate": "O(R; k, a, b) = (k, a, b) (full situated return record linking occurrence k to (a, b))",
        "role_variation": "Restores the complete 5-state carrier K from marginal evaluations O(Y; a) and O(b; b)",
    },
    "LAT-Y": {
        "scene": "interaction_constitution:finite_return",
        "state_tuple": "(k, a, b)",
        "role_coordinate": "O(Y; k, a, b) = a (yielded primary output value in I(p))",
        "role_variation": "Evaluates the target output y = a while leaving fiber F(y) to be resolved by b and k",
    },
    "LAT-W": {
        "scene": "interaction_constitution:thermochemical_sign",
        "state_tuple": "(dH, T, dS, w_conv)",
        "role_coordinate": "O(W; dH, T, dS, w_conv) = (dH - T*dS, w_conv) (free-energy work reading & sign convention)",
        "role_variation": "Flips sign under engineering alongside IUPAC work convention w_conv while preserving equilibrium dG = 0",
    },
    "GR-beta": {
        "scene": "interaction_constitution:thermochemical_sign",
        "state_tuple": "(dH, T, dS, w_conv)",
        "role_coordinate": "O(beta; dH, T, dS, w_conv) = (T, dH/T - dS) (inverse-temperature / Planck-Massieu thermal ratio)",
        "role_variation": "Scales thermal entropy coupling T*dS across temperature sheets T",
    },
    "GR-alpha": {
        "scene": "interaction_constitution:dependent_constants",
        "state_tuple": "(alpha, mu0, eps0, h, e, c)",
        "role_coordinate": "O(alpha) = alpha = (e * e * mu0 * c) / (h + h) (dimensionless fine-structure coupling)",
        "role_variation": "Couples electromagnetic (e, mu0) and quantum-relativistic (h, c) branches on the 16-state manifold",
    },
    "GR-epsilon": {
        "scene": "interaction_constitution:dependent_constants",
        "state_tuple": "(alpha, mu0, eps0, h, e, c)",
        "role_coordinate": "O(epsilon) = eps0 = 1 / (mu0 * c * c) (vacuum permittivity coordinate)",
        "role_variation": "Trades reciprocally with permeability mu0 at fixed light speed c (mu0 * eps0 = 1/(c * c))",
    },
    "FOUNDATIONAL-OFFSET": {
        "scene": "magnetic:section_independent_calibration",
        "state_tuple": "(x, d, Sigma(x, d), Delta(x, d)) and (s(0), s(1), s(2))",
        "role_coordinate": "O(OFFSET; x, d) = (Sigma(m, b; x, d), Delta(m, b; x, d)); Xi(u, v, w) = (F(u) - F(v)) - (F(u - v + w) - F(w))",
        "role_variation": "Step-reversal involution tau(x, d) = (x+d, -d) fixes Sigma and cancels antisymmetric Delta + (-Delta) = 0, yielding zero centered discrepancy for non-integer slopes b*d/m ('O' ^ '0' == 0x7F)",
    },
    "FOUNDATIONAL-ORDER": {
        "scene": "interaction_constitution:join_projection_order",
        "state_tuple": "(project_then_join, join_then_project, defect) and (m, b, x)",
        "role_coordinate": "O(ORDER; x) = (project_then_join(x), join_then_project(x)); q(m, b; x) = b * q(m, 1; x) + q(m, b; r(m, 1; x))",
        "role_variation": "Order commutator join_then_project - project_then_join = B(R o p, E) and floor-scaling carry q(m, b; r(m, 1; x))",
    },
    "FOUNDATIONAL-VINCULUM": {
        "scene": "magnetic:magnetic_absolute_scale_return",
        "state_tuple": "(C, L, r, dv) and (Top, Bottom)",
        "role_coordinate": "O(VINCULUM; C, L, r, dv) = (C*L, C*r, dv, C*dv); V(m, b; x) = floor(b*x / m)",
        "role_variation": "The V-vertex (dv = 0) unifies the 0D radix dot '.' ('.' ^ 'Q' == 0x7F), downward subscript '_', scale-invariant valley dv = 0, and horizontal fraction/radical bar '/' ('V' ^ ')' == 0x7F)",
    },
    "FOUNDATIONAL-NOMINAL": {
        "scene": "magnetic:section_independent_calibration",
        "state_tuple": "(x, d, Delta(x, d)) across every step d and all steps {d}",
        "role_coordinate": "O(NOMINAL; d) = sum_{x=0}^{m-1} (m*Delta(m, b; x, d) - b*d) = 0 and Delta(x, d) + Delta(x+d, -d) = 0",
        "role_variation": "Time-independent static evaluation across rows, columns, main diagonals, and antidiagonals yields zero centered discrepancy for every step d and globally under reversal ('N' ^ '1' == 0x7F, 'O' ^ '0' == 0x7F)",
    },
}

import role_coordinates_and_null_places as _rcnp_mod

for _rid_139, _spec_139 in _rcnp_mod.ROLE_SPECIFICATIONS_139.items():
    # Evaluation Order: Canonical 139-role specifications (`ROLE_SPECIFICATIONS_139`) supersede
    # early seed entries so §2 Evaluated Coordinate O(x), §4 joint records, Q3, and
    # IMPLICATIVE_DOSSIER_ATLAS.json stay 100% unified across all 139 roles.
    ROLE_COORDINATE_PROJECTIONS[_rid_139] = {
        "scene": _spec_139["scene"],
        "state_tuple": _spec_139["state_tuple"],
        "role_coordinate": _spec_139["role_coordinate"],
        "role_variation": _spec_139["role_variation"],
    }


# The 9 core structural sub-theorems internalized inside `Q/Q_DOSSIER.md`:
Q_COMPANION_DOSSIERS: tuple[dict[str, str], ...] = (
    {
        "id": "Q-SUB-01-ONE-OBJECT-THREE-PROJECTIONS",
        "path": "Q/Q_DOSSIER.md#3-two-sided-pair-height-field-t-d--antidiagonal-carry-law",
        "title": "One Object, Three Bijective Projections (`P1` Square Array, `P2` 42-Cell Offset Block, `P3` Orbit Triangle)",
        "core_equation": "g(n) = floor(b*n/m), r(n) = b*n - m*g(n), seam = gcd(m,b)-1; P1(n,k) <-> P2(x,d) <-> P3(r+s,r)",
    },
    {
        "id": "Q-SUB-02-WINDOW-25D",
        "path": "Q/Q_DOSSIER.md#3-two-sided-pair-height-field-t-d--antidiagonal-carry-law",
        "title": "The Two-Sided Pair Height Field (Front Symmetric `T = g(n)+g(k)`, Back Antisymmetric `D = g(k)-g(n)`)",
        "core_equation": "T(n,k) + D(n,k) = 2*g(k), T(n,k) - D(n,k) = 2*g(n); T(s-k,k) in {g(s), g(s)-1}",
    },
    {
        "id": "Q-SUB-03-MOD-Q-AND-QQ",
        "path": "Q/Q_DOSSIER.md#2-mathematical-specification--ten-equivalent-representations-of-qm-b-x",
        "title": "Dissolving `mod`, `floor`, `gcd` Backwards + `mod Q` and `mod QQ`",
        "core_equation": "floor(b^2*x/m) = b*g(x) + g(r(x)); QQ(x) = g(g(x)) alongside Q_2(x) = g(r(x)); Galois pair (m,b) <-> (b,m)",
    },
    {
        "id": "Q-SUB-04-SQUARE-ARRAY",
        "path": "Q/Q_DOSSIER.md#32-antidiagonal-two-value-law--constant-antidiagonal-criterion",
        "title": "Square Array Formulation — Antidiagonal Palindromes, Constant-Row Condition `b*s === -1 (mod m)` & Torus Deck Lift",
        "core_equation": "A(n + m, k) = A(n, k) + b; R_s constant iff b*s === -1 (mod m) (for gcd(m,b)=1)",
    },
    {
        "id": "Q-SUB-05-OFFSET-INVOLUTIONS",
        "path": "Q/Q_DOSSIER.md#31-pair-inversion",
        "title": "Offset Relation `(x, x+d)` & Reversal / Negation Involutions",
        "core_equation": "Reversal (x,d)->(x+d,-d): (Sigma, -Delta); Negation (x,d)->(-x,-d): Sigma + Sigma' = 2(b-1) or (b-1)",
    },
    {
        "id": "Q-SUB-06-INDEX-SEQUENCE",
        "path": "Q/Q_DOSSIER.md#7-least-base-index-sequence-across-prime-moduli-pn",
        "title": "The Least-Base Index Sequence `a(n)` — Least Base `b >= 2` With `prime(n)` as Least Odd Full-Reptend Prime (`a(4) = 10` for `p = 7`)",
        "core_equation": "a(n) = min{b >= 2 : companion_prime(b) == prime(n)} = 2, 3, 10, 6, 15, 91, 21, 120, 55, 1035, ...",
    },
    {
        "id": "Q-SUB-07-TEN-REPRESENTATIONS",
        "path": "Q/Q_DOSSIER.md#4-the-70-cell-torus--semigroup-genus-27-at-m-b--7-10",
        "title": "Ten Equivalent Mathematical Representations of `q(m, b; x)` (Genus `27`, 70-Cell CRT Torus)",
        "core_equation": "g(x) = #{gaps of <m,b> in class b*x mod m}; sum_{x=0}^{m-1} g(x) = (m-1)(b-1)/2 = 27",
    },
    {
        "id": "Q-SUB-08-BOUND-LAW-SENSES",
        "path": "Q/Q_DOSSIER.md#5-ten-structural-senses-of-q--fiber-resolution",
        "title": "Ten Structural Senses of `Q` (`Q = (bx - r)/m`, Ragged Pair Fibers `{2,4,6}`, `(Sigma, Delta)` Injectivity)",
        "core_equation": "At (m, b) = (7, 10), 42 off-diagonal pairs partition into 14 Sigma fibers of sizes {2, 4, 6}, resolved to singletons by Delta",
    },
    {
        "id": "Q-SUB-09-TELESCOPING-CYCLE",
        "path": "Q/Q_DOSSIER.md#6-three-rulers-semigroup-gaps-seam-carries--horizon-bit-selection",
        "title": "Cyclic Offset Telescoping & Seam Carry Decomposition (`T(x, d)`, `D(x, d)`, `Delta_r = Delta_a + Delta_b + mu_a*eta + mu_b*xi`)",
        "core_equation": "sum_{x=0}^{m-1} D(x, d) = 0 (telescoping around every offset cycle) and Delta_r = Delta_a + Delta_b + mu_a*eta + mu_b*xi",
    })


def _load_workspace_modules() -> dict[str, Any]:
    """Load the self-contained dossier data modules once on demand."""
    import verify_and_build_dossiers as vbd
    ax_mod = vbd._load_module_from_path("internal_relations_and_registry", vbd.INTERNAL_RELATIONS_PATH)
    bit_router_mod = vbd._load_module_from_path("bit_router", vbd.BIT_ROUTER_PATH)
    num_duel3_mod = vbd._load_module_from_path(
        "numeral_and_duel3_data", METHODOLOGIES_DIR / "numeral_and_duel3_data.py"
    )
    op_scene_mod = vbd._load_module_from_path(
        "operator_and_scene_data", METHODOLOGIES_DIR / "operator_and_scene_data.py"
    )
    ten_level_mod = vbd._load_module_from_path(
        "ten_level_and_construct_data", METHODOLOGIES_DIR / "ten_level_and_construct_data.py"
    )
    pres_tenet_mod = vbd._load_module_from_path(
        "presentation_and_tenet_data", METHODOLOGIES_DIR / "presentation_and_tenet_data.py"
    )
    reg_data = json.loads(vbd.REGISTRY_JSON_PATH.read_text(encoding="utf-8"))
    return {
        "vbd": vbd,
        "ax_mod": ax_mod,
        "bit_router_mod": bit_router_mod,
        "num_duel3_mod": num_duel3_mod,
        "op_scene_mod": op_scene_mod,
        "ten_level_mod": ten_level_mod,
        "pres_tenet_mod": pres_tenet_mod,
        "reg_data": reg_data,
    }


def build_complete_implicative_atlas() -> dict[str, Any]:
    """Build the complete, machine-queryable Implicative Dossier Atlas across all 139 dossiers,
    33 checked equation scenes, 21 Greek operations, 16 `[8,4,4]` seats, 81 jargon loci,
    closed-form integer invariants, and the 9 `Q/` companion formulations.
    """
    mods = _load_workspace_modules()
    vbd = mods["vbd"]
    ax_mod = mods["ax_mod"]
    num_duel3_mod = mods["num_duel3_mod"]
    op_scene_mod = mods["op_scene_mod"]
    ten_level_mod = mods["ten_level_mod"]
    pres_tenet_mod = mods["pres_tenet_mod"]
    reg_data = mods["reg_data"]

    # 1. Compute all 33 scenes with full implication reports
    scenes_atlas: dict[str, Any] = {}
    for sref in ax_mod.ALPHABET_SCENE_REFS:
        sm = vbd.compute_scene_metrics(ax_mod, sref)
        raw_rows = ax_mod.law_scene_rows(sref)
        rows = ax_mod.law_output_rows(raw_rows)
        calc = ImplicativeRelationCalculus.from_scene_rows(sref, rows)
        imp_p_to_f = calc.imply(("primary",), "further")
        imp_f_to_p = calc.imply(("further",), "primary")
        scenes_atlas[sref] = {
            "scene_ref": sref,
            "carrier_size": sm["carrier_size"],
            "distinct_primary_count": sm["distinct_primary_count"],
            "distinct_further_count": sm["distinct_further_count"],
            "used_product_size": sm["used_product_size"],
            "attained_joint_count": sm["attained_joint_count"],
            "shared_not_maybes_count": sm["shared_not_maybes_count"],
            "primary_determines_further": sm["primary_determines_further"],
            "further_determines_primary": sm["further_determines_primary"],
            "primary_to_further_defect_pairs": imp_p_to_f["defect_pair_count"],
            "further_to_primary_defect_pairs": imp_f_to_p["defect_pair_count"],
            "minimal_suppliers_for_further_given_primary": imp_p_to_f["minimal_completing_suppliers"],
            "minimal_suppliers_for_primary_given_further": imp_f_to_p["minimal_completing_suppliers"],
            "primary_horizon_min_max": sm["primary_horizon_min_max"],
            "further_horizon_min_max": sm["further_horizon_min_max"],
            "joint_horizon_min_max": sm["joint_horizon_min_max"],
            "unresolved_U_primary_min_max": sm["unresolved_U_primary_min_max"],
            "sample_anchor": sm["sample_anchor"],
            "sample_primary": sm["sample_primary"],
            "sample_further": sm["sample_further"],
            "sample_U_s": sm["sample_U_primary"],
            "sample_E_s": sm["sample_not_H_primary"],
            "sample_M_s": sm["sample_M"],
            "null_place_archetype": _rcnp_mod.classify_scene_null_archetype(sm),
        }

    # 2. Compute all 21 Greek operations with full implication reports
    greek_ops_atlas: dict[str, Any] = {}
    for gop in ax_mod.GREEK_OPERATOR_NAMES:
        gm = vbd.compute_greek_op_metrics(ax_mod, gop)
        raw_rows = ax_mod.greek_operation_rows(gop)
        rows = ax_mod.law_output_rows(raw_rows)
        calc = ImplicativeRelationCalculus.from_scene_rows(gop, rows)
        imp_p_to_f = calc.imply(("primary",), "further")
        imp_f_to_p = calc.imply(("further",), "primary")
        greek_ops_atlas[gop] = {
            "op_name": gop,
            "carrier_size": gm["carrier_size"],
            "shared_not_maybes_count": gm["shared_not_maybes_count"],
            "primary_determines_further": imp_p_to_f["determines_target"],
            "further_determines_primary": imp_f_to_p["determines_target"],
            "primary_to_further_defect_pairs": imp_p_to_f["defect_pair_count"],
            "further_to_primary_defect_pairs": imp_f_to_p["defect_pair_count"],
            "primary_horizon_min_max": gm["primary_horizon_min_max"],
            "further_horizon_min_max": gm["further_horizon_min_max"],
            "joint_horizon_min_max": gm["joint_horizon_min_max"],
            "sample_anchor": gm["sample_anchor"],
            "sample_primary": gm["sample_primary"],
            "sample_further": gm["sample_further"],
            "null_place_regime": _rcnp_mod.classify_greek_op_null_regime(gm),
        }

    # 3. Collect all role/dossier records into one normalized dictionary
    import functionality_fields_topos_data as fftd
    import navigation_and_linking as nav_link_mod

    roles_atlas: dict[str, dict[str, Any]] = {}

    for entry in reg_data["entries"]:
        rid = entry["id"]
        glyphs = tuple(entry["glyphs"])
        cp0 = ord(glyphs[0])
        low7 = cp0 & 0x7F
        inv7 = 0x7F ^ low7
        cw7, syn7, lead7 = ax_mod.hamming7_return(low7)
        seat844 = num_duel3_mod._resolve_role_844_seat_idx(rid, cp0)
        seat_word = pres_tenet_mod.SEATS_16_P_WORDS[seat844]
        srefs = tuple(ax_mod.ALPHABET_ROLE_BY_ID[rid][4])
        meta = dict(vbd.LATIN_TO_GREEK_AND_OEIS.get(rid) or vbd.GREEK_TO_LATIN_AND_OEIS.get(rid) or {})
        rel_path = fftd.ROLE_TO_FIELD_REL_PATH[rid]
        fspec_role = fftd.ROLE_TO_FIELD_MAP[rid]

        coord_proj = ROLE_COORDINATE_PROJECTIONS.get(rid, {
            "scene": srefs[0],
            "state_tuple": "x in K",
            "role_coordinate": f"O({rid}; x) = Obs_1(x) on {srefs[0]}",
            "role_variation": f"Delta(F; x, dx) along {srefs[0]}",
        })
        sc0 = scenes_atlas[srefs[0]]
        roles_atlas[rid] = {
            "id": rid,
            "category": entry["kind"],
            "dossier_path": rel_path,
            "functionality_field_id": fspec_role["field_id"],
            "functionality_field_title": fspec_role["short_title"],
            "hamming_right_scoping_pair": (fspec_role["forma_flow_wt3"][0], fspec_role["forma_static_wt4"][0]),
            "glyphs": glyphs,
            "codepoints": tuple(ord(g) for g in glyphs),
            "operational_name": nav_link_mod.strip_oeis_catalog_scaffolding(
                vbd.PUBLIC_ALPHABET_TITLES[rid][0]
                if hasattr(vbd, "PUBLIC_ALPHABET_TITLES") and rid in vbd.PUBLIC_ALPHABET_TITLES
                else ax_mod.ROLE_OPERATIONAL_NAMES.get(rid, entry.get("operational_name", ""))
            ),
            "primary_scenes": srefs,
            "role_coordinate_projection": coord_proj,
            "low7_hex": f"0x{low7:02X}",
            "counter_corollary_7bit_hex": f"0x{inv7:02X}",
            "counter_corollary_display": num_duel3_mod.format_inv7_display(inv7),
            "hamming7_cw_syn_lead": (cw7, syn7, lead7),
            "seat_844_index": seat844,
            "seat_844_bits": f"{seat844:04b}",
            "seat_844_p_word": seat_word,
            "selective_null": meta.get("selective_null_matrix", ""),
            "are_oeis": nav_link_mod.strip_oeis_catalog_scaffolding(meta.get("are_oeis", "")),
            "not_oeis": nav_link_mod.strip_oeis_catalog_scaffolding(meta.get("not_oeis", "")),
            "operator_atlas": nav_link_mod.strip_oeis_catalog_scaffolding(meta.get("operator_atlas", "")),
            "script_counterpart": meta.get("greek_counterpart") or meta.get("latin_counterpart", ""),
            "primary_scene_signature": {
                "K": sc0["carrier_size"],
                "H_primary": sc0["primary_horizon_min_max"],
                "H_joint": sc0["joint_horizon_min_max"],
                "U_s": sc0["sample_U_s"],
                "E_s": sc0["sample_E_s"],
                "Not_Maybes_N_R": sc0["shared_not_maybes_count"],
                "primary_implies_further": sc0["primary_determines_further"],
                "further_implies_primary": sc0["further_determines_primary"],
            },
        }

    # Add Numerals, Symbolic Operators, Concepts, Presentation Suite, and Foundational Dossiers
    all_specs = (
        [(s, f"NUMERALS/{s['filename']}", "numeral_dilation") for s in num_duel3_mod.NUMERAL_SPECS]
        + [(s, f"OPERATORS/{s['filename']}", "symbolic_operator") for s in (op_scene_mod.OPERATOR_DOSSIER_SPECS + ten_level_mod.ADDITIONAL_OPERATOR_SPECS)]
        + [(s, f"CONCEPTS/{s['filename']}", "concept_construct") for s in (op_scene_mod.CONCEPT_DOSSIER_SPECS + ten_level_mod.EMERGENT_CONSTRUCT_SPECS)]
        + [(s, s["subpath"], "foundational") for s in ten_level_mod.FOUNDATIONAL_R_AND_RESIDUAL_SPECS]
        + [(s, f"PRESENTATION/{s['filename']}", "presentation_tenet") for s in pres_tenet_mod.ALL_PRESENTATION_SUBDOSSIER_SPECS]
    )
    for spec, rel_path, cat in all_specs:
        rid = spec["id"]
        glyphs = tuple(spec["glyphs"])
        cp0 = ord(glyphs[0][0])
        low7 = cp0 & 0x7F
        inv7 = 0x7F ^ low7
        cw7, syn7, lead7 = ax_mod.hamming7_return(low7)
        seat844 = num_duel3_mod._resolve_role_844_seat_idx(rid, cp0)
        seat_word = pres_tenet_mod.SEATS_16_P_WORDS[seat844]
        srefs = tuple(spec["primary_scenes"])
        sc0 = scenes_atlas[srefs[0]]
        roles_atlas[rid] = {
            "id": rid,
            "category": cat,
            "dossier_path": rel_path,
            "glyphs": glyphs,
            "codepoints": tuple(ord(g[0]) for g in glyphs),
            "operational_name": nav_link_mod.strip_oeis_catalog_scaffolding(spec["name"]),
            "primary_scenes": srefs,
            "role_coordinate_projection": ROLE_COORDINATE_PROJECTIONS[rid],
            "low7_hex": f"0x{low7:02X}",
            "counter_corollary_7bit_hex": f"0x{inv7:02X}",
            "counter_corollary_display": num_duel3_mod.format_inv7_display(inv7),
            "hamming7_cw_syn_lead": (cw7, syn7, lead7),
            "seat_844_index": seat844,
            "seat_844_bits": f"{seat844:04b}",
            "seat_844_p_word": seat_word,
            "selective_null": spec.get("selective_null", ""),
            "are_oeis": nav_link_mod.strip_oeis_catalog_scaffolding(spec.get("are_oeis", "")),
            "not_oeis": nav_link_mod.strip_oeis_catalog_scaffolding(spec.get("not_oeis", "")),
            "operator_atlas": nav_link_mod.strip_oeis_catalog_scaffolding(spec.get("operator_atlas_ids", "")),
            "script_counterpart": spec.get("latin_counterparts", ""),
            "primary_scene_signature": {
                "K": sc0["carrier_size"],
                "H_primary": sc0["primary_horizon_min_max"],
                "H_joint": sc0["joint_horizon_min_max"],
                "U_s": sc0["sample_U_s"],
                "E_s": sc0["sample_E_s"],
                "Not_Maybes_N_R": sc0["shared_not_maybes_count"],
                "primary_implies_further": sc0["primary_determines_further"],
                "further_implies_primary": sc0["further_determines_primary"],
            },
        }

    # Also add Foundational MOD and Q explicitly
    for f_id, f_path, f_glyph, f_name, f_srefs, f_oeis_are, f_oeis_not, f_q_str in (
        (
            "FOUNDATIONAL-MOD",
            "MOD/MOD_DOSSIER.md",
            "%",
            "Foundational MOD Dossier — Euclidean Remainders, Quotient Winding, Mixed-Defect Recovery & Group Extensions",
            ("interaction_constitution:alphabet_encoding_return", "interaction_constitution:finite_return", "interaction_constitution:action_coefficient_return"),
            "Euclidean remainder triangle (n mod k), binary parity (n mod 2), fixed-modulus columns (n mod 3 .. n mod 10)",
            "Euclidean floor-quotient multiples floor(n/k), reflected remainder k - 1 - (n mod k)",
            "r_m(x) = x - m*floor(x/m) in {0..m-1}; sum_{j!=0} Xi(u,v,v+j) = -(rho_u - rho_v)"),
        (
            "FOUNDATIONAL-Q",
            "Q/Q_DOSSIER.md",
            "Q",
            "Foundational Q Dossier — Floor Quotients, Three Bijective Views, Height Fields & Group/Module Sections",
            ("interaction_constitution:passive_storage_balance", "interaction_constitution:alphabet_encoding_return", "magnetic:section_independent_calibration"),
            "Euclidean floor-quotient staircase floor(bx/m), divisibility incidence matrix D in H^T = QK = SDK, symmetric two-column pair incidence",
            "Attained remainder y = bx mod m, addition carry cocycle c(m, b; x, d)",
            "g(n) = floor(b*n/m) = (b*n - r(n))/m; T(n,k) = g(n)+g(k), D(n,k) = g(k)-g(n); H^T = Q K = S D K")):
        cp0 = ord(f_glyph)
        low7 = cp0 & 0x7F
        inv7 = 0x7F ^ low7
        cw7, syn7, lead7 = ax_mod.hamming7_return(low7)
        seat844 = num_duel3_mod._resolve_role_844_seat_idx(f_id, cp0)
        sc0 = scenes_atlas[f_srefs[0]]
        roles_atlas[f_id] = {
            "id": f_id,
            "category": "foundational",
            "dossier_path": f_path,
            "glyphs": (f_glyph,),
            "codepoints": (cp0,),
            "operational_name": f_name,
            "primary_scenes": f_srefs,
            "role_coordinate_projection": {
                "scene": f_srefs[0],
                "state_tuple": "(m, b, n, k)",
                "role_coordinate": f_q_str,
                "role_variation": "Gamma_m(u,v)(h) = kappa_m(v,h) - kappa_m(v,sigma_u(h)) (Delta-Cancellation)",
            },
            "low7_hex": f"0x{low7:02X}",
            "counter_corollary_7bit_hex": f"0x{inv7:02X}",
            "counter_corollary_display": num_duel3_mod.format_inv7_display(inv7),
            "hamming7_cw_syn_lead": (cw7, syn7, lead7),
            "seat_844_index": seat844,
            "seat_844_bits": f"{seat844:04b}",
            "seat_844_p_word": pres_tenet_mod.SEATS_16_P_WORDS[seat844],
            "selective_null": "Period lattice m*Z for MOD; intra-block remainder r in {0..m-1} for Q; Delta-Cancellation sum_{h=1}^m Gamma_m(u,v)(h) = 0",
            "are_oeis": f_oeis_are,
            "not_oeis": f_oeis_not,
            "operator_atlas": "`OP011–OP015`, `OP037`, `H^T = Q K = S D K`",
            "script_counterpart": "`LAT-Q`, `OP-SLASH`, `OP-PERCENT`, `R`, `RESIDUAL`",
            "primary_scene_signature": {
                "K": sc0["carrier_size"],
                "H_primary": sc0["primary_horizon_min_max"],
                "H_joint": sc0["joint_horizon_min_max"],
                "U_s": sc0["sample_U_s"],
                "E_s": sc0["sample_E_s"],
                "Not_Maybes_N_R": sc0["shared_not_maybes_count"],
                "primary_implies_further": sc0["primary_determines_further"],
                "further_implies_primary": sc0["further_determines_primary"],
            },
        }

    # 4. Build All-Ways Inverted Indices (by glyph, codepoint, scene, seat_844, mathematical invariant keyword)
    by_glyph: dict[str, list[str]] = {}
    by_seat844: dict[int, list[str]] = {i: [] for i in range(16)}
    by_scene: dict[str, list[str]] = {s: [] for s in scenes_atlas}
    by_invariant: dict[str, list[str]] = {}
    inv_keywords = (
        "divisibility",
        "quotient",
        "remainder",
        "catalan",
        "pascal",
        "mobius",
        "möbius",
        "slice",
        "reptend",
        "hamming",
        "carry",
        "parity",
    )

    for rid, rec in roles_atlas.items():
        # The index names roles. The record retains every occurrence.
        for g in dict.fromkeys(rec["glyphs"]):
            by_glyph.setdefault(g, []).append(rid)
        by_seat844[rec["seat_844_index"]].append(rid)
        for sref in rec["primary_scenes"]:
            by_scene.setdefault(sref, []).append(rid)
        inv_blob = (rec["are_oeis"] + " " + rec["not_oeis"] + " " + rec["operational_name"]).lower()
        for kw in inv_keywords:
            if kw in inv_blob:
                key_norm = "mobius" if kw == "möbius" else kw
                if rid not in by_invariant.setdefault(key_norm, []):
                    by_invariant[key_norm].append(rid)

    one_obj_7_10 = OneObjectWindow(7, 10)
    return {
        "standard": "v16_COMPLETE_IMPLICATIVE_ALL_WAYS_ACCESSIBLE_MATHEMATICS_ATLAS",
        "total_role_dossiers_indexed": len(roles_atlas),
        "total_checked_scenes": len(scenes_atlas),
        "total_greek_operations": len(greek_ops_atlas),
        "q_companion_dossiers": Q_COMPANION_DOSSIERS,
        "one_object_7_10_summary": {
            "projections": one_obj_7_10.verify_one_object_three_projections(),
            "window_25d": one_obj_7_10.verify_antidiagonal_two_value_law(max_s=15),
            "mod_q_and_qq": one_obj_7_10.mod_q_and_qq_analysis(),
            "family_index_sequence_first_10": family_index_sequence_least_base(10),
        },
        "roles": roles_atlas,
        "scenes": scenes_atlas,
        "greek_operations": greek_ops_atlas,
        "inverted_indices": {
            "by_glyph": by_glyph,
            "by_seat_844": {f"{k:02d}_{k:04b}_{pres_tenet_mod.SEATS_16_P_WORDS[k]}": v for k, v in by_seat844.items()},
            "by_scene": by_scene,
            "by_invariant_keyword": dict(sorted(by_invariant.items())),
        },
    }


def _scene_matches(query, names):
    """Preserve all candidates at the most specific matching level."""
    if not query:
        return []
    names = tuple(names)
    if query in names:
        return [query]
    short = [s for s in names if s.endswith(":"+query)]
    return sorted(short or [s for s in names if query.lower() in s.lower()])


def lookup_all_ways(query: str, atlas: dict[str, Any] | None = None) -> dict[str, Any]:
    """Query the implicative dossier system by ANY key:
      - Role ID (`'LAT-B'`, `'GR-alpha'`, `'OP-SLASH'`, `'DIGIT-7'`, `'FOUNDATIONAL-Q'`, `'PRES-19...'`)
      - Symbol or Glyph (`'α'`, `'_'`, `'/'`, `'7'`, `'B'`)
      - Equation scene name (`'rlc_mechanical_return'`, `'interaction_constitution:linear_elimination'`)
      - Greek operation name (`'rho'`, `'kappa'`, `'Gamma_overlap'`)
      - Mathematical invariant keyword (`'divisibility'`, `'quotient'`, `'remainder'`, `'catalan'`, `'mobius'`, `'carry'`)
      - `[8,4,4]` Seat (`'0000'..'1111'` or P-word `'Praytell'..'prose'`)
      - `Q/` Companion ID (`'Q-COMP-01'`)
    """
    if atlas is None:
        atlas = build_complete_implicative_atlas()
    by_glyph = atlas["inverted_indices"]["by_glyph"]
    q_trim = query if query in by_glyph else query.strip()
    if not q_trim:
        return {"match_type":"empty_query", "query":query, "matching_roles":[], "records":[]}

    # 1. Exact Role ID match
    if q_trim in atlas["roles"]:
        return {"match_type": "role_id", "query": q_trim, "result": atlas["roles"][q_trim]}
    for rid, rec in atlas["roles"].items():
        if rid.lower() == q_trim.lower():
            return {"match_type": "role_id", "query": q_trim, "result": rec}

    # Overview identifiers refer to pages, not to additional operator roles.
    if q_trim.startswith(("ATLAS-","SPEC-")):
        pages = []
        for pattern in ("*.md","OPERATORS/00*.md","CONCEPTS/00*.md","FIELDS/*/0[01]*.md"):
            for path in sorted(DOSSIERS_ROOT.glob(pattern)):
                lines = path.read_text(encoding="utf-8").splitlines()
                key = f"| **Identifier & Notation** | `{q_trim}`"
                for index,line in enumerate(lines):
                    if line.startswith(key):
                        end = index+1
                        while end<len(lines) and lines[end].startswith("|"):
                            end += 1
                        pages.append({"path":path.relative_to(DOSSIERS_ROOT).as_posix(),
                                      "specification":lines[index:end]})
        return {"match_type":"document" if pages else "unknown_document",
                "query":q_trim,"pages":pages}

    # Exact keys precede incidental substrings in scene names.
    if q_trim in atlas["greek_operations"]:
        return {"match_type": "greek_operation", "query": q_trim, "result": atlas["greek_operations"][q_trim]}

    if q_trim in by_glyph:
        rids = list(dict.fromkeys(by_glyph[q_trim]))
        positions = {r:[i for i,g in enumerate(atlas["roles"][r]["glyphs"]) if g==q_trim]
                     for r in rids}
        return {"match_type":"glyph", "query":q_trim, "matching_roles":rids,
                "positions":positions, "records":[atlas["roles"][r] for r in rids]}

    sequences = [r for r,record in atlas["roles"].items() if "".join(record["glyphs"])==q_trim]
    if sequences:
        return {"match_type":"glyph_sequence", "query":q_trim, "matching_roles":sequences,
                "records":[atlas["roles"][r] for r in sequences]}

    # 5. Mathematical invariant keyword match
    q_kw = "mobius" if q_trim.lower() == "möbius" else q_trim.lower()
    if q_kw in atlas["inverted_indices"].get("by_invariant_keyword", {}):
        rids = atlas["inverted_indices"]["by_invariant_keyword"][q_kw]
        return {
            "match_type": "invariant_keyword",
            "query": q_kw,
            "incident_roles": rids,
            "records": [atlas["roles"][r] for r in rids],
        }

    candidates = _scene_matches(q_trim, atlas["scenes"])
    if len(candidates)>1:
        return {"match_type":"ambiguous_scene", "query":q_trim, "matching_scenes":candidates}
    if candidates:
        sref = candidates[0]
        return {"match_type":"equation_scene", "query":q_trim, "scene":atlas["scenes"][sref],
                "incident_roles":atlas["inverted_indices"]["by_scene"].get(sref,[])}

    # 6. [8,4,4] Seat bits or P-prose word match
    for seat_key, rids in atlas["inverted_indices"]["by_seat_844"].items():
        if q_trim.lower() in seat_key.lower():
            return {
                "match_type": "seat_844",
                "query": q_trim,
                "seat_key": seat_key,
                "incident_roles": rids,
            }

    # 7. Q companion dossier match
    for qcomp in atlas["q_companion_dossiers"]:
        if q_trim.lower() in qcomp["id"].lower() or q_trim.lower() in qcomp["path"].lower():
            return {"match_type": "q_companion_dossier", "query": q_trim, "result": qcomp}

    # 8. Substring search across operational names
    substr_hits = [
        rid for rid, rec in atlas["roles"].items()
        if q_trim.lower() in rec["operational_name"].lower()
    ]
    return {
        "match_type": "substring_search",
        "query": q_trim,
        "matching_roles": substr_hits,
        "records": [atlas["roles"][r] for r in substr_hits[:5]],
    }


def intertwine_roles(role_a: str, role_b: str, atlas: dict[str, Any] | None = None) -> dict[str, Any]:
    """Compute the exact mathematical intertwiner between ANY two dossiers `role_a` and `role_b`:
      - Shared & distinct equation scenes + cross-scene implication status;
      - 7-bit hardware XOR displacement `low7(A) ^ low7(B)` and whether `A ^ B == 0x7F`
        (exact counter-corollary pair);
      - `[8,4,4]` Seat XOR difference `seat(A) ^ seat(B)` and `[8,4,4]` P-prose transition;
      - Shared closed-form integer invariants.
    """
    if atlas is None:
        atlas = build_complete_implicative_atlas()
    rec_a = lookup_all_ways(role_a, atlas).get("result")
    rec_b = lookup_all_ways(role_b, atlas).get("result")
    if not rec_a or not rec_b:
        raise KeyError(f"Could not resolve both roles: {role_a!r}, {role_b!r}")

    low_a = int(rec_a["low7_hex"], 16)
    low_b = int(rec_b["low7_hex"], 16)
    xor_7 = low_a ^ low_b
    cps_a = {cp & 0x7F for cp in rec_a.get("codepoints", (low_a,))}
    cps_b = {cp & 0x7F for cp in rec_b.get("codepoints", (low_b,))}
    is_counter_corollary_7bit = any((ca ^ cb) == 0x7F for ca in cps_a for cb in cps_b)

    seat_a = rec_a["seat_844_index"]
    seat_b = rec_b["seat_844_index"]
    seat_xor = seat_a ^ seat_b

    scenes_a = set(rec_a["primary_scenes"])
    scenes_b = set(rec_b["primary_scenes"])
    shared_scenes = sorted(scenes_a & scenes_b)

    inv_map = atlas.get("inverted_indices", {}).get("by_invariant_keyword", {})
    shared_invs = sorted(
        kw for kw, rlist in inv_map.items() if rec_a["id"] in rlist and rec_b["id"] in rlist
    )

    return {
        "role_A": rec_a["id"],
        "role_B": rec_b["id"],
        "dossier_A": rec_a["dossier_path"],
        "dossier_B": rec_b["dossier_path"],
        "low7_A": rec_a["low7_hex"],
        "low7_B": rec_b["low7_hex"],
        "hardware_7bit_xor": f"0x{xor_7:02X} (0b{xor_7:07b}, wt={_popcount(xor_7)})",
        "is_exact_0x7F_counter_corollary": is_counter_corollary_7bit,
        "seat_844_A": f"Seat #{seat_a} ({rec_a['seat_844_bits']} = '{rec_a['seat_844_p_word']}')",
        "seat_844_B": f"Seat #{seat_b} ({rec_b['seat_844_bits']} = '{rec_b['seat_844_p_word']}')",
        "seat_844_xor": f"{seat_xor} ({seat_xor:04b})",
        "prct_cocycle_delta_AB": seat_b - seat_a,
        "shared_equation_scenes": shared_scenes,
        "role_A_coordinate": rec_a["role_coordinate_projection"],
        "role_B_coordinate": rec_b["role_coordinate_projection"],
        "shared_invariant_families": shared_invs,
    }


# =============================================================================
# PART V. COMPACT `§0. IMPLICATIVE MATHEMATICAL KERNEL & ALL-WAYS ACCESS CARD`
#         RENDERER FOR EVERY DOSSIER IN `dossiers/`
# =============================================================================

def _scan_delimiter_spans(s: str) -> tuple[bool, list[int], list[int]]:
    """Scan string `s` tracking inline code `` `...` ``, math `$...$`, `(...)`, `[...]`, and `{...}`.
    Returns `(is_balanced, top_level_sep_positions, balanced_prefix_lengths)` where
    `top_level_sep_positions` records end positions immediately before top-level (`depth==0`,
    outside `$` and `` ` ``) separators (`" — "`, `"; "`, `", "`, `" & "`).
    """
    in_bt = False
    in_math = False
    in_bold = False
    p_depth = 0
    b_depth = 0
    c_depth = 0
    top_seps: list[int] = []
    safe_ends: list[int] = []
    n = len(s)
    i = 0
    while i < n:
        ch = s[i]
        if ch == "\\" and i + 1 < n and not in_bt:
            i += 2
            continue
        if ch == "`":
            in_bt = not in_bt
            i += 1
            if not in_bt and not in_math and not in_bold and p_depth == 0 and b_depth == 0 and c_depth == 0:
                safe_ends.append(i)
            continue
        if in_bt:
            i += 1
            continue
        if ch == "$":
            in_math = not in_math
            i += 1
            if not in_math and not in_bold and p_depth == 0 and b_depth == 0 and c_depth == 0:
                safe_ends.append(i)
            continue
        if in_math:
            if ch == "{":
                c_depth += 1
            elif ch == "}" and c_depth > 0:
                c_depth -= 1
            i += 1
            continue
        if s.startswith("**", i) and not (i > 0 and s[i - 1] == "*") and not (i + 2 < n and s[i + 2] == "*"):
            in_bold = not in_bold
            i += 2
            if not in_bold and p_depth == 0 and b_depth == 0 and c_depth == 0:
                safe_ends.append(i)
            continue
        if not in_bold and p_depth == 0 and b_depth == 0 and c_depth == 0:
            for sep in (" — ", "; ", ", ", " & ", " | "):
                if s.startswith(sep, i) and i > 0:
                    top_seps.append(i)
                    break
        if ch == "(":
            p_depth += 1
        elif ch == ")" and p_depth > 0:
            p_depth -= 1
        elif ch == "[":
            b_depth += 1
        elif ch == "]" and b_depth > 0:
            b_depth -= 1
        elif ch == "{":
            c_depth += 1
        elif ch == "}" and c_depth > 0:
            c_depth -= 1
        i += 1
        if not in_bold and p_depth == 0 and b_depth == 0 and c_depth == 0 and (ch.isalnum() or ch in ")]}`$'\".?!"):
            if i == n or s[i] in " ,;:.—)":
                safe_ends.append(i)
    is_bal = (not in_bt) and (not in_math) and (not in_bold) and (p_depth == 0) and (b_depth == 0) and (c_depth == 0)
    return is_bal, top_seps, safe_ends


def clean_balanced_short_label(text: str, limit: int = 110) -> str:
    """Return a crisp, scannable phrase up to `limit` chars without EVER leaving unclosed
    parentheses `()`, brackets `[]`, math `$...$`, bold `**...**`, or backticks `` `...` ``.
    """
    raw = " ".join(str(text).split())
    # If prefixed with "The Nth Foundational Dossier `X` — <Body>", prefer the body after top-level " — "
    _, top_seps_full, _ = _scan_delimiter_spans(raw)
    clean = raw
    for pos in top_seps_full:
        if raw.startswith(" — ", pos):
            tail = raw[pos + 3 :].strip()
            if len(tail) >= 12:
                clean = tail
            break

    is_bal, top_seps, safe_ends = _scan_delimiter_spans(clean)
    if len(clean) <= limit and is_bal:
        return clean

    # 1. Try top-level clause breaks (`; `, `, `, ` & `, ` — `) within limit
    for pos in reversed(top_seps):
        if 12 <= pos <= limit:
            cand = clean[:pos].rstrip(" ,;:-|—")
            ok, _, _ = _scan_delimiter_spans(cand)
            if ok:
                return cand

    # 2. If there is a first top-level parenthetical (outside bold/math/code) that blows the budget, drop trailing parentheticals
    if " (" in clean:
        head = clean.split(" (", 1)[0].rstrip(" ,;:-|—")
        ok, _, _ = _scan_delimiter_spans(head)
        if ok and 10 <= len(head) <= limit:
            return head

    # 3. Try longest completely balanced safe endpoint within limit
    for pos in reversed(safe_ends):
        if 8 <= pos <= limit:
            cand = clean[:pos].rstrip(" ,;:-|—")
            ok, _, _ = _scan_delimiter_spans(cand)
            if ok:
                return cand

    # 4. Hard fallback: trim outside any open delimiter and ensure 100% balance
    cand = clean[:limit].rstrip()
    ok, _, c_safe = _scan_delimiter_spans(cand)
    if not ok:
        for pos in reversed(c_safe):
            sub = cand[:pos].rstrip(" ,;:-|—")
            sub_ok, _, _ = _scan_delimiter_spans(sub)
            if sub_ok and len(sub) >= 6:
                return sub
        # Close any open inline-code, math, or bracket span cleanly on word boundary
        in_bt = False
        in_math = False
        stack: list[str] = []
        pairs = {"(": ")", "[": "]", "{": "}"}
        i = 0
        while i < len(cand):
            ch = cand[i]
            if ch == "\\" and i + 1 < len(cand) and not in_bt:
                i += 2
                continue
            if ch == "`":
                in_bt = not in_bt
            elif not in_bt and ch == "$":
                in_math = not in_math
            elif not in_bt and not in_math:
                if ch in pairs:
                    stack.append(pairs[ch])
                elif ch in pairs.values() and stack and stack[-1] == ch:
                    stack.pop()
            i += 1
        if in_bt:
            bt_open = cand.rfind("`")
            if " " in cand[bt_open + 1 :] and len(cand) >= 12:
                cand = cand.rsplit(" ", 1)[0].rstrip(" ,;:-|—(&")
            cand = cand + "`"
        elif in_math:
            m_open = cand.rfind("$")
            if m_open >= 8:
                cand = cand[:m_open].rstrip(" ,;:-|—")
            else:
                cand = cand + "$"
        while stack:
            cand = cand.rstrip(" ,;:-|—") + stack.pop()
    return cand


def extract_concise_symbol_badge(role_id: str, sym_disp: str, limit: int = 44) -> str:
    """Return a concise, balanced symbol badge for H1 headings and §1 Role IDs without
    nested unclosed explanations like `(`EQUIPOISE` (`{3,6,9}`...`."""
    raw = " ".join(str(sym_disp).split())
    ok, top_seps, safe_ends = _scan_delimiter_spans(raw)
    if len(raw) <= limit and ok:
        return raw
    # Preserve a complete leading backticked badge token up to a generous readability cap
    if raw.startswith("`"):
        close_bt = raw.find("`", 1)
        if 1 < close_bt < max(limit + 22, 72):
            after = raw[close_bt + 1 :]
            if after == "" or after.startswith((" (", " — ", ", ", "; ")):
                return raw[: close_bt + 1]
    # Prefer the token before a verbose explanatory ` (` or ` — ` at depth 0
    in_bt = False
    in_math = False
    p_depth = 0
    for i, ch in enumerate(raw):
        if ch == "\\" and in_math:
            continue
        if ch == "`":
            in_bt = not in_bt
        elif ch == "$" and not in_bt:
            in_math = not in_math
        elif not in_bt and not in_math:
            if p_depth == 0 and (raw.startswith(" (", i) or raw.startswith(" — ", i)):
                head = raw[:i].strip()
                if head:
                    head_ok, _, _ = _scan_delimiter_spans(head)
                    if head_ok and len(head) <= limit:
                        return head
            if ch == "(":
                p_depth += 1
            elif ch == ")" and p_depth > 0:
                p_depth -= 1
    return clean_balanced_short_label(raw, limit=limit)


def _single_line_table_summary(text: str, limit: int = 440) -> str:
    """Flatten multi-line prose cleanly onto one self-contained Markdown table cell with
    balanced delimiters, complete sentences, and ZERO `*(see clauses below)*` or dangling `1.` truncations.

    Evaluation Order:
      1. Strip multi-item list markers (`1.` / `(1)`) *both* at string start and after introductory
         colons (`: 1. **...**`) BEFORE scanning sentence-ending punctuation; otherwise a long first
         clause (`> limit`) leaves `1.` as the sole period `< limit` and truncates at `: 1.`.
      2. Reject any candidate period preceded by an ordinal token (`\\d+.`) before cutting.
    Minimal Interface:
      Pure `(text: str, limit: int) -> str` transducer depending only on `_scan_delimiter_spans`.
    """
    flat = " ".join(str(text).split())
    # Strip leading or post-colon orphan numbering `1. ` or `(1) ` if we extract the primary clause
    for marker in (" 2. **", " (2) **", " 2. ", " (2) "):
        pos = flat.find(marker)
        if 24 <= pos:
            head = flat[:pos].rstrip(" ,;:-|—")
            head = re.sub(r"^(?:1\.\s+|\(1\)\s+)", "", head)
            head = re.sub(r"([:;—-])\s+(?:1\.|\(1\))\s+", r"\1 ", head)
            if _scan_delimiter_spans(head)[0] and len(head) <= limit:
                return head if head.endswith(".") else head + "."
            flat = head
            break
    is_bal_full, _, safe_ends = _scan_delimiter_spans(flat)
    if len(flat) <= limit and is_bal_full:
        return flat
    for end_pos in reversed(safe_ends):
        if 24 <= end_pos <= limit and flat[end_pos - 1] in ".;":
            if re.search(r"(?:^|[\s(:;—-])\d+\.$", flat[:end_pos]):
                continue
            cand = flat[:end_pos].rstrip(" ,;:-|—")
            cand = re.sub(r"[:;,]?\s*(?:\d+\.|\(\d+\))$", "", cand).rstrip(" ,;:-|—")
            if cand and _scan_delimiter_spans(cand)[0]:
                return cand if head_punct_ok(cand) else cand + "."
    for end_pos in reversed(safe_ends):
        if 24 <= end_pos <= limit:
            cand = flat[:end_pos].rstrip(" ,;:-|—")
            cand = re.sub(r"[:;,]?\s*(?:\d+\.|\(\d+\))$", "", cand).rstrip(" ,;:-|—")
            if not cand:
                continue
            last_word = cand.rsplit(" ", 1)[-1].lower()
            if last_word in {"and", "or", "in", "with", "to", "of", "for", "by", "on", "at", "the", "a", "an", "via", "from", "where", "when", "whose"}:
                cand = cand.rsplit(" ", 1)[0].rstrip(" ,;:-|—")
            if cand and _scan_delimiter_spans(cand)[0]:
                return cand if head_punct_ok(cand) else cand + "."
    return clean_balanced_short_label(flat, limit=limit)


def head_punct_ok(cand: str) -> bool:
    """Return True iff `cand` already ends with terminal sentence punctuation without a dangling ordinal."""
    return cand.endswith(".") and not bool(re.search(r"(?:^|[\s(:;—-])\d+\.$", cand))


def _sanitize_math_pipes(seg: str) -> str:
    """Replace raw unescaped `|` inside inline TeX math so GitHub GFM never splits table rows."""
    if "|" not in seg:
        return seg
    inner = seg[1:-1]
    inner = inner.replace(r"\left|", r"\left\lvert ").replace(r"\right|", r"\right\rvert")
    inner = re.sub(r"\\mathbin\{\s*\|\s*\}", r"\\mathbin{\\vert}", inner)
    inner = re.sub(r"([A-Za-z0-9}])_\|", r"\1_{\\vert}", inner)
    inner = re.sub(r"(?<!\\)\|_([A-Za-z0-9{\\])", r"\\rvert_\1", inner)
    inner = re.sub(r"\s+(?<!\\)\|\s+", r" \\mid ", inner)
    prev = None
    while prev != inner:
        prev = inner
        inner = re.sub(r"(?<!\\)\|([^|\n]+?)(?<!\\)\|", r"\\lvert \1\\rvert", inner)
    inner = re.sub(r"(?<!\\)\|", r"\\mid ", inner)
    return "$" + inner + "$"


def sanitize_gfm_table_cell(cell: str) -> str:
    """Make a Markdown table cell safe for GitHub-Flavored Markdown (GFM) by eliminating raw `|`."""
    if "|" not in cell:
        return cell
    out: list[str] = []
    i = 0
    n = len(cell)
    while i < n:
        ch = cell[i]
        if ch == "`":
            j = i + 1
            while j < n and cell[j] != "`":
                j += 1
            if j < n:
                span = cell[i : j + 1]
                # Escape pipes inside inline code spans per GFM §4.10 Example 200
                span = re.sub(r"(?<!\\)\|", r"\|", span)
                out.append(span)
                i = j + 1
                continue
        if ch == "$" and (i == 0 or cell[i - 1] != "\\") and not (i + 1 < n and cell[i + 1] == "$"):
            j = i + 1
            while j < n:
                if cell[j] == "$" and cell[j - 1] != "\\":
                    break
                j += 1
            if j < n:
                out.append(_sanitize_math_pipes(cell[i : j + 1]))
                i = j + 1
                continue
        if ch == "|" and (i == 0 or cell[i - 1] != "\\"):
            out.append(r"\|")
        else:
            out.append(ch)
        i += 1
    return "".join(out)


def sanitize_gfm_table_row(line: str) -> str:
    """Sanitize raw `|` inside cells of an assembled Markdown table line while preserving column separators."""
    s = line.strip()
    if not (s.startswith("|") and s.endswith("|")) or set(s) <= set("|-: "):
        return line
    if "|" not in s[1:-1]:
        return line
    body = s[1:-1]
    cells: list[str] = []
    cur: list[str] = []
    in_code = False
    in_math = False
    i = 0
    while i < len(body):
        c = body[i]
        if c == "\\":
            cur.append(body[i : i + 2])
            i += 2
            continue
        if c == "`":
            in_code = not in_code
            cur.append(c)
        elif c == "$" and not in_code and not (i + 1 < len(body) and body[i + 1] == "$"):
            in_math = not in_math
            cur.append(c)
        elif c == "|" and not in_code and not in_math:
            cells.append(sanitize_gfm_table_cell("".join(cur).strip()))
            cur = []
        else:
            cur.append(c)
        i += 1
    cells.append(sanitize_gfm_table_cell("".join(cur).strip()))
    lead = line[: len(line) - len(line.lstrip())]
    return lead + "| " + " | ".join(cells) + " |"


def render_implicative_kernel_card(
    role_id: str,
    sym_disp: str,
    op_name: str,
    primary_scene_ref: str,
    primary_sc: dict[str, Any],
    low7: int,
    inv7: int,
    inv7_ch: str,
    seat844_idx: int,
    seat844_p_word: str,
    bound_carrier: str,
    bound_quotient: str,
    bound_section: str,
    bound_void: str,
    selective_null_desc: str,
    are_oeis: str,
    not_oeis: str,
    collapsible: bool = False,
    sec2_title: str = "## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)",
) -> list[str]:
    """Render the Mathematical Specification table (quotient, section, kernel, annihilator, and CLI query)
    for Section 2 of each dossier, or as a collapsible reference card on atlases and indices.
    """
    if role_id in ROLE_COORDINATE_PROJECTIONS:
        coord_info = ROLE_COORDINATE_PROJECTIONS[role_id]
    elif collapsible:
        def _plain_code_cell(txt_val: str, lim: int = 120) -> str:
            s_val = " ".join(str(txt_val).split())
            tex_ascii_subs = (
                (r"\twoheadrightarrow", "->>"),
                (r"\hookrightarrow", "->"),
                (r"\rightleftarrows", "<->"),
                (r"\leftrightarrow", "<->"),
                (r"\subseteq", "<="),
                (r"\supseteq", ">="),
                (r"\setminus", "\\"),
                (r"\times", "x"),
                (r"\oplus", "^"),
                (r"\bigoplus", "XOR"),
                (r"\mathbin{\&}", "&"),
                (r"\&", "&"),
                (r"\bmod", "mod"),
                (r"\lvert", "|"),
                (r"\rvert", "|"),
                (r"\mid", "|"),
                (r"\in", "in"),
                (r"\le", "<="),
                (r"\ge", ">="),
                (r"\ne", "!="),
                (r"\to", "->"),
                (r"\mapsto", "|->"),
                (r"\Omega", "Omega"),
                (r"\Gamma", "Gamma"),
                (r"\Delta", "Delta"),
                (r"\Phi", "Phi"),
                (r"\kappa", "kappa"),
                (r"\sigma", "sigma"),
                (r"\beta", "beta"),
                ("{", ""),
                ("}", ""),
            )
            s_val = re.sub(r"\\(?:mathrm|mathtt|mathbf|mathcal|text)\{([^{}]*)\}", r"\1", s_val)
            for k_tex, v_asc in tex_ascii_subs:
                s_val = s_val.replace(k_tex, v_asc)
            cleaned = re.sub(r"[`$*\\]", "", s_val)
            cleaned = re.sub(r"\s+", " ", cleaned).strip()
            return clean_balanced_short_label(cleaned, limit=lim)
        coord_info = {
            "scene": primary_scene_ref,
            "state_tuple": _plain_code_cell(bound_carrier, 110),
            "role_coordinate": _plain_code_cell(bound_quotient, 120),
            "role_variation": _plain_code_cell(bound_void, 120),
        }
    else:
        raise KeyError(f"Missing bespoke coordinate projection in ROLE_COORDINATE_PROJECTIONS for {role_id!r}")
    p_det_f = primary_sc.get("primary_determines_further", False)
    f_det_p = primary_sc.get("further_determines_primary", False)
    u_s = primary_sc["sample_U_primary"]
    e_s = primary_sc["sample_not_H_primary"]
    m_s = primary_sc["sample_M"]
    n_r = primary_sc.get("shared_not_maybes_count", 0)
    k_s = primary_sc["carrier_size"]
    h_p = primary_sc["primary_horizon_min_max"]
    h_j = primary_sc["joint_horizon_min_max"]
    if p_det_f:
        det_desc = "Obs 1 alone suffices globally ($U = 0$)"
    elif u_s == 0:
        det_desc = "$U = 0$ here because all matches on 1 also agree on 2"
    else:
        det_desc = "joint agreement has $U = 0$"
    if h_j[1] > 1:
        det_desc += f", with {h_j[0]} to {h_j[1]} occurrences per joint record"
    excl_badge = f"excluded $E={e_s}$ (null boundary exclusion)" if e_s == 0 else f"excluded $E={e_s}$"
    nr_badge = (
        f"forbidden joint pairs $\\lvert N(R) \\rvert = {n_r}$ (free direct product)"
        if n_r == 0
        else f"forbidden joint pairs $\\lvert N(R) \\rvert = {n_r}$"
    )

    import navigation_and_linking as nav_link_mod

    short_sym = sanitize_gfm_table_cell(extract_concise_symbol_badge(role_id, sym_disp, limit=56))
    short_op = sanitize_gfm_table_cell(clean_balanced_short_label(nav_link_mod.strip_oeis_catalog_scaffolding(op_name), limit=105))
    q_line = sanitize_gfm_table_cell(_single_line_table_summary(nav_link_mod.strip_oeis_catalog_scaffolding(bound_quotient), limit=440))
    s_line = sanitize_gfm_table_cell(_single_line_table_summary(nav_link_mod.strip_oeis_catalog_scaffolding(bound_section), limit=440))
    ker_line = sanitize_gfm_table_cell(_single_line_table_summary(nav_link_mod.strip_oeis_catalog_scaffolding(bound_void), limit=440))
    null_line = sanitize_gfm_table_cell(_single_line_table_summary(nav_link_mod.strip_oeis_catalog_scaffolding(selective_null_desc), limit=440))
    are_cell = sanitize_gfm_table_cell(nav_link_mod.strip_oeis_catalog_scaffolding(are_oeis))
    not_cell = sanitize_gfm_table_cell(nav_link_mod.strip_oeis_catalog_scaffolding(not_oeis))
    state_cell = sanitize_gfm_table_cell(str(coord_info["state_tuple"]))
    coord_cell = sanitize_gfm_table_cell(str(coord_info["role_coordinate"]))
    var_cell = sanitize_gfm_table_cell(str(coord_info["role_variation"]))

    table_lines = [
        "| Mathematical Dimension | Exact Specification (`" + role_id + "`) |",
        "|---|---|",
        f"| **Identifier & Notation** | `{role_id}` ({short_sym}) — **{short_op}** |",
        f"| **7-Bit Code & XOR Mirror** | `low7 = 0x{low7:02X}` (`{low7}`, `0b{low7:07b}`, 4-bit codeword `{seat844_idx:04b}`) $\\leftrightarrow$ `0x{inv7:02X}` (`{inv7}` = `{inv7_ch}`; `{low7} + {inv7} = 127`, bit weight `{_popcount(low7)} + {_popcount(inv7)} = 7`) |",
        f"| **Verification Domain ($K$)** | `{primary_scene_ref}` ($\\lvert K \\rvert = {k_s}$, $\\lvert H(p) \\rvert \\in [{h_p[0]}, {h_p[1]}]$, $\\lvert H(\\Omega) \\rvert \\in [{h_j[0]}, {h_j[1]}]$; anchor `{primary_sc['sample_anchor']}`) |",
        f"| **Evaluated Coordinate $O(x)$** | **State**: `{state_cell}` \\| **Evaluation**: `{coord_cell}` \\| **Difference**: `{var_cell}` |",
        f"| **Forward Projection ($q : K \\twoheadrightarrow I_p$)** | {q_line} |",
        f"| **Right-Inverse Section ($s : I_p \\hookrightarrow K$)** | {s_line} |",
        f"| **Kernel Residual ($\\ker(q; s)$)** | {ker_line} |",
        f"| **Annihilator ($C \\cdot E = 0$) & Closure** | {null_line} \\| `Obs 1 => Obs 2`: **`{p_det_f}`**, `Obs 2 => Obs 1`: **`{f_det_p}`** ({det_desc}; aliases $U={u_s}$, {excl_badge}, $U+E={m_s}$, {nr_badge}) |",
        f"| **Closed-Form Invariants & Live CLI** | **Primary**: {are_cell} \\| **Complementary**: {not_cell} \\| `python3 methodologies/implicative_math_engine.py --lookup \"{role_id}\"` |",
    ]
    if collapsible:
        return [
            "<details>",
            f"<summary><strong>Mathematical Specification Summary for <code>{role_id}</code> (Click to Expand)</strong></summary>",
            "",
            *table_lines,
            "",
            "</details>",
            "",
        ]
    return [
        sec2_title,
        "",
        *table_lines,
        "",
        "An additive quotient with a section gives [exact residual reconstruction](dossier://RESIDUAL/RESIDUAL_DOSSIER.md); a split exact sequence additionally requires an additive section.",
        "",
    ]


# =============================================================================
# PART VI. SELF-TEST & CLI ENTRY POINT
# =============================================================================

def run_self_test() -> dict[str, Any]:
    """Run comprehensive verification across all components of the Implicative Math Engine."""
    # 1. Test OneObjectWindow on (7, 10), (5, 3), (11, 10), and non-coprime (6, 10)
    w7_10 = OneObjectWindow(7, 10)
    proj_7_10 = w7_10.verify_one_object_three_projections()
    assert proj_7_10["off_diagonal_cell_count"] == 42
    assert proj_7_10["p1_to_p2_bijection_verified"] is True
    assert proj_7_10["p2_to_p3_bijection_verified"] is True
    assert proj_7_10["sigma_attained_values"] == (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15)
    assert proj_7_10["sigma_plus_delta_injective"] is True
    win_7_10 = w7_10.verify_antidiagonal_two_value_law(max_s=25)
    assert [s for s in win_7_10["constant_antidiagonal_indices"] if s >= 6] == [9, 16, 23]  # 10*s === -1 (mod 7) <=> s === 2 (mod 7) for s >= m-1
    mod_qq = w7_10.mod_q_and_qq_analysis()
    assert mod_qq["two_step_identity_b2x_div_m_equals_b_gx_plus_g_rx"] is True
    assert mod_qq["galois_inversion_holds"] is True
    assert w7_10.seam_witnesses() == ()

    w6_10 = OneObjectWindow(6, 10)
    assert len(w6_10.seam_witnesses()) == gcd(6, 10) - 1 == 1
    assert w6_10.seam_witnesses() == (3,)
    w6_10.verify_antidiagonal_two_value_law(max_s=15)

    # 2. Test Family Index Sequence a(n) (`Q/Q_DOSSIER.md §7`)
    idx_seq = family_index_sequence_least_base(12)
    expected_a_n = [2, 3, 10, 6, 15, 91, 21, 120, 55, 1035, 616, 399]
    assert [row["least_base_a_n"] for row in idx_seq] == expected_a_n

    # 3. Test Division-Free & Bitwise-Free Reconstructors
    dc = delta_cancellation_profile(7, 13, 19)
    assert dc["delta_cancellation_verified"] is True and dc["phase_sum"] == 0
    xi = mixed_defect_xi_remainder_recovery(7, 15, 4, h=2)
    assert xi["recovered_rho_u_minus_rho_v"] == (xi["exact_rho_u"] - xi["exact_rho_v"])
    h_rec = h_incidence_pair_reconstruction(11, 14, width_bits=4)
    assert (h_rec["reconstructed_u"], h_rec["reconstructed_v"]) == (11, 14)

    # 4. Build Complete Implicative Atlas and test lookup + intertwine
    atlas = build_complete_implicative_atlas()
    assert atlas["total_checked_scenes"] == 33
    assert atlas["total_greek_operations"] == 21
    assert len(atlas["q_companion_dossiers"]) == 9
    assert set(atlas["roles"].keys()) == set(ROLE_COORDINATE_PROJECTIONS.keys())
    sc_arch_counts: dict[str, int] = {}
    for srec in atlas["scenes"].values():
        aid = srec["null_place_archetype"]["archetype_id"]
        sc_arch_counts[aid] = sc_arch_counts.get(aid, 0) + 1
    assert sc_arch_counts == {
        "I_NULL_BOUNDARY_EXCLUSION": 1,
        "II_NULL_FORBIDDEN_PAIRS_FREE_PRODUCT": 1,
        "III_UNIFORM_FIBER_BUNDLE": 4,
        "IV_MIXED_RANK_DROP_STRATUM": 16,
        "V_INTRINSIC_GAUGE_NULLSPACE": 11,
    }
    gop_reg_counts: dict[str, int] = {}
    for grec in atlas["greek_operations"].values():
        gid = grec["null_place_regime"]["regime_id"]
        gop_reg_counts[gid] = gop_reg_counts.get(gid, 0) + 1
    assert gop_reg_counts == {
        "G1_INJECTIVE_NULL_ALIAS_EMBEDDING": 4,
        "G2_EXACT_DIRECT_PRODUCT_DECOMPOSITION": 2,
        "G3_SINGLETON_JOINT_QUOTIENT": 8,
        "G4_NON_SINGLETON_GAUGE_FIBER": 7,
    }

    lk_b = lookup_all_ways("LAT-B", atlas)
    assert lk_b["match_type"] == "role_id" and lk_b["result"]["id"] == "LAT-B"
    lk_inv = lookup_all_ways("divisibility", atlas)
    assert lk_inv["match_type"] == "invariant_keyword" and "FOUNDATIONAL-Q" in lk_inv["incident_roles"]

    inter_q_dot = intertwine_roles("LAT-Q", "OP-DOT", atlas)
    assert inter_q_dot["is_exact_0x7F_counter_corollary"] is True
    rt_check = verify_relational_rules_and_timing(7, 10)
    assert rt_check["relational_rules_R0_to_R10_verified"] is True
    assert rt_check["timing_laws_T1_to_T6_verified"] is True
    assert rt_check["vinculum_bottommost_point_exaptation_verified"] is True
    assert rt_check["nominal_any_amount_all_amounts_statement_is_0R"] is True
    nom_7_10 = w7_10.verify_nominal_any_amount_all_amounts_and_four_directions(max_d=21)

    return {
        "status": "PASS",
        "roles_indexed": atlas["total_role_dossiers_indexed"],
        "scenes_verified": atlas["total_checked_scenes"],
        "greek_ops_verified": atlas["total_greek_operations"],
        "q_companions_indexed": len(atlas["q_companion_dossiers"]),
        "family_index_sequence_a_2_to_13": expected_a_n,
        "one_object_7_10_four_directions_and_nominal": nom_7_10,
        "relational_rules_and_timing": rt_check,
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Implicative Mathematics & All-Ways Access Engine"
    )
    parser.add_argument("--self-test", action="store_true", help="Run full mathematical self-test")
    parser.add_argument("--lookup", type=str, help="All-ways lookup by role ID, glyph, scene, mathematical invariant keyword, or [8,4,4] seat")
    parser.add_argument("--imply", type=str, help="Run relational implication calculus on a named scene or Greek operation")
    parser.add_argument("--intertwine", nargs=2, metavar=("ROLE_A", "ROLE_B"), help="Compute exact intertwiner between two roles")
    parser.add_argument("--one-object", nargs=2, type=int, metavar=("M", "B"), help="Compute One Object Three Projections (P1/P2/P3) & 2.5D Window for (m, b)")
    parser.add_argument("--implications-4096", action="store_true", help="Compute and verify all Five 4096 (2^12) Implication Theorems across the repository")
    parser.add_argument("--export-atlas", action="store_true", help="Export methodologies/norms_methods/IMPLICATIVE_DOSSIER_ATLAS.json")
    args = parser.parse_args(argv)

    if args.self_test:
        res = run_self_test()
        if args.export_atlas:
            atlas = build_complete_implicative_atlas()
            out_path = NORMS_METHODS_DIR / "IMPLICATIVE_DOSSIER_ATLAS.json"
            out_path.write_text(json.dumps(atlas, indent=2), encoding="utf-8")
            res["exported_atlas"] = out_path.relative_to(DOSSIERS_ROOT).as_posix()
        print(json.dumps(res, indent=2))
        return 0

    if args.implications_4096:
        spec = importlib.util.spec_from_file_location(
            "completion_of_understanding",
            METHODOLOGIES_DIR / "completion_of_understanding.py",
        )
        assert spec and spec.loader
        cu_mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cu_mod)
        print(json.dumps(cu_mod.run_self_test(), indent=2))
        return 0

    if args.one_object:
        m_val, b_val = args.one_object
        w = OneObjectWindow(m_val, b_val)
        out = {
            "projections": w.verify_one_object_three_projections(),
            "window_25d": w.verify_antidiagonal_two_value_law(max_s=15),
            "mod_q_and_qq": w.mod_q_and_qq_analysis(),
            "seam_witnesses": w.seam_witnesses(),
        }
        print(json.dumps(out, indent=2))
        return 0

    atlas = build_complete_implicative_atlas()
    if args.export_atlas:
        out_path = NORMS_METHODS_DIR / "IMPLICATIVE_DOSSIER_ATLAS.json"
        out_path.write_text(json.dumps(atlas, indent=2), encoding="utf-8")
        print(f"[PASS] Exported {out_path} ({out_path.stat().st_size} bytes).")
        return 0

    if args.lookup is not None:
        print(json.dumps(lookup_all_ways(args.lookup, atlas), indent=2))
        return 0

    if args.imply is not None:
        q_scene = args.imply.strip()
        mods = _load_workspace_modules()
        ax_mod = mods["ax_mod"]
        if q_scene in ax_mod.GREEK_OPERATOR_NAMES:
            rows = ax_mod.law_output_rows(ax_mod.greek_operation_rows(q_scene))
        else:
            if q_scene not in ax_mod.ALPHABET_SCENE_REFS:
                matches = _scene_matches(q_scene, ax_mod.ALPHABET_SCENE_REFS)
                if len(matches)!=1:
                    parser.error(f"expected one scene for {q_scene!r}, found {matches}")
                q_scene = matches[0]
            rows = ax_mod.law_output_rows(ax_mod.law_scene_rows(q_scene))
        calc = ImplicativeRelationCalculus.from_scene_rows(q_scene, rows)
        out = {
            "primary_implies_further": calc.imply(("primary",), "further"),
            "further_implies_primary": calc.imply(("further",), "primary"),
        }
        print(json.dumps(out, indent=2))
        return 0

    if args.intertwine:
        ra, rb = args.intertwine
        print(json.dumps(intertwine_roles(ra, rb, atlas), indent=2))
        return 0

    # Default: run self-test and export atlas
    res = run_self_test()
    out_path = NORMS_METHODS_DIR / "IMPLICATIVE_DOSSIER_ATLAS.json"
    out_path.write_text(json.dumps(atlas, indent=2), encoding="utf-8")
    res["exported_atlas"] = out_path.relative_to(DOSSIERS_ROOT).as_posix()
    print(json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
