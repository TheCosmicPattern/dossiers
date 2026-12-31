#!/usr/bin/env python3
r"""Confluent Cauchy-Jacobi Pole Inversion, Cyclotomic Divided-Difference Classifier, Carry-Defect & Censored Beta Inverse.

Standalone exact-integer and rational demonstration of four active-residual inversion laws
where naive polynomial tables, frozen-kernel differentials, product projections, and
truncated moment estimators fail:

  1. Confluent Cauchy-Jacobi Rational Pole Inversion & Coupled-Reader Contact Displacement:
     - Carl de Boor complete homogeneous expansion D_r P(X_0..X_r) = sum_{n>=r} c_n h_{n-r}(X_0..X_r)
       resolves 0/0 coalescing nodes without float64 cancellation.
     - Given ONLY black-box Hermite/coalescing jet readings of an unknown rational R(x) = P(x)/Q(x)
       away from its poles, high-order divided-difference rows r = p+1..p+q satisfy the Leibniz-Hankel
       annihilation system sum_{s=0}^q D_s Q(X_0..X_s) D_{r-s} R(X_s..X_r) = 0, inverting the unknown
       monic denominator Q(x) and numerator P(x) exactly. The pole list names the rational roots
       of the reduced denominator with their multiplicities. Other poles remain specified by Q.
     - State-coupled contact displacement (Delta z = M dx + dM(x+dx) + dj, Delta y = R dz + dR(z+dz))
       recovers exact transitions on endogenous detector R(x) = x (y = x^2 across 0 -> 1 and two-bin
       exposure (1,) -> (2,), (0,)) where frozen-kernel divided differences return 0 (100% blind).

  2. Cyclotomic Divided-Difference Binary Classifier, Q_6(X) = X Uniqueness & Ljunggren 6p Escape:
     - Normalized cyclotomic divided difference Q_n(X) = (Phi_n(X) - Phi_n(1)) / (X - 1) in Z[X] has
       coefficients in {0, 1} iff n = 1, n = 2^a, or omega(n) = 2 (where Q_{pq} is the Frobenius
       numerical semigroup gap polynomial of <p, q> obeying Q_n(X) + X^(phi(n)-1) Q_n(X^(-1)) = repunit),
       whereas odd prime powers p^a take every value 1..p-1 and omega(n) >= 3 reaches height >= 2 via
       odd-radical b_1 = -1 (n = 30, 105) or even-radical conductor collision k = r + (p-1)(q-1) (n = 210).
     - Raw shunt R_n(X) = (Phi_n(X) - 1)/(X - 1) carries rational pole residual (p - 1)/(X - 1) iff
       n = p^a (-1/(X - 1) at n = 1); Q_n(X) = X iff n = 6 uniquely across all n >= 1; and
       prod_{d|6} Q_d(b) = b(b + 2) = factorial(r) iff (b + 1)^2 = factorial(r) + 1 recovers the known
       Brocard-Ramanujan pairs (r, b) in {(4, 4), (5, 10), (7, 70)}.
     - Stripping monomial and cyclotomic factors from Q_n isolates the non-cyclotomic shunt residual C_n:
       deg(C_n) = 0 iff n = 2^a or n = 2^a p^b, and Ljunggren's 6p law gives C_{6p}(X) = X^p + X - 1
       (p == 1 mod 6) vs (X^p + X - 1)/Phi_6(X) (p == 5 mod 6) with roots escaping |z| = 1.

  3. Anchor-Free Ternary Carry-Defect Quotient Inverse & 3-Profile Modular Factor Unblinding:
     - Ternary carry defect Xi(u, v, w) = F(u) - F(v) + F(w) - F(u - v + w) in {-1, 0, 1} annihilates
       all affine functions, yet unit period winding pins F(1) = (1 + sum_{j=1}^{m-1} Xi(j,0,1))/m and
       inverts unknown hidden phase h in 0..m-1 and exact floor((n + h)/m) with zero supplied anchors.
     - Given only three profiles Phi_m(dx), Phi_m(d*((x+1) mod m)), Phi_m(((d+1) mod m)*x), the seam
       drop -(m - 1) inverted by J(t) = t (t >= 0) else -t/(m - 1) recovers individual factors (d, x)
       that product evaluation dx collapses.

  4. Active Censored-Window Beta/Gamma Exponent Inversion via Stein Boundary Jump Residuals:
     - Given ONLY censored window moments (Z_0, Z_1) and endpoint density readings w(u_k), w(v_k) on
       two sub-windows [u_1, v_1], [u_2, v_2] subset (0, 1) of an unnormalized w(x) = C x^(a-1)(1-x)^(b-1),
       naive truncated moment matching fails by ignoring boundary flux jumps
       Delta_k = v_k(1 - v_k)w(v_k) - u_k(1 - u_k)w(u_k), whereas solving Z_0^[k] a - Z_1^[k] (a+b) = Delta_k
       recovers unknown (a, b) over Q (including half-integer Gamma exponents) with 0 rational error.

Architectural Notes:
  - Evaluation Order:
      1. In rational confluent jet inversion, coalescing nodes must be filled directly from local jet
         readings BEFORE cross-node differencing, and denominator weights q_m must be solved from the
         high-order Leibniz-Hankel residual rows r = p+1..p+q BEFORE reading off P(x).
      2. In state-coupled contacts, occurrence selection of (source, transfer, reader) MUST precede
         differencing so reader-variation dR(z + dz) is retained alongside frozen-reader R dz.
      3. In censored Beta estimation, endpoint flux jumps Delta_k MUST be retained BEFORE solving for
         (a, a + b); setting Delta_k = 0 collapses the moment equations and biases Z_1 / Z_0 away from mu.
  - Minimal Interface:
      The bounded-degree solve uses p + q + 1 Taylor coefficients. A known mass
      can replace one reading in positive support recovery. A period slice
      Xi(j, 0, 1) recovers the phase, and three carry profiles recover both factors.
      A second moment can replace a second window in the linear Beta solve.
      The original observations can do more. See recover_beta_window.
  - SCOPE GUARD:
      Confluent rational pole inversion requires sampling at nodes where Q(x_i) != 0 and coprime (P, Q)
      of exact denominator degree q; Brocard-Ramanujan verification covers finite r <= 25 (existence of
      solutions beyond r = 7 remains open). The two-window solve uses
      distinct conditional means. A single window needs positive variance.

License: Apache-2.0 (pure Python 3.9+ standard library, zero external dependencies).
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
import math
import sys
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Tuple, TypeVar, Union

sys.dont_write_bytecode = True

RingScalar = TypeVar("RingScalar", int, float, Fraction)
QVec = List[Fraction]
QMat = List[List[Fraction]]


# ---------------------------------------------------------------------------
# Exact Linear Algebra & Division-Free Symmetric Helpers
# ---------------------------------------------------------------------------


def eval_poly(coeffs: Sequence[RingScalar], x: RingScalar) -> RingScalar:
    """Evaluate P(x) = sum_{n=0}^d coeffs[n] * x^n via division-free Horner scheme."""
    if not coeffs:
        return x * 0  # type: ignore[return-value]
    acc = coeffs[-1]
    for c in reversed(coeffs[:-1]):
        acc = acc * x + c
    return acc


def complete_homogeneous_h(degree: int, nodes: Sequence[RingScalar]) -> RingScalar:
    """Compute complete homogeneous symmetric polynomial h_k(X_0, ..., X_r) with zero divisions."""
    zero = nodes[0] * 0
    one = zero + 1
    if degree < 0:
        return zero  # type: ignore[return-value]
    if degree == 0:
        return one  # type: ignore[return-value]
    dp: List[RingScalar] = [zero for _ in range(degree + 1)]  # type: ignore[misc]
    dp[0] = one  # type: ignore[assignment]
    for node_x in nodes:
        for deg in range(1, degree + 1):
            dp[deg] = dp[deg] + node_x * dp[deg - 1]  # type: ignore[assignment]
    return dp[degree]


def division_free_divided_difference(
    poly_coeffs: Sequence[RingScalar],
    nodes: Sequence[RingScalar],
) -> RingScalar:
    """Exact confluent divided difference D_r P(X_0..X_r) = sum_{n>=r} c_n * h_{n-r}(X_0..X_r)."""
    r = len(nodes) - 1
    acc = nodes[0] * 0
    for n in range(r, len(poly_coeffs)):
        c_n = poly_coeffs[n]
        if c_n != 0:
            acc = acc + c_n * complete_homogeneous_h(n - r, nodes)
    return acc  # type: ignore[return-value]


def solve_linear_q(mat: Sequence[Sequence[Fraction]], rhs: Sequence[Fraction]) -> QVec:
    """Exact Gauss-Jordan solver over Q for nonsingular square systems."""
    n = len(mat)
    aug = [[Fraction(mat[r][c]) for c in range(n)] + [Fraction(rhs[r])] for r in range(n)]
    for col in range(n):
        piv = next((r for r in range(col, n) if aug[r][col] != 0), None)
        if piv is None:
            raise ValueError("Singular rational linear system")
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        aug[col] = [v / pv for v in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                aug[r] = [aug[r][c] - fac * aug[col][c] for c in range(n + 1)]
    return [aug[r][n] for r in range(n)]


# ---------------------------------------------------------------------------
# Section 1: Confluent Cauchy-Jacobi Pole Inversion & Coupled-Reader Contact Displacement
# ---------------------------------------------------------------------------


def naive_newton_table_float(fn: Callable[[float], float], nodes: Sequence[float]) -> float:
    """Classical divided-difference quotient table; suffers fp64 cancellation and 0/0 at h = 0."""
    n = len(nodes)
    tab = [float(fn(x)) for x in nodes]
    for step in range(1, n):
        for i in range(n - step):
            tab[i] = (tab[i + 1] - tab[i]) / (nodes[i + step] - nodes[i])
    return tab[0]


def _joint_jets(readings):
    """Each list begins at order zero, even at a repeated address."""
    jets = {}
    for place, values in readings.items():
        x = Fraction(place)
        ys = tuple(map(Fraction, values))
        if not ys:
            raise ValueError("Empty Taylor reading")
        previous = jets.get(x, ())
        # 1 and "1" can coexist as keys. Neither their order nor a
        # repeated value supplies a derivative at the common node.
        for order, (a, b) in enumerate(zip(previous, ys)):
            if a != b:
                raise ValueError(f"Conflicting readings at {x}, order {order}")
        if len(ys) > len(previous):
            jets[x] = ys
    return jets


def build_confluent_table_from_jets(
    nodes: Sequence[Union[int, Fraction]],
    jet_readings: Mapping[Fraction, Sequence[Fraction]],
) -> Tuple[QVec, QMat]:
    """Return the grouped nodes and their upper-triangular divided differences.

    Equal nodes are adjacent in the returned order. Distinct nodes keep their
    order of first appearance. Entry T[i][j] uses grouped[i:j+1]. For k+1
    equal nodes it uses the Taylor coefficient R^(k)(z)/k! from jet_readings.

    With R(x) = x**3 the first difference on [1, 2] is 7. In the returned
    table the first interval is [1, 1], so its first difference is R'(1) = 3.

    >>> xs, table = build_confluent_table_from_jets([1, 2, 1], {1: [1, 3], 2: [8]})
    >>> list(map(int, xs))
    [1, 1, 2]
    >>> table[0][1], table[1][2], table[0][2]
    (Fraction(3, 1), Fraction(7, 1), Fraction(4, 1))
    """
    jet_readings = _joint_jets(jet_readings)
    grouped: List[Fraction] = []
    seen_order: List[Fraction] = []
    counts: Dict[Fraction, int] = {}
    for raw_x in nodes:
        xq = Fraction(raw_x)
        if xq not in counts:
            seen_order.append(xq)
            counts[xq] = 0
        counts[xq] += 1
    for xq in seen_order:
        if len(jet_readings.get(xq, ())) < counts[xq]:
            raise ValueError("Insufficient local jet order for node multiplicity")
        grouped.extend([xq] * counts[xq])

    n = len(grouped)
    tab: QMat = [[Fraction(0)] * n for _ in range(n)]
    for i in range(n):
        tab[i][i] = Fraction(jet_readings[grouped[i]][0])
    for span in range(1, n):
        for i in range(n - span):
            j = i + span
            if grouped[i] == grouped[j]:
                tab[i][j] = Fraction(jet_readings[grouped[i]][span])
            else:
                tab[i][j] = (tab[i + 1][j] - tab[i][j - 1]) / (grouped[j] - grouped[i])
    return grouped, tab


def _extract_rational_roots_monic_int_or_q(monic_coeffs: Sequence[Fraction]) -> List[Tuple[Fraction, int]]:
    """Extract exact rational roots (with multiplicity) of a monic polynomial over Q."""
    cur = [Fraction(c) for c in monic_coeffs]
    deg = len(cur) - 1
    roots: List[Tuple[Fraction, int]] = []
    if deg <= 0:
        return roots

    # Remove all zero roots before using the rational-root divisor test. A zero
    # constant term alone says nothing about the remaining nonzero numerators.
    zero_mult = 0
    while len(cur) > 1 and cur[0] == 0:
        zero_mult += 1
        cur = cur[1:]
    if zero_mult:
        roots.append((Fraction(0), zero_mult))
    if len(cur) <= 1:
        return roots

    # Clear denominators M * cur(x) in Z[x] to enumerate exact rational root candidates p/q
    lcm_den = 1
    for c in cur:
        lcm_den = (lcm_den * c.denominator) // math.gcd(lcm_den, c.denominator)
    int_coeffs = [int(c * lcm_den) for c in cur]
    c0_abs = abs(int_coeffs[0])
    cn_abs = abs(int_coeffs[-1])

    def pos_divs(val: int) -> List[int]:
        if val == 0:
            return [1]
        out: List[int] = []
        d = 1
        while d * d <= val:
            if val % d == 0:
                out.append(d)
                if d * d != val:
                    out.append(val // d)
            d += 1
        return sorted(out)

    cands: set[Fraction] = {Fraction(0)} if c0_abs == 0 else set()
    for p_div in pos_divs(c0_abs):
        for q_div in pos_divs(cn_abs):
            cands.add(Fraction(p_div, q_div))
            cands.add(Fraction(-p_div, q_div))

    for r_cand in sorted(cands):
        mult = 0
        while len(cur) - 1 >= 1 and eval_poly(cur, r_cand) == 0:
            # Exact Horner synthetic deflation by (x - r_cand)
            d_cur = len(cur) - 1
            nxt = [Fraction(0)] * d_cur
            nxt[-1] = cur[-1]
            for k in range(d_cur - 2, -1, -1):
                nxt[k] = cur[k + 1] + r_cand * nxt[k + 1]
            cur = nxt
            mult += 1
        if mult > 0:
            roots.append((r_cand, mult))
    return sorted(roots)


def invert_rational_poles_from_confluent_jet(
    nodes: Sequence[Union[int, Fraction]],
    jet_readings: Mapping[Fraction, Sequence[Fraction]],
    num_deg_p: int,
    den_deg_q: int,
) -> Dict[str, Any]:
    """Actively invert an unknown rational R(x) = P(x)/Q(x) (deg P <= p, monic deg Q == q)
    purely from black-box confluent jet readings at p + q + 1 nodes (distinct, Hermite, or
    fully coalesced) by solving the Leibniz-Hankel divided-difference annihilation system:
        sum_{s=0}^q D_s Q(X_0..X_s) * D_{r-s} R(X_s..X_r) == 0   for r = p + 1, ..., p + q.

    For a reduced input, recovered_poles lists the rational poles with their
    multiplicities. For instance, 1/(x**2 - 2) has two real poles. Neither
    is rational, so the list is empty and recovered_Q_coeffs is [-2, 0, 1].
    """
    if len(nodes) != num_deg_p + den_deg_q + 1:
        raise ValueError("Require exactly p + q + 1 node readings")
    grouped, tab = build_confluent_table_from_jets(nodes, jet_readings)

    # Assemble q x q Cauchy-Jacobi / Hankel linear system for monic Q(x) = q_0 + ... + q_{q-1} x^{q-1} + x^q
    sys_mat: QMat = []
    sys_rhs: QVec = []
    for r_ord in range(num_deg_p + 1, num_deg_p + den_deg_q + 1):
        row_q: QVec = []
        for m_pow in range(den_deg_q):
            coeff_qm = sum(
                (
                    complete_homogeneous_h(m_pow - s_idx, grouped[: s_idx + 1]) * tab[s_idx][r_ord]
                    for s_idx in range(m_pow + 1)
                ),
                Fraction(0),
            )
            row_q.append(coeff_qm)
        rhs_val = -sum(
            (
                complete_homogeneous_h(den_deg_q - s_idx, grouped[: s_idx + 1]) * tab[s_idx][r_ord]
                for s_idx in range(den_deg_q + 1)
            ),
            Fraction(0),
        )
        sys_mat.append(row_q)
        sys_rhs.append(rhs_val)

    q_low = solve_linear_q(sys_mat, sys_rhs) if den_deg_q > 0 else []
    q_coeffs = [*q_low, Fraction(1)]

    # Recover Newton divided differences of P(x) from r = 0..p, then convert to power basis
    p_newton: QVec = []
    for r_ord in range(num_deg_p + 1):
        dr_p = sum(
            (
                division_free_divided_difference(q_coeffs, grouped[: s_idx + 1]) * tab[s_idx][r_ord]
                for s_idx in range(min(r_ord, den_deg_q) + 1)
            ),
            Fraction(0),
        )
        p_newton.append(dr_p)

    # Convert Newton coefficients on `grouped[:p+1]` to power basis [p_0, ..., p_p]
    p_power: QVec = [Fraction(0)] * (num_deg_p + 1)
    basis_poly: QVec = [Fraction(1)]
    for k_idx in range(num_deg_p + 1):
        c_newt = p_newton[k_idx]
        for deg_i, b_val in enumerate(basis_poly):
            p_power[deg_i] += c_newt * b_val
        if k_idx < num_deg_p:
            xk = grouped[k_idx]
            nxt_basis = [Fraction(0)] * (len(basis_poly) + 1)
            for deg_i, b_val in enumerate(basis_poly):
                nxt_basis[deg_i] -= xk * b_val
                nxt_basis[deg_i + 1] += b_val
            basis_poly = nxt_basis

    # Also build naive degree-(p+q) polynomial Newton interpolant on the same confluent table
    top_newton_poly = [tab[0][k_idx] for k_idx in range(len(grouped))]
    poles = _extract_rational_roots_monic_int_or_q(q_coeffs)
    return {
        "grouped_nodes": grouped,
        "recovered_P_coeffs": p_power,
        "recovered_Q_coeffs": q_coeffs,
        "recovered_poles": poles,
        "polynomial_newton_coeffs": top_newton_poly,
    }


def _blackbox_rational_jet(
    num_c: Sequence[int],
    den_c: Sequence[int],
    x0: Fraction,
    order_count: int,
) -> QVec:
    """Simulate black-box local jet R^(k)(x0)/factorial(k) via power-series quotient in u = x - x0."""
    p_shift = [
        division_free_divided_difference([Fraction(c) for c in num_c], [x0] * (k + 1))
        for k in range(order_count)
    ]
    q_shift = [
        division_free_divided_difference([Fraction(c) for c in den_c], [x0] * (k + 1))
        for k in range(order_count)
    ]
    if q_shift[0] == 0:
        raise ZeroDivisionError("Cannot sample black-box jet directly on a pole")
    jet: QVec = [Fraction(0)] * order_count
    for k in range(order_count):
        pk = p_shift[k] if k < len(p_shift) else Fraction(0)
        conv = sum((q_shift[s] * jet[k - s] for s in range(1, k + 1)), Fraction(0))
        jet[k] = (pk - conv) / q_shift[0]
    return jet



def rational_interpolate_bounded_jets(jet_readings, p_bound, q_bound):
    """Return the reduced QQ numerator and denominator from actual Taylor jets.
    Degree bounds, not assumed exact degrees. Enough observations for uniqueness
    are required; no rational fit is returned before validating the reduced pair.
    """
    if p_bound < 0 or q_bound < 0:
        raise ValueError("Nonnegative polynomial degree bounds required")
    jets = _joint_jets(jet_readings)
    if sum(map(len, jets.values())) < p_bound+q_bound+1:
        raise ValueError("Insufficient consecutive Taylor coefficients for the supplied bounds")

    def monomial_jet(i, j, z):
        return Fraction(math.comb(i, j))*z**(i-j) if i >= j else Fraction(0)

    rows = []
    for z, ys in jets.items():
        for k in range(len(ys)):
            rows.append([monomial_jet(i,k,z) for i in range(p_bound+1)] +
                        [-sum((monomial_jet(i,j,z)*ys[k-j] for j in range(k+1)), Fraction(0))
                         for i in range(q_bound+1)])
    cols = p_bound+q_bound+2
    pivots = []
    for col in range(cols):
        row = next((i for i in range(len(pivots),len(rows)) if rows[i][col]), None)
        if row is None:
            continue
        j = len(pivots)
        rows[j], rows[row] = rows[row], rows[j]
        d = rows[j][col]
        rows[j] = [v/d for v in rows[j]]
        for i in range(len(rows)):
            if i != j and rows[i][col]:
                d = rows[i][col]
                rows[i] = [a-d*b for a,b in zip(rows[i],rows[j])]
        pivots.append(col)
    free = next((j for j in range(cols) if j not in pivots), None)
    if free is None:
        raise ValueError("Incompatible jet readings for the supplied degree bounds")
    pair = [Fraction(0)]*cols
    pair[free] = Fraction(1)
    for i, col in enumerate(pivots):
        pair[col] = -rows[i][free]

    def trim(v):
        v = list(v)
        while len(v)>1 and not v[-1]:
            v.pop()
        return v

    def divmod_q(a,b):
        a,b = trim(a),trim(b)
        if not any(b):
            raise ZeroDivisionError("Zero polynomial divisor")
        quo = [Fraction(0)]*(len(a)-len(b)+1 if len(a)>=len(b) else 1)
        while any(a) and len(a)>=len(b):
            j = len(a)-len(b)
            d = a[-1]/b[-1]
            quo[j] = d
            for i, v in enumerate(b):
                a[i+j] -= d*v
            a = trim(a)
        return trim(quo),a

    P,Q = trim(pair[:p_bound+1]),trim(pair[p_bound+1:])
    if not any(Q):
        raise ValueError("No nonzero denominator")
    a,b = P,Q
    while any(b):
        a,b = b, divmod_q(a,b)[1]
    P,pr = divmod_q(P,a)
    Q,qr = divmod_q(Q,a)
    if any(pr) or any(qr):
        raise RuntimeError("Polynomial cancellation failed")
    d = Q[-1]
    P,Q = [v/d for v in P],[v/d for v in Q]
    for z,ys in jets.items():
        if not eval_poly(Q,z) or tuple(_blackbox_rational_jet(P,Q,z,len(ys))) != ys:
            raise ValueError("Reduced rational expression does not match the supplied jets")
    return P,Q

def positive_stieltjes_support(jet_readings, *, total_mass=None):
    """Recover a nonnegative measure on [0,infinity) or certify ambiguity.

    Supply consecutive Taylor coefficients at positive nodes. A known
    finite mass must concern that same measure. Without it the first
    free moment gives the least possible mass. Algebraic support is
    specified by its polynomial and Gram form when necessary.
    """
    jets = _joint_jets(jet_readings)
    if not jets or min(jets) <= 0:
        raise ValueError("Require positive nodes and nonempty consecutive Taylor jets")
    if any((-1)**k * y < 0 for ys in jets.values() for k, y in enumerate(ys)):
        raise ValueError("A positive Stieltjes measure cannot yield these derivative signs")
    N = sum(map(len, jets.values()))
    # Q_i = Q/(lambda+x_i)^multiplicity; the local coefficients of
    # lambda^r/Q_i at -x_i give the partial fractions of lambda^r/Q.
    cofactors = {}
    for x in jets:
        q = [Fraction(1)]
        for z, ys in jets.items():
            if z == x:
                continue
            for _ in ys:
                expanded = [Fraction(0)]*(len(q)+1)
                for j, v in enumerate(q):
                    expanded[j] += z*v
                    expanded[j+1] += v
                q = expanded
        cofactors[x] = q
    moments = []
    for r in range(N+1):
        # At degree N the polynomial part of lambda^N/Q is exactly one.
        # Inserting zero for an unavailable total would invent a constraint.
        value = Fraction(0)
        for x, ys in jets.items():
            partial = _blackbox_rational_jet([0]*r+[1], cofactors[x], -x, len(ys))
            value += sum(partial[len(ys)-1-k]*(-1)**k*y for k,y in enumerate(ys))
        if r == N:
            mass_offset = value
            if total_mass is None:
                break
            value += Fraction(total_mass)
        moments.append(value)

    # At degree 2j+d minimize the integral of lambda^d p^2 for monic p
    # of degree j. Earlier positive pivots make this solve nonsingular.
    for degree in range(len(moments)+1):
        j, d = divmod(degree, 2)
        block = [[moments[i+l+d] for l in range(j)] for i in range(j)]
        column = moments[j+d:degree]
        coeff = solve_linear_q(block, [-v for v in column])
        floor = -sum((a*v for a,v in zip(coeff, column)), Fraction(0))
        if degree == len(moments):
            # Equality closes this square. Any larger value lets the next
            # square close instead, giving a distinct positive measure.
            out = {"status": "multiple-positive-measures", "moments": moments,
                   "minimum_support_size": (degree+1)//2, "next_moment_minimum": floor}
            if total_mass is None:
                out["minimum_mass"] = floor - mass_offset
            return out
        if moments[degree] < floor:
            raise ValueError("Negative square in the ordinary or shifted moment form")
        if moments[degree] > floor:
            continue
        # A shifted zero permits an atom at 0. Multiplying by lambda
        # keeps it available when the ordinary Gram matrix has full rank.
        poly = [Fraction(0)]*d + coeff + [Fraction(1)]
        k = j+d
        if any(sum(poly[l]*moments[i+l] for l in range(k+1))
               for i in range(len(moments)-k)):
            raise ValueError("A zero square conflicts with further supplied moments")
        gram = [[moments[i+l] for l in range(k)] for i in range(k)]
        roots = _extract_rational_roots_monic_int_or_q(poly)
        if sum(mult for _, mult in roots) != k:
            return {"status": "unique-positive-algebraic-measure", "moments": moments,
                    "support_size": k, "annihilator": poly, "gram": gram,
                    "sample_multiplicities": {x:len(ys) for x,ys in jets.items()}}
        if any(x < 0 or mult != 1 for x, mult in roots):
            raise ValueError("The support polynomial does not have distinct nonnegative roots")
        locations = [x for x, _ in roots]
        rho = solve_linear_q([[x**j for x in locations] for j in range(k)], moments[:k])
        weights = [w*math.prod((x+z)**len(ys) for z,ys in jets.items())
                   for x,w in zip(locations,rho)]
        if total_mass is not None and sum(weights) != Fraction(total_mass):
            raise ValueError("Recovered weights disagree with supplied mass")
        if any(w <= 0 for w in weights) or any(
            sum(w*(-1)**j/(x+z)**(j+1) for z,w in zip(locations,weights)) != y
            for x,ys in jets.items() for j,y in enumerate(ys)):
            raise ValueError("The reconstructed positive rational atoms do not reproduce the record")
        return {"status": "unique-positive-measure", "moments": moments,
                "annihilator": poly, "atoms": list(zip(locations, weights))}


def attained_contact_displacement(
    contacts: Sequence[Tuple[str, str, Sequence[int], Tuple[Sequence[Sequence[int]], Sequence[int]], Sequence[int]]],
    before_id: str,
    after_id: str,
) -> Dict[str, Any]:
    """State-coupled contact displacement:
        Delta z = M * dx + dM * (x + dx) + dj,
        Delta y = R * dz + dR * (z + dz),
    selecting whole attained contacts by occurrence identity before differencing.
    """
    ids = [c[0] for c in contacts]
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate contact occurrence identity")
    by_id = {c[0]: c for c in contacts}
    if before_id not in by_id or after_id not in by_id or before_id == after_id:
        raise ValueError("Require two distinct attained contact identities")

    _, sit0, x0_in, (m0_in, j0_in), r0_in = by_id[before_id]
    _, sit1, x1_in, (m1_in, j1_in), r1_in = by_id[after_id]
    n = len(x0_in)
    x0 = [Fraction(v) for v in x0_in]
    x1 = [Fraction(v) for v in x1_in]
    m0 = [[Fraction(v) for v in row] for row in m0_in]
    m1 = [[Fraction(v) for v in row] for row in m1_in]
    j0 = [Fraction(v) for v in j0_in]
    j1 = [Fraction(v) for v in j1_in]
    r0 = [Fraction(v) for v in r0_in]
    r1 = [Fraction(v) for v in r1_in]

    z0 = [sum((m0[r][c] * x0[c] for c in range(n)), Fraction(0)) + j0[r] for r in range(n)]
    z1 = [sum((m1[r][c] * x1[c] for c in range(n)), Fraction(0)) + j1[r] for r in range(n)]
    dx = [x1[i] - x0[i] for i in range(n)]
    dm = [[m1[r][c] - m0[r][c] for c in range(n)] for r in range(n)]
    dj = [j1[i] - j0[i] for i in range(n)]
    dr = [r1[i] - r0[i] for i in range(n)]

    dz = [
        sum((m0[r][c] * dx[c] + dm[r][c] * x1[c] for c in range(n)), Fraction(0)) + dj[r]
        for r in range(n)
    ]
    assert dz == [z1[i] - z0[i] for i in range(n)]
    y_before = sum((r0[i] * z0[i] for i in range(n)), Fraction(0))
    y_after = sum((r1[i] * z1[i] for i in range(n)), Fraction(0))
    under_frozen_reader = sum((r0[i] * dz[i] for i in range(n)), Fraction(0))
    from_reader_variation = sum((dr[i] * z1[i] for i in range(n)), Fraction(0))
    assert (y_after - y_before) == (under_frozen_reader + from_reader_variation)
    return {
        "before_situation": sit0,
        "after_situation": sit1,
        "before": y_before,
        "after": y_after,
        "field_change": dz,
        "under_previous_reader": under_frozen_reader,
        "from_reader": from_reader_variation,
    }


def verify_section1_confluent_pole_inversion_and_em9a() -> Dict[str, Any]:
    """Verify Carl de Boor deletion faces, float64 cancellation avoidance, active black-box
    Cauchy-Jacobi rational pole recovery across distinct/Hermite/coalesced jets, and
    coupled-reader unblinding where frozen-kernel divided differences return 0.
    """
    # 1a. Carl de Boor deletion-face identity & fp64 cancellation contrast at h = 1e-8
    coeffs_z = [3, -2, 5, -4, 0, 7]
    coeffs_q = [Fraction(c) for c in coeffs_z]
    coeffs_f = [float(c) for c in coeffs_z]
    deletion_face_checks = 0
    for nodes in (
        [Fraction(-1), Fraction(1, 2), Fraction(2), Fraction(7, 3), Fraction(4)],
        [Fraction(2), Fraction(2), Fraction(5), Fraction(5), Fraction(-1)],
        [Fraction(2)] * 5,
    ):
        dr_full = division_free_divided_difference(coeffs_q, nodes)
        for i in range(len(nodes)):
            for j in range(i + 1, len(nodes)):
                no_j = [nodes[k] for k in range(len(nodes)) if k != j]
                no_i = [nodes[k] for k in range(len(nodes)) if k != i]
                assert (nodes[i] - nodes[j]) * dr_full == (
                    division_free_divided_difference(coeffs_q, no_j)
                    - division_free_divided_difference(coeffs_q, no_i)
                )
                deletion_face_checks += 1

    nodes_h8_q = [Fraction(2), Fraction(2) + Fraction(1, 10**8), Fraction(2) + Fraction(2, 10**8)]
    exact_h8 = float(division_free_divided_difference(coeffs_q, nodes_h8_q))
    naive_err_h8 = abs(
        naive_newton_table_float(lambda z: eval_poly(coeffs_f, z), [float(z) for z in nodes_h8_q]) - exact_h8
    )
    divfree_err_h8 = abs(division_free_divided_difference(coeffs_f, [float(z) for z in nodes_h8_q]) - exact_h8)
    assert naive_err_h8 > 10.0 and divfree_err_h8 < 1e-11

    # 1b. Active Cauchy-Jacobi Rational Pole Inversion from black-box coalescing jets:
    #     Unknown R_1(x) = (1 + 2x - x^2) / ((x + 2)(x - 3)) = (1 + 2x - x^2) / (-6 - x + x^2)
    true_p1 = [1, 2, -1]
    true_q1 = [-6, -1, 1]  # Hidden poles at x = -2 and x = 3
    probe_near_pole = Fraction(2999, 1000)  # x = 2.999 near hidden pole x = 3
    true_val_near_pole = eval_poly([Fraction(c) for c in true_p1], probe_near_pole) / eval_poly(
        [Fraction(c) for c in true_q1], probe_near_pole
    )

    poly_newton_near_pole_err = Fraction(0)
    for schedule in (
        [Fraction(0)] * 5,                                              # Fully coalesced 5-jet at x = 0
        [Fraction(0), Fraction(0), Fraction(1), Fraction(1), Fraction(-1)],  # Osculatory Hermite
        [Fraction(-1), Fraction(0), Fraction(1), Fraction(2), Fraction(4)],  # Distinct nodes bracketing pole 3
    ):
        oracle_1 = {
            z: _blackbox_rational_jet(true_p1, true_q1, z, schedule.count(z))
            for z in set(schedule)
        }
        inv_1 = invert_rational_poles_from_confluent_jet(schedule, oracle_1, num_deg_p=2, den_deg_q=2)
        assert inv_1["recovered_P_coeffs"] == [Fraction(c) for c in true_p1]
        assert inv_1["recovered_Q_coeffs"] == [Fraction(c) for c in true_q1]
        assert inv_1["recovered_poles"] == [(Fraction(-2), 1), (Fraction(3), 1)]

        rec_near = eval_poly(inv_1["recovered_P_coeffs"], probe_near_pole) / eval_poly(
            inv_1["recovered_Q_coeffs"], probe_near_pole
        )
        assert rec_near == true_val_near_pole  # Exact 0 rational error near hidden pole

        if schedule == [Fraction(0)] * 5:
            # Polynomial degree-4 Taylor/Newton polynomial completely misses the pole at x = 3:
            g_nodes = inv_1["grouped_nodes"]
            c_newt = inv_1["polynomial_newton_coeffs"]
            acc_poly = c_newt[-1]
            for k_idx in range(len(c_newt) - 2, -1, -1):
                acc_poly = acc_poly * (probe_near_pole - g_nodes[k_idx]) + c_newt[k_idx]
            poly_newton_near_pole_err = abs(acc_poly - true_val_near_pole)
            assert poly_newton_near_pole_err > Fraction(350)

    # Also invert a hidden double pole R_2(x) = (3 - x + 2x^2) / (x - 3)^2 from coalesced jet at x = 1:
    true_p2 = [3, -1, 2]
    true_q2 = [9, -6, 1]  # (x - 3)^2
    oracle_2 = {Fraction(1): _blackbox_rational_jet(true_p2, true_q2, Fraction(1), 5)}
    inv_2 = invert_rational_poles_from_confluent_jet([Fraction(1)] * 5, oracle_2, num_deg_p=2, den_deg_q=2)
    assert inv_2["recovered_P_coeffs"] == [Fraction(c) for c in true_p2]
    assert inv_2["recovered_Q_coeffs"] == [Fraction(c) for c in true_q2]
    assert inv_2["recovered_poles"] == [(Fraction(3), 2)]


    # Degree bounds deliberately exceed the true degrees; mix ordinary and repeated nodes.
    for true_p,true_q in (([1,2],[2,3,1]),([3,-1,2],[9,-6,1]),([0],[1]),([2,1],[1])):
        jets = {z:_blackbox_rational_jet(true_p,true_q,z,n)
                for z,n in ((Fraction(0),3),(Fraction(1,2),2),(Fraction(2),3))}
        got_p,got_q = rational_interpolate_bounded_jets(jets,3,4)
        if got_p != [Fraction(x,true_q[-1]) for x in true_p] or got_q != [Fraction(x,true_q[-1]) for x in true_q]:
            raise RuntimeError("Bounded rational jet recovery failed")
    # An apparent solution P=x, Q=x at a sample zero cannot hide a conflicting value.
    try:
        rational_interpolate_bounded_jets({Fraction(0):(Fraction(2),),Fraction(1):(Fraction(1),),
                                           Fraction(2):(Fraction(1),)},1,1)
    except ValueError:
        pass
    else:
        raise RuntimeError("Removable apparent fit hid a conflicting jet")

    # The support, number of poles and node multiplicities are all allowed to vary.
    stieltjes_cases = 0
    for atoms in ((), ((Fraction(2),Fraction(3)),),
                  ((Fraction(0),Fraction(5,2)),(Fraction(2),Fraction(7,3))),
                  ((Fraction(1,2),Fraction(1)),(Fraction(2),Fraction(4)),(Fraction(3),Fraction(2)))):
        N = 2*len(atoms)+1
        for counts in ((1,)*N,(N,), (2,N-2) if N>2 else (N,)):
            xs = [Fraction(1+i*i+i, i+1) for i in range(len(counts))]
            jets = {x:tuple(sum(w*(-1)**j/(x+z)**(j+1) for z,w in atoms)
                            for j in range(count))
                    for x,count in zip(xs,counts)}
            ans = positive_stieltjes_support(jets)
            if ans["status"] != "unique-positive-measure" or ans["atoms"] != list(atoms):
                raise RuntimeError("Stieltjes support or weight recovery failed")
            stieltjes_cases += 1
    # Irrational locations 2 +/- sqrt(2), discerned without numerical roots.
    alg = positive_stieltjes_support({1:(386,-90,22,-6,2)})
    if (alg["status"] != "unique-positive-algebraic-measure"
            or alg["support_size"] != 2 or alg["annihilator"] != [2,-4,1]
            or alg["gram"] != [[2,4],[4,12]]):
        raise RuntimeError("Algebraic positive support was not certified exactly")
    stieltjes_cases += 1
    # Unit transformed masses at -1 and 2; alternating input signs, but invalid shifted Gram.
    try:
        positive_stieltjes_support({2:(257,-65,17,-5,2)})
    except ValueError:
        pass
    else:
        raise RuntimeError("Negative location hidden by positive derivative signs")
    if _extract_rational_roots_monic_int_or_q([Fraction(0),Fraction(-2),Fraction(1)]) != [
        (Fraction(0),1),(Fraction(2),1)
    ]:
        raise RuntimeError("Zero root obscured another rational root")
    short = {1:(386,-90,22,-6)}
    for data in ({1:(1,), "1":(1,-1)}, {"1":(1,-1), 1:(1,)}):
        if positive_stieltjes_support(data)["atoms"] != [(0,1)]:
            raise RuntimeError("A shorter reading displaced a derivative")
    for data in ({1:(1,), "1":(2,)}, {"1":(2,), 1:(1,)}):
        for solve in (positive_stieltjes_support,
                      lambda d: rational_interpolate_bounded_jets(d,0,0),
                      lambda d: build_confluent_table_from_jets([1],d)):
            try:
                solve(data)
            except ValueError as err:
                if "Conflicting readings" not in str(err):
                    raise
            else:
                raise RuntimeError("The order of two readings chose an answer")
    minimum = positive_stieltjes_support(short)["minimum_mass"]
    if minimum != 1686:
        raise RuntimeError("Wrong minimum total for the four coefficients")
    at_limit = positive_stieltjes_support(short, total_mass=1686)
    above = positive_stieltjes_support(short, total_mass=minimum + Fraction(1, 10**120))
    if (at_limit["annihilator"] != alg["annihilator"]
            or at_limit["moments"] != [6,16,52,176,600]
            or above["status"] != "multiple-positive-measures" or above["minimum_support_size"] != 3):
        raise RuntimeError("Lost the sharp change at the minimum total")
    if positive_stieltjes_support({1:(1,-1)})["atoms"] != [(0,1)]:
        raise RuntimeError("Shifted zero lost the endpoint")
    for readings, mass in ((short, minimum - Fraction(1, 10**120)),
                           ({1:(1,-1,2)}, None), ({1:(1,-1)}, 2)):
        try:
            positive_stieltjes_support(readings, total_mass=mass)
        except ValueError:
            continue
        raise RuntimeError("An impossible continuation passed")
    if positive_stieltjes_support({1:(1,)})["status"] != "multiple-positive-measures":
        raise RuntimeError("One reading cannot determine an unknown positive support")
    try:
        positive_stieltjes_support({1:(Fraction(1),Fraction(0),Fraction(1))})
    except ValueError:
        pass
    else:
        raise RuntimeError("Impossible positive Stieltjes reading admitted")

    # 1c. State-Coupled Contact Displacement across 27 2D contacts + endogenous counterexamples
    coupled_27 = 0
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            for c in (-1, 0, 1):
                rec_c = attained_contact_displacement(
                    [
                        ("c0", "s0", [a, 1], ([[1, a], [0, 1]], [c, 0]), [a, 1]),
                        ("c1", "s1", [b, 2], ([[2, b], [1, 1]], [0, c + 1]), [b, 2]),
                    ],
                    "c0",
                    "c1",
                )
                assert rec_c["after"] - rec_c["before"] == rec_c["under_previous_reader"] + rec_c["from_reader"]
                coupled_27 += 1

    # Counterexample 1: R(x) = x, M = 1, j = 0 => y = x^2 across 0 -> 1
    fixed_1d = ([[1]], [0])
    attained_set = [
        ("before", "s0", [0], fixed_1d, [0]),
        ("after", "s1", [1], fixed_1d, [1]),
        ("exposure_hi", "s2", [2], fixed_1d, [2]),
    ]
    endo_01 = attained_contact_displacement(attained_set, "before", "after")
    assert endo_01["under_previous_reader"] == 0  # Frozen reader is 100% blind
    assert endo_01["from_reader"] == endo_01["after"] - endo_01["before"] == 1

    # Counterexample 2: Two-bin finite exposure from (1,) to (2,) and (0,)
    bin_hi = attained_contact_displacement(attained_set, "after", "exposure_hi")
    bin_lo = attained_contact_displacement(attained_set, "after", "before")
    frozen_exposure_avg = (bin_hi["under_previous_reader"] + bin_lo["under_previous_reader"]) / 2
    reader_var_avg = (bin_hi["from_reader"] + bin_lo["from_reader"]) / 2
    true_exposure_shift = (bin_hi["after"] + bin_lo["after"]) / 2 - bin_hi["before"]
    assert frozen_exposure_avg == 0 and reader_var_avg == true_exposure_shift == 1

    return {
        "deletion_face_checks": deletion_face_checks,
        "positive_stieltjes_support_cases": stieltjes_cases,
        "minimum_mass_for_four_coefficients": int(minimum),
        "fp64_naive_error_at_1e_8": naive_err_h8,
        "fp64_divfree_error_at_1e_8": divfree_err_h8,
        "recovered_simple_poles": [int(p) for p, _ in inv_1["recovered_poles"]],
        "recovered_double_pole": (int(inv_2["recovered_poles"][0][0]), inv_2["recovered_poles"][0][1]),
        "poly_newton_error_at_2_999": str(poly_newton_near_pole_err),
        "em9a_coupled_contacts_verified": coupled_27,
        "em9a_frozen_vs_retained_shift": (int(endo_01["under_previous_reader"]), int(endo_01["from_reader"])),
    }


# ---------------------------------------------------------------------------
# Section 2: Cyclotomic Binary Classifier, Q_6(X)=X Uniqueness & Ljunggren Escape
# ---------------------------------------------------------------------------


def prime_factors_with_mult(n: int) -> List[Tuple[int, int]]:
    """Return prime factorization [(p, a), ...] of integer n >= 1."""
    out: List[Tuple[int, int]] = []
    rem = n
    d = 2
    while d * d <= rem:
        if rem % d == 0:
            cnt = 0
            while rem % d == 0:
                rem //= d
                cnt += 1
            out.append((d, cnt))
        d += 1
    if rem > 1:
        out.append((rem, 1))
    return out


def monic_int_divmod(num: Sequence[int], monic_den: Sequence[int]) -> Tuple[List[int], List[int]]:
    """Exact integer polynomial division by a monic integer divisor (zero Fraction overhead)."""
    rem = list(num)
    while len(rem) > 1 and rem[-1] == 0:
        rem.pop()
    deg_d = len(monic_den) - 1
    assert monic_den[-1] == 1
    if len(rem) - 1 < deg_d or rem == [0]:
        return [0], rem
    quot = [0] * (len(rem) - deg_d)
    for k in range(len(rem) - 1 - deg_d, -1, -1):
        c_lead = rem[k + deg_d]
        quot[k] = c_lead
        if c_lead != 0:
            for j in range(deg_d + 1):
                rem[k + j] -= c_lead * monic_den[j]
    while len(rem) > 1 and rem[-1] == 0:
        rem.pop()
    return quot, rem


def build_cyclotomic_table(max_n: int) -> Dict[int, List[int]]:
    """Build exact cyclotomic polynomials Phi_n(X) in Z[X] for 1 <= n <= max_n."""
    phis: Dict[int, List[int]] = {1: [-1, 1]}
    for n in range(2, max_n + 1):
        cur = [-1] + [0] * (n - 1) + [1]
        for d in range(1, n):
            if n % d == 0:
                cur, r_zero = monic_int_divmod(cur, phis[d])
                assert r_zero == [0]
        phis[n] = cur
    return phis


def cyclotomic_normalized_shunt_q(phi_coeffs: Sequence[int]) -> List[int]:
    """Compute Q_n(X) = (Phi_n(X) - Phi_n(1)) / (X - 1) via b_k = Phi_n(1) - sum_{j=0}^k a_j."""
    phi_at_1 = sum(phi_coeffs)
    deg_phi = len(phi_coeffs) - 1
    running = 0
    out: List[int] = []
    for k in range(deg_phi):
        running += phi_coeffs[k]
        out.append(phi_at_1 - running)
    return out


def verify_section2_cyclotomic_l5_u24_and_l6() -> Dict[str, Any]:
    """Verify across 1 <= n <= 120 (plus even-omega=4 canary n = 210):
      1. Binary {0, 1} classifier, <p, q> Frobenius semigroup gap polynomial, repunit
         reversal complementarity, odd-prime-power staircase, and omega >= 3 height >= 2;
      2. Raw pole defect (Phi_n(1) - 1)/(X - 1), unique fixed point Q_n(X) == X iff n = 6,
         and Brocard-Ramanujan locus prod_{d|6} Q_d(b) = b(b + 2) = factorial(r);
      3. Non-cyclotomic shunt residual C_n(X) zero set and Ljunggren 6p trinomial escape.
    """
    # This finite factor comparison uses the same table through 420 throughout.
    phis = build_cyclotomic_table(420)
    q_polys = {n: cyclotomic_normalized_shunt_q(phis[n]) for n in range(1, 211)}

    binary_count_120 = 0
    omega3_min_height = 999
    unique_q_equals_x = [n for n in range(1, 121) if q_polys[n] == [0, 1]]
    assert unique_q_equals_x == [6]  # Q_n(X) == X iff n = 6 uniquely (phi(n) = 2 => n in {3, 4, 6})

    # Pre-collect cyclotomic polynomials sorted by degree <= 120 for fast L6 factor stripping
    cyclo_candidates = sorted(
        (phis[d] for d in range(1, 421) if 1 <= len(phis[d]) - 1 <= 120),
        key=len,
    )
    shunt_zero_indices_120: List[int] = []
    expected_shunt_zero_120: List[int] = []

    for n in range(1, 121):
        facs = prime_factors_with_mult(n)
        omega_n = len(facs)
        qn = q_polys[n]
        coeff_set = set(qn)
        is_pow2 = omega_n == 1 and facs[0][0] == 2
        expected_binary = (n == 1) or is_pow2 or (omega_n == 2)
        assert coeff_set.issubset({0, 1}) == expected_binary
        if expected_binary:
            binary_count_120 += 1

        # Raw pole residue Phi_n(1) - 1:
        phi_1 = sum(phis[n])
        if n == 1:
            assert phi_1 - 1 == -1
        elif omega_n == 1:
            p0, a0 = facs[0]
            assert phi_1 - 1 == p0 - 1 > 0
            if p0 >= 3:
                # Exact odd-prime-power staircase [X^i] Q_{p^a} = p - 1 - floor(i / p^(a-1))
                scale_pa = p0 ** (a0 - 1)
                expected_stair = [p0 - 1 - (i // scale_pa) for i in range(len(qn))]
                assert qn == expected_stair and set(qn) == set(range(1, p0))
        else:
            assert phi_1 - 1 == 0
            # Exact repunit reversal complementarity Q_n(X) + X^(phi(n)-1) Q_n(X^(-1)) == 1 + ... + X^(phi(n)-1)
            assert [a + b for a, b in zip(qn, reversed(qn))] == [1] * len(qn)

        if omega_n == 2:
            (p1, a1), (p2, a2) = facs
            t_blk = (p1 ** (a1 - 1)) * (p2 ** (a2 - 1))
            # Exact Frobenius numerical semigroup gap polynomial of <p1, p2>
            cond = (p1 - 1) * (p2 - 1)
            attained_sg = {x * p1 + y * p2 for x in range(cond // p1 + 2) for y in range(cond // p2 + 2)}
            gaps = [g for g in range(cond) if g not in attained_sg]
            assert len(gaps) == cond // 2
            seed = [1 if i in set(gaps) else 0 for i in range(cond)]
            expected_tensor = [seed[i] for i in range(cond) for _ in range(t_blk)]
            assert qn == expected_tensor

        if omega_n >= 3:
            ht = max(abs(c) for c in qn)
            assert ht >= 2 and max(qn) >= 2
            omega3_min_height = min(omega3_min_height, ht)

        # Raw-integral divisor mask size |I(n)| = tau(n) - 1 - sum(a_i)
        divisors_n = [d for d in range(1, n + 1) if n % d == 0]
        raw_int_divs = [d for d in divisors_n if sum(phis[d]) == 1]
        assert len(raw_int_divs) == len(divisors_n) - 1 - sum(a for _, a in facs)

        # L6 non-cyclotomic shunt residual C_n(X)
        v_mon = 0
        while v_mon < len(qn) and qn[v_mon] == 0:
            v_mon += 1
        cur_c = qn[v_mon:]
        assert cur_c[-1] == 1  # Q_n is monic for all n >= 1
        for cyc_p in cyclo_candidates:
            if len(cyc_p) > len(cur_c):
                break
            while len(cur_c) >= len(cyc_p):
                quo, rem = monic_int_divmod(cur_c, cyc_p)
                if rem != [0]:
                    break
                cur_c = quo
        u_deg = len(cur_c) - 1
        rad_primes = tuple(p for p, _ in facs)
        in_zero_locus = (n == 1) or (rad_primes == (2,)) or (len(rad_primes) == 2 and rad_primes[0] == 2)
        if in_zero_locus:
            expected_shunt_zero_120.append(n)
        if u_deg == 0:
            shunt_zero_indices_120.append(n)
        assert (u_deg == 0) == in_zero_locus

    assert shunt_zero_indices_120 == expected_shunt_zero_120
    assert max(abs(c) for c in q_polys[30]) == 2
    assert max(abs(c) for c in phis[105]) == 2 and max(abs(c) for c in q_polys[105]) == 4
    assert q_polys[105][1] == -1 and q_polys[105][46] == 2

    # Even-parity radical n = 210 = 2 * 3 * 5 * 7 (omega = 4, mu = +1):
    # b_1 == +1 (odd-parity check silent), yet conductor collision k = r + (p-1)(q-1) = 5 + 2 = 7
    # forces b_7 == -2 <= -1 and reciprocal mirror b_{48 - 1 - 7} = b_40 == 3 >= 2:
    q210 = q_polys[210]
    assert q210[1] == 1 and q210[7] == -2 and q210[40] == 3

    # L6.5 Ljunggren 6p exact trinomial residual across primes p in (5, 7, 11, 13, 17, 19)
    ljunggren_degrees: Dict[int, int] = {}
    for p_pr in (5, 7, 11, 13, 17, 19):
        n_6p = 6 * p_pr
        qn = q_polys[n_6p]
        cur_c = qn[1:]  # strip X^1
        for cyc_p in cyclo_candidates:
            if len(cyc_p) > len(cur_c):
                break
            while len(cur_c) >= len(cyc_p):
                quo, rem = monic_int_divmod(cur_c, cyc_p)
                if rem != [0]:
                    break
                cur_c = quo
        trinom = [-1, 1] + [0] * (p_pr - 2) + [1]  # X^p + X - 1
        if p_pr % 6 == 1:
            assert cur_c == trinom and len(cur_c) - 1 == p_pr
        else:
            quo_6, rem_6 = monic_int_divmod(trinom, phis[6])
            assert rem_6 == [0] and cur_c == quo_6 and len(cur_c) - 1 == p_pr - 2
        # Root crossing |z| = 1: trinom(0) = -1 < 0 < trinom(1) = 1 => real root r_in in (0, 1),
        # and |C_{6p}(0)| = 1 forces a companion root with |z| > 1:
        assert abs(cur_c[0]) == 1 and eval_poly(trinom, 0.0) < 0.0 < eval_poly(trinom, 1.0)
        ljunggren_degrees[n_6p] = len(cur_c) - 1

    # Divisors of 6 and Brocard-Ramanujan locus prod_{d|6} Q_d(b) = b(b + 2) = factorial(r)
    divs_6 = (1, 2, 3, 6)
    for b_base in range(2, 30):
        s6 = sum(eval_poly(q_polys[d], b_base) for d in divs_6)
        p6 = math.prod(eval_poly(q_polys[d], b_base) for d in divs_6)
        assert s6 == 2 * (b_base + 2) and p6 == b_base * (b_base + 2) and p6 + 1 == (b_base + 1) ** 2

    brocard_ramanujan_pairs: List[Tuple[int, int]] = []
    for r_idx in range(1, 26):
        target = math.factorial(r_idx) + 1
        root = math.isqrt(target)
        if root * root == target and root >= 3:
            b_sol = root - 1
            assert math.prod(eval_poly(q_polys[d], b_sol) for d in divs_6) == math.factorial(r_idx)
            brocard_ramanujan_pairs.append((r_idx, b_sol))
    assert brocard_ramanujan_pairs == [(4, 4), (5, 10), (7, 70)]

    return {
        "n_range_verified": [1, 120],
        "binary_q_count_1_to_120": binary_count_120,
        "omega3_min_height": omega3_min_height,
        "even_omega4_n210_collision": {"b_1": q210[1], "b_7": q210[7], "b_40": q210[40]},
        "unique_q_equals_x_index": unique_q_equals_x[0],
        "brocard_ramanujan_solutions_r_le_25": brocard_ramanujan_pairs,
        "ljunggren_6p_residual_degrees": ljunggren_degrees,
    }


# ---------------------------------------------------------------------------
# Section 3: Anchor-Free Carry-Defect Inverse & 3-Profile Factor Unblinding
# ---------------------------------------------------------------------------


def quotient_defect_return(n: int, m: int, defect: Callable[[int, int, int], int]) -> Tuple[int, int]:
    """Recover unknown hidden phase h in 0..m-1 and exact quotient floor((n + h) / m)
    from a black-box ternary carry-defect callback Xi(u, v, w) = F(u) - F(v) + F(w) - F(u-v+w)
    with ZERO supplied anchor evaluations.
    """
    if type(m) is not int or m < 1 or type(n) is not int:
        raise ValueError("Require integer address n and positive integer modulus m")
    values = tuple(defect(j, 0, 1) for j in range(m))
    if any(type(v) is not int for v in values) or values[0] != 0:
        raise ValueError("Invalid canonical defect slice at j = 0")
    numerator = 1 + sum(values[1:])
    if numerator % m != 0:
        raise ValueError("Defect slice violates unit period-winding divisibility")
    first_val = numerator // m
    steps = tuple(first_val - v for v in values)
    if any(v not in (0, 1) for v in steps) or sum(steps) != 1:
        raise ValueError("Defect slice violates monotone unit-jump winding")
    h_rec = m - 1 - steps.index(1)
    fn_rec = lambda x: (x + h_rec) // m
    obs = defect(n, 0, 1)
    if type(obs) is not int or obs != fn_rec(n) + fn_rec(1) - fn_rec(n + 1):
        raise ValueError("Requested defect disagrees with recovered phase")
    return h_rec, fn_rec(n)


def phi_m_profile(m: int, z: int) -> Tuple[int, ...]:
    """Return unit-span carry profile Phi_m(z) = tuple(floor((z + h)/m) for h in 0..m-1)."""
    return tuple((z + h) // m for h in range(m))


def unblind_modular_factors_from_three_profiles(
    m: int,
    f_prod: Sequence[int],
    f_x_shift: Sequence[int],
    f_d_shift: Sequence[int],
) -> Tuple[int, int]:
    """3-profile modular factor inverse: given ONLY Phi_m(dx), Phi_m(d*((x+1) mod m)),
    and Phi_m(((d+1) mod m)*x), exploit the wrap-around seam drop -(m - 1) via
    J(t) = t (t >= 0) else -t/(m - 1) to invert BOTH individual factors (d, x) in 0..m-1.
    """
    if m < 2:
        raise ValueError("Modulus m >= 2 required for factor unblinding")
    if len(f_prod) != m or len(f_x_shift) != m or len(f_d_shift) != m:
        raise ValueError("Profile length mismatch")

    def seam_invert_j(inc: int) -> int:
        if inc >= 0:
            return inc
        if (-inc) % (m - 1) != 0:
            raise ValueError("Seam drop not divisible by m - 1")
        return (-inc) // (m - 1)

    s_base = sum(f_prod)
    u_inc = sum(f_x_shift) - s_base
    v_inc = sum(f_d_shift) - s_base
    d_rec = seam_invert_j(u_inc)
    x_rec = seam_invert_j(v_inc)
    if not (0 <= d_rec < m and 0 <= x_rec < m):
        raise ValueError("Recovered factor outside 0..m-1")
    if (
        tuple(f_prod) != phi_m_profile(m, d_rec * x_rec)
        or tuple(f_x_shift) != phi_m_profile(m, d_rec * ((x_rec + 1) % m))
        or tuple(f_d_shift) != phi_m_profile(m, ((d_rec + 1) % m) * x_rec)
    ):
        raise ValueError("Profiles fail joint compatibility regeneration")
    return d_rec, x_rec


def verify_section3_carry_defect_and_factor_unblinding() -> Dict[str, Any]:
    """Verify anchor-free phase/quotient recovery across all 2 <= m <= 19 and all phases h,
    explicit rejection of corrupted defect slices, and exhaustive 3-profile factor unblinding.
    """
    defect_queries = 0
    for m in range(2, 20):
        for h_true in range(m):
            f_true = lambda x, hh=h_true, mm=m: (x + hh) // mm
            xi_true = lambda u, v, w, ff=f_true: ff(u) - ff(v) + ff(w) - ff(u - v + w)
            # Adding any affine function alpha*u + beta leaves Xi identically unchanged:
            f_aff = lambda x, ff=f_true: ff(x) + 3 * x - 7
            xi_aff = lambda u, v, w, fa=f_aff: fa(u) - fa(v) + fa(w) - fa(u - v + w)
            for n_addr in (-23, -7, 0, 1, m, 37):
                assert xi_true(n_addr, 2, -5) in (-1, 0, 1)
                assert xi_true(n_addr, 2, -5) == xi_aff(n_addr, 2, -5)
                h_rec, q_rec = quotient_defect_return(n_addr, m, xi_true)
                assert h_rec == h_true and q_rec == f_true(n_addr)
                defect_queries += 1

    # Verify explicit rejection of corrupted / non-winding / non-monotone defect slices
    rejected_corruptions = 0
    for bad_cb in (
        lambda u, v, w: 1 if u == 0 else 0,                                  # violates Xi(0,0,1) == 0
        lambda u, v, w: 0,                                                   # sum = 1, violates m | (1 + sum)
        lambda u, v, w: (2 if u == 1 else (-2 if u == 2 else (4 if u == 3 else 0))),  # non-monotone steps
        lambda u, v, w: (-1 if u == 1 else (1 if u == 7 else 0)),            # query n=7 inconsistent with h
    ):
        try:
            quotient_defect_return(7, 5, bad_cb)
        except ValueError:
            rejected_corruptions += 1
    assert rejected_corruptions == 4

    # Exhaustive 3-profile factor unblinding across 2 <= m <= 16, all (d, x) in {1..m-1}^2
    factor_pairs_verified = 0
    wrap_seam_rescues = 0
    for m in range(2, 17):
        for d in range(1, m):
            for x in range(1, m):
                fp = phi_m_profile(m, d * x)
                fx = phi_m_profile(m, d * ((x + 1) % m))
                fd = phi_m_profile(m, ((d + 1) % m) * x)
                if x == m - 1 or d == m - 1:
                    # Naive forward difference sum(fx) - sum(fp) = -(m - 1)*d < 0 fails here
                    assert (sum(fx) - sum(fp) < 0) or (sum(fd) - sum(fp) < 0)
                    wrap_seam_rescues += 1
                assert unblind_modular_factors_from_three_profiles(m, fp, fx, fd) == (d, x)
                factor_pairs_verified += 1

    # Confirm 4-way product collision on m = 12 (2*6 == 3*4 == 4*3 == 6*2 == 12) all share Phi_12(12)
    colliding_4 = [(2, 6), (3, 4), (4, 3), (6, 2)]
    assert len({phi_m_profile(12, d * x) for d, x in colliding_4}) == 1
    assert [
        unblind_modular_factors_from_three_profiles(
            12,
            phi_m_profile(12, d * x),
            phi_m_profile(12, d * ((x + 1) % 12)),
            phi_m_profile(12, ((d + 1) % 12) * x),
        )
        for d, x in colliding_4
    ] == colliding_4

    return {
        "anchor_free_defect_queries_verified": defect_queries,
        "corrupted_defect_callbacks_rejected": rejected_corruptions,
        "modular_factor_pairs_unblinded": factor_pairs_verified,
        "wrap_around_seam_rescues": wrap_seam_rescues,
    }


# ---------------------------------------------------------------------------
# Section 4: Active Censored-Window Beta/Gamma Exponent Inversion via Jumps
# ---------------------------------------------------------------------------


def exact_censored_beta_window_obs(
    a_exp: Fraction,
    b_int: int,
    u_root: Fraction,
    v_root: Fraction,
    root_power_q: int,
    scale_c: Fraction,
) -> Dict[str, Fraction]:
    """Generate exact rational censored moments (Z_0, Z_1, Z_2) and endpoint densities
    (w(u), w(v)) on [u, v] = [u_root^q, v_root^q] for unnormalized w(x) = C * x^(a-1)*(1 - x)^(b-1),
    supporting both integer and rational exponents a = p / q (where q == root_power_q).
    """
    assert (a_exp * root_power_q).denominator == 1 and b_int >= 1
    p_num = int(a_exp * root_power_q)
    u_pt = u_root ** root_power_q
    v_pt = v_root ** root_power_q

    def x_pow_a_plus_k(r_base: Fraction, k_shift: int) -> Fraction:
        # (r^q)^(p/q + k) == r^(p + k*q) in exact Q
        return r_base ** (p_num + k_shift * root_power_q)

    w_u = scale_c * x_pow_a_plus_k(u_root, -1) * ((1 - u_pt) ** (b_int - 1))
    w_v = scale_c * x_pow_a_plus_k(v_root, -1) * ((1 - v_pt) ** (b_int - 1))

    def z_moment(j_ord: int) -> Fraction:
        acc = Fraction(0)
        for m_idx in range(b_int):
            c_bin = ((-1) ** m_idx) * math.comb(b_int - 1, m_idx)
            deg_q = a_exp + j_ord + m_idx
            acc += Fraction(c_bin) * (
                x_pow_a_plus_k(v_root, j_ord + m_idx) - x_pow_a_plus_k(u_root, j_ord + m_idx)
            ) / deg_q
        return scale_c * acc

    return {
        "u": u_pt,
        "v": v_pt,
        "w_u": w_u,
        "w_v": w_v,
        "Z0": z_moment(0),
        "Z1": z_moment(1),
        "Z2": z_moment(2),
    }


def _rational_root(value: Fraction, degree: int) -> Optional[Fraction]:
    """Test both parts of a positive reduced fraction without rounding."""
    parts = []
    for n in (value.numerator, value.denominator):
        lo, hi = 0, 1 << ((n.bit_length()+degree-1)//degree)
        while hi-lo > 1:
            mid = (lo+hi)//2
            if mid**degree <= n:
                lo = mid
            else:
                hi = mid
        if lo**degree != n:
            return None
        parts.append(lo)
    return Fraction(*parts)


def recover_beta_window(observed: Mapping[str, Fraction], *, max_height: int,
                        errors: int = 0) -> Optional[Dict[str, Any]]:
    """Recover (a,b,C) from any three correct fields or all five with one error.

    Endpoints u,v are trusted. Supply w_u,w_v,Z0,Z1,Z2 on one scale,
    omitting unknown fields. For a=p/q in lowest terms, search positive
    integers p,b with p+b <= max_height and rational q-th roots of u,v.
    None leaves the question open outside this search.

    Two different positive Beta densities can meet at most twice. The
    derivative of their log ratio has affine numerator. With both endpoints
    fixed, even one equal moment would contradict strict ordering inside.
    With one endpoint fixed and a sign change at t, two equal moments i<j
    would annihilate x^i (x^(j-i)-t^(j-i)), impossible by sign. With three
    moments use the product of x-t over all interior sign changes instead.
    Thus three agreements force identity, even among positive real shapes.
    Two repairs matching four of five would agree in at least three places.
    """
    if type(max_height) is not int or max_height < 2:
        raise ValueError("p and b are positive, so their sum starts at two")
    if type(errors) is not int or errors not in (0, 1):
        raise ValueError("allow zero or one incorrect reading")
    u, v = Fraction(observed["u"]), Fraction(observed["v"])
    if not 0 < u < v < 1:
        raise ValueError("require an ordered interior window")
    names = ("w_u", "w_v", "Z0", "Z1", "Z2")
    known = {k: Fraction(observed[k]) for k in names if observed.get(k) is not None}
    if len(known) < 3 + 2*errors:
        raise ValueError("need three trusted readings or five allowing one error")

    # Each root has denominator at least two. The endpoint denominators
    # bound q even when the allowed search height is small.
    roots = []
    for q in range(1, min(u.denominator, v.denominator).bit_length()):
        l, r = _rational_root(u,q), _rational_root(v,q)
        if l is not None and r is not None:
            roots.append((q,l,r))
    for height in range(2, max_height+1):
        for p in range(1, height):
            b = height-p
            for q, l, r in roots:
                if math.gcd(p,q) != 1:
                    continue
                a = Fraction(p,q)
                unit = exact_censored_beta_window_obs(a,b,l,r,q,Fraction(1))
                # Do not calibrate on a preferred field. It may be the error.
                scales = {k: value/unit[k] for k,value in known.items()}
                for scale in set(scales.values()):
                    wrong = tuple(k for k in known if scales[k] != scale)
                    if scale > 0 and len(wrong) <= errors:
                        return {"recovered_ab": (a,b), "scale": scale,
                                "readings": {k: scale*unit[k] for k in names},
                                "disagreements": wrong}
    return None


def invert_beta_exponents_from_censored_windows(
    win1: Mapping[str, Fraction],
    win2: Optional[Mapping[str, Fraction]] = None,
) -> Dict[str, Any]:
    """Recover (a, b) from one window with Z2, or two windows without Z2.

    Each window supplies (u_k, v_k, w(u_k), w(v_k), Z0_k, Z1_k) and gives
        Delta_k = v_k*(1 - v_k)*w(v_k) - u_k*(1 - u_k)*w(u_k) == Z0_k * a - Z1_k * (a + b),
    Dividing each equation by its positive mass gives
    Delta_k/Z0_k = a - (a+b)*(Z1_k/Z0_k). Each window may use its own
    positive scale consistently for densities and moments. With Z2 the
    same window also gives a second equation, even at equal means.
    Return the candidate under the Beta model. The equations alone
    cannot establish that an arbitrary density belongs to that model.
    """
    deltas: QVec = []
    mat: QMat = []
    rhs: QVec = []
    for w in ((win1,) if win2 is None else (win1, win2)):
        u, v = w["u"], w["v"]
        if w["Z0"] <= 0:
            raise ValueError("Each observed window must have positive mass")
        fu, fv = u*(1-u)*w["w_u"], v*(1-v)*w["w_v"]
        deltas.append(fv-fu)
        mat.append([w["Z0"], -w["Z1"]])
        rhs.append(fv-fu)
        if "Z2" in w:
            if w["Z0"]*w["Z2"] <= w["Z1"]**2:
                raise ValueError("One window needs positive variance")
            # Integrate (x F)' with F=x(1-x)w. The extra integral of F
            # is Z1-Z2. Use only endpoints at this window's scale.
            mat.append([w["Z1"], -w["Z2"]])
            rhs.append(v*fv-u*fu-w["Z1"]+w["Z2"])

    if len(mat) == 1:
        raise ValueError("One equation in the linear solve. Try recover_beta_window "
                         "on the original readings, or supply Z2 or another window.")
    m, n = mat[0]
    index = next((i for i, (x,y) in enumerate(mat) if m*y != n*x), None)
    if index is None:
        if rhs[0]*mat[1][0] != rhs[1]*m:
            raise ValueError("Equal window means have incompatible normalized boundary jumps")
        raise ValueError("Equal means and jumps leave only one independent equation "
                         "in the linear solve. Try recover_beta_window on either record.")
    a_rec, s_rec = solve_linear_q([mat[0],mat[index]], [rhs[0],rhs[index]])
    if any(x*a_rec+y*s_rec != z for (x,y),z in zip(mat,rhs)):
        raise ValueError("Boundary and moment equations disagree")
    b_rec = s_rec - a_rec
    if min(a_rec, b_rec) <= 0:
        raise ValueError("Expected positive Beta parameters")

    # Contrast: naive truncated Method-of-Moments on win1 ignoring boundary censoring
    comparison = None
    if "Z2" in win1:
        m1 = Fraction(win1["Z1"], win1["Z0"])
        m2 = Fraction(win1["Z2"], win1["Z0"])
        var_trunc = m2 - m1 * m1
        s_naive = (m1 * (1 - m1)) / var_trunc - 1
        comparison = (m1 * s_naive, (1 - m1) * s_naive)
    return {
        "recovered_ab": (a_rec, b_rec),
        "boundary_jumps": tuple(deltas),
        "naive_truncated_mom_ab": comparison,
    }


def verify_section4_censored_beta_inversion() -> Dict[str, Any]:
    """Verify 0-error rational recovery of unknown (a, b) across integer and half-integer
    exponents (independent of unknown normalizing constant C and transcendental Gamma),
    and quantify naive truncated Method-of-Moments failure.
    """
    cases_tested = 0
    sample_naive_err = 0.0

    # Each observation window uses its own internally consistent density scale.
    for a_i, b_i in ((2, 5), (3, 4), (5, 2), (4, 6)):
        w1 = exact_censored_beta_window_obs(Fraction(a_i), b_i, Fraction(1, 5), Fraction(3, 5), 1, Fraction(13, 7))
        w2 = exact_censored_beta_window_obs(Fraction(a_i), b_i, Fraction(2, 5), Fraction(4, 5), 1, Fraction(19, 11))
        inv = invert_beta_exponents_from_censored_windows(w1, w2)
        assert inv["recovered_ab"] == (Fraction(a_i), Fraction(b_i))
        boundary_only = [{k: v for k, v in w.items() if k != "Z2"} for w in (w1, w2)]
        six = invert_beta_exponents_from_censored_windows(*boundary_only)
        if (six["recovered_ab"] != (a_i, b_i) or six["boundary_jumps"] != inv["boundary_jumps"]
                or six["naive_truncated_mom_ab"] is not None):
            raise RuntimeError("Boundary recovery depended on an optional second moment")
        na, nb = inv["naive_truncated_mom_ab"]
        for single in (w1, w2):
            if invert_beta_exponents_from_censored_windows(single)["recovered_ab"] != (a_i,b_i):
                raise RuntimeError("One window lost its second-moment equation")
        err_l1 = abs(na - a_i) + abs(nb - b_i)
        assert err_l1 > 10.0  # Truncated MoM without boundary jumps misses by > 10.0
        if (a_i, b_i) == (2, 5):
            sample_naive_err = str(err_l1)
        cases_tested += 1

    # Half-integer & third-integer exponents (where B(a, b) involves sqrt(pi) / transcendental Gamma,
    # yet Stein boundary-jump inversion recovers exact (a, b) over Q with 0 error):
    for a_frac, b_i, q_pow in (
        (Fraction(3, 2), 3, 2),
        (Fraction(5, 2), 2, 2),
        (Fraction(4, 3), 3, 3),
    ):
        w1_f = exact_censored_beta_window_obs(a_frac, b_i, Fraction(1, 4), Fraction(1, 2), q_pow, Fraction(19, 11))
        w2_f = exact_censored_beta_window_obs(a_frac, b_i, Fraction(1, 3), Fraction(3, 4), q_pow, Fraction(19, 11))
        inv_f = invert_beta_exponents_from_censored_windows(w1_f, w2_f)
        assert inv_f["recovered_ab"] == (a_frac, Fraction(b_i))
        assert invert_beta_exponents_from_censored_windows(w1_f)["recovered_ab"] == inv_f["recovered_ab"]
        cases_tested += 1

    # Distinct windows of a uniform density can have the same conditional mean.
    left = exact_censored_beta_window_obs(Fraction(1), 1, Fraction(1, 4), Fraction(3, 4), 1, Fraction(3))
    right = exact_censored_beta_window_obs(Fraction(1), 1, Fraction(1, 3), Fraction(2, 3), 1, Fraction(5))
    assert invert_beta_exponents_from_censored_windows(left)["recovered_ab"] == (1,1)
    assert invert_beta_exponents_from_censored_windows(left,right)["recovered_ab"] == (1,1)
    # Same endpoint densities, same conditional mean. Independent
    # rescaling of the integrals would even erase the mass difference.
    rival = exact_censored_beta_window_obs(Fraction(2),2,Fraction(1,4),Fraction(3,4),1,Fraction(16))
    assert rival["w_u"] == rival["w_v"] == left["w_u"] == left["w_v"] == 3
    assert rival["Z0"] == Fraction(11,6) and left["Z0"] == Fraction(3,2)
    assert all(rival[k]*Fraction(9,11) == left[k] for k in ("Z0","Z1"))
    three = {k:left[k] for k in ("u","v","w_u","w_v","Z0")}
    assert recover_beta_window(three,max_height=2)["scale"] == 3
    bad = dict(left, Z0=left["Z0"]+Fraction(1,10**120))
    fixed = recover_beta_window(bad,errors=1,max_height=2)
    assert fixed["disagreements"] == ("Z0",) and fixed["readings"]["Z0"] == left["Z0"]
    assert recover_beta_window(rival,max_height=3) is None
    assert recover_beta_window(rival,max_height=4)["recovered_ab"] == (2,2)
    without = [{k:v for k,v in w.items() if k != "Z2"} for w in (left,right)]
    for first, second, reason in (
        (*without, "one independent equation"),
        (without[0], dict(without[1], w_v=right["w_v"] + 1), "incompatible normalized boundary jumps"),
        (left, dict(right,Z2=right["Z2"]+Fraction(1,1000)), "equations disagree"),
    ):
        try:
            invert_beta_exponents_from_censored_windows(first, second)
        except ValueError as exc:
            if reason not in str(exc):
                raise
        else:
            raise RuntimeError("Equal window means yielded a unique exponent pair")
    return {
        "censored_beta_laws_inverted_exact": cases_tested,
        "fractional_gamma_exponents_recovered": ["(3/2, 3)", "(5/2, 2)", "(4/3, 3)"],
        "stein_rational_parameter_error": 0,
        "naive_truncated_mom_l1_error_a2_b5": sample_naive_err,
    }


def run_all_verifications() -> Dict[str, Any]:
    """Execute all four active-residual verification suites."""
    sec1 = verify_section1_confluent_pole_inversion_and_em9a()
    sec2 = verify_section2_cyclotomic_l5_u24_and_l6()
    sec3 = verify_section3_carry_defect_and_factor_unblinding()
    sec4 = verify_section4_censored_beta_inversion()
    return {
        "demonstrator": "coalescing_nodes_divided_differences",
        "section1_confluent_pole_inversion_and_em9a": sec1,
        "section2_cyclotomic_l5_u24_and_l6": sec2,
        "section3_carry_defect_and_factor_unblinding": sec3,
        "section4_censored_beta_inversion": sec4,
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify confluent Cauchy-Jacobi pole inversion, coupled-reader displacement, cyclotomic classifier, carry-defect inverses, and censored Beta inversion."
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON verification summary.")
    args = parser.parse_args(argv)

    results = run_all_verifications()
    if args.json:
        print(json.dumps(results, indent=2))
        return 0

    s1 = results["section1_confluent_pole_inversion_and_em9a"]
    s2 = results["section2_cyclotomic_l5_u24_and_l6"]
    s3 = results["section3_carry_defect_and_factor_unblinding"]
    s4 = results["section4_censored_beta_inversion"]

    print("CONFLUENT CAUCHY-JACOBI POLES, CYCLOTOMIC CLASSIFIER, CARRY INVERSE & CENSORED BETA")
    print("=" * 84)
    print(
        f"1. Cauchy-Jacobi jet pole & contact     : poles={s1['recovered_simple_poles']} & mult={s1['recovered_double_pole']} "
        f"(poly err {s1['poly_newton_error_at_2_999']} -> 0); coupled shift={s1['em9a_frozen_vs_retained_shift']}"
    )
    print(f"   Positive Stieltjes support          : {s1['positive_stieltjes_support_cases']} recovery cases")
    print(f"   At x=1 the coefficients (386,-90,22,-6) require mass at least "
          f"{s1['minimum_mass_for_four_coefficients']}. Equality fixes both atoms.")
    print(
        f"2. Cyclotomic Q_n (n=1..120, 210)       : {s2['binary_q_count_1_to_120']} binary, Q_n=X unique at n={s2['unique_q_equals_x_index']}, "
        f"Brocard-Ramanujan={s2['brocard_ramanujan_solutions_r_le_25']}"
    )
    print(
        f"3. Anchor-free Xi & 3-profile inverse   : {s3['anchor_free_defect_queries_verified']} anchor-free queries, "
        f"{s3['modular_factor_pairs_unblinded']} (d,x) pairs ({s3['wrap_around_seam_rescues']} seam wraps)"
    )
    print(
        f"4. Censored Beta Stein jump inversion    : {s4['censored_beta_laws_inverted_exact']} laws (incl {s4['fractional_gamma_exponents_recovered']}) "
        f"at 0 error vs naive MoM err {s4['naive_truncated_mom_l1_error_a2_b5']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
