# Python Library API (`cosmic_pattern`)

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Bit-by-Bit Guide](../BIT_BY_BIT_GUIDE.md)** · **[Methods](../METHODS.md)**
<!-- COSMIC-NAV-TOP -->

Suppose a surveyor reports a rise of four metres between two sites.
Neither height is certain. **Can the rise still be certain?**
[Try the two surveys](__init__.py) or run `help(cosmic_pattern)` after import.

## Installation & Doctest Verification

From the repository root, in a virtual environment with Python 3.9 or later, run

```bash
python3 -m pip install .
python3 -B -W error -m doctest cosmic_pattern/__init__.py
```

For an editable installation use `python3 -m pip install -e .` with pip 21.3 or newer. The [typed library](py.typed) uses only the standard library at runtime and carries the [Apache 2.0 license](../LICENSE).

## What can a rise tell us?

For the [five directed lines](../assets/README.md#which-line-would-you-remeasure), allow at most one bad report. The possible heights in the second survey are (0, 3, 7, 10) and (0, 8, 12, 15). Site 1 rises by five between explanations. So do 2 and 3. From **any** of these three sites the other two are at known relative heights. A return to site 0 would tell the explanations apart.

`cographic_sparse_fault_decode` groups sites that move together in `fixed_difference_classes`. Subtract their heights in any one returned `potential`. The difference holds throughout the allowed repairs. To see why, compare the starting height of each site across the families in `budget_families` and its change along every free shift. The difference is fixed exactly when both sites undergo the same changes throughout. Relative to site 0 this gives `certified_exact_vertices`.

In an all-zero triangle the only repair in `candidate_potentials` leaves every site level. That costs zero errors. Allow two errors and any one edge can be the only reliable edge. Its endpoints must be level. The third height is free relative to them. Raise site 1 by $10^{-120}$ and leave 0 and 2 level. Which two reports does that contradict?

## Can a rational cost require irrational rotations?

Keep the diamond. Replace the rises by rotations. Link 12 reads a half-turn about the third axis. Both paths around it read identity on each edge. Can one correction fit both loops at their shared lower bound of 4? [The proof in E3](../shipping_pack/E3_Cographic_Holonomy_SLAM_Letter.tex) gives the exact answer.

```python
from fractions import Fraction
from cosmic_pattern import shared_half_turn
for weight in (1, Fraction(5, 3), 2):
    cost, steps = shared_half_turn(paths=2, weight=weight)
    print(weight, cost, len(steps))
```

At unit weight the cost is **8**. Correct only the shared edge. At weight 5/3 two opposite turns attain 56/5. Use either one twice along **both** paths. Its square supplies the common correction to 12. Counting that report twice makes the weight 2. Rational rotations can get arbitrarily close to cost 12. The empty tuple says **none attains it**.

## Public API Groups

Find the names **and their sources** for the edition you have, even offline.

```python
import cosmic_pattern as cp
for name in cp.__all__:
    f = getattr(cp, name)
    if callable(f):
        print(f.__module__, name)
```

| What changes the answer? | Explore the source |
| --- | --- |
| Synthetic motion and singular values | [Shrinkage and framewise displacement](../demonstrators/spiked_casorati_svd_and_fd_epoch_sieve.py). Pass millimetres as floats or encoded bytes as integers. Epoch boundaries use seven bits. The calm-frame count uses the original displacements. |
| A choice of representation | [Lossless BF16](../demonstrators/lossless_bf16_weight_compression.py) and [bitplane dot products](../demonstrators/multiply_free_quantized_matmul.py) |
| Which window and orientation? | [Signed displacement across RoPE windows](../demonstrators/rope_way_extrapolation_and_barycentric_kv.py) |
| Which reports can coexist? | [Graph faults and gauge holonomy](../demonstrators/nonabelian_gauge_holonomy_and_cographic_faults.py) and [schema repair by Horn closure](../demonstrators/relational_schema_repair_and_polarized_horn.py) |
| A lost symbol, a change of chart or a repeated node | [Stream coding](../demonstrators/non_von_neumann_epoch_and_untime_control.py), [projective and tropical solvers](../demonstrators/projective_mobius_tropical_and_cyclic_fixpoint.py) and [divided differences](../demonstrators/coalescing_nodes_divided_differences.py) |
| Shared sensor observations | [Higher-order inclusion and signed cumulants](../demonstrators/sensor_calibration_permutation_tomography.py) |
| Cancellation in a product | [Prime sets, ideal splitting and torus lenses](../demonstrators/prime_constants_lenses_and_ideal_splitting.py) |
| Signs, carries and parity checks | [Collatz columns](../demonstrators/collatz_seam_carry_and_horizon_bit.py) and [the seven-place Hamming code](../demonstrators/presentation_deck_hamming_instrument.py) |

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Bit-by-Bit Guide](../BIT_BY_BIT_GUIDE.md)** · **[Continuum Pillars](../CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md)**
<!-- COSMIC-NAV-BOTTOM -->
