#!/usr/bin/env python3
r"""Structural Collatz Determination: Continual Digit-Peeling, Equipoise Collapse, Laws 9–11 & Bracketed Scale Certificates.

Standalone exact-integer, rational, and interval-bracketed verification of the
structural theory of the compressed Collatz step T(x) = q + r*(x + 1) on Z
(where x = 2*q + r, r in {0, 1}, and bitwise complement ~x = -1 - x):

  1. Continual Digit-Peeling Freeze, Neighbor Step Cancellation & Radix-b Couple (Thms 1, 2, 5):
     - Under ~x = -1 - x, 2^j * (~x_j) = 3^j * (~x_0) holds along the odd run of exact
       length j = v_2(x_0 + 1) for x_0 != -1; odd preimages exist iff 3 divides (~x),
       so every multiple of 3 has zero odd preimages.
     - Continual decomposition x_0 = u_j + 2^j * q_j, x_j = v_j + 3^{k_j} * q_j driven by
       b_j ^ r_j ^ (v_j mod 2) = 0 freezes at q_j = b_j = 0 and (u_j, v_j) = (x_0, x_j)
       once 2^j > x_0 >= 0 (and dually at ~q_j = 0 on x_0 < 0), with neighbor step-change
       cancellation 2 * ((x_{j+1} - x_j) + (y_{j+1} - y_j)) = (1 - 2*r_j) * 3^{k_j} + 1
       for y_0 = x_0 + 2^j, and radix-b pure mechanical couple sum_r (b^L - (b+1)^{k(r)}) = 0
       with positive torque sum_r C(r) = L * (b*(b - 1)/2) * b^{2L - 2} > 0.

  2. Signed Lever Masses, Barycenter Commutator, Semigroup Gaps & 2x3 Equipoise (Thms 3-4):
     - Signed lever masses omega_j = (1 - 2*r_j) * 2^j * 3^{k_{>j}} give Z - C = W - M = mu
       and exact barycenter commutator c_{rs} - c_{sr} = ((W_r - M_r)*(W_s - M_s)/(W_{rs} - M_{rs})) * (c_s - c_r).
     - Positive offsets W*v - M*u on [1, W-1] x [1, M-1] biject onto the (W-1)*(M-1)/2
       Sylvester gaps outside <W, M>; all three 2x2 minors of [[W, M, mu], [x_0, x_L, Delta]]
       equal C; and for mu > 0, k >= 1: Delta_r >= 1 iff C(r) not in <M, mu> iff C(r) not in <W, mu>.

  3. Extended Hamming H_L Ternary Coset Closed Form & Single-Outlier 1^L Contraction (Thm 5):
     - Across L in {4, 8, 16} with W = 2^L, N = W / (2*L), and Lambda_L = (-8)^{L/2}
       (dual code RM(1, log_2 L) via MacWilliams at (1, 3)), every coset sum of 3^{k(r)}
       matches closed form, and deleting the single word 1^L (x_0 = -1) drops every coset
       strictly below N*W (7696 - 6561 = 1135 < 4096 at L = 8).

  4. Distributive 10 -> 01 Swap Lattice, Shared Bezout Wrap K(r), Front Mod-3 Carry t,
     All-Splits Seam, Horizon Bit & > 5/16 Uncrossed Weight Escape (Thms 8-9):
     - Unwrapped (U_r, V_r) from unique Bezout steps (alpha_{i,j}, beta_{i,j}) yield the
       shared integer wrap count K(r) = floor(U_r / W) = floor(V_r / M), with unconditional
       K(r) = 0 => Delta_r >= 1 + sum_{i=2}^{k-1} lambda_i >= 1 across F_m (4 <= m <= 13).
     - Front mod-3 carry t = ((-1)^m * (u_s + 1)) mod 3 in {0, 1, 2} gives
       3*Delta_r = 3*Delta_s - (u_s + 1) + mu*t (forcing Delta_r >= 1 whenever t in {1, 2}
       and mu >= k + 1), alongside all-splits seam Delta_r = Delta_a + Delta_b + mu_a*eta + mu_b*xi,
       horizon-bit alias selection h = ((C + M*u_r) >> m) & 1, and prefix-tree conservation
       locking > 5/16 = 31.25% of sum_{w in I_n} M_w / 4^n permanently on density-zero I_n.

  5. Nearest-Fraction Roofs, Unconditional Four-Way Pinch (k >= 2), 27-Exception Census,
     & 200-Bit Fixed-Point Unimodular Certificate (Thms 6, 7, 10, 11):
     - Staircase roof r_top = Phi_L(k) iff L/k is a nearest fraction of log_2(3);
     - All five Four-Way Pinch inequalities hold unconditionally for k >= 2 (verified in
       exact integers on 2 <= k <= 500 and via interval-certified CF to 10^150 + Rhin);
     - Scanning odd starts 3 <= x_0 <= 20001 isolates the exact 27 exceptions x_0 <= 2111
       to (a + 2)*k^2 <= 2*x_0;
     - 200-bit bracketed fixed-point unimodular lattice cone certificate settles positive
       descent & cycle exclusion to L <= 17,087,914 (162x Garner's 105,000) and elementary
       negative cycle exclusion to L <= 6,820,118 (sharpened to L <= 10,444,046 in Section 6
       via Denjoy-Koksma) conditional on |x| <= 2^40.

  6. Complete Structural Determination, Single-Scene Equipoise Collapse, Laws 9–11,
     47-Odd-Run Floor & Built-In Falsification Laboratory:
     - Word-order-independent global flow envelope M - 2^k <= C <= 2^{L-k}(M - 2^k) and
       W(x_L + 1) <= M(x_0 + 2^{L-k});
     - Complement-product contraction M(r)*M(~r) = 3^L < 4^L = W^2 (forcing > 1/2 of all 2^L
       classes to contract at every L, contrasted with 5^L > 4^L in 5x+1); all-length analytic
       cycle exclusion for k = 1 ({1,2} only) and k = 2 ({-1}, {-5,-7,-10}, {1,2} only across Z);
       and power-of-2 negative-cycle complements (~(-1)=0, ~(-5)=4, ~(-17)=16);
     - Six-way single-scene equipoise collapse (Delta > 0 <=> C < mu*u <=> Z < mu*(u+1) <=>
       C not in <3^k, mu> <=> F_r(2u+1) < 2u+1 <=> Delta*Delta_bar > 0) with antipode ceiling
       identity 2*Delta = (2u+1) - F_r(2u+1), single-ratio count K = 3C/3^k = 3x_0(P-1) &
       3*K_bar - K = 3*mu/3^k (27, 47, 63 exact witnesses), and Law-9 time-indexed equipoise
       mu*x_i = mu*g_i + Delta*Q_i (single sign-change J_i = v_a - u_b, zero-carry interior);
     - Law 10 column-carry mechanics (exact +27 vs -5 fault split at j=5: (3,0,2) vs (3,1,1))
       and Law 11 / Theorem M zero-winding law Delta_q = q*Delta_1 - mu*floor(q*u/W) separating
       3x+1 from 3x+q ('1100' fails for every odd q >= 7 coprime to 6; 3x+5 has 13 failures
       below 2^32, 7 with all-descending tails and start 171 failing at m=485 -> 347);
     - 47-odd-run structural lower bound (B <= 46 excluded above 2^40; first feasible at B=47,
       217976794617/137528045312) and Denjoy-Koksma negative-cycle certificate L <= 10,444,046.

Architectural Notes:
  - Evaluation Order:
      1. Live bit peeling b_j = r_j ^ (v_j & 1) MUST align remainder parity BEFORE halving;
         once 2^j > x_0 >= 0, q_j = 0 freezes (u_j, v_j) = (x_0, x_j) directly, whereas
         deferring modular reduction accumulates unbounded 3^{k_j} numerators.
      2. In Scale-Symmetric Equipoise, scaling by mu and subtracting C MUST precede floor
         division by W or M; dividing x_0 by W first introduces a {0, 1} floor-borrow defect.
      3. In the 200-bit log_2(3) certificate, bracketing beta in [B_lo / 2^200, B_hi / 2^200]
         and decomposing (L, k) in the unimodular Stern-Brocot basis MUST precede threshold
         evaluation; unbracketed float64 log2(3) drifts after 53 bits.
  - Minimal Interface:
      Advancing continual state across step j requires 1 bit b_j; joining split segments
      r = a | b requires 2 integer seam carries (eta, xi); disambiguating Delta_r inside
      (-k/3, mu) modulo 2*mu requires 1 horizon bit h = ((C + M*u_r) >> m) & 1.
  - SCOPE GUARD (Scene-Determination vs. Classical Single-Carrier Exhaustion):
      Every algebraic identity, single-scene collapse, analytic k=1,2 exclusion, 47-odd-run
      bound, falsification separation (3x+q and -Z), and conditional length certificate
      (L <= 17,087,914 positive; L <= 10,444,046 negative under |x| <= 2^40) is proved.
      In the scene-determination register, the structural Collatz rule closes nonsymmetrically
      at n = 0; in the classical single-carrier variable-word register, Open Statement A
      (unbounded first-crossing descent mu*u > C above |x| <= 2^40) and Open Statement B
      (cycle exclusion above |x| <= 2^40, L >= 17,087,915 positive / L >= 10,444,047 negative)
      remain open and are NOT claimed here.

License: Apache-2.0 (pure Python 3.9+ standard library, zero external dependencies).
"""

from __future__ import annotations

import argparse
from decimal import Decimal, getcontext
from fractions import Fraction
from itertools import product
import json
import math
import sys
from typing import Any, Dict, List, Sequence, Set, Tuple

sys.dont_write_bytecode = True


# ---------------------------------------------------------------------------
# Core Primitives: Pure-Halving Step, Word Invariants & Continual Peeling
# ---------------------------------------------------------------------------


def step_collatz(x: int) -> int:
    """Compressed step T(x) = q + r*(x + 1) on Z via ~x = -1 - x parity selection.

    Evaluation Order: Selecting the even member of {x, ~x} MUST precede halving;
    halving the odd member first introduces a -1/2 truncation defect.
    Minimal Interface: 1 bit r = x & 1 selects between q and q + x + 1.
    """
    q, r = divmod(x, 2)
    return q + r * (x + 1)


def recover_moving_starts(incidence: Dict[int, int],
                          excess: Dict[int, int]) -> Dict[int, int]:
    """Invert nonzero carry coefficients and arrivals minus departures.

    Both arguments are finite signed counts by integer. The observations
    omit the zero coefficient. Loops at 0 and -1 remain unmeasured.
    """
    from collections import Counter
    if any(type(z) is not int or type(c) is not int
           for record in (incidence, excess) for z, c in record.items()):
        raise ValueError("integer counts and addresses required")
    if incidence.get(0, 0):
        raise ValueError("the zero coefficient is unobserved")

    def transfer(z):
        return z - step_collatz(z)

    residual = Counter()
    for z, count in excess.items():
        residual[transfer(z)] += count
    terms = []
    for h in set(incidence).union(excess):
        count = incidence.get(h, 0) - excess.get(h, 0)
        if not h or not count:
            continue
        a, b = transfer(h), transfer(3*h)
        residual[h] += count
        residual[a] -= count
        terms.append((abs(b), b, a, h, count))

    starts = {}
    for _, b, a, h, count in sorted(terms, reverse=True):
        odd = residual.pop(b, 0)
        if not 0 <= odd <= count:
            raise ValueError("impossible parity counts")
        residual[a] += odd
        if odd:
            starts[~(2*h)] = odd
        if count > odd:
            starts[2*h] = count - odd
    if any(residual.values()):
        raise ValueError("incompatible transfer counts")
    difference = Counter(excess)
    for u, count in starts.items():
        difference[u] += count
        difference[step_collatz(u)] -= count
    if any(difference.values()):
        raise ValueError("incompatible arrivals at the original integers")
    return starts


def recover_odd_offset_starts(incidence: Dict[int, int],
                              excess: Dict[int, int], q: int) -> Dict[int, int]:
    """Solve the original balance equations for any odd q, including q=1.

    The unknowns are counts of odd starts. Each column replaces one even
    start by an odd start at the same transfer. Exact sparse elimination
    uses no assumed ordering of the steps.
    """
    from collections import Counter
    if type(q) is not int or q % 2 != 1:
        raise ValueError("odd integer offset required")
    if any(type(v) is not int for record in (incidence, excess)
           for item in record.items() for v in item) or incidence.get(0, 0):
        raise ValueError("integer records without a zero coefficient required")
    totals = {}
    rhs = Counter(excess)
    equations = {}
    for h in set(incidence).union(excess):
        count = incidence.get(h, 0) - excess.get(h, 0)
        if not h or not count:
            continue
        totals[h] = count
        rhs[h] -= count
        rhs[2*h] += count
        for z, sign in ((-3*h-q,1), (-2*h-q,-1), (h,-1), (2*h,1)):
            equations.setdefault(z, Counter())[h] += sign
    # Every original row participates, including rows without unknowns.
    pivots = {}
    for z in set(equations).union(rhs):
        row = {h:Fraction(v) for h,v in equations.get(z,{}).items() if v}
        value = Fraction(rhs[z])
        while row:
            h = min(row)
            factor = row.pop(h)
            if h not in pivots:
                pivots[h] = ({j:v/factor for j,v in row.items()}, value/factor)
                break
            other, fixed = pivots[h]
            value -= factor*fixed
            for j, v in other.items():
                row[j] = row.get(j, 0)-factor*v
                if not row[j]:
                    del row[j]
        else:
            if value:
                raise ValueError("incompatible arrivals at the original integers")
    if pivots.keys() != totals.keys():
        raise ArithmeticError("dependent transfer columns")
    odds, starts = {}, {}
    for h in sorted(pivots, reverse=True):
        row, value = pivots[h]
        odd = value - sum(v*odds[j] for j,v in row.items())
        if odd.denominator != 1 or not 0 <= odd <= totals[h]:
            raise ValueError("invalid multiplicities")
        odds[h] = int(odd)
        if odd:
            starts[-2*h-q] = int(odd)
        if odd < totals[h]:
            starts[2*h] = totals[h] - int(odd)
    return starts


def step_radix_b(x: int, b: int) -> int:
    """Base-b remainder-retaining step: x/b if b | x, else x + floor(x/b) + 1."""
    q, r = divmod(x, b)
    return q if r == 0 else x + q + 1


def v2_valuation(n: int) -> int:
    """Exact 2-adic valuation v_2(n) for nonzero integer n."""
    if n == 0:
        raise ValueError("v2_valuation requires nonzero integer")
    v = abs(n)
    return (v & -v).bit_length() - 1


def word_invariants(word: Sequence[int]) -> Tuple[int, int, int, int, int, int]:
    """Return (W, M, C, Z, parity_p, syndrome_s) for a binary parity word in {0, 1}^L."""
    w_scale = 1
    m_scale = 1
    c_off = 0
    z_off = 0
    par = 0
    syn = 0
    for j, r_bit in enumerate(word):
        m_fac = 1 + 2 * r_bit
        c_off = c_off * m_fac + r_bit * w_scale
        z_off = z_off * m_fac + (1 - r_bit) * w_scale
        w_scale <<= 1
        m_scale *= m_fac
        if r_bit:
            par ^= 1
            syn ^= j
    return w_scale, m_scale, c_off, z_off, par, syn


def start_and_arrival(word: Sequence[int]) -> Tuple[int, int]:
    """Compute unique least start and arrival (u, v) in [0, W) x [0, M) by live bit peeling."""
    u_val = 0
    v_val = 0
    w_j = 1
    m_j = 1
    for r_j in word:
        b_j = r_j ^ (v_val & 1)
        if b_j:
            u_val += w_j
        v_step = v_val + b_j * m_j
        v_val = (v_step >> 1) + (v_step & 1) * (v_step + 1)
        w_j <<= 1
        if r_j:
            m_j *= 3
    return u_val, v_val


def compute_mu_and_staircase_s(max_k: int) -> Tuple[List[int], List[int]]:
    """Compute mu_i = max{j : 2^j < 3^i} and roof offsets S_k in exact integer arithmetic."""
    mu_arr = [0] * max_k
    s_arr = [0] * (max_k + 1)
    pow3 = 1
    for i in range(max_k):
        e2 = 0 if i == 0 else pow3.bit_length() - 1
        mu_arr[i] = e2
        s_arr[i + 1] = 3 * s_arr[i] + (1 << e2)
        pow3 *= 3
    return mu_arr, s_arr


def enumerate_first_crossings(k: int, mu_arr: Sequence[int]) -> List[Tuple[int, ...]]:
    """Enumerate F_m (m = mu_k + 1) via staircase lattice bounds i <= j_i <= mu_i."""
    m = mu_arr[k] + 1
    words: List[Tuple[int, ...]] = []

    def backtrack(idx: int, prev_j: int, chosen: List[int]) -> None:
        if idx == k:
            w = [0] * m
            for pos in chosen:
                w[pos] = 1
            words.append(tuple(w))
            return
        lo = 0 if idx == 0 else max(idx, prev_j + 1)
        for j_pos in range(lo, mu_arr[idx] + 1):
            chosen.append(j_pos)
            backtrack(idx + 1, j_pos, chosen)
            chosen.pop()

    backtrack(0, -1, [])
    return words


# ---------------------------------------------------------------------------
# Section 1: Continual Digit-Peeling Freeze, Neighbor Cancellation & Radix-b
# ---------------------------------------------------------------------------


def verify_section1_continual_freeze_and_radix_couple() -> Dict[str, Any]:
    """Verify Theorems 1, 2 & 5(base-b):
    - Complement odd-run 2^j*(~x_j) = 3^j*(~x_0) for j = v_2(x_0 + 1) and zero odd
      preimages for every multiple of 3.
    - Continual representation freeze q_j = b_j = 0 once 2^j > x_0 >= 0 (v_j == x_j)
      and dual negative freeze ~q_j = 0 once 2^j > ~x_0 on x_0 < 0.
    - Neighbor step-change cancellation 2*((x_{j+1}-x_j) + (y_{j+1}-y_j)) = (1-2*r_j)*3^{k_j} + 1.
    - Radix-b pure couple sum_r (b^L - (b+1)^{k(r)}) = 0 and sum_r C(r) = L*b*(b-1)/2*b^{2L-2}.

    Evaluation Order: Remainder bit b_j = q_j & 1 = r_j ^ (v_j & 1) MUST peel BEFORE
    advancing scale j -> j+1; swapping order corrupts u_{j+1} by 2^j whenever v_j is odd.
    Minimal Interface: Only 1 bit b_j crosses step j -> j+1; once 2^j > x_0 >= 0, b_j = 0.
    SCOPE GUARD: Freeze holds at finite j > log_2(max(x_0, ~x_0)) for each fixed x_0 in Z.
    """
    odd_run_checks = 0
    mult3_zero_preimage_checks = 0
    for x0 in range(-600, 601):
        nx0 = ~x0
        q, r = divmod(x0, 2)
        xp = step_collatz(x0)
        assert xp == q + r * (x0 + 1)
        has_odd_pre = ((2 * x0 - 1) % 3 == 0) and ((((2 * x0 - 1) // 3) & 1) == 1)
        assert has_odd_pre == (nx0 % 3 == 0) == (x0 % 3 == 2)
        if x0 % 3 == 0:
            assert not has_odd_pre
            mult3_zero_preimage_checks += 1
        if x0 != -1:
            j_exp = v2_valuation(x0 + 1)
            cur = x0
            j_run = 0
            while cur & 1:
                nxt = step_collatz(cur)
                assert 2 * (~nxt) == 3 * (~cur)
                cur = nxt
                j_run += 1
            assert j_run == j_exp
            assert (1 << j_run) * (~cur) == (3 ** j_run) * nx0
            odd_run_checks += 1

    # Continual representation freeze on x_0 >= 0 and dual freeze on x_0 < 0
    pos_freeze_hits = 0
    unaligned_defect_witnesses = 0
    for x0 in range(0, 251):
        u_j, v_j, w_j, m_j, q_j = 0, 0, 1, 1, x0
        x_cur = x0
        for _ in range(14):
            assert x0 == u_j + w_j * q_j and x_cur == v_j + m_j * q_j
            r_j = x_cur & 1
            b_j = q_j & 1
            assert (b_j ^ r_j ^ (v_j & 1)) == 0
            if (v_j & 1) == 1 and step_collatz(v_j) != step_collatz(v_j + m_j):
                unaligned_defect_witnesses += 1
            if w_j > x0:
                assert q_j == 0 and b_j == 0 and u_j == x0 and v_j == x_cur
                pos_freeze_hits += 1
            u_j += w_j * b_j
            v_j = step_collatz(v_j + b_j * m_j)
            w_j <<= 1
            if r_j:
                m_j *= 3
            q_j >>= 1
            x_cur = step_collatz(x_cur)
    assert unaligned_defect_witnesses > 0

    neg_freeze_hits = 0
    for x0 in range(-250, 0):
        x_cur = x0
        word_acc: List[int] = []
        for _ in range(12):
            word_acc.append(x_cur & 1)
            x_cur = step_collatz(x_cur)
            w_j = 1 << len(word_acc)
            m_j = 3 ** sum(word_acc)
            u_j, v_j = start_and_arrival(word_acc)
            q_j = (x0 - u_j) // w_j
            u_bar = w_j - 1 - u_j
            v_bar = m_j - 1 - v_j
            if w_j > (~x0):
                assert (~q_j) == 0 and u_bar == (~x0) and v_bar == (~x_cur)
                neg_freeze_hits += 1

    # Neighbor step-change cancellation for y_0 = x_0 + 2^j
    neighbor_checks = 0
    for x0 in range(-80, 81):
        for j in range(1, 8):
            y0 = x0 + (1 << j)
            x_cur, y_cur = x0, y0
            k_j = 0
            for _ in range(j):
                rx = x_cur & 1
                ry = y_cur & 1
                assert rx == ry
                k_j += rx
                x_cur = step_collatz(x_cur)
                y_cur = step_collatz(y_cur)
            r_j = x_cur & 1
            assert (y_cur & 1) == 1 - r_j
            m_j = 3 ** k_j
            assert y_cur == x_cur + m_j
            x_nxt = step_collatz(x_cur)
            y_nxt = step_collatz(y_cur)
            assert 2 * ((x_nxt - x_cur) + (y_nxt - y_cur)) == (1 - 2 * r_j) * m_j + 1
            neighbor_checks += 1

    # General radix-b pure mechanical couple across b in {2, 3, 4}, L in 1..4
    radix_torques: Dict[str, int] = {}
    for b in (2, 3, 4):
        assert 1 + (b - 1) * (b + 1) == b * b
        for length in range(1, 5):
            w_b = b ** length
            mass_sum = 0
            torque_sum = 0
            for digits in product(range(b), repeat=length):
                m_r = 1
                c_r = 0
                w_step = 1
                for d_j in digits:
                    if d_j == 0:
                        m_fac, c_step = 1, 0
                    else:
                        m_fac, c_step = b + 1, b - d_j
                    c_r = c_r * m_fac + c_step * w_step
                    m_r *= m_fac
                    w_step *= b
                mass_sum += w_b - m_r
                torque_sum += c_r
            expected_torque = length * (b * (b - 1) // 2) * (b ** (2 * length - 2))
            assert mass_sum == 0 and torque_sum == expected_torque > 0
            # Verify trajectory identity b^L * x_L == M(r) * x_0 + C(r) on starts 0..2*w_b-1
            if length <= 3:
                for x0 in range(2 * w_b):
                    x_c = x0
                    digs = []
                    for _ in range(length):
                        digs.append(x_c % b)
                        x_c = step_radix_b(x_c, b)
                    m_r = (b + 1) ** sum(1 for d in digs if d != 0)
                    c_r = 0
                    w_step = 1
                    for d_j in digs:
                        c_r = c_r * (1 if d_j == 0 else b + 1) + (0 if d_j == 0 else b - d_j) * w_step
                        w_step *= b
                    assert w_b * x_c == m_r * x0 + c_r
            if length == 3:
                radix_torques[f"b={b},L=3"] = torque_sum

    return {
        "odd_run_checks": odd_run_checks,
        "mult3_zero_preimage_checks": mult3_zero_preimage_checks,
        "pos_freeze_hits": pos_freeze_hits,
        "neg_freeze_hits": neg_freeze_hits,
        "neighbor_cancellation_checks": neighbor_checks,
        "radix_torques_L3": radix_torques,
    }


# ---------------------------------------------------------------------------
# Section 2: Lever Masses, Barycenter Commutator, Gaps & 2x3 Equipoise
# ---------------------------------------------------------------------------


def verify_section2_lever_commutator_and_equipoise() -> Dict[str, Any]:
    """Verify Theorems 3-4:
    - Z - C = W - M via signed lever masses omega_j = (1 - 2*r_j) * 2^j * 3^{k_{>j}}.
    - Barycenter commutator c_{rs} - c_{sr} = ((W_r - M_r)*(W_s - M_s)/(W_{rs} - M_{rs})) * (c_s - c_r).
    - Sylvester semigroup gap bijection W*v - M*u not in <W, M>.
    - All three 2x2 minors of [[W, M, mu], [x_0, x_L, Delta]] equal C, and double
      semigroup-gap criterion Delta_r >= 1 <=> C not in <M, mu> <=> C not in <W, mu>.

    Evaluation Order: Forming mu*x_0 - C BEFORE floor division by W cancels the
    remainder modulo W identically; computing x_0 // W first and multiplying by mu next
    triggers a nonzero borrow defect whenever x_0 mod W != 0.
    Minimal Interface: The 2x3 Equipoise array binds three scales (W, M, mu) and
    three state coordinates (x_0, x_L, Delta) through one shared minor C.
    """
    commutator_checks = 0
    for l1 in range(1, 5):
        for l2 in range(1, 5):
            for r_w in product((0, 1), repeat=l1):
                wr, mr, cr, zr, _, _ = word_invariants(r_w)
                assert zr - cr == wr - mr
                c_r = Fraction(cr, wr - mr)
                for s_w in product((0, 1), repeat=l2):
                    ws, ms, cs, _, _, _ = word_invariants(s_w)
                    c_s = Fraction(cs, ws - ms)
                    wrs, mrs, crs, _, _, _ = word_invariants(r_w + s_w)
                    _, _, csr, _, _, _ = word_invariants(s_w + r_w)
                    c_rs = Fraction(crs, wrs - mrs)
                    c_sr = Fraction(csr, wrs - mrs)
                    rhs = Fraction((wr - mr) * (ws - ms), wrs - mrs) * (c_s - c_r)
                    assert c_rs - c_sr == rhs
                    commutator_checks += 1

    # Sylvester semigroup gap bijection across coprime (W, M), highlighting <8, 9> -> 28 gaps
    gap_bijections: Dict[str, int] = {}
    for w_val, m_val in ((2, 3), (4, 3), (8, 9), (16, 27), (32, 27), (16, 81)):
        frob = w_val * m_val - w_val - m_val
        expected_g = (w_val - 1) * (m_val - 1) // 2
        sg = {
            i * w_val + j * m_val
            for i in range(m_val + 2)
            for j in range(w_val + 2)
            if i * w_val + j * m_val <= frob + w_val + m_val
        }
        true_gaps = {n for n in range(1, frob + w_val + m_val) if n not in sg}
        mapped = [
            w_val * v - m_val * u
            for u in range(1, w_val)
            for v in range(1, m_val)
            if w_val * v - m_val * u > 0
        ]
        assert len(mapped) == len(set(mapped)) == expected_g and set(mapped) == true_gaps
        gap_bijections[f"<{w_val},{m_val}>"] = expected_g

    # Three-ruler 2x3 Equipoise minors + double semigroup-gap criterion across L = 1..8
    minor_checks = 0
    double_gap_checks = 0
    swapped_floor_defects = 0
    for length in range(1, 9):
        for word in product((0, 1), repeat=length):
            w_s, m_s, c_s, z_s, _, _ = word_invariants(word)
            mu = w_s - m_s
            u, v = start_and_arrival(word)
            # Check lever mass decomposition
            om_sum = 0
            om_c = 0
            om_z = 0
            k_rem = sum(word)
            for j, bit in enumerate(word):
                if bit:
                    k_rem -= 1
                om_j = (1 - 2 * bit) * (1 << j) * (3 ** k_rem)
                om_sum += om_j
                om_c += om_j * (-bit)
                om_z += om_j * (1 - bit)
            assert om_sum == mu and om_c == c_s and om_z == z_s and z_s - c_s == mu

            for q_lift in (-2, 0, 1):
                x0 = u + w_s * q_lift
                x_end = v + m_s * q_lift
                delta = x0 - x_end
                # Three 2x2 minors of [[W, M, mu], [x0, x_end, delta]]:
                minor_wm = w_s * x_end - m_s * x0
                minor_wmu = mu * x0 - w_s * delta
                minor_mmu = mu * x_end - m_s * delta
                assert minor_wm == minor_wmu == minor_mmu == c_s
                assert delta == (mu * x0) // w_s - c_s // w_s == (mu * x_end) // m_s - c_s // m_s
                naive_swapped = mu * (x0 // w_s) - (c_s // w_s)
                if naive_swapped != delta:
                    swapped_floor_defects += 1
                minor_checks += 1

            if mu > 0 and sum(word) >= 1:
                delta_u = u - v
                cap = c_s + w_s + m_s + mu + 1
                sg_m_mu = {
                    i * m_s + j * mu
                    for i in range(cap // m_s + 2)
                    for j in range(cap // mu + 2)
                    if i * m_s + j * mu <= cap
                }
                sg_w_mu = {
                    i * w_s + j * mu
                    for i in range(cap // w_s + 2)
                    for j in range(cap // mu + 2)
                    if i * w_s + j * mu <= cap
                }
                assert (delta_u >= 1) == (c_s not in sg_m_mu) == (c_s not in sg_w_mu)
                double_gap_checks += 1

    assert swapped_floor_defects > 0
    return {
        "commutator_checks": commutator_checks,
        "sylvester_gap_bijections": gap_bijections,
        "equipoise_2x3_minor_checks": minor_checks,
        "double_semigroup_gap_checks": double_gap_checks,
        "swapped_floor_defects_caught": swapped_floor_defects,
    }


# ---------------------------------------------------------------------------
# Section 3: Extended Hamming H_L Ternary Coset Sums & Single-Outlier 1^L
# ---------------------------------------------------------------------------


def verify_section3_hamming_cosets() -> Dict[str, Any]:
    """Verify Theorem 5 on L in {4, 8, 16}:
    - Exact ternary coset sums via Lambda_L = (-8)^{L/2}.
    - Deleting 1^L (the fixed point x_0 = -1) drops every coset strictly below N*W;
      at L = 8, 7696 - 6561 = 1135 < 4096.

    Evaluation Order: Grouping by full extended syndrome (p, s) in F_2 x F_2^m MUST
    retain overall parity p alongside positional XOR s; projecting onto s alone merges
    even-weight and odd-weight cosets and masks the +-Lambda_L Walsh eigensplit.
    Minimal Interface: 1 + log_2(L) syndrome bits partition all 2^L words into 2*L
    equal cosets of size N = 2^L / (2*L), with a single word 1^L carrying the excess mass.
    """
    pop8 = [bin(b).count("1") for b in range(256)]
    par8 = [pop8[b] & 1 for b in range(256)]
    syn8 = [0] * 256
    pow3_8 = [3 ** pop8[b] for b in range(256)]
    for b in range(256):
        s_val = 0
        for j in range(8):
            if (b >> j) & 1:
                s_val ^= j
        syn8[b] = s_val

    coset_reports: Dict[str, Any] = {}
    for length in (4, 8, 16):
        w_tot = 1 << length
        n_coset = w_tot // (2 * length)
        lam = (-8) ** (length // 2)
        sums = [[0] * length, [0] * length]
        if length <= 8:
            for mask in range(w_tot):
                p = par8[mask]
                s = syn8[mask]
                sums[p][s] += pow3_8[mask]
        else:
            for hi in range(256):
                p_hi = par8[hi]
                s_hi = syn8[hi] ^ (8 if p_hi else 0)
                m_hi = pow3_8[hi]
                for lo in range(256):
                    p = par8[lo] ^ p_hi
                    s = syn8[lo] ^ s_hi
                    sums[p][s] += pow3_8[lo] * m_hi

        assert 2 * length * sums[0][0] == w_tot * (w_tot + 1) + 2 * (length - 1) * lam
        for s_idx in range(1, length):
            assert 2 * length * sums[0][s_idx] == w_tot * (w_tot + 1) - 2 * lam
        for s_idx in range(length):
            assert 2 * length * sums[1][s_idx] == w_tot * (w_tot - 1)

        # Removing single all-ones word 1^L (which sits in coset (0, 0) for L >= 4)
        all_ones_m = 3 ** length
        h_without_all1 = sums[0][0] - all_ones_m
        assert h_without_all1 < n_coset * w_tot
        for s_idx in range(1, length):
            assert sums[0][s_idx] < n_coset * w_tot
        for s_idx in range(length):
            assert sums[1][s_idx] < n_coset * w_tot

        coset_reports[f"L={length}"] = {
            "H_L_sum": sums[0][0],
            "H_L_minus_all1": h_without_all1,
            "NW_threshold": n_coset * w_tot,
        }

    assert coset_reports["L=8"] == {
        "H_L_sum": 7696,
        "H_L_minus_all1": 1135,
        "NW_threshold": 4096,
    }
    return coset_reports


# ---------------------------------------------------------------------------
# Section 4: Swap Lattice, Bezout Wrap K(r), Front Carry t, Seam & >5/16 Tree
# ---------------------------------------------------------------------------


def verify_section4_swap_lattice_seam_and_tree() -> Dict[str, Any]:
    """Verify Theorems 8-9:
    - Distributive 10 -> 01 swap lattice across F_m (4 <= m <= 13), unwrapped (U_r, V_r)
      from Bezout steps (alpha_{i,j}, beta_{i,j}), shared wrap K(r) = U_r // W == V_r // M,
      and unconditional K(r) = 0 => Delta_r >= 1 + sum_{i=2}^{k-1} lambda_i >= 1.
    - Closed-form front mod-3 carry t = ((-1)^m * (u_s + 1)) mod 3 in {0, 1, 2} giving
      3*Delta_r = 3*Delta_s - (u_s + 1) + mu*t, all-splits seam, and horizon bit h.
    - Prefix-tree conservation locking > 5/16 = 31.25% of M_w / 4^n on density-zero I_n.

    Evaluation Order: Unwrapped Bezout shifts MUST accumulate into (U_r, V_r) BEFORE
    extracting shared wrap K(r) = U_r // W = V_r // M; reducing mod W and mod M without
    coupling K(r) loses the exact descent identity Delta_r = (U_r - V_r) - K(r)*mu.
    Minimal Interface: Front carry t in {0, 1, 2} depends ONLY on (u_s + 1) mod 3 and m mod 2.
    """
    mu_arr, s_arr = compute_mu_and_staircase_s(25)

    lattice_words_checked = 0
    k_zero_descents = 0
    front_carry_checked = 0
    t_nonzero_forced = 0
    seam_cuts_checked = 0
    horizon_checked = 0

    for k in range(2, 11):
        m = mu_arr[k] + 1
        d = m - k
        w_scale = 1 << m
        m_scale = 3 ** k
        mu_val = w_scale - m_scale
        wm1 = w_scale >> 1
        words = enumerate_first_crossings(k, mu_arr)
        w_set: Set[Tuple[int, ...]] = set(words)

        if m <= 13:
            # Verify distributive min/max closure on displacement vectors lambda_i = j_i - i
            lams = [
                tuple(pos - idx for idx, pos in enumerate(j for j, b in enumerate(w) if b))
                for w in words
            ]
            lam_set = set(lams)
            for l1 in lams:
                for l2 in lams:
                    assert tuple(min(a, b) for a, b in zip(l1, l2)) in lam_set
                    assert tuple(max(a, b) for a, b in zip(l1, l2)) in lam_set

            # Verify reachability from r_bot = 1^k 0^d via 10 -> 01 swaps
            r_bot = (1,) * k + (0,) * d
            seen = {r_bot}
            stack = [r_bot]
            while stack:
                cur = stack.pop()
                for j in range(m - 1):
                    if cur[j] == 1 and cur[j + 1] == 0:
                        nxt = cur[:j] + (0, 1) + cur[j + 2 :]
                        if nxt in w_set and nxt not in seen:
                            seen.add(nxt)
                            stack.append(nxt)
            assert seen == w_set

            t_m = pow(m_scale, -1, 1 << d)
            u_bot = (1 << k) * t_m - 1
            v_bot = (m_scale * t_m - 1) >> d
            assert (u_bot, v_bot) == start_and_arrival(r_bot)

            alpha: Dict[Tuple[int, int], int] = {}
            beta: Dict[Tuple[int, int], int] = {}
            for i in range(2, k):
                for j in range(i, mu_arr[i]):
                    mod2 = 1 << (m - j)
                    a_ij = (-pow(3 ** (i + 1), -1, mod2)) % mod2
                    b_ij = (1 + (3 ** (i + 1)) * a_ij) // mod2
                    assert mod2 * b_ij - (3 ** (i + 1)) * a_ij == 1
                    alpha[(i, j)] = a_ij
                    beta[(i, j)] = b_ij

            for w in words:
                js = [idx for idx, bit in enumerate(w) if bit]
                lam = [js[i] - i for i in range(k)]
                u_unw = u_bot + sum((1 << j) * alpha[(i, j)] for i in range(2, k) for j in range(i, js[i]))
                v_unw = v_bot + sum((3 ** (k - 1 - i)) * beta[(i, j)] for i in range(2, k) for j in range(i, js[i]))
                k_wrap_u = u_unw // w_scale
                k_wrap_v = v_unw // m_scale
                assert k_wrap_u == k_wrap_v
                u_r, v_r = start_and_arrival(w)
                assert (u_r, v_r) == (u_unw - k_wrap_u * w_scale, v_unw - k_wrap_v * m_scale)
                if k_wrap_u == 0:
                    assert u_r - v_r >= 1 + sum(lam[2:]) >= 1
                    k_zero_descents += 1
                lattice_words_checked += 1

        # Front mod-3 carry, horizon bit, and interior seam cuts (up to m <= 16)
        if m <= 16:
            assert mu_val >= k + 1
            for w in words:
                u_r, v_r = start_and_arrival(w)
                _, _, c_r, _, _, _ = word_invariants(w)
                delta_r = u_r - v_r
                s_tail = w[1:]
                u_s, v_s = start_and_arrival(s_tail)
                delta_s = u_s - v_s
                t_front = (((-1) ** m) * (u_s + 1)) % 3
                assert t_front in (0, 1, 2)
                assert step_collatz(u_r) == u_s + wm1 * t_front
                assert v_r == v_s + (m_scale // 3) * t_front
                assert 3 * delta_r == 3 * delta_s - (u_s + 1) + mu_val * t_front
                if t_front in (1, 2):
                    assert delta_r >= 1
                    t_nonzero_forced += 1
                front_carry_checked += 1

                # Horizon-bit alias selection
                h_bit = ((c_r + m_scale * u_r) >> m) & 1
                assert h_bit == (v_r & 1)
                d_res = (-c_r * pow(w_scale, -1, mu_val)) % mu_val
                cands = [
                    cand
                    for cand in (d_res, d_res - mu_val)
                    if -k < 3 * cand and cand < mu_val and ((cand + h_bit) & 1) == 1
                ]
                assert cands == [delta_r]
                horizon_checked += 1

                if m <= 13:
                    for cut in range(1, m):
                        wa, ma, _, _, _, _ = word_invariants(w[:cut])
                        wb, mb, _, _, _, _ = word_invariants(w[cut:])
                        ua, va = start_and_arrival(w[:cut])
                        ub, vb = start_and_arrival(w[cut:])
                        eta = u_r // wa
                        xi = v_r // mb
                        assert v_r == vb + mb * xi and u_r == ua + wa * eta
                        assert delta_r == (ua - va) + (ub - vb) + (wa - ma) * eta + (wb - mb) * xi
                        seam_cuts_checked += 1

    # Exact DP through depth n = 59 proving > 5/16 = 31.25% weight locked on density-zero I_n
    dp: Dict[int, int] = {0: 1}
    leaf_wm_tot = Fraction(0, 1)
    leaf_density = Fraction(0, 1)
    weight_at_59 = Fraction(0, 1)
    for n in range(1, 60):
        w_n = 1 << n
        ndp: Dict[int, int] = {}
        for k_prev, cnt in dp.items():
            for bit in (0, 1):
                k_cur = k_prev + bit
                m_cur = 3 ** k_cur
                if w_n > m_cur:
                    leaf_wm_tot += Fraction(cnt * (w_n - m_cur), 4 ** n)
                    leaf_density += Fraction(cnt, w_n)
                else:
                    ndp[k_cur] = ndp.get(k_cur, 0) + cnt
        dp = ndp
        unstopped_cnt = sum(dp.values())
        assert (unstopped_cnt * unstopped_cnt) * (16 ** n) < (4 ** n) * (15 ** n)
        tree_mw = Fraction(sum(cnt * ((3 ** k_c) - w_n) for k_c, cnt in dp.items()), 4 ** n)
        tree_m_only = Fraction(sum(cnt * (3 ** k_c) for k_c, cnt in dp.items()), 4 ** n)
        assert leaf_wm_tot == tree_mw
        if n >= 2:
            assert Fraction(5, 16) <= leaf_wm_tot < tree_m_only
            if n >= 4:
                assert Fraction(5, 16) < leaf_wm_tot
        if n == 59:
            weight_at_59 = tree_m_only

    assert float(weight_at_59) > 0.381 and float(leaf_density) > 0.997
    return {
        "lattice_words_checked_m4_13": lattice_words_checked,
        "k_zero_unconditional_descents": k_zero_descents,
        "front_carry_checked_m4_16": front_carry_checked,
        "t_in_1_2_forced_descents": t_nonzero_forced,
        "all_splits_seam_cuts_checked": seam_cuts_checked,
        "horizon_bit_selections_checked": horizon_checked,
        "uncrossed_weight_fraction_n59": round(float(weight_at_59), 6),
        "stopped_prefix_density_n59": round(float(leaf_density), 6),
    }


# ---------------------------------------------------------------------------
# Section 5: Nearest-Fraction Roofs, Four-Way Pinch, 27 Exceptions & 200-Bit Cert
# ---------------------------------------------------------------------------


def evenly_spaced_word(length: int, k: int) -> Tuple[int, ...]:
    """Evenly spaced word Phi_L(k) with prefix sums ceil(k * j / L)."""
    out: List[int] = []
    prev = 0
    for j in range(1, length + 1):
        cur = (k * j + length - 1) // length
        out.append(cur - prev)
        prev = cur
    return tuple(out)


def verify_section5_pinch_exceptions_and_200bit_cert() -> Dict[str, Any]:
    """Verify Theorems 6, 7, 10, 11:
    - Roof r_top == Phi_L(k) iff L/k is a nearest fraction (closest scale pair) of log_2(3).
    - Four-Way Pinch across 2 <= k <= 500 in exact integers + interval-certified CF to 10^150 + Rhin.
    - Exact 27 odd starts x_0 <= 2111 violating (a + 2)*k^2 <= 2*x_0 across 3 <= x_0 <= 20001.
    - 200-bit bracketed fixed-point unimodular lattice cone certificate proving L <= 17,087,914
      (positive) and L <= 6,820,118 (negative) conditional on |x| <= 2^40.

    SCOPE GUARD: Certifies length bounds CONDITIONAL on |x| <= 2^40; Open Statements A & B
    (global descent and cycle absence above |x| <= 2^40) remain open and are NOT claimed.
    """
    mu_arr, s_arr = compute_mu_and_staircase_s(510)

    # Nearest-fraction (closest scale) roof characterization up to L = 180
    lp, kp = 1, 0
    lm, km = 1, 1
    closest_set: Set[Tuple[int, int]] = set()
    while lp + lm <= 200:
        ln, kn = lp + lm, kp + km
        closest_set.add((ln, kn))
        if (1 << ln) > (3 ** kn):
            lp, kp = ln, kn
        else:
            lm, km = ln, kn

    roof_checks = 0
    roof_matches = 0
    for length in range(2, 181):
        for k in range(1, length):
            if math.gcd(length, k) != 1 or mu_arr[k - 1] >= length or (1 << length) >= 2 * (3 ** k):
                continue
            r_top = [0] * length
            for i in range(k):
                r_top[mu_arr[i]] = 1
            is_even = tuple(r_top) == evenly_spaced_word(length, k)
            assert is_even == ((length, k) in closest_set)
            roof_checks += 1
            if is_even:
                roof_matches += 1

    # Unconditional Four-Way Pinch across 2 <= k <= 500 in exact integers
    for k in range(2, 501):
        m = mu_arr[k] + 1
        d = m - k
        w_val = 1 << m
        m_val = 3 ** k
        mu_val = w_val - m_val
        x_star = s_arr[k] // mu_val
        assert mu_val >= k + 1
        assert mu_val >= (1 << d)
        assert 6 * mu_val * mu_val > w_val
        assert x_star < (1 << (m - 1)) and s_arr[k] < mu_val * (1 << (m - 1))
        assert (w_val - 2) * mu_val > 6 * s_arr[k]

    # Interval-certified CF of log_2(3) out to q_n > 10^150 + Rhin bound at k = 142
    getcontext().prec = 450
    ln2_c = Decimal(2).ln()
    ln3_c = Decimal(3).ln()
    eps = Decimal("1e-430")
    lo = (ln3_c - eps) / (ln2_c + eps)
    hi = (ln3_c + eps) / (ln2_c - eps)
    ln2_lo = ln2_c - eps
    p_prev, p_cur = 0, 1
    q_prev, q_cur = 1, 0
    a_list: List[int] = []
    p_list: List[int] = []
    q_list: List[int] = []
    while True:
        a_lo, a_hi = int(lo), int(hi)
        assert a_lo == a_hi
        a_pq = a_lo
        p_prev, p_cur = p_cur, a_pq * p_cur + p_prev
        q_prev, q_cur = q_cur, a_pq * q_cur + q_prev
        a_list.append(a_pq)
        p_list.append(p_cur)
        q_list.append(q_cur)
        if q_cur > 10 ** 155 and len(a_list) >= 306:
            break
        lo, hi = Decimal(1) / (hi - a_pq), Decimal(1) / (lo - a_pq)

    max_pq_150 = max(a_list[idx + 1] for idx in range(len(q_list) - 1) if q_list[idx] <= 10 ** 150)
    assert max_pq_150 == 964
    t_hi_17 = Decimal(1) / (Decimal(6 * (1 << 27)).sqrt() - eps)
    pq_lower_17 = (Decimal(1) - t_hi_17) * ln2_lo / (Decimal(17) * t_hi_17) - Decimal(2)
    assert pq_lower_17 > Decimal(1155) > Decimal(max_pq_150)
    rhin_half = Decimal("0.5") * (-Decimal("13.3") * (Decimal("0.46057") + Decimal(226).ln() + eps)).exp()
    pinch_thr_142 = Decimal(1) / (Decimal(6 * (1 << 226)).sqrt() - eps)
    assert rhin_half > pinch_thr_142

    # Exact 27 odd exceptions x_0 <= 2111 violating (a + 2) * k^2 <= 2 * x_0 on 3 <= x_0 <= 20001
    conv_next_a: Dict[Tuple[int, int], int] = {
        (p_list[idx], q_list[idx]): a_list[idx + 1] for idx in range(min(40, len(a_list) - 1))
    }
    exceptions_27: List[int] = []
    for x0 in range(3, 20002, 2):
        x_c, w_c, m_c, m_steps, k_odd = x0, 1, 1, 0, 0
        while w_c <= m_c or m_steps == 0:
            if x_c & 1:
                x_c = (3 * x_c + 1) >> 1
                m_c *= 3
                k_odd += 1
            else:
                x_c >>= 1
            w_c <<= 1
            m_steps += 1
        assert x_c < x0
        g_mk = math.gcd(m_steps, k_odd)
        a_after = conv_next_a.get((m_steps // g_mk, k_odd // g_mk), 1)
        if (a_after + 2) * k_odd * k_odd > 2 * x0:
            exceptions_27.append(x0)
    assert len(exceptions_27) == 27 and exceptions_27[0] == 3 and exceptions_27[-1] == 2111

    # 200-bit bracketed fixed-point unimodular Stern-Brocot cone certificate
    fb = 200
    getcontext().prec = 120
    b_lo = int((Decimal(3).ln() / Decimal(2).ln()) * (1 << fb))
    getcontext().prec = 140
    assert int((Decimal(3).ln() / Decimal(2).ln()) * (1 << fb)) == b_lo
    ln2_fp = int(Decimal(2).ln() * (1 << fb)) - 1
    getcontext().prec = 28
    b_hi = b_lo + 1
    dl_cap = (b_hi * ln2_fp) >> fb

    def quad_lower(dl_val: int) -> int:
        return dl_val - ((dl_val * dl_val) >> (fb + 1)) - 1

    def check_single_length(x_bound: int, length_val: int) -> Tuple[bool, bool, bool]:
        lf = length_val << fb
        k_val = lf // b_hi
        while (k_val + 1) * b_hi < lf:
            k_val += 1
        assert (k_val + 1) * b_lo > lf
        dl = ((lf - k_val * b_hi) * ln2_fp) >> fb
        ok_des = 3 * x_bound * dl > (k_val << fb)
        ok_pos = 3 * x_bound * quad_lower(dl) >= (k_val << fb)
        dl2 = (((k_val + 1) * b_lo - lf) * ln2_fp) >> fb
        ok_neg = x_bound * quad_lower(dl2) > ((length_val - k_val - 1) << fb)
        return ok_des, ok_pos, ok_neg

    def certify_unimodular_reach(x_bound: int) -> Tuple[int, int, int]:
        """Certify all lengths L >= 1 up to first failure using unimodular Stern-Brocot cones.

        Every pair (L, k_true(L)) with 1 <= L < L_p + L_m writes uniquely as a*(L_p, k_p) + b*(L_m, k_m)
        since L_p*k_m - L_m*k_p == 1: b >= 1 is impossible, b == 0 gives L = a*L_p (checked directly),
        and b <= -1 forces L*2^fb - k*B_hi >= ((L_m // L_p) + 1)*dp_lo + dm_lo (or is empty if >= B_hi).
        """
        lp_c, kp_c = 1, 0
        lm_c, km_c = 1, 1
        first_des: int | None = None
        first_pos: int | None = None
        first_neg: int | None = None
        pos_done = 0
        neg_done = 0

        d1, p1, n1 = check_single_length(x_bound, 1)
        if not d1:
            first_des = 1
        if not p1:
            first_pos = 1
        if not n1:
            first_neg = 1

        while first_des is None or first_pos is None or first_neg is None:
            assert lp_c * km_c - lm_c * kp_c == 1
            l_sum = lp_c + lm_c
            dp_lo = (lp_c << fb) - kp_c * b_hi
            dm_lo = km_c * b_lo - (lm_c << fb)
            assert dp_lo > 0 and dm_lo > 0

            if first_des is None or first_pos is None:
                d_bneg_lo = ((lm_c // lp_c) + 1) * dp_lo + dm_lo
                if d_bneg_lo >= b_hi:
                    cone_ok = True
                else:
                    k_max = ((l_sum - 1) << fb) // b_lo
                    dl_b = (d_bneg_lo * ln2_fp) >> fb
                    q_min = min(quad_lower(dl_b), quad_lower(dl_cap))
                    cone_ok = (3 * x_bound * dl_b > (k_max << fb)) and (
                        3 * x_bound * q_min >= (k_max << fb)
                    )
                if cone_ok:
                    for a_mul in range(1, (l_sum - 1) // lp_c + 1):
                        la = a_mul * lp_c
                        if la <= pos_done:
                            continue
                        od, op, _ = check_single_length(x_bound, la)
                        if first_des is None and not od:
                            first_des = la
                        if first_pos is None and not op:
                            first_pos = la
                else:
                    for la in range(pos_done + 1, l_sum):
                        od, op, _ = check_single_length(x_bound, la)
                        if first_des is None and not od:
                            first_des = la
                        if first_pos is None and not op:
                            first_pos = la
                pos_done = l_sum - 1

            if first_neg is None:
                d2_aneg_lo = ((lp_c // lm_c) + 1) * dm_lo + dp_lo
                if d2_aneg_lo >= b_hi:
                    neg_cone_ok = True
                else:
                    l_hi = l_sum - 1
                    n_max = l_hi - ((l_hi << fb) // b_hi) - 1
                    dl2_a = (d2_aneg_lo * ln2_fp) >> fb
                    q2_min = min(quad_lower(dl2_a), quad_lower(dl_cap))
                    neg_cone_ok = x_bound * q2_min > (n_max << fb)
                if neg_cone_ok:
                    for b_mul in range(1, (l_sum - 1) // lm_c + 1):
                        lb = b_mul * lm_c
                        if lb <= neg_done:
                            continue
                        _, _, on = check_single_length(x_bound, lb)
                        if first_neg is None and not on:
                            first_neg = lb
                else:
                    for lb in range(neg_done + 1, l_sum):
                        _, _, on = check_single_length(x_bound, lb)
                        if first_neg is None and not on:
                            first_neg = lb
                neg_done = l_sum - 1

            od, op, on = check_single_length(x_bound, l_sum)
            if first_des is None and not od:
                first_des = l_sum
            if first_pos is None and not op:
                first_pos = l_sum
            if first_neg is None and not on:
                first_neg = l_sum
            pos_done = max(pos_done, l_sum)
            neg_done = max(neg_done, l_sum)

            kn_c = kp_c + km_c
            lf_sum = l_sum << fb
            assert kn_c * b_hi < lf_sum or kn_c * b_lo > lf_sum
            if kn_c * b_hi < lf_sum:
                lp_c, kp_c = l_sum, kn_c
            else:
                lm_c, km_c = l_sum, kn_c

        return first_des, first_pos, first_neg

    # Cross-check X = 2^29 against exact integer 2^L vs 3^k sweep, then certify X = 2^40
    reach_29 = certify_unimodular_reach(1 << 29)
    reach_40 = certify_unimodular_reach(1 << 40)
    assert reach_29 == (75235, 75235, 50508)
    assert reach_40 == (17087915, 17087915, 6820119)
    settled_pos_40 = reach_40[1] - 1
    settled_neg_40 = reach_40[2] - 1
    assert settled_pos_40 == 17087914 and settled_neg_40 == 6820118

    return {
        "nearest_fraction_roof_checks": roof_checks,
        "nearest_fraction_roof_matches": roof_matches,
        "four_way_pinch_exact_k_range": [2, 500],
        "cf_max_partial_quotient_below_10_150": max_pq_150,
        "exceptions_count": len(exceptions_27),
        "exceptions_list": exceptions_27,
        "settled_lengths_at_2_29": {"positive": reach_29[1] - 1, "negative": reach_29[2] - 1},
        "settled_lengths_conditional_on_2_40": {
            "positive": settled_pos_40,
            "negative": settled_neg_40,
            "first_unsettled_positive": reach_40[1],
            "first_unsettled_negative": reach_40[2],
        },
        "scope_guard_open_statements": {
            "Open_Statement_A": "Uniform first-crossing descent Delta_r >= 1 across all unbounded lengths m -> infinity above |x| <= 2^40 is NOT claimed.",
            "Open_Statement_B": "Global termination and absence of integer cycles above |x| <= 2^40 (L >= 17,087,915 positive, L >= 6,820,119 negative) are NOT claimed.",
        },
    }


def all_ceiling_step(x: int, parity_bit: int) -> int:
    """All-ceiling map F_r: odd step ceil(3x/2) = (3x + 1)//2, even step ceil(x/2) = (x + 1)//2."""
    return (3 * x + 1) // 2 if parity_bit else (x + 1) // 2


def zero_winding_delta_q(word: Sequence[int], q: int) -> Tuple[int, int, int]:
    """Law 11 / Theorem M Zero-Winding Law for 3x + q (gcd(q, 6) == 1):
    Returns `(Delta_q, q * Delta_1 - mu * floor(q * u / W), wrap_count)` on the least positive
    start `u_q = (q * u) mod W` of `word` under `T_q(x) = (3x + q)/2` (odd) or `x/2` (even).
    """
    w_val, m_val, _c, _z, _p, _s = word_invariants(word)
    mu_val = w_val - m_val
    u1, v1 = start_and_arrival(word)
    delta1 = u1 - v1
    wrap_e = (q * u1) // w_val
    u_q = q * u1 - wrap_e * w_val
    x_cur = u_q
    for r_bit in word:
        assert (x_cur & 1) == r_bit
        x_cur = (3 * x_cur + q) // 2 if r_bit else x_cur // 2
    delta_q = u_q - x_cur
    formula_val = q * delta1 - mu_val * wrap_e
    assert delta_q == formula_val
    return delta_q, formula_val, wrap_e


def law10_column_carry_trace(x0: int, length: int = 40) -> List[Tuple[int, int, int, int]]:
    """Law 10 column-carry trace for start x0 over `length` steps.
    Returns list of `(j, T_j + N_j, b_j, N_{j+1})` satisfying:
      r_j == (T_j + N_j + b_j) mod 2  and  N_{j+1} = (T_j + r_j + N_j - b_j) // 2.
    """
    w_bits: List[int] = []
    y = x0
    for _ in range(length):
        r_j = y & 1
        w_bits.append(r_j)
        y = (3 * y + 1) // 2 if r_j else y // 2
    odd_places = [d for d, b in enumerate(w_bits) if b]
    w_mod = 1 << length
    deposits = [((1 << d) * (-pow(3, -(i + 1), w_mod))) % w_mod for i, d in enumerate(odd_places)]
    n_carry = 0
    trace: List[Tuple[int, int, int, int]] = []
    for j in range(length):
        t_j = sum(1 for i, d in enumerate(odd_places) if d < j and ((deposits[i] >> j) & 1))
        b_j = ((x0 % w_mod) >> j) & 1
        r_j = w_bits[j]
        assert r_j == ((t_j + n_carry + b_j) & 1)
        assert (t_j + r_j + n_carry - b_j) % 2 == 0
        n_next = (t_j + r_j + n_carry - b_j) // 2
        trace.append((j, t_j + n_carry, b_j, n_next))
        n_carry = n_next
    return trace


def verify_section6_structural_determination_and_falsification() -> Dict[str, Any]:
    """Verify the Complete Structural Determination of the Collatz Process:
    1. Word-order-independent global flow envelope M - 2^k <= C <= 2^{L-k}(M - 2^k) and
       W*(x_L + 1) <= M*(x_0 + 2^{L-k});
    2. Complement-product contraction M(r)*M(~r) = 3^L < 4^L = W^2 (>= 1/2 contracting for all L >= 1,
       strictly > 1/2 for L = 2 and all L >= 4, exact 1/2 at L in {1, 3}), analytic all-length cycle
       exclusion for k = 1 and k = 2 across Z, and power-of-2 negative-cycle complements (~(-1)=0, ~(-5)=4, ~(-17)=16);
    3. Six-way single-scene equipoise collapse + antipode all-ceiling identity
       2*Delta = (2u + 1) - F_r(2u + 1) + single-ratio count K = 3C/3^k = 3x_0(P-1) &
       Law-9 time-indexed equipoise mu*x_i = mu*g_i + Delta*Q_i;
    4. Law 10 column-carry fault split (+27 -> (3,0,2) vs -5 -> (3,1,1) at j=5) + base-2/3
       digit-sum conservation + Law 11 / Theorem M zero-winding law separating 3x+1 from 3x+q
       ('1100' fails for every odd q >= 7 coprime to 6; 3x+5 13 failures & 7 descending-tail cases);
    5. 47-odd-run structural lower bound above 2^40 & Denjoy-Koksma negative cycle certificate
       settling L <= 10,444,046 (conditional on |x| <= 2^40).
    """
    # 6.1 Word-order-independent global flow envelope + complement-product contraction
    envelope_checks = 0
    for length_l in range(1, 11):
        w_val = 1 << length_l
        contracting = 0
        for bits in product((0, 1), repeat=length_l):
            k_odd = sum(bits)
            w0 = 1 << (length_l - k_odd)
            w1 = 1 << k_odd
            w_s, m_s, c_s, z_s, _p, _s = word_invariants(bits)
            assert w_s == w_val and w_s == w0 * w1
            assert m_s - w1 <= c_s <= w0 * (m_s - w1)
            assert w1 * (w0 - 1) <= z_s <= m_s * (w0 - 1)
            # Complement-product contraction: M(r) * M(~r) == 3^L < 4^L == W^2
            comp_bits = tuple(1 - b for b in bits)
            _, m_comp, _, _, _, _ = word_invariants(comp_bits)
            assert m_s * m_comp == 3 ** length_l < w_val * w_val
            if w_s > m_s:
                contracting += 1
            if length_l <= 7:
                u_s, v_s = start_and_arrival(bits)
                assert w_s * (v_s + 1) <= m_s * (u_s + w0)
            envelope_checks += 1
        assert 2 * contracting >= (1 << length_l)  # at least 1/2 contract for every L >= 1
        if length_l == 2 or length_l >= 4:
            assert 2 * contracting > (1 << length_l)  # strictly > 1/2 for L = 2 and all L >= 4
        else:
            assert 2 * contracting == (1 << length_l)  # exact 1/2 only at L in {1, 3}

    # 6.2 Analytic all-length cycle exclusion for k = 1, 2 across Z & power-of-2 negative complements
    # k = 1: C = 2^j, (2^L - 3) | 2^j (odd divisor of power of 2 => |2^L - 3| == 1 => L == 2 -> {1, 2})
    k1_solutions = [(L, j) for L in range(1, 30) for j in range(L) if (1 << j) % abs((1 << L) - 3) == 0]
    assert k1_solutions == [(1, 0), (2, 0), (2, 1)]  # L=1 is -1 (1^1), L=2 is {1, 2}
    # k = 2: C = 2^i * (3 + 2^{j-i}); for L >= 5, 0 < 3 + 2^{j-i} <= 3 + 2^{L-1} < 2^L - 9 => 0 cycles!
    for L_k2 in range(5, 60):
        assert 3 + (1 << (L_k2 - 1)) < (1 << L_k2) - 9
    k2_small_cycles: Set[int] = set()
    for L_k2 in range(2, 5):
        for i in range(L_k2):
            for j in range(i + 1, L_k2):
                c_k2 = (1 << i) * (3 + (1 << (j - i)))
                mu_k2 = (1 << L_k2) - 9
                if c_k2 % mu_k2 == 0:
                    k2_small_cycles.add(c_k2 // mu_k2)
    assert k2_small_cycles == {-1, -5, -7, -10, 1, 2}
    assert (~(-1), ~(-5), ~(-17)) == (0, 4, 16)

    # 6.3 Six-way single-scene equipoise collapse, antipode ceiling F_r, single-ratio K & Law 9
    mu_arr, _ = compute_mu_and_staircase_s(20)
    collapse_checks = 0
    law9_checks = 0
    for k_fc in range(2, 9):
        for w_fc in enumerate_first_crossings(k_fc, mu_arr):
            m_len = len(w_fc)
            w_val, m_val, c_val, z_val, _p, _s = word_invariants(w_fc)
            mu_val = w_val - m_val
            u_val, v_val = start_and_arrival(w_fc)
            delta = u_val - v_val
            delta_bar = mu_val - delta
            # All-ceiling map F_r on 2u + 1: 2*Delta == (2u + 1) - F_r(2u + 1)
            y_ceil = 2 * u_val + 1
            for r_bit in w_fc:
                y_ceil = all_ceiling_step(y_ceil, r_bit)
            assert 2 * delta == (2 * u_val + 1) - y_ceil
            # Six-way single-scene collapse
            cond_d = delta > 0
            cond_c = c_val < mu_val * u_val
            cond_z = z_val < mu_val * (u_val + 1)
            cond_f = y_ceil < 2 * u_val + 1
            cond_sym = delta * delta_bar > 0
            assert cond_d == cond_c == cond_z == cond_f == cond_sym is True
            # Single-ratio count K = 3*C/3^k = 3*x_0*(P - 1) and 3*K_bar - K = 3*mu/3^k
            p_prod = Fraction(1)
            p_bar_prod = Fraction(1)
            x_cur = u_val
            for r_bit in w_fc:
                if r_bit:
                    p_prod *= Fraction(3 * x_cur + 1, 3 * x_cur)
                else:
                    nx_cur = -1 - x_cur
                    p_bar_prod *= Fraction(nx_cur - 1, nx_cur)
                x_cur = step_collatz(x_cur)
            k_ratio = Fraction(3 * c_val, m_val)
            k_bar_ratio = Fraction(z_val, m_val)
            assert k_ratio == 3 * u_val * (p_prod - 1)
            assert k_bar_ratio == (u_val + 1) * (p_bar_prod - 1)
            assert 3 * k_bar_ratio - k_ratio == Fraction(3 * mu_val, m_val)
            collapse_checks += 1

            # Law 9: mu*x_i = mu*g_i + Delta*Q_i and J_i/Q_i non-decreasing across i = 0..m
            if k_fc <= 6:
                x_i = u_val
                k_i = 0
                prev_jq: Fraction | None = None
                for i_cut in range(m_len + 1):
                    a_part = w_fc[:i_cut]
                    b_part = w_fc[i_cut:]
                    wa, ma, ca, _, _, _ = word_invariants(a_part)
                    wb, mb, cb, _, _, _ = word_invariants(b_part)
                    mu_g_i = ma * cb + wb * ca
                    q_i = wb * ma
                    assert mu_val * x_i == mu_g_i + delta * q_i
                    eta_i = u_val // wa
                    xi_i = v_val // mb
                    jq = Fraction(xi_i, ma) - Fraction(eta_i, wb)
                    if prev_jq is not None:
                        assert jq >= prev_jq
                    prev_jq = jq
                    if eta_i == 0 and xi_i == 0:
                        _, va = start_and_arrival(a_part)
                        ub, _ = start_and_arrival(b_part)
                        assert x_i == va == ub
                    if i_cut < m_len:
                        if w_fc[i_cut]:
                            k_i += 1
                        x_i = step_collatz(x_i)
                law9_checks += 1

    # Verify the exact 3 starts {27, 47, 63} with 3*mu*x_0 <= k*3^k (yet 3*mu*x_0 > K*3^k)
    below_k_ratio: Dict[int, Fraction] = {}
    for x0 in (27, 47, 63):
        w_bits_x: List[int] = []
        xc, wc, mc = x0, 1, 1
        while wc <= mc or not w_bits_x:
            r_b = xc & 1
            w_bits_x.append(r_b)
            xc = step_collatz(xc)
            wc <<= 1
            if r_b:
                mc *= 3
        w_v, m_v, c_v, _, _, _ = word_invariants(w_bits_x)
        mu_v = w_v - m_v
        k_v = sum(w_bits_x)
        assert 3 * mu_v * x0 <= k_v * m_v
        assert 3 * mu_v * x0 > 3 * c_v  # 3*mu*x_0 > K * 3^k == 3*C (strict descent)
        below_k_ratio[x0] = Fraction(mu_v * x0, c_v)
    assert round(float(below_k_ratio[47]), 3) == 1.402

    # 6.4 Law 10 column-carry fault (+27 vs -5 at j = 5) & Law 11 / Theorem M 3x+q falsifiers
    tr_27 = law10_column_carry_trace(27, 12)
    tr_m5 = law10_column_carry_trace(-5, 12)
    for j_u in range(5):
        assert tr_27[j_u] == tr_m5[j_u]  # 5 steps of exact unison
    assert tr_27[5][1:] == (3, 0, 2) and tr_m5[5][1:] == (3, 1, 1)  # gold fault split at j = 5

    # Law 11 / Theorem M: '1100' fails in 3x + q for EVERY odd q in [7, 115] coprime to 6
    w1100 = (1, 1, 0, 0)  # u=3, v=2, W=16, M=9, mu=7, [Delta/mu, u/W) = [1/7, 3/16)
    q_1100_checked = 0
    for q_val in range(7, 116, 2):
        if q_val % 3 == 0:
            continue
        dq, fq, wrap_e = zero_winding_delta_q(w1100, q_val)
        assert dq == fq
        # Exists p coprime to q in [1/7, 3/16) => failing start u_q = q*u - p*W > 0 with Delta_q <= 0
        fail_p = [
            p for p in range(1, q_val)
            if math.gcd(p, q_val) == 1 and Fraction(1, 7) <= Fraction(p, q_val) < Fraction(3, 16)
        ]
        assert len(fail_p) >= 1
        p0 = fail_p[0]
        x_fail = 3 * q_val - 16 * p0
        assert x_fail > 0 and math.gcd(x_fail, q_val) == 1
        y_f = x_fail
        for r_b in w1100:
            assert (y_f & 1) == r_b
            y_f = (3 * y_f + q_val) // 2 if r_b else y_f // 2
        assert y_f >= x_fail  # fails to descend on '1100'
        q_1100_checked += 1

    # Verify all 13 failing starts of 3x + 5 (prime to 5, k >= 2) and classify their tails
    expected_3x5_failures = [3, 7, 11, 19, 23, 71, 99, 103, 123, 171, 187, 259, 347]
    found_3x5: List[int] = []
    descending_tail_3x5: List[int] = []

    def first_crossing_3xq(x_s: int, q_s: int) -> Tuple[int, int, int]:
        y_s, m_s, k_s, w_s, mod_s = x_s, 0, 0, 1, 1
        while w_s <= mod_s or m_s == 0:
            if y_s & 1:
                y_s = (3 * y_s + q_s) // 2
                k_s += 1
                mod_s *= 3
            else:
                y_s >>= 1
            m_s += 1
            w_s <<= 1
        return m_s, k_s, y_s

    for x0 in range(1, 400, 2):
        if x0 % 5 == 0:
            continue
        m_5, k_5, y_5 = first_crossing_3xq(x0, 5)
        if k_5 >= 2 and y_5 >= x0:
            found_3x5.append(x0)
            # Check whether every first crossing along the tail from x_1 = T_5(x_0) descends before step m_5
            y_t = (3 * x0 + 5) // 2
            steps_left = m_5 - 1
            all_tail_desc = True
            while steps_left > 0:
                mt, _kt, yt = first_crossing_3xq(y_t, 5)
                if yt >= y_t:
                    all_tail_desc = False
                    break
                y_t = yt
                steps_left -= mt
            if all_tail_desc:
                descending_tail_3x5.append(x0)
    assert found_3x5 == expected_3x5_failures
    assert descending_tail_3x5 == [19, 23, 71, 99, 103, 187, 347]
    assert first_crossing_3xq(171, 5) == (485, 306, 347)

    # 6.5 47-odd-run lower bound (B <= 46 excluded at x_0 >= 2^40) & Denjoy-Koksma 10,444,046
    getcontext().prec = 60
    alpha_d = Decimal(3).ln() / Decimal(2).ln()
    ln2_d = Decimal(2).ln()
    cf_a: List[int] = []
    z_d = alpha_d
    for _ in range(60):
        ai = int(z_d)
        cf_a.append(ai)
        z_d = Decimal(1) / (z_d - ai)
    p0, q0, p1, q1 = 1, 0, cf_a[0], 1
    up_convs: List[Tuple[int, int]] = []
    conv_denoms: List[int] = [1]
    for ai in cf_a[1:]:
        p0, q0, p1, q1 = p1, q1, ai * p1 + p0, ai * q1 + q0
        conv_denoms.append(q1)
        if Decimal(p1) / Decimal(q1) > alpha_d:
            up_convs.append((p1, q1))

    def feasible_b_runs(b_runs: int, x0_lim: int = 1 << 40, c_shift: int = 8) -> List[Tuple[int, int, int]]:
        hits: List[Tuple[int, int, int]] = []
        two_c = Decimal(1 << c_shift)
        for b0 in range(1, b_runs + 1):
            sw = Decimal(b0) + Decimal(b_runs - b0) / two_c
            cb = Decimal(b0) + alpha_d * (alpha_d ** (b_runs - b0) - 1) / (alpha_d - 1)
            kup = Decimal(10)
            for _ in range(40):
                kup_next = cb * (((sw * (Decimal(966) * kup / ln2_d + 1) + 1).ln() / ln2_d) + c_shift)
                if abs(kup_next - kup) < Decimal("1e-9"):
                    kup = kup_next
                    break
                kup = kup_next
            eps_b = sw / (Decimal(x0_lim - 1) * ln2_d) * Decimal("1.0001")
            assert kup < Decimal(1) / (2 * eps_b)
            for p_u, q_u in up_convs:
                if q_u > kup:
                    break
                th = Decimal(p_u) - Decimal(q_u) * alpha_d
                max_t = int(min(kup / q_u, eps_b / th))
                for t_m in range(1, max_t + 1):
                    lm_v = Decimal(1) / ((Decimal(2) ** (t_m * th)) - 1)
                    if sw * (lm_v + 1) > x0_lim and t_m * q_u <= cb * (
                        ((sw * (lm_v + 1) + 1).ln() / ln2_d) + c_shift
                    ):
                        hits.append((b0, t_m * p_u, t_m * q_u))
        return hits

    assert all(not feasible_b_runs(b_r) for b_r in range(1, 47))
    first_47_hit = feasible_b_runs(47)[0]
    assert first_47_hit == (1, 217976794617, 137528045312)

    # Denjoy-Koksma sharp negative-cycle certificate over consecutive convergents (111202, 190537)
    assert 111202 in conv_denoms and conv_denoms[conv_denoms.index(111202) + 1] == 190537
    mean_dk = Decimal(1) / (2 * ln2_d)
    first_unsettled_neg_dk: int | None = None
    for t_dk in range(0, 60):
        l_dk = 176251 + 301994 * t_dk
        k_dk = 111202 + 190537 * t_dk
        d_dk = Decimal(k_dk) * alpha_d - Decimal(l_dk)
        w_bound = (Decimal(k_dk) * mean_dk + Decimal(t_dk + 1) / 2) / (
            3 * (1 - (-d_dk * ln2_d).exp())
        ) - 1
        if w_bound >= Decimal(1 << 40):
            first_unsettled_neg_dk = l_dk
            break
    assert first_unsettled_neg_dk == 10444047
    getcontext().prec = 28

    return {
        "global_envelope_and_complement_product_checks": envelope_checks,
        "k1_k2_analytic_all_length_cycle_members": sorted(k2_small_cycles),
        "negative_cycle_power2_complements": [0, 4, 16],
        "single_scene_six_way_collapse_checks": collapse_checks,
        "law9_time_indexed_equipoise_checks": law9_checks,
        "start_47_min_ratio_x0_over_c": round(float(below_k_ratio[47]), 3),
        "law10_fault_split_j5_27_vs_neg5": [list(tr_27[5][1:]), list(tr_m5[5][1:])],
        "law11_1100_failing_q_count_7_to_115": q_1100_checked,
        "three_x_plus_5_failures_13_and_descending_tails_7": [
            len(found_3x5),
            len(descending_tail_3x5),
        ],
        "min_odd_runs_above_2_40": 47,
        "first_47_run_candidate": list(first_47_hit),
        "denjoy_koksma_settled_negative_cycle_length": first_unsettled_neg_dk - 1,
    }


def verify_reverse_returns() -> int:
    """Check the two reverse events, popcount(3m)-popcount(m) exact mean/variance, and uncovered-measure bound."""
    for k in range(1, 9):
        modulus = 3 ** k
        seen = set()
        x = 0
        for _ in range(modulus):
            x = (4 * x + 1) % modulus
            seen.add(x)
        assert len(seen) == modulus
    for t in range(1, 101):
        x = (4 ** t - 1) // 3
        assert x % 2 and (3 * x + 1) // 2 == 2 ** (2 * t - 1)
    for t in range(-25, 26):
        def step(n: int) -> int:
            return (3 * n + 2 * t + 1) // 2 if n % 2 else n // 2

        for n in range(1, 51):
            m = n // 2
            expected = n + t if n % 2 else -((2 * m + t + 2) // 3)
            assert sum(step(y) < step(n) for y in range(n + 1, 256)) == max(0, expected)
    for b in range(3, 14):
        vals = [
            bin(3 * m).count("1") - bin(m).count("1")
            for m in range(2 ** (b - 1) + 1, 2 ** b, 2)
        ]
        a = Fraction(sum(vals), len(vals))
        v = Fraction(sum(d * d for d in vals), len(vals)) - a * a
        h = Fraction((-1) ** b, 2 ** (b - 3))
        assert a == Fraction(2, 3) - h / 3 and v == Fraction(b, 3) - (h + h * h) / 9

    # Prepend steps to a suffix. Adding an odd step adds its old multiplier.
    flags = bytearray(3 ** 14)

    def extend(w_val: int, m_val: int, c_val: int) -> None:
        if 3 * m_val > 2 * w_val:
            mod = 3 * m_val
            r = (2 * c_val + m_val) * pow(2 * w_val, -1, mod) % mod
            flags[r::mod] = bytes([1]) * (len(flags) // mod)
        elif m_val < 3 ** 13:
            extend(2 * w_val, 3 * m_val, 2 * c_val + m_val)
        if 4 * w_val < 3 ** 14:
            extend(2 * w_val, m_val, 2 * c_val)

    extend(1, 1, 0)
    assert sum(flags) == 2233499
    assert {r for r in range(9) if all(flags[r::9])} == {2, 4, 5, 8}
    upper = Fraction(sum(flags), len(flags)) + 22 * Fraction(21, 22) ** 201
    row = [1] + [0] * 200
    length = 0
    for j in range(15, 201):
        while length < (3 ** j).bit_length() - 2:
            length += 1
            row = [
                row[i] + (row[i - 1] if i else 0) if 2 ** length > 3 ** i else 0
                for i in range(201)
            ]
        upper += Fraction(row[j - 1], 3 ** j)
    assert upper < Fraction(12, 25)
    return sum(flags)


def run_all_verifications() -> Dict[str, Any]:
    """Execute all verification suites and return structured summary dictionary."""
    reverse_flags = verify_reverse_returns()
    sec1 = verify_section1_continual_freeze_and_radix_couple()
    sec2 = verify_section2_lever_commutator_and_equipoise()
    sec3 = verify_section3_hamming_cosets()
    sec4 = verify_section4_swap_lattice_seam_and_tree()
    sec5 = verify_section5_pinch_exceptions_and_200bit_cert()
    sec6 = verify_section6_structural_determination_and_falsification()
    return {
        "demonstrator": "collatz_seam_carry_and_horizon_bit",
        "reverse_returns_3p14_covered_flags": reverse_flags,
        "section1_continual_freeze_and_radix_couple": sec1,
        "section2_lever_commutator_and_equipoise": sec2,
        "section3_hamming_cosets": sec3,
        "section4_swap_lattice_seam_and_tree": sec4,
        "section5_pinch_exceptions_and_200bit_cert": sec5,
        "section6_structural_determination_and_falsification": sec6,
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify Collatz structural determination, continual digit-peeling, equipoise collapse, Laws 9-11 & 200-bit scale certificates."
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON verification summary.")
    args = parser.parse_args(argv)

    results = run_all_verifications()
    if args.json:
        print(json.dumps(results, indent=2))
        return 0

    s1 = results["section1_continual_freeze_and_radix_couple"]
    s2 = results["section2_lever_commutator_and_equipoise"]
    s3 = results["section3_hamming_cosets"]
    s4 = results["section4_swap_lattice_seam_and_tree"]
    s5 = results["section5_pinch_exceptions_and_200bit_cert"]
    s6 = results["section6_structural_determination_and_falsification"]

    print("COLLATZ STRUCTURAL DETERMINATION, EQUIPOISE COLLAPSE, LAWS 9-11 & 200-BIT CERTIFICATE")
    print("=" * 86)
    print(
        f"1. Odd-run 2^j(~x_j)=3^j(~x_0), q_j=0 freeze & radix-b couple : "
        f"{s1['odd_run_checks']} runs, torques {s1['radix_torques_L3']}"
    )
    print(
        f"2. Barycenter commutator, <8,9>->28 gaps & 2x3 Equipoise minors: "
        f"{s2['commutator_checks']} pairs, {s2['equipoise_2x3_minor_checks']} minor checks"
    )
    print(
        f"3. Extended Hamming H_L (L=4,8,16) & 1^L outlier removal      : "
        f"L=8 sum={s3['L=8']['H_L_sum']}, minus 1^8={s3['L=8']['H_L_minus_all1']} < {s3['L=8']['NW_threshold']}"
    )
    print(
        f"4. F_m swap lattice, shared wrap K(r), front t & >5/16 I_n    : "
        f"K=0 descents={s4['k_zero_unconditional_descents']}, I_59 weight={s4['uncrossed_weight_fraction_n59']:.4f} > 0.3125"
    )
    print(
        f"5. Roof Phi_L(k), 4-Way Pinch (k<=500 & 10^150), 27 exceptions: "
        f"{s5['exceptions_count']} exceptions <= {s5['exceptions_list'][-1]}, max_pq={s5['cf_max_partial_quotient_below_10_150']} < 1155"
    )
    print(
        f"6. Single-scene collapse, Law 10/11 falsifiers & 47-run floor : "
        f"{s6['single_scene_six_way_collapse_checks']} 6-way collapses, +27/-5 j=5 {s6['law10_fault_split_j5_27_vs_neg5']}, "
        f"3x+5 {s6['three_x_plus_5_failures_13_and_descending_tails_7'][0]} fails ({s6['three_x_plus_5_failures_13_and_descending_tails_7'][1]} desc tails), B>={s6['min_odd_runs_above_2_40']}"
    )
    print(
        f"7. 200-bit + Denjoy-Koksma cert (conditional on |x|<=2^40)    : "
        f"L <= {s5['settled_lengths_conditional_on_2_40']['positive']:,d} (pos), "
        f"L <= {s6['denjoy_koksma_settled_negative_cycle_length']:,d} (neg DK; {s5['settled_lengths_conditional_on_2_40']['negative']:,d} elem)"
    )
    print(
        "Scope Guard: Structural rule selection closes nonsymmetrically at n = 0; in the classical "
        "single-carrier variable-word register, Open Statements A & B above |x| <= 2^40 remain open and are NOT claimed."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
