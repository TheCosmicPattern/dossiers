"""Public Python API for ``the-cosmic-pattern`` (pure Python 3.9+ standard library).

Provides direct, typed imports for the primary algorithms and exact mathematical
decompositions implemented across ``demonstrators/``:

1. **Random-Matrix SVD Shrinkage & Framewise-Displacement Motion QC (NORDIC / FIRMM)**:
   - :func:`bbp_forward_y_sq_rational`, :func:`bbp_discriminant_rational`,
     :func:`bbp_frobenius_shrinker_sq_rational`, :func:`bbp_inverse_spike_float`
   - :func:`svd_tall_jacobi_stdlib`, :func:`compute_power_fd_mm`,
     :func:`encode_fd_endian_independent_byte`, :func:`dual_plane_fd_epoch_segment`

2. **Lossless Neural Weight Compression & Associative Bitplane Contraction**:
   - :func:`pack_rxp13_matrix`, :func:`unpack_rxp13_row`,
     :func:`repack_fano_null_aligned_diamorph_headerless`, :func:`pext8`, :func:`pdep8`
   - :func:`bitplane_unsigned_dot`, :func:`jewel_winding_dot_exact`, :func:`exact_fraction_dot`

3. **Long-Context Rotary Position Extrapolation (RoPE)**:
   - :func:`way_fold_position`, :func:`way_unfold_position`,
     :func:`chirality_cocycle`, :func:`rope_rotate_way`,
     :func:`way_translation`, :func:`cross_octave_signed_displacement`

4. **Graph Fault Localization, Gauge Holonomy & Relational Closure**:
   - :func:`stoer_wagner_edge_connectivity`, :func:`cographic_sparse_fault_decode`,
     :func:`cayley_so3_rational`, :func:`complement_polarized_horn_closure`,
     :func:`repair_lossy_schema_views`

5. **Stateless [8,4,4] Stream Journaling & Projective / Tropical Solvers**:
   - :func:`epoch_inverse_encode`, :func:`epoch_inverse_decode_slice`,
     :func:`solve_mobius_3trial_cross_ratio`, :func:`solve_tropical_min_plus_roots`,
     :func:`cyclic_constraint_fixpoint`, :func:`division_free_divided_difference`,
     :func:`mobius_compensated_cumulant_regimes`

6. **Prime Constants, Dedekind-Kummer Ideal Splitting, Valuations & Torus Lenses**:
   - :func:`dedekind_kummer_split_unobstructed`, :func:`resolve_dedekind_1878_cubic_essential_index_p2`,
     :func:`cyclotomic_prime_valuation`, :func:`euler_reciprocal_mass`,
     :func:`peel_prime_set_from_euler_mass`, :func:`unit_order_census`,
     :func:`prime_delta_row`, :func:`cornacchia_169x2_plus_9y2`

7. **Collatz Structural Determination, Zero-Winding Laws & `[7,4,3]` Presentation Instrument**:
   - :func:`step_collatz`, :func:`word_invariants`, :func:`start_and_arrival`,
     :func:`zero_winding_delta_q`, :func:`law10_column_carry_trace`
   - :func:`hamming7_syn`, :func:`hamming7_basin`, :func:`hamming7_codewords`

8. **Higher-Order Inclusion Kernels & Signed Cumulant Flag Tomography**:
   - :func:`inclusion_kernel_dimension`, :func:`exact_kstat_and_var2`,
     :func:`steiner_s348_signed_flag_tomography`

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
    invert_rational_poles_from_confluent_jet,
)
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
    "invert_rational_poles_from_confluent_jet",
    "jewel_winding_dot_exact",
    "law10_column_carry_trace",
    "mobius_compensated_cumulant_regimes",
    "pack_rxp13_matrix",
    "pdep8",
    "peel_prime_set_from_euler_mass",
    "pext8",
    "prime_delta_row",
    "repack_fano_null_aligned_diamorph_headerless",
    "repair_lossy_schema_views",
    "resolve_dedekind_1878_cubic_essential_index_p2",
    "rm13_decode_info4",
    "rm13_encode_info4",
    "rope_rotate_way",
    "solve_mobius_3trial_cross_ratio",
    "solve_tropical_min_plus_roots",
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
