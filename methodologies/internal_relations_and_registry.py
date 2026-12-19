#!/usr/bin/env python3
"""Self-contained internal mathematical relations, scene carriers, prepared readings,
selective null operators, and 9-slot code-matrix projections for the Dossiers Atlas.

Evaluation Order (Factored Incidence & Scene Evaluation Precedence):
  - In `factored_incidence(widths, u, h)`, widths are peeled from the innermost factor outward:
    at each stage `m`, `attained_address(m, q, offset + 1)` MUST be recorded BEFORE updating
    `q = incidence_coefficient(m, q, offset + 1)` (`floor((q + offset) / m)`). Reversing the
    order of factors or updating `q` before recording the attained address alters the mixed-radix
    carry chain across unequal widths.
  - Across all 33 `law_scene_rows(scene_ref)` carriers and 21 `greek_operation_rows(op_name)`
    tables, Observation 1 (`primary`) and Observation 2 (`further`) are evaluated on the exact
    same state instance `x in K` BEFORE any equivalence quotient is formed.

Minimal Interface (Exact Arithmetic & Zero-Leakage Isolation):
  - Together with `h` and `widths`, the pair `(final_quotient q, local_addresses)` is the exact
    minimal bijective representation of integer `u` with zero fixed-radix assumption.
  - All 33 equation scenes and 21 Greek operations run in pure standard-library `int` and
    `fractions.Fraction` arithmetic with zero external dependencies or catalog identifiers.
"""
from __future__ import annotations

from fractions import Fraction
from fractions import Fraction as Q
from functools import reduce
from itertools import combinations, count, islice, permutations, product
from math import comb, gcd, isqrt, lcm, prod
import hashlib
from typing import Any


def _popcount(v: int) -> int:
    """Bit population count compatible across Python 3.9+ and 3.10+."""
    return v.bit_count() if hasattr(int, "bit_count") else bin(v).count("1")

def incidence_coefficient(m, u, h):
    """kappa_m(u,h)=floor((u+h-1)/m), on addresses 1..m."""
    if m < 1:
        raise ValueError("require m >= 1")
    if not 1 <= h <= m:
        raise ValueError("h must lie in 1..m")
    return (u + h - 1) // m


def signed_incidence(m, u, h):
    """chi_m(u,h)=2*kappa_m(u,h)-1."""
    return 2 * incidence_coefficient(m, u, h) - 1


def attained_address(m, u, h):
    return u + h - m * incidence_coefficient(m, u, h)


def factored_incidence(widths, u, h):
    """Complete coefficient and local addresses of proof (P30).

    Widths are supplied positive integers, ordered from the innermost
    factor. The empty list represents width one. No fixed radix or number
    of factors is assumed. Together with h and widths, the result fixes u.
    """
    widths = tuple(widths)
    if (any(type(m) is not int or m < 1 for m in widths)
            or type(u) is not int or type(h) is not int
            or not 1 <= h <= prod(widths)):
        raise ValueError('positive integer widths, integer displacement and attained address required')
    remaining, q, addresses = h-1, u, []
    for m in widths:
        remaining, offset = divmod(remaining, m)
        addresses.append(attained_address(m, q, offset+1))
        q = incidence_coefficient(m, q, offset+1)
    return q, tuple(addresses)


def slice_start(s):
    if s < 0:
        raise ValueError("s must be nonnegative")
    return 0 if s == 0 else s * 2 ** (s - 1)


def slice_length(s):
    if s < 0:
        raise ValueError("s must be nonnegative")
    return 1 if s == 0 else (s + 2) * 2 ** (s - 1)


def weak_compositions(N, m):
    """Weak compositions of N into m parts in lexicographic order."""
    if N < 0 or m < 1:
        raise ValueError("require N >= 0 and m >= 1")
    for bars in combinations(range(N + m - 1), m - 1):
        p = (-1,) + bars + (N + m - 1,)
        yield tuple(p[i + 1] - p[i] - 1 for i in range(m))


def positive_compositions(total, parts):
    """Independent composition generator using divider positions."""
    if total < 1 or parts < 1 or parts > total:
        raise ValueError("require total >= parts >= 1")
    for dividers in combinations(range(1, total), parts - 1):
        p = (0,) + dividers + (total,)
        yield tuple(p[i + 1] - p[i] for i in range(parts))


def bars_from_histogram(nu):
    nu = tuple(nu)
    if not nu or any(x < 0 for x in nu):
        raise ValueError("nu must be a nonempty nonnegative row")
    bars = []
    position = nu[0]
    for value in nu[1:]:
        bars.append(position)
        position += value + 1
    return tuple(bars)


def histogram_from_bars(length, bars):
    bars = tuple(bars)
    if (length < 0
            or any(not 0 <= b < length for b in bars)
            or any(x >= y for x, y in zip(bars, bars[1:]))):
        raise ValueError("invalid stars-and-bars record")
    p = (-1,) + bars + (length,)
    return tuple(p[i + 1] - p[i] - 1 for i in range(len(p) - 1))


def suffix_profile(nu):
    """The one-sided counts A(h), retained as an internal verification view."""
    nu = tuple(nu)
    if not nu or any(x < 0 for x in nu):
        raise ValueError("require a nonempty nonnegative row")
    m = len(nu)
    return tuple(sum(nu[m - h:]) for h in range(1, m + 1))


def signed_profile(nu):
    """The public complement difference D(h)."""
    nu = tuple(nu)
    if not nu or any(type(x) is not int or x < 0 for x in nu):
        raise ValueError("require a nonempty row of nonnegative integers")
    return linear_profile(nu)


def _represented_values(values):
    """Finite Python floats as exact supplied values, before any arithmetic.

    Other scalar types retain their own arithmetic. This does not recover
    precision absent from an input or identify a measurement with its value.
    """
    return tuple(Fraction(v) if isinstance(v, float) else v for v in values)


def linear_profile(values):
    """Same integer matrix on supplied additive scalars, not enumeration.

    Finite Python floats use their exact represented values; no intermediate
    rounding or overflow changes the simultaneous profile equations.
    """
    values = _represented_values(values)
    if not values:
        raise ValueError("require a nonempty row")
    total = sum(values)
    suffix, readings = 0, []
    for value in reversed(values):
        suffix += value
        readings.append(2*suffix-total)
    return tuple(readings)


def linear_profile_inverse(values):
    """Exact rational inverse of the supplied values, not rounded differences."""
    values = tuple(Fraction(v) for v in values)
    if not values:
        raise ValueError("require a nonempty row")
    previous = (-values[-1],) + values[:-1]
    return tuple((b-a) / 2 for a, b in zip(previous, values))[::-1]


def concatenate_profiles(left, right):
    """Unequal-width composition of the existing complete signed readings."""
    left, right = _represented_values(left), _represented_values(right)
    if not left or not right:
        raise ValueError('nonempty profile inputs required')
    return tuple(v-left[-1] for v in right)+tuple(v+right[-1] for v in left)


def signed_profile_via_incidence(nu):
    nu = tuple(nu)
    if not nu or any(x < 0 for x in nu):
        raise ValueError("require a nonempty nonnegative row")
    m = len(nu)
    return tuple(
        sum(nu[r] * signed_incidence(m, r + 1, h) for r in range(m))
        for h in range(1, m + 1)
    )


def valid_signed_profile(readings):
    readings = tuple(readings)
    if not readings or any(type(x) is not int for x in readings) or readings[-1] < 0:
        return False
    N = readings[-1]
    extended = (-N,) + readings
    return all((b - a) >= 0 and (b - a) % 2 == 0
               for a, b in zip(extended, extended[1:]))


def recover_histogram(readings):
    """Inverse of the complete signed profile."""
    readings = tuple(readings)
    if not valid_signed_profile(readings):
        raise ValueError("row is outside the exact signed-profile image")
    m = len(readings)
    extended = (-readings[-1],) + readings
    nu = [0] * m
    for h, (left, right) in enumerate(zip(extended, extended[1:]), 1):
        nu[m - h] = (right - left) // 2
    return tuple(nu)


def signed_matrix(m):
    if m < 1:
        raise ValueError("require m >= 1")
    return tuple(
        tuple(signed_incidence(m, r + 1, h) for r in range(m))
        for h in range(1, m + 1)
    )


def reverse_complement_profile(nu):
    """Expected D-profile after reversing labels."""
    row = signed_profile(nu)
    full = (-row[-1],) + row
    return tuple(-full[len(nu) - h] for h in range(1, len(nu) + 1))


def add_histograms(nu, mu):
    nu, mu = tuple(nu), tuple(mu)
    if len(nu) != len(mu):
        raise ValueError("rows must have equal widths")
    return tuple(x + y for x, y in zip(nu, mu))


def lex_rank_combination(values, n):
    values = tuple(values)
    k = len(values)
    if (any(not 0 <= x < n for x in values)
            or any(x >= y for x, y in zip(values, values[1:]))):
        raise ValueError("invalid combination")
    rank = 0
    start = 0
    for i, value in enumerate(values):
        remaining = k - i - 1
        for candidate in range(start, value):
            rank += comb(n - candidate - 1, remaining)
        start = value + 1
    return rank


def lex_unrank_combination(rank, n, k):
    if rank < 0 or not 0 <= k <= n or rank >= comb(n, k):
        raise ValueError("invalid combination rank")
    values = []
    start = 0
    for i in range(k):
        remaining = k - i - 1
        for candidate in range(start, n - remaining):
            block = comb(n - candidate - 1, remaining)
            if rank < block:
                values.append(candidate)
                start = candidate + 1
                break
            rank -= block
    return tuple(values)


def block_start(s, k):
    return sum((j + 1) * comb(s, j) for j in range(k))


def encode(nu, h):
    nu = tuple(nu)
    m = len(nu)
    if (m < 1 or any(type(x) is not int or x < 0 for x in nu)
            or type(h) is not int or not 1 <= h <= m):
        raise ValueError("invalid row or address")
    s = sum(nu) + m - 1
    k = m - 1
    bars = bars_from_histogram(nu)
    rank = lex_rank_combination(bars, s)
    return slice_start(s) + block_start(s, k) + m * rank + h - 1


def decode(j):
    if type(j) is not int or j < 0:
        raise ValueError("j must be nonnegative")
    s = 0
    while slice_start(s + 1) <= j:
        s += 1
    t = j - slice_start(s)
    for k in range(s + 1):
        m = k + 1
        block = m * comb(s, k)
        if t < block:
            rank, offset = divmod(t, m)
            bars = lex_unrank_combination(rank, s, k)
            return histogram_from_bars(s, bars), offset + 1
        t -= block
    raise AssertionError("unreachable index")


def term(j):
    nu, h = decode(j)
    return signed_profile(nu)[h - 1]


def term_from_marked_bar(s, bars, h):
    """Direct expression s+k-2*b_(k-h+1)-2*h."""
    bars = tuple(bars)
    k = len(bars)
    if not 1 <= h <= k + 1:
        raise ValueError("invalid address")
    bar = -1 if h == k + 1 else bars[k - h]
    return s + k - 2 * bar - 2 * h


def terms(limit=60):
    for s in count():
        for k in range(s + 1):
            for nu in weak_compositions(s - k, k + 1):
                yield from signed_profile(nu)


def terms_via_positive_compositions():
    """Independent positive-composition route, shifted before the signed transform."""
    for s in count():
        for m in range(1, s + 2):
            for alpha in positive_compositions(s + 1, m):
                nu = tuple(value - 1 for value in alpha)
                N = sum(nu)
                for h in range(1, m + 1):
                    suffix = sum(nu[m - h:])
                    prefix = sum(nu[:m - h])
                    assert suffix + prefix == N
                    yield suffix - prefix


def compatible_histogram_count(m, N, h, difference):
    if m < 1 or N < 0 or not 1 <= h <= m:
        return 0
    if (N + difference) % 2:
        return 0
    c = (N + difference) // 2
    if not 0 <= c <= N:
        return 0
    if h == m:
        return comb(N + m - 1, m - 1) if difference == N else 0
    return (comb(c + h - 1, h - 1)
            * comb(N - c + m - h - 1, m - h - 1))


def energy_from_histogram(nu, levels):
    nu, levels = tuple(nu), tuple(Fraction(x) for x in levels)
    if len(nu) != len(levels):
        raise ValueError("one level value is required per part")
    return sum(Fraction(n) * e for n, e in zip(nu, levels))


def twice_energy_from_profile(readings, levels):
    readings, levels = tuple(readings), tuple(Fraction(x) for x in levels)
    m = len(readings)
    if m < 1 or len(levels) != m or not valid_signed_profile(readings):
        raise ValueError("require one level value and a valid complete profile")
    return ((levels[0] + levels[-1]) * readings[-1]
            + sum((levels[m - h] - levels[m - h - 1]) * readings[h - 1]
                  for h in range(1, m)))


def energy_from_profile(readings, levels):
    return twice_energy_from_profile(readings, levels) / 2


def partition_coefficient(weights, N, fermionic=False):
    weights = tuple(Fraction(w) for w in weights)
    if N < 0:
        return Fraction(0)
    coefficients = [Fraction(1)] + [Fraction(0)] * N
    for weight in weights:
        factor = [weight ** j for j in range(N + 1)]
        if fermionic:
            factor[2:] = [Fraction(0)] * max(0, N - 1)
        coefficients = [
            sum(coefficients[j - k] * factor[k] for k in range(j + 1))
            for j in range(N + 1)
        ]
    return coefficients[N]


def signed_code_record(bits):
    """Signed profile restricted to a binary word of any positive width."""
    bits=tuple(bits)
    if not bits or any(type(bit) is not int or bit not in (0,1) for bit in bits):
        raise ValueError('require a nonempty binary word')
    return signed_profile(bits)


def inverse_signed_code_record(record):
    """Inverse on binary profiles; multiplicities are never reduced silently."""
    word=recover_histogram(record)
    if any(value not in (0,1) for value in word):
        raise ValueError('profile is outside the binary-word image')
    return word


def parity_word_from_profile(record):
    """Parity of arbitrary occupations, distinct from their exact inverse."""
    return tuple(value%2 for value in recover_histogram(record))


def extended_hamming_codewords():
    words = []
    for bits in product((0, 1), repeat=8):
        syndrome = 0
        for label, bit in enumerate(bits):
            if bit:
                syndrome ^= label
        if sum(bits) % 2 == 0 and syndrome == 0:
            words.append(bits)
    return tuple(words)


def complement_section(m, B):
    """The attained floor section and its exact complement in range(B)."""
    if not 1 <= m <= B:
        raise ValueError("require 1 <= m <= B")
    attained = tuple((B * x) // m for x in range(m))
    n = B - m
    omitted = tuple((B*j-1)//n for j in range(1, n+1)) if n else ()
    return attained, omitted


ALPHABET_ROLE_RECORDS = (
    ('LAT-A', 'A', 'ordinary_case_family', '', ('interaction_constitution:admission_joint_parameters',)),
    ('LAT-B', 'B', 'ordinary_case_family', '', ('interaction_constitution:linear_elimination',)),
    ('LAT-C', 'C', 'ordinary_case_family', '', ('interaction_constitution:rlc_mechanical_return',)),
    ('LAT-D', 'D', 'ordinary_case_family', '', ('interaction_constitution:power_preserving_interconnection',)),
    ('LAT-E', 'E', 'ordinary_case_family', '', ('interaction_constitution:quantum_context_return',)),
    ('LAT-F', 'F', 'ordinary_case_family', '', ('interaction_constitution:port_dual_transport',)),
    ('LAT-G', 'G', 'ordinary_case_family', '', ('interaction_constitution:passive_storage_balance', 'magnetic:electromagnetic_gauge_transport', 'magnetic:grounded_harmonic_offset')),
    ('LAT-H', 'H', 'ordinary_case_family', '', ('interaction_constitution:regular_lift_counterexample',)),
    ('LAT-I', 'I', 'ordinary_case_family', '', ('interaction_constitution:admission_joint_parameters',)),
    ('LAT-J', 'J', 'ordinary_case_family', '', ('interaction_constitution:join_projection_order',)),
    ('LAT-K', 'K', 'ordinary_case_family', '', ('interaction_constitution:linear_elimination',)),
    ('LAT-L', 'L', 'ordinary_case_family', '', ('interaction_constitution:quantum_context_return',)),
    ('LAT-M', 'M', 'ordinary_case_family', '', ('interaction_constitution:rlc_mechanical_return',)),
    ('LAT-N', 'N', 'ordinary_case_family', '', ('interaction_constitution:empty_source_not_zero',)),
    ('LAT-O', 'O', 'ordinary_case_family', '', ('interaction_constitution:join_projection_order',)),
    ('LAT-P', 'P', 'ordinary_case_family', '', ('interaction_constitution:port_dual_transport',)),
    ('LAT-Q', 'Q', 'ordinary_case_family', '', ('interaction_constitution:passive_storage_balance',)),
    ('LAT-R', 'R', 'ordinary_case_family', '', ('interaction_constitution:finite_return', 'magnetic:section_independent_calibration', 'magnetic:nonlinear_feedforward_composes')),
    ('LAT-S', 'S', 'ordinary_case_family', '', ('interaction_constitution:quantum_channel_admission',)),
    ('LAT-T', 'T', 'ordinary_case_family', '', ('interaction_constitution:regular_lift_counterexample',)),
    ('LAT-U', 'U', 'ordinary_case_family', '', ('interaction_constitution:ancilla_counterexample',)),
    ('LAT-V', 'V', 'ordinary_case_family', '', ('interaction_constitution:port_dual_transport', 'magnetic:common_reference_return', 'magnetic:magnetic_absolute_scale_return')),
    ('LAT-W', 'W', 'ordinary_case_family', '', ('interaction_constitution:thermochemical_sign',)),
    ('LAT-X', 'X', 'ordinary_case_family', '', ('interaction_constitution:maxwell_flux_bound',)),
    ('LAT-Y', 'Y', 'ordinary_case_family', '', ('interaction_constitution:finite_return',)),
    ('LAT-Z', 'Z', 'ordinary_case_family', '', ('interaction_constitution:holonomy_not_emission',)),
    ('GR-alpha', 'alpha', 'ordinary_case_family', '', ('interaction_constitution:dependent_constants',)),
    ('GR-beta', 'beta', 'ordinary_case_family', '', ('interaction_constitution:thermochemical_sign',)),
    ('GR-gamma', 'gamma', 'ordinary_case_family', '', ('interaction_constitution:energy_coercive_bound',)),
    ('GR-delta', 'delta', 'ordinary_case_family', '', ('interaction_constitution:action_coefficient_return',)),
    ('GR-epsilon', 'epsilon', 'ordinary_case_family', '', ('interaction_constitution:dependent_constants',)),
    ('GR-zeta', 'zeta', 'ordinary_case_family', '', ('interaction_constitution:rlc_mechanical_return',)),
    ('GR-eta', 'eta', 'ordinary_case_family', '', ('interaction_constitution:passive_storage_balance',)),
    ('GR-theta', 'theta', 'ordinary_case_family', '', ('interaction_constitution:quantum_context_return',)),
    ('GR-iota', 'iota', 'ordinary_case_family', '', ('interaction_constitution:port_dual_transport',)),
    ('GR-kappa', 'kappa', 'ordinary_case_family', '', ('interaction_constitution:thermochemical_sign',)),
    ('GR-lambda', 'lambda', 'ordinary_case_family', '', ('interaction_constitution:cosmological_units', 'magnetic:nonlinear_energy_coenergy', 'magnetic:sensor_law_not_storage_law')),
    ('GR-mu', 'mu', 'ordinary_case_family', '', ('interaction_constitution:thermochemical_sign',)),
    ('GR-nu', 'nu', 'ordinary_case_family', '', ('interaction_constitution:atomic_dependencies',)),
    ('GR-xi', 'xi', 'ordinary_case_family', '', ('interaction_constitution:admission_joint_parameters',)),
    ('GR-omicron', 'omicron', 'ordinary_case_family', '', ('interaction_constitution:alphabet_encoding_return',)),
    ('GR-pi', 'pi', 'ordinary_case_family', '', ('interaction_constitution:cosmological_units',)),
    ('GR-rho', 'rho', 'ordinary_case_family', '', ('interaction_constitution:quantum_gram_bound',)),
    ('GR-sigma', 'sigma', 'ordinary_case_family', '', ('interaction_constitution:passive_storage_balance',)),
    ('GR-tau', 'tau', 'ordinary_case_family', '', ('interaction_constitution:port_dual_transport',)),
    ('GR-upsilon', 'upsilon', 'ordinary_case_family', '', ('interaction_constitution:alphabet_encoding_return',)),
    ('GR-phi', 'phi', 'ordinary_case_family', '', ('interaction_constitution:holonomy_not_emission', 'magnetic:cycle_flux_return', 'magnetic:mutual_energy_cross_terms')),
    ('GR-chi', 'chi', 'ordinary_case_family', '', ('interaction_constitution:finite_return',)),
    ('GR-psi', 'psi', 'ordinary_case_family', '', ('interaction_constitution:quantum_context_return',)),
    ('GR-omega', 'omega', 'ordinary_case_family', '', ('interaction_constitution:quantum_context_return',)),
    ('VAR-epsilon', 'epsilon', 'technical_variant_branch', 'GR-epsilon', ('interaction_constitution:alphabet_encoding_return',)),
    ('VAR-theta', 'theta', 'technical_variant_branch', 'GR-theta', ('interaction_constitution:alphabet_encoding_return',)),
    ('VAR-kappa', 'kappa', 'technical_variant_branch', 'GR-kappa', ('interaction_constitution:alphabet_encoding_return',)),
    ('VAR-pi', 'pi', 'technical_variant_branch', 'GR-pi', ('interaction_constitution:alphabet_encoding_return',)),
    ('VAR-rho', 'rho', 'technical_variant_branch', 'GR-rho', ('interaction_constitution:alphabet_encoding_return',)),
    ('VAR-phi', 'phi', 'technical_variant_branch', 'GR-phi', ('interaction_constitution:alphabet_encoding_return',)))


ALPHABET_SCENE_REFS = tuple(sorted({
    scene_ref
    for _, _, _, _, scene_refs in ALPHABET_ROLE_RECORDS
    for scene_ref in scene_refs
}))
ALPHABET_ROLE_BY_ID = {record[0]: record for record in ALPHABET_ROLE_RECORDS}

ROLE_OPERATIONAL_NAMES = {
    'LAT-A': 'Channel Admission, Coordinate Frame Datum & Case Bit Split',
    'LAT-B': 'Radix Base, Buffer Capacity & Bridge Coupling',
    'LAT-C': 'Light Speed, Capacitance, Carry & Container Closure',
    'LAT-D': 'Directed Difference, Divisor Lattice & Signed Contrast',
    'LAT-E': 'Excluded Horizon, Elementary Charge & Euler Base',
    'LAT-F': 'Port Flow, Floor Fiber & Fourier Transform',
    'LAT-G': 'Gauge Connection, Greatest Common Divisor & Ground Offset',
    'LAT-H': 'Parity-Check Syndrome, Compatible Horizon & Planck Action',
    'LAT-I': 'Identity Operator, Instance Resolution & Intersection',
    'LAT-J': 'Relational Join, Carry Jump & Skew Symplectic Coupling',
    'LAT-K': 'Algebraic Kernel, Floor Incidence & Boltzmann Coupling',
    'LAT-L': 'Inductive Linkage, Logarithm & Least Common Multiple',
    'LAT-M': 'Modulus, Ternary Gain & Coupled Mass',
    'LAT-N': 'Logical Complement, Forbidden Joint Pairs & Null-Domain Separation',
    'LAT-O': 'Origin, Cyclic Orbit & Zero-Mirror Channel',
    'LAT-P': 'Primary Projection, Momentum & Prime Modulus',
    'LAT-Q': 'Floor Quotient, Query Channel & Complementary Projector',
    'LAT-R': 'Euclidean Remainder, Section Residual & Telescoping Return',
    'LAT-S': 'Canonical Section, Kraus Damping & Prefix Summation',
    'LAT-T': 'Signed Transition Matrix, Time Reversal & Matrix Trace',
    'LAT-U': 'Congruence Representative, Step Coordinate & Ancilla Lift',
    'LAT-V': 'Differential Potential, Prime Valuation & Vinculum Vertex',
    'LAT-W': 'Binary Run Scale, Walsh Weight & Thermodynamic Work',
    'LAT-X': 'Bitwise Exclusive-OR, Poynting Cross-Flux & Unknown Coordinate',
    'LAT-Y': 'Phase-Shifted Yield, Branching Tree & Converse Channel',
    'LAT-Z': 'Integer Ring, Zero-Holonomy Loop & Modulo Mirror',
    'GR-alpha': 'Fine-Structure Coupling, Composition Ground Shift & Primitive Root',
    'GR-beta': 'Inverse Temperature, Gap-Slot Offset & Affine Ground Bit',
    'GR-gamma': 'Bitwise Carry Overlap, Coercive Stiffness & Factorial Continuation',
    'GR-delta': 'Cycle Coboundary, Finite Difference & Singular Bifurcation',
    'GR-epsilon': 'Syndrome Coset Leader, Vacuum Permittivity & Section Error',
    'GR-zeta': 'Divisor-Poset Cumulation, Gauss Totient Identity & Damping Ratio',
    'GR-eta': "Two's-Complement Unit Negation, Sign Extension & Damping Efficiency",
    'GR-theta': 'Constrained Simplex Sum, Bloch Polar Angle & Jacobi Theta Series',
    'GR-iota': 'Bitmask Intersection, Kernel Fiber Inclusion & Incidence Weight',
    'GR-kappa': 'Hamming Codeword Center, Floor-Step Incidence & Thermal Conductivity',
    'GR-lambda': 'Carmichael Unit Exponent, Nonlinear Flux Linkage & Coenergy Split',
    'GR-mu': 'Mobius Divisor Inversion, Squarefree Sieve & Reduced Mass',
    'GR-nu': 'Prime-Adic Valuation, Kummer Carry Valuation & Atomic Frequency',
    'GR-xi': 'Transverse Channel Fluctuation, Mixed Defect & Parity Mismatch',
    'GR-omicron': 'Cross-Script Homograph Witness & Pre-Seam Greek Case Boundary',
    'GR-pi': 'Prime-Subset Product, Circle Ratio & Post-Seam XOR Carry Jump',
    'GR-rho': 'Modular Multiplication Residue, Euclidean Quotient Pair & Gram Norm',
    'GR-sigma': 'Cyclic Permutation, Summation & Final-Sigma Context Split',
    'GR-tau': 'Divisor Multiplicity Count, Floor-Table Row Sum & Transit Scale',
    'GR-upsilon': 'Four-Way Latin Vowel-Consonant Ancestor & High-Block Case Pair',
    'GR-phi': 'Euler Totient, Cyclotomic Polynomial & Mutual Inductance Flux',
    'GR-chi': 'Signed Parity Character, Walsh Transform & Grounded Harmonic Ratio',
    'GR-psi': 'Dyadic Shift-and-Append Bijection & Quantum State Amplitude',
    'GR-omega': 'Distinct-Prime Support Count, Radical Core & Precession Frequency',
    'VAR-epsilon': 'Lunate Epsilon Symbol & Unpaired Syndrome-Tolerance Branch',
    'VAR-theta': 'Script Theta Symbol & Chebyshev Prime-Logarithm Branch',
    'VAR-kappa': 'Curly Kappa Symbol & Constitutive Susceptibility Branch',
    'VAR-pi': 'Curly Pi Symbol & Orbital Perihelion Parameter Branch',
    'VAR-rho': 'Tailed Rho Symbol & Spectral-Metric Radius Branch',
    'VAR-phi': 'Straight Phi Symbol & ISO Phase-Flux Inscription Branch',
}

LATIN_UPPER = tuple('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
LATIN_LOWER = tuple('abcdefghijklmnopqrstuvwxyz')
GREEK_UPPER_CODEPOINTS = tuple(range(0x0391, 0x03A2)) + tuple(range(0x03A3, 0x03AA))
GREEK_LOWER_CODEPOINTS = tuple(range(0x03B1, 0x03C2)) + tuple(range(0x03C3, 0x03CA))
GREEK_VARIANTS = (
    (0x03F5, 'VAR-epsilon'), (0x03D1, 'VAR-theta'),
    (0x03F0, 'VAR-kappa'), (0x03D6, 'VAR-pi'),
    (0x03F1, 'VAR-rho'), (0x03D5, 'VAR-phi'))

CONSTANT_SLOT_BINDINGS = {
    'pi': ('GR-pi',), 'ell': ('LAT-L',), 'zeta': ('GR-zeta',),
    'G': ('LAT-G',), 'S': ('LAT-S',), 'c': ('LAT-C',),
    'h': ('LAT-H',), 'k': ('LAT-K',), 'sigma': ('GR-sigma',),
    'alpha': ('GR-alpha',), 'e': ('LAT-E',),
    'epsilon': ('GR-epsilon',), 'Rinfty': ('LAT-R',),
    'me': ('LAT-M', 'LAT-E'), 'NA': ('LAT-N', 'LAT-A'),
    'Rgas': ('LAT-R',),
}

PHYSICAL_CONSTANT_SERIALIZATIONS = (
    ('Delta_nu_Cs', '9192631770', 'Hz', True, '',
     ('GR-delta', 'GR-nu', 'LAT-C', 'LAT-S')),
    ('c', '299792458', 'm s^-1', True, '', ('LAT-C',)),
    ('h', '6.62607015e-34', 'J s', True, '', ('LAT-H',)),
    ('e_charge', '1.602176634e-19', 'C', True, '', ('LAT-E',)),
    ('kB', '1.380649e-23', 'J K^-1', True, '', ('LAT-K', 'LAT-B')),
    ('N_A', '6.02214076e23', 'mol^-1', True, '', ('LAT-N', 'LAT-A')),
    ('K_cd', '683', 'lm W^-1', True, '', ('LAT-K', 'LAT-C', 'LAT-D')),
    ('alpha', '7.2973525643e-3', '1', False, '1.1e-12', ('GR-alpha',)),
    ('m_e', '9.1093837139e-31', 'kg', False, '2.8e-40', ('LAT-M', 'LAT-E')),
    ('m_p_over_m_e', '1836.152673426', '1', False, '3.2e-8',
     ('LAT-M', 'LAT-P', 'LAT-E')),
    ('mu0', '1.25663706127e-6', 'N A^-2', False, '2.0e-16', ('GR-mu',)),
    ('eps0', '8.8541878188e-12', 'F m^-1', False, '1.4e-21', ('GR-epsilon',)),
    ('G_F', '1.1663787e-5', 'GeV^-2', False, '6e-12', ('LAT-G', 'LAT-F')))

GREEK_OPERATOR_NAMES = (
    'Phi', 'phi', 'zeta', 'mu', 'lambda', 'tau', 'omega', 'nu_p',
    'rho', 'chi', 'Delta', 'epsilon', 'kappa', 'sigma', 'psi',
    'Pi_prod', 'Sigma_sum', 'Iota_incidence', 'Gamma_overlap',
    'Eta_unit', 'Theta_total')


def matrix_multiply(A, B):
    return tuple(tuple(
        sum(A[i][k] * B[k][j] for k in range(len(B)))
        for j in range(len(B[0])))
        for i in range(len(A)))


def matrix_add(A, B):
    return tuple(tuple(x + y for x, y in zip(a, b)) for a, b in zip(A, B))


def matrix_transpose(A):
    return tuple(zip(*A))


def determinant(A):
    """Exact determinant by Fraction elimination."""
    M = [list(map(Fraction, row)) for row in A]
    n = len(M)
    value = Fraction(1)
    for i in range(n):
        pivot = next((r for r in range(i, n) if M[r][i]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != i:
            M[i], M[pivot] = M[pivot], M[i]
            value = -value
        p = M[i][i]
        value *= p
        for j in range(i, n):
            M[i][j] /= p
        for r in range(i + 1, n):
            factor = M[r][i]
            for j in range(i, n):
                M[r][j] -= factor * M[i][j]
    return value


def yukawa_signs(alpha, beta, gamma):
    a = -1 if alpha else 1
    b = -1 if beta else 1
    c = -1 if gamma else 1
    return (a, a * c, a * c, b, b * c, c)


def truth_affine_word(word):
    """Existing truth packing (f00,f01,f10,f11), f11 least significant.

    The affine seat word uses beta=f00 and the retained response
    (f00 XOR f11,f00 XOR f01,f10 XOR f11). This is a local equation,
    not a code assigned to arbitrary characters or physical scenes.
    """
    if type(word) is not int or not 0 <= word < 16:
        raise ValueError('require the supplied four-bit truth word')
    a,b,c,d = ((word >> j)&1 for j in (3,2,1,0))
    response = 4*(a^d)+2*(a^b)+(c^d)
    return sum((a^(_popcount(response&z)%2)) << z for z in range(8))


def affine_truth_word(code):
    """Exact inverse on the existing sixteen affine words."""
    if type(code) is not int or not 0 <= code < 256:
        raise ValueError('require an eight-seat word')
    a = code&1
    r = sum((a^((code>>z)&1))*z for z in (1,2,4))
    delta,tau0,tau1 = ((r>>j)&1 for j in (2,1,0))
    word = 8*a+4*(a^tau0)+2*(a^delta^tau1)+(a^delta)
    if truth_affine_word(word) != code:
        raise ValueError('outside the supplied affine family')
    return word


def hamming_truth_readings(word):
    """Same native word as (truth,syndrome); neither alone is its replacement."""
    c,s,_ = hamming7_return(word)
    return affine_truth_word(2*c+(_popcount(c)%2)),s


def hamming_truth_inverse(truth, syndrome):
    if type(syndrome) is not int or not 0 <= syndrome < 8:
        raise ValueError('require the native syndrome')
    leader = 0 if syndrome == 0 else 1 << (syndrome-1)
    return (truth_affine_word(truth)>>1)^leader


def binary_linear_image(columns, word):
    """Evaluate supplied binary columns; no closure assigned to another scene."""
    columns = tuple(columns)
    if type(word) is not int or not 0 <= word < 1 << len(columns):
        raise ValueError('word outside the column domain')
    result = 0
    for j,column in enumerate(columns):
        if word >> j & 1:
            result ^= column
    return result


def dot(left, right):
    return sum(x * y for x, y in zip(left, right))


def alphabet_role_map():
    """Return the 56 source-bound records by their stable source IDs."""
    return dict(ALPHABET_ROLE_BY_ID)


def role_scene_refs(role_id):
    """Exact checked-scene references recorded for one alphabet occurrence."""
    try:
        return ALPHABET_ROLE_BY_ID[role_id][4]
    except KeyError as exc:
        raise ValueError("unknown alphabet role") from exc


def _cross2(left, right):
    return left[0] * right[1] - left[1] * right[0]


def calibrated_rlc_state(alpha, beta, v, dv, current):
    """Actual current calibration at nonzero voltage derivative.

    Readings are C,L,r,q,i,flux,energy. The zero-rate family is retained by
    magnetic_absolute_scale_return; it is not a unique calibration here.
    Finite floats denote their exact represented values, as in the joint
    history solver; no intermediate rounding changes the constitutive law.
    """
    alpha,beta,v,dv,current=_represented_values((alpha,beta,v,dv,current))
    if not dv:
        raise ValueError('zero derivative retains a scale family, not a unique state')
    C = Fraction(current)/dv
    if C <= 0 or alpha <= 0 or beta < 0:
        raise ValueError('incompatible passive RLC calibration')
    return (C,alpha/C,beta/C,C*v,current,alpha*dv,C*(v*v+alpha*dv*dv)/2)


def polynomial_storage_relation(currents, terms, reference=0, variation=None):
    """Joint conservative constitutive readings of a supplied polynomial P.

    terms contains (exponent_tuple, coefficient), with P=sum a_p*i**p.
    flux=d_i P, coenergy=P-reference, energy=i.flux-coenergy. Neither
    positivity nor an invertible current/flux law is inferred from these
    equations. Duplicate monomials are combined; dimension and degree come
    from the supplied law, not a fixed instrument or code.

    variation=(delta_currents, delta_terms, delta_reference) is a tangent
    variation, not a finite endpoint difference or an assumed time direction.
    delta_terms may include coefficients zero in P but changing at this point.
    Its parameter contribution is delta_a P-delta_reference; the whole law
    gives delta_energy=i.delta_flux-parameter_contribution.

    Each output, including its reference term, is reduced as a complete
    polynomial before evaluation. A common parameter-only addition to P and
    reference, with its same variation, changes none of these outputs.
    Coordinates absent from its support need no value; None is permitted
    only there. A changed law or tangent may restore that dependency.
    Finite Python floats retain their exact represented values throughout
    coefficient collection and substitution; no intermediate rounding is
    allowed to manufacture a zero. This adds no measurement precision.
    """
    currents=tuple(currents); n=len(currents)

    def polynomial(data):
        result={}
        for powers,coefficient in data:
            powers=tuple(powers)
            if len(powers)!=n or any(type(p) is not int or p<0 for p in powers):
                raise ValueError('one nonnegative integer exponent per current required')
            coefficient=Fraction(coefficient) if isinstance(coefficient,float) else coefficient
            result[powers]=result.get(powers,0)+coefficient
        return {p:a for p,a in result.items() if a!=0}

    def derivative(data,j):
        return {p[:j]+(p[j]-1,)+p[j+1:]:a*p[j]
                for p,a in data.items() if p[j]}

    def value(data, coordinates=currents):
        result=0
        for powers,a in data.items():
            if a==0: continue
            used=tuple((i,p) for i,p in zip(coordinates,powers) if p)
            if any(i is None for i,p in used):
                raise ValueError('unavailable coordinate required by reduced constitutive equation')
            result+=a*prod((Fraction(i) if isinstance(i,float) else i)**p for i,p in used)
        return result

    def degree_reading(data, offset=0):
        return {p:a*(sum(p)-offset) for p,a in data.items()
                if sum(p)!=offset}

    def with_constant(data, constant):
        result=dict(data)
        powers=(0,)*n
        constant=Fraction(constant) if isinstance(constant,float) else constant
        result[powers]=result.get(powers,0)+constant
        return result

    def tangent(data, changes, coordinates):
        # Directions are variables too: zero partial derivatives must not
        # require unavailable directions or evaluate zero times NaN.
        terms={p+(0,)*n:a for p,a in changes.items()}
        for j in range(n):
            direction=tuple(int(k==j) for k in range(n))
            for p,a in derivative(data,j).items():
                powers=p+direction
                terms[powers]=terms.get(powers,0)+a
        return value(terms, coordinates)

    P=polynomial(terms)
    gradients=tuple(derivative(P,j) for j in range(n))
    flux=tuple(value(g) for g in gradients)
    coenergy_polynomial=with_constant(P,-reference)
    product_value=value(degree_reading(P))
    energy_polynomial=with_constant(degree_reading(P,1),reference)
    record=dict(flux=flux,energy=value(energy_polynomial),
                coenergy=value(coenergy_polynomial),current_flux_product=product_value)
    if variation is not None:
        di,da,de=variation; di=tuple(di)
        if len(di)!=n:
            raise ValueError('current variation must use the same labels')
        dP=polynomial(da)
        coordinates=currents+di
        dflux=tuple(tangent(g,derivative(dP,j),coordinates)
                    for j,g in enumerate(gradients))
        parameter_polynomial=with_constant(dP,-de)
        energy_change=with_constant(degree_reading(dP,1),de)
        record.update(flux_variation=dflux,
            coenergy_variation=tangent(coenergy_polynomial,parameter_polynomial,coordinates),
            energy_variation=tangent(energy_polynomial,energy_change,coordinates),
            parameter_contribution=value(parameter_polynomial))
    return record


def grounded_history_relation(samples, *, continuation=False):
    """Complete real (chi,g) relation of all supplied consecutive samples.

    Every interior occurrence obeys 2*y_i*chi+b=y_(i-1)+y_(i+1),
    with the SAME b=2*(1-chi)*g. This is the existing exact linear relation
    together with its nonlinear parameter identity, not independent window
    fits. Fewer than three samples impose no equation on chi,g. No frequency
    range is inferred; supplied domains intersect this complete family.

    continuation=True additionally classifies the next sample and whether
    the entire forward continuation is determined on this SAME parameter
    family. Its first_undetermined_index is an absolute zero-based sample
    index, not a chosen prediction horizon. An empty family has no prediction.
    Multiple parameter descriptions can determine one whole continuation;
    conversely one fixed next sample need not determine the following one.
    The next-sample image is a singleton, all reals, or all reals except one
    value. No stochastic, periodic or frequency interpretation is imposed.
    Omission of continuation preserves the original parameter-only schema.
    """
    samples=tuple(map(Fraction,samples))

    def finish(record):
        if not continuation:
            return record
        n=len(samples); kind=record['kind']
        if kind=='empty':
            future=dict(status='empty',next=dict(kind='empty'),
                        first_undetermined_index=None)
        elif n<3:
            future=dict(status='undetermined',next=dict(kind='all-real'),
                        first_undetermined_index=n)
        elif kind in ('unique','fixed_chi_free_ground'):
            chi=record['chi']
            b=2*(1-chi)*record['g'] if kind=='unique' else Fraction(0)
            future=dict(status='determined',
                next=dict(kind='singleton',value=2*chi*samples[-1]+b-samples[-2]),
                first_undetermined_index=None,
                recurrence_coefficients=(2*chi,b))
        else:
            # Rank-one linear relation: b=q-2*c*chi. Only chi=1 can be
            # excluded by the ground identity; no interval is fitted.
            c=samples[1]; q=samples[0]+samples[2]
            slope=2*(samples[-1]-c); intercept=q-samples[-2]
            excluded=(Fraction(1),) if q!=2*c else ()
            if slope:
                image=(dict(kind='all-real-except',excluded=(slope+intercept,))
                       if excluded else dict(kind='all-real'))
                first=n
            else:
                image=dict(kind='singleton',value=intercept)
                first=None if all(y==c for y in samples) else n+1
            future=dict(status='determined' if first is None else 'undetermined',
                next=image,first_undetermined_index=first,
                next_affine_in_chi=(slope,intercept),excluded_chi=excluded)
            if first is None:
                future['constant_continuation']=c
        return dict(record,continuation=future)

    rows=tuple((2*samples[i],1) for i in range(1,len(samples)-1))
    rhs=tuple(samples[i-1]+samples[i+1] for i in range(1,len(samples)-1))
    if not rows:
        return finish(dict(kind='unrestricted'))
    linear=exact_evaluation(rows,2,reading=rhs)
    if not linear['compatible']:
        return finish(dict(kind='empty'))
    if linear['rank']==2:
        chi,b=linear['particular']
        if chi==1:
            return finish(dict(kind='fixed_chi_free_ground' if b==0 else 'empty',chi=chi))
        return finish(dict(kind='unique',chi=chi,g=b/(2*(1-chi))))
    # Rank one: every interior value is c and every neighbor sum is q.
    c=samples[1];product=rhs[0]-2*c
    if product:
        return finish(dict(kind='joint_curve',excluded_chi=Fraction(1),
                    ground_reference=c,product=product,
                    equation='2*(1-chi)*(g-ground_reference)=product'))
    return finish(dict(kind='union',branches=(dict(chi=Fraction(1),g='free'),
                                      dict(chi='free',g=c))))


def rlc_history_relation(samples, *, currents=None, energies=None):
    """All (alpha=L*C,beta=r*C) from actual (u,v,v_dot,v_ddot) rows.

    currents, when supplied, maps original sample indices to measured current
    values. Every C*v_dot=i uses the SAME positive C, including at zero
    derivative. Unspecified currents are not zero and introduce no equation.
    The complete family is alpha=L*C, beta=r*C, C>0, L>0, r>=0 together
    with every voltage/current equation. Fixing C does not in general fix
    alpha,beta. Without currents, the original voltage-family view is retained.

    With energies supplied, all observations instead share the linear law in
    (alpha,beta,s=1/C): alpha*v_ddot+beta*v_dot=u-v,
    i*s=v_dot and alpha*v_dot**2-2*E*s=-v**2. The full affine solution and
    alpha>0,beta>=0,s>0 inequalities specify exactly all passive completions.
    The inverse is C=1/s,L=alpha*s,r=beta*s. Empty energy mappings still
    request this joint view; omission preserves the original result schema.
    The particular solution is an affine base, not a selected passive state;
    the retained parameter inequalities apply to it and its directions jointly.
    """
    samples=tuple(tuple(map(Fraction,row)) for row in samples)
    if any(len(row)!=4 for row in samples):
        raise ValueError('require (u,v,v_dot,v_ddot) per history occurrence')
    if energies is not None:
        observations=[]
        for kind,values in (('current',currents),('energy',energies)):
            supplied={} if values is None else dict(values)
            if any(type(j) is not int or not 0<=j<len(samples) for j in supplied):
                raise ValueError(kind+' must address an original history sample')
            observations.append(tuple((j,Fraction(value)) for j,value in sorted(supplied.items())))
        A=[(ddv,dv,Fraction(0)) for u,v,dv,ddv in samples]
        b=[u-v for u,v,dv,ddv in samples]
        addresses=[('voltage',j) for j in range(len(samples))]
        for j,current in observations[0]:
            A.append((Fraction(0),Fraction(0),current)); b.append(samples[j][2])
            addresses.append(('current',j))
        for j,energy in observations[1]:
            u,v,dv,ddv=samples[j]
            A.append((dv*dv,Fraction(0),-2*energy)); b.append(-v*v)
            addresses.append(('energy',j))
        law=exact_evaluation(tuple(A),3,reading=tuple(b))
        inequalities=()
        passive=False
        if law['compatible']:
            p=law['particular']; directions=law['nullspace']
            # Each row means constant + coefficients.parameters >= 0,
            # or > 0 when strict. These are the SAME affine solution.
            inequalities=tuple((tuple(d[j] for d in directions),p[j],strict)
                               for j,strict in enumerate((True,False,True)))
            reduced=list(inequalities)
            # Exact existential elimination of at most three free parameters.
            # Combining bounds is strict when either participating bound is.
            for _ in directions:
                positive=[row for row in reduced if row[0][0]>0]
                negative=[row for row in reduced if row[0][0]<0]
                next_rows=[(c[1:],v,s) for c,v,s in reduced if c[0]==0]
                for pc,pv,ps in positive:
                    for nc,nv,ns in negative:
                        next_rows.append((tuple(pc[0]*n-nc[0]*p for p,n in zip(pc[1:],nc[1:])),
                                          pc[0]*nv-nc[0]*pv,ps or ns))
                reduced=next_rows
            passive=all(v>0 if strict else v>=0 for _,v,strict in reduced)
        return dict(coordinates=('alpha','beta','inverse_C'),
            equations=tuple(zip(map(tuple,A),b)),equation_addresses=tuple(addresses),
            rank=law['rank'],particular=law['particular'],directions=law['nullspace'],
            annihilator=law['annihilator'],compatibility_residual=law['compatibility_residual'],
            compatible=law['compatible'],passive=passive,
            passive_parameter_inequalities=inequalities,
            passive_constraints=('alpha>0','beta>=0','inverse_C>0'),
            physical_parameters=('C*inverse_C=1','L=alpha*inverse_C','r=beta*inverse_C'))
    A=tuple((ddv,dv) for u,v,dv,ddv in samples)
    b=tuple(u-v for u,v,dv,ddv in samples)
    kernel=exact_evaluation(A,2,reading=b)
    result=dict(rank=kernel['rank'],directions=kernel['nullspace'],
                equations=tuple(zip(A,b)),passive_constraints=('alpha>0','beta>=0'),
                annihilator=kernel['annihilator'],
                compatibility_residual=kernel['compatibility_residual'])

    def joint(record):
        if currents is None:
            return record
        supplied=dict(currents)
        if any(type(j) is not int or not 0<=j<len(samples) for j in supplied):
            raise ValueError('current calibration must address an original history sample')
        supplied={j:Fraction(value) for j,value in sorted(supplied.items())}
        equations=tuple((j,samples[j][2],value) for j,value in supplied.items())
        scale=exact_evaluation(tuple((dv,) for j,dv,value in equations),1,
                               reading=tuple(value for j,dv,value in equations))
        positive=scale['compatible'] and (scale['rank']==0 or scale['particular'][0]>0)
        calibration=dict(equations=equations,rank=scale['rank'],
            particular=scale['particular'],directions=scale['nullspace'],
            annihilator=scale['annihilator'],
            compatibility_residual=scale['compatibility_residual'],
            positive=positive,constraint='C>0')
        return dict(record,voltage_passive=record['passive'],calibration=calibration,
            passive=record['passive'] and positive,
            physical_parameters=('L*C=alpha','r*C=beta','C>0','L>0','r>=0'))

    if not kernel['compatible']:
        return joint(dict(result,particular=None,passive=False))
    p=kernel['particular']
    result['particular']=p
    if kernel['rank']==2:
        return joint(dict(result,passive=p[0]>0 and p[1]>=0))
    if kernel['rank']==0:
        return joint(dict(result,passive=True,passive_family='alpha>0, beta>=0'))
    direction=kernel['nullspace'][0]
    lower=upper=None; lower_open=upper_open=False; feasible=True
    for value,slope,strict in zip(p,direction,(True,False)):
        if slope==0:
            feasible &= value>0 if strict else value>=0
            continue
        bound=-value/slope
        if slope>0:
            if lower is None or bound>lower: lower,lower_open=bound,strict
            elif bound==lower: lower_open |= strict
        else:
            if upper is None or bound<upper: upper,upper_open=bound,strict
            elif bound==upper: upper_open |= strict
    if lower is not None and upper is not None:
        feasible &= lower<upper or (lower==upper and not lower_open and not upper_open)
    return joint(dict(result,passive=bool(feasible),parameter_interval=(lower,upper),
                      open_endpoints=(lower_open,upper_open)))


def amplitude_damping_output(state, survival):
    """The supplied channel law on any exact represented Bloch state.

    This is the existing density-matrix reading, not a radial trajectory.
    The domain is x*x+y*y+z*z<=1 and 0<=s<=1. Finite floats retain their
    represented rational values; invalid states are not clipped to the domain.
    """
    x,y,z=map(Fraction,state)
    s=Fraction(survival)
    if not 0<=s<=1 or x*x+y*y+z*z>1:
        raise ValueError('outside the amplitude-damping state/parameter domain')
    return s*x,s*y,1-s*s+s*s*z


def amplitude_damping_relation(output, *, survival=None, input_state=None):
    """Complete input/amplitude alternatives for one channel output.

    For output (X,Y,Z), put h=1-Z and a=2*h-X*X-Y*Y. At s>0,
    s*x=X, s*y=Y, s*s*(1-z)=h and a*s*s>=h*h are necessary and
    sufficient. No sampled states determine these alternatives. Unknown s
    is retained by its exact squared interval, not a rounded square root.
    The ground output includes s=0 with EVERY density state, together with
    s>0 and ground input. It is not a single selected input or independent
    population/coherence intervals. A fixed s and/or input restricts this
    same relation. A diagonal input may fix s*s without a rational s;
    that exact squared value remains the result, not a fitted square root.
    """
    X,Y,Z=map(Fraction,output)
    output=(X,Y,Z)
    s=None if survival is None else Fraction(survival)
    base=dict(output=output)
    if X*X+Y*Y+Z*Z>1 or (s is not None and not 0<=s<=1):
        return dict(base,kind='empty')
    h=1-Z
    if input_state is not None:
        x,y,z=map(Fraction,input_state)
        incoming=(x,y,z)
        base.update(input=incoming)
        if x*x+y*y+z*z>1:
            return dict(base,kind='empty')
        if s is not None:
            compatible=amplitude_damping_output(incoming,s)==output
            return dict(base,kind='unique' if compatible else 'empty',survival=s)
        if x or y:
            candidate=X/x if x else Y/y
            compatible=(0<=candidate<=1 and
                        amplitude_damping_output(incoming,candidate)==output)
            return dict(base,kind='unique' if compatible else 'empty',survival=candidate)
        if X or Y:
            return dict(base,kind='empty')
        if z==1:
            if Z!=1:
                return dict(base,kind='empty')
            return dict(base,kind='fixed_input',
                        survival_squared_interval=(Fraction(0),Fraction(1)),
                        open_endpoints=(False,False))
        squared=h/(1-z)
        if not 0<=squared<=1:
            return dict(base,kind='empty')
        return dict(base,kind='fixed_survival_squared',survival_squared=squared)
    if s==0:
        return dict(base,kind='all_inputs' if h==X==Y==0 else 'empty',
                    survival=s)
    if s is not None:
        if (2*h-X*X-Y*Y)*s*s<h*h:
            return dict(base,kind='empty',survival=s)
        return dict(base,kind='unique',survival=s,
                    input=(X/s,Y/s,1-h/(s*s)))
    if h==0:
        return dict(base,kind='union',branches=(
            dict(kind='all_inputs',survival=Fraction(0)),
            dict(kind='fixed_input',input=output,
                 survival_squared_interval=(Fraction(0),Fraction(1)),
                 open_endpoints=(True,False))))
    lower=h*h/(2*h-X*X-Y*Y)
    if lower==1:
        return dict(base,kind='unique',survival=Fraction(1),input=output)
    return dict(base,kind='parameterized',
                survival_squared_interval=(lower,Fraction(1)),
                open_endpoints=(False,False),
                input_equations=('s*x=X','s*y=Y','s*s*(1-z)=1-Z'))


def thermal_exchange_relation(temperatures, contacts):
    """Joint passive contact law on the supplied finite material incidences.

    temperatures maps each material label to its positive absolute temperature.
    Each contact is (address,left,right,kappa), kappa>=0, with a distinct
    address. Shared labels mean the SAME temperature in every contact.
    Parallel contacts and self-contacts retain their addresses. No geometry,
    evolution law, heat capacity, noise or unlisted contact is supplied here.

    J=kappa*(T_left-T_right), a=1/T_right-1/T_left, sigma=J*a.
    With B having -1 at left and +1 at right, beta=1/T and
    w=kappa*T_left*T_right, J=diag(w)*B*beta and sigma=beta^T*L*beta,
    L=B^T*diag(w)*B. This L depends on the SAME temperatures: it is not a
    separately assigned linear time generator. Its exact kernel is that of
    the active incidence rows. At fixed conductances, every zero-entropy
    temperature assignment is positive and constant on each active component.
    The returned nullspace describes these equality constraints; it is not
    permission to replace the positive temperature domain by a vector space.
    """
    source=tuple(temperatures.items())
    labels=tuple(label for label,_ in source)
    values=tuple(Fraction(value) for _,value in source)
    if any(value<=0 for value in values):
        raise ValueError('positive absolute temperatures required')
    slots={label:j for j,label in enumerate(labels)}
    contacts=tuple(contacts)
    addresses= set(); incidence=[]; active=[]; records=[]; weights=[]
    for address,left,right,kappa in contacts:
        if address in addresses or left not in slots or right not in slots:
            raise ValueError('distinct contact addresses and supplied material labels required')
        addresses.add(address)
        kappa=Fraction(kappa)
        if kappa<0:
            raise ValueError('passive contact requires nonnegative conductance')
        row=tuple(int(label==right)-int(label==left) for label in labels)
        hot,cold=values[slots[left]],values[slots[right]]
        flux=kappa*(hot-cold)
        affinity=1/cold-1/hot
        entropy=flux*affinity
        weight=kappa*hot*cold
        incidence.append(row); weights.append(weight)
        if kappa: active.append(row)
        records.append(dict(address=address,left=left,right=right,conductance=kappa,
            temperature_difference=hot-cold,flux=flux,inverse_temperature_difference=affinity,
            entropy_rate=entropy))
    n=len(labels)
    form=tuple(tuple(sum((w*b[i]*b[j] for w,b in zip(weights,incidence)),Fraction(0))
                     for j in range(n)) for i in range(n))
    influx=tuple(sum((b[j]*r['flux'] for b,r in zip(incidence,records)),Fraction(0))
                 for j in range(n))
    equilibrium=exact_evaluation(tuple(active),n)
    return dict(labels=labels,temperatures=values,contacts=tuple(records),
        incidence=tuple(incidence),active_incidence=tuple(active),
        inverse_temperatures=tuple(1/value for value in values),
        entropy_form=form,net_influx=influx,
        entropy_rate=sum((r['entropy_rate'] for r in records),Fraction(0)),
        equilibrium_rank=equilibrium['rank'],equilibrium_directions=equilibrium['nullspace'],
        equilibrium_domain='all T_i>0 and B_active*T=0 at the supplied conductances')


def integer_kernel_parity(matrix, columns=None):
    """Exact integer kernel read modulo two, not the kernel of reduced rows.

    Independent rational equations are cleared to integers. Halving a
    dependent row combination preserves their rational row space and
    terminates by descent of a nonzero maximal minor. The returned rows
    have independent reductions and characterize all parity lifts. This
    does not impose integrality on an otherwise real scene.
    """
    source = tuple(tuple(Fraction(x) for x in row) for row in matrix)
    columns = len(source[0]) if columns is None and source else (columns or 0)
    selected = exact_evaluation(source, columns)['independent_rows']
    rows = []
    for index in selected:
        r = source[index]
        denom = lcm(*(v.denominator for v in r))
        rows.append(tuple(int(denom*v) for v in r))
    halvings = 0
    while True:
        pivots = {}
        for i, row in enumerate(rows):
            bits = sum((v % 2) << j for j,v in enumerate(row))
            recipe = 1 << i
            while bits:
                pivot = bits.bit_length()-1
                if pivot not in pivots:
                    pivots[pivot] = bits, recipe
                    break
                known, preceding = pivots[pivot]
                bits ^= known
                recipe ^= preceding
            if not bits:
                # The recipe contains i and some earlier rows. Its sum
                # is even coordinatewise; replace only the participating i.
                dependent = tuple(rows[j] for j in range(i+1) if (recipe >> j) & 1)
                summed = tuple(sum(v) for v in zip(*dependent))
                if any(v % 2 for v in summed):
                    raise ArithmeticError("invalid parity dependency")
                rows[i] = tuple(v//2 for v in summed)
                halvings += 1
                break
        else:
            return dict(rows=tuple(rows), columns=columns,
                        parity_rows=tuple(tuple(v % 2 for v in r) for r in rows),
                        dimension=columns-len(rows), halvings=halvings)


def thermal_triangle_shared_conductance(rates, signs=None):
    """All common conductance regimes for actual three-site heat contacts.

    Edges are (0,1), (1,2), (0,2), in that order. None is an unread
    contrast; 0 is equality. Rates must be nonnegative. Each branch keeps
    the attainable sign tuple and conductance condition: fixed,
    positive (arbitrary positive), or closed (zero). A missing branch
    is incompatibility, not zero conductance. No other contacts are assumed.
    """
    rates = tuple(map(Fraction, rates))
    signs = (None,)*3 if signs is None else tuple(signs)
    if (len(rates) != 3 or len(signs) != 3 or any(s < 0 for s in rates)
            or any(s not in (None, -1, 0, 1) for s in signs)):
        raise ValueError("three addressed nonnegative rates and valid contrasts required")
    edges = ((0,1), (1,2), (0,2))
    possible = set()
    for h in product(range(3), repeat=3):
        profile = tuple((h[i]>h[j])-(h[i]<h[j]) for i,j in edges)
        if all(s is None or s == q for s,q in zip(signs,profile)):
            possible.add(profile)
    branches = []
    for profile in sorted(possible):
        if not any(rates):
            branches.append(dict(signs=profile, condition='closed', conductance=Fraction(0)))
            if not any(profile):
                branches.append(dict(signs=profile, condition='positive', conductance=None))
            continue
        if any(bool(s) != bool(rate) for s,rate in zip(profile,rates)):
            continue
        positive = [rate for rate in rates if rate]
        if len(positive) == 2 and positive[0] == positive[1]:
            branches.append(dict(signs=profile, condition='positive', conductance=None))
        elif len(positive) == 3:
            s, t, w = sorted(positive)
            d = w-s-t
            denom = d*d-4*s*t
            if d <= 0 or denom <= 0:
                continue
            # For the oriented edges (0,1), (1,2), (0,2), the largest
            # difference is the sum of the two others iff its sign
            # coefficient is the opposite of theirs in circuit closure.
            weights = (profile[0],profile[1],-profile[2])
            largest = rates.index(w)
            if any(weights[i] != -weights[largest] for i in range(3) if i != largest):
                continue
            branches.append(dict(signs=profile, condition='fixed', conductance=s*t*w/denom))
    return dict(rates=rates, signs=signs, branches=tuple(branches),
                compatible=bool(branches))



def thermal_shared_rate_families(labels, readings):
    """Positive entropy rates with actual shared unknown conductance groups.

    Each row is (address, left, right, group, positive_rate, sign).
    Every member of a group has the same positive rate and the SAME
    unknown positive conductance. None means unread sign; zero means a
    reported zero contrast and contradicts positive rate. Distinct groups
    need not have different conductances. Unequal rates within a group
    require a different, nonlinear system and are not accepted here.

    For every sign completion, B*z=C*a, a>0 in logarithmic temperatures.
    The returned group equations N*C*a=0 and temperature directions
    describe all realizations, while each admitted branch also provides
    one rational witness. No root, temperature unit or sign is prescribed.
    """
    labels, readings = tuple(labels), tuple(readings)
    if len(set(labels)) != len(labels):
        raise ValueError("distinct material labels required")
    addresses, rates, rows, signs = set(), {}, [], []
    B = []
    for address, left, right, group, rate, sign in readings:
        rate = Fraction(rate)
        if (address in addresses or left not in labels or right not in labels
                or rate <= 0 or sign not in (None, -1, 0, 1)):
            raise ValueError("distinct addressed contacts, positive rate and valid sign required")
        if group in rates and rates[group] != rate:
            raise ValueError("one common rate per conductance group required")
        rates[group] = rate
        addresses.add(address)
        rows.append((address, left, right, group, rate, sign))
        signs.append((-1, 1) if sign is None else (() if sign == 0 else (sign,)))
        B.append(tuple(int(v == left) - int(v == right) for v in labels))
    B, groups = tuple(B), tuple(rates)
    incidence = exact_evaluation(B, len(labels))
    N = incidence['annihilator']
    branches, m = [], len(groups)
    for completion in product(*signs):
        C = tuple(tuple(s if row[3] == g else 0 for g in groups)
                  for row, s in zip(rows, completion))
        A = tuple(tuple(sum(n[e]*C[e][j] for e in range(len(rows)))
                        for j in range(m)) for n in N)
        rank = exact_evaluation(A, m)['rank']
        ell = None
        # Homogeneity permits a>=1. A nonempty such polyhedron has an
        # extreme point (minimize sum(a)); full-rank active rows suffice.
        for fixed in combinations(range(m), m-rank):
            extra = tuple(tuple(int(j == i) for j in range(m)) for i in fixed)
            solved = exact_evaluation(A+extra, m,
                                      reading=(0,)*len(A)+(1,)*len(extra))
            if (solved['rank'] == m and solved['compatible']
                    and all(v >= 1 for v in solved['particular'])):
                ell = solved['particular']
                break
        entry = dict(signs=completion, group_incidence=C, group_equations=A,
                     compatible=ell is not None)
        if ell is not None:
            delta = tuple(sum(c*v for c,v in zip(row,ell)) for row in C)
            z = exact_evaluation(B, len(labels), reading=delta)['particular']
            D = lcm(*(v.denominator for v in ell+z))
            # Base 2 provides a rational physical witness only: all real
            # solutions of B*z=C*a with a>0 remain in the returned family.
            T = {v: Fraction(2)**int(D*w) for v,w in zip(labels,z)}
            ratios = {g: Fraction(2)**int(D*w) for g,w in zip(groups,ell)}
            k = {g: rates[g]/(q+1/q-2) for g,q in ratios.items()}
            native = thermal_exchange_relation(T, (
                (address,left,right,k[group]) for address,left,right,group,_,_ in rows))
            entry.update(group_parity=integer_kernel_parity(A,m),
                         group_log_direction=ell, temperature_log_particular=z,
                         witness_temperatures=T, witness_conductances=k,
                         witness_contacts=native['contacts'])
        branches.append(entry)
    return dict(labels=labels, readings=tuple(rows), groups=groups,
                group_rates=rates, incidence=B, annihilator=N,
                temperature_directions=incidence['nullspace'],
                branches=tuple(branches), compatible=any(b['compatible'] for b in branches))



def thermal_family(labels, readings, *, conducting=(), known=None):
    """All positive temperatures and nonnegative conductances for J and S.

    Each reading is (address, left, right, signed current, entropy rate).
    Conducting addresses require strictly positive conductance. Other
    conductances are free unless specified by address in known. Invalid input
    raises, incompatible data return None. Reciprocal levels in each component
    are offset + c, c > 0. Its shift_equations entry is None for free c or
    (b,d) for the unique positive root of c**2 + b*c + d = 0. The offsets
    use minimum zero for display only. No floating root selection is needed.
    """
    labels, readings = tuple(labels), tuple(readings)
    edges = {i: [] for i in labels}
    addresses = {row[0] for row in readings}
    conducting = set(conducting)
    known = {a:Fraction(k) for a,k in (known or {}).items()}
    if not known.keys() <= addresses or any(k < 0 for k in known.values()):
        raise ValueError("known conductances must be nonnegative and addressed")
    if (len(edges) != len(labels) or len(addresses) != len(readings)
            or not conducting <= addresses
            or any(i not in edges or j not in edges for _,i,j,_,_ in readings)):
        raise ValueError("distinct labels, contact addresses and known sites required")
    if any(known.get(a) == 0 for a in conducting):
        return None
    conducting.update(a for a,k in known.items() if k)
    products = []
    for address, i, j, current, rate in readings:
        current, rate = Fraction(current), Fraction(rate)
        if rate < 0 or bool(current) != bool(rate):
            return None
        if not current and address not in conducting:
            continue
        if current and address in known:
            products.append((i, j, known[address]*rate/current**2))
        delta = rate / current if current else Fraction(0)
        edges[i].append((j, delta))
        edges[j].append((i, -delta))
    parts, seen = [], set()
    for i in labels:
        if i in seen:
            continue
        level, todo = {i: Fraction(0)}, [i]
        while todo:
            a = todo.pop()
            for b, change in edges[a]:
                proposed = level[a] + change
                if b in level:
                    if level[b] != proposed:
                        return None
                else:
                    level[b] = proposed
                    todo.append(b)
        minimum = min(level.values())
        parts.append({a:v-minimum for a,v in level.items()})
        seen.update(level)
    # Retain every contact. With current zero, conductance must vanish
    # at unequal levels and is free (strictly positive if marked) at equality.
    equations = []
    for part in parts:
        equation = None
        for i,j,value in products:
            if i not in part:
                continue
            b, d = part[i]+part[j], part[i]*part[j]-value
            if d >= 0:
                return None
            if equation is None:
                equation = (b,d)
            elif equation != (b,d):
                # Common roots must satisfy the difference, a linear equation.
                B,D = equation
                if B == b:
                    return None
                c = (D-d)/(b-B)
                if c <= 0 or c*c + b*c + d:
                    return None
        equations.append(equation)
    return dict(offsets=tuple(parts), readings=readings, conducting=frozenset(conducting),
                known=known, shift_equations=tuple(equations))


def thermal_bounds(labels, contacts, measured):
    """Certified interval for the least entropy rate with partial temperatures.

    Unmeasured temperatures range over all positive values. The extension is
    a witness for the upper bound, not a prediction of thermal equilibrium.
    See SCENE_DOSSIER, 'What can a zero rate conceal?'.
    """
    labels, contacts = tuple(labels), tuple(contacts)
    if len(set(labels)) != len(labels) or not measured.keys() <= set(labels):
        raise ValueError("distinct materials and known measurement locations required")
    fixed = {i: Fraction(t) for i, t in measured.items()}
    # Reuse the native contact checks, including parallel addresses.
    trial = thermal_exchange_relation({i: fixed.get(i, 1) for i in labels}, contacts)
    active = [r for r in trial['contacts'] if r['conductance']]
    parts = {i: {i} for i in labels}
    extension = fixed.copy()
    costs = {}
    for edge in sorted(active, key=lambda r: r['conductance'], reverse=True):
        left, right = parts[edge['left']], parts[edge['right']]
        if left is right:
            continue
        for i in left & fixed.keys():
            for j in right & fixed.keys():
                x, y = fixed[i], fixed[j]
                costs[frozenset((i, j))] = edge['conductance'] * (x-y)**2 / (x*y)
        union = left | right
        level = next((fixed[i] for i in labels if i in union and i in fixed), None)
        for i in union:
            parts[i] = union
            if level is not None:
                extension.setdefault(i, level)
    witness = thermal_exchange_relation({i: extension.get(i, 1) for i in labels}, contacts)
    largest = max(costs.values(), default=Fraction(0))
    ratio = min(fixed.values()) / max(fixed.values()) if fixed else Fraction(1)
    return dict(costs=costs, lower=largest * ratio / max(1, len(labels)-1),
                upper=witness['entropy_rate'], witness=witness)


def chemical_exchange_relation(materials, reactions):
    """Positive reversible rates and one shared isothermal potential law.

    Each reaction is (address, stoichiometry, forward, backward), with its
    stoichiometry a mapping of supplied material labels to rational entries.
    Put J=f-b, r=f/b and v=mu/(R*T). The admitted shared-potential law is
    -N^T*v=log(r). Entropy/R is sum J*log(r), retained exactly, not rounded.
    Compatibility is equivalent to product r_j**c_j=1 for a rational basis
    of ker N, with denominators cleared. No geometry or cycle is presumed.

    potential_coefficients expresses a particular v as coefficients of the
    SAME log(r); potential_directions is ker N^T. These describe the full
    potential family only when compatible. Incompatible positive rates stay
    in the record rather than acquiring a fitted potential or drive term.
    No concentration, temperature history or reservoir law is inferred.
    """
    labels=tuple(materials)
    if len(set(labels))!=len(labels):
        raise ValueError('distinct material labels required')
    records=[];addresses= set();matrix=[]
    for address,stoichiometry,forward,backward in reactions:
        if address in addresses or any(label not in labels for label in stoichiometry):
            raise ValueError('distinct reaction addresses and supplied materials required')
        addresses.add(address)
        f,b=Fraction(forward),Fraction(backward)
        if f<=0 or b<=0:
            raise ValueError('strictly positive reversible rates required')
        column=tuple(Fraction(stoichiometry.get(label,0)) for label in labels)
        matrix.append(tuple(-v for v in column))
        records.append(dict(address=address,stoichiometry=column,forward=f,
            backward=b,current=f-b,ratio=f/b,affinity_over_RT=('log',f/b),
            entropy_over_R=(f-b,'log',f/b)))
    matrix=tuple(matrix);n=len(labels);m=len(records)
    law=exact_evaluation(matrix,n)
    identities=[]
    for row in law['annihilator']:
        scale=lcm(*(v.denominator for v in row))
        exponents=tuple(int(scale*v) for v in row)
        value=prod((r['ratio']**k for r,k in zip(records,exponents)),start=Fraction(1))
        identities.append(dict(exponents=exponents,product=value,compatible=value==1))
    compatible=all(row['compatible'] for row in identities)
    independent=law['independent_rows']
    basis=tuple(matrix[j] for j in independent)
    coefficients=[[Fraction(0)]*m for _ in labels]
    for slot,j in enumerate(independent):
        solution=exact_evaluation(basis,n,reading=tuple(int(k==slot) for k in range(len(basis))))['particular']
        for i,v in enumerate(solution): coefficients[i][j]=v
    currents=tuple(r['current'] for r in records)
    influx=tuple(sum((r['stoichiometry'][i]*r['current'] for r in records),Fraction(0))
                 for i in range(n))
    return dict(labels=labels,reactions=tuple(records),potential_equations=matrix,
        compatible=compatible,rate_identities=tuple(identities),
        potential_coefficients=tuple(map(tuple,coefficients)),
        potential_directions=law['nullspace'],net_influx=influx,currents=currents,
        entropy_over_R=tuple(r['entropy_over_R'] for r in records),
        entropy_zero=all(j==0 for j in currents),balanced=not any(influx),
        scope='positive reversible rates with a shared isothermal chemical-potential law; no reservoir, kinetic or concentration law inferred')


def gauge_relation(incidence, vertices=None, *, potential=None, path=None,
                   voltage=None, target=None):
    """One rational joint law B*p+a-U=0, without a selected ground.

    B is supplied, not inferred from a cyclic fixture. Each optional reading
    is a complete vector or a mapping of supplied component positions.
    The solution, nullspace and optional linear target use the same equation.
    Here a denotes the supplied path contribution; no time law is inferred.
    """
    B=tuple(tuple(Fraction(x) for x in row) for row in incidence)
    n=len(B[0]) if vertices is None and B else (0 if vertices is None else vertices)
    if type(n) is not int or n<0 or any(len(row)!=n for row in B):
        raise ValueError('incidence must have the supplied vertex width')
    m=len(B); width=n+2*m
    positions={'potential':tuple(range(n)), 'path':tuple(range(n,n+m)),
               'voltage':tuple(range(n+m,width))}
    rows=tuple(row+tuple(Fraction(i==j) for j in range(m))+
               tuple(Fraction(-(i==j)) for j in range(m)) for i,row in enumerate(B))
    rhs=(Fraction(0),)*m; supplied={}
    for name,values in (('potential',potential),('path',path),('voltage',voltage)):
        if values is None: continue
        if hasattr(values,'items'):
            values=dict(values)
        else:
            values=tuple(values)
            if len(values)!=len(positions[name]):
                raise ValueError('complete supplied vector has the wrong length: '+name)
            values=dict(enumerate(values))
        if any(type(j) is not int or not 0<=j<len(positions[name]) for j in values):
            raise ValueError('supplied component outside '+name)
        for j,value in sorted(values.items()):
            slot=positions[name][j];value=Fraction(value)
            supplied[(name,j)]=value
            rows+=(tuple(Fraction(k==slot) for k in range(width)),)
            rhs+=(value,)
    solution=exact_evaluation(rows,width,target,reading=rhs)
    determined=tuple(solution['particular'][j] if solution['compatible'] and
                     all(v[j]==0 for v in solution['nullspace']) else None
                     for j in range(width))
    return dict(incidence=B,positions=positions,supplied=supplied,
                matrix=rows,reading=rhs,determined_values=determined,**solution)


def _law_equation_rows(scene_ref, *, channel_occurrences=None,
                       state_occurrences=None, gram_occurrences=None):
    """Exact local equation evaluations, grouped for the historical questions.

    These bundles are not an observation schema. law_scene_rows names their
    quantities and supplies the canonical attained relation. A complete local
    layout retains operators/vectors as such; no recursive tuple splitting is
    an implicit instrument or source reconstruction.
    """
    if channel_occurrences is not None and scene_ref.split(':',1)[-1]!='quantum_channel_admission':
        raise ValueError('channel occurrences require the channel law')
    if state_occurrences is not None and scene_ref.split(':',1)[-1]!='quantum_context_return':
        raise ValueError('state occurrences require the state law')
    if gram_occurrences is not None and scene_ref.split(':',1)[-1]!='quantum_gram_bound':
        raise ValueError('Gram occurrences require the Gram law')
    Q = Fraction
    name = scene_ref.split(':', 1)[-1]

    if name == 'action_coefficient_return':
        states = product((0, 1, 2), (1, 2), range(-1, 2), range(-1, 2))
        return tuple(((m, k, q, u), Q(u-k*q,m) if m else
                      (('all-real',) if u==k*q else ('empty',)), (m, k, q))
                     for m, k, q, u in states)
    if name == 'admission_joint_parameters':
        left = ((0, 0), (1, 0), (2, 1), (3, 1))
        right = ((0, 0), (1, 1), (2, 1), (3, 0))
        return tuple(((k, a, b), a, b)
                     for k, a in left for k2, b in right if k == k2)
    if name == 'alphabet_encoding_return':
        return tuple((source, values[5], (values[0], values[1], values[2]))
                     for source, values in glyph_multiplex_rows())
    if name == 'ancilla_counterexample':
        states = (
            ('bell', ((Q(1,2),0,0,Q(1,2)),(0,0,0,0),(0,0,0,0),(Q(1,2),0,0,Q(1,2)))),
            ('classical', ((Q(1,2),0,0,0),(0,0,0,0),(0,0,0,0),(0,0,0,Q(1,2)))),
            ('product', ((1,0,0,0),(0,0,0,0),(0,0,0,0),(0,0,0,0))))
        rows = []
        for label, rho in states:
            relation = quantum_state_relation(rho, dimensions=(2,2))
            assert relation['admissible']
            partial = relation['reduced_real']
            pt = relation['partial_transpose']['real']
            v = (0,1,-1,0)
            quadratic = sum(v[i]*pt[i][j]*v[j] for i in range(4) for j in range(4))
            rows.append(((label,rho), partial, (pt,quadratic)))
        return tuple(rows)
    if name == 'atomic_dependencies':
        states = product((1, 2, 3), (1, 2), (1, 2), (1, 2))
        return tuple(((mass, nucleus, c, R), 2 * c * R,
                      (Q(nucleus, mass+nucleus)*c*R,
                       Q(mass*nucleus, mass+nucleus)))
                     for mass, nucleus, c, R in states)
    if name == 'cosmological_units':
        states = product((1, 2), (1, 2), (1, 2), (1, 2, 4), (1, 2))
        return tuple(((H, hbar, c, G, omega),
                      Q(3 * omega * H * H * hbar ** 3 * c ** 5, 8 * G),
                      (H, hbar, c, omega))
                     for H, hbar, c, G, omega in states)
    if name == 'dependent_constants':
        states = product((Q(1, 137), Q(1, 136)), (1, 2), (1, 2), (1, 2))
        return tuple(((alpha, h, e, c), Q(1, c * c),
                      (alpha, Q(2 * alpha * h, e * e * c),
                       Q(e*e,2*alpha*h*c)))
                     for alpha, h, e, c in states)
    if name == 'empty_source_not_zero':
        squares = tuple((('real-square',rhs), rhs>=0,
                         ('solutions', () if rhs<0 else ((0,) if rhs==0 else (-1,1))))
                        for rhs in (-1,0,1))
        return squares + ((('reciprocal',0),False,('undefined','nonzero-domain')),
                          (('positive-domain',0),False,('outside-domain','positive-real')))
    if name == 'energy_coercive_bound':
        states = product((-1,0,1), (1,2,3), (0,1), (0,1))
        return tuple(((q, stiffness, extra_energy, work),
                      q*q+Q(2*(extra_energy+work),stiffness),
                      (Q(stiffness*q*q,2)+extra_energy, q*q))
                     for q, stiffness, extra_energy, work in states)
    if name == 'finite_return':
        relation = ((0, 0, 0), (1, 0, 1), (2, 1, 1),
                    (3, 1, 2), (4, 2, 0))
        return tuple((('return', k, a, b), a, b) for k, a, b in relation)
    if name == 'holonomy_not_emission':
        # Uniform static fields solve the vacuum differential Maxwell laws.
        # Both loop integrals vanish on any closed polygon; flux need not.
        edges=((2,0),(-1,1),(-1,-1))
        return tuple((('constant-field',E,B,edges),
                      (sum(dot(E,edge) for edge in edges),
                       sum(dot(B,edge) for edge in edges)),
                      (_cross2(E,B),Q(dot(E,E)+dot(B,B),2)))
                     for E,B in (((1,0),(0,0)),((1,0),(0,1)),
                                 ((2,0),(0,1)),((0,0),(0,0))))
    if name == 'join_projection_order':
        left = ((0, 0), (1, 0), (2, 1), (3, 2), (4, 2))
        right = ((0, 0), (1, 1), (2, 1), (3, 0), (4, 2))
        return tuple(((k, a, b), a, b)
                     for k, a in left for k2, b in right if k == k2)
    if name == 'linear_elimination':
        states = product(range(-2, 3), repeat=2)
        return tuple(((z1, z2), z1 + z2, (z1, z2)) for z1, z2 in states)
    if name == 'maxwell_flux_bound':
        states = product(product(range(-1, 2), repeat=2), repeat=2)
        return tuple(((E, B), dot(E, E) + dot(B, B), _cross2(E, B))
                     for E, B in states)
    if name == 'passive_storage_balance':
        states = product(range(-2, 3), repeat=2)
        # q_dot=p, p_dot=-q-p: the unit passive unforced specialization.
        return tuple(((q, p), Q(q * q + p * p, 2),
                      ((p,-q-p),-p*p,p))
                     for q, p in states)
    if name == 'port_dual_transport':
        states = product(range(-2, 3), range(-2, 3), (1, 2, 3))
        return tuple(((effort, flow, scale), effort * flow,
                      (Q(effort, scale), scale * flow))
                     for effort, flow, scale in states)
    if name == 'power_preserving_interconnection':
        states = product(product(range(-2, 3), repeat=2), (1, 2))
        return tuple(((y, k), dot(y, y), (-k * y[1], k * y[0]))
                     for y, k in states)
    if name == 'quantum_channel_admission':
        # K0=diag(1,s), K1=[[0,sqrt(1-s*s)],[0,0]].
        # The amplitude-damping output has exact rational Bloch coordinates.
        states = ((0,0,0),(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))
        occurrences=channel_occurrences
        if occurrences is None:
            occurrences=(('amplitude-damping',s,r)
                         for s,r in product((Q(0),Q(3,5),Q(1)),states))
        # Original labels and repeated values remain distinct occurrences.
        # Float inputs use the same exact represented-number convention as
        # the common relation, before either output or inverse evaluation.
        occurrences=tuple((label,_represented_values((s,))[0],
                           _represented_values(tuple(r))) for label,s,r in occurrences)
        return tuple(((label,s,r),amplitude_damping_output(r,s),r)
                     for label,s,r in occurrences)
    if name == 'quantum_context_return':
        # rho=((1+z,x-i*y),(x+i*y,1-z))/2; real/imaginary parts exact.
        states = ((0,0,0),(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))
        occurrences=state_occurrences
        if occurrences is None:
            occurrences=(('quantum',r) for r in states)
        rows=[]
        for label,r in occurrences:
            x,y,z=_represented_values(tuple(r))
            relation=quantum_state_relation(((Q(1+z,2),Q(x,2)),
                                             (Q(x,2),Q(1-z,2))),
                                            ((0,Q(-y,2)),(Q(y,2),0)))
            if not relation['admissible']:
                raise ValueError('outside the density-state domain')
            rows.append(((label,x,y,z),relation['populations'],
                         (relation['real'][0][1],relation['imaginary'][0][1])))
        return tuple(rows)
    if name == 'quantum_gram_bound':
        # Complex entries are exact (real,imaginary) pairs, not radial data.
        vectors = (((0,0),(0,0)),((1,0),(0,0)),((0,0),(1,0)),
                   ((1,0),(1,0)),((0,1),(1,0)),((1,0),(0,1)))
        occurrences=gram_occurrences
        if occurrences is None:
            occurrences=(('gram',u,v) for u,v in product(vectors,repeat=2))
        rows=[]
        for label,u,v in occurrences:
            u,v=tuple(_represented_values(z) for z in u),tuple(_represented_values(z) for z in v)
            relation=complex_gram_relation((u,v))
            rows.append(((label,u,v),(relation['real'][0][0],relation['real'][1][1]),
                         (relation['real'][0][1],relation['imaginary'][0][1])))
        return tuple(rows)
    if name == 'regular_lift_counterexample':
        # Exact symbolic exp(-1/t^2), including the rank-changing point.
        return tuple((('lift',t), ('exp',Q(-1,t*t)),
                      ('unique',-1 if t<0 else 1)) for t in range(-4,5) if t) + (
                      (('lift',0),Q(0),('all-real',)),)
    if name == 'rlc_mechanical_return':
        states = product((1,2),(1,2),(0,1),(-1,0,1),(-1,0,1),(-1,1))
        return tuple((('rlc',C,L,r,v,i,u), (Q(C*v*v+L*i*i,2),v),
                      (Q(i,C),Q(u-v-r*i,L),u*i-r*i*i,i))
                     for C,L,r,v,i,u in states)
    if name == 'thermochemical_sign':
        states = product(range(1, 5), range(1, 5), (0, 1, 2))
        thermal=[]
        for hot,cold,k in states:
            exchange=thermal_exchange_relation({'left':hot,'right':cold},
                                               (('contact','left','right',k),))
            thermal.append((('thermal',hot,cold,k),exchange['entropy_rate'],
                            (hot>cold)-(hot<cold)))
        # Local detailed balance: affinity/(R*T)=log(forward/backward).
        # The symbolic log keeps its exact value and sign, not a float cutoff.
        chemical=[]
        for forward,backward in product(range(1,15),repeat=2):
            exchange=chemical_exchange_relation(('left','right'),
                (('reaction',{'left':-1,'right':1},forward,backward),))
            reaction=exchange['reactions'][0]
            # Preserve the original integral fixture's types and addresses.
            current=int(reaction['current'])
            chemical.append((('chemical',forward,backward),
                (current,'log',reaction['ratio']),
                (current,int(not exchange['entropy_zero']))))
        return tuple(thermal)+tuple(chemical)
    if name == 'common_reference_return':
        states = product(range(-2, 3), repeat=3)
        return tuple((('reference', signal, reference, path),
                      signal - reference - path, (signal, reference))
                     for signal, reference, path in states)
    if name == 'cycle_flux_return':
        states = product(range(-1, 2), repeat=3)
        return tuple((('cycle',) + edges, sum(edges), edges) for edges in states)
    if name == 'electromagnetic_gauge_transport':
        ends = ((0, 1), (1, 2), (2, 0))
        incidence=tuple(tuple(int(j==b)-int(j==a) for j in range(3)) for a,b in ends)
        rows = []
        for potential, path in (((0, 1, 2), (2, -1, 3)),
                                ((1, 0, -1), (2, -1, 3))):
            for shift in ((0, 0, 0), (2, -1, 1), (-1, 2, 0)):
                changed_potential = tuple(p - d for p, d in zip(potential, shift))
                changed_path = tuple(path[j] + shift[b] - shift[a]
                                     for j, (a, b) in enumerate(ends))
                joint=gauge_relation(incidence,potential=changed_potential,path=changed_path)
                invariant=tuple(int(joint['determined_values'][j])
                                for j in joint['positions']['voltage'])
                source = ('gauge', potential, path, shift)
                rows.append((source, invariant, changed_potential))
        return tuple(rows)
    if name == 'grounded_harmonic_offset':
        # Actual samples of v[n+1]+v[n-1]=2*chi*v[n], y[n]=g+v[n].
        # No circular parameterization or supplied answer masquerades as data.
        rows = []
        for g, chi, v0, v1 in product(range(-1,2), (Q(-1),Q(0),Q(3,5),Q(1)),
                                      range(-1,2), range(-1,2)):
            v2 = 2*chi*v1-v0
            v3 = 2*chi*v2-v1
            samples = tuple(g+v for v in (v0,v1,v2,v3))
            rows.append((('harmonic',g,chi,v0,v1),samples,(g,chi)))
        return tuple(rows)
    if name == 'magnetic_absolute_scale_return':
        states = product((Q(1, 2), Q(1), Q(2)), (Q(1), Q(2), Q(4)),
                         (Q(0), Q(1), Q(2)), (-1,0,1))
        return tuple((('scale', C, L, resistance, dv),
                      (C*L,C*resistance,dv,C*dv), (C,L,resistance))
                     for C,L,resistance,dv in states)
    if name == 'mutual_energy_cross_terms':
        states = product(range(-2, 3), repeat=2)
        terms=(((2,0),Q(3,2)),((1,1),1),((0,2),Q(3,2)))
        rows=[]
        for i1,i2 in states:
            state=polynomial_storage_relation((i1,i2),terms)
            # These original integer-current fixtures have integral flux;
            # preserve their typed readings, not just their numeric equality.
            rows.append((('mutual',i1,i2),state['energy'],tuple(map(int,state['flux']))))
        return tuple(rows)
    if name == 'nonlinear_energy_coenergy':
        states = range(-4, 5)
        def storage(i):
            state=polynomial_storage_relation((i,),(((2,),Q(1,2)),((4,),Q(1,4))))
            return int(state['current_flux_product']), (int(state['flux'][0]),
                                                  state['energy'],state['coenergy'])
        return tuple((('nonlinear', i),) + storage(i) for i in states)
    if name == 'nonlinear_feedforward_composes':
        def endpoint(i, di):
            terms=(((2,),Q(1,2)),((4,),Q(1,4)))
            left=polynomial_storage_relation((i,),terms)
            right=polynomial_storage_relation((i+di,),terms)
            return (int(right['flux'][0]-left['flux'][0]),right['energy']-left['energy'])
        rows = []
        for start, displacement in product(range(-2, 3), (-2, -1, 1, 2)):
            total = endpoint(start, displacement)
            rows.append((('direct', start, displacement), total, ('direct',)))
            if displacement in (-2, 2):
                step = displacement // 2
                rows.append((('split', start, displacement), total,
                             (endpoint(start, step), endpoint(start + step, step))))
        return tuple(rows)
    if name == 'section_independent_calibration':
        rows = []
        for v,dv,C0,C1,C2 in product((-1,2),(-2,1),(1,2),(2,3),(3,4)):
            alpha,beta=Q(5),Q(2)
            currents=tuple(C*dv for C in (C0,C1,C2))
            states=tuple(calibrated_rlc_state(alpha,beta,v,dv,i) for i in currents)
            delta=lambda a,b:tuple(y-x for x,y in zip(a,b))
            rows.append((('calibrated-sections',alpha,beta,v,dv,currents),
                         delta(states[0],states[2]),
                         (delta(states[0],states[1]),delta(states[1],states[2]))))
        return tuple(rows)
    if name == 'sensor_law_not_storage_law':
        states = product(range(-2, 3), (1, 2), (0, 5))
        rows=[]
        for current,linear,reference in states:
            state=polynomial_storage_relation((current,),
                (((2,),Q(linear,2)),((4,),Q(1,4))),reference)
            rows.append((('sensor',current,linear,reference),
                         int(state['flux'][0]),state['energy']))
        return tuple(rows)
    raise ValueError("unknown equation scene")


def law_scene_rows(scene_ref, *, channel_occurrences=None,
                   state_occurrences=None, gram_occurrences=None):
    """Canonical native quantity family for the referenced finite law fixture.

    Names identify the actual quantities already evaluated by the equations.
    No source parameter is added merely because its value is available in the
    occurrence address. Nested layouts specify the earlier grouped questions;
    law_output_rows requests that lossless view explicitly.

    channel_occurrences supplies any (occurrence_label, survival, input_vector)
    records for the existing channel law; omission retains its original
    fixture. The resulting record uses the same joint-reading consumers.
    state_occurrences supplies (label, Bloch_vector) records; gram_occurrences
    supplies (label,u,v) with exact (real,imaginary) components and arbitrary
    common vector dimension. Neither argument chooses a sampled state domain.
    """
    layouts = {
        'action_coefficient_return': ('solution', ('m', 'k', 'q')),
        'admission_joint_parameters': ('left_value', 'right_value'),
        'alphabet_encoding_return': ('case_relation', ('role', 'inscription', 'codepoint')),
        'ancilla_counterexample': ('reduced_state', ('partial_transpose', 'quadratic_witness')),
        'atomic_dependencies': ('frequency_unit', ('reduced_frequency', 'reduced_mass')),
        'cosmological_units': ('pi_energy_fourth', ('H', 'hbar', 'c', 'omega')),
        'dependent_constants': ('inverse_c_squared', ('alpha', 'mu', 'epsilon')),
        'empty_source_not_zero': ('attainment', 'solution_status'),
        'energy_coercive_bound': ('squared_bound', ('energy', 'squared_displacement')),
        'finite_return': ('left_value', 'right_value'),
        'holonomy_not_emission': (('electric_loop', 'magnetic_loop'), ('flux', 'energy')),
        'join_projection_order': ('left_value', 'right_value'),
        'linear_elimination': ('sum', ('z1', 'z2')),
        'maxwell_flux_bound': ('twice_energy', 'flux'),
        'passive_storage_balance': ('energy', ('state_rate', 'energy_rate', 'output')),
        'port_dual_transport': ('power', ('dual_effort', 'transformed_flow')),
        'power_preserving_interconnection': ('squared_output', 'effort_vector'),
        'quantum_channel_admission': ('output_bloch_vector', 'input_bloch_vector'),
        'quantum_context_return': ('populations', ('coherence_real', 'coherence_imaginary')),
        'quantum_gram_bound': (('u_norm_squared', 'v_norm_squared'), ('inner_real', 'inner_imaginary')),
        'regular_lift_counterexample': ('flat_function', 'lift_solutions'),
        'rlc_mechanical_return': (('energy', 'voltage'), ('voltage_rate', 'current_rate', 'energy_rate', 'current')),
        # These are different constitutive branches. The second bundle is a
        # temperature contrast sign OR a reaction-flux/imbalance record, not
        # a single scalar physical direction shared by the two mechanisms.
        'thermochemical_sign': ('entropy_expression', 'constitutive_branch_reading'),
        'common_reference_return': ('difference', ('signal', 'reference')),
        'cycle_flux_return': ('loop_sum', 'edge_values'),
        'electromagnetic_gauge_transport': ('edge_voltages', 'changed_potential'),
        'grounded_harmonic_offset': ('samples', ('offset', 'recurrence_coefficient')),
        'magnetic_absolute_scale_return': (('LC', 'rC', 'voltage_rate', 'current'), ('C', 'L', 'resistance')),
        'mutual_energy_cross_terms': ('energy', 'flux_vector'),
        'nonlinear_energy_coenergy': ('current_flux_product', ('flux', 'energy', 'coenergy')),
        'nonlinear_feedforward_composes': ('endpoint_change', 'intermediate_changes'),
        'section_independent_calibration': ('endpoint_state_change', ('first_state_change', 'second_state_change')),
        'sensor_law_not_storage_law': ('flux', 'energy_with_reference'),
    }
    name = scene_ref.split(':', 1)[-1]
    if name not in layouts:
        raise ValueError('unknown equation scene')
    return named_law_readings(layouts[name], _law_equation_rows(
        scene_ref,channel_occurrences=channel_occurrences,
        state_occurrences=state_occurrences,gram_occurrences=gram_occurrences))


def polynomial_product(left, right):
    """Coefficients in increasing power order; no evaluation radix supplied."""
    result = [0]*(len(left)+len(right)-1)
    for i,a in enumerate(left):
        for j,b in enumerate(right):
            result[i+j] += a*b
    return tuple(result)


def cyclotomic_coefficients(n):
    """The complete monic integer factor Phi_n, not only its degree."""
    if type(n) is not int or n < 1:
        raise ValueError('positive integer polynomial index required')
    factors = {}
    for k in (d for d in range(1,n+1) if n%d == 0):
        remainder = [-1]+[0]*(k-1)+[1]
        for d, factor in factors.items():
            if k%d:
                continue
            quotient = [0]*(len(remainder)-len(factor)+1)
            for power in range(len(quotient)-1,-1,-1):
                coefficient = remainder[power+len(factor)-1]
                quotient[power] = coefficient
                for j,v in enumerate(factor):
                    remainder[power+j] -= coefficient*v
            assert not any(remainder)
            remainder = quotient
        factors[k] = tuple(remainder)
    return factors[n]


def _greek_equation_rows(name, *, integers=None, word_width=None, factors=None,
                         quadratic_modulus=None, order_indices=None,
                         valuation_primes=None, source_occurrences=None):
    """Exact occurrences; optional scopes belong to their actual local laws.

    Parity accepts arbitrary supplied integers; complement requires its word
    width; product/sum accepts its factor occurrences; overlap accepts supplied
    nonnegative bitsets. The quadratic character has its supplied odd-prime
    modulus and nonzero residue domain; it is not integer parity. The
    no-argument examples remain reproducible fixtures,
    not a bound on the equations or a code assigned to other scenes.
    The divisor, factor, exponent and valuation laws accept supplied positive
    integers; phi's order_indices and nu_p's valuation_primes are their actual
    local contexts. Repeated occurrences retain distinct addresses. No fixed
    prime repertoire bounds an integer's support. Complete unit-order and
    divisor lists retain their inherent output size.
    source_occurrences supplies the actual inputs of rho (b,m,r), Delta
    (a,b,c), psi (integer,bit), Eta_unit (width,word), or Theta_total
    (any finite tuple of summands). Their repeated occurrences remain
    distinct. These are local arithmetic domains, not glyph encodings.
    """
    if name not in GREEK_OPERATOR_NAMES:
        raise ValueError("unknown Greek operation")
    arithmetic=('Phi','phi','zeta','mu','lambda','tau','omega','nu_p')
    if integers is not None and name not in arithmetic+('chi','Iota_incidence','Gamma_overlap'):
        raise ValueError('integer scope does not belong to this operation')
    if word_width is not None and name not in ('sigma','Iota_incidence','Gamma_overlap','Eta_unit'):
        raise ValueError('word width does not belong to this operation')
    if source_occurrences is not None:
        if name not in ('rho','Delta','psi','Eta_unit','Theta_total'):
            raise ValueError('source occurrences do not belong to this operation')
        source_occurrences=tuple(tuple(row) for row in source_occurrences)
    if factors is not None and name not in ('Pi_prod','Sigma_sum'):
        raise ValueError('factor scope does not belong to this operation')
    if quadratic_modulus is not None:
        p=quadratic_modulus
        if name!='chi':
            raise ValueError('quadratic-character scope belongs to chi')
        if type(p) is not int or p<3 or p%2==0 or any(p%d==0 for d in range(3,isqrt(p)+1,2)):
            raise ValueError('quadratic character requires an odd prime modulus')
    if integers is not None:
        integers=tuple(integers)
        if any(type(x) is not int for x in integers):
            raise ValueError('integer occurrences required')
        if name in arithmetic and any(x<1 for x in integers):
            raise ValueError('positive integer occurrences required by this arithmetic law')
    if order_indices is not None:
        if name!='phi':
            raise ValueError('order indices belong to the cyclic order-count law')
        order_indices=tuple(order_indices)
        if any(type(x) is not int or x<1 for x in order_indices):
            raise ValueError('positive integer order indices required')
    if valuation_primes is not None:
        if name!='nu_p':
            raise ValueError('valuation primes belong to the valuation law')
        valuation_primes=tuple(valuation_primes)
        if any(type(p) is not int or p<2 or any(p%d==0 for d in range(2,isqrt(p)+1))
               for p in valuation_primes):
            raise ValueError('prime valuation contexts required')
    if word_width is not None and (type(word_width) is not int or word_width<0):
        raise ValueError('nonnegative integer word width required')
    if factors is not None:
        factors=tuple(factors)
        if any(type(x) is not int for x in factors):
            raise ValueError('integer factor occurrences required')

    def divisors(n):
        return tuple(d for d in range(1, n + 1) if n % d == 0)

    def distinct(rows):
        seen={}; result=[]
        for source,primary,further in rows:
            repetition=seen.get(source,0); seen[source]=repetition+1
            address=source if repetition==0 else source+('occurrence',repetition)
            result.append((address,primary,further))
        return tuple(result)

    def prime_support(n):
        remaining=n; p=2; result=[]
        while p*p<=remaining:
            exponent=0
            while remaining%p==0:
                exponent+=1;remaining//=p
            if exponent: result.append((p,exponent))
            p+=1
        if remaining>1: result.append((remaining,1))
        return tuple(result)

    def totient(n):
        return sum(gcd(k, n) == 1 for k in range(1, n + 1))

    def mobius(n):
        primes = []
        remaining = n
        p = 2
        while p * p <= remaining:
            if remaining % p == 0:
                remaining //= p
                if remaining % p == 0:
                    return 0
                primes.append(p)
                while remaining % p == 0:
                    remaining //= p
            p += 1
        if remaining > 1:
            primes.append(remaining)
        return -1 if len(primes) % 2 else 1

    def valuation(n, p):
        value = 0
        while n and n % p == 0:
            value += 1
            n //= p
        return value

    def order_mod(a, modulus):
        if gcd(a, modulus) != 1:
            return 0
        value = 1
        for k in range(1, modulus + 1):
            value = value * a % modulus
            if value == 1:
                return k
        raise AssertionError("finite unit order not found")

    if name == 'Phi':
        return distinct(((n, k), cyclotomic_coefficients(k), (n, k, totient(k)))
                     for n in (range(2,13) if integers is None else integers) for k in divisors(n))
    if name == 'phi':
        return distinct(((length, k), totient(k) if length % k == 0 else 0,
                      (k, length % k == 0))
                     for length in (range(1,13) if integers is None else integers)
                     for k in (range(1,7) if order_indices is None else order_indices))
    if name == 'zeta':
        return distinct((('zeta', n), sum(totient(d) for d in divisors(n)),
                      tuple((d, totient(d)) for d in divisors(n)))
                     for n in (range(1,17) if integers is None else integers))
    if name == 'mu':
        return distinct((('mu', n),
                      sum(mobius(n // d) * d for d in divisors(n)),
                      tuple((d, mobius(n // d)) for d in divisors(n)))
                     for n in (range(1,17) if integers is None else integers))
    if name == 'lambda':
        rows = []
        for modulus in (range(2,17) if integers is None else integers):
            orders = ((1,) if modulus==1 else
                      tuple(order_mod(a, modulus) for a in range(1, modulus)
                            if gcd(a, modulus) == 1))
            lam = 1
            for order in orders:
                lam = lam * order // gcd(lam, order)
            rows.append((('lambda', modulus), lam, tuple(sorted(orders))))
        return distinct(rows)
    if name == 'tau':
        return distinct((('tau', n), len(divisors(n)), divisors(n))
                     for n in (range(1,25) if integers is None else integers))
    if name == 'omega':
        return distinct((('omega',n),len(support),support)
                        for n in (range(1,25) if integers is None else integers)
                        for support in (prime_support(n),))
    if name == 'nu_p':
        return distinct(((n, p), valuation(n, p), n // (p ** valuation(n, p)))
                     for n in (range(1,25) if integers is None else integers)
                     for p in ((2,3,5) if valuation_primes is None else valuation_primes))
    if name == 'rho':
        domain=(tuple((b,m,r) for m in range(2,8) for b in range(1,m)
                      for r in range(m)) if source_occurrences is None else source_occurrences)
        if any(len(row)!=3 or any(type(x) is not int for x in row) or
               row[1]<=0 or not 0<=row[2]<row[1] for row in domain):
            raise ValueError('rho requires integer (b,m,r), m>0 and 0<=r<m')
        return distinct(((b,m,r),(b*r)%m,(b*r)//m) for b,m,r in domain)
    if name == 'chi':
        if quadratic_modulus is not None:
            p=quadratic_modulus
            domain=range(1,p) if integers is None else integers
            rows=[]
            for occurrence,x in enumerate(domain):
                residue=x%p
                if residue==0:
                    raise ValueError('quadratic character is declared on nonzero residues')
                value=pow(residue,(p-1)//2,p)
                rows.append((('chi_quadratic',p,occurrence,x),
                             1 if value==1 else -1,residue))
            return tuple(rows)
        domain=range(16) if integers is None else integers
        return tuple(((('chi',x) if integers is None else ('chi',occurrence,x)),
                      1 if x % 2 == 0 else -1,x)
                     for occurrence,x in enumerate(domain))
    if name == 'Delta':
        domain=(tuple(product(range(3),repeat=3)) if source_occurrences is None
                else tuple(tuple(Fraction(x) for x in row) for row in source_occurrences))
        if any(len(row)!=3 for row in domain):
            raise ValueError('Delta requires three supplied endpoint values')
        return distinct(((a,b,c),(b-a,c-b,a-c),(a,b,c)) for a,b,c in domain)
    if name in ('epsilon', 'kappa'):
        rows = []
        for word in range(128):
            syndrome = 0
            for position in range(7):
                if word >> position & 1:
                    syndrome ^= position + 1
            leader = 0 if syndrome == 0 else 1 << (syndrome - 1)
            center = word ^ leader
            if name == 'epsilon':
                rows.append((('epsilon', word), leader, center))
            else:
                rows.append((('kappa', word), center, leader))
        return tuple(rows)
    if name == 'sigma':
        width=4 if word_width is None else word_width
        wall=(1<<width)-1
        return tuple((('sigma', width, x), wall ^ x, _popcount(x))
                     for x in range(1<<width))
    if name == 'psi':
        domain=(tuple(product(range(8),(0,1))) if source_occurrences is None else source_occurrences)
        if any(len(row)!=2 or any(type(x) is not int for x in row) or
               row[1] not in (0,1) for row in domain):
            raise ValueError('psi requires an integer and its appended bit')
        return distinct(((x,bit),2*x+bit,bit) for x,bit in domain)
    if name in ('Pi_prod', 'Sigma_sum'):
        supplied = (2, 3, 5, 7) if factors is None else factors
        rows = []
        for mask in range(1<<len(supplied)):
            values = tuple(v for j,v in enumerate(supplied) if mask >> j & 1)
            product_value = prod(values) if values else 1
            sum_value = sum(values)
            if name == 'Pi_prod':
                rows.append((('product', supplied, mask), product_value, sum_value))
            else:
                rows.append((('sum', supplied, mask), sum_value, product_value))
        return tuple(rows)
    if name in ('Iota_incidence', 'Gamma_overlap'):
        rows = []
        domain=tuple(range(1<<(4 if word_width is None else word_width))) if integers is None else integers
        if any(x<0 or (word_width is not None and x>=1<<word_width) for x in domain):
            raise ValueError('nonnegative bitsets within any declared width required')
        for (i,left),(j,right) in product(enumerate(domain), repeat=2):
            source=(left,right) if integers is None else (i,j,left,right)
            overlap = _popcount(left & right)
            if name == 'Iota_incidence':
                # The source operator is the actual labeled intersection.
                # Its population is a further reading, not a replacement for
                # the mask needed by the same source's factor-product law.
                rows.append((source, left & right, _popcount(left | right)))
            else:
                identity = _popcount(left) + _popcount(right) - _popcount(left ^ right)
                rows.append((source, identity, overlap))
        return tuple(rows)
    if name == 'Eta_unit':
        widths=range(1,6) if word_width is None else (word_width,)
        domain=(tuple((w,x) for w in widths for x in range(1<<w))
                if source_occurrences is None else source_occurrences)
        if any(len(row)!=2 or any(type(x) is not int for x in row) or
               row[0]<0 or not 0<=row[1]<1<<row[0] or
               (word_width is not None and row[0]!=word_width) for row in domain):
            raise ValueError('Eta_unit requires (width,word) in its supplied word domain')
        return distinct(((w,x),(-x)%(1<<w),(((1<<w)-1)^x,1)) for w,x in domain)
    if name == 'Theta_total':
        domain=(tuple(product(range(4),repeat=3)) if source_occurrences is None
                else tuple(tuple(Fraction(x) for x in row) for row in source_occurrences))
        zero=0 if source_occurrences is None else Fraction(0)
        return distinct((row,sum(row,zero),row) for row in domain)
    raise AssertionError("unreachable Greek operation")


def greek_operation_rows(name, *, integers=None, word_width=None, factors=None,
                         quadratic_modulus=None, order_indices=None,
                         valuation_primes=None, source_occurrences=None):
    """Native quantities of each arithmetic law, with their exact local scopes."""
    layouts = {
        'Phi': ('polynomial', ('multiple', 'index', 'degree')),
        'phi': ('order_count', ('order', 'divides')),
        'zeta': ('divisor_sum', 'labeled_terms'),
        'mu': ('inverse_sum', 'labeled_coefficients'),
        'lambda': ('exponent', 'unit_orders'),
        'tau': ('divisor_count', 'divisors'),
        'omega': ('prime_count', 'labeled_valuations'),
        'nu_p': ('valuation', 'unit'),
        'rho': ('remainder', 'quotient'),
        'chi': ('parity_character', 'integer'),
        'Delta': (('b_minus_a', 'c_minus_b', 'a_minus_c'), ('a', 'b', 'c')),
        'epsilon': ('leader', 'code_center'),
        'kappa': ('code_center', 'leader'),
        'sigma': ('word_complement', 'population'),
        'psi': ('extended_word', 'appended_bit'),
        'Pi_prod': ('product', 'sum'),
        'Sigma_sum': ('sum', 'product'),
        'Iota_incidence': ('overlap_mask', 'union_count'),
        'Gamma_overlap': ('weight_difference', 'overlap_count'),
        'Eta_unit': ('modular_negative', ('word_complement', 'increment')),
        'Theta_total': ('sum', ('a', 'b', 'c')),
    }
    if name not in layouts:
        raise ValueError('unknown Greek operation')
    if name=='chi' and quadratic_modulus is not None:
        layouts['chi']=('quadratic_character','residue')
    if name=='Theta_total' and source_occurrences is not None:
        layouts['Theta_total']=('sum','summands')
    return named_law_readings(layouts[name], _greek_equation_rows(
        name, integers=integers, word_width=word_width, factors=factors,
        quadratic_modulus=quadratic_modulus, order_indices=order_indices,
        valuation_primes=valuation_primes, source_occurrences=source_occurrences))


def positive_semidefinite(matrix):
    """Exact symmetric-form test, shared by response and stationary laws."""
    a = [list(map(Fraction, row)) for row in matrix]
    n = len(a)
    if any(len(row) != n for row in a):
        raise ValueError('a quadratic form must be square')
    if any(a[i][j] != a[j][i] for i in range(n) for j in range(n)):
        return False
    # Congruence elimination, including the zero-row consequence of PSD.
    while a:
        if any(a[i][i] < 0 for i in range(len(a))):
            return False
        pivot = next((i for i in range(len(a)) if a[i][i] > 0), None)
        if pivot is None:
            return not any(v for row in a for v in row)
        keep = [i for i in range(len(a)) if i != pivot]
        a = [[a[i][j]-a[i][pivot]*a[pivot][j]/a[pivot][pivot]
              for j in keep] for i in keep]
    return True


def polynomial_response_relations(record):
    """All affine almost-sure relations of the supplied joint responses.

    record is the result of polynomial_moment_reading. The augmented form
    M=E[(1,P)(1,P)^T] uses the SAME means and raw second moments, not
    independent marginal assignments. When complete, M must be PSD. Its
    entire kernel gives c[0]+sum(c[i+1]*P[i])=0 almost surely under ANY
    realizing law. PSD alone does not certify a law on the original variables
    or their physical domain. Missing cross readings remain unspecified.

    Affine identities among the responses require no moments. Their complete
    coefficient kernel is retained even when the moment form is incomplete
    or incompatible. Substitution makes each a zero polynomial on the
    unrestricted native-variable domain. This is not the ideal of ALL
    polynomial relations among responses: (X,X**2) has no affine identity
    but satisfies P[1]-P[0]**2=0. Material/support restrictions may imply
    further equalities. The moment kernel includes the affine identities
    and may contain additional almost-sure ones.
    """
    polynomials=record['polynomials']; n=len(polynomials)
    if len(record['means'])!=n or len(record['pairs'])!=len(record['second']):
        raise ValueError('matching joint polynomial moment record required')
    coefficients=(({():Fraction(1)}),)+tuple(dict(row) for row in polynomials)
    monomials=tuple(sorted({key for row in coefficients for key in row}))
    coefficient_matrix=tuple(tuple(row.get(key,Fraction()) for row in coefficients)
                             for key in monomials)
    identities=exact_evaluation(coefficient_matrix,n+1)
    form=[[None]*(n+1) for _ in range(n+1)]; form[0][0]=Fraction(1)
    for i,entry in enumerate(record['means'],1):
        value=entry['value']
        form[0][i]=form[i][0]=None if value is None else Fraction(value)
    for (i,j),entry in zip(record['pairs'],record['second']):
        if not (0<=i<n and 0<=j<n):
            raise ValueError('second moment must address the same responses')
        value=entry['value']; value=None if value is None else Fraction(value)
        form[i+1][j+1]=form[j+1][i+1]=value
    missing=tuple((i,j) for i in range(n+1) for j in range(i,n+1)
                  if form[i][j] is None)
    result=dict(form=tuple(map(tuple,form)),missing=missing,
        polynomial_rank=identities['rank'],
        polynomial_identity_kernel=identities['nullspace'],
        scope='all affine response identities almost surely, conditional on a realizing joint law; not source moment-realizability certification')
    if missing:
        return dict(result,status='incomplete',positive_semidefinite=None,
                    rank=None,coefficient_kernel=None,null_polynomials=None)
    if not positive_semidefinite(form):
        return dict(result,status='incompatible',positive_semidefinite=False,
                    rank=None,coefficient_kernel=None,null_polynomials=None)
    law=exact_evaluation(form,n+1)
    null_polynomials=[]
    for coefficients in law['nullspace']:
        terms={():coefficients[0]}
        for a,polynomial in zip(coefficients[1:],polynomials):
            for key,value in polynomial:
                terms[key]=terms.get(key,Fraction())+a*value
        null_polynomials.append(tuple(sorted((k,v) for k,v in terms.items() if v)))
    return dict(result,status='conditional',positive_semidefinite=True,
                rank=law['rank'],coefficient_kernel=law['nullspace'],
                null_polynomials=tuple(null_polynomials))


def affine_image_moment_relation(form, constraints=(), offsets=None):
    """Exact first/second response moments on the real affine set A*y=b.

    G=E[(1,y)(1,y)^T], so G[0,0]=1, G>=0 and (-b,A)*G=0 are
    necessary AND sufficient. Partial forms retain their complete symmetric
    affine completion G0+sum alpha_j*Gj with the SAME PSD condition. Entries
    forced by the joint equations are determined, not labeled unavailable.
    Every null of a fully specified principal block constrains the whole
    form, including but not limited to zero diagonal/variance consequences.
    Remaining affine parameters are not independently admissible: their
    complete form must be PSD. No feasible point is selected. This decides
    only the displayed response moments on this affine set, not higher
    native moments or an additional nonlinear/physical support restriction.
    All entries use exact represented rational arithmetic.

    For an admitted form, covariance_factors gives Sigma=sum d*v*v^T with
    d>0. If there are r factors, mean +/- sqrt(r*d)*v, each of mass 1/(2r),
    is a finite real witness; rank zero gives the single mean. This witness
    is not a selected noise model. Every realizing law still has these same
    moments and satisfies the supplied affine equations almost surely.
    """
    G=tuple(tuple(None if x is None else Fraction(x) for x in row) for row in form)
    if not G or any(len(row)!=len(G) for row in G):
        raise ValueError('a nonempty augmented square moment form is required')
    n=len(G)-1
    A=tuple(tuple(map(Fraction,row)) for row in constraints)
    b=(tuple(Fraction(0) for row in A) if offsets is None else tuple(map(Fraction,offsets)))
    if len(b)!=len(A) or any(len(row)!=n for row in A):
        raise ValueError('affine equations must address the same response positions')
    support=exact_evaluation(A,n,reading=b)
    equations=tuple((-value,)+row for row,value in zip(A,b))
    residual=tuple(tuple(None if any(c and G[k][j] is None for k,c in enumerate(row))
                        else sum((c*G[k][j] for k,c in enumerate(row) if c),Fraction(0))
                        for j in range(n+1)) for row in equations)
    missing=tuple((i,j) for i,row in enumerate(G) for j,value in enumerate(row) if value is None)
    violations=[]
    if not support['compatible']: violations.append('empty_affine_support')
    if G[0][0] is not None and G[0][0]!=1: violations.append('probability_normalization')
    if any(G[i][j] is not None and G[j][i] is not None and G[i][j]!=G[j][i]
           for i in range(n+1) for j in range(n+1)): violations.append('symmetry')
    if any(value is not None and value!=0 for row in residual for value in row):
        violations.append('affine_support_moments')
    positive=None if missing else positive_semidefinite(G)
    if positive is False: violations.append('positive_semidefinite')
    result=dict(form=G,constraints=A,offsets=b,support_solution=support,
        support_residual=residual,missing=missing,violations=tuple(violations),
        positive_semidefinite=positive,
        scope='complete response first/second moments on the supplied real affine set only; not native moment or physical calibration certification')
    if violations:
        return dict(result,status='incompatible',
                    mean=None,covariance=None,covariance_factors=None)
    if missing:
        original=G
        current=[list(row) for row in G]
        current[0][0]=Fraction(1)
        for i in range(n+1):
            for j in range(i,n+1):
                if current[i][j] is None:current[i][j]=current[j][i]
                current[j][i]=current[i][j]
        nulls=set(equations)

        def known_blocks():
            # Maximal fully specified principal blocks, determined by actual
            # availability. Every smaller known block lies in one of these;
            # no fixed arity, order or arbitrary completed entries are used.
            vertices={i for i in range(n+1) if current[i][i] is not None}
            adjacent={i:{j for j in vertices if j!=i and current[i][j] is not None}
                      for i in vertices}
            pending=[((),vertices,set())]
            while pending:
                chosen,candidates,excluded=pending.pop()
                if not candidates and not excluded:
                    if chosen:yield tuple(sorted(chosen))
                    continue
                pivot=max(candidates|excluded,
                          key=lambda i:(len(candidates&adjacent[i]),-i))
                for i in sorted(candidates-adjacent[pivot]):
                    pending.append((chosen+(i,),candidates&adjacent[i],
                                    excluded&adjacent[i]))
                    candidates.remove(i);excluded.add(i)

        while True:
            # Embed each block-null vector v by zeros outside its indices.
            # v^T*G*v=0 in EVERY PSD completion, hence G*v=0 throughout.
            # This includes joint combinations whose individual variances
            # and every two-variable minor are all strictly positive.
            for indices in known_blocks():
                block=tuple(tuple(current[i][j] for j in indices) for i in indices)
                if not positive_semidefinite(block):
                    violations.append('positive_semidefinite')
                    continue
                for vector in exact_evaluation(block,len(indices))['nullspace']:
                    embedded=[Fraction(0)]*(n+1)
                    for i,value in zip(indices,vector):embedded[i]=value
                    nulls.add(tuple(embedded))
            unknown=tuple((i,j) for i in range(n+1) for j in range(i,n+1) if current[i][j] is None)
            positions={ij:k for k,ij in enumerate(unknown)}
            rows=[];values=[]
            for null in sorted(nulls):
                for j in range(n+1):
                    row=[Fraction(0)]*len(unknown);constant=Fraction(0)
                    for i,c in enumerate(null):
                        if not c:continue
                        if current[i][j] is None:
                            row[positions[min(i,j),max(i,j)]]+=c
                        else:constant+=c*current[i][j]
                    rows.append(tuple(row));values.append(-constant)
            linear=exact_evaluation(rows,len(unknown),reading=values)
            if not linear['compatible']:violations.append('joint_moment_equations')
            if violations:
                return dict(result,status='incompatible',supplied_form=original,
                    form=tuple(map(tuple,current)),violations=tuple(dict.fromkeys(violations)),
                    moment_equations=linear,mean=None,covariance=None,covariance_factors=None)
            def lift(vector,base):
                out=[list(row) for row in base]
                for (i,j),value in zip(unknown,vector):out[i][j]=out[j][i]=value
                return tuple(map(tuple,out))
            particular=lift(linear['particular'],current)
            zero=tuple((Fraction(0),)*(n+1) for i in range(n+1))
            directions=tuple(lift(v,zero) for v in linear['nullspace'])
            forced=tuple(k for k in range(len(unknown)) if all(v[k]==0 for v in linear['nullspace']))
            for k in forced:
                i,j=unknown[k];current[i][j]=current[j][i]=linear['particular'][k]
            if forced:continue
            break
        G=tuple(map(tuple,current))
        inferred=tuple((i,j,G[i][j]) for i in range(n+1) for j in range(i,n+1)
                       if G[i][j] is not None and (original[i][j] is None or original[j][i] is None))
        completion=dict(particular=particular,directions=directions,
            required_positive_semidefinite=True,
            scope='G0+sum alpha_j*Gj >= 0 is exactly the complete supplied moment family; the affine envelope includes proved PSD-null consequences and its parameters alone are not a feasible distribution')
        remaining_missing=tuple((i,j) for i in range(n+1) for j in range(n+1) if G[i][j] is None)
        residual=tuple(tuple(None if any(c and G[k][j] is None for k,c in enumerate(row))
                            else sum((c*G[k][j] for k,c in enumerate(row) if c),Fraction(0))
                            for j in range(n+1)) for row in equations)
        result.update(form=G,supplied_form=original,inferred_entries=inferred,
                      completion=completion,missing=remaining_missing,support_residual=residual)
        if remaining_missing:
            return dict(result,status='incomplete',mean=None,covariance=None,covariance_factors=None)
        positive=positive_semidefinite(G)
        result['positive_semidefinite']=positive
        if not positive:
            return dict(result,status='incompatible',violations=('positive_semidefinite',),
                        mean=None,covariance=None,covariance_factors=None)
    mean=tuple(G[0][j+1] for j in range(n))
    covariance=tuple(tuple(G[i+1][j+1]-mean[i]*mean[j] for j in range(n)) for i in range(n))
    remaining=[list(row) for row in covariance]; factors=[]
    while any(any(row) for row in remaining):
        pivot=next(i for i in range(n) if remaining[i][i]>0)
        d=remaining[pivot][pivot]
        v=tuple(remaining[i][pivot]/d for i in range(n))
        factors.append((d,v))
        remaining=[[remaining[i][j]-d*v[i]*v[j] for j in range(n)] for i in range(n)]
    return dict(result,status='admitted',mean=mean,covariance=covariance,
                covariance_factors=tuple(factors))


def hermitian_form(real, imaginary=None):
    """Full exact form A+iB, using the existing real PSD law.

    For z=x+i*y, z^*(A+iB)z=(x,y)^T [[A,-B],[B,A]] (x,y)
    when A^T=A and B^T=-B. No pairwise-only positivity substitute is used.
    A nonsymmetric/non-Hermitian candidate is retained as not admitted;
    incompatible shapes have no matrix interpretation and raise ValueError.
    """
    a=tuple(_represented_values(row) for row in real)
    n=len(a)
    b=(tuple((0,)*n for _ in range(n)) if imaginary is None
       else tuple(_represented_values(row) for row in imaginary))
    if any(len(row)!=n for row in a) or len(b)!=n or any(len(row)!=n for row in b):
        raise ValueError('real and imaginary forms must have the same square shape')
    hermitian=all(a[i][j]==a[j][i] and b[i][j]==-b[j][i]
                  for i in range(n) for j in range(n))
    block=tuple(a[i]+tuple(-v for v in b[i]) for i in range(n))+tuple(
                b[i]+a[i] for i in range(n))
    return dict(real=a,imaginary=b,hermitian=hermitian,realification=block,
                positive=hermitian and positive_semidefinite(block))


def complex_gram_relation(vectors):
    """All inner products of one supplied vector family, not independent pairs.

    Components are exact (real,imaginary) pairs. The number of vectors and
    their common component dimension are supplied, including empty families
    and zero-dimensional vectors. A Gram form is not a unit-trace state.
    """
    vectors=tuple(tuple(_represented_values(z) for z in v) for v in vectors)
    dimension=len(vectors[0]) if vectors else 0
    if any(len(v)!=dimension or any(len(z)!=2 for z in v) for v in vectors):
        raise ValueError('Gram vectors require a common dimension and complex pairs')
    a=tuple(tuple(sum(r*s+t*u for (r,t),(s,u) in zip(v,w))
                  for w in vectors) for v in vectors)
    b=tuple(tuple(sum(r*u-t*s for (r,t),(s,u) in zip(v,w))
                  for w in vectors) for v in vectors)
    return dict(hermitian_form(a,b),vectors=vectors,component_dimension=dimension)


def quantum_state_relation(real, imaginary=None, *, dimensions=None):
    """Joint density-state admission and, if supplied, ancillary context.

    Admissibility means full Hermitian positivity and trace one. All entries
    remain present even on failure. dimensions=(a,b) declares the actual
    tensor labeling i*b+j; the reduced state and partial transpose concern
    that labeling. Partial-transpose positivity is not asserted equivalent
    to separability. These tests do not infer a preparation or a channel.
    """
    result=hermitian_form(real,imaginary)
    a,b=result['real'],result['imaginary']
    n=len(a)
    trace=sum((a[i][i] for i in range(n)),Fraction(0))
    result.update(trace=trace,populations=tuple(a[i][i] for i in range(n)),
                  admissible=result['positive'] and trace==1)
    if dimensions is not None:
        if len(dimensions)!=2 or any(type(d) is not int or d<=0 for d in dimensions) or prod(dimensions)!=n:
            raise ValueError('tensor dimensions must be positive integers with product equal to state dimension')
        left,right=dimensions
        def reduced(matrix):
            return tuple(tuple(sum(matrix[i*right+k][j*right+k] for k in range(right))
                               for j in range(left)) for i in range(left))
        def partial_transpose(matrix):
            return tuple(tuple(matrix[(i//right)*right+j%right][(j//right)*right+i%right]
                               for j in range(n)) for i in range(n))
        result.update(dimensions=tuple(dimensions),reduced_real=reduced(a),
                      reduced_imaginary=reduced(b),
                      partial_transpose=hermitian_form(partial_transpose(a),partial_transpose(b)))
    return result


def quantum_operation_relation(real, imaginary=None, *, dimensions, input_matrix=None):
    """Full finite-dimensional operation, including its ancillary restriction.

    dimensions=(n,m) labels Choi entries by (input i, output a), i*m+a.
    J[(i,a),(j,b)]=Phi(|i><j|)[a,b]. Complete positivity is J>=0;
    trace preservation is tr_output J=I. An outcome operation additionally
    requires I-tr_output J>=0. The effect is (tr_output J)^T, not that
    partial trace itself. This distinction matters for complex entries.

    input_matrix=(real,imaginary) is optional and may be any complex matrix:
    the exact linear action remains defined even when it is not a state or
    the proposed operation is not admissible. A conditional output is given
    only for an admitted state and outcome operation with positive probability.
    At zero probability the unnormalized output stays present, with no
    invented normalized state. Numeric entries retain their represented values.
    """
    if (len(dimensions)!=2 or
        any(type(d) is not int or d<=0 for d in dimensions)):
        raise ValueError('operation dimensions must be two positive integers')
    n,m=dimensions
    choi=hermitian_form(real,imaginary)
    a,b=choi['real'],choi['imaginary']
    if len(a)!=n*m:
        raise ValueError('Choi shape must match input and output dimensions')
    pr=tuple(tuple(sum(a[i*m+k][j*m+k] for k in range(m))
                   for j in range(n)) for i in range(n))
    pi=tuple(tuple(sum(b[i*m+k][j*m+k] for k in range(m))
                   for j in range(n)) for i in range(n))
    remainder=hermitian_form(
        tuple(tuple(int(i==j)-pr[i][j] for j in range(n)) for i in range(n)),
        tuple(tuple(-pi[i][j] for j in range(n)) for i in range(n)))
    tp=all(pr[i][j]==int(i==j) and pi[i][j]==0
           for i in range(n) for j in range(n))
    cp=choi['positive']
    result=dict(choi=choi,dimensions=tuple(dimensions),
                partial_trace_real=pr,partial_trace_imaginary=pi,
                effect=hermitian_form(tuple(zip(*pr)),tuple(zip(*pi))),
                trace_remainder=remainder,completely_positive=cp,
                trace_preserving=tp,trace_nonincreasing=remainder['positive'],
                channel=cp and tp,operation=cp and remainder['positive'])
    if input_matrix is not None:
        if len(input_matrix)!=2:
            raise ValueError('input matrix requires real and imaginary parts')
        state=quantum_state_relation(*input_matrix)
        r,s=state['real'],state['imaginary']
        if len(r)!=n:
            raise ValueError('input matrix shape does not match the operation')
        out_r=tuple(tuple(sum(r[i][j]*a[i*m+k][j*m+l]-s[i][j]*b[i*m+k][j*m+l]
                    for i in range(n) for j in range(n)) for l in range(m)) for k in range(m))
        out_i=tuple(tuple(sum(r[i][j]*b[i*m+k][j*m+l]+s[i][j]*a[i*m+k][j*m+l]
                    for i in range(n) for j in range(n)) for l in range(m)) for k in range(m))
        output=hermitian_form(out_r,out_i)
        trace=(sum(out_r[i][i] for i in range(m)),sum(out_i[i][i] for i in range(m)))
        admitted=state['admissible'] and result['operation']
        probability=trace[0] if admitted else None
        conditional=None
        if admitted and probability>0:
            conditional=quantum_state_relation(
                tuple(tuple(v/probability for v in row) for row in out_r),
                tuple(tuple(v/probability for v in row) for row in out_i))
        result.update(input=state,output=output,output_trace=trace,
                      probability=probability,conditional=conditional)
    return result


def quantum_instrument_relation(outcomes, *, dimensions, input_matrix=None):
    """All labeled outcome maps of one instrument, with their common input.

    outcomes contains (label,Choi-real,Choi-imaginary) records. Distinct
    occurrences may have equal maps. Duplicate outcome labels are rejected;
    an empty family is the zero map, not a complete instrument. Outcome
    probabilities and conditional outputs retain the same input. Individual
    outcomes need not preserve trace; their sum must be a channel.

    A missing aggregate outcome has exactly J_missing>=0 with partial trace
    I-tr_output(J_total). Existence requires all supplied outcomes CP and
    this deficit PSD. No completion map is chosen. On an admitted input its
    output can be any PSD matrix with the missing trace; at zero trace it
    is zero, without implying that the entire missing operation is zero.
    """
    outcomes=tuple(outcomes)
    if len({label for label,_,_ in outcomes})!=len(outcomes):
        raise ValueError('instrument outcome labels must be distinct')
    records=tuple((label,quantum_operation_relation(a,b,dimensions=dimensions,
                            input_matrix=input_matrix)) for label,a,b in outcomes)
    if (len(dimensions)!=2 or
        any(type(d) is not int or d<=0 for d in dimensions)):
        raise ValueError('instrument dimensions must be two positive integers')
    size=prod(dimensions)
    total_r=tuple(tuple(sum(record['choi']['real'][i][j] for _,record in records)
                       for j in range(size)) for i in range(size))
    total_i=tuple(tuple(sum(record['choi']['imaginary'][i][j] for _,record in records)
                       for j in range(size)) for i in range(size))
    total=quantum_operation_relation(total_r,total_i,dimensions=dimensions,
                                    input_matrix=input_matrix)
    supplied_cp=all(record['completely_positive'] for _,record in records)
    deficit=total['trace_remainder']
    zero_deficit=not any(v for matrix in (deficit['real'],deficit['imaginary'])
                        for row in matrix for v in row)
    possible=supplied_cp and deficit['positive']
    completion=dict(possible=possible,partial_trace=deficit,
                    condition='J_missing>=0 and tr_output(J_missing)=partial_trace',
                    unique=possible and (zero_deficit or dimensions[1]==1),
                    zero_operation=possible and zero_deficit)
    if input_matrix is not None:
        missing=1-total['probability'] if possible and total['input']['admissible'] else None
        completion.update(probability=missing,
                          output_family=('undefined' if missing is None else
                                         'zero' if missing==0 else 'all PSD matrices with trace probability'))
    return dict(outcomes=records,total=total,completion=completion,
                instrument=supplied_cp and total['channel'])


def linear_response_law(generator, form):
    """One real constant-generator law and its supplied positive inner product.

    G*S=-(G*A+A^T*G)/2=L and G*K=(G*A-A^T*G)/2=J uniquely give
    A=-S+K. No symmetry of A in the displayed coordinates is assumed.
    Passivity means L>=0. Nonpassive generators retain their equations, but
    do not receive the passive norm/decay conclusion.
    For a passive law the existing operation closure gives the largest
    K-invariant subspace in ker L: exactly the initial states of constant
    G-norm in the unforced law. It is not merely the instantaneous kernel.
    No forcing, trajectory, period or physical metric is inferred.
    """
    A = tuple(tuple(map(Fraction, row)) for row in generator)
    G = tuple(tuple(map(Fraction, row)) for row in form)
    n = len(A)
    if len(G) != n or any(len(row) != n for row in A+G):
        raise ValueError('generator and form must be square on the same labels')
    if not positive_semidefinite(G) or exact_evaluation(G, n)['rank'] != n:
        raise ValueError('the declared inner product must be positive definite')
    GA = matrix_multiply(G, A)
    loss = tuple(tuple(-(GA[i][j]+GA[j][i])/2 for j in range(n)) for i in range(n))
    skew_form = tuple(tuple((GA[i][j]-GA[j][i])/2 for j in range(n)) for i in range(n))

    def raise_first_index(B):
        columns = tuple(exact_evaluation(G, n, reading=tuple(B[i][j] for i in range(n)))['particular']
                        for j in range(n))
        return tuple(tuple(columns[j][i] for j in range(n)) for i in range(n))

    S, K = raise_first_index(loss), raise_first_index(skew_form)
    passive = positive_semidefinite(loss)
    closure = linear_observation_completion(loss, (('skew', K),), n) if passive else None
    return dict(generator=A, form=G, dissipation=S, skew=K,
                loss_form=loss, skew_form=skew_form, passive=passive,
                loss_kernel=exact_evaluation(loss, n)['nullspace'],
                unforced_lossless=closure)


def linear_response_reading(generator, form, state, drive):
    """Joint instantaneous readings; state and drive must both be supplied."""
    law = linear_response_law(generator, form)
    z, eta = tuple(map(Fraction, state)), tuple(map(Fraction, drive))
    A, G, loss = law['generator'], law['form'], law['loss_form']
    n = len(A)
    if len(z) != n or len(eta) != n:
        raise ValueError('state and drive must use the same labels as the law')
    derivative = tuple(dot(row, z)+e for row, e in zip(A, eta))
    norm = dot(z, tuple(dot(row, z) for row in G))
    dissipated = dot(z, tuple(dot(row, z) for row in loss))
    supplied = dot(z, tuple(dot(row, eta) for row in G))
    rate = 2*dot(z, tuple(dot(row, derivative) for row in G))
    return dict(law, state=z, drive=eta, derivative=derivative,
                norm_squared=norm, loss=dissipated, drive_pairing=supplied,
                norm_rate=rate)


def response_scene_rows(occurrences=None):
    """Native response records; default retains the original two-state fixture.

    Supplied occurrences are (address,A,G,z,eta), with all quantities on the
    same finite labels. The retained outputs are norm rate and derivative.
    """
    rows = []
    if occurrences is None:
        occurrences = ((('response', s, k, eta), ((-s, -k), (k, -s)),
                         ((1, 0), (0, 1)), (1, 0), eta)
                        for s, k, eta in product((0, 1, 2), (-2, -1, 0, 1, 2),
                                                ((0, 0), (1, 0), (0, 1))))
    for address, A, G, z, eta in occurrences:
        record = linear_response_reading(A, G, z, eta)
        rows.append((address, record['norm_rate'], record['derivative']))
    return tuple(rows)


def dispersion_output(density, field):
    """The declared cold-plasma law on exact represented inputs.

    |G|<1, 0<=P<1-|G|; the two outputs retain their polarization labels.
    """
    density, field = map(Fraction, (density, field))
    if not abs(field) < 1 or not 0 <= density < 1-abs(field):
        raise ValueError('outside the declared cold-plasma domain')
    return density/(1+field), density/(1-field)


def dispersion_relation(readings=()):
    """Complete mode/parameter alternatives for supplied linear readings.

    Each supplied triple (a,b,y) means a*x+b*z=y for the labeled deficits
    x,z. No observation, mean or detector weight is selected by this call.
    The law's exact image is {(0,0)} union {(x,z):0<x<1, 0<z<1}.
    On the positive branch P=2*x*z/(x+z), G=(z-x)/(x+z); at (0,0),
    P=0 and every -1<G<1 is compatible. Thus the returned mode families
    specify all parameter alternatives, not independently selectable ranges.

    positive['particular'] + sum(t_i*directions[i]) describes the modes.
    Its parameter_domain is a point, open interval or open square. The
    particular is an affine expression's origin, not a selected physical
    state; it need not itself be admissible. Bounds are strict. Equations
    and branches are over the reals, with exact represented coefficients.
    """
    readings = tuple(tuple(map(Fraction, row)) for row in readings)
    if any(len(row) != 3 for row in readings):
        raise ValueError('each reading needs two coefficients and its value')
    linear = exact_evaluation(tuple(row[:2] for row in readings), 2,
                              reading=tuple(row[2] for row in readings))
    result = dict(readings=readings, linear=linear, positive=None, zero=None,
                  compatible=False)
    if not linear['compatible']:
        return result
    if all(row[2] == 0 for row in readings):
        result['zero'] = dict(modes=(Fraction(0), Fraction(0)),
                              density=Fraction(0), field_open_interval=(-1, 1))
    p, directions = linear['particular'], linear['nullspace']
    positive = dict(particular=p, directions=directions)
    if len(directions) == 2:
        # Rank zero: the common evaluator supplies the standard free variables.
        positive['parameter_domain'] = dict(kind='open-square', bounds=((0, 1), (0, 1)))
    elif len(directions) == 1:
        lower = upper = None
        for offset, slope in zip(p, directions[0]):
            if slope == 0:
                if not 0 < offset < 1:
                    positive = None
                    break
            else:
                a, b = sorted((-offset/slope, (1-offset)/slope))
                lower = a if lower is None else max(lower, a)
                upper = b if upper is None else min(upper, b)
        if positive is not None:
            if lower >= upper:
                positive = None
            else:
                positive['parameter_domain'] = dict(kind='open-interval', bounds=(lower, upper))
    elif all(0 < value < 1 for value in p):
        positive['parameter_domain'] = dict(kind='point')
        positive['density_field'] = (2*p[0]*p[1]/sum(p), (p[1]-p[0])/sum(p))
    else:
        positive = None
    result['positive'] = positive
    result['compatible'] = positive is not None or result['zero'] is not None
    return result


def dispersion_scene_rows(occurrences=None):
    """Cold-plasma labeled deficits and their arithmetic mean.

    This mean is an exact reading, not an assumed detector/polarization law.
    Supplied occurrences are (address,P,G); repeated occurrences persist.
    Omitting them retains the original fixture, not a bound on the law.
    """
    rows = []
    densities = tuple(map(Fraction, (0, Fraction(1, 8), Fraction(1, 6),
                                      Fraction(2, 9), Fraction(1, 4),
                                      Fraction(1, 3), Fraction(1, 2))))
    fields = tuple(map(Fraction, (Fraction(-1, 2), Fraction(-1, 3), 0,
                                  Fraction(1, 3), Fraction(1, 2))))
    if occurrences is None:
        occurrences = ((('cold-plasma', density, field), density, field)
                       for density, field in product(densities, fields)
                       if density < 1-abs(field))
    for address, density, field in occurrences:
        plus, minus = dispersion_output(density, field)
        rows.append((address, (plus+minus)/2, (plus, minus)))
    return tuple(rows)


def validate_law_scene(scene_ref, rows):
    """Independently verify each routed scene's source-to-reading law."""
    Q = Fraction
    name = scene_ref.split(':', 1)[-1]
    glyphs = dict(glyph_multiplex_rows()) if name == 'alphabet_encoding_return' else {}
    checked = 0
    for source, primary, further in law_output_rows(rows):
        if name == 'action_coefficient_return':
            m, k, q, u = source
            assert further == (m,k,q)
            if m:
                assert m*primary+k*q == u
            else:
                assert primary == (('all-real',) if u==k*q else ('empty',))
        elif name in ('admission_joint_parameters', 'join_projection_order'):
            k, a, b = source
            assert primary == a and further == b and isinstance(k, int)
        elif name == 'alphabet_encoding_return':
            values = glyphs[source]
            assert primary == values[5]
            assert further == (values[0],values[1],values[2])
            assert further[2] == ('discrete-codepoint',source[1])
        elif name == 'ancilla_counterexample':
            label, rho = source
            assert primary == tuple(tuple(rho[2*i][2*j]+rho[2*i+1][2*j+1]
                                          for j in (0,1)) for i in (0,1))
            pt, quadratic = further
            for i,j,k,l in product((0,1), repeat=4):
                assert pt[2*i+l][2*k+j] == rho[2*i+j][2*k+l]
            assert quadratic == pt[1][1]+pt[2][2]-pt[1][2]-pt[2][1]
            assert quadratic == (-1 if label == 'bell' else 0)
        elif name == 'atomic_dependencies':
            mass, nucleus, c, R = source
            frequency_scale, reduced_mass = further
            assert primary == 2 * c * R
            assert (mass+nucleus)*reduced_mass == mass*nucleus
            assert 0 < reduced_mass < mass
            assert mass*frequency_scale == reduced_mass*c*R
        elif name == 'cosmological_units':
            H, hbar, c, G, omega = source
            assert primary == Q(3 * omega * H * H * hbar ** 3 * c ** 5, 8 * G)
            assert further == (H, hbar, c, omega)
        elif name == 'dependent_constants':
            alpha, h, e, c = source
            alpha_read, mu, epsilon = further
            assert primary == Q(1, c * c)
            assert alpha_read == alpha and mu*c*e*e == 2*alpha*h
            assert 2*alpha*h*c*epsilon == e*e and mu*epsilon == primary
        elif name == 'empty_source_not_zero':
            kind, value = source
            if kind == 'real-square':
                expected = () if value<0 else ((0,) if value==0 else (-1,1))
                assert further == ('solutions',expected) and primary == bool(expected)
                assert all(x*x == value for x in expected)
            elif kind == 'reciprocal':
                assert value == 0 and not primary and further == ('undefined','nonzero-domain')
            else:
                assert kind == 'positive-domain' and value <= 0 and not primary
                assert further == ('outside-domain','positive-real')
        elif name == 'energy_coercive_bound':
            q, stiffness, extra_energy, work = source
            energy, squared_displacement = further
            assert energy == Q(stiffness*q*q,2)+extra_energy
            assert squared_displacement == q*q
            assert stiffness*squared_displacement <= 2*energy <= 2*(energy+work)
            assert primary*stiffness == 2*(energy+work)
        elif name == 'finite_return':
            _, k, a, b = source
            assert primary == a and further == b and isinstance(k, int)
        elif name == 'holonomy_not_emission':
            _,E,B,edges=source
            assert tuple(map(sum,zip(*edges)))==(0,0)
            assert primary == (sum(dot(E,e) for e in edges),sum(dot(B,e) for e in edges))==(0,0)
            assert further == (_cross2(E,B),Q(dot(E,E)+dot(B,B),2))
        elif name == 'linear_elimination':
            z1, z2 = source
            assert primary == z1 + z2 and further == (z1, z2)
        elif name == 'maxwell_flux_bound':
            E, B = source
            assert primary == dot(E, E) + dot(B, B)
            assert further == _cross2(E, B)
            assert primary**2-4*further**2 == (dot(E,E)-dot(B,B))**2+4*dot(E,B)**2
            assert 2*abs(further) <= primary
        elif name == 'passive_storage_balance':
            q, p = source
            derivative, energy_rate, output = further
            assert primary == Q(q*q+p*p,2) and derivative == (p,-q-p)
            assert energy_rate == dot((q,p),derivative) == -p*p <= 0
            assert output == p
        elif name == 'port_dual_transport':
            effort, flow, scale = source
            assert primary == effort * flow
            assert further[0] * further[1] == primary
            assert further == (Q(effort, scale), scale * flow)
        elif name == 'power_preserving_interconnection':
            y, k = source
            assert further == (-k * y[1], k * y[0])
            assert dot(y, further) == 0 and primary == dot(y, y)
        elif name == 'quantum_channel_admission':
            _, s, r = source
            assert 0 <= s <= 1 and dot(r,r) <= 1
            assert primary == (s*r[0],s*r[1],1-s*s+s*s*r[2]) and further == r
            assert dot(primary,primary) <= 1
            # Trace preservation: K0^*K0+K1^*K1=diag(1,1).
            assert s*s+(1-s*s) == 1
        elif name == 'quantum_context_return':
            _, x,y,z = source
            assert x*x+y*y+z*z <= 1
            assert primary == (Q(1+z,2),Q(1-z,2))
            assert further == (Q(x,2),Q(-y,2))
            assert primary[0]*primary[1] >= sum(t*t for t in further)
        elif name == 'quantum_gram_bound':
            _,u,v = source
            assert primary == (sum(a*a+b*b for a,b in u),sum(a*a+b*b for a,b in v))
            assert further == (sum(a*c+b*d for (a,b),(c,d) in zip(u,v)),
                               sum(a*d-b*c for (a,b),(c,d) in zip(u,v)))
            assert primary[0] >= 0 and primary[1] >= 0
            assert sum(t*t for t in further) <= primary[0]*primary[1]
        elif name == 'regular_lift_counterexample':
            _, t = source
            if t:
                assert primary == ('exp',Q(-1,t*t))
                assert further == ('unique',-1 if t<0 else 1)
            else:
                assert primary == 0 and further == ('all-real',)
        elif name == 'rlc_mechanical_return':
            _, C,L,r,v,i,u = source
            dv,di,energy_rate,output = further
            assert C>0 and L>0 and r>=0
            assert primary == (Q(C*v*v+L*i*i,2),v)
            assert C*dv == i and L*di == u-v-r*i and output == i
            assert energy_rate == C*v*dv+L*i*di == u*i-r*i*i
        elif name == 'thermochemical_sign':
            if source[0]=='thermal':
                _, hot, cold, k = source
                assert hot>0 and cold>0 and k>=0
                assert primary == Q(k * (hot - cold) ** 2, hot * cold)
                assert further == (hot > cold) - (hot < cold)
            else:
                _,forward,backward=source
                assert source[0]=='chemical' and forward>0 and backward>0
                assert primary==(forward-backward,'log',Q(forward,backward))
                assert further==(forward-backward,0 if forward==backward else 1)
                assert ((forward-backward)>0)==(Q(forward,backward)>1)
        elif name == 'common_reference_return':
            _, signal, reference, path = source
            assert primary == signal - reference - path
            assert further == (signal, reference)
        elif name == 'cycle_flux_return':
            edges = source[1:]
            assert primary == sum(edges) and further == edges
        elif name == 'electromagnetic_gauge_transport':
            _, potential, path, shift = source
            ends = ((0, 1), (1, 2), (2, 0))
            changed_potential = tuple(p - d for p, d in zip(potential, shift))
            changed_path = tuple(path[j] + shift[b] - shift[a]
                                 for j, (a, b) in enumerate(ends))
            expected = tuple(changed_potential[b] - changed_potential[a]
                             + changed_path[j]
                             for j, (a, b) in enumerate(ends))
            assert primary == expected and further == changed_potential
        elif name == 'grounded_harmonic_offset':
            _, g, chi, v0, v1 = source
            assert primary[:2] == (g+v0,g+v1) and further == (g,chi)
            assert all(primary[j+1]+primary[j-1]-2*g == 2*chi*(primary[j]-g)
                       for j in (1,2))
            d0,d1,d2 = (primary[j+1]-primary[j] for j in range(3))
            assert 2*chi*d1 == d2+d0
            if d1:
                assert chi == Q(d2+d0,2*d1)
            if chi != 1:
                assert 2*(1-chi)*g == primary[2]+primary[0]-2*chi*primary[1]
        elif name == 'magnetic_absolute_scale_return':
            _, C,L,resistance,dv = source
            alpha,beta,derivative,current = primary
            assert derivative == dv and current == C*dv
            assert alpha == C*L and beta == C*resistance and further == (C,L,resistance)
            if dv:
                assert Q(current,dv) == C
            else:
                assert current == 0
        elif name == 'mutual_energy_cross_terms':
            _, i1, i2 = source
            flux = (3 * i1 + i2, i1 + 3 * i2)
            assert primary == Q(i1 * flux[0] + i2 * flux[1], 2)
            assert further == flux
        elif name == 'nonlinear_energy_coenergy':
            _, current = source
            flux, energy, coenergy = further
            assert flux == current + current ** 3
            assert energy == Q(current * current, 2) + Q(3 * current ** 4, 4)
            assert coenergy == Q(current * current, 2) + Q(current ** 4, 4)
            assert energy + coenergy == primary == current * flux
        elif name == 'nonlinear_feedforward_composes':
            kind, start, displacement = source
            flux = lambda x: x + x ** 3
            energy = lambda x: Q(x * x, 2) + Q(3 * x ** 4, 4)
            expected = (flux(start + displacement) - flux(start),
                        energy(start + displacement) - energy(start))
            assert primary == expected
            if kind == 'split':
                step = displacement // 2
                assert further == tuple((flux(i + step) - flux(i),
                                         energy(i + step) - energy(i))
                                        for i in (start, start + step))
                assert tuple(sum(part[j] for part in further) for j in (0, 1)) == primary
            else:
                assert kind == 'direct' and further == ('direct',)
        elif name == 'section_independent_calibration':
            _,alpha,beta,v,dv,currents=source
            # Recompute all seven target laws directly, not with the generator.
            states=tuple((Q(i,dv),alpha*dv/i,beta*dv/i,Q(i*v,dv),i,
                          alpha*dv,Q(i,2*dv)*(v*v+alpha*dv*dv)) for i in currents)
            delta=lambda a,b:tuple(y-x for x,y in zip(a,b))
            assert primary==delta(states[0],states[2])
            assert further==(delta(states[0],states[1]),delta(states[1],states[2]))
            assert tuple(a+b for a,b in zip(*further))==primary
        elif name == 'sensor_law_not_storage_law':
            _, current, linear, reference = source
            assert primary == linear * current + current ** 3
            assert further == (Q(linear * current ** 2, 2)
                               + Q(3 * current ** 4, 4) + reference)
        else:
            raise AssertionError("unvalidated equation scene")
        checked += 1
    return checked


def validate_greek_operation(name, rows):
    """Recompute every finite Greek-operation row from its stated source."""
    def divisors(n):
        return tuple(d for d in range(1, n + 1) if n % d == 0)

    def totient(n):
        return sum(gcd(k, n) == 1 for k in range(1, n + 1))

    def mobius(n):
        factors = 0
        remaining = n
        p = 2
        while p * p <= remaining:
            if remaining % p == 0:
                remaining //= p
                if remaining % p == 0:
                    return 0
                factors += 1
                while remaining % p == 0:
                    remaining //= p
            p += 1
        if remaining > 1:
            factors += 1
        return -1 if factors % 2 else 1

    def valuation(n, p):
        value = 0
        while n and n % p == 0:
            value += 1
            n //= p
        return value

    def order_mod(a, modulus):
        if gcd(a, modulus) != 1:
            return 0
        value = 1
        for k in range(1, modulus + 1):
            value = value * a % modulus
            if value == 1:
                return k
        raise AssertionError("finite unit order not found")

    def syndrome(word):
        value = 0
        for position in range(7):
            if word >> position & 1:
                value ^= position + 1
        return value

    checked = 0
    square_sets = {}
    for source, primary, further in law_output_rows(rows):
        if name in ('rho','Delta','psi','Eta_unit','Theta_total'):
            if len(source)>=2 and source[-2]=='occurrence':
                assert type(source[-1]) is int and source[-1]>0
                source=source[:-2]
        if name in ('Phi','phi','zeta','mu','lambda','tau','omega','nu_p'):
            base=source[:2]
            assert source==base or (source[2]=='occurrence' and type(source[3]) is int
                                   and source[3]>0 and len(source)==4)
            source=base
            numeric=source if name in ('Phi','phi','nu_p') else source[1:]
            assert all(type(x) is int and x>=1 for x in numeric)
            if name=='nu_p':
                p=source[1]
                assert p>=2 and all(p%d for d in range(2,isqrt(p)+1))
        if name == 'Phi':
            n, k = source
            assert n % k == 0 and further == (n,k,totient(k))
            assert len(primary)-1 == totient(k) and primary[-1] == 1
            others = (1,)
            for d in divisors(k):
                if d != k:
                    others = polynomial_product(others, cyclotomic_coefficients(d))
            assert polynomial_product(others, primary) == (-1,)+(0,)*(k-1)+(1,)
        elif name == 'phi':
            length, k = source
            divides = length % k == 0
            assert primary == (totient(k) if divides else 0)
            assert further == (k, divides)
        elif name == 'zeta':
            _, n = source
            expected = tuple((d, totient(d)) for d in divisors(n))
            assert further == expected and primary == sum(value for _, value in expected)
        elif name == 'mu':
            _, n = source
            expected = tuple((d, mobius(n // d)) for d in divisors(n))
            assert further == expected
            assert primary == sum(d * coefficient for d, coefficient in expected)
        elif name == 'lambda':
            _, modulus = source
            expected = ((1,) if modulus==1 else tuple(sorted(order_mod(a, modulus)
                                    for a in range(1, modulus)
                                    if gcd(a, modulus) == 1)))
            least = 1
            for order in expected:
                least = least * order // gcd(least, order)
            assert further == expected and primary == least
        elif name == 'tau':
            _, n = source
            assert further == divisors(n) and primary == len(further)
        elif name == 'omega':
            _, n = source
            # Independent factorization witness: all listed bases prime,
            # positive exponents, unique ordered labels, complete product n.
            assert tuple(sorted(set(p for p,e in further)))==tuple(p for p,e in further)
            assert all(type(p) is int and p>=2 and all(p%d for d in range(2,isqrt(p)+1))
                       and type(e) is int and e>0 for p,e in further)
            assert prod(p**e for p,e in further)==n and primary==len(further)
        elif name == 'nu_p':
            n, p = source
            value = valuation(n, p)
            assert primary == value and further == n // (p ** value)
        elif name == 'rho':
            b, modulus, residue = source
            assert all(type(x) is int for x in source) and modulus>0 and 0<=residue<modulus
            assert primary == (b * residue) % modulus
            assert further == (b * residue) // modulus
        elif name == 'chi':
            x = source[-1]
            if source[0]=='chi_quadratic':
                _,p,occurrence,x=source
                assert type(p) is int and p>=3 and p%2 and all(p%d for d in range(3,isqrt(p)+1,2))
                assert type(x) is int and type(occurrence) is int and occurrence>=0
                assert further==x%p and further!=0
                if p not in square_sets:
                    square_sets[p]={a*a%p for a in range(1,p)}
                assert primary==(1 if further in square_sets[p] else -1)
            else:
                assert source[0]=='chi' and type(x) is int
                assert primary == (1 if x % 2 == 0 else -1) and further == x
        elif name == 'Delta':
            a, b, c = source
            assert primary == (b - a, c - b, a - c) and further == source
        elif name in ('epsilon', 'kappa'):
            _, word = source
            syn = syndrome(word)
            leader = 0 if syn == 0 else 1 << (syn - 1)
            center = word ^ leader
            expected = (leader, center) if name == 'epsilon' else (center, leader)
            assert (primary, further) == expected
        elif name == 'sigma':
            _, width, x = source
            assert type(width) is int and width>=0 and 0<=x<1<<width
            assert primary == ((1<<width)-1) ^ x and further == _popcount(x)
        elif name == 'psi':
            x, bit = source
            assert type(x) is int and type(bit) is int and bit in (0,1)
            assert primary == 2 * x + bit and further == bit
        elif name in ('Pi_prod', 'Sigma_sum'):
            _, supplied, mask = source
            assert 0<=mask<1<<len(supplied)
            values = tuple(v for j,v in enumerate(supplied) if mask >> j & 1)
            product_value = prod(values) if values else 1
            sum_value = sum(values)
            expected = ((product_value, sum_value) if name == 'Pi_prod'
                        else (sum_value, product_value))
            assert (primary, further) == expected
        elif name in ('Iota_incidence', 'Gamma_overlap'):
            left, right = source[-2:]
            overlap = _popcount(left & right)
            union = _popcount(left | right)
            identity = _popcount(left) + _popcount(right) - _popcount(left ^ right)
            expected = ((left & right, union) if name == 'Iota_incidence'
                        else (identity, overlap))
            assert (primary, further) == expected
        elif name == 'Eta_unit':
            width, x = source
            assert type(width) is int and width>=0 and type(x) is int and 0<=x<1<<width
            assert primary == (-x) % (1 << width)
            assert further == ((((1 << width) - 1) ^ x), 1)
        elif name == 'Theta_total':
            assert primary == sum(source) and further == source
        else:
            raise AssertionError("unvalidated Greek operation")
        checked += 1
    return checked


def _numeric_atoms(value):
    """Exact rational atoms in a nested attained reading; booleans stay typed."""
    if isinstance(value, bool):
        return ()
    if isinstance(value, (int, Fraction)):
        q = Fraction(value)
        return ((q.numerator, q.denominator),)
    if isinstance(value, tuple):
        return tuple(atom for item in value for atom in _numeric_atoms(item))
    return ()
def _boolean_atoms(value):
    if isinstance(value, bool):
        return (value,)
    if isinstance(value, tuple):
        return tuple(atom for item in value for atom in _boolean_atoms(item))
    return ()
def glyph_multiplex_rows(extra_occurrences=()):
    """English, Greek, variant and numeral occurrences under exact readers.

    Repeated supplied inscriptions retain their individual input occurrences.
    The first (glyph,codepoint) address stays unchanged; later occurrences
    append their repetition index. That address is not a physical quantity or
    a new reading: equal complete readings still share a compatible class.
    """
    greek_names = (
        'alpha', 'beta', 'gamma', 'delta', 'epsilon', 'zeta', 'eta',
        'theta', 'iota', 'kappa', 'lambda', 'mu', 'nu', 'xi', 'omicron',
        'pi', 'rho', 'sigma', 'tau', 'upsilon', 'phi', 'chi', 'psi',
        'omega')
    occurrences = []
    for upper, lower in zip(LATIN_UPPER, LATIN_LOWER):
        role_id = 'LAT-' + upper
        occurrences.extend(((upper, ord(upper), role_id, 'Latin', 'upper', upper),
                            (lower, ord(lower), role_id, 'Latin', 'lower', upper)))
    for name, upper, lower in zip(greek_names, GREEK_UPPER_CODEPOINTS,
                                  GREEK_LOWER_CODEPOINTS):
        role_id = 'GR-' + name
        occurrences.extend(((f'U+{upper:04X}', upper, role_id, 'Greek', 'upper', name),
                            (f'U+{lower:04X}', lower, role_id, 'Greek', 'lower', name)))
    occurrences.append(('U+03C2', 0x03C2, 'GR-sigma', 'Greek',
                        'contextual-final', 'sigma'))
    for codepoint, role_id in GREEK_VARIANTS:
        occurrences.append((f'U+{codepoint:04X}', codepoint, role_id, 'Greek', 'technical-variant',
                            ALPHABET_ROLE_BY_ID[role_id][1]))
    for digit in '0123456789':
        occurrences.append((digit, ord(digit), 'DIGIT-' + digit, 'Numeral', 'digit', digit))
    occurrences.extend(extra_occurrences)

    rows = []; repetitions = {}
    for glyph, codepoint, role_id, script, form, family in occurrences:
        base=(glyph,codepoint)
        repetition=repetitions.get(base,0)
        source=base if repetition==0 else base+('occurrence',repetition)
        repetitions[base]=repetition+1
        if role_id in ROLE_OPERATIONAL_NAMES:
            role = (role_id, ROLE_OPERATIONAL_NAMES[role_id])
        else:
            role = (role_id, ('numeral value ' if form == 'digit'
                              else 'supplied inscription ') + family)
        if form == 'digit':
            case_return = ('numeral', int(glyph))
        elif form == 'technical-variant':
            case_return = ('variant-of', ALPHABET_ROLE_BY_ID[role_id][3])
        elif form == 'contextual-final':
            case_return = ('contextual-form-of', 'GR-sigma')
        elif form in ('upper', 'lower'):
            case_return = ('case-family', script, family)
        else:
            case_return = ('supplied-form', script, form, family)
        truth = (script == 'Latin', script == 'Greek', script == 'Numeral',
                 form == 'upper', form == 'lower')
        readings = (role, (script, form, family),
                    ('discrete-codepoint', codepoint),
                    codepoint % 2, truth, case_return)
        rows.append((source, readings))
    return tuple(rows)


def boolean_multiplex_rows():
    """All three-input truth tables with their exact unequal NOT readings."""
    rows = []
    for mask in range(256):
        values = tuple((mask >> x) & 1 for x in range(8))
        anf = list(values)
        for bit in range(3):
            for monomial in range(8):
                if monomial >> bit & 1:
                    anf[monomial] ^= anf[monomial ^ (1 << bit)]
        support = tuple(index for index, coefficient in enumerate(anf) if coefficient)
        degree = max((_popcount(index) for index in support), default=-1)
        affine = degree <= 1
        readings = (values, mask in (0, 255), degree,
                    (tuple((i, anf[i]) for i in range(8) if _popcount(i) <= 1),
                     tuple((i, anf[i]) for i in range(8) if _popcount(i) > 1)),
                    255 ^ mask,
                    sum(values) % 2, affine,
                    ('finite-discrete-function', 3, 8))
        rows.append((('truth-table', mask), readings))
    return tuple(rows)


def multiplexed_role_scene_rows():
    """All routed English/Greek roles joined to law, numeral and logic readings."""
    rows = []
    for role_id, family, kind, parent, scene_refs in ALPHABET_ROLE_RECORDS:
        role = (role_id, ROLE_OPERATIONAL_NAMES[role_id], family, kind, parent)
        for scene_ref in scene_refs:
            for source, primary, further in law_output_rows(law_scene_rows(scene_ref)):
                numeric = _numeric_atoms((primary, further))
                booleans = _boolean_atoms((primary, further))
                parity = tuple((denominator == 1,
                                numerator % 2 if denominator == 1 else None)
                               for numerator, denominator in numeric)
                readings = (
                    role,
                    (scene_ref, primary),
                    (scene_ref, further),
                    ('defined', numeric) if numeric else ('undefined', 'no-rational-atom'),
                    ('defined', booleans) if booleans else ('undefined', 'no-Boolean-atom'),
                    ('defined', parity) if parity else ('undefined', 'no-rational-atom'),
                    ('finite-exact-fixture', scene_ref))
                rows.append(((role_id, scene_ref, source), readings))
    return tuple(rows)


def role_scene_palette(include_native_source=False):
    """Unfold the maintained role readings without silently adding an address.

    The optional native-source reading comes from the occurrence address, not
    from splitting the old seven outputs. It therefore adds an actual test.
    """
    names=('role_id','operation','family','kind','parent','scene','primary',
           'further','numerical','boolean_availability','parity','fixture_status')
    rows=[]
    for source,readings in multiplexed_role_scene_rows():
        role=readings[0]; scene,primary=readings[1]
        assert readings[2][0]==scene and source[0]==role[0] and source[1]==scene
        values=role+(scene,primary,readings[2][1])+readings[3:]
        if include_native_source:
            values=values[:6]+(source[2],)+values[6:]
        rows.append((source,values))
    if include_native_source: names=names[:6]+('native_source',)+names[6:]
    return names,PreparedReadings(rows)


def constant_equations(q):
    """The five joint equations; G here is Catalan's slot, not Newton's G."""
    q = {name: _represented_values((value,))[0] for name, value in q.items()}
    return (
        96*q['S']-9*q['zeta']+4*q['pi']**2*q['ell']-4*q['ell']**3-24*q['pi']*q['G'],
        15*q['sigma']*q['h']**3*q['c']**2-2*q['pi']**5*q['k']**4,
        2*q['alpha']*q['epsilon']*q['h']*q['c']-q['e']**2,
        2*q['h']*q['Rinfty']-q['alpha']**2*q['me']*q['c'],
        q['Rgas']-q['NA']*q['k'])


def constant_completion(independent):
    """Unique five dependent values on the nonzero-denominator domain.

    Analytic definitions and measurement constraints remain equations on the
    same values. Rational fixtures of this enlarged family are not measured
    values of pi, log(2), zeta(3) or Catalan's constant.
    """
    q = {name: Fraction(value) if type(value) is int else _represented_values((value,))[0]
         for name,value in independent.items()}
    if any(q[name] == 0 for name in ('alpha','h','c')):
        raise ValueError('use the complete equations at a zero denominator')
    q['S'] = Fraction(1,96)*(9*q['zeta']-4*q['pi']**2*q['ell']
                             +4*q['ell']**3+24*q['pi']*q['G'])
    q['sigma'] = 2*q['pi']**5*q['k']**4/(15*q['h']**3*q['c']**2)
    q['epsilon'] = q['e']**2/(2*q['alpha']*q['h']*q['c'])
    q['Rinfty'] = q['alpha']**2*q['me']*q['c']/(2*q['h'])
    q['Rgas'] = q['NA']*q['k']
    return q


def constant_relation(independent, supplied=None):
    """All rational dependent assignments of the same five raw equations.

    The eleven supplied values are fixed jointly, not independently varied
    within a solution. Zero coefficients retain free or inconsistent branches.
    Analytic definitions, positivity and empirical constraints are additional
    relations, not consequences of treating the symbols as rational slots.
    """
    names=('pi','ell','zeta','G','c','h','k','alpha','e','me','NA')
    dependent=('S','sigma','epsilon','Rinfty','Rgas')
    if set(independent)!=set(names):
        raise ValueError('supply precisely the eleven independent constant slots')
    q={name:Fraction(independent[name]) for name in names}
    supplied={} if supplied is None else dict(supplied)
    if not set(supplied)<=set(dependent):
        raise ValueError('observations must address dependent constant slots')
    supplied={name:Fraction(value) for name,value in supplied.items()}
    zero=constant_equations(dict(q,**dict.fromkeys(dependent,Fraction(0))))
    columns=tuple(tuple(value-base for value,base in zip(
        constant_equations(dict(q,**{key:Fraction(key==name) for key in dependent})),zero))
        for name in dependent)
    matrix=tuple(zip(*columns))
    rhs=tuple(-value for value in zero)
    for name in dependent:
        if name in supplied:
            matrix += (tuple(Fraction(key==name) for key in dependent),)
            rhs += (supplied[name],)
    relation=exact_evaluation(matrix,len(dependent),reading=rhs)
    return dict(independent=q,dependent_names=dependent,supplied=supplied,
                matrix=matrix,reading=rhs,**relation)


def coupled_constant_multiplex_rows():
    """Named English/Greek slots, exact numerals and shared equation effects."""
    names = tuple(CONSTANT_SLOT_BINDINGS)

    incidence = {
        name: tuple(index for index, equation_names in enumerate((
            ('S', 'zeta', 'pi', 'ell', 'G'),
            ('sigma', 'h', 'c', 'pi', 'k'),
            ('alpha', 'epsilon', 'h', 'c', 'e'),
            ('h', 'Rinfty', 'alpha', 'me', 'c'),
            ('Rgas', 'NA', 'k'))) if name in equation_names)
        for name in names
    }

    rows = []
    for fixture, scale in enumerate(map(Fraction, (1, 2, 3, Fraction(1, 3)))):
        q = dict(zip(('pi', 'ell', 'zeta', 'G', 'c', 'h', 'k', 'alpha',
                      'e', 'me', 'NA'),
                     (scale * value for value in (2, 3, 5, 7, 11, 13, 17,
                                                   19, 23, 29, 31))))
        q = constant_completion(q)
        values = tuple(q[name] for name in names)
        assert constant_equations(q) == (0, 0, 0, 0, 0)
        for index, name in enumerate(names):
            value = q[name]
            changed = list(values)
            changed[index] = 2 * value
            effect = constant_equations(dict(zip(names,changed)))
            parity = (True, value.numerator % 2) if value.denominator == 1 else (False, None)
            readings = (
                (name, tuple((role_id, ROLE_OPERATIONAL_NAMES[role_id])
                             for role_id in CONSTANT_SLOT_BINDINGS[name])),
                (value.numerator, value.denominator),
                incidence[name],
                effect,
                parity,
                (value > 0, value == 0),
                ('positive-real-equation-coordinate', 'exact-rational-fixture'),
                (value.denominator, value.numerator))
            rows.append((('constant-equation', fixture, name), readings))
    return tuple(rows)


def physical_constant_serialization_rows():
    """The current registry's exact/recommended numerals with their typed status."""
    rows = []
    for name, numeral, unit, exact, uncertainty, bindings in PHYSICAL_CONSTANT_SERIALIZATIONS:
        value = Fraction(numeral)
        parity = ((True, value.numerator % 2) if value.denominator == 1
                  else (False, None))
        readings = (
            (name, tuple((role_id, ROLE_OPERATIONAL_NAMES[role_id])
                         for role_id in bindings)),
            (value.numerator, value.denominator),
            numeral,
            unit,
            exact,
            ('defined', Fraction(uncertainty)) if uncertainty
            else ('defined', Fraction(0)),
            parity,
            ('exact-SI-definition' if exact else 'recommended-estimate',
             'positive-real-physical-quantity',
             'discrete-numeral-serialization'))
        rows.append((('physical-constant', name), readings))
    return tuple(rows)


def numeral_character_rows():
    """Every character occurrence of the supplied physical-constant numerals.

    Repeated digits remain distinct occurrences.  Decimal punctuation, signs
    and exponent markers enter exactly where the actual strings contain them.
    No numeral is truncated, reduced modulo a code length or recoded as a bit.
    """
    rows = []
    for name, numeral, unit, exact, uncertainty, bindings in PHYSICAL_CONSTANT_SERIALIZATIONS:
        for position, character in enumerate(numeral):
            readings = (character, numeral, Fraction(numeral), unit, exact,
                        ('defined', int(character)) if character in '0123456789'
                        else ('undefined', 'not-a-decimal-digit'),
                        bindings)
            rows.append(((name, position), readings))
    return tuple(rows)


def attained_value_questions(rows, position):
    """The complete equality incidence of one native reading's attained values.

    Labels are the actual typed values, not a chosen number of check columns.
    Empty, decimal, alphabetic and extended repertoires use the same relation.
    """
    rows = tuple(rows)
    if position not in all_reading_positions(rows):
        raise ValueError("reading not supplied")
    values = {}
    for _, readings in rows:
        values.setdefault(reading_key(readings[position]), readings[position])
    labels = tuple(values.values())
    questions = tuple((source, tuple(reading_key(readings[position]) == reading_key(label)
                                     for label in labels))
                      for source, readings in rows)
    return labels, questions


def symbol_pointer_rows(last_symbol):
    """The user's two literal 16-place displays, with native roles intact.

    0 and G occupy the alternative last inscription.  An ordinal agreement
    there is not numeric or operational identity.  Hexadecimal interpretation
    is explicit; G has no hexadecimal digit value.
    """
    if last_symbol not in ('0', 'G'):
        raise ValueError("require the supplied 0 or G alternative")
    alphabet = '123456789ABCDEF' + last_symbol
    glyphs = {source[0]: readings for source, readings in glyph_multiplex_rows()}
    rows = []
    for position, symbol in enumerate(alphabet):
        native = glyphs[symbol]
        role_id = native[0][0]
        hexadecimal = (('defined', int(symbol, 16)) if symbol in '0123456789ABCDEF'
                       else ('undefined', 'not-a-hexadecimal-digit'))
        refs = ALPHABET_ROLE_BY_ID[role_id][4] if role_id in ALPHABET_ROLE_BY_ID else ()
        readings = (symbol, position, native[0], hexadecimal,
                    ('equation-references', refs), native[1])
        rows.append(((last_symbol, symbol), readings))
    return tuple(rows)


def symbol_equation_rows(last_symbol):
    """Actual equation/constant occurrences reached by each display inscription.

    Reference names locate the equations; their attained outputs, not reference
    membership, determine the compatibility comparisons in these records.
    Digit uses retain every position in the supplied physical-constant strings.
    """
    rows = []
    numeral_rows = numeral_character_rows()
    for occurrence, pointer in symbol_pointer_rows(last_symbol):
        symbol, _, role, numeral, (_, refs), _ = pointer
        for ref in refs:
            for source, primary, further in law_output_rows(law_scene_rows(ref)):
                readings = (symbol, numeral, role, (ref, primary), (ref, further))
                rows.append((occurrence + (ref, source), readings))
        if symbol in '0123456789':
            for address, values in numeral_rows:
                if values[0] == symbol:
                    readings = (symbol, numeral, role,
                                ('physical-numeral', values[1:4]),
                                ('physical-status-and-bindings', values[4], values[6]))
                    rows.append((occurrence + ('physical-numeral', address), readings))
    return tuple(rows)


def instrument_rows(rows, positions, effect):
    """A supplied instrument with every complete native occurrence retained.

    positions specifies this instrument's input law, not which parts of the
    occurrence may survive. Equal instrument outputs need not identify either
    their selected inputs or the remainder of their native context.
    """
    rows = PreparedReadings(rows)
    available = all_reading_positions(rows)
    positions = tuple(positions)
    if len(set(positions)) != len(positions) or not set(positions) <= set(available):
        raise ValueError("invalid instrument input readings")
    return named_law_readings(('native', 'instrument'),
        ((source, readings, effect(tuple(readings[j] for j in positions)))
         for source, readings in rows))


def instrument_alternatives(rows, source):
    """Native inputs still compatible with one attained instrument output."""
    rows = PreparedReadings(rows)
    horizon = set(multiplex_horizon(rows, source, (1,)))
    return tuple((candidate, readings[0]) for candidate, readings in rows
                 if candidate in horizon)


def reading_key(value):
    """Equality in the supplied type; Python's True == 1 is not a type map."""
    if isinstance(value, tuple):
        return (tuple, tuple(reading_key(item) for item in value))
    return (type(value), value)


class PreparedReadings(tuple):
    """One attained scene: native rows, equality classes and their occurrences.

    Only supplied exact readings enter these indexes. An unavailable reading
    needs its explicit typed value; uncertain compatibility is not equality.
    No missing combination is added to the attained joint image.
    """

    def __new__(cls, rows):
        if isinstance(rows, cls):
            return rows
        result = super().__new__(cls, rows)
        if len({source for source, _ in result}) != len(result):
            raise ValueError("duplicate occurrence address")
        width = len(result[0][1]) if result else 0
        if any(len(values) != width for _, values in result):
            raise ValueError("reading unavailable: supply its explicit availability value")
        result.positions = tuple(range(width))
        result.typed = {source: tuple(reading_key(value) for value in values)
                        for source, values in result}
        result.partitions = [{} for _ in result.positions]
        for source, values in result.typed.items():
            for j, value in enumerate(values):
                result.partitions[j].setdefault(value, set()).add(source)
        result._groups = {}
        result._views = {}
        result._evaluations = {}
        return result

    def groups(self, positions=None):
        positions = self.positions if positions is None else tuple(positions)
        if len(set(positions)) != len(positions) or not set(positions) <= set(self.positions):
            raise ValueError('invalid reading family')
        if positions not in self._groups:
            groups = {}
            for source, readings in self:
                key = tuple(self.typed[source][j] for j in positions)
                if key not in groups:
                    groups[key] = [tuple(readings[j] for j in positions), []]
                groups[key][1].append(source)
            self._groups[positions] = tuple((values, tuple(members))
                                           for values, members in groups.values())
        return self._groups[positions]

    def condition_readings(self, conditions, positions=None):
        """Joint truth/applicability readings of this SAME attained scene.

        Each (name,predicate) evaluates predicate(source,native_values) as
        True, False or None (undefined). It is not a restriction of the scene.
        For a restricted scene use its actual rows; an omitted displayed
        position does not remove an occurrence or any of its conditions.

        Per-condition index sets refer to states below. possible/possible_not
        require an attained True/False witness; forced/forced_not require that
        status throughout the class, including applicability. ambiguous has
        both True and False witnesses. undefined is separate, never a NOT.
        For a total predicate these are exactly proof (P36)-(P38).
        The joint patterns retain all conditions on each original occurrence;
        their marginal possible sets do not authorize recombination.
        """
        conditions=tuple(conditions)
        names=tuple(name for name,_ in conditions)
        if len(set(names))!=len(names):
            raise ValueError('condition names must be distinct')
        positions=self.positions if positions is None else tuple(positions)
        groups=self.groups(positions)
        by_occurrence={}
        for source,values in self:
            statuses=tuple(predicate(source,values) for _,predicate in conditions)
            if any(s is not True and s is not False and s is not None for s in statuses):
                raise ValueError('condition must be True, False or None')
            by_occurrence[source]=statuses
        joint=[]
        for _,members in groups:
            patterns={}
            for source in members:
                patterns.setdefault(by_occurrence[source],[]).append(source)
            joint.append(tuple((pattern,tuple(xs)) for pattern,xs in patterns.items()))
        descriptions={}
        for j,name in enumerate(names):
            statuses=tuple(frozenset(pattern[j] for pattern,_ in patterns)
                           for patterns in joint)
            descriptions[name]=dict(
                possible=tuple(i for i,s in enumerate(statuses) if True in s),
                forced=tuple(i for i,s in enumerate(statuses) if s=={True}),
                possible_not=tuple(i for i,s in enumerate(statuses) if False in s),
                forced_not=tuple(i for i,s in enumerate(statuses) if s=={False}),
                ambiguous=tuple(i for i,s in enumerate(statuses) if True in s and False in s),
                undefined=tuple(i for i,s in enumerate(statuses) if None in s),
                exact=all(s=={True} or s=={False} for s in statuses))
        return dict(names=names,positions=positions,
            states=tuple(values for values,_ in groups),
            occurrences=tuple(members for _,members in groups),
            by_occurrence=by_occurrence,joint_patterns=tuple(joint),
            conditions=descriptions,
            scope='attained joint predicates; undefined is not false; index sets address states')

    def matching(self, supplied):
        if not set(supplied) <= set(self.positions):
            raise ValueError('query position is not supplied by this relation')
        selected = set(self.typed)
        for j, value in supplied.items():
            selected.intersection_update(self.partitions[j].get(reading_key(value), ()))
        return tuple(source for source, _ in self if source in selected)

    def patterns(self, anchors, positions=None):
        """Joint disagreements at arbitrary anchors, with named joint incidences."""
        anchors = tuple(anchors)
        positions = self.positions if positions is None else tuple(positions)
        self.groups(positions)  # validate, and reuse the same attained scene
        if len(set(anchors)) != len(anchors) or not set(anchors) <= set(self.typed):
            raise ValueError('distinct attained anchors required')
        labels = tuple((anchor, j) for anchor in anchors for j in positions)
        patterns = {}
        for values, members in self.groups(positions):
            typed = dict(zip(positions, map(reading_key, values)))
            support = frozenset((anchor, j) for anchor, j in labels
                                if self.typed[anchor][j] != typed[j])
            patterns.setdefault(support, []).extend(members)
        order = {source: i for i, (source, _) in enumerate(self)}
        return labels, tuple((support, tuple(sorted(members, key=order.__getitem__)))
                             for support, members in patterns.items())

    def operation_completion(self, positions, operations):
        """Greatest observational congruence for supplied finite partial laws.

        Each (name, arity, table) gives the COMPLETE admitted operation domain:
        a tuple absent from table is undefined, not an unobserved input. Table
        outputs are original occurrence addresses. All one-hole primitive
        contexts participate, with no composition-depth cutoff. The fixed
        partition respects every finite composition of these operations.
        Contexts outside the supplied domain sections are identically
        undefined: they are represented by that rule, not enumerated.
        This is not an algorithm for unspecified or infinite operation laws.
        """
        initial=tuple(members for _,members in self.groups(positions))
        sources=tuple(self.typed); carrier=set(sources); laws=[]; names=set()
        for name,arity,table in operations:
            if name in names or type(arity) is not int or arity<0:
                raise ValueError('distinct operation names and nonnegative integer arities required')
            names.add(name); table=dict(table)
            if any(not isinstance(args,tuple) or len(args)!=arity or
                   not set(args)<=carrier or output not in carrier
                   for args,output in table.items()):
                raise ValueError('operation domain and image must use original occurrence addresses')
            laws.append((name,arity,table))
        contexts=[]; context_counts={}
        for name,arity,table in laws:
            start=len(contexts)
            for slot in range(arity):
                sections={}
                for args,out in table.items():
                    fixed=args[:slot]+args[slot+1:]
                    sections.setdefault(fixed,{})[args[slot]]=out
                for fixed,outputs in sections.items():
                    contexts.append((name,slot,fixed,outputs))
            total=arity*len(sources)**(arity-1) if arity else 0
            active=len(contexts)-start
            context_counts[name]=dict(total=total,defined_somewhere=active,
                                      everywhere_undefined=total-active)
        classes=initial; refinements=[]
        while True:
            block={x:i for i,members in enumerate(classes) for x in members}
            groups={}
            for x in sources:
                signature=(block[x],tuple((1,block[out[x]]) if x in out else (0,)
                    for name,slot,fixed,out in contexts))
                groups.setdefault(signature,[]).append(x)
            refined=tuple(tuple(xs) for xs in groups.values())
            if refined==classes: break
            refinements.append(refined); classes=refined
        induced={}
        for name,arity,table in laws:
            quotient={}
            for args,out in table.items():
                key=tuple(block[x] for x in args); value=block[out]
                if key in quotient: assert quotient[key]==value
                quotient[key]=value
            induced[name]=dict(arity=arity,table=quotient)
        return dict(initial_classes=initial,classes=classes,block_by_occurrence=block,
            refinements=tuple(refinements),contexts=tuple(contexts),operations=tuple(laws),
            context_counts=context_counts,
            absent_context='undefined on every original occurrence',induced=induced,
            scope='complete supplied finite partial operations; all generated one-hole contexts')

    def relation(self, positions=None, *, supplied=None, compatibility=None,
                 anchors=None, weights=None, tests=None, target=None, targets=None,
                 target_classes=True, aggregate_supplied=None, operations=None,
                 conditions=None):
        """Requested readings of this one attained scene.

        Tests/aggregate targets act on restricted joint values; named occurrence
        targets act on complete native values. joint_targets retains their
        simultaneous attained values and original occurrences; targets contains
        only projections of that record, not separately combinable possibilities.
        A compatibility predicate acts on
        (source, native values) and is True, False or None (undefined). It is a
        simultaneous query, not an overlap relation promoted to a partition.
        Rank and mixed calculations occur only when their tests/anchors are
        requested. Set target_classes=False for target values only in the
        queried compatible family. The original occurrence addresses never
        become mass labels. aggregate_supplied addresses named aggregate tests,
        not occurrences: unspecified responses remain under ALL test equations.
        If occurrence weights are supplied, they constrain the same query:
        every aggregate is fixed by those weights. Conflicting aggregate values
        leave no completion, even if other weights could realize them.
        operations, when supplied, are complete finite partial operation tables
        on these occurrences. Their observational completion retains domain
        status and all composition contexts, without changing the native rows.
        Finite Python floats in weights and scalar test/target coefficients
        mean their exact represented values, as in the public profile law.
        No rounded subtotal or product defines another reading's residual.
        conditions describes joint truth/applicability across the full scene
        at positions, like operation_completion. A supplied query's selection
        is reported separately; it does not silently delete occurrences from
        that scene. Restrict the actual rows to describe a restricted scene.
        """
        positions = self.positions if positions is None else tuple(positions)
        groups = self.groups(positions)
        if positions not in self._views:
            self._views[positions] = dict(carrier=tuple(self.typed), positions=positions,
                states=tuple(v for v, _ in groups), occurrences=tuple(xs for _, xs in groups),
                multiplicities=tuple(len(xs) for _, xs in groups),
                unique_occurrence_by_state=tuple(len(xs) == 1 for _, xs in groups))
        result = dict(self._views[positions], readings=self)
        if operations is not None:
            result['operation_completion']=self.operation_completion(positions,operations)
        if conditions is not None:
            result['condition_readings']=self.condition_readings(conditions,positions)
        if weights is not None and set(weights) != set(self.typed):
            raise ValueError('one weight per original occurrence required')
        if weights is not None:
            weights = dict(zip(weights, _represented_values(weights.values())))
            result['masses'] = tuple(sum(weights[x] for x in xs) for _, xs in groups)
        if supplied is not None or compatibility is not None:
            exact = set(self.matching({} if supplied is None else supplied))
            within, without, undefined = [], [], []
            for source, values in self:
                status = (False if source not in exact else True if compatibility is None
                          else compatibility(source, values))
                if status is True:
                    within.append((source, values))
                elif status is False:
                    without.append(source)
                elif status is None:
                    undefined.append(source)
                else:
                    raise ValueError('compatibility must be True, False or None')
            result['selection'] = dict(within=tuple(within), without=tuple(without),
                undefined=tuple(undefined), unique_occurrence=len(within) == 1 and not undefined,
                scope='joint supplied query; undefined is not disagreement')
        if targets is not None:
            targets = tuple(targets)
            if len({name for name, _ in targets}) != len(targets):
                raise ValueError('target names must be distinct')
            selected = result.get('selection', {}).get('within', self)
            undefined = result.get('selection', {}).get('undefined', ())
            joint_values = {x: tuple(operation(v) for _, operation in targets)
                            for x, v in (self if target_classes else selected)}
            joint_rows = PreparedReadings((x, joint_values[x]) for x, _ in selected)
            joint_groups = joint_rows.groups()
            joint = dict(names=tuple(name for name, _ in targets),
                within=tuple(joint_rows), undefined=undefined,
                possible=tuple(v for v, _ in joint_groups),
                occurrences=tuple(xs for _, xs in joint_groups),
                multiplicities=tuple(len(xs) for _, xs in joint_groups),
                determined=bool(selected) and len(joint_groups) == 1 and not undefined,
                by_occurrence=joint_values)
            result['joint_targets'] = joint
            records = {}
            for j, (name, _) in enumerate(targets):
                values = {x: v[j] for x, v in joint_values.items()}
                possible = tuple({reading_key(v[j]): v[j] for v in joint['possible']}.values())
                records[name] = dict(possible=possible,
                    determined=bool(selected) and len(possible) == 1 and not undefined,
                    by_occurrence=values)
                if target_classes:
                    by_state = tuple(tuple({reading_key(values[x]): values[x] for x in xs}.values())
                                     for _, xs in groups)
                    records[name].update(values_by_state=by_state,
                        determined_by_state=tuple(len(v) == 1 for v in by_state),
                        ambiguous_occurrences=tuple(xs for (_, xs), v in zip(groups, by_state) if len(v) > 1))
            result['targets'] = records
        if tests is not None:
            tests = tuple(tests)
            if len({name for name, _ in tests}) != len(tests):
                raise ValueError('test names must be distinct')
            matrix = tuple(_represented_values(test(v) for v, _ in groups)
                           for _, test in tests)
            target_values = None if target is None else _represented_values(target(v) for v, _ in groups)
            key = (matrix, len(groups), target_values)
            if key not in self._evaluations:
                self._evaluations[key] = exact_evaluation(matrix, len(groups), target_values)
            evaluation = dict(self._evaluations[key])
            observed = None
            if weights is not None:
                masses = result['masses']
                observed = tuple(sum(a*b for a, b in zip(row, masses)) for row in matrix)
            if aggregate_supplied is not None:
                names = tuple(name for name, _ in tests)
                if not set(aggregate_supplied) <= set(names):
                    raise ValueError('aggregate query must use supplied test names')
                indexed = {names.index(name): value for name, value in aggregate_supplied.items()}
                if observed is None:
                    completion = exact_evaluation(matrix, len(groups),
                        target=target_values, response_supplied=indexed)['response_completion']
                else:
                    indexed = {j: Fraction(value) for j, value in sorted(indexed.items())}
                    residual = tuple(observed[j]-value for j, value in indexed.items())
                    compatible = not any(residual)
                    completion = dict(supplied=indexed,
                        unknown=tuple(j for j in range(len(tests)) if j not in indexed),
                        compatible=compatible, particular=observed if compatible else None,
                        directions=(),
                        determined_positions=tuple(range(len(tests))) if compatible else (),
                        compatibility_residual=residual,
                        residual_tests=tuple(names[j] for j in indexed),
                        scope='joint supplied occurrence weights and aggregate values')
                    if target_values is not None:
                        completion.update(target_particular=sum(a*b for a,b in
                            zip(target_values,masses)) if compatible else None,
                            target_directions=(), target_determined=compatible)
                evaluation['response_completion'] = dict(completion, tests=names)
            evaluation.update(states=result['states'], occurrences=result['occurrences'],
                              tests=tuple(name for name, _ in tests), matrix=matrix,
                              full_mass_determined=evaluation['rank'] == len(groups),
                              unique_occurrence_by_state=result['unique_occurrence_by_state'])
            if weights is not None:
                compatible = evaluation.get('response_completion', {}).get('compatible', True)
                evaluation.update(masses=masses,
                    readings=observed,
                    compatibility_residual=tuple(sum(a*b for a,b in zip(row,observed))
                                                 for row in evaluation['annihilator']),
                    compatible_mass_family=dict(compatible=compatible,
                        particular=masses if compatible else None, directions=(),
                        scope='joint supplied occurrence weights and aggregate values'))
            result['evaluation'] = evaluation
        elif target is not None or aggregate_supplied is not None:
            raise ValueError('an aggregate target requires its supplied test family (possibly empty)')
        if anchors is not None:
            anchors = tuple(anchors)
            labels, color_groups = self.patterns(anchors, positions)
            color_weights = {x: 1 for x in self.typed} if weights is None else weights
            masses = {s: sum(color_weights[x] for x in xs) for s, xs in color_groups}
            order = tuple(sorted(masses, key=lambda s: -len(s)))
            mixed = {s: sum(value for t, value in masses.items() if s <= t) for s in order}
            recovered = {}
            for s in order:
                recovered[s] = mixed[s]-sum(value for t, value in recovered.items() if s < t)
            marginals = {}
            for anchor in anchors:
                marginal = {}
                for support, mass in masses.items():
                    s = frozenset(j for a, j in support if a == anchor)
                    marginal[s] = marginal.get(s, 0)+mass
                marginals[anchor] = marginal
            result['mixed'] = dict(labels=labels, occurrences=color_groups, masses=masses,
                mixed=mixed, inverse=recovered, total=sum(color_weights.values()),
                basis=order, rank=len(order), full_mass_determined=True,
                unique_occurrence_by_color=tuple(len(xs) == 1 for _, xs in color_groups),
                marginals=marginals)
        return result


def named_law_readings(layout, rows):
    """One canonical record, with explicitly named quantities and local views.

    A string names one whole quantity, including a vector/operator/status.
    A tuple describes a declared grouping, not a new reading. The layout can
    have any arity. Distinct occurrences are never merged by this re-expression.
    The inverse law_output_rows preserves every grouped value exactly.
    """
    def names_in(node):
        if isinstance(node, str):
            return (node,)
        if not isinstance(node, tuple) or not node:
            raise ValueError('a layout is a quantity name or nonempty grouping')
        return tuple(name for child in node for name in names_in(child))

    names = names_in(layout)
    if len(set(names)) != len(names):
        raise ValueError('native quantity names must be distinct')

    def read(node, value):
        if isinstance(node, str):
            return (value,)
        if not isinstance(value, tuple) or len(value) != len(node):
            raise ValueError('local quantity grouping does not match the law')
        return tuple(v for child, part in zip(node, value) for v in read(child, part))

    prepared = PreparedReadings((row[0], read(layout, tuple(row[1:]))) for row in rows)
    prepared.names = names
    prepared.output_layout = layout
    # An empty attained domain still has a declared family of partial readings.
    if not prepared:
        prepared.positions = tuple(range(len(names)))
        prepared.partitions = [{} for _ in names]
    return prepared


def law_output_rows(rows):
    """Explicit local grouped view of a native law; no independent comparison.

    Flat rows without a declared layout are accepted for independent mutation
    checks of those local questions. This is not the default law schema.
    """
    if not isinstance(rows, PreparedReadings):
        return tuple(rows)
    if not hasattr(rows, 'output_layout'):
        raise ValueError('no local grouped view was declared for this relation')
    names = rows.names
    if len(names) != len(rows.positions) or len(set(names)) != len(names):
        raise ValueError('invalid native quantity names')
    def group(node, values):
        return values[node] if isinstance(node, str) else tuple(group(child, values) for child in node)
    return tuple((source,)+group(rows.output_layout, dict(zip(names, values)))
                 for source, values in rows)


def shared_labels(records):
    """A shortest fixed-width label with either field available at decoding.

    Each item is a joint record of two hashable values. Repeated items here
    are distinct occurrences. Supply distinct records instead when no extra
    evidence distinguishes occurrences. Labels follow the supplied order,
    which has no bearing on the minimum. See the proof in SCENE_DOSSIER.
    """
    from collections import Counter, defaultdict
    records = tuple(records)
    if not records:
        raise ValueError('a nonempty family is required')
    edges = [((0, a), (1, b)) for a, b in records]
    degrees = Counter(v for edge in edges for v in edge)
    count = max(degrees.values())
    labels = [None] * len(edges)
    incident = defaultdict(dict)
    for i, (x, y) in enumerate(edges):
        left = next(c for c in range(count) if c not in incident[x])
        right = next(c for c in range(count) if c not in incident[y])
        # Free the same label at x and y. The alternating component from
        # x cannot reach y. Their sides require an odd path, which would
        # end with the very color missing at y.
        v, c, other = x, right, left
        path = []
        while c in incident[v]:
            j = incident[v][c]
            path.append((j, other))
            a, b = edges[j]
            v = b if v == a else a
            c, other = other, c
        for j, _ in path:
            for endpoint in edges[j]:
                del incident[endpoint][labels[j]]
        for j, label in path + [(i, right)]:
            labels[j] = label
            for endpoint in edges[j]:
                incident[endpoint][label] = j
    return tuple(labels)


def exact_evaluation(matrix, columns=None, target=None, *, reading=None,
                     response_supplied=None, operators=None):
    """One exact linear law: response image, source ambiguity and targets.

    Rows are actual supplied tests on attained states, not independent axes.
    The target is determined for arbitrary rational masses iff its remainder
    in this row space vanishes. No positivity or probability law is inferred.
    For the supplied matrix B, the retained dependent-row recipes form C:
    C*B=0 and ker(C)=im(B). With reading=y, compatibility is exactly C*y=0;
    all compatible inputs are particular+ker(B). No desired output, tolerance
    or fitted mask determines C. A restricted or nonlinear law retains its
    additional equations; this calculation does not replace them by a span.
    response_supplied leaves any collection of response values unspecified,
    not their equations. C_U*y_U=-C_J*y_J describes their simultaneous
    completions. Its lifted directions stay in ker(C)=im(B), with zero change
    at supplied positions. A particular completion is not a preferred state.
    With a target, the same completion includes its value and changes under
    the SAME direction parameters. Its target_determined flag concerns that
    query; the top-level flag concerns availability of every matrix reading.
    """
    matrix = tuple(tuple(Fraction(x) for x in row) for row in matrix)
    columns = len(matrix[0]) if columns is None and matrix else (columns or 0)
    if any(len(row) != columns for row in matrix):
        raise ValueError('tests must have the same attained states')
    if target is not None:
        target = tuple(map(Fraction, target))
        if len(target) != columns:
            raise ValueError('target must have the same attained states')
    basis, independent, annihilator = {}, [], []
    for index, original in enumerate(matrix):
        row = list(original)
        combination = [Fraction(i == index) for i in range(len(matrix))]
        for pivot, (known, recipe) in sorted(basis.items()):
            coefficient = row[pivot]
            if coefficient:
                row = [a-coefficient*b for a, b in zip(row, known)]
                combination = [a-coefficient*b for a, b in zip(combination, recipe)]
        pivot = next((j for j, v in enumerate(row) if v), None)
        if pivot is not None:
            scale = row[pivot]
            basis[pivot] = (tuple(v/scale for v in row),
                            tuple(v/scale for v in combination))
            independent.append(index)
        else:
            annihilator.append(tuple(combination))
    nullspace = []
    for free in range(columns):
        if free in basis:
            continue
        vector = [Fraction(j == free) for j in range(columns)]
        for pivot, (row, _) in sorted(basis.items(), reverse=True):
            vector[pivot] = -sum(a*b for j, (a,b) in enumerate(zip(row,vector)) if j != pivot)
        nullspace.append(tuple(vector))
    result = dict(rank=len(basis), independent_rows=tuple(independent),
                  nullspace=tuple(nullspace), columns=columns,
                  annihilator=tuple(annihilator))
    if response_supplied is not None:
        if reading is not None:
            raise ValueError('use reading or response_supplied, not both')
        supplied = dict(response_supplied)
        if any(type(j) is not int or not 0 <= j < len(matrix) for j in supplied):
            raise ValueError('response position is not in the supplied law')
        supplied = {j: Fraction(supplied[j]) for j in sorted(supplied)}
        # The target is another consequence of the SAME masses, not a value
        # inferred separately from whichever tests happen to be displayed.
        response_size = len(matrix)+(target is not None)
        constraints = (annihilator if target is None else
            exact_evaluation(matrix+(target,), columns)['annihilator'])
        unknown = tuple(j for j in range(response_size) if j not in supplied)
        constraint = tuple(tuple(row[j] for j in unknown) for row in constraints)
        residual = tuple(-sum(row[j]*value for j, value in supplied.items())
                         for row in constraints)
        simultaneous = exact_evaluation(constraint, len(unknown), reading=residual)

        def lift(values, fixed):
            complete = [Fraction(0)]*response_size
            for j, value in fixed.items():
                complete[j] = value
            for j, value in zip(unknown, values):
                complete[j] = value
            return tuple(complete)

        joint_directions = tuple(lift(v, {}) for v in simultaneous['nullspace'])
        directions = tuple(v[:len(matrix)] for v in joint_directions)
        compatible = simultaneous['compatible']
        particular = lift(simultaneous['particular'], supplied) if compatible else None
        result['response_completion'] = dict(supplied=supplied,
            unknown=tuple(j for j in unknown if j < len(matrix)),
            compatible=compatible,
            particular=particular[:len(matrix)] if compatible else None,
            directions=directions,
            determined_positions=tuple(j for j in range(len(matrix))
                if compatible and all(v[j] == 0 for v in directions)),
            compatibility_residual=simultaneous['compatibility_residual'],
            scope='complete rational response law; any domain restrictions remain additional joint equations')
        if target is not None:
            result['response_completion'].update(
                target_particular=particular[-1] if compatible else None,
                target_directions=tuple(v[-1] for v in joint_directions),
                target_determined=compatible and all(v[-1] == 0 for v in joint_directions))
    if reading is not None:
        reading=tuple(map(Fraction,reading))
        if len(reading)!=len(matrix):
            raise ValueError('one reading per supplied equation required')
        residual=tuple(sum(a*b for a,b in zip(row,reading)) for row in annihilator)
        particular=None
        if not any(residual):
            particular=[Fraction(0)]*columns
            for pivot,(row,recipe) in sorted(basis.items(),reverse=True):
                particular[pivot]=(sum(a*b for a,b in zip(recipe,reading))-
                    sum(a*b for j,(a,b) in enumerate(zip(row,particular)) if j!=pivot))
            particular=tuple(particular)
        result.update(compatibility_residual=residual,compatible=not any(residual),
                      particular=particular)
    if target is not None:
        remainder = list(target)
        coefficients = [Fraction(0)]*len(matrix)
        for pivot, (row, recipe) in sorted(basis.items()):
            coefficient = remainder[pivot]
            remainder = [a-coefficient*b for a,b in zip(remainder,row)]
            coefficients = [a+coefficient*b for a,b in zip(coefficients,recipe)]
        result.update(target_determined=not any(remainder),
                      target_coefficients=tuple(coefficients),
                      target_remainder=tuple(remainder))
        if not any(remainder):
            # A target's support in this independent row basis is inclusion-
            # minimal, not a claim of globally smallest cardinality or uniqueness.
            selected = tuple(i for i, c in enumerate(coefficients) if c)
            witnesses = []
            for removed in selected:
                remaining = tuple(matrix[i] for i in selected if i != removed)
                null = exact_evaluation(remaining, columns)['nullspace']
                witness = next(v for v in null if sum(a*b for a, b in zip(target, v)))
                witnesses.append((removed, witness))
            result.update(minimal_target_rows=selected, target_deletion_witnesses=tuple(witnesses))
    if operators is not None:
        result['operation_completion']=linear_observation_completion(matrix,operators,columns)
    return result


def stationary_lag_relation(covariance, slope, *, form=None):
    """Complete stationary linear-law alternatives from C and S=R'(0+).

    The joint equations are A*C=S, Q=-(S+S^T), C=C^T>=0 and Q>=0.
    Exact represented rational entries determine compatibility, the complete
    affine drift family, and the entire lag, not only a finite list of times.
    A returned particular drift is a section of that family, not a selected
    physical generator. Every direction D satisfies D*C=0.

    support_basis=M, support_coordinates=U and support_generator=B satisfy
    C=M*U, A*M=M*B for EVERY compatible A. Consequently R(t)=M*exp(t*B)*U.
    Their chosen basis only describes im C; it is not a physical axis or an
    assumption of full-rank covariance. Zero C leaves all ambient drifts and
    zero stationary lag. Empty matrices retain the zero-dimensional case.
    Invalid matrix shapes are input errors; well-shaped incompatible laws
    return their actual failed conditions, not a clipped covariance.
    An optional positive definite form G supplies the same quadratic reading
    as linear_response_law: E[z^T*G*z]=tr(G*C) and
    2*E[z^T*L*z]=-2*tr(G*S)=tr(G*Q). These are fixed throughout the
    compatible drift family, without choosing its particular representative.
    """
    C=tuple(tuple(map(Fraction,row)) for row in covariance)
    S=tuple(tuple(map(Fraction,row)) for row in slope)
    n=len(C)
    if len(S)!=n or any(len(row)!=n for row in C+S):
        raise ValueError('covariance and slope must be square on the same labels')

    Q=tuple(tuple(-S[i][j]-S[j][i] for j in range(n)) for i in range(n))
    symmetric=all(C[i][j]==C[j][i] for i in range(n) for j in range(n))
    covariance_positive=symmetric and positive_semidefinite(C)
    noise_positive=positive_semidefinite(Q)
    CT=tuple(tuple(C[j][i] for j in range(n)) for i in range(n))
    rows=tuple(exact_evaluation(CT,n,reading=row) for row in S)
    drift_compatible=all(row['compatible'] for row in rows)
    violations=tuple(name for name,valid in (
        ('covariance_symmetry',symmetric),
        ('covariance_positive_semidefinite',covariance_positive),
        ('noise_positive_semidefinite',noise_positive),
        ('drift_equations',drift_compatible)) if not valid)
    result=dict(covariance=C,slope=S,noise=Q,compatible=not violations,
        violations=violations,
        compatibility_residual=tuple(row['compatibility_residual'] for row in rows))
    if form is not None:
        G=tuple(tuple(map(Fraction,row)) for row in form)
        if (len(G)!=n or any(len(row)!=n for row in G)
                or not positive_semidefinite(G)
                or exact_evaluation(G,n)['rank']!=n):
            raise ValueError('the declared inner product must be positive definite on the same labels')
        result['form']=G
        result['quadratic_balance']=None
        if not violations:
            def trace_product(B):
                return sum((G[i][j]*B[j][i] for i in range(n) for j in range(n)), Fraction(0))
            dissipated=-2*trace_product(S)
            noise_input=trace_product(Q)
            result['quadratic_balance']=dict(expected_norm_squared=trace_product(C),
                dissipation_rate=dissipated,noise_rate=noise_input,
                norm_rate=noise_input-dissipated)
    if violations:
        return dict(result,particular=None,directions=(),lag_determined=False)
    rank=exact_evaluation(C,n)['rank']
    A0=tuple(row['particular'] for row in rows)
    directions=tuple(tuple(vector if i==j else (Fraction(0),)*n
                           for i in range(n))
                     for j,row in enumerate(rows) for vector in row['nullspace'])
    # For symmetric C, its independent rows also address independent columns.
    columns=exact_evaluation(C,n)['independent_rows']
    M=tuple(tuple(row[j] for j in columns) for row in C)
    def coordinates(vector):
        solution=exact_evaluation(M,rank,reading=vector)
        if not solution['compatible'] or solution['rank']!=rank:
            raise AssertionError('stationary support consequence failed')
        return solution['particular']
    U_columns=tuple(coordinates(tuple(C[i][j] for i in range(n))) for j in range(n))
    B_columns=tuple(coordinates(tuple(S[i][j] for i in range(n))) for j in columns)
    U=tuple(tuple(U_columns[j][i] for j in range(n)) for i in range(rank))
    B=tuple(tuple(B_columns[j][i] for j in range(rank)) for i in range(rank))
    return dict(result,particular=A0,directions=directions,
        drift_determined=not directions,lag_determined=True,support_rank=rank,
        support_columns=columns,support_basis=M,support_coordinates=U,
        support_generator=B,lag_equation='R(t)=M*exp(t*B)*U')


def linear_observation_completion(readings, operators, dimension):
    """Smallest rational observation row space invariant under every action.

    Rows retain their actual original-reading/operator-word addresses. Only
    independent rows need expansion; stability proves all finite words, rather
    than testing to a chosen word length. Induced actions and the full common
    nullspace are readings of this same closure, not independently fitted laws.
    """
    readings=tuple(tuple(map(Fraction,row)) for row in readings)
    if type(dimension) is not int or dimension<0 or any(len(r)!=dimension for r in readings):
        raise ValueError('readings must have the supplied finite dimension')
    actions=[]; names=set()
    for name,matrix in operators:
        matrix=tuple(tuple(map(Fraction,row)) for row in matrix)
        if name in names or len(matrix)!=dimension or any(len(r)!=dimension for r in matrix):
            raise ValueError('distinct actions on the same finite vector space required')
        names.add(name); actions.append((name,matrix))
    rows=[]; addresses=[]
    def add(row,address):
        if exact_evaluation(tuple(rows),dimension,target=row)['target_determined']: return ()
        rows.append(row); addresses.append(address)
    for i,row in enumerate(readings): add(row,(i,()))
    cursor=0
    while cursor<len(rows):
        row=rows[cursor]; origin,word=addresses[cursor]; cursor+=1
        for name,A in actions:
            transformed=tuple(sum(row[i]*A[i][j] for i in range(dimension))
                              for j in range(dimension))
            add(transformed,(origin,word+(name,)))
    induced={}
    for name,A in actions:
        coefficients=[]
        for row in rows:
            transformed=tuple(sum(row[i]*A[i][j] for i in range(dimension))
                              for j in range(dimension))
            evaluated=exact_evaluation(tuple(rows),dimension,target=transformed)
            assert evaluated['target_determined']
            coefficients.append(evaluated['target_coefficients'])
        induced[name]=tuple(coefficients)
    evaluation=exact_evaluation(tuple(rows),dimension)
    return dict(readings=readings,operators=tuple(actions),basis=tuple(rows),
        addresses=tuple(addresses),rank=evaluation['rank'],
        nullspace=evaluation['nullspace'],induced=induced,
        scope='all finite words in the supplied rational linear actions')


def attained_scene_evaluation(rows, tests, positions=None, weights=None, target=None):
    """Actual test functions and occurrence weights on the same joint image."""
    return PreparedReadings(rows).relation(positions, weights=weights, tests=tests,
                                          target=target)['evaluation']


def mixed_scene_readings(rows, anchors, positions=None, weights=None):
    """All attained joint NOT masses and their triangular mixed inverse.

    The number of anchors/readings comes from the query. Supports index tests,
    not a generated binary source. Zero or signed masses retain their attained
    source groups. An empty test has the total mass, even if not itself attained.
    """
    return PreparedReadings(rows).relation(positions, anchors=anchors, weights=weights)['mixed']


def scene_context_cascade(rows):
    """All restrictions of the supplied finite family, from one difference census.

    U(J) counts unordered distinct occurrence pairs indistinguishable at J. A new
    reading's gain is U(J)-U(J union {j}); no chosen sequence of questions.
    Complexity is exponential in the supplied reading count, not in the source
    occurrence count. Call explicitly for a declared finite family.
    """
    rows = PreparedReadings(rows)
    census = {}
    groups = rows.groups()
    typed_groups=tuple(tuple(map(reading_key,a)) for a,_ in groups)
    for i, (a, members) in enumerate(groups):
        census[0] = census.get(0, 0)+len(members)*(len(members)-1)//2
        for k in range(i+1,len(groups)):
            other=groups[k][1]
            difference = sum(1 << j for j in rows.positions
                             if typed_groups[i][j] != typed_groups[k][j])
            census[difference] = census.get(difference, 0)+len(members)*len(other)
    size = 1 << len(rows.positions)
    subset_sum = [census.get(j, 0) for j in range(size)]
    for j in rows.positions:
        for mask in range(size):
            if mask >> j & 1:
                subset_sum[mask] += subset_sum[mask ^ (1 << j)]
    unresolved = tuple(subset_sum[(size-1)^mask] for mask in range(size))
    gains = tuple((mask, j, unresolved[mask]-unresolved[mask | (1 << j)])
                  for mask in range(size) for j in rows.positions if not mask >> j & 1)
    minimal = tuple(mask for mask in range(size) if unresolved[mask] == unresolved[-1]
                    and all(unresolved[mask ^ (1 << j)] > unresolved[-1]
                            for j in rows.positions if mask >> j & 1))
    return dict(difference_census=census, unresolved=unresolved, gains=gains,
                minimal_complete=minimal, irreducible_occurrence_pairs=unresolved[-1])


def minimal_distinguishing_families(obstructions):
    """All inclusion-minimal hitting families of actual disagreement supports."""
    def minimal(families):
        answer = []
        for family in sorted(set(map(frozenset, families)), key=len):
            if not any(old <= family for old in answer):
                answer.append(family)
        return tuple(answer)
    families = (frozenset(),)
    for edge in minimal(obstructions):
        if not edge:
            return ()
        families = minimal(candidate for family in families for candidate in
                           ((family,) if family & edge else tuple(family | {j} for j in edge)))
    return families


def scene_target_readers(rows, source, target, candidates=None):
    """Occurrence determination and deletion witnesses in the same scene.

    target is a supplied function of a complete reading, not necessarily one
    coordinate. Candidate reading positions remain the declared alternatives.
    """
    rows = PreparedReadings(rows)
    if source not in rows.typed:
        raise ValueError('source not in scene')
    candidates = rows.positions if candidates is None else tuple(candidates)
    scene = rows.relation(candidates, targets=(('target', target),), target_classes=False)
    actual = scene['targets']['target']['by_occurrence']
    wanted = reading_key(actual[source])
    competitors = tuple(x for x,_ in rows if reading_key(actual[x]) != wanted)
    differences = {x: frozenset(j for j in candidates
                                if rows.typed[x][j] != rows.typed[source][j])
                   for x in competitors}
    families = minimal_distinguishing_families(differences.values())
    witnesses = tuple((family, tuple((j, next(x for x in competitors
                          if not (family-{j}) & differences[x])) for j in sorted(family)))
                      for family in families)
    return dict(obstructions=tuple(dict.fromkeys(differences.values())),
                families=families, deletion_witnesses=witnesses,
                unresolved=tuple(x for x in competitors if not differences[x]))


def all_reading_positions(rows):
    """All supplied positions, with no preferred count or selected aperture."""
    return PreparedReadings(rows).positions


def multiplex_horizon(rows, source, reading_indices=None):
    """Common fiber of a supplied subset of simultaneous multiplex readings.

    The empty subset retains the complete scene carrier.  Thus changing the
    scene, the addressed source, or the retained reading family changes H
    without installing a fixed registry horizon.
    """
    rows = PreparedReadings(rows)
    available = all_reading_positions(rows)
    positions = available if reading_indices is None else tuple(reading_indices)
    by_source = rows.typed
    if source not in by_source:
        raise ValueError("source not in multiplex scene")
    if (len(set(positions)) != len(positions)
            or any(position < 0 or position >= len(by_source[source])
                   for position in positions)):
        raise ValueError("invalid multiplex reading")
    actual = dict(rows)[source]
    result = rows.relation(positions, supplied={j: actual[j] for j in positions})
    return tuple(x for x, _ in result['selection']['within'])


def multiplex_not_horizon(rows, source, reading_indices):
    rows = PreparedReadings(rows)
    horizon = set(multiplex_horizon(rows, source, reading_indices))
    return tuple(row[0] for row in rows if row[0] not in horizon)


def port_explanations(power, a, b):
    """All (effort, flow, scale) at the recorded power and scaled coordinates.

    The 75 admitted inputs have integral factors of absolute value at most
    two. Keep the supplied power as a consistency check, even at zero.
    """
    if any(type(x) not in (int, Fraction) for x in (power, a, b)):
        raise TypeError("port observations require exact integers or fractions")
    if power != a*b:
        return ()
    answers = []
    for scale in (1, 2, 3):
        e, f = scale*a, Q(b, scale)
        if all(x.denominator == 1 and abs(x) <= 2 for x in (e,f)):
            answers.append((int(e),int(f),scale))
    return tuple(answers)


def scene_completion_balance(rows, source, available_indices, retained_indices):
    """Optional cardinal reading ``M*C=U`` of a supplied relation family.

    ``available_indices`` are all relations supplied by this scene.
    ``retained_indices`` are the relations present in the displayed setting.
    If ``H_full`` is the complete available horizon, then

        U = |H_retained|-|H_full|,
        M = |K|-|H_full|.

    Hence the empty retained family gives ``(U,M)=(M,M)`` and C=1, while
    the complete retained family gives ``(U,M)=(0,M)`` and C=0.  ``M=0``
    records that the supplied scene has no distinction on which to normalize;
    no endpoint value is manufactured there.
    """
    unresolved, excluded, maximum = scene_cardinal_decomposition(
        rows, source, available_indices, retained_indices)
    if unresolved + excluded != maximum:
        raise AssertionError("scene cardinal decomposition did not exhaust its whole")
    return unresolved, maximum


def scene_cardinal_decomposition(rows, source, available_indices, retained_indices):
    """Count unresolved and excluded occurrences after a declared restriction.

    These counts are cardinal projections of the complete relation-signature
    fibers below; their number does not prescribe the scene architecture.
    """
    rows = PreparedReadings(rows)
    available = tuple(available_indices)
    retained = tuple(retained_indices)
    if (len(set(available)) != len(available)
            or len(set(retained)) != len(retained)
            or not set(retained) <= set(available)):
        raise ValueError("invalid available or retained relation family")
    complete = multiplex_horizon(rows, source, available)
    current = multiplex_horizon(rows, source, retained)
    if not set(complete) <= set(current):
        raise AssertionError("complete scene horizon must refine every setting")
    excess_h = len(current) - len(complete)
    not_h = len(rows) - len(current)
    whole = len(rows) - len(complete)
    return excess_h, not_h, whole


def gf2_span(values):
    """All vectors in the F_2-span of the supplied integer bit-vectors."""
    basis = []
    pivots = {}
    for value in values:
        value = int(value)
        reduced = value
        while reduced:
            pivot = reduced.bit_length() - 1
            if pivot in pivots:
                reduced ^= pivots[pivot]
            else:
                pivots[pivot] = reduced
                basis.append(reduced)
                break
    span = (0,)
    for value in basis:
        span += tuple(current ^ value for current in span)
    return tuple(sorted(span))


def scene_prct_relation(rows, source, reading_indices=None, **requests):
    """Attained comparisons of the complete native readings.

    Each signature is the set of supplied reading labels at which the
    candidate disagrees.  It is not a vector space or a parity-check word.
    The record retains the original outputs and every occurrence, including
    distinct occurrences whose displayed comparisons coincide.
    """
    rows = PreparedReadings(rows)
    available = all_reading_positions(rows)
    positions = available if reading_indices is None else tuple(reading_indices)
    by_source = rows.typed
    if source not in by_source:
        raise ValueError("source not in multiplex scene")
    if (len(set(positions)) != len(positions)
            or any(position < 0 or position >= len(by_source[source])
                   for position in positions)):
        raise ValueError("invalid PRCT reading family")
    result = rows.relation(positions, anchors=(source,), **requests)
    groups = result['mixed']['occurrences']
    fibers = {frozenset(j for _,j in support): members for support,members in groups}
    signatures = {candidate: support for support,members in fibers.items() for candidate in members}
    result.update({
        'signatures': tuple((candidate, signatures[candidate]) for candidate, _ in rows),
        'fibers': tuple((signature, tuple(fibers[signature]))
                        for signature in fibers),
        'equipoise': tuple(fibers.get(frozenset(), ())),
    })
    return result


def hamming7_syndrome(word):
    """Standard projective syndrome in the native seven-bit code fixture."""
    if word < 0 or word >= 128:
        raise ValueError("[7,4,3] word must have seven bits")
    syndrome = 0
    for position in range(7):
        if word >> position & 1:
            syndrome ^= position + 1
    return syndrome


def hamming7_return(word):
    """PRCT minimum-section return ``word = codeword XOR leader``."""
    syndrome = hamming7_syndrome(word)
    leader = 0 if syndrome == 0 else 1 << (syndrome - 1)
    codeword = word ^ leader
    if hamming7_syndrome(codeword) != 0:
        raise AssertionError("Hamming section did not return to equipoise kernel")
    return codeword, syndrome, leader


def extend_hamming_at(word, puncture):
    """Adjoin parity at any declared seat; no seat is preferred."""
    if word < 0 or word >= 128 or puncture not in range(8):
        raise ValueError("require a seven-bit word and one of eight seats")
    extended = (_popcount(word) & 1) << puncture
    for address in range(1, 8):
        extended |= ((word >> (address - 1)) & 1) << (puncture ^ address)
    return extended


def puncture_hamming_at(word, puncture):
    """Remove any declared seat using the same address difference."""
    if word < 0 or word >= 256 or puncture not in range(8):
        raise ValueError("require an eight-bit word and one of eight seats")
    return sum(((word >> (puncture ^ address)) & 1) << (address - 1)
               for address in range(1, 8))


def hamming7_kernel_chart(digits):
    """Local four-bit chart on the existing kernel; not integer addition.

    Free seats have the native labels (3,5,6,7); the labels (1,2,4)
    supply the unique parity completion. No character meaning is assigned.
    """
    if type(digits) is not int or not 0 <= digits < 16:
        raise ValueError("require the supplied four-bit digit value")
    word = sum(((digits >> j) & 1) << (seat-1)
               for j,seat in enumerate((3,5,6,7)))
    syndrome = hamming7_syndrome(word)
    for bit,seat in enumerate((1,2,4)):
        word ^= ((syndrome >> bit) & 1) << (seat-1)
    return word


def hamming7_kernel_digits(word):
    """Inverse on this declared kernel chart only."""
    if type(word) is not int or not 0 <= word < 128 or hamming7_syndrome(word):
        raise ValueError("word is not in the supplied kernel")
    return sum(((word >> (seat-1)) & 1) << j
               for j,seat in enumerate((3,5,6,7)))


def hamming8_syndrome(word):
    """Overall parity and projective moment of an eight-relation word."""
    if word < 0 or word >= 256:
        raise ValueError("[8,4,4] word must have eight bits")
    moment = 0
    for seat in range(8):
        if word >> seat & 1:
            moment ^= seat
    return _popcount(word) & 1, moment


def prepared_law_readings(rows):
    """Lossless flat-law-row adapter; prepared native scenes stay unchanged.

    A flat row is (occurrence, *readings), with any number of readings.
    An already prepared scene uses (occurrence, readings). No tuple-valued
    reading is implicitly unpacked, and no source address becomes a reading.
    """
    return (rows if isinstance(rows, PreparedReadings) else
            PreparedReadings((row[0], tuple(row[1:])) for row in rows))


def law_horizon(rows, source, reading_indices=None):
    """Canonical agreement on all actual readings, or an explicit subset."""
    return multiplex_horizon(prepared_law_readings(rows), source, reading_indices)


def law_not_horizon(rows, source, reading_indices=None):
    """Carrier complement of an equation-defined law horizon."""
    return multiplex_not_horizon(prepared_law_readings(rows), source, reading_indices)


def fixed_source_output_carrier(rows, reading_indices=None, *, recombine=False):
    """Actual joint outputs; optionally the explicitly enlarged test domain.

    recombine=True requests the product of separate attained ranges. That
    product may contain globally unattained combinations; it is not a source
    scene. The default retains the common occurrence, including availability.
    The empty reading family has one output on a nonempty scene, none on an
    empty scene; its formal empty product is () only in recombine mode.
    """
    rows = prepared_law_readings(rows)
    record = rows.relation(reading_indices)
    if not recombine:
        return record['states']
    ranges = (tuple({reading_key(v[j]): v[j] for _, v in rows}.values())
              for j in record['positions'])
    return tuple(product(*ranges))


def fixed_source_law_horizon(rows, source, reading_indices=None):
    """Joint output of the supplied readings at the addressed occurrence."""
    rows = prepared_law_readings(rows)
    if source not in rows.typed:
        raise ValueError("source not in equation scene")
    record = rows.relation(reading_indices)
    return tuple(value for value, members in zip(record['states'], record['occurrences'])
                 if source in members)


def fixed_source_law_not_horizon(rows, source, reading_indices=None, *, recombine=False):
    """Disagreement in the actual joint image or explicit product test domain."""
    rows = prepared_law_readings(rows)
    reading_indices = None if reading_indices is None else tuple(reading_indices)
    admitted = {reading_key(v) for v in fixed_source_law_horizon(rows, source, reading_indices)}
    return tuple(output for output in fixed_source_output_carrier(
                     rows, reading_indices, recombine=recombine)
                 if reading_key(output) not in admitted)


def simultaneous_determination(rows, supplied):
    """All solutions of the supplied native equalities, at any query positions.

    The retained complete outputs determine every constant target directly.
    No selected source, basis, code, symmetry, or reconstruction stage occurs.
    An empty solution set is not an attained target.
    """
    rows = PreparedReadings(rows)
    scene = rows.relation(supplied=supplied,
        targets=tuple((j, lambda values, j=j: values[j]) for j in rows.positions),
        target_classes=False)
    return dict(**scene['selection'], joint_targets=scene['joint_targets'],
                possible=tuple(scene['targets'][j]['possible'] for j in rows.positions),
                determined=tuple(scene['targets'][j]['determined'] for j in rows.positions))


def asymmetric_reading_relation(rows, source, left, right):
    """Directional distinctions at the SAME occurrence, with both raw readings.

    The differences need not be equally sized; their common alternatives
    remain pinned to the original equation occurrences. Any number of readers
    can occupy either query. Neither query is the other's output negation.
    """
    rows = PreparedReadings(rows)
    left, right = tuple(left), tuple(right)
    a = set(multiplex_horizon(rows, source, left))
    b = set(multiplex_horizon(rows, source, right))
    select = lambda family: tuple((x, values) for x, values in rows if x in family)
    return dict(common=select(a & b), left_only=select(a-b),
                right_only=select(b-a), neither=select(set(rows.typed)-(a | b)))


def signed_subset_difference(weights, carrier, subset):
    """Weight of subset minus its complement on an explicit carrier."""
    weights, carrier = tuple(weights), tuple(carrier)
    if len(weights) != len(carrier) or len(set(carrier)) != len(carrier):
        raise ValueError("weights and distinct carrier occurrences must align")
    chosen = set(subset)
    if not chosen <= set(carrier):
        raise ValueError("subset contains an unknown carrier occurrence")
    return sum(weight if occurrence in chosen else -weight
               for weight, occurrence in zip(weights, carrier))


def multiplex_signed_character(left, right):
    """Signed characteristic of an intersection from two signed characters."""
    if left not in (-1, 1) or right not in (-1, 1):
        raise ValueError("signed characters must be -1 or 1")
    return (left * right + left + right - 1) // 2


def integer_h_prime_matrix():
    """The existing sixteen-address H/prime reading, including its six residuals.

    Columns are 1,...,15,0. Rows are the four bit totals, valuations at
    2,3,5,7,11,13 (zero has its own retained slot), then weights 9,10,12,14,15,0.
    This integer matrix is unimodular; binary syndrome alone is not this law.
    """
    labels = tuple(range(1, 16))+(0,)
    def valuation(n, p):
        value = 0
        while n and n % p == 0:
            value += 1
            n //= p
        return value
    return tuple(tuple((n >> bit) & 1 for n in labels) for bit in range(4)) + tuple(
        tuple(valuation(n, p) for n in labels) for p in (2,3,5,7,11,13)) + tuple(
        tuple(int(n == address) for n in labels) for address in (9,10,12,14,15,0))


def word_reader_operator(width, word, reader):
    """Exact monomial Hermitian operator i^b X_word Z_reader.

    Return (destination, phase exponent modulo four) for every basis input.
    No amplitude or ordered-product phase is discarded with the binary label.
    """
    if type(width) is not int or width < 0:
        raise ValueError('nonnegative integer width required')
    size = 1 << width
    if any(type(v) is not int or not 0 <= v < size for v in (word, reader)):
        raise ValueError('word and reader must have the declared width')
    b = _popcount(word & reader) % 2
    return tuple((v ^ word, (b+2*_popcount(v & reader)) % 4)
                 for v in range(size))


def boundary_memory_relation(first, coupling, interior, *, readings=False,
                             thermal_energy=None):
    """One positive block law and its complete boundary/conditional description.

    With readings=False the supplied blocks are A,C,D of K=[[A,C],[C^T,D]].
    With readings=True they are E,Beta,Nu, where D*Nu=I, D*Beta=-C^T
    and E=A+C*Beta. E and Nu positive definite, with arbitrary Beta, describe
    exactly the same positive K. Both block sizes, including zero, are supplied
    by the square blocks; no scalar, diagonal or independent-mode assumption.

    The identity-mobility history has memory C exp(-D*t) C^T and initial term
    -C exp(-D*t)y0. Its integral is A-E. The existing observation closure
    determines ALL interior differences invisible to that history, not just
    ker C at the initial instant. No time samples or exponential fitting.
    Conditional covariance is Theta*Nu for supplied thermal energy Theta.
    thermal_energy explicitly selects the identity-mobility thermal law with
    independent noise covariance 2*Theta*I and a conditional Gibbs interior
    initial state. Its eliminated force covariance is Theta*F(|t-s|), where
    F(t)=C exp(-D*t) Nu C^T and -F'(t)=memory(t). No noise is inferred when
    that additional physical law is not supplied.
    Shape errors raise; well-shaped nonpositive forms retain their violations.
    Exact represented rational entries are used before positivity decisions.
    """
    first, coupling, interior = (tuple(tuple(map(Fraction,row)) for row in M)
                                 for M in (first,coupling,interior))
    b,p = len(first),len(interior)
    rows,cols = (p,b) if readings else (b,p)
    if (any(len(row)!=b for row in first) or any(len(row)!=p for row in interior)
            or len(coupling)!=rows or any(len(row)!=cols for row in coupling)):
        raise ValueError('square boundary/interior blocks and their joint rectangular coupling required')

    def inverse_positive(M):
        n=len(M)
        if not positive_semidefinite(M) or exact_evaluation(M,n)['rank']!=n:
            return None
        columns=tuple(exact_evaluation(M,n,reading=tuple(int(i==j) for i in range(n)))
                      ['particular'] for j in range(n))
        return tuple(tuple(columns[j][i] for j in range(n)) for i in range(n))

    result=dict(boundary_dimension=b,interior_dimension=p)
    inverse_interior=inverse_positive(interior)
    if readings:
        E,Beta,Nu=first,coupling,interior
        valid_boundary=inverse_positive(E) is not None
        violations=tuple(name for name,valid in (
            ('positive_effective_form',valid_boundary),
            ('positive_conditional_scale',inverse_interior is not None)) if not valid)
        result.update(effective=E,conditional_mean=Beta,conditional_scale=Nu,
                      admitted=not violations,violations=violations)
        if violations: return result
        D=inverse_interior
        C=tuple(tuple(-sum((Beta[k][i]*D[k][j] for k in range(p)),Fraction(0))
                      for j in range(p)) for i in range(b))
        A=tuple(tuple(E[i][j]-sum((C[i][k]*Beta[k][j] for k in range(p)),Fraction(0))
                      for j in range(b)) for i in range(b))
    else:
        A,C,D=first,coupling,interior
        result.update(boundary_form=A,coupling=C,interior_form=D)
        if inverse_interior is None:
            result.update(admitted=False,violations=('positive_interior_form',))
            return result
        Nu=inverse_interior
        Beta=tuple(tuple(-sum((Nu[i][k]*C[j][k] for k in range(p)),Fraction(0))
                         for j in range(b)) for i in range(p))
        E=tuple(tuple(A[i][j]+sum((C[i][k]*Beta[k][j] for k in range(p)),Fraction(0))
                      for j in range(b)) for i in range(b))
        valid_boundary=inverse_positive(E) is not None
        result.update(effective=E,conditional_mean=Beta,conditional_scale=Nu,
                      admitted=valid_boundary,
                      violations=() if valid_boundary else ('positive_effective_form',))
        if not valid_boundary: return result
    CT=tuple(tuple(C[j][i] for j in range(b)) for i in range(p))
    K=tuple(A[i]+C[i] for i in range(b))+tuple(CT[i]+D[i] for i in range(p))
    generator=tuple(tuple(-v for v in row) for row in D)
    continuation=linear_observation_completion(C,(('interior',generator),),p)
    result.update(boundary_form=A,coupling=C,interior_form=D,form=K,
        memory=dict(left=C,generator=generator,right=CT,
            initial_left=tuple(tuple(-v for v in row) for row in C),
            integral=tuple(tuple(A[i][j]-E[i][j] for j in range(b)) for i in range(b))),
        interior_continuation=continuation,
        full_boundary_observation_rank=b+continuation['rank'])
    NuCT=tuple(tuple(sum((Nu[i][k]*CT[k][j] for k in range(p)),Fraction(0))
                     for j in range(b)) for i in range(p))
    result['friction']=dict(left=C,generator=generator,right=NuCT)
    if thermal_energy is not None:
        theta=Fraction(thermal_energy)
        if theta<0:
            raise ValueError('nonnegative thermal energy required')
        result['thermal']=dict(energy=theta,
            interior_covariance=tuple(tuple(theta*v for v in row) for row in Nu),
            interior_noise=tuple(tuple(2*theta*int(i==j) for j in range(p)) for i in range(p)),
            force_lag=dict(left=C,generator=generator,
                right=tuple(tuple(theta*v for v in row) for row in NuCT)),
            force_covariance=tuple(tuple(theta*v for v in row) for row in result['memory']['integral']))
    return result


def boundary_memory_parameters(a, c, d):
    """Static coefficient, conditional mean coefficient and variance scale.

    For the positive quadratic form, these three readings determine every
    coefficient and the unit-mobility memory c*c*exp(-d*t). Zero c leaves
    the memory blind to the retained interior variance scale.

    Numeric inputs retain their exact represented rational values; in
    particular, float cancellation must not change positive definiteness.
    boundary_memory_form is the inverse on e>0, nu>0, beta arbitrary.
    """
    relation=boundary_memory_relation(((a,),),((c,),),((d,),))
    if not relation['admitted']:
        raise ValueError('positive quadratic form required')
    return tuple(relation[name][0][0] for name in
                 ('effective','conditional_mean','conditional_scale'))


def boundary_memory_form(e, beta, nu):
    """The full positive quadratic form from its joint boundary readings.

    Return (a,c,d), not independently selected static, variance and memory
    values. The equations d*nu=1, c*nu=-beta and a*nu=e*nu+beta**2
    give both directions of the bijection with boundary_memory_parameters.
    Omitting nu leaves this entire positive-parameter family; beta=0 does
    not determine nu. No thermal energy or mobility is inferred here.
    """
    relation=boundary_memory_relation(((e,),),((beta,),),((nu,),),readings=True)
    if not relation['admitted']:
        raise ValueError('positive boundary stiffness and variance scale required')
    return tuple(relation[name][0][0] for name in
                 ('boundary_form','coupling','interior_form'))


# --- Internal 9-Slot Code-Matrix Projection ---
WORKSPACE_MASKS: tuple[int, int, int] = (0x55, 0x66, 0x78)
WORKSPACE_CODEWORDS: tuple[int, ...] = (0, 7, 25, 30, 42, 45, 51, 52, 75, 76, 82, 85, 97, 102, 120, 127)
CYCLIC_MASKS: tuple[int, int, int] = (0x17, 0x2D, 0x4B)
CYCLIC_CODEWORDS: tuple[int, ...] = (0, 14, 23, 25, 35, 45, 52, 58, 69, 75, 82, 92, 102, 104, 113, 127)
SHARED_733_CORE: tuple[int, ...] = (0, 25, 45, 52, 75, 82, 102, 127)

FANO_EVEN_LINES_A: tuple[tuple[int, int, int], ...] = tuple(
    tuple(sorted(((1 + t) % 7, (2 + t) % 7, (4 + t) % 7))) for t in range(7)
)
FANO_ODD_LINES_B: tuple[tuple[int, int, int], ...] = tuple(
    tuple(sorted(((3 + t) % 7, (5 + t) % 7, (6 + t) % 7))) for t in range(7)
)

SYNDROME_TRACK_NAMES: tuple[str, ...] = (
    "CW_KERNEL_EQUILIBRIUM",
    "WHERE_METRIC_NODE",
    "WHAT_PAYLOAD_MESH",
    "WHICH_SYNDROME_SWITCH",
    "WHEN_PERMUTATION_CLOCK",
    "HOW_KINEMATIC_SPLINE",
    "WHY_PARITY_STRESS_FIELD",
    "WHO_G2_ENTITY_VERTEX")

PARITY_TOWER_6: tuple[tuple[int, int, int, int], ...] = (
    (1, 1, 0, 1),
    (2, 3, 1, 3),
    (3, 7, 4, 3),
    (4, 15, 11, 3),
    (5, 31, 26, 3),
    (6, 63, 57, 3))


def parity(v: int) -> int:
    return _popcount(v) & 1


def syndrome7(word7: int, masks: tuple[int, int, int] = WORKSPACE_MASKS) -> int:
    w = word7 & 0x7F
    return parity(w & masks[0]) | (parity(w & masks[1]) << 1) | (parity(w & masks[2]) << 2)


def nearest_codeword(word7: int, codewords: tuple[int, ...] = WORKSPACE_CODEWORDS) -> tuple[int, int]:
    """Return `(center_codeword, displaced_bit_1_to_7_or_0)` in the perfect `[7,4,3]` code."""
    w = word7 & 0x7F
    if w in codewords:
        return w, 0
    for bit in range(7):
        cand = w ^ (1 << bit)
        if cand in codewords:
            return cand, bit + 1
    return 0, 0


def parse_9slot_scene_grammar(
    raw_text_or_key: str,
    *,
    entity_label: str = "mathematical_occurrence",
    stratum_index: int = 0) -> dict[str, Any]:
    """Project any mathematical situation or portion through the `[8,4,4]/[7,4,3]`
    code matrix into the 9 syntactic scene slots:
      `WHO, WHAT, WHEN, WHERE, WHY, HOW, WAY, WHICH, N'T`.
    """
    digest = hashlib.sha256(raw_text_or_key.encode("utf-8")).digest()
    byte8 = 0
    for b in raw_text_or_key.encode("utf-8"):
        byte8 ^= b & 0xFF
    # Puncture [8,4,4] -> [7,4,3] by separating bit 7 (overall parity / SANS bit)
    word7 = byte8 & 0x7F
    bit7_boundary = (byte8 >> 7) & 1 or parity(word7)

    ws_center, ws_disp = nearest_codeword(word7, WORKSPACE_CODEWORDS)
    cyclic_center, cyclic_disp = nearest_codeword(word7, CYCLIC_CODEWORDS)
    ws_syn = syndrome7(word7, WORKSPACE_MASKS)
    cyclic_syn = syndrome7(word7, CYCLIC_MASKS)

    # 4-bit message payload before parity checks (systematic bits d0,d1,d2,d3 at positions 3,5,6,7 -> 0-based 2,4,5,6)
    m0 = (ws_center >> 2) & 1
    m1 = (ws_center >> 4) & 1
    m2 = (ws_center >> 5) & 1
    m3 = (ws_center >> 6) & 1
    payload_4bit = m0 | (m1 << 1) | (m2 << 2) | (m3 << 3)

    # Cyclic automorphism clock x -> x + 1 (mod 7)
    clock_shift = (digest[0] + stratum_index) % 7
    rotated_word7 = (((word7 << clock_shift) | (word7 >> (7 - clock_shift))) & 0x7F) if clock_shift else word7
    active_fano_line = FANO_EVEN_LINES_A[clock_shift]
    dual_fano_line = FANO_ODD_LINES_B[clock_shift]

    # Localized metric space: puncture [8,4,4] boundary and project 7 bits to 3D local xyz coordinates
    x_coord = ((word7 >> 0) & 1) - ((word7 >> 3) & 1)
    y_coord = ((word7 >> 1) & 1) - ((word7 >> 4) & 1)
    z_coord = ((word7 >> 2) & 1) - ((word7 >> 5) & 1)
    apex_bit = (word7 >> 6) & 1

    # Complementary Vacuum Matrix N'T: bitwise inversion (1_7 - c = 0x7F ^ c)
    vacuum_word7 = (~word7) & 0x7F
    vacuum_center = (~ws_center) & 0x7F

    # Parity tower rung k in {1..6} selected by popcount of displaced surface
    pop7 = _popcount(word7)
    rung_idx = min(5, max(0, pop7 - 1))
    rung_k, rung_n, rung_data_k, rung_dist = PARITY_TOWER_6[rung_idx]

    return {
        "byte8_state": f"0x{byte8:02X}",
        "word7_state": f"0x{word7:02X}",
        "WHO": {
            "role": "The Entity Operator (Octonionic Automorphism G2 / GL(3,2) Invariant Vertex)",
            "entity_label": entity_label,
            "invariant_vertex_mod7": apex_bit * 3 + (ws_syn % 4),
            "fano_incidence_pair": {"even_line_A": list(active_fano_line), "odd_line_B": list(dual_fano_line)},
            "automorphism_group_order": 168,
        },
        "WHAT": {
            "role": "The Payload Volumetrics (4-Bit Message Payload Before Parity Checks)",
            "payload_4bit_int": payload_4bit,
            "payload_4bit_bits": f"{payload_4bit:04b}",
            "mesh_density_popcount": pop7,
            "shared_733_core_member": (ws_center in SHARED_733_CORE),
        },
        "WHEN": {
            "role": "The Permutation Clock (Cyclic Automorphism x -> x + 1 mod 7)",
            "phase_step_mod7": clock_shift,
            "cycled_word7": f"0x{rotated_word7:02X}",
            "temporal_orbit_period": 7,
        },
        "WHERE": {
            "role": "The Localized Metric Space (Punctured [8,4,4] -> 7-Bit Local xyz Scene Nodes)",
            "punctured_boundary_bit7": bit7_boundary,
            "local_xyz_node": [x_coord, y_coord, z_coord],
            "apex_bit": apex_bit,
            "arena_inode_slot_hex": f"0x{(byte8 << 4):03X}",
        },
        "WHY": {
            "role": "The Parity Constraint Field (H * c^T = 0 Stress Tensor)",
            "workspace_parity_satisfied": (syndrome7(ws_center, WORKSPACE_MASKS) == 0),
            "cyclic_parity_satisfied": (syndrome7(cyclic_center, CYCLIC_MASKS) == 0),
            "constraint_equation": "H_ws * c^T = 0 mod 2  &&  Ad + Ez + Ed = f",
            "parity_displacement_bit": ws_disp,
        },
        "HOW": {
            "role": "The Kinematic Spline (Generator Matrix G Projection m -> m * G)",
            "workspace_codeword_center": ws_center,
            "workspace_codeword_hex": f"0x{ws_center:02X}",
            "cyclic_codeword_center": cyclic_center,
            "cyclic_codeword_hex": f"0x{cyclic_center:02X}",
        },
        "WAY": {
            "role": "The Horizon Trajectory (Ray-Tracing Vector Toward Unbounded Boundary)",
            "parity_tower_rung": f"Rung_{rung_k}_[{rung_n},{rung_data_k},{rung_dist}]",
            "direction_triad": "forward projection q -> right-inverse section s -> kernel residual ker(q; s)",
            "horizon_vector": [x_coord * rung_k, y_coord * rung_k, z_coord * rung_k],
        },
        "WHICH": {
            "role": "The Syndrome Track Selection (s = H * r Logical Geometry Switch)",
            "workspace_syndrome": ws_syn,
            "cyclic_syndrome": cyclic_syn,
            "displaced_bit_1based": ws_disp,
            "track_name": SYNDROME_TRACK_NAMES[ws_syn],
            "corrective_flip": f"r (0x{word7:02X}) ^ e_{ws_disp} -> c (0x{ws_center:02X})",
        },
        "NT": {
            "role": "The Complementary Vacuum Matrix (Bitwise Inversion 1_7 - c Conserving Total Information Volume)",
            "vacuum_word7": vacuum_word7,
            "vacuum_word7_hex": f"0x{vacuum_word7:02X}",
            "vacuum_codeword_center": vacuum_center,
            "volume_conservation_sum": word7 + vacuum_word7,
            "popcount_conservation_sum": _popcount(word7) + _popcount(vacuum_word7),
            "conserved": (word7 + vacuum_word7 == 127) and (_popcount(word7) + _popcount(vacuum_word7) == 7),
        },
    }


# --- Internal Law-Derived Collective Nulls (CE = 0, ker C = im E) ---
def primitive(values):
    den = lcm(*(v.denominator for v in values))
    out = [int(v*den) for v in values]
    common = reduce(gcd, out, 0)
    out = [v//abs(common) for v in out]
    return out if out[-1] > 0 else [-v for v in out]


def coordinates(row, basis):
    """Exact coefficients in independent rows, or None outside their span."""
    work = list(map(Q, row)); reduced = []
    for i, original in enumerate(basis):
        vector = list(map(Q, original)); coeff = [Q(int(i == j)) for j in range(len(basis))]
        for pivot, v, c in reduced:
            factor = vector[pivot]
            vector = [x-factor*y for x,y in zip(vector,v)]
            coeff = [x-factor*y for x,y in zip(coeff,c)]
        pivot = next(j for j,x in enumerate(vector) if x)
        factor = vector[pivot]
        reduced.append((pivot,[x/factor for x in vector],[x/factor for x in coeff]))
    result = [Q(0)]*len(basis)
    for pivot,v,c in reduced:
        factor = work[pivot]
        work = [x-factor*y for x,y in zip(work,v)]
        result = [x+factor*y for x,y in zip(result,c)]
    return None if any(work) else result


def null_rows(matrix):
    """Full left kernel, with short native supports and exact rank.

    Each dependent row produces a comparison with a new largest address.
    Independent rows supply the complementary anchors. Thus these comparisons
    are independent, number n-rank(B), and have kernel exactly im(B).
    Updating the working basis changes its chart, never its span or its rank.
    """
    matrix = [tuple(map(Q, row)) for row in matrix]
    basis_ids=[]; anchors=[]; contrasts=[]
    for i,row in enumerate(matrix):
        coeff=coordinates(row,[matrix[j] for j in basis_ids])
        if coeff is None:
            basis_ids.append(i); anchors.append(i)
            continue
        values=primitive([-v for v in coeff]+[Q(1)])
        pairs=[(j,v) for j,v in zip(basis_ids+[i],values) if v]
        contrasts.append(pairs)
        # Latest available independent rows: no guessed window or prominence.
        updated=[]
        for j in [i]+basis_ids[::-1]:
            if coordinates(matrix[j],[matrix[k] for k in updated]) is None:
                updated.append(j)
        basis_ids=sorted(updated)
    return anchors,contrasts


def exact_apply(contrast, values):
    return sum((Q(c)*Q(values[i]) for i,c in contrast),Q(0))


def restore(anchors, contrasts, values, responses):
    """The original sample record, not a minimum-norm or zero-band choice."""
    result=dict(zip(anchors,values))
    for contrast,value in zip(contrasts,responses):
        i,c=contrast[-1]
        result[i]=(Q(value)-sum(v*result[j] for j,v in contrast[:-1]))/c
    return [result[i] for i in range(len(result))]


def subsets(labels):
    for n in range(len(labels)+1):
        yield from combinations(range(len(labels)),n)


def routed_family(columns):
    """All input collections, including dependencies, with their exact H.

    No target value enters routing. Identical null spaces are labeled by the
    closure of their input columns, keeping all generating occurrences.
    """
    labels=tuple(columns); n=len(columns[labels[0]]) if labels else 0
    for selected in subsets(labels):
        matrix=[[columns[labels[j]][i] for j in selected] for i in range(n)]
        anchors,contrasts=null_rows(matrix)
        closure=[name for name in labels if all(exact_apply(c,columns[name])==0 for c in contrasts)]
        yield dict(selected=[labels[j] for j in selected],closure=closure,
                   anchors=anchors,contrasts=contrasts,rank=len(anchors))

