# `CONCEPT-SPLIT-EXACT-HUB` — Unified Quotient–Section–Remainder Architecture (`Q`, `MOD`, `R`, `RESIDUAL`, `/`, `%`, `.`)

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Concepts & Continuum](README.md)** · ← [Concept Index](README.md) \| [Dual-Coordinate 7-Bit Atlas](DUAL_COORDINATE_7BIT_AND_SCRIPT_ATLAS.md) →
<!-- COSMIC-NAV-TOP -->

> **Why This Hub Exists**: Across `dossiers/`, the four faces of one exact arithmetic cut—quotient (`Q/`), remainder (`MOD/`), uncollapsed local relation (`R/`), and kernel residual (`RESIDUAL/`)—plus operators `/`, `%`, and `.` live in separate folders. Here an actual Euclidean decomposition illustrates the relationship to split exact sequences: the lossless accounting (`estimate + offset + remainder == whole` in `exact-residuals`, formalized in `relational-distinction`) where dividing `10` by `7` keeps both the quotient `1` and the cycling remainder `3, 2, 6, 4, 5, 1` alive at once.

## 1. The Single Split-Exact Law

- **Misunderstanding Addressed**: Standard code and prose treat integer division (`//`), remainder (`%`), and the decimal point (`.`) as unrelated operations, discarding the quotient when taking `%` or discarding the remainder when taking `//`.
- **Space Bridged**: Bridges Euclidean division (`b*x = m*q + r`), radix expansion (`q . d_1 d_2 ...`), and projection–section algebra by a lossless reconstruction. The displayed split exact sequence requires a split homomorphism of additive groups (or modules); the decomposition as a set-level bijection can hold without one:

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I \longrightarrow 0, \qquad x \;=\; s(q(x)) \;+\; \bigl(x - s(q(x))\bigr).$$

- **Concrete Picture**: In `10 / 7 = 1.428571...`, the radix point `.` (`0x2E`) is the 0D seam between the integer quotient `Q = 1` (`0x51`, `'Q' ^ '.' == 0x7F`) on the left and the cycling remainder stream `MOD` (`1, 3, 2, 6, 4, 5`) on the right. Neither `Q` nor `MOD` alone reconstructs the input; together `(q, r)` reconstruct `b*x` with zero loss.
  - **Reason:** In an additive scene with an actual section $s$, recording $q(x)$ and the residual $x-s(q(x))$ reconstructs $x$ by its defining equality. The Euclidean quotient itself is not additive: the carry below is its exact defect. In a general relation, a single-valued section or subtraction may not exist.
  - **Failing Twin:** Reporting `q = floor(b*x/m)` without `r = (b*x) mod m` collapses the `m` consecutive integers `(m*q + 0)..(m*q + m - 1)` before the additional requirement that they be multiples of `b` onto `q`, while reporting `r` without `q` loses the winding number `m*q`.

## 2. How the Seven Separate Folders/Operators Lock Together

| Component | Role in Exact Sequence | What It Captures | What It Omits (Carried by Partner) | Dossier Link |
|---|---|---|---|---|
| **`Q`** | Forward projection $q(x) = \lfloor b x / m \rfloor$ | Coarse block/quotient scale | Intra-block remainder $r \in \{0..m-1\}$ | [`Q/Q_DOSSIER.md`](../Q/Q_DOSSIER.md) |
| **`MOD` (`%`)** | Kernel / remainder $r(x) = (b x) \bmod m$ | Cyclic phase inside $\{0..m-1\}$ | Winding multiple $m \cdot q$ | [`MOD/MOD_DOSSIER.md`](../MOD/MOD_DOSSIER.md) · [`OP-PERCENT`](../OPERATORS/OP_08_PERCENT_MOD_RESIDUE_DOSSIER.md) |
| **`.` (`OP-DOT`)** | 0D radix seam (`'.' ^ 'Q' = 0x7F`) | Boundary between `Q` and fractional `MOD` | Tail remainder $r_k / m \cdot 10^{-k}$ | [`OP-DOT`](../OPERATORS/OP_18_DOT_RADIX_POINT_AND_INNER_PRODUCT_DOSSIER.md) |
| **`/` (`OP-SLASH`)** | Exact ratio & normalized completion | Uncollapsed rational $b x / m$ | Undefined $m = 0$ singularity | [`OP-SLASH`](../OPERATORS/OP_05_SLASH_DIV_QUOTIENT_DOSSIER.md) |
| **`R`** | Uncollapsed local relation / scene substrate | Full joint relation $R \subseteq K \times I$ | Section choice $s$ | [`R/R_DOSSIER.md`](../R/R_DOSSIER.md) |
| **`RESIDUAL`** | Retained fiber $x - s(q(x)) \in \ker(q; s)$ | Addition cocycle $\kappa$ & section defect | Coarse projection $q(x)$ | [`RESIDUAL/RESIDUAL_DOSSIER.md`](../RESIDUAL/RESIDUAL_DOSSIER.md) |

Before interpreting a terminal value as a fixed winding, check the [universal cyclic membership theorem](https://github.com/TheCosmicPattern/prismatic-lens/blob/main/NOTE_reduction_tracks.md#all-starting-values-classify-the-basins-not-just-the-orbit-of-1): contact through actual multiplication and division determines both the basin and the cyclic occurrences. The [Hodge integral trace calculation](https://github.com/TheCosmicPattern/hodge/blob/main/SCENE.md#retain-the-integral-trace-obstruction-instead-of-dividing-it-away) shows where dividing by a degree would erase a genuine obstruction; it is not Euclidean division.

## 3. Worked Arithmetic Witness (`(m, b) = (7, 10)`)

- Take $x = 3$: $10 \cdot 3 = 30 = 7 \cdot 4 + 2$, so `Q = 4`, `MOD = 2`, and `4 * 7 + 2 = 30` (`4.285714...`).
- **Carry Cocycle**: Adding $x_1 = 3$ and $x_2 = 5$ in `(7, 10)` gives remainders $r_1 = 2, r_2 = 1$ ($r_1 + r_2 = 3 < 7$, carry `0`), whereas $x_1 = 2$ ($r_1 = 6$) and $x_2 = 3$ ($r_2 = 2$) gives $r_1 + r_2 = 8 \ge 7$, firing carry `c = floor((6 + 2)/7) = 1` into `Q`.
- **Failing Twin**: Computing `Q(x_1 + x_2)` as `Q(x_1) + Q(x_2)` without the carry cocycle `floor((r_1 + r_2)/m)` undercounts every sum whose remainders wrap past `m`.

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Concept Index](README.md) · **[Concepts & Continuum](README.md)** · **[Dual-Coordinate 7-Bit Atlas](DUAL_COORDINATE_7BIT_AND_SCRIPT_ATLAS.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)**
<!-- COSMIC-NAV-BOTTOM -->
