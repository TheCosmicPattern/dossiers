# Python Library API (`cosmic_pattern`)

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Bit-by-Bit Guide](../BIT_BY_BIT_GUIDE.md)** · **[Methods](../METHODS.md)**
<!-- COSMIC-NAV-TOP -->

Typed, zero-dependency Python `3.9+` library facade re-exporting the core mathematical and algorithmic primitives from [`../demonstrators/README.md`](../demonstrators/README.md) under **[Apache-2.0](../LICENSE)**.

## Installation & Doctest Verification

```bash
# Install (zero external dependencies):
python3 -m pip install .
# Editable install (pip >= 21.3):
# python3 -m pip install -e .

# Run inline doctests:
python3 -B -W error -m doctest cosmic_pattern/__init__.py
```

## Public API Groups

| Domain | Exported Functions | Primary Source Module |
| :--- | :--- | :--- |
| **Singular-value shrinkage and synthetic motion traces** | `bbp_forward_y_sq_rational`, `bbp_discriminant_rational`, `bbp_frobenius_shrinker_sq_rational`, `bbp_inverse_spike_float`, `svd_tall_jacobi_stdlib`, `compute_power_fd_mm`, `encode_fd_endian_independent_byte`, `dual_plane_fd_epoch_segment` | [`../demonstrators/spiked_casorati_svd_and_fd_epoch_sieve.py`](../demonstrators/spiked_casorati_svd_and_fd_epoch_sieve.py). Pass displacements in millimeters as floats or encoded bytes as integers. The epoch boundaries use seven bits. The calm-frame count in the example uses the original displacements. |
| **Lossless BF16 Codecs & Bitplane `GEMV`** | `pack_rxp13_matrix`, `unpack_rxp13_row`, `repack_fano_null_aligned_diamorph_headerless`, `pext8`, `pdep8`, `bitplane_unsigned_dot`, `jewel_winding_dot_exact`, `exact_fraction_dot` | [`../demonstrators/lossless_bf16_weight_compression.py`](../demonstrators/lossless_bf16_weight_compression.py), [`../demonstrators/multiply_free_quantized_matmul.py`](../demonstrators/multiply_free_quantized_matmul.py) |
| **Window orientation and signed displacement** | `way_fold_position`, `way_unfold_position`, `chirality_cocycle`, `way_translation`, `cross_octave_signed_displacement`, `rope_rotate_way` | [`../demonstrators/rope_way_extrapolation_and_barycentric_kv.py`](../demonstrators/rope_way_extrapolation_and_barycentric_kv.py) |
| **Graph Faults, Gauge Holonomy & Polarized Horn** | `stoer_wagner_edge_connectivity`, `cographic_sparse_fault_decode`, `cayley_so3_rational`, `cayley_so3_gibbs_inverse`, `complement_polarized_horn_closure`, `repair_lossy_schema_views` | [`../demonstrators/nonabelian_gauge_holonomy_and_cographic_faults.py`](../demonstrators/nonabelian_gauge_holonomy_and_cographic_faults.py), [`../demonstrators/relational_schema_repair_and_polarized_horn.py`](../demonstrators/relational_schema_repair_and_polarized_horn.py) |
| **`[8,4,4]` Stream Codec & Projective / Tropical Solvers** | `epoch_inverse_encode`, `epoch_inverse_decode_slice`, `rm13_encode_info4`, `rm13_decode_info4`, `solve_mobius_3trial_cross_ratio`, `solve_tropical_min_plus_roots`, `cyclic_constraint_fixpoint`, `division_free_divided_difference`, `mobius_compensated_cumulant_regimes` | [`../demonstrators/non_von_neumann_epoch_and_untime_control.py`](../demonstrators/non_von_neumann_epoch_and_untime_control.py), [`../demonstrators/projective_mobius_tropical_and_cyclic_fixpoint.py`](../demonstrators/projective_mobius_tropical_and_cyclic_fixpoint.py) |
| **Higher-Order Inclusion & Signed Cumulant Tomography** | `inclusion_kernel_dimension`, `exact_kstat_and_var2`, `steiner_s348_signed_flag_tomography` | [`../demonstrators/sensor_calibration_permutation_tomography.py`](../demonstrators/sensor_calibration_permutation_tomography.py) |
| **Prime Constants, Dedekind–Kummer Ideal Splitting & Torus Lenses** | `dedekind_kummer_split_unobstructed`, `resolve_dedekind_1878_cubic_essential_index_p2`, `cyclotomic_prime_valuation`, `euler_reciprocal_mass`, `peel_prime_set_from_euler_mass`, `unit_order_census`, `prime_delta_row`, `cornacchia_169x2_plus_9y2` | [`../demonstrators/prime_constants_lenses_and_ideal_splitting.py`](../demonstrators/prime_constants_lenses_and_ideal_splitting.py) |
| **Collatz Structural Determination & `[7,4,3]` Presentation Instrument** | `step_collatz`, `word_invariants`, `start_and_arrival`, `zero_winding_delta_q`, `law10_column_carry_trace`, `hamming7_syn`, `hamming7_basin`, `hamming7_codewords` | [`../demonstrators/collatz_seam_carry_and_horizon_bit.py`](../demonstrators/collatz_seam_carry_and_horizon_bit.py), [`../demonstrators/presentation_deck_hamming_instrument.py`](../demonstrators/presentation_deck_hamming_instrument.py) |

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Bit-by-Bit Guide](../BIT_BY_BIT_GUIDE.md)** · **[Continuum Pillars](../CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md)**
<!-- COSMIC-NAV-BOTTOM -->
