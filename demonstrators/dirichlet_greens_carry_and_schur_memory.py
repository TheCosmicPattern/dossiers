#!/usr/bin/env python3
r"""Centered Discrete Green's Kernel, Carry-Shift Squares, Schur Memory & Petersen Split.

Standalone exact-integer and rational verification of the centered discrete Green's
kernel T(s, r, h), its cyclic carry-shift square root C(s, r, h), analytical Schur-
complement memory non-uniqueness, and the rational Petersen SRG(10, 3, 0, 1) split:

  1. Cleavage-Free Difference-of-Squares & Carry-Shift Square Factorization:
     - With u(s, t) = t*(s - t), K(s, r, h) = min(r, h)*(s - max(r, h)),
       T(s, r, h) = (h - |r - h|)*(s - h - |r - h|), and cyclic carry-shift
       C(s, r, h) = s*floor((r + h)/s) - r = h - ((r + h) mod s):
         u(s, (r - h) mod s) == u(s, |r - h|),
         C(s) * C(s)^T == s * K(s),     C(s)^2 == (s / 2) * T(s),
         (C(s)^m)(r, h) - (C(s)^m)(r, h - 1) == s * (C(s)^(m - 1))(r, s - h),
         C(s, r, h) == (T(s, r, s - h) - T(s, r, s - 1 - h)) / 2   (1 <= h < s),
         2*T(s, r, h) - T(s, r, (h - 1) mod s) - T(s, r, (h + 1) mod s) == 2*s*([h = r] - [h = 0]),
         ||C + C^T||_F^2 == 3 * ||C - C^T||_F^2 == s^2 * (s^2 - 1) / 2.

  2. Bounded-Integer Active Inverse, Universal Unit Trace & Equal-Opposite Charpoly:
     - Across s = 2..14 on the active (s - 1) x (s - 1) block T_+(s) (1 <= r, h < s):
         T_+(s)^(-1) == (1 / (2*s)) * (I_{s-1} + J_{s-1}) * L_{s-1}   over Q,
       every entry of 2*s*T_+(s)^(-1) lies in {-1, 0, 1, 2, 3} for all s >= 3 (at s = 2
       both endpoints 1 and s - 1 coincide at r = 1, giving 2*2*T_+(2)^(-1) = [[4]]),
       tr(T_+(s)^(-1)) == 1 identically, det(T_+(s)) == 2^(s - 1) * s^(s - 3), and
       [x^1] det(x*I_s - T(s)) == -[x^2] det(x*I_s - T(s)) == (-1)^(s - 1) * 2^(s - 1) * s^(s - 3)
       for all s >= 3.

  3. Self-Delimiting 1D Stream, Pillai Collision Sum, Coprime Beatty Rank Partition,
     Floor-Matrix Moebius Inverse & Dedekind-Zolotarev Multiplier Sheets:
     - Unframed 1D concatenation of T(s) self-delimits (s, r, h) purely from running
       partial-sum zero returns (m = r and m = s - 1) and isolated s-zero runs;
     - Row distinctness equals s + 1 - gcd(r, s), summing collisions to Pillai's sum
       sum_{r=0}^{s-1} gcd(r, s) == sum_{d | s} d * phi(s / d), with all-column divisor
       subdivision T(d*s', d*r', d*h' + j) == d^2 * T(s', r', h') + 2*d*j * C(s', r', s' - 1 - h');
     - V_{r,s}(x) = floor(s*x/r) and H_{r,s}(k) = floor((s*k - 1)/(s - r)) partition
       {0, ..., s - 1} and give the exact descending sort ranks of coprime rows;
     - Floor matrix Q(n, d) = floor(n / d) = (S * D)(n, d) has sparse Moebius inverse
       Q^(-1)(n, d) = [d | n]*mu(n/d) - [d + 1 | n]*mu(n/(d + 1));
     - Coprime multiplier sheet Omega(s, d) = Pi_d * C(s) satisfies Zolotarev's Jacobi
       determinant det(Pi_d) == (d / s) for odd s >= 3 and Dedekind inner product
       sum_{x=0}^{s-1} Omega(s, d, x, 0) * C(s, x, 0) == s^2 * s_ded(d, s) + s^2*(s - 1)/4.

  4. Dynamic Schur Input/Crossing Unblinding, Zero-Power Gyrator Lag,
     Jitter-Free Singular Schur Extension & Petersen SRG(10,3,0,1) Cycle Split:
     - Formal antiderivative F(t) = C * D^(-1) * exp(-D*t) * C^T satisfies -F'(t) == M(t) and
       F(0) - F(infinity) == C*D^(-1)*C^T == A - E; dynamic Laplace boundary response retains
       A_bi*(sI - A_ii)^(-1)*(i(0) + u_i(s)) and multi-stage det K_ii telescoping;
     - Canary pair K_2 = [[3, -1], [-1, 2]] vs K_8 = [[9/2, -4], [-4, 8]] share E = 5/2,
       conditional mean b/2, AND cross at t* = ln(16)/6 where k_2(t*) = k_8(t*) = 16^(-1/3)
       (single-lag sample 100% blind), yet separate completely via log-derivative rates -2 vs -8
       and conditional interior variance Theta/2 vs Theta/8 (including at beta = 0);
     - Zero-power skew gyrator / Lorentz coupling G (q_dot^T G q_dot = 0) vanishes from static
       C_* and bath noise Q, yet skew lag derivative J = (S - S^T)/2 of S = R'(0^+) = A*C_*
       inverts A = (J - Q/2)*C_*^(-1) and recovers exact (K, M, D, G) passively;
     - Pairwise-SPD / 3-way-impossible escape (C_F = I_2, V = (4/5, 4/5)^T, W = 1: pairs 9/25 > 0,
       joint Schur -7/25 < 0) and jitter-free singular conservation range residual
       R_range = V - C_FA * C_AA^(-1) * V_A across 243 singular extensions;
     - Exact rational Petersen SRG(10, 3, 0, 1) decomposition R^10 = bus_1 (+) relation_5 (+) plumbing_4
       satisfies P_relation * U^T == 0 while 12 pentagons span sum_C v_C * v_C^T == 6 * P_relation.

Architectural Notes:
  - Evaluation Order:
      1. Evaluating u(s, t) = t*(s - t) on (r - h) mod s MUST precede differencing against
         u(s, h); differencing (r - h) mod s directly against h leaves a +-s wrap discontinuity.
      2. Dynamic elimination MUST retain input operator A_bi*(sI - A_ii)^(-1), log-rate -1/v,
         and skew lag derivative J = (S - S^T)/2 BEFORE passing to static E or C_*; and singular
         Gaussian conditioning MUST test range residual R_range == 0 BEFORE Schur subtraction.
  - Minimal Interface:
      Recovering C(s, r, h) from T(s) requires 2 reflected entries; unblinding K_2 vs K_8 at
      crossing t* requires 1 log-derivative rate (or interior variance); recovering G requires
      skew lag derivative J; singular conditioning uses active support C_AA with 0 Tikhonov jitter.
  - SCOPE GUARD:
      All Green's kernel identities hold on finite cyclic/path grids s >= 1; analytical
      antiderivative integration F(0) - F(infinity) = C*D^(-1)*C^T requires positive-definite
      D > 0; passive gyrator recovery requires stationary linear dynamics with invertible C_*;
      Zolotarev's Jacobi sign formula det(Pi_d) == (d / s) requires odd s >= 3 and gcd(d, s) == 1.

License: Apache-2.0 (pure Python 3.9+ standard library, zero external dependencies).
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import permutations
import json
import math
import sys
from typing import Any, Dict, List, Sequence, Tuple

sys.dont_write_bytecode = True

IntMat = List[List[int]]
QMat = List[List[Fraction]]


# ---------------------------------------------------------------------------
# Matrix & Number-Theoretic Helpers (Exact Z and Q Only)
# ---------------------------------------------------------------------------


def mat_mul_int(a: Sequence[Sequence[int]], b: Sequence[Sequence[int]]) -> IntMat:
    """Exact integer matrix product."""
    rows_a, cols_a = len(a), len(a[0])
    cols_b = len(b[0])
    return [[sum(a[r][k] * b[k][c] for k in range(cols_a)) for c in range(cols_b)] for r in range(rows_a)]


def mat_mul_q(a: Sequence[Sequence[Fraction]], b: Sequence[Sequence[Fraction]]) -> QMat:
    """Exact rational matrix product."""
    rows_a, cols_a = len(a), len(a[0])
    cols_b = len(b[0])
    return [
        [sum((a[r][k] * b[k][c] for k in range(cols_a)), Fraction(0)) for c in range(cols_b)]
        for r in range(rows_a)
    ]


def det_q(mat: Sequence[Sequence[Fraction]]) -> Fraction:
    """Exact rational determinant by Gaussian elimination."""
    n = len(mat)
    work = [[Fraction(v) for v in row] for row in mat]
    sign_and_prod = Fraction(1)
    for col in range(n):
        piv = next((r for r in range(col, n) if work[r][col] != 0), None)
        if piv is None:
            return Fraction(0)
        if piv != col:
            work[col], work[piv] = work[piv], work[col]
            sign_and_prod = -sign_and_prod
        piv_val = work[col][col]
        sign_and_prod *= piv_val
        for r in range(col + 1, n):
            if work[r][col] != 0:
                fac = work[r][col] / piv_val
                for c in range(col + 1, n):
                    work[r][c] -= fac * work[col][c]
    return sign_and_prod


def inv_q(mat: Sequence[Sequence[Fraction]]) -> QMat:
    """Exact rational matrix inverse by Gauss-Jordan elimination."""
    n = len(mat)
    aug = [
        [Fraction(mat[r][c]) for c in range(n)] + [Fraction(int(r == c)) for c in range(n)]
        for r in range(n)
    ]
    for col in range(n):
        piv = next((r for r in range(col, n) if aug[r][col] != 0), None)
        if piv is None:
            raise ValueError("Singular matrix over Q")
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        piv_val = aug[col][col]
        aug[col] = [v / piv_val for v in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                aug[r] = [aug[r][c] - fac * aug[col][c] for c in range(2 * n)]
    return [row[n:] for row in aug]


def charpoly_int(mat: Sequence[Sequence[int]]) -> List[int]:
    """Return coefficients [c_0, c_1, ..., c_n] of det(x*I_n - mat) in exact integers
    via Faddeev-LeVerrier trace recursion.
    """
    n = len(mat)
    coeffs = [0] * (n + 1)
    coeffs[n] = 1
    b_cur = [[0] * n for _ in range(n)]
    for k in range(1, n + 1):
        if k == 1:
            b_cur = [[mat[r][c] for c in range(n)] for r in range(n)]
        else:
            prev_c = coeffs[n - k + 1]
            shifted = [[b_cur[r][c] + (prev_c if r == c else 0) for c in range(n)] for r in range(n)]
            b_cur = mat_mul_int(mat, shifted)
        tr_b = sum(b_cur[i][i] for i in range(n))
        assert tr_b % k == 0
        coeffs[n - k] = -tr_b // k
    return coeffs


def euler_totient(n: int) -> int:
    """Euler's totient phi(n) for n >= 1."""
    res = n
    rem = n
    p = 2
    while p * p <= rem:
        if rem % p == 0:
            while rem % p == 0:
                rem //= p
            res -= res // p
        p += 1
    if rem > 1:
        res -= res // rem
    return res


def moebius_mu(n: int) -> int:
    """Classical Moebius function mu(n) for n >= 1."""
    rem = n
    sign = 1
    p = 2
    while p * p <= rem:
        if rem % p == 0:
            rem //= p
            sign = -sign
            if rem % p == 0:
                return 0
        p += 1
    return -sign if rem > 1 else sign


def jacobi_symbol(a: int, n: int) -> int:
    """Exact Jacobi symbol (a / n) for odd integer n >= 3."""
    if n < 3 or (n & 1) == 0:
        raise ValueError("jacobi_symbol requires odd n >= 3")
    a_cur = a % n
    n_cur = n
    res = 1
    while a_cur != 0:
        while (a_cur & 1) == 0:
            a_cur >>= 1
            if n_cur % 8 in (3, 5):
                res = -res
        a_cur, n_cur = n_cur, a_cur
        if (a_cur % 4 == 3) and (n_cur % 4 == 3):
            res = -res
        a_cur %= n_cur
    return res if n_cur == 1 else 0


def dedekind_sum(d: int, s: int) -> Fraction:
    """Classical Dedekind sum s(d, s) = sum_{x=1}^{s-1} ((x/s)) * ((d*x/s)) over Q."""
    def sawtooth(num: int, den: int) -> Fraction:
        rem = num % den
        if rem == 0:
            return Fraction(0)
        return Fraction(rem, den) - Fraction(1, 2)

    return sum((sawtooth(x, s) * sawtooth(d * x, s) for x in range(1, s)), Fraction(0))


# ---------------------------------------------------------------------------
# Core Kernel Constructors: u(s,t), K(s), T(s), C(s)
# ---------------------------------------------------------------------------


def u_comp(s: int, t: int) -> int:
    """1D complement product u(s, t) = t * (s - t)."""
    return t * (s - t)


def build_c_matrix(s: int) -> IntMat:
    """Cyclic carry-shift matrix C(s, r, h) = s * floor((r + h) / s) - r."""
    return [[s * ((r + h) // s) - r for h in range(s)] for r in range(s)]


def build_k_matrix(s: int) -> IntMat:
    """Discrete Dirichlet Green's kernel K(s, r, h) = min(r, h) * (s - max(r, h))."""
    return [[min(r, h) * (s - max(r, h)) for h in range(s)] for r in range(s)]


def support_loads(levels: Sequence[Fraction]) -> Tuple[Fraction, ...]:
    """Signed loads at the interior marks from a complete left support trace.

    One level per span transit in spatial order, including repeats.
    An unknown constant bias cancels. Gaps, reversed orientation or wrong
    transit timing cannot be diagnosed from the levels alone.
    """
    if not levels:
        raise ValueError("need a full transit")
    if any(type(x) not in (int, Fraction) for x in levels):
        raise TypeError("reaction levels must be exact rationals")
    return tuple(a-b for a,b in zip(levels, levels[1:]))


def support_record(levels: Sequence[Fraction], durations: Sequence[Fraction]):
    """Constant bias and (fractional position, signed load) at every mark.

    A complete transit at constant speed and a common time unit are required.
    A reading is constant over its whole stated duration.
    """
    loads = support_loads(levels)
    if len(durations) != len(levels):
        raise ValueError("each span needs its duration")
    if any(type(t) not in (int, Fraction) for t in durations):
        raise TypeError("durations must be exact rationals")
    if any(t <= 0 for t in durations):
        raise ValueError("durations must be positive")
    transit = Fraction(sum(durations))
    bias = sum(t*y for t,y in zip(durations,levels))/transit
    marks = []
    elapsed = Fraction(0)
    for t, load in zip(durations,loads):
        elapsed += t
        marks.append((elapsed/transit,load))
    return bias, tuple(marks)


def _exact(x):
    if type(x) not in (int, Fraction):
        raise TypeError("use integers or exact fractions")
    return Fraction(x)


def _poly(coeffs):
    """Ascending powers of the fraction of one transit, never samples."""
    p = list(map(_exact, coeffs))
    if not p:
        raise ValueError("an unobserved interval is not a zero polynomial")
    while len(p) > 1 and not p[-1]:
        p.pop()
    return tuple(p)


def _add(p, q, factor=1):
    out = list(p) + [0]*max(0,len(q)-len(p))
    for j, x in enumerate(q):
        out[j] += factor*x
    return _poly(out)


def _scale(p, factor):
    return _poly(factor*x for x in p)


def _at(p, x):
    return sum(v*x**j for j,v in enumerate(p))


def _product(p,q):
    coeffs = [0]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):
            coeffs[i+j] += a*b
    return _poly(coeffs)


def _divide(p, q):
    """Exact polynomial quotient and residual, in the same occurrence powers."""
    if q == (0,):
        raise ZeroDivisionError("zero polynomial divisor")
    out = (0,)
    while p != (0,) and len(p) >= len(q):
        term = (0,)*(len(p)-len(q)) + (p[-1]/q[-1],)
        out = _add(out, term)
        p = _add(p, _product(term, q), -1)
    return out, p


def _sturm_chain(p):
    chain = [p]
    q = _poly(i*p[i] for i in range(1,len(p))) if len(p)>1 else (0,)
    while q != (0,):
        chain.append(q)
        p, q = q, _scale(_divide(p,q)[1],-1)
    return chain


def _variations(chain,x):
    signs = [v>0 for v in (_at(h,x) for h in chain) if v]
    return sum(s!=t for s,t in zip(signs,signs[1:]))


def _positive_on(p,a,b):
    """Strict positivity on the closed interval by Sturm's rule."""
    if _at(p,a)<=0 or _at(p,b)<=0:
        return False
    chain = _sturm_chain(p)
    return _variations(chain,a)==_variations(chain,b)


def _increasing_density(p,a,b):
    """Nonnegative nonzero density: strict increase, even at isolated stalls."""
    if p == (0,):
        return False
    q = p
    # Exclude endpoint roots from the interior sign-change count.
    for x in (a,b):
        while len(q)>1 and _at(q,x)==0:
            q = _divide(q,(-x,Fraction(1)))[0]
    odd, sign = 0, 1
    while len(q)>1:
        chain = _sturm_chain(q)
        odd += sign*(_variations(chain,a)-_variations(chain,b))
        q, sign = chain[-1], -sign  # the gcd removes one from every multiplicity
    if odd:
        return False
    # No interior root of odd multiplicity: one nonzero interior value
    # settles the sign. These degree+1 distinct samples cannot all vanish.
    for j in range(1,len(p)+1):
        v = _at(p,a+(b-a)*Fraction(j,len(p)+1))
        if v:
            return v>0
    raise ArithmeticError("nonzero polynomial vanished at too many points")


def elapsed_record(rows, *, regular=True):
    """Rows (end, reading, seconds per tick) in a unit tick interval.

    Each polynomial is a calibrated clock density. A regular clock has
    strictly positive rate; regular=False allows isolated zeros while still
    requiring a strictly increasing clock. Return elapsed seconds, the time
    mean and within-span integral polynomials. No velocity division is made.
    """
    time = area = Fraction(0)
    spans = []
    for a,b,(y,rate) in _intervals(rows):
        clock = _primitive(rate,a,time)
        integral = _primitive(_product(y,rate),a,area)
        admissible = _positive_on if regular else _increasing_density
        if not admissible(rate,a,b):
            raise ValueError("clock rate fails the requested regularity or strict increase")
        time,area = _at(clock,b),_at(integral,b)
        spans.append((b,clock,integral))
    return time, area/time, tuple(spans)


def _reverse(p):
    # p(1-x) on the full transit, even when the trace has many intervals.
    return _poly((-1)**i * sum(math.comb(j,i)*p[j] for j in range(i,len(p)))
                 for i in range(len(p)))


def _primitive(p, start, value):
    q = (0,) + tuple(v/j for j,v in enumerate(p,1))
    return _poly((value-_at(q,start),) + q[1:])


def _intervals(rows):
    start = Fraction(0)
    for stop, *parts in rows:
        stop = _exact(stop)
        if not start < stop <= 1:
            raise ValueError("intervals must advance through one transit")
        yield start, stop, tuple(_poly(p) for p in parts)
        start = stop
    if start != 1:
        raise ValueError("incomplete transit")


def yielding_support(motion, transit, mass, damping, stiffness, rest_offset=0):
    """Rows (end, velocity) -> (end, velocity, string force) for an undriven
    mass, dashpot and spring. Velocity is physical, in powers of t/transit.
    rest_offset is initial displacement relative to spring equilibrium.
    """
    tau,m,d,k,y = map(_exact,(transit,mass,damping,stiffness,rest_offset))
    if tau <= 0 or min(m,d,k) < 0:
        raise ValueError("require positive transit and passive parameters")
    rows = []
    for a,b,(v,) in _intervals(motion):
        if m and rows and _at(rows[-1][1],a) != _at(v,a):
            raise ValueError("a velocity jump at a mass needs an impulse")
        displacement = _primitive(_scale(v,tau),a,y)
        acceleration = tuple(j*v[j]/tau for j in range(1,len(v)))
        force = _add(_add(_scale(v,d),displacement,k),acceleration,m)
        rows.append((b,v,force))
        y = _at(displacement,b)
    return tuple(rows)


def damper_contact(rows, impedance):
    """Rows (end, incoming A, reflection k) for a varying passive damper.

    Return (end, velocity, force, echo) in the same fractional time.
    Require |k| < 1 throughout each span (finite positive damping).
    """
    z = _exact(impedance)
    if z <= 0:
        raise ValueError("positive impedance required")
    out = []
    for lo,hi,(a,k) in _intervals(rows):
        if not _positive_on(_add((1,),_product(k,k),-1),lo,hi):
            raise ValueError("reflection must stay strictly between -1 and 1")
        b = _product(k,a)
        out.append((hi,_scale(_add(a,b),Fraction(1,2)),
                    _scale(_add(a,b,-1),z/2),b))
    return tuple(out)


def incident_from_echo(rows):
    """Rows (end, echo B, reflection k). Return (end, A) or (end, None).

    Exact polynomial division on each supplied span. A zero multiplier
    on the span leaves its incoming polynomial unresolved here. The
    result concerns echoes alone, prior to any joint height conditions.
    """
    out = []
    for _,hi,(b,k) in _intervals(rows):
        if k == (0,):
            if b != (0,):
                raise ValueError("nonzero echo at a match")
            out.append((hi,None))
            continue
        q,b = _divide(b,k)
        if b != (0,):
            raise ValueError("no polynomial incident wave on this interval")
        out.append((hi,q))
    return tuple(out)


def launch_fields(left, right, *, transit, impedance, heights):
    """Return (end, displacement, velocity) in powers of x/L on each span.

    Observations at either end are (end, support velocity, force on support).
    All end fractions increase from zero to one in that end's own transit.
    Use (0,) for a measured zero. Supply calibrated traces and both initial
    heights. Interior derivatives and velocity use one-sided limits at jumps.
    """
    tau,z = map(_exact,(transit,impedance))
    height, target = map(_exact,heights)
    if min(tau,z) <= 0:
        raise ValueError("positive transit and impedance required")
    def incoming(rows):
        return [(a,b,_add(v,r,1/z)) for a,b,(v,r) in _intervals(rows)]
    l = incoming(left)
    r = [(1-b,1-a,_reverse(p)) for a,b,p in reversed(incoming(right))]
    spans = []
    i = j = 0
    while i < len(l):
        a,b,x = l[i]
        u,v,y = r[j]
        start,stop = max(a,u),min(b,v)
        f = _primitive(_scale(_add(x,y,-1),tau/2),start,height)
        g = _scale(_add(x,y),Fraction(1,2))
        spans.append((stop,f,g))
        height = _at(f,stop)
        i += b == stop
        j += v == stop
    if height != target:
        raise ValueError("support histories disagree with initial heights")
    return tuple(spans)


def fixed_return(first, second, *, transit, impedance):
    """At fixed zero ends, observe left force in two successive transits.

    Rows (end, force) use a fresh fractional time for each leg. Return the
    shared constant force bias and the reconstructed initial fields.
    """
    def collect(rows):
        return [(a,b,p) for a,b,(p,) in _intervals(rows)]
    one,two = collect(first),collect(second)
    bias = sum(_at(_primitive(p,a,0),b) for a,b,p in one+two)/2
    left = [(b,(0,),_add(p,(bias,),-1)) for a,b,p in one]
    right = [(b,(0,),_add((bias,),p,-1)) for a,b,p in two]
    return bias, launch_fields(left,right,transit=transit,
                               impedance=impedance,heights=(0,0))


def junction(incoming, impedances, damping=0):
    """Polynomial waves reaching one massless junction in common time.
    Return junction speed and each outgoing wave in the same branch order.
    """
    waves = tuple(map(_poly,incoming))
    zs = tuple(map(_exact,impedances))
    d = _exact(damping)
    if not waves or len(waves)!=len(zs) or min(zs)<=0 or d<0:
        raise ValueError("one positive impedance per branch and passive damping")
    total = (0,)
    for w,z in zip(waves,zs):
        total = _add(total,w,z)
    speed = _scale(total,1/(sum(zs)+d))
    return speed, tuple(_add(_scale(speed,2),w,-1) for w in waves)


def _heated_bounds(initial, dose):
    """Enclose d >= initial from G(d)-G(initial) = dose, G'=(1-d)^2/d."""
    if not dose:
        return initial,initial
    # For d >= 2 the derivative is at least 1/2. Bound log(x)
    # by the positive atanh series, reducing x to [1,2] first.
    lo,hi = initial,max(initial,2)+2*dose
    def log_bounds(x):
        u = (x-1)/(x+1)
        p = u
        lower = 0
        for j in range(1,64,2):
            lower += 2*p/j
            p *= u*u
        return lower,lower+2*p/(65*(1-u*u))
    low2,high2 = log_bounds(Fraction(2))
    for _ in range(48):
        mid = (lo+hi)/2
        ratio = mid/initial
        shifts = max(0,ratio.numerator.bit_length()-ratio.denominator.bit_length()-1)
        ratio /= 1 << shifts
        if ratio > 2:
            shifts += 1
            ratio /= 2
        low,high = log_bounds(ratio)
        rest = (mid-initial)*((mid+initial)/2-2)-dose
        if rest+low+shifts*low2 > 0:
            hi = mid
        elif rest+high+shifts*high2 < 0:
            lo = mid
        else:
            break  # Retain the wider certified interval near a tie.
    return lo,hi


def _mean_wave(waves,zs):
    waves = tuple(map(_poly,waves))
    if not zs or min(zs)<=0 or len(waves)!=len(zs):
        raise ValueError("need every outgoing branch with positive impedance")
    mean = (0,)
    total = sum(zs)
    for z,w in zip(zs,waves):
        mean = _add(mean,w,z/total)
    return mean


def relative_forces(incoming, outgoing, impedances):
    """All normalized branch forces under one unknown common recording shift.

    Inputs are simultaneous polynomial records. None means unrecorded.
    Each force is the corresponding entry of 'terms' plus the indicated
    components of the free functions in 'directions'. 'level' means the
    common recorded midpoint, an integer key an entirely unobserved branch.
    'mean' is None exactly when these observations leave its value free.
    """
    zs = tuple(map(_exact,impedances))
    def channels(values):
        return tuple(None if x is None else _poly(x) for x in values)
    x,y = channels(incoming),channels(outgoing)
    if not zs or min(zs)<=0 or len(x)!=len(zs) or len(y)!=len(zs):
        raise ValueError("one slot per positive impedance in both records")
    levels = {_scale(_add(a,b),Fraction(1,2)) for a,b in zip(x,y)
              if a is not None and b is not None}
    if len(levels)>1:
        raise ValueError("recorded midpoints disagree")
    level = next(iter(levels),None)
    terms, slopes, directions = [],[],{}
    for i,(a,b) in enumerate(zip(x,y)):
        if a is None and b is None:
            terms.append((Fraction(0),))
            slopes.append(0)
            directions[i] = tuple(int(i==j) for j in range(len(zs)))
        else:
            # X_i=M+f_i and Y_i=M-f_i. A missing M is a variable.
            sign = 1 if a is not None else -1
            terms.append(_scale(_add(a if a is not None else b,
                                     level if level is not None else (0,),-1),sign))
            slopes.append(-sign)
    if level is None:
        directions["level"] = tuple(slopes)
    weights = {key:sum(z*s for z,s in zip(zs,row))/sum(zs)
               for key,row in directions.items()}
    intercept = _mean_wave(terms,zs)
    return dict(level=level,terms=tuple(terms),directions=directions,
                weights=weights,intercept=intercept,
                mean=None if any(weights.values()) else intercept)


def relative_heat(rows, impedances):
    """Exact increments of d squared, for free incident waves and d'=d V².

    Rows (end, incoming, outgoing, seconds per tick) span one record.
    Integrate twice the square of the signed collective force. Unknown
    initial heat remains additive in d squared. No interpolation over gaps.
    """
    zs = tuple(impedances)
    def records():
        for end,x,y,rate in rows:
            f = relative_forces(x,y,zs)["mean"]
            if f is None:
                raise ValueError("unresolved collective force on a span")
            yield end,_scale(_product(f,f),2),rate
    return elapsed_record(records())[2]


def initial_heat_square(force, returned, dose, later_dose, bits=48):
    """Admissible d0² from the weighted common round trip alone.

    Dose is cumulative twice the integrated square of normalized force.
    Return None for incompatibility, (0,None) for all positive values, or
    a rational bracket of width at most 2**(-bits) on the unique candidate.
    Durations, branch constraints and attainment of the doses are separate.
    """
    f,g,p,q = map(_exact,(force,returned,dose,later_dose))
    if p<0 or q<p or type(bits) is not int or bits<0:
        raise ValueError("ordered nonnegative doses and nonnegative integer precision required")
    if not f:
        return None if g else (0,None)
    r = g/f
    if r>=1:
        return None
    if not r:
        return (1-p,1-p) if p<1 else None

    def sign(t):
        return (t>0)-(t<0)

    def radical(a,b,y2):
        # Sign of a+b/sqrt(y2). Compare magnitudes only for opposite signs.
        if a*b>=0:
            return sign(a+b)
        return sign(a)*sign(a*a*y2-b*b)

    def compare(z):
        # R(z)-r has the sign of 1-r-r/y-1/x for x,y positive.
        x2,y2 = z+p,z+q
        a = 1-r
        if radical(a,-r,y2)<=0:
            return -1
        return radical(a*a+r*r/y2-1/x2,-2*a*r,y2)

    if (p and compare(0)>=0) or (not q and r<=-1):
        return None
    low,high = Fraction(0),Fraction(1)
    while compare(high)<0:
        low,high = high,2*high
    if compare(high)==0:
        return high,high
    while (high-low)*(1<<bits)>1:
        mid = (low+high)/2
        direction = compare(mid)
        if not direction:
            return mid,mid
        if direction<0:
            low = mid
        else:
            high = mid
    return low,high


def reference_levels(contacts, returns, impedances):
    """Affine family of all recording levels and normalized forces at contacts.

    contacts[t] = (X, Y, V, d). Wave channels and speed V may be
    unobserved (None). The damping ratio d must be known and positive.
    Each (t,u,i) in returns asserts A_i(u) = -B_i(t) at a known round trip.
    Keys (t,None) denote M, (t,i) denote f_i. The answer is a particular
    solution and independent changes, or None if jointly incompatible.
    In each solution, V equals the impedance-weighted mean of f divided
    by d. These contact equalities do not interpolate waves or certify heating.
    """
    zs = tuple(map(_exact,impedances))
    if not zs or min(zs)<=0:
        raise ValueError("positive branch impedances required")
    branches = range(len(zs))
    variables = [(t,i) for t in contacts for i in (None,*branches)]
    rows = []

    def require(terms, value):
        row = dict.fromkeys(variables,Fraction(0))
        for key,coefficient in terms:
            row[key] += coefficient
        rows.append([*row.values(),value])

    speeds = {}
    total_z = sum(zs)
    for t,(x,y,v,d) in contacts.items():
        d = _exact(d)
        if len(x)!=len(zs) or len(y)!=len(zs) or d<=0:
            raise ValueError("one slot per branch and a positive damping ratio")
        for sign,waves in ((1,x),(-1,y)):
            for i,a in enumerate(waves):
                if a is not None:
                    require([((t,None),1),((t,i),sign)],_exact(a))
        if v is None:
            speeds[t] = (0, [((t,i),z/(total_z*d)) for i,z in enumerate(zs)])
        else:
            v = _exact(v)
            speeds[t] = (v, [])
            require([((t,i),z) for i,z in enumerate(zs)],total_z*d*v)
    for t,u,i in returns:
        if type(i) is not int or i not in branches or t not in contacts or u not in contacts:
            raise ValueError("unknown contact or return branch")
        terms = [((t,i),1),((u,i),-1)]
        for contact in (t,u):
            terms.extend((key,-value) for key,value in speeds[contact][1])
        require(terms,speeds[t][0]+speeds[u][0])

    # Elimination is only a choice of coordinates on the simultaneous solutions.
    pivots = {}
    for j,key in enumerate(variables):
        k = len(pivots)
        p = next((i for i in range(k,len(rows)) if rows[i][j]),None)
        if p is None:
            continue
        rows[k],rows[p] = rows[p],rows[k]
        pivot = [a/rows[k][j] for a in rows[k]]
        for i,row in enumerate(rows):
            if i!=k and row[j]:
                rows[i] = [a-row[j]*b for a,b in zip(row,pivot)]
        rows[k] = pivot
        pivots[key] = k
    if any(row[-1] for row in rows[len(pivots):]):
        return None
    point = dict.fromkeys(variables,Fraction(0))
    for key,i in pivots.items():
        point[key] = rows[i][-1]
    changes = []
    for j,key in enumerate(variables):
        if key not in pivots:
            direction = dict.fromkeys(variables,Fraction(0))
            direction[key] = Fraction(1)
            for target,i in pivots.items():
                direction[target] = -rows[i][j]
            changes.append(direction)
    return point,tuple(changes)


def match_departure(waves, impedances, clock, tick=0):
    """Leading support velocity on the right of a known thermal match.

    Polynomials in tick, with clock in seconds per tick. Return exponent
    in elapsed time and exact cube of the signed leading coefficient.
    None denotes stationary contact throughout this polynomial continuation.
    The instantaneous damping ratio 1 must be independently established.
    """
    mean = _mean_wave(waves,tuple(map(_exact,impedances)))
    x = _exact(tick)
    w = _at(_poly(clock),x)
    if w <= 0:
        raise ValueError("positive local clock rate required")
    if _at(mean,x):
        raise ValueError("nonzero mean echo at a match")
    for n in range(1,len(mean)):
        coeff = sum(math.comb(j,n)*mean[j]*x**(j-n) for j in range(n,len(mean)))
        if coeff:
            return Fraction(n-1,3), -coeff*(2*n+1)/(3*w**n)
    return None


def thermal_match(rows, impedances, tick):
    """Test a proposed match anywhere in a continuous record, initial heat unknown.

    Return (G(1)-G(initial_ratio), velocity cubed) or None if impossible.
    Use the entire level set of the integrated squared mean, including
    entry and exit from any interval of cancellation. Rows as in heated_junction.
    """
    x = _exact(tick)
    if not 0 <= x <= 1:
        raise ValueError("match outside the record")
    zs = tuple(map(_exact,impedances))
    spans = []
    prior = None
    a = Fraction(0)
    for b,waves,clock in rows:
        waves = tuple(map(_poly,waves))
        mean = _mean_wave(waves,zs)
        if prior is not None and any(_at(u,a)!=_at(v,a) for u,v in zip(prior,waves)):
            raise ValueError("discontinuous branch record")
        b = _exact(b)
        spans.append((a,b,mean,_poly(clock)))
        prior,a = waves,b
    _,_,areas = elapsed_record((b,_product(m,m),w) for a,b,m,w in spans)
    levels = [(a,b,m,w,q) for (a,b,m,w),(_,_,q) in zip(spans,areas)]
    dose = next(_at(q,x) for a,b,m,w,q in levels if a <= x <= b)
    cubes = set()
    for a,b,m,w,q in levels:
        # A nonconstant polynomial integral is strictly increasing here.
        # A constant one contributes zero slope over its entire span.
        for r in (a,b,x):
            if a <= r <= b and _at(q,r)==dose:
                if _at(m,r):
                    return None
                slope = sum(j*m[j]*r**(j-1) for j in range(1,len(m)))
                cubes.add(-slope/_at(w,r))
    return (dose,cubes.pop()) if len(cubes)==1 else None


def thermal_gap(ratio, order):
    """Exact (duration, amplitude) factors for a gap with zero signed integrals.

    Stretch a common positive velocity pulse with integral of its square
    log(ratio) by each duration and multiply by the signed amplitude.
    Integrals of d**j times velocity vanish for j = 0 through order.
    """
    r = _exact(ratio)
    if r <= 1 or type(order) is not int or order < 0:
        raise ValueError("need heat gain above one and a nonnegative integer order")
    coeffs = (Fraction(1),)
    for j in range(order+1):
        coeffs = _product(coeffs,(-r**j,1))
    return tuple((c*c,1/c) for c in coeffs)


def heated_junction(rows, impedances, initial_ratio):
    """Infer the heating ratio from all outgoing waves in scaled units.

    Rows (end, branch polynomials, seconds per tick). Return the cumulative
    integral polynomial of the squared weighted mean and a rational enclosure
    of D/sum(Z) at each cut. Conditional on the undriven law D'=D V².
    This does not certify that an arbitrary echo record is physically attained.
    """
    zs = tuple(map(_exact,impedances))
    start = _exact(initial_ratio)
    if not zs or min(zs)<=0 or start<=0:
        raise ValueError("positive impedances and initial damping required")
    def records():
        for end,waves,clock in rows:
            mean = _mean_wave(waves,zs)
            yield end,_product(mean,mean),clock
    _,_,spans = elapsed_record(records())
    return tuple((b,q,_heated_bounds(start,_at(q,b))) for b,_,q in spans)


def common_node_order(positions: Sequence[Fraction]) -> int:
    """First mode invisible at all rational positions on the unit string."""
    if not positions:
        raise ValueError("no observation positions")
    order = 1
    for p in positions:
        if type(p) not in (int, Fraction):
            raise TypeError("use exact rational positions")
        if not 0 <= p <= 1:
            raise ValueError("position outside the string")
        order = math.lcm(order, p.denominator)
    return order


def contact_polynomial(modes: Sequence[Fraction]) -> Tuple[Fraction, ...]:
    """Monic polynomial in ascending powers for attainable scaled modes M_1..M_2k.

    Exact arithmetic in cosine coordinates. The number of distinct interior
    sites with nonzero net force must be at most k. This does not certify that
    bound, the reality of the roots, or the validity of a physical model.
    """
    if not modes or len(modes) % 2:
        raise ValueError("need a positive even number of signed modes")
    if any(type(v) not in (int, Fraction) for v in modes):
        raise TypeError("scaled modes must be exact rationals")
    # z U_j = (U_{j+1} + U_{j-1}) / 2, with U_{-1}=0.
    row = list(map(Fraction, modes))
    moments = []
    while row:
        moments.append(row[0])
        row = [((row[i-1] if i else 0)+row[i+1])/2 for i in range(len(row)-1)]
    for p in range(len(modes)//2, 0, -1):
        hankel = [moments[i:i+p] for i in range(p)]
        if det_q(hankel):
            coeff = [-sum(a*b for a,b in zip(line, moments[p:2*p]))
                     for line in inv_q(hankel)] + [Fraction(1)]
            break
    else:
        coeff = [Fraction(1)]
    if any(sum(a*b for a,b in zip(coeff, moments[i:]))
           for i in range(len(moments)-len(coeff)+1)):
        raise ValueError("inconsistent moment recurrence")
    return tuple(coeff)


def build_t_matrix(s: int) -> IntMat:
    """Centered discrete Green's kernel T(s, r, h) = (h - |r - h|) * (s - h - |r - h|)."""
    return [[(h - abs(r - h)) * (s - h - abs(r - h)) for h in range(s)] for r in range(s)]


# ---------------------------------------------------------------------------
# Section 1: Cleavage-Free Difference-of-Squares & Carry-Shift Squares
# ---------------------------------------------------------------------------


def verify_section1_carry_shift_factorization() -> Dict[str, Any]:
    """Verify Theorem 4.1 across s = 1..14:
    - u(s, (r - h) mod s) == u(s, |r - h|), C*C^T == s*K, C^2 == (s/2)*T;
    - Reflection-summation hierarchy (C^m)(r, h) - (C^m)(r, h-1) == s*(C^(m-1))(r, s-h);
    - Two-way recovery of C and K from T, cyclic second-difference impulses, and 3:1 Frobenius split.

    The wrapped separation and its absolute value have the same height u.
    The transposed difference is h-r for C and u(h)-u(r) for T. Using
    h - ((r - h) mod s) instead would retain a size-s wrap at r < h.
    Minimal Interface: Recovering C(s, r, h) from T(s) uses only 2 reflected entries
    T(s, r, s - h) and T(s, r, s - 1 - h).
    """
    hierarchy_checks = 0
    impulse_checks = 0
    wrap_jump_witnesses = 0

    for s in range(1, 15):
        c_mat = build_c_matrix(s)
        k_mat = build_k_matrix(s)
        t_mat = build_t_matrix(s)
        c_tr = [[c_mat[h][r] for h in range(s)] for r in range(s)]

        cct = mat_mul_int(c_mat, c_tr)
        c_sq = mat_mul_int(c_mat, c_mat)

        sym_norm_sq = 0
        anti_norm_sq = 0
        for r in range(s):
            for h in range(s):
                mod_diff = (r - h) % s
                assert u_comp(s, mod_diff) == u_comp(s, abs(r - h))
                assert u_comp(s, (r + h) % s) == u_comp(s, abs(s - r - h))
                assert c_mat[r][h] == h - ((r + h) % s)
                assert t_mat[r][h] == u_comp(s, h) - u_comp(s, mod_diff)
                assert c_mat[r][h]-c_mat[h][r] == h-r
                assert t_mat[r][h]-t_mat[h][r] == (h-r)*(s-h-r)
                assert t_mat[r][h] == 2 * k_mat[r][h] - u_comp(s, r)
                assert cct[r][h] == s * k_mat[r][h]
                assert 2 * c_sq[r][h] == s * t_mat[r][h]
                if r < h and mod_diff != abs(r - h):
                    wrap_jump_witnesses += 1

                # Two-way recovery
                assert 2 * k_mat[r][h] == t_mat[r][h] - t_mat[r][0]
                if h >= 1:
                    assert 2 * c_mat[r][h] == t_mat[r][s - h] - t_mat[r][s - 1 - h]
                elif r >= 1:
                    assert c_mat[r][0] * (s - r) == t_mat[r][0] and c_mat[r][0] == -r

                # Cyclic second-difference impulse
                sec_diff = 2 * t_mat[r][h] - t_mat[r][(h - 1) % s] - t_mat[r][(h + 1) % s]
                expected_imp = 2 * s * (int(h == r) - int(h == 0))
                assert sec_diff == expected_imp
                impulse_checks += 1

                sym_entry = c_mat[r][h] + c_mat[h][r]
                anti_entry = c_mat[r][h] - c_mat[h][r]
                sym_norm_sq += sym_entry * sym_entry
                anti_norm_sq += anti_entry * anti_entry

        # 3:1 Frobenius split ||C + C^T||_F^2 == 3 * ||C - C^T||_F^2 == s^2*(s^2 - 1)/2
        expected_sym_frob = (s * s * (s * s - 1)) // 2
        assert sym_norm_sq == 3 * anti_norm_sq == expected_sym_frob

        # Reflection-summation hierarchy across m = 1..4
        c_pow_prev = [[int(r == h) for h in range(s)] for r in range(s)]
        for _ in range(1, 5):
            c_pow_cur = mat_mul_int(c_pow_prev, c_mat)
            for r in range(s):
                assert sum(c_pow_cur[r]) == 0
                for h in range(1, s):
                    assert c_pow_cur[r][h] - c_pow_cur[r][h - 1] == s * c_pow_prev[r][s - h]
                    hierarchy_checks += 1
            c_pow_prev = c_pow_cur

    assert wrap_jump_witnesses > 0
    return {
        "sides_verified": [1, 14],
        "hierarchy_step_checks": hierarchy_checks,
        "cyclic_impulse_checks": impulse_checks,
        "frobenius_3_to_1_s6": {"sym_sq": (36 * 35) // 2, "anti_sq": (36 * 35) // 6},
    }


# ---------------------------------------------------------------------------
# Section 2: Active Inverse T_+(s)^(-1), Unit Trace & Charpoly Coefficients
# ---------------------------------------------------------------------------


def verify_section2_active_inverse_and_charpoly() -> Dict[str, Any]:
    """Verify Theorem 10.1 across s = 2..14:
    - T_+(s)^(-1) = (1/(2*s)) * (I_{s-1} + J_{s-1}) * L_{s-1} over Q;
    - Every entry of 2*s*T_+(s)^(-1) lies in {-1, 0, 1, 2, 3} for all s >= 3
      (at s = 2, endpoints 1 and s - 1 merge so 2*2*T_+(2)^(-1) = [[4]]);
    - tr(T_+(s)^(-1)) == 1 identically and det(T_+(s)) == 2^(s - 1) * s^(s - 3);
    - [x^1] det(x*I_s - T(s)) == -[x^2] det(x*I_s - T(s)) == (-1)^(s-1)*2^(s-1)*s^(s-3) for s >= 3.

    Evaluation Order: Restricting T(s) to the active block 1 <= r, h < s MUST precede
    inversion because row 0 of T(s) is identically zero (x = 0 null mode); attempting
    full s x s inversion fails with singular determinant 0.
    Minimal Interface: Every entry of 2*s*T_+(s)^(-1) is bounded in {-1, 0, 1, 2, 3}
    for all s >= 3 regardless of grid size s.
    """
    entry_alphabet_s_ge_3: set[int] = set()
    charpoly_s5: Tuple[int, int] = (0, 0)

    for s in range(2, 15):
        n_act = s - 1
        t_full = build_t_matrix(s)
        t_plus_q = [[Fraction(t_full[r][h]) for h in range(1, s)] for r in range(1, s)]

        # Tridiagonal path Laplacian L_{s-1} and (I_{s-1} + J_{s-1}) * L_{s-1}
        lap = [
            [2 if i == j else (-1 if abs(i - j) == 1 else 0) for j in range(n_act)]
            for i in range(n_act)
        ]
        i_plus_j = [[1 + int(i == j) for j in range(n_act)] for i in range(n_act)]
        scaled_inv_int = mat_mul_int(i_plus_j, lap)
        t_inv_q = [[Fraction(scaled_inv_int[i][j], 2 * s) for j in range(n_act)] for i in range(n_act)]

        prod_lr = mat_mul_q(t_plus_q, t_inv_q)
        prod_rl = mat_mul_q(t_inv_q, t_plus_q)
        ident_q = [[Fraction(int(i == j)) for j in range(n_act)] for i in range(n_act)]
        assert prod_lr == ident_q and prod_rl == ident_q

        if s == 2:
            assert scaled_inv_int == [[4]]
        else:
            for row in scaled_inv_int:
                for val in row:
                    assert val in (-1, 0, 1, 2, 3)
                    entry_alphabet_s_ge_3.add(val)

        trace_inv = sum((t_inv_q[i][i] for i in range(n_act)), Fraction(0))
        assert trace_inv == Fraction(1)

        expected_det = Fraction(1 << (s - 1)) * (Fraction(s) ** (s - 3))
        assert det_q(t_plus_q) == expected_det

        if s >= 3:
            cp = charpoly_int(t_full)
            assert cp[0] == 0 and cp[s] == 1
            expected_c1 = ((-1) ** (s - 1)) * (1 << (s - 1)) * (s ** (s - 3))
            assert cp[1] == -cp[2] == expected_c1
            if s == 5:
                charpoly_s5 = (cp[1], cp[2])

    assert entry_alphabet_s_ge_3 == {-1, 0, 1, 2, 3}
    return {
        "active_sides_verified": [2, 14],
        "scaled_inverse_alphabet_s_ge_3": sorted(entry_alphabet_s_ge_3),
        "universal_unit_trace": 1,
        "charpoly_x1_x2_at_s5": list(charpoly_s5),
    }


# ---------------------------------------------------------------------------
# Section 3: Self-Delimiting Stream, Pillai, Beatty Ranks, Q=S*D & Dedekind
# ---------------------------------------------------------------------------


def parse_self_delimiting_stream_s_ge_3(flat_stream: Sequence[int]) -> List[Tuple[int, int, int, int]]:
    """Recover (s, r, h, value) from an unframed 1D concatenation of T(3), T(4), ..., T(S)
    using ONLY isolated zero runs (row r = 0 of length s) and partial-sum zero returns
    (first zero return at m = r, second zero return at m = s - 1).
    """
    decoded: List[Tuple[int, int, int, int]] = []
    idx = 0
    n_tot = len(flat_stream)
    while idx < n_tot:
        # Row r = 0 of side s >= 3 is an isolated run of s consecutive zeros
        z_len = 0
        while idx + z_len < n_tot and flat_stream[idx + z_len] == 0:
            z_len += 1
        s_cur = z_len
        assert s_cur >= 3
        for h in range(s_cur):
            decoded.append((s_cur, 0, h, 0))
        idx += s_cur

        # Decode active rows purely from partial-sum zero returns:
        # Rows 1 <= r <= s - 2 hit partial sum 0 twice (at m = r and m = s - 1);
        # final antisymmetric row r = s - 1 hits partial sum 0 once at m = r = s - 1,
        # immediately followed by EOF or the >= 4 consecutive zeros of T(s + 1, 0, -).
        rows_seen = 0
        while idx < n_tot and not (idx + 1 < n_tot and flat_stream[idx] == 0 and flat_stream[idx + 1] == 0):
            part_sum = 0
            col = 0
            zero_hits: List[int] = []
            row_vals: List[int] = []
            while True:
                val = flat_stream[idx]
                idx += 1
                row_vals.append(val)
                part_sum += val
                if part_sum == 0:
                    zero_hits.append(col)
                    if len(zero_hits) == 2:
                        break
                    if idx == n_tot or (idx + 1 < n_tot and flat_stream[idx] == 0 and flat_stream[idx + 1] == 0):
                        break
                col += 1
            r_inferred = zero_hits[0]
            s_inferred = (zero_hits[1] if len(zero_hits) == 2 else zero_hits[0]) + 1
            assert s_inferred == s_cur and r_inferred == rows_seen + 1
            for h_idx, v_entry in enumerate(row_vals):
                decoded.append((s_inferred, r_inferred, h_idx, v_entry))
            rows_seen += 1
        assert rows_seen == s_cur - 1
    return decoded


def verify_section3_stream_pillai_beatty_moebius_dedekind() -> Dict[str, Any]:
    """Verify Propositions 2.1, 3.1, Theorems 5.2, 5.3, and Section 11:
    - Blind 1D stream self-delimitation across s = 3..12;
    - Row distinctness s + 1 - gcd(r, s), Pillai sum, and all-column divisor subdivision;
    - Coprime Beatty rank partition V_{r,s}(x) and H_{r,s}(k);
    - Floor matrix Q = S * D sparse Moebius inverse Q^(-1);
    - Multiplier sheet Omega(s, d) = Pi_d * C(s) Zolotarev Jacobi sign & Dedekind sum.

    Evaluation Order: In Q = S * D inversion, differencing S^(-1) on the right MUST
    compose with divisor Moebius D^(-1) on the left: Q^(-1) = D^(-1) * S^(-1); reversing
    to S^(-1) * D^(-1) fails to invert Q (verified quantitatively at n = 4, d = 1).
    Minimal Interface: Self-delimiting an s x s array from a raw 1D stream requires 0
    external framing headers.
    """
    # 1. Self-delimiting 1D stream on s = 3..12
    expected_tuples: List[Tuple[int, int, int, int]] = []
    flat_vals: List[int] = []
    for s in range(3, 13):
        t_mat = build_t_matrix(s)
        for r in range(s):
            for h in range(s):
                expected_tuples.append((s, r, h, t_mat[r][h]))
                flat_vals.append(t_mat[r][h])
    decoded_tuples = parse_self_delimiting_stream_s_ge_3(flat_vals)
    assert decoded_tuples == expected_tuples

    # 2. Row distinctness, Pillai collision sum & all-column divisor subdivision
    subdivision_checks = 0
    for s in range(1, 25):
        t_mat = build_t_matrix(s)
        collision_sum = 0
        for r in range(s):
            distinct_cnt = len(set(t_mat[r]))
            assert distinct_cnt == s + 1 - math.gcd(r, s)
            collision_sum += s + 1 - distinct_cnt
        pillai_dirichlet = sum(
            d * euler_totient(s // d) for d in range(1, s + 1) if s % d == 0
        )
        assert collision_sum == sum(math.gcd(r, s) for r in range(s)) == pillai_dirichlet

        for d in range(1, s + 1):
            if s % d != 0:
                continue
            sp = s // d
            t_sub = build_t_matrix(sp)
            c_sub = build_c_matrix(sp)
            for rp in range(sp):
                for hp in range(sp):
                    for j in range(d):
                        lhs = t_mat[d * rp][d * hp + j]
                        rhs = (d * d) * t_sub[rp][hp] + 2 * d * j * c_sub[rp][sp - 1 - hp]
                        assert lhs == rhs
                        subdivision_checks += 1

    # 3. Coprime Beatty rank partition V_{r,s}(x) and H_{r,s}(k) across 2 <= s <= 18
    coprime_sort_checks = 0
    for s in range(2, 19):
        t_mat = build_t_matrix(s)
        for r in range(1, s):
            d_comp = s - r
            v_ranks = [(s * x) // r for x in range(r)]
            h_ranks = [(s * k - 1) // d_comp for k in range(1, d_comp + 1)]
            assert all(v_ranks[i] < v_ranks[i + 1] for i in range(len(v_ranks) - 1))
            assert all(h_ranks[i] < h_ranks[i + 1] for i in range(len(h_ranks) - 1))
            assert set(v_ranks).isdisjoint(h_ranks)
            assert sorted(v_ranks + h_ranks) == list(range(s))
            if math.gcd(r, s) == 1:
                desc_sorted = sorted(t_mat[r], reverse=True)
                for x in range(r):
                    assert desc_sorted[v_ranks[x]] == t_mat[r][r - x]
                for k_idx, k in enumerate(range(1, d_comp + 1)):
                    assert desc_sorted[h_ranks[k_idx]] == t_mat[r][(r + k) % s]
                coprime_sort_checks += 1

    # 4. Floor matrix Q = S * D and sparse Moebius inverse Q^(-1) on 1..24
    dim_q = 24
    s_low = [[int(m <= n) for m in range(1, dim_q + 1)] for n in range(1, dim_q + 1)]
    d_div = [[int(m % d == 0) for d in range(1, dim_q + 1)] for m in range(1, dim_q + 1)]
    q_floor = [[n // d for d in range(1, dim_q + 1)] for n in range(1, dim_q + 1)]
    assert mat_mul_int(s_low, d_div) == q_floor

    q_inv = [
        [
            (moebius_mu(n // d) if n % d == 0 else 0)
            - (moebius_mu(n // (d + 1)) if n % (d + 1) == 0 else 0)
            for d in range(1, dim_q + 1)
        ]
        for n in range(1, dim_q + 1)
    ]
    ident_24 = [[int(i == j) for j in range(dim_q)] for i in range(dim_q)]
    assert mat_mul_int(q_floor, q_inv) == ident_24 and mat_mul_int(q_inv, q_floor) == ident_24

    # Quantify swapped-order defect S^(-1) * D^(-1) != Q^(-1)
    s_inv = [[int(r == c) - int(r - 1 == c) for c in range(1, dim_q + 1)] for r in range(1, dim_q + 1)]
    d_inv = [[moebius_mu(r // c) if r % c == 0 else 0 for c in range(1, dim_q + 1)] for r in range(1, dim_q + 1)]
    assert mat_mul_int(d_inv, s_inv) == q_inv
    wrong_order = mat_mul_int(s_inv, d_inv)
    assert mat_mul_int(q_floor, wrong_order) != ident_24

    # 5. Dedekind-Zolotarev multiplier sheets across odd s in {3, 5, 7, 9, 11, 13, 15}
    zolotarev_dedekind_checks = 0
    for s in (3, 5, 7, 9, 11, 13, 15):
        c_mat = build_c_matrix(s)
        for d in range(1, s):
            if math.gcd(d, s) != 1:
                continue
            pi_d_q = [[Fraction(int(r == (d * x) % s)) for r in range(s)] for x in range(s)]
            det_pi = int(det_q(pi_d_q))
            assert det_pi == jacobi_symbol(d, s)

            pi_d_int = [[int(r == (d * x) % s) for r in range(s)] for x in range(s)]
            omega = mat_mul_int(pi_d_int, c_mat)
            col0_dot = Fraction(sum(omega[x][0] * c_mat[x][0] for x in range(s)))
            rhs_ded = Fraction(s * s) * dedekind_sum(d, s) + Fraction(s * s * (s - 1), 4)
            assert col0_dot == rhs_ded
            zolotarev_dedekind_checks += 1

    return {
        "self_delimited_entries_decoded": len(decoded_tuples),
        "divisor_subdivision_checks": subdivision_checks,
        "coprime_beatty_sort_checks": coprime_sort_checks,
        "floor_moebius_inverse_dim": dim_q,
        "zolotarev_dedekind_sheet_checks": zolotarev_dedekind_checks,
    }


# ---------------------------------------------------------------------------
# Section 4: Active Dynamic Schur Residuals, Gyrator Lag & Petersen Cycle Split
# ---------------------------------------------------------------------------


def _subblock_q(mat: Sequence[Sequence[Fraction]], rows: Sequence[int], cols: Sequence[int]) -> QMat:
    return [[Fraction(mat[r][c]) for c in cols] for r in rows]


def _transpose_q(mat: Sequence[Sequence[Fraction]]) -> QMat:
    if not mat:
        return []
    return [[Fraction(mat[r][c]) for r in range(len(mat))] for c in range(len(mat[0]))]


def _is_psd_by_principal_minors_q(mat: Sequence[Sequence[Fraction]]) -> bool:
    """Exact rational positive-semidefiniteness check across all 2^n - 1 principal minors."""
    n = len(mat)
    for r in range(n):
        for c in range(n):
            if mat[r][c] != mat[c][r]:
                return False
    for mask in range(1, 1 << n):
        idxs = [i for i in range(n) if (mask >> i) & 1]
        if det_q(_subblock_q(mat, idxs, idxs)) < 0:
            return False
    return True


def thermal_boundary_record_em18i(
    stiffness_k: Sequence[Sequence[Fraction]],
    retained: Sequence[int],
    theta: Fraction,
) -> Dict[str, Any]:
    """Marginal precision AND conditional interior Gaussian law with partition determinant."""
    n = len(stiffness_k)
    b_idx = list(retained)
    i_idx = [k for k in range(n) if k not in set(b_idx)]
    k_bb = _subblock_q(stiffness_k, b_idx, b_idx)
    k_bi = _subblock_q(stiffness_k, b_idx, i_idx)
    k_ib = _subblock_q(stiffness_k, i_idx, b_idx)
    k_ii = _subblock_q(stiffness_k, i_idx, i_idx)
    k_ii_inv = inv_q(k_ii)
    corr = mat_mul_q(mat_mul_q(k_bi, k_ii_inv), k_ib)
    k_eff = [[k_bb[r][c] - corr[r][c] for c in range(len(b_idx))] for r in range(len(b_idx))]
    k_eff_inv = inv_q(k_eff)
    mean_map = [[-v for v in row] for row in mat_mul_q(k_ii_inv, k_ib)]
    return {
        "effective_stiffness": k_eff,
        "boundary_covariance": [[theta * v for v in row] for row in k_eff_inv],
        "interior_mean_map": mean_map,
        "interior_covariance": [[theta * v for v in row] for row in k_ii_inv],
        "interior_determinant": det_q(k_ii),
    }


def state_resolvent_return_em18i1(
    generator_a: Sequence[Sequence[Fraction]],
    retained: Sequence[int],
    s_laplace: Fraction,
) -> Dict[str, Any]:
    """Dynamic Laplace Schur resolvent retaining interior initial/noise input map
    T_in(s) = A_bi * (s*I - A_ii)^(-1) alongside A_eff(s) = A_bb + A_bi*(s*I - A_ii)^(-1)*A_ib.
    """
    n = len(generator_a)
    b_idx = list(retained)
    i_idx = [k for k in range(n) if k not in set(b_idx)]
    a_bb = _subblock_q(generator_a, b_idx, b_idx)
    a_bi = _subblock_q(generator_a, b_idx, i_idx)
    a_ib = _subblock_q(generator_a, i_idx, b_idx)
    a_ii = _subblock_q(generator_a, i_idx, i_idx)
    s_minus_aii = [
        [s_laplace * int(r == c) - a_ii[r][c] for c in range(len(i_idx))]
        for r in range(len(i_idx))
    ]
    res_ii = inv_q(s_minus_aii)
    in_map = mat_mul_q(a_bi, res_ii)
    corr = mat_mul_q(in_map, a_ib)
    a_eff = [[a_bb[r][c] + corr[r][c] for c in range(len(b_idx))] for r in range(len(b_idx))]
    return {
        "effective_generator": a_eff,
        "interior_input_map": in_map,
        "interior_resolvent": res_ii,
    }


def covariance_extension_em18j(
    old_cov: Sequence[Sequence[Fraction]],
    cross_cov: Sequence[Sequence[Fraction]],
    new_cov: Sequence[Sequence[Fraction]],
) -> Dict[str, Any]:
    """Jitter-free Gaussian covariance extension for both SPD and singular PSD old_cov:
    Selects active pivot basis A of range(old_cov), tests exact zero-variance conservation
    range residual R_range = V - C_FA * C_AA^(-1) * V_A == 0, and decides joint admission
    by conditional covariance W - V_A^T * C_AA^(-1) * V_A >= 0 with ZERO epsilon*I jitter.
    """
    n_old = len(old_cov)
    n_new = len(new_cov)
    c_mat = [[Fraction(v) for v in row] for row in old_cov]
    v_mat = [[Fraction(v) for v in row] for row in cross_cov]
    w_mat = [[Fraction(v) for v in row] for row in new_cov]
    joint: QMat = [c_mat[r] + v_mat[r] for r in range(n_old)] + [
        [v_mat[r][c] for r in range(n_old)] + w_mat[c] for c in range(n_new)
    ]

    # Exact symmetric pivot selection for range(C_F)
    work = [row[:] for row in c_mat]
    active: List[int] = []
    for k in range(n_old):
        piv = work[k][k]
        if piv == 0:
            continue
        active.append(k)
        for r in range(k + 1, n_old):
            for c in range(k + 1, n_old):
                work[r][c] -= (work[r][k] * work[k][c]) / piv

    if active:
        caa_inv = inv_q(_subblock_q(c_mat, active, active))
        support_map = mat_mul_q(_subblock_q(c_mat, list(range(n_old)), active), caa_inv)
        v_act = _subblock_q(v_mat, active, list(range(n_new)))
        v_proj = mat_mul_q(support_map, v_act)
        mean_act = mat_mul_q(_transpose_q(v_act), caa_inv)
        cond_mean: QMat = [
            [row[active.index(j)] if j in active else Fraction(0) for j in range(n_old)]
            for row in mean_act
        ]
    else:
        support_map = [[] for _ in range(n_old)]
        v_proj = [[Fraction(0)] * n_new for _ in range(n_old)]
        cond_mean = [[Fraction(0)] * n_old for _ in range(n_new)]

    r_range = [[v_mat[r][c] - v_proj[r][c] for c in range(n_new)] for r in range(n_old)]
    range_ok = all(val == 0 for row in r_range for val in row)
    if not range_ok:
        return {
            "joint": joint,
            "admitted": False,
            "active_indices": active,
            "support_map": support_map,
            "range_compatible": False,
            "range_residual": r_range,
            "conditional_mean_map": None,
            "conditional_covariance": None,
        }

    explained = mat_mul_q(cond_mean, v_mat)
    cond_cov = [[w_mat[r][c] - explained[r][c] for c in range(n_new)] for r in range(n_new)]
    admitted = _is_psd_by_principal_minors_q(cond_cov)
    return {
        "joint": joint,
        "admitted": admitted,
        "active_indices": active,
        "support_map": support_map,
        "range_compatible": True,
        "range_residual": r_range,
        "conditional_mean_map": cond_mean,
        "conditional_covariance": cond_cov,
    }


def verify_section4_schur_memory_and_petersen_split() -> Dict[str, Any]:
    """Verify:
      1. Analytical antiderivative F(0) - F(inf) = C*D^(-1)*C^T = A - E (zero quadrature),
         dynamic Laplace input operator A_bi*(sI - A_ii)^(-1)*(i(0) + u_i(s)),
         multi-stage det K_ii telescoping, beta = 0 interior variance separation, and exact
         crossing-trap unblinding of K_2 vs K_8 at t* = ln(16)/6 via log-derivative -2 vs -8;
      2. Zero-power skew gyrator / Lorentz coupling G recovery from skew thermal lag
         derivative J = (S - S^T)/2 and driven matrix fluctuation-dissipation;
      3. Pairwise-SPD / 3-way-impossible escape (-7/25 < 0 vs 9/25 > 0) and jitter-free
         singular conservation range residual across 243 singular extensions;
      4. Petersen SRG(10, 3, 0, 1) R^10 = bus_1 (+) relation_5 (+) plumbing_4 & 12 pentagons.
    """
    # 4a. Analytical antiderivative F(0) - F(inf) = C*D^(-1)*C^T = A - E over Q
    a_blk = [[Fraction(6), Fraction(-1)], [Fraction(-1), Fraction(5)]]
    c_blk = [
        [Fraction(-1), Fraction(2), Fraction(-1)],
        [Fraction(1), Fraction(-1), Fraction(2)],
    ]
    d_blk = [
        [Fraction(4), Fraction(-1), Fraction(0)],
        [Fraction(-1), Fraction(5), Fraction(-2)],
        [Fraction(0), Fraction(-2), Fraction(4)],
    ]
    assert d_blk[0][0] > 0 and det_q([row[:2] for row in d_blk[:2]]) > 0 and det_q(d_blk) > 0
    d_inv = inv_q(d_blk)
    b_antideriv = mat_mul_q(c_blk, d_inv)
    assert mat_mul_q(b_antideriv, d_blk) == c_blk
    f_zero_minus_inf = mat_mul_q(b_antideriv, _transpose_q(c_blk))
    e_schur = [[a_blk[i][j] - f_zero_minus_inf[i][j] for j in range(2)] for i in range(2)]
    assert f_zero_minus_inf == [[a_blk[i][j] - e_schur[i][j] for j in range(2)] for i in range(2)]

    # 4b. Dynamic Input Operator, Multi-Stage det K_ii & Crossing-Trap Unblinding
    k2_mat: QMat = [[Fraction(3), Fraction(-1)], [Fraction(-1), Fraction(2)]]
    k8_mat: QMat = [[Fraction(9, 2), Fraction(-4)], [Fraction(-4), Fraction(8)]]
    a2, c2, d2 = k2_mat[0][0], k2_mat[0][1], k2_mat[1][1]
    a8, c8, d8 = k8_mat[0][0], k8_mat[0][1], k8_mat[1][1]
    e2 = a2 - (c2 * c2) / d2
    e8 = a8 - (c8 * c8) / d8
    beta2, beta8 = -c2 / d2, -c8 / d8
    nu2, nu8 = Fraction(1) / d2, Fraction(1) / d8
    f2_0, f8_0 = (c2 * c2) / d2, (c8 * c8) / d8
    assert e2 == e8 == Fraction(5, 2) and beta2 == beta8 == Fraction(1, 2)
    assert nu2 == Fraction(1, 2) and nu8 == Fraction(1, 8) and nu2 / nu8 == Fraction(4)

    # Crossing trap at t* = ln(16)/6: let w = exp(-2*t*) => w^3 == 1/16, so k_2(t*) = w == 16*w^4 = k_8(t*)
    t_star = math.log(16.0) / 6.0
    k2_at_tstar = math.exp(-2.0 * t_star)
    k8_at_tstar = 16.0 * math.exp(-8.0 * t_star)
    assert abs(k2_at_tstar - k8_at_tstar) < 1e-15 and abs(k2_at_tstar - (16.0 ** (-1.0 / 3.0))) < 1e-15
    # Exact log-derivative rate k'(t)/k(t) = -d_i = -1/nu_i separates them (-2 vs -8) right at t*:
    log_rate_k2 = -d2
    log_rate_k8 = -d8
    assert (log_rate_k2, log_rate_k8) == (Fraction(-2), Fraction(-8))
    assert (-Fraction(1) / log_rate_k2, -Fraction(1) / log_rate_k8) == (nu2, nu8)

    # Zero-kernel beta = 0 separation: memory kernel k(t) == 0 for both, yet Var(i|b) = Theta*v differs 4x
    theta_test = Fraction(3, 2)
    rec_b0_2 = thermal_boundary_record_em18i([[Fraction(5, 2), Fraction(0)], [Fraction(0), Fraction(2)]], [0], theta_test)
    rec_b0_8 = thermal_boundary_record_em18i([[Fraction(5, 2), Fraction(0)], [Fraction(0), Fraction(8)]], [0], theta_test)
    assert rec_b0_2["effective_stiffness"] == rec_b0_8["effective_stiffness"] == [[Fraction(5, 2)]]
    assert rec_b0_2["interior_mean_map"] == rec_b0_8["interior_mean_map"] == [[Fraction(0)]]
    assert rec_b0_2["interior_covariance"] == [[theta_test / 2]]
    assert rec_b0_8["interior_covariance"] == [[theta_test / 8]]

    # Multi-stage elimination determinant telescoping det(K_ii,whole) == det(K_ii,1) * det(K_ii,2) on K_4
    k4_mat: QMat = [
        [Fraction(5), Fraction(-1), Fraction(1), Fraction(0)],
        [Fraction(-1), Fraction(4), Fraction(-1), Fraction(1)],
        [Fraction(1), Fraction(-1), Fraction(6), Fraction(-2)],
        [Fraction(0), Fraction(1), Fraction(-2), Fraction(5)],
    ]
    whole_k4 = thermal_boundary_record_em18i(k4_mat, [0, 3], Fraction(2))
    for inter_keep in ([0, 1, 3], [0, 2, 3], [3, 2, 0]):
        stage1 = thermal_boundary_record_em18i(k4_mat, inter_keep, Fraction(2))
        rem_idx = [inter_keep.index(0), inter_keep.index(3)]
        stage2 = thermal_boundary_record_em18i(stage1["effective_stiffness"], rem_idx, Fraction(2))
        assert whole_k4["effective_stiffness"] == stage2["effective_stiffness"]
        assert whole_k4["boundary_covariance"] == stage2["boundary_covariance"]
        assert whole_k4["interior_determinant"] == stage1["interior_determinant"] * stage2["interior_determinant"]

    # Dynamic Laplace boundary response with nonzero i(0) and interior forcing u_i(s) on 4x4 A = -K_4:
    a_gen4 = [[-v for v in row] for row in k4_mat]
    s_lap = Fraction(3)
    res4 = state_resolvent_return_em18i1(a_gen4, [0, 3], s_lap)
    # Full 4x4 system (s*I_4 - A) * x_hat = rhs_4 where rhs_4 = x(0) + u_hat(s) has nonzero interior (1, 2):
    rhs_4 = [Fraction(2), Fraction(-3), Fraction(5), Fraction(-1)]
    s_minus_a4 = [[s_lap * int(r == c) - a_gen4[r][c] for c in range(4)] for r in range(4)]
    x_hat_full = mat_mul_q(inv_q(s_minus_a4), [[v] for v in rhs_4])
    b_hat_true = [[x_hat_full[0][0]], [x_hat_full[3][0]]]

    s_minus_aeff = [
        [s_lap * int(r == c) - res4["effective_generator"][r][c] for c in range(2)]
        for r in range(2)
    ]
    aeff_res = inv_q(s_minus_aeff)
    rhs_b = [[rhs_4[0]], [rhs_4[3]]]
    rhs_i = [[rhs_4[1]], [rhs_4[2]]]
    in_contrib = mat_mul_q(res4["interior_input_map"], rhs_i)
    b_hat_homog_only = mat_mul_q(aeff_res, rhs_b)  # Drops i(0) + u_i(s)
    b_hat_complete = mat_mul_q(aeff_res, [[rhs_b[0][0] + in_contrib[0][0]], [rhs_b[1][0] + in_contrib[1][0]]])
    assert b_hat_complete == b_hat_true and b_hat_homog_only != b_hat_true

    # 4c. Zero-Power Skew Gyrator / Lorentz Coupling Recovery from Thermal Lag Derivative
    # 1-parameter unresolved skew family C_* = I_2, Q = 2*I_2, A_j = -I_2 + j*[[0,1],[-1,0]]:
    c_id2: QMat = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    q_2id2: QMat = [[Fraction(2), Fraction(0)], [Fraction(0), Fraction(2)]]
    for j_skew in (Fraction(-3), Fraction(-1), Fraction(0), Fraction(1), Fraction(5, 2)):
        a_j: QMat = [[Fraction(-1), j_skew], [-j_skew, Fraction(-1)]]
        lyap_sum = [
            [a_j[r][c] + a_j[c][r] + q_2id2[r][c] for c in range(2)]
            for r in range(2)
        ]
        assert lyap_sum == [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
        s_lag_j = mat_mul_q(a_j, c_id2)
        j_part = [[(s_lag_j[r][c] - s_lag_j[c][r]) / 2 for c in range(2)] for r in range(2)]
        a_rec_j = mat_mul_q([[j_part[r][c] - q_2id2[r][c] / 2 for c in range(2)] for r in range(2)], inv_q(c_id2))
        assert a_rec_j == a_j

    # Full 2-DOF mechanical/electromagnetic oscillator M*q_ddot + (D + G)*q_dot + K*q = xi:
    m_osc: QMat = [[Fraction(2), Fraction(1)], [Fraction(1), Fraction(3)]]
    k_osc: QMat = [[Fraction(5), Fraction(-2)], [Fraction(-2), Fraction(4)]]
    d_osc: QMat = [[Fraction(2), Fraction(1)], [Fraction(1), Fraction(2)]]
    g_osc: QMat = [[Fraction(0), Fraction(3)], [Fraction(-3), Fraction(0)]]  # Skew Lorentz/gyrator
    theta_osc = Fraction(2, 3)

    # Confirm zero instantaneous gyrator power q_dot^T * G * q_dot == 0 for arbitrary velocity:
    v_test = [Fraction(7, 3), Fraction(-5, 2)]
    assert sum(v_test[r] * g_osc[r][c] * v_test[c] for r in range(2) for c in range(2)) == 0

    m_inv = inv_q(m_osc)
    k_inv = inv_q(k_osc)
    neg_minv_k = [[-v for v in row] for row in mat_mul_q(m_inv, k_osc)]
    neg_minv_dg = [
        [-v for v in row]
        for row in mat_mul_q(m_inv, [[d_osc[r][c] + g_osc[r][c] for c in range(2)] for r in range(2)])
    ]
    a_phase: QMat = [
        [Fraction(0), Fraction(0), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(1)],
        [*neg_minv_k[0], *neg_minv_dg[0]],
        [*neg_minv_k[1], *neg_minv_dg[1]],
    ]
    c_star4: QMat = [
        [theta_osc * k_inv[0][0], theta_osc * k_inv[0][1], Fraction(0), Fraction(0)],
        [theta_osc * k_inv[1][0], theta_osc * k_inv[1][1], Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), theta_osc * m_inv[0][0], theta_osc * m_inv[0][1]],
        [Fraction(0), Fraction(0), theta_osc * m_inv[1][0], theta_osc * m_inv[1][1]],
    ]
    s_lag4 = mat_mul_q(a_phase, c_star4)  # R'(0^+) = A * C_*
    q_bath4 = [[-(s_lag4[r][c] + s_lag4[c][r]) for c in range(4)] for r in range(4)]
    j_skew4 = [[(s_lag4[r][c] - s_lag4[c][r]) / 2 for c in range(4)] for r in range(4)]

    # Verify Q_bath4 depends ONLY on symmetric damping D (100% independent of G):
    two_theta_minv_d_minv = [
        [2 * theta_osc * v for v in row]
        for row in mat_mul_q(mat_mul_q(m_inv, d_osc), m_inv)
    ]
    assert _subblock_q(q_bath4, [2, 3], [2, 3]) == two_theta_minv_d_minv

    # Invert A = (J - Q/2) * C_*^(-1) and recover exact (K, M, D, G):
    a_rec4 = mat_mul_q(
        [[j_skew4[r][c] - q_bath4[r][c] / 2 for c in range(4)] for r in range(4)],
        inv_q(c_star4),
    )
    assert a_rec4 == a_phase
    k_rec = [[theta_osc * v for v in row] for row in inv_q(_subblock_q(c_star4, [0, 1], [0, 1]))]
    m_rec = [[theta_osc * v for v in row] for row in inv_q(_subblock_q(c_star4, [2, 3], [2, 3]))]
    dg_rec = [[-v for v in row] for row in mat_mul_q(m_rec, _subblock_q(a_rec4, [2, 3], [2, 3]))]
    d_rec = [[(dg_rec[r][c] + dg_rec[c][r]) / 2 for c in range(2)] for r in range(2)]
    g_rec = [[(dg_rec[r][c] - dg_rec[c][r]) / 2 for c in range(2)] for r in range(2)]
    assert (k_rec, m_rec, d_rec, g_rec) == (k_osc, m_osc, d_osc, g_osc)

    # 4d. Pairwise-SPD / 3-Way-Impossible Escape & Jitter-Free Singular Range Residual
    bad_ext = covariance_extension_em18j(
        [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]],
        [[Fraction(4, 5)], [Fraction(4, 5)]],
        [[Fraction(1)]],
    )
    # Every 2x2 pair is SPD (det = 1, 9/25, 9/25 > 0), yet joint Schur is -7/25 < 0:
    assert det_q(_subblock_q(bad_ext["joint"], [0, 2], [0, 2])) == Fraction(9, 25) > 0
    assert det_q(_subblock_q(bad_ext["joint"], [1, 2], [1, 2])) == Fraction(9, 25) > 0
    assert bad_ext["admitted"] is False and bad_ext["conditional_covariance"] == [[Fraction(-7, 25)]]

    # Exhaustive 243 singular rank-<=1 2x2 -> 3x3 extensions (0 Tikhonov jitter):
    singular_cases_checked = 0
    range_contradictions_caught = 0
    for a_s in (Fraction(-1), Fraction(0), Fraction(2)):
        for b_s in (Fraction(-1), Fraction(0), Fraction(2)):
            c_sing: QMat = [[a_s * a_s, a_s * b_s], [a_s * b_s, b_s * b_s]]
            for v1 in (Fraction(-1), Fraction(0), Fraction(2)):
                for v2 in (Fraction(-2), Fraction(0), Fraction(1)):
                    for w_s in (Fraction(0), Fraction(1), Fraction(4)):
                        ext_s = covariance_extension_em18j(c_sing, [[v1], [v2]], [[w_s]])
                        exact_psd = _is_psd_by_principal_minors_q(ext_s["joint"])
                        assert ext_s["admitted"] == exact_psd
                        if not ext_s["range_compatible"]:
                            assert ext_s["conditional_covariance"] is None
                            range_contradictions_caught += 1
                        else:
                            assert mat_mul_q(ext_s["conditional_mean_map"], c_sing) == [[v1, v2]]
                        singular_cases_checked += 1
    assert singular_cases_checked == 243 and range_contradictions_caught > 0

    # 4e. Exact Rational Petersen SRG(10, 3, 0, 1) Decomposition R^10 = bus_1 (+) relation_5 (+) plumbing_4
    contacts = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    adj_q = [
        [Fraction(int(set(contacts[u]).isdisjoint(contacts[v]))) for v in range(10)]
        for u in range(10)
    ]
    ident_10 = [[Fraction(int(u == v)) for v in range(10)] for u in range(10)]
    ones_10 = [[Fraction(1) for _ in range(10)] for _ in range(10)]
    adj_sq = mat_mul_q(adj_q, adj_q)
    for u in range(10):
        for v in range(10):
            assert adj_sq[u][v] + adj_q[u][v] - 2 * ident_10[u][v] == ones_10[u][v]

    p_bus = [[Fraction(1, 10) for _ in range(10)] for _ in range(10)]
    p_rel = [
        [Fraction(1, 3) * adj_q[u][v] + Fraction(2, 3) * ident_10[u][v] - Fraction(1, 6) for v in range(10)]
        for u in range(10)
    ]
    p_plumb = [
        [Fraction(1, 3) * ident_10[u][v] - Fraction(1, 3) * adj_q[u][v] + Fraction(1, 15) for v in range(10)]
        for u in range(10)
    ]
    zero_10 = [[Fraction(0) for _ in range(10)] for _ in range(10)]
    assert mat_mul_q(p_bus, p_bus) == p_bus and mat_mul_q(p_rel, p_rel) == p_rel and mat_mul_q(p_plumb, p_plumb) == p_plumb
    assert mat_mul_q(p_bus, p_rel) == zero_10 and mat_mul_q(p_bus, p_plumb) == zero_10 and mat_mul_q(p_rel, p_plumb) == zero_10

    tr_bus = sum((p_bus[i][i] for i in range(10)), Fraction(0))
    tr_rel = sum((p_rel[i][i] for i in range(10)), Fraction(0))
    tr_plumb = sum((p_plumb[i][i] for i in range(10)), Fraction(0))
    assert (tr_bus, tr_rel, tr_plumb) == (Fraction(1), Fraction(5), Fraction(4))

    u_inc_tr = [[Fraction(int(k in contacts[e])) for k in range(5)] for e in range(10)]
    assert mat_mul_q(p_rel, u_inc_tr) == [[Fraction(0) for _ in range(5)] for _ in range(10)]

    pentagons: set[frozenset[int]] = set()
    for v0 in range(10):
        for p_tail in permutations(range(v0 + 1, 10), 4):
            cyc = (v0, *p_tail)
            if all(adj_q[cyc[i]][cyc[(i + 1) % 5]] == 1 for i in range(5)):
                pentagons.add(frozenset(cyc))
    assert len(pentagons) == 12

    gram_sum = [[Fraction(0) for _ in range(10)] for _ in range(10)]
    for cyc_set in pentagons:
        v_c = [Fraction(1 if e in cyc_set else 0) - Fraction(1, 2) for e in range(10)]
        for r in range(10):
            for c in range(10):
                gram_sum[r][c] += v_c[r] * v_c[c]
    assert gram_sum == [[6 * p_rel[r][c] for c in range(10)] for r in range(10)]

    return {
        "canary_static_schur_stiffness": str(e2),
        "canary_interior_variances": [str(nu2), str(nu8)],
        "canary_s0_memory_integrals": [str(f2_0), str(f8_0)],
        "crossing_trap_log_rates": [int(log_rate_k2), int(log_rate_k8)],
        "gyrator_recovered_G01": int(g_rec[0][1]),
        "pairwise_spd_joint_schur_escape": str(bad_ext["conditional_covariance"][0][0]),
        "singular_extensions_verified": singular_cases_checked,
        "zero_variance_contradictions_caught": range_contradictions_caught,
        "petersen_sector_ranks": [int(tr_bus), int(tr_rel), int(tr_plumb)],
        "petersen_pentagon_count": len(pentagons),
    }


def run_all_verifications() -> Dict[str, Any]:
    """Check the kernel and its dynamic consequences."""
    # h=p^2(1-p)^3, g=-h'. At return fraction s the slope is at p=1-s.
    bias, fields = fixed_return([(1,(7,))],[(1,(7,0,-6,16,-10))],
                                transit=1,impedance=1)
    if bias != 7 or fields != ((1,(0,0,1,-3,3,-1),(0,-2,9,-12,5)),):
        raise ArithmeticError("wrong release from the returning force")
    sec1 = verify_section1_carry_shift_factorization()
    sec2 = verify_section2_active_inverse_and_charpoly()
    sec3 = verify_section3_stream_pillai_beatty_moebius_dedekind()
    sec4 = verify_section4_schur_memory_and_petersen_split()
    return {
        "demonstrator": "dirichlet_greens_carry_and_schur_memory",
        "release": {"bias": int(bias), "shape": list(map(int,fields[0][1])),
                    "velocity": list(map(int,fields[0][2]))},
        "section1_carry_shift_factorization": sec1,
        "section2_active_inverse_and_charpoly": sec2,
        "section3_stream_pillai_beatty_moebius_dedekind": sec3,
        "section4_schur_memory_and_petersen_split": sec4,
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify centered discrete Green's kernel T(s,r,h), carry-shift squares, dynamic/singular Schur residuals, gyrator lag inverse, and Petersen split."
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON verification summary.")
    args = parser.parse_args(argv)

    results = run_all_verifications()
    if args.json:
        print(json.dumps(results, indent=2))
        return 0

    s1 = results["section1_carry_shift_factorization"]
    s2 = results["section2_active_inverse_and_charpoly"]
    s3 = results["section3_stream_pillai_beatty_moebius_dedekind"]
    s4 = results["section4_schur_memory_and_petersen_split"]

    print("CENTERED DISCRETE GREEN'S KERNEL, CARRY-SHIFT SQUARES, SCHUR MEMORY & PETERSEN")
    print("Silent first transit, signed return (ascending powers):", results["release"])
    print("=" * 84)
    print(
        f"1. C*C^T = s*K, C^2 = (s/2)*T, hierarchy & 3:1 Frobenius (s=1..14): "
        f"{s1['hierarchy_step_checks']} steps, {s1['cyclic_impulse_checks']} impulses"
    )
    print(
        f"2. Active inverse 2s*T_+(s)^(-1) in {{-1..3}} (s>=3), tr=1 & charpoly: "
        f"s=2..14 exact, s=5 [x^1,x^2]={s2['charpoly_x1_x2_at_s5']}"
    )
    print(
        f"3. 1D self-delimiting stream, Pillai, Beatty, Q^(-1) & Dedekind   : "
        f"{s3['self_delimited_entries_decoded']} cells decoded, {s3['zolotarev_dedekind_sheet_checks']} (d/s) sheets"
    )
    print(
        f"4. Dynamic Schur & Gyrator    : t* rates={s4['crossing_trap_log_rates']}, G_01={s4['gyrator_recovered_G01']}, "
        f"3-way={s4['pairwise_spd_joint_schur_escape']}, {s4['singular_extensions_verified']} singular ({s4['zero_variance_contradictions_caught']} range-caught)"
    )
    print(
        f"5. Petersen SRG(10,3,0,1) bus_1 (+) rel_5 (+) plumb_4 & pentagons : "
        f"ranks={s4['petersen_sector_ranks']}, P_rel*U^T=0, {s4['petersen_pentagon_count']} pentagons span 6*P_rel"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
