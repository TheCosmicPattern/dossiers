# `CONCEPT-SYNTAX-ORDER-EQUILIBRIUM` — 2D Mathematical Syntax, Evaluation Order & Equilibrium-vs.-Transition Guide

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Concepts & Continuum](README.md)** · ← [Dual-Coordinate 7-Bit Atlas](DUAL_COORDINATE_7BIT_AND_SCRIPT_ATLAS.md) \| [Algebraic Tomography Pipeline](ALGEBRAIC_TOMOGRAPHY_4_STAGE_PIPELINE.md) →
<!-- COSMIC-NAV-TOP -->

> **Why This Hub Exists**: Consolidates the top-level layout and grammar folders (`PRES_01..05`, [`UNDERSCORE/`](../UNDERSCORE/UNDERSCORE_DOSSIER.md), [`VINCULUM/`](../VINCULUM/VINCULUM_DOSSIER.md), [`OFFSET/`](../OFFSET/OFFSET_DOSSIER.md), [`ORDER/`](../ORDER/ORDER_DOSSIER.md), and [`NOMINAL/`](../NOMINAL/NOMINAL_DOSSIER.md)) using clear standard terminology: **Step-Reversal Symmetry** (for `OFFSET`) and **Equilibrium Form (`lhs - rhs = 0`)** (for `NOMINAL`).

## 1. Overview & Misunderstanding Addressed

- **Misunderstanding Addressed**: Flattening 2D notation into 1D ASCII (`a+b/c`), evaluating marginal projections before joining on shared states, or mixing dynamic step-transition verbs into static equilibrium equations (`lhs - rhs = 0`) creates silent structural errors.
- **Space Bridged**: Bridges the 5 spatial displacements of 2D mathematical typesetting with evaluation-order precedence (`First -> Next`) and the two-register grammar separating standing identities from trajectory steps.
- **Concrete Picture**: Writing `(a + b) / c` with a horizontal fraction bar (`vinculum`) groups `a + b` before dividing, whereas `a + b / c` divides `b / c` first; similarly, evaluating `Obs 1` and `Obs 2` on the *same* source occurrence first prevents `7,722` impossible joint pairs (`alphabet_encoding_return`).
  - **Reason:** Preserving 2D grouping, step-reversal involution `tau(x, d) = (x + d, -d)`, and `lhs - rhs = 0` equilibrium form keeps every operator's scope and domain explicit.
  - **Failing Twin:** Projecting marginals independently before joining (`join_projection_order`) fabricates `|N(R)| = 4` phantom pairs (`9 - 5 = 4`), and flat `a + b / c` misbinds precedence.

## 2. The Five 2D Spatial Displacements (`PRES_01..05`)

| Displacement | 2D Layout | Algebraic Role | `[8,4,4]` Seats | Link |
|---|---|---|---|---|
| **1. Adjacency** | `3 x` | Zero-width juxtaposition / scaling | `0001..0011` | [`PRES-01`](../PRESENTATION/PRES_01_ADJACENCY_3X_PROXIMITY_DOSSIER.md) |
| **2. Fraction Bar (Vinculum)** | $\frac{\text{Top}}{\text{Bottom}}$ | Ratio grouping & $\kappa \cdot R = 1$ | `0100..0111` | [`PRES-02`](../PRESENTATION/PRES_02_SPATIAL_LINE_TOP_BOTTOM_AND_KAPPA_R_DOSSIER.md) · [`VINCULUM`](../VINCULUM/VINCULUM_DOSSIER.md) |
| **3. Superscript** | $x^k$ | Contravariant exponent / operator power | `1000..1011` | [`PRES-03`](../PRESENTATION/PRES_03_SUPERSCRIPT_UPWARD_ONE_DOSSIER.md) |
| **4. Subscript** | $x_i$ / `_` | Covariant index / unfilled template slot | `1100..1110` | [`PRES-04`](../PRESENTATION/PRES_04_SUBSCRIPT_DOWNWARD_ONE_DOSSIER.md) · [`OP-20`](../OPERATORS/OP_20_UNDERSCORE_BLANK_AND_SUBSCRIPT_SUPERSCRIPT_DOSSIER.md) |
| **5. Enclosing Aperture** | $M[x]$, `( )` | Scope boundary & kernel mask | `0000` & `1111` | [`PRES-05`](../PRESENTATION/PRES_05_OPERATOR_MASK_AND_ANGULATED_APERTURE_DOSSIER.md) · [`OP-01`](../OPERATORS/OP_01_PAREN_ENCLOSURE_DOSSIER.md) |

## 3. Evaluation Order, Step-Reversal Symmetry & Equilibrium Form

1. **Evaluation Order ([`ORDER/`](../ORDER/ORDER_DOSSIER.md))**: Always evaluate coupled observables on the shared state **first** before taking marginal projections, and compute prefix carries / `kappa_s` section shifts **first** before scaling.
2. **Step-Reversal Symmetry ([`OFFSET/`](../OFFSET/OFFSET_DOSSIER.md))**: Under $\tau(x, d) = (x + d, -d)$, forward and reverse increments cancel identically ($\Delta(x, d) + \Delta(x + d, -d) = 0$) with $\sum_{x=0}^{m-1} (m\Delta - b d) = 0$.
3. **Equilibrium Form vs. Motion ([`NOMINAL/`](../NOMINAL/NOMINAL_DOSSIER.md))**: State standing invariants at rest (`lhs - rhs = 0`, `I - I^T = 0`) and trace step-indexed trajectories (`x_{t+1} = T(x_t)`) in motion.

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Dual-Coordinate 7-Bit Atlas](DUAL_COORDINATE_7BIT_AND_SCRIPT_ATLAS.md) · **[Concepts & Continuum](README.md)** · **[Algebraic Tomography Pipeline](ALGEBRAIC_TOMOGRAPHY_4_STAGE_PIPELINE.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)**
<!-- COSMIC-NAV-BOTTOM -->
