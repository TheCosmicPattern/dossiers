"""Public Python API for ``the-cosmic-pattern`` (pure Python 3.9+ standard library).

Use ``cosmic_pattern.__all__`` to list the public names. For a function f,
``help(f)`` gives the contract and ``f.__module__`` locates its demonstration.
The examples below run with the installed package.

Which rises can we trust?
-------------------------
Read the five directed lines in order. With at most one wrong report, two
repairs agree on the heights of sites 1 and 2. Moving the error frees both
heights but keeps their difference. Ground site 0 in both surveys.

>>> from cosmic_pattern import cographic_sparse_fault_decode as survey
>>> edges = [(0, 1), (1, 3), (0, 2), (2, 3), (1, 2)]
>>> survey(4, edges, [3, 7, 7, 8, 4], 1)["fixed_difference_classes"]
[[0, 1, 2], [3]]
>>> moved = survey(4, edges, [8, 7, 7, 3, 4], 1)
>>> moved["fixed_difference_classes"]
[[0], [1, 2, 3]]
>>> {h[2] - h[1] for h in moved["candidate_potentials"]}
{Fraction(4, 1)}

Even a closed loop can mislead. With zero reported on all three sides,
the fewest errors is zero. Allow two and one site can move by *any*
amount if the readings on both incident lines are wrong.

>>> loop = survey(3, [(0, 1), (1, 2), (2, 0)], [0, 0, 0], 2)
>>> loop["minimum_exact_vertices"], loop["certified_exact_vertices"]
([0, 1, 2], [0])

Which readings can we lose?
---------------------------
One bit and the low seven bits distinguish Greek upsilon from Latin E.
Keeping all four fields can even correct a wrong check bit.

>>> from cosmic_pattern import recover_spelling
>>> recover_spelling(low7=69, bit=0), recover_spelling(low7=69, bit=1)
('E', 'υ')
>>> recover_spelling("Υ", "υ", 69, 0, errors=1)
'υ'

When the same column may be faulty throughout, even losing the
normalized spelling in every row can leave exactly one string.

>>> from cosmic_pattern import shared_spellings
>>> P, A = ("Υ", None, 69, 0), ("1", None, 49, 0)
>>> B, C = ("A", None, 97, 1), ("0", None, 69, 0)
>>> shared_spellings([P,A,B])
{'bit': 'υ1a'}

Can the next row still fit? Keep just three bits between rows, one
per possible fault site. The same site must work on each row. That
also suffices because its letters can be concatenated in order.
Here the normalized spelling is always missing.

>>> sites = ("tag", "low7", "bit")
>>> def possible(rows):
...     alive = 0b111
...     for row in rows:
...         choices = shared_spellings([row])
...         alive &= sum(1 << i for i, site in enumerate(sites) if site in choices)
...     return alive
>>> [possible([row]) for row in (P,A,B,C)]
[7, 5, 6, 3]
>>> possible([P,A]) & possible([B]), possible([P,A,B,C])
(4, 0)

Each of A, B and C clears a different single bit. Starting at P,
append any subset to reach all eight states. To distinguish two
states, pick a bit on which they differ and append the two rows
that clear the other bits. Exactly one message still admits a repair.
Even a yes or no check needs all eight states if it must handle every
continuation deterministically. The three bits cannot recover the text.

>>> shared_spellings([P,C,B]), shared_spellings([P,B,C])
({'low7': 'Υ0A'}, {'low7': 'ΥA0'})

The same window can have more information than its integrated
equations. Both endpoints, plus the mass, force a constant here.

>>> from cosmic_pattern import recover_beta_window
>>> from fractions import Fraction as F
>>> data = dict(u=F(1,4), v=F(3,4), w_u=3, w_v=3, Z0=F(3,2))
>>> recover_beta_window(data, max_height=2)["scale"]
Fraction(3, 1)

Four Taylor coefficients can replace five when we know the right total.
Try one more unit of mass. The same locations no longer suffice.

>>> from cosmic_pattern import positive_stieltjes_support
>>> data = {1: (386,-90,22,-6)}
>>> floor = positive_stieltjes_support(data)["minimum_mass"]
>>> floor
Fraction(1686, 1)
>>> positive_stieltjes_support(data, total_mass=floor)["annihilator"] == [2,-4,1]
True
>>> positive_stieltjes_support(data, total_mass=floor+1)["minimum_support_size"]
3

Examples
--------
Exact rational rectangular Marchenko-Pastur / Baik-Ben Arous-Peche (BBP) shrinkage:

>>> from fractions import Fraction
>>> from cosmic_pattern import bbp_forward_y_sq_rational, bbp_frobenius_shrinker_sq_rational
>>> y_sq = bbp_forward_y_sq_rational(Fraction(16), Fraction(1), 16, 9)
>>> y_sq
Fraction(50, 1)
>>> bbp_frobenius_shrinker_sq_rational(y_sq, Fraction(49), Fraction(1))
Fraction(49, 50)

Top-prime peeling reconstruction of a finite prime set from Euler's reciprocal mass
(even when intermediate primes cancel from the reduced numerator):

>>> from cosmic_pattern import euler_reciprocal_mass, peel_prime_set_from_euler_mass
>>> m = euler_reciprocal_mass((3, 7))
>>> m
Fraction(7, 4)
>>> peel_prime_set_from_euler_mass(m)
(3, 7)

Cornacchia torus-lens decomposition ``p = 169 x^2 + 9 y^2`` on the smallest geodesic prime:

>>> from cosmic_pattern import cornacchia_169x2_plus_9y2
>>> cornacchia_169x2_plus_9y2(313)
(1, 4)

Boundary-continuous WAY-folded rotary position indexing across octave walls:

>>> from cosmic_pattern import way_fold_position, way_unfold_position
>>> k_oct, w_way, p_fold, sigma = way_fold_position(2048, l0_window=2048)
>>> (k_oct, w_way, p_fold, sigma)
(1, 1, 2047, -1)
>>> way_unfold_position(k_oct, p_fold, l0_window=2048)
2048

Orthogonal 8-bit parallel bit extract / deposit (0-bit selector overhead):

>>> from cosmic_pattern import pext8, pdep8
>>> u, mask = 0b11010110, 0b01010101
>>> lo = pext8(u, mask)
>>> hi = pext8(u, (~mask) & 0xFF)
>>> (pdep8(lo, mask) | pdep8(hi, (~mask) & 0xFF)) == u
True

Collatz Law-11 zero-winding separation on ``'1100'`` and ``[7,4,3]`` Fano delimiter closure:

>>> from cosmic_pattern import zero_winding_delta_q, hamming7_syn
>>> zero_winding_delta_q((1, 1, 0, 0), 7)
(0, 0, 1)
>>> hamming7_syn(ord('[')) ^ hamming7_syn(ord(',')) ^ hamming7_syn(ord(']'))
0

Carrier-free ``(N, 4)`` inclusion kernel dimension and exact cumulant variance:

>>> from cosmic_pattern import inclusion_kernel_dimension, exact_kstat_and_var2
>>> [inclusion_kernel_dimension(n, 4) for n in (7, 8, 9, 10)]
[0, 14, 42, 90]
>>> exact_kstat_and_var2((-73, -63, -51, -33, 27, 57, 63, 73))[4]
Fraction(0, 1)
"""
from __future__ import annotations

from pathlib import Path
import sys

_REPO_ROOT = Path(__file__).resolve().parent.parent
if (_REPO_ROOT / "demonstrators").is_dir() and str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from demonstrators.coalescing_nodes_divided_differences import (
    division_free_divided_difference,
    invert_beta_exponents_from_censored_windows,
    invert_rational_poles_from_confluent_jet,
    positive_stieltjes_support,
    rational_interpolate_bounded_jets,
    recover_beta_window,
)
from demonstrators.unicode_math_homograph_sanitizer import recover_spelling, shared_spellings, spelling_records
from demonstrators.collatz_seam_carry_and_horizon_bit import (
    law10_column_carry_trace,
    start_and_arrival,
    step_collatz,
    word_invariants,
    zero_winding_delta_q,
)
from demonstrators.lossless_bf16_weight_compression import (
    bf16_to_float,
    bf16_to_fraction,
    float_to_bf16_u16,
    pack_rxp13_matrix,
    pdep8,
    pext8,
    repack_fano_null_aligned_diamorph_headerless,
    unpack_rxp13_row,
)
from demonstrators.multiply_free_quantized_matmul import (
    bitplane_unsigned_dot,
    exact_fraction_dot,
    jewel_winding_dot_exact,
)
from demonstrators.non_von_neumann_epoch_and_untime_control import (
    epoch_inverse_decode_slice,
    epoch_inverse_encode,
    rm13_decode_info4,
    rm13_encode_info4,
)
from demonstrators.nonabelian_gauge_holonomy_and_cographic_faults import (
    cayley_so3_gibbs_inverse,
    cayley_so3_rational,
    cographic_sparse_fault_decode,
    shared_half_turn,
    stoer_wagner_edge_connectivity,
)
from demonstrators.presentation_deck_hamming_instrument import (
    basin as hamming7_basin,
    codewords as hamming7_codewords,
    syn as hamming7_syn,
)
from demonstrators.prime_constants_lenses_and_ideal_splitting import (
    cornacchia_169x2_plus_9y2,
    cyclotomic_prime_valuation,
    dedekind_kummer_split_unobstructed,
    euler_reciprocal_mass,
    peel_prime_set_from_euler_mass,
    prime_delta_row,
    resolve_dedekind_1878_cubic_essential_index_p2,
    unit_order_census,
)
from demonstrators.projective_mobius_tropical_and_cyclic_fixpoint import (
    cyclic_constraint_fixpoint,
    mobius_compensated_cumulant_regimes,
    solve_mobius_3trial_cross_ratio,
    solve_tropical_min_plus_roots,
)
from demonstrators.relational_schema_repair_and_polarized_horn import (
    complement_polarized_horn_closure,
    repair_lossy_schema_views,
)
from demonstrators.rope_way_extrapolation_and_barycentric_kv import (
    chirality_cocycle,
    cross_octave_signed_displacement,
    way_translation,
    rope_rotate_way,
    way_fold_position,
    way_unfold_position,
)
from demonstrators.sensor_calibration_permutation_tomography import (
    exact_kstat_and_var2,
    inclusion_kernel_dimension,
    steiner_s348_signed_flag_tomography,
)
from demonstrators.spiked_casorati_svd_and_fd_epoch_sieve import (
    bbp_discriminant_rational,
    bbp_forward_y_sq_rational,
    bbp_frobenius_shrinker_sq_rational,
    bbp_inverse_spike_float,
    compute_power_fd_mm,
    dual_plane_fd_epoch_segment,
    encode_fd_endian_independent_byte,
    svd_tall_jacobi_stdlib,
)

__version__ = "1.4.0"

__all__ = [
    "__version__",
    "bbp_discriminant_rational",
    "bbp_forward_y_sq_rational",
    "bbp_frobenius_shrinker_sq_rational",
    "bbp_inverse_spike_float",
    "bf16_to_float",
    "bf16_to_fraction",
    "bitplane_unsigned_dot",
    "cayley_so3_gibbs_inverse",
    "cayley_so3_rational",
    "chirality_cocycle",
    "cographic_sparse_fault_decode",
    "complement_polarized_horn_closure",
    "compute_power_fd_mm",
    "cornacchia_169x2_plus_9y2",
    "cyclic_constraint_fixpoint",
    "cyclotomic_prime_valuation",
    "dedekind_kummer_split_unobstructed",
    "division_free_divided_difference",
    "dual_plane_fd_epoch_segment",
    "encode_fd_endian_independent_byte",
    "epoch_inverse_decode_slice",
    "epoch_inverse_encode",
    "euler_reciprocal_mass",
    "exact_fraction_dot",
    "exact_kstat_and_var2",
    "float_to_bf16_u16",
    "hamming7_basin",
    "hamming7_codewords",
    "hamming7_syn",
    "inclusion_kernel_dimension",
    "invert_beta_exponents_from_censored_windows",
    "invert_rational_poles_from_confluent_jet",
    "jewel_winding_dot_exact",
    "law10_column_carry_trace",
    "mobius_compensated_cumulant_regimes",
    "pack_rxp13_matrix",
    "pdep8",
    "peel_prime_set_from_euler_mass",
    "pext8",
    "positive_stieltjes_support",
    "prime_delta_row",
    "rational_interpolate_bounded_jets",
    "recover_beta_window",
    "recover_spelling",
    "repack_fano_null_aligned_diamorph_headerless",
    "repair_lossy_schema_views",
    "resolve_dedekind_1878_cubic_essential_index_p2",
    "rm13_decode_info4",
    "rm13_encode_info4",
    "rope_rotate_way",
    "shared_half_turn",
    "shared_spellings",
    "solve_mobius_3trial_cross_ratio",
    "solve_tropical_min_plus_roots",
    "spelling_records",
    "start_and_arrival",
    "steiner_s348_signed_flag_tomography",
    "step_collatz",
    "stoer_wagner_edge_connectivity",
    "svd_tall_jacobi_stdlib",
    "unit_order_census",
    "unpack_rxp13_row",
    "way_fold_position",
    "way_translation",
    "cross_octave_signed_displacement",
    "way_unfold_position",
    "word_invariants",
    "zero_winding_delta_q",
]
