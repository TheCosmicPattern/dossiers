# `CONCEPT-SPLIT-EXACT-HUB` — Unified Quotient–Section–Remainder Architecture (`Q`, `MOD`, `R`, `RESIDUAL`, `/`, `%`, `.`)

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Concepts & Continuum](README.md)** · ← [Concepts Atlas](00_SCENE_AND_INDEX_ATLAS.md) \| [Dual-Coordinate 7-Bit & Script Atlas](DUAL_COORDINATE_7BIT_AND_SCRIPT_ATLAS.md) →
<!-- COSMIC-NAV-TOP -->

[Quotient](../Q/Q_DOSSIER.md), [remainder](../MOD/MOD_DOSSIER.md), [local relation](../R/R_DOSSIER.md), and [residual](../RESIDUAL/RESIDUAL_DOSSIER.md) meet in exact arithmetic reconstruction. What is discernible from one reading, what remains in its fibre, and what operations the scene admits are distinct questions.

## 1. Reconstruction and splitting

Let $y=bx$ and $m>0$. Euclidean division gives $y=mQ+R$ with $Q=\lfloor y/m\rfloor$ and $0\le R<m$. Both readings are needed to reconstruct every integer $y$; their values are not interchangeable. For $10/7=1.428571\ldots$, the first remainder is 3 and the subsequent remainder stream is $3,2,6,4,5,1,\ldots$. At each digit the next remainder and quotient digit jointly reconstruct the scaled remainder.

The group quotient is $q:\mathbb Z\to\mathbb Z/m\mathbb Z$ with kernel $m\mathbb Z$. Choosing the ordinary representative $s([y])=R$ gives $y=s(q(y))+(y-s(q(y)))$, where the second term is $mQ$. Neither floor nor integer remainder is additive in general. For $m>1$, an additive section cannot exist: $m s([1])=0$ forces $s([1])=0$ despite $q(s([1]))=[1]$.

More generally an additive quotient and a set section provide exact reconstruction, with addition cocycle $\kappa_s(u,v)=s(u)+s(v)-s(u+v)$. It vanishes identically precisely for an additive section. For arbitrary typed readings the fibres themselves are discernible without subtraction; selecting their representatives does not recover their other occurrences.

## 2. How the Seven Separate Folders/Operators Lock Together

| Component | Relation in this scene | What It Captures | What It Omits (Carried by Partner) | Dossier Link |
|---|---|---|---|---|
| **`Q`** | Forward projection $q(x) = \lfloor b x / m \rfloor$ | Coarse block/quotient scale | Intra-block remainder $r \in \{0..m-1\}$ | [`Q/Q_DOSSIER.md`](../Q/Q_DOSSIER.md) |
| **`MOD` (`%`)** | Residue representative (not the group kernel) $r(x) = (b x) \bmod m$ | Cyclic phase inside $\{0..m-1\}$ | Winding multiple $m \cdot q$ | [`MOD/MOD_DOSSIER.md`](../MOD/MOD_DOSSIER.md) · [`OP-PERCENT`](../OPERATORS/OP_08_PERCENT_MOD_RESIDUE_DOSSIER.md) |
| **`.` (`OP-DOT`)** | 0D radix seam (`'.' ^ 'Q' = 0x7F`) | Boundary between `Q` and fractional `MOD` | Tail remainder $r_k / m \cdot 10^{-k}$ | [`OP-DOT`](../OPERATORS/OP_18_DOT_RADIX_POINT_AND_INNER_PRODUCT_DOSSIER.md) |
| **`/` (`OP-SLASH`)** | Exact ratio & normalized completion | Uncollapsed rational $b x / m$ | Undefined $m = 0$ singularity | [`OP-SLASH`](../OPERATORS/OP_05_SLASH_DIV_QUOTIENT_DOSSIER.md) |
| **`R`** | Uncollapsed local relation / scene substrate | Full joint relation $R \subseteq K \times I$ | No section is imposed | [`R/R_DOSSIER.md`](../R/R_DOSSIER.md) |
| **`RESIDUAL`** | Retained fiber $x - s(q(x)) \in \ker q$ for additive $q$ | Addition cocycle $\kappa$ & section defect | Coarse projection $q(x)$ | [`RESIDUAL/RESIDUAL_DOSSIER.md`](../RESIDUAL/RESIDUAL_DOSSIER.md) |

Before interpreting a terminal value as a fixed winding, check the [universal cyclic membership theorem](https://github.com/TheCosmicPattern/prismatic-lens/blob/main/NOTE_reduction_tracks.md#all-starting-values-classify-the-basins-not-just-the-orbit-of-1): contact through actual multiplication and division determines both the basin and the cyclic occurrences. The [Hodge integral trace calculation](https://github.com/TheCosmicPattern/hodge/blob/main/SCENE.md#retain-the-integral-trace-obstruction-instead-of-dividing-it-away) shows where dividing by a degree would erase a genuine obstruction; it is not Euclidean division.

## 3. Worked Arithmetic Witness (`(m, b) = (7, 10)`)

- Take $x = 3$: $10 \cdot 3 = 30 = 7 \cdot 4 + 2$, so `Q = 4`, `MOD = 2`, and `4 * 7 + 2 = 30` (`4.285714...`).
- **Carry Cocycle**: Adding $x_1 = 3$ and $x_2 = 5$ in `(7, 10)` gives remainders $r_1 = 2, r_2 = 1$ ($r_1 + r_2 = 3 < 7$, carry `0`), whereas $x_1 = 2$ ($r_1 = 6$) and $x_2 = 3$ ($r_2 = 2$) gives $r_1 + r_2 = 8 \ge 7$, firing carry `c = floor((6 + 2)/7) = 1` into `Q`.
- **Failing Twin**: Computing `Q(x_1 + x_2)` as `Q(x_1) + Q(x_2)` without the carry cocycle `floor((r_1 + r_2)/m)` undercounts every sum whose remainders wrap past `m`.

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Concepts Atlas](00_SCENE_AND_INDEX_ATLAS.md) · **[Concepts & Continuum](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [Dual-Coordinate 7-Bit & Script Atlas](DUAL_COORDINATE_7BIT_AND_SCRIPT_ATLAS.md) →
<!-- COSMIC-NAV-BOTTOM -->
