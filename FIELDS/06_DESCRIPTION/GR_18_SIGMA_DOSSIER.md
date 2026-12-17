# `GR-sigma` (`σ / Σ / ς`) — Cyclic Permutation, Summation & Final-Sigma Context Split

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 06 · Description](README.md)** · ← [GR-08 (θ/Θ)](GR_08_THETA_DOSSIER.md) \| [Field 06 Atlas](00_DESCRIPTION_ATLAS.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`GR-sigma`)**: Unites ones'-complement `sigma_w(x) = (2^w - 1) ^ x`, subset sum `Sigma_sum`, unimodular Stefan–Boltzmann / Rydberg Planck elimination `15*sigma_SB*e^4*m_e*c = 16*pi^5*k_B^4*eps_0^2*R_inf`, and `6`-axis `3x3` covariance tomography separating `12`-DoF `(Sigma_xx, Sigma_vv)` from its `9`-DoF `Sigma_xv` null fiber (`passive_storage_balance`).
- **7-Bit Complement & Parity Geometry**: `0x43` ('C') $\oplus \mathtt{0x7F} = \mathtt{0x3C}$ ('<'; `67 + 60 = 127`, bit-weights `3 + 4 = 7`) — distinct from carrier exclusion ($E = 17$).
- **Concrete Picture (`GR-sigma` on `passive storage balance`)**: Subset sum `Sigma_sum` on `(2,3,5,7)` collides at `2 + 5 = 7` until `Pi_prod` resolves `10 != 7`; over the 7-axis SI lattice, eliminating `h` links Stefan–Boltzmann `sigma_SB` to Rydberg `R_inf` via `15*sigma_SB*e^4*m_e*c = 16*pi^5*k_B^4*eps_0^2*R_inf`, while 6-axis directional variance pins `12`-DoF `(Sigma_xx, Sigma_vv)` and leaves the `9`-DoF position-velocity cross-covariance `Sigma_xv` in the null fiber.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`GR-sigma`** | Assigns Greek `sigma` across domains without tracking its Unicode case-bit seam; groups states by equal energy shells `q^2 + p^2`, omitting phase-space angle and damping rate. | Pairs energy shells with damped velocity `(p, -q - p)`, closes `15*sigma_SB*e^4*m_e*c = 16*pi^5*k_B^4*eps_0^2*R_inf`, and isolates the `9`-DoF `Sigma_xv` cross-covariance nullspace. |

- **Minimal Executable Witness (`interaction_constitution:passive_storage_balance`, $|K| = 25$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `(-2, -1)` retains $|H(p)| = 8$ compatible candidates (`1` reference state + **$U = 7$ unresolved aliases**) and leaves **$E = 17$ excluded states** ($U + E = 7 + 17 = 24 = M(x)$), with **$|N(R)| = 125$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 7$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "GR-sigma"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `(-2, -1)` | `5/2` | `((-1, 3), -1, -1)` | **Reference State** ($x \in H(\Omega; x)$) |
| `(-2, 1)` | `5/2` | `((1, 1), -1, 1)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `(-2, -2)` | `4` | `((-2, 4), -4, -2)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `(-2, 0)` | `2` | `((0, 2), 0, 0)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

### Which forms share a zero change?

In the [117 alphabet occurrences](../../CONCEPTS/SCENE_DOSSIER.md#when-can-a-redundant-observation-become-essential), take the low seven bits of each code point. The check is the XOR of the positions of the set bits, counting from one at the least significant bit.

| Form | Code point | Parity | Check |
|---|---|---|---|
| Σ | 931 | odd | 5 |
| σ | 963 | odd | 4 |
| ς | 962 | even | 5 |

Uppercasing has the same destination for all three. Capital and ordinary sigma agree in parity. Capital and final sigma agree in check. Together the two observations distinguish all three within the role. The two agreements meet at Σ even without a preferred direction of comparison.

How small can the extra record alongside role be? Three forms require at least two binary places at fixed width. Parity and **one** linear bit of the check suffice across all 117 entries. For ordinary upper and lower forms the low words differ by XOR 32 or 96. The corresponding checks differ by XOR 6 or 1. A bit linear over the binary field must be one on both differences. Exactly two work, the low check bit XOR either of the other bits. Parity separates final sigma. All remaining roles occur singly. This proves minimal width for this table, with role available.

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`GR-sigma`) |
|---|---|
| **Identifier & Notation** | `GR-sigma` (σ / Σ / ς) — **Cyclic Permutation, Summation & Final-Sigma Context Split** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x43` (`67`, `0b1000011`, 4-bit codeword `1011`) $\leftrightarrow$ `0x3C` (`60` = `'<'`; `67 + 60 = 127`, bit weight `3 + 4 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:passive_storage_balance` ($\lvert K \rvert = 25$, $\lvert H(p) \rvert \in [1, 8]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `(-2, -1)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `x in {0..15} in ops sigma/Sigma_sum, 15*sigma_SB*e^4*m_e*c = 16*pi^5*k_B^4*eps_0^2*R_inf, & 6-axis covariance` \| **Evaluation**: `O(sigma; x) = (15 ^ x, wt(x)); Planck-eliminated loop 15*sigma_SB*e^4*m_e*c = 16*pi^5*k_B^4*eps_0^2*R_inf` \| **Difference**: `Sigma_sum merges {2,5} and {7} (resolved by Pi_prod); 6-axis tomography pins 12-DoF (Sigma_xx, Sigma_vv) leaving 9-DoF Sigma_xv null` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:passive_storage_balance` into `6` primary classes ($\lvert H(p)\rvert \in [1, 8]$); typed Greek op(s): `sigma` ($\lvert K_{\mathrm{op}}\rvert=16$), `Sigma_sum` ($\lvert K_{\mathrm{op}}\rvert=16$). Stress pairs with strain rate; conductivity characterizes dissipative response; covariance characterizes an uncertainty geometry. Retain which tensor is meant. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s('5/2') = (-2, -1)$ ($q \circ s = \mathrm{id}$ across `6` classes of `interaction_constitution:passive_storage_balance`); typed op anchor lift(s): `sigma` (`'15'` -> `('sigma', 4, 0)`), `Sigma_sum` (`'5'` -> `('sum', (2, 3, 5, 7), 3)`). |
| **Kernel Residual ($\ker(q; s)$)** | Kernel fiber $x - s(q(x)) \in \ker(q; s)$ ($U \in [0, 7]$ aliases, complementary reading `((-1, 3), -1, -1)`); Retain the actual role occurrence, units, source domain, script/case and any context branch; conventional uses are alternatives, not interchangeable laws. |
| **Annihilator ($C \cdot E = 0$) & Closure** | In `Sigma_sum` ($\lvert K\rvert=16$ on `(2,3,5,7)`), Observation 1 $\sum p_j$ selectively merges the partition swap $\{2, 5\} \leftrightarrow \{7\}$ at sum $7$ ($\lvert H\rvert = 2, U = 1, M(x) = 15$); adjoining Observation 2 $\prod p_j$ (`Pi_prod`) separates $10 \ne 7$ and closes all 16 masks to singletons ($\lvert H(\Omega)\rvert = 1, U = 0$). \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=7$, excluded $E=17$, $U+E=24$, forbidden joint pairs $\lvert N(R) \rvert = 125$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Width-$w$ bitwise ones'-complement $(2^w - 1) \oplus x$, divisor sum $\sigma(n) = \sum_{d \mid n} d$, prime-subset sums $\Sigma_{\mathrm{sum}}$ \| **Complementary**: Hamming bit weight $\mathrm{wt}(x)$ satisfying $\mathrm{wt}(\sigma_w(x)) = w - \mathrm{wt}(x)$ \| `python3 methodologies/implicative_math_engine.py --lookup "GR-sigma"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 06 · Description](00_DESCRIPTION_ATLAS.md)** ($\mathcal{E}_{\mathrm{desc}}$ — Self-Referential Description (`[7,4,3] -> [8,4,4]` Parity Lift), `10+1` Tomography & Contact Receipts; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x4C` CHANNEL `'L'` (bits `{2:WHEN, 3:WHO, 6:WHY}`) $\leftrightarrow$ `0x33` FIELD `'3'` / `γ` (bits `{0:WHERE, 1:WHAT, 4:WHICH, 5:HOW}`), 7-bit complement shell `CHANNEL` (`'L' = 0x4C`, logarithmic/channel aperture) $\leftrightarrow$ `FIELD` (`'3' = γ = 0x33`, 3-check syndrome surface); co-hosted field peers: [`LAT-H`](LAT_H_DOSSIER.md), [`LAT-T`](LAT_T_DOSSIER.md), [`LAT-U`](LAT_U_DOSSIER.md), [`GR-theta`](GR_08_THETA_DOSSIER.md))
- **Family & Kind**: `sigma` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `σ` (`U+03C3` = 963, 7-bit `0x43`), `Σ` (`U+03A3` = 931, 7-bit `0x23`), `ς` (`U+03C2` = 962, 7-bit `0x42`), contextual word-final `ς` (`U+03C2` = 962, `('contextual-form-of', 'GR-sigma')`)
- **Case & Bitwise Arithmetic**: `ord('σ') - ord('Σ') = 963 - 931 = 32`, `ord('σ') ^ ord('Σ') = 96` (`0x60`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 963 = 128*7 + (75 ^ 8)` (`low7 = 0x43 = 0b1000011`, `syndrome = 4`, `codeword = 0x4B`, `coset_leader = 0x08`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x43 = 0x3C` (`60` = `'<'`, `0b0111100`, `cw = 0x34`, `syn = 4`, `leader = 0x08`; `67 + 60 = 127`, bit weight `3 + 4 = 7`)
- **Systems Role**: Unifies width-bounded bitwise wall complementation (2^w - 1) ^ x and prime-subset summation Sigma_sum with Stefan-Boltzmann radiation coupling and word-final allograph 'ς'.
- **Constant & SI Bindings**: Coupled-constant slots: `sigma`; Physical constant serializations: `none`.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: `GR-sigma` has two active Greek operations plus `passive_storage_balance` and contextual `ς` (`U+03C2`): (1) In `sigma` ($|K|=16$ words $x \in \{0..15\}$ at width $w=4$), the wall complement $\sigma_w(x) = (2^w - 1) \oplus x$ (Observation 1, the width-$w$ bit-flip complement) is anchored by the all-ones width wall $2^w - 1$, while Observation 2 is the Hamming weight $\mathrm{wt}(x)$; (2) In `Sigma_sum` ($|K|=16$ subsets of `(2,3,5,7)`), the subset sum $\sum_{j \in \mathrm{mask}} p_j$ (Observation 1) has an exact collision at $2 + 5 = 7$ (`mask = 0b0101` and `mask = 0b1000`), which is resolved by its Observation 2 companion `Pi_prod` ($2 \times 5 = 10 \ne 7$, [`GR-pi`](../03_ARITHMETIC/GR_16_PI_DOSSIER.md)).
- **Co-Present Coordinates Across the Shared Scene**: In `Eta_unit` ([`GR-eta`](../02_LOGIC_AND_COMPOSITION/GR_07_ETA_DOSSIER.md)), `GR-sigma`'s bitwise complement `(2^w - 1) ^ x` combines with the unit carry $+1$ to produce two's-complement negation $(-x) \bmod 2^w$, and in `glyph_multiplex_rows` word-final `ς` (`U+03C2`) returns `('contextual-form-of', 'GR-sigma')` without inflating the 56-family count.
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x43 = 0x3C` (`'<'`) satisfies `67 + 60 = 127` with bit weight `3 + 4 = 7`.
  - **Greek Unicode `Ο/Π` Block-Seam Carry Jump (`GR-sigma`)**: Whereas pre-seam `α..ο` (`U+0391..U+03BF`) satisfy `lower - upper == lower ^ upper == 32`, starting at `π / Π` (`U+03C0 / U+03A0`, aligned past reserved `U+03A2` for final `ς`) uppercase `'Σ'` (`U+03A3` = 931 = `0b1110100011`) already has bit 5 = `1` and bit 6 = `0` (`931 & 32 = 32`). Adding `32` (`931 + 32 = (931 ^ 32) + 64 = 963`) therefore preserves `ord('σ') - ord('Σ') = 32` while propagating a **binary carry from bit 5 into bit 6**, flipping both bits so **`ord('σ') ^ ord('Σ') = 963 ^ 931 = 96` (`0x60 = 32 ^ 64`)**. Word-final `'ς'` (`U+03C2` = 962, seated opposite reserved `U+03A2` = 930) shifts one codepoint lower, giving `962 - 931 = 31` and `962 ^ 931 = 97` (`0x61`). Paired typed Greek operation(s): `sigma` (Regime G1 (`U = 0` everywhere, `|H(Omega)| = 1`), $\lvert K_{\mathrm{op}}\rvert=16$, $\lvert N(R)\rvert=64$); `Sigma_sum` (Regime G3 (`|N(R)| > 0, U_max > 0, |H(Omega)| = 1`), $\lvert K_{\mathrm{op}}\rvert=16$, $\lvert N(R)\rvert=176$).
  - **Selective-Null Matrix ($C \cdot E = 0$)**: In `Sigma_sum` ($|K|=16$ on `(2,3,5,7)`), Observation 1 $\sum p_j$ selectively merges the partition swap $\{2, 5\} \leftrightarrow \{7\}$ at sum $7$ ($|H| = 2, U = 1, M(x) = 15$); adjoining Observation 2 $\prod p_j$ (`Pi_prod`) separates $10 \ne 7$ and closes all 16 masks to singletons ($|H(\Omega)| = 1, U = 0$).

### Scientific Natures, Case Considerations & Common `LingCode` (`σ / Σ / ς`)

- **Uppercase Scientific & Structural Nature**: Uppercase Sigma `Σ` (`U+03A3`, `G_U = 0x23 = '#'`, past reserved `U+03A2`, distinct from `U+2211 ∑`): additive summation $\Sigma$, `Sigma_sum` subset sum, covariance matrix $\Sigma$, alphabet $\Sigma$, and shifted 7-bit `0x23` (`MOMENT`) codeword.
- **Lowercase Scientific & Local Nature**: Lowercase medial `σ` (`U+03C3`, `G_U = 0x43 = 'C'`) & word-final `ς` (`U+03C2`, `G_U = 0x42 = 'B'`): Stefan-Boltzmann $\sigma_{\mathrm{SB}}$, Pauli matrices $\sigma_{x,y,z}$, divisor sum $\sigma_k(n)$, conductivity $\sigma$, standard deviation $\sigma$, and wall involution $\sigma_w(x) = (2^w-1)\oplus x$.
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](../07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: **Three-State Contextual & Post-Seam Split**: `G_U` jumps `+1` at `[n >= 18]` past unassigned `U+03A2`; `σ ^ Σ = 0x60` (`+32`), whereas word-final `ς` (`U+03C2`, opposite `U+03A2`) has `ς - Σ = 31` and **`ς ^ Σ = 0x61 = 'a'`** (`upper({σ, ς}) = Σ` is 2-to-1 non-invertible without word boundary).
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 06 · Description](00_DESCRIPTION_ATLAS.md)**; equation scene(s): `interaction_constitution:passive_storage_balance` ([Field 08 · Physics](../08_PHYSICS/00_PHYSICS_ATLAS.md)); typed operation(s): `sigma` ([Field 06 · Description](00_DESCRIPTION_ATLAS.md)), `Sigma_sum` ([Field 03 · Arithmetic](../03_ARITHMETIC/00_ARITHMETIC_ATLAS.md)).

## 4. Typed Greek Operation Witness & Null-Place Regime (`sigma`, `Sigma_sum`)

### 4.1 Operation `sigma` — Regime G1 (`U = 0` everywhere, `|H(Omega)| = 1`)

- **Null-Place Regime (`sigma`)**: **Regime G1 (`U = 0` everywhere, `|H(Omega)| = 1`) — Injective Null-Alias Graph Embedding (`zeta`, `sigma`, `psi`, `Pi_prod`)**. Observation 1 is already injective on `K` (`|H(p)| = 1, U = 0` at every state), so Observation 2 extracts a coarser structural invariant (divisor-totient decomposition, Hamming weight, LSB parity, or prime-subset sum) rather than resolving primary collisions.
- **Exact Mathematical Action (`|K(op)| = 16`)**: On Width-$4$ words $(\text{'sigma'}, 4, x)$ for $x \in \{0..15\}$ ($\lvert K_{\mathrm{op}}\rvert = 16$), Observation 1 evaluates All-ones wall bitwise complement $15 \oplus x$ ($\lvert H(p)\rvert \in [1, 1]$, $U \in [0, 0]$) and Observation 2 evaluates Bit population weight $\mathrm{wt}(x)$ ($\lvert H(f)\rvert \in [1, 6]$, joint horizon $\lvert H(\Omega)\rvert \in [1, 1]$, $\lvert N(R)\rvert = 64$ impossible joint pairs ($16 \times 5 = 80$ grid vs. $16$ attained)). Wall involution $x \mapsto 15 \oplus x$ is a bijection on $\{0..15\}$ ($U = 0$ everywhere — active null primary aliasing), while Observation 2 extracts the coarser binomial weight shell $\mathrm{wt}(x) = 4 - \mathrm{wt}(15 \oplus x)$ ($\lvert H(f)\rvert \in [1, 6], \lvert N(R)\rvert = 64$).

| Operation Input ($x \in K_{\mathrm{op}}$) | Primary Reading (Obs 1) | Complementary Reading (Obs 2) | Classification |
|---|---|---|---|
| `('sigma', 4, 0)` | `15` | `0` | **Reference State** ($x \in H(\Omega; x)$) |
| `('sigma', 4, 1)` | `14` | `1` | **Excluded State** ($y \in K_{\mathrm{op}} \setminus H(x; p)$: ruled out by Obs 1) |
| `('sigma', 4, 2)` | `13` | `1` | **Excluded State** ($y \in K_{\mathrm{op}} \setminus H(x; p)$: ruled out by Obs 1) |
| `('sigma', 4, 3)` | `12` | `2` | **Excluded State** ($y \in K_{\mathrm{op}} \setminus H(x; p)$: ruled out by Obs 1) |

### 4.2 Operation `Sigma_sum` — Regime G3 (`|N(R)| > 0, U_max > 0, |H(Omega)| = 1`)

- **Null-Place Regime (`Sigma_sum`)**: **Regime G3 (`|N(R)| > 0, U_max > 0, |H(Omega)| = 1`) — Singleton-Joint Fiber Quotient (`Phi`, `mu`, `tau`, `omega`, `chi`, `Delta`, `Sigma_sum`, `Theta_total`)**. Observation 1 collapses arithmetic or coboundary equivalence classes (`U > 0`, e.g. `2 + 5 = 7` in `Sigma_sum`, constant shifts `(1,1,1)` in `Delta`, equal totients in `mu`), and Observation 2 eliminates all aliases down to `|H(Omega)| = 1` across a constrained joint locus (`|N(R)| > 0`).
- **Exact Mathematical Action (`|K(op)| = 16`)**: On Prime-subset masks $(\text{'sum'}, (2,3,5,7), \mathrm{mask})$ for $\mathrm{mask} \in \{0..15\}$ ($\lvert K_{\mathrm{op}}\rvert = 16$), Observation 1 evaluates Subset factor sum $\sum_{j \in \mathrm{mask}} p_j$ ($\lvert H(p)\rvert \in [1, 2]$, $U \in [0, 1]$) and Observation 2 evaluates Companion subset product $\prod_{j \in \mathrm{mask}} p_j$ ($\lvert H(f)\rvert \in [1, 1]$, joint horizon $\lvert H(\Omega)\rvert \in [1, 1]$, $\lvert N(R)\rvert = 176$ impossible joint pairs ($12 \times 16 = 192$ grid vs. $16$ attained)). Additive subset sum collides on $(2, 3, 5, 7)$ at $\{2, 3\} \leftrightarrow \{5\}$ (sum $5$) and $\{2, 5\} \leftrightarrow \{7\}$ (sum $7$, $U \in [0, 1]$); adjoining multiplicative Observation 2 separates $6 \ne 5$ and $10 \ne 7$, closing all $16$ masks to $\lvert H(\Omega)\rvert = 1$.

| Operation Input ($x \in K_{\mathrm{op}}$) | Primary Reading (Obs 1) | Complementary Reading (Obs 2) | Classification |
|---|---|---|---|
| `('sum', (2, 3, 5, 7), 3)` | `5` | `6` | **Reference State** ($x \in H(\Omega; x)$) |
| `('sum', (2, 3, 5, 7), 4)` | `5` | `5` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, distinct Obs 2) |
| `('sum', (2, 3, 5, 7), 0)` | `0` | `1` | **Excluded State** ($y \in K_{\mathrm{op}} \setminus H(x; p)$: ruled out by Obs 1) |
| `('sum', (2, 3, 5, 7), 1)` | `2` | `2` | **Excluded State** ($y \in K_{\mathrm{op}} \setminus H(x; p)$: ruled out by Obs 1) |

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:passive_storage_balance`, $|K| = 25$)**: Evaluating Observation 1 at anchor `(-2, -1)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 8 - 1 = 7$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 17$ states ($M(x) = 24$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -9$ across $[-23, -9]$):

$$U(x; a) + E(x; a) = 7 + 17 = 24 = M(x), \qquad \frac{7}{24} + \frac{17}{24} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `(-2, -1)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 7, 0, 17)` (summing to `|K| = 25`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor); `U_min = 0 < U_max = 7` (mixed regular/singular rank-drop seam across `K`). On this grid the energies 0, 1/2, 1, 2, 5/2 and 4 have multiplicities 1, 4, 4, 4, 8 and 4. Only the minimum occurs once. At zero energy rate, p vanishes but acceleration −q can have either sign. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `150` marginal output combinations, only `25` occur on valid states, leaving **`|N(R)| = 125` impossible joint pairs** (for instance `(5/2, ((-2, 4), -4, -2)), (5/2, ((0, 2), 0, 0))`).
- **Shared occurrence**: Of `150` combinations of energy and detailed record, `25` occur and `125` are excluded. At energy 5/2 all eight sign and position choices for magnitudes 1 and 2 occur. With energy available, three further bits suffice at fixed width and two cannot suffice. Use the signs of q and p (zero counts as nonnegative) and whether the magnitude of q exceeds that of p. At each energy in this grid the unordered magnitudes are unique.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:passive_storage_balance` (explicit operator annihilator in Section 2).
- **Change of description**: The velocity vector alone distinguishes all 25 states. For components (v,w) the state is (−v−w,v). With energy, its rate and p alone, opposite nonzero values of q remain possible.
- **Additional Domain Note**: Script-and-case scope guard for `GR-sigma` (`'σ'` `U+03C3` vs. `'Σ'` `U+03A3`): uppercase and lowercase Greek symbols carry distinct mathematical arities across `interaction_constitution:passive_storage_balance` and must not be folded without an explicit `case_return` quotient. Contextual word-final `'ς'` (`U+03C2`, [Technical & Contextual Branches Dossier](../05_NOTATION/VAR_TECHNICAL_BRANCHES_DOSSIER.md)) is preserved by `NFKC` yet merged into `{Σ, σ}` under naive `casefold()`.
- **Verified Equation Domains**:
  - **`interaction_constitution:passive_storage_balance`** (`|K| = 25`, distinct outputs `|I(p)| x |I(f)| = 6 x 25 = 150`, `|A(R)| = 25` attained pairs, impossible joint pairs `|N(R)| = 125`): `|H(p)| in [1, 8]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [0, 7]`, `M(x) in [24, 24]`, `D in [-23, -9]`. Anchor `(-2, -1)` -> Obs 1 = `5/2`, Obs 2 = `((-1, 3), -1, -1)` (`|H(p)| = 8`, `E = 17`, `|H(Omega)| = 1`, `U = 7`, `M(x) = 24`, `D = -9`).
  - **Typed Greek Operation `greek_operation_rows('sigma')`** (`|K(op)| = 16`, distinct outputs `|I(p)| x |I(f)| = 16 x 5 = 80`, `|A(R)| = 16` attained pairs, impossible joint pairs `|N(R)| = 64`): `|H(p)| in [1, 1]`, `|H(f)| in [1, 6]`, `|H(Omega)| in [1, 1]`, `U in [0, 0]`, `M(x) in [15, 15]`, `D in [-14, -14]`. Sample `('sigma', 4, 0)` -> Obs 1 = `15`, Obs 2 = `0`.
  - **Typed Greek Operation `greek_operation_rows('Sigma_sum')`** (`|K(op)| = 16`, distinct outputs `|I(p)| x |I(f)| = 12 x 16 = 192`, `|A(R)| = 16` attained pairs, impossible joint pairs `|N(R)| = 176`): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [0, 1]`, `M(x) in [15, 15]`, `D in [-14, -12]`. Sample `('sum', (2, 3, 5, 7), 3)` -> Obs 1 = `5`, Obs 2 = `6`.

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`GR-sigma`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 17` excluded (distinct from 7-bit complement `0x7F ^ 0x43 = 0x3C` = `'<'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 7` unresolved (`U in [0, 7]`, `U + E = 24 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 125$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 25 \hookrightarrow K'$; 12-bit vector `0x17B` (`128/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`; attribute `A2_EVEN_PARITY_INDEX` is `0` here and `1` at [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](../../CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md)) |

## 6. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 06 · Description](00_DESCRIPTION_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`LAT-S`](../08_PHYSICS/LAT_S_DOSSIER.md) (`s/S`, canonical section & prefix sum)
- **Companion Operations**: Bitwise Ones'-Complement ([`!`](../../OPERATORS/OP_09_BANG_NOT_COMPLEMENT_DOSSIER.md)), Sum ($\sum$, [`+`](../../OPERATORS/OP_03_PLUS_ADD_SUM_DOSSIER.md)), Hamming Weight ([Operator Symbology Atlas](../../OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md)); typed Greek operations: `sigma`, `Sigma_sum`
- **Primary Integer & Combinatorial Invariants**: Width-$w$ bitwise ones'-complement $(2^w - 1) \oplus x$, divisor sum $\sigma(n) = \sum_{d \mid n} d$, prime-subset sums $\Sigma_{\mathrm{sum}}$
- **Complementary & Kernel Invariants**: Hamming bit weight $\mathrm{wt}(x)$ satisfying $\mathrm{wt}(\sigma_w(x)) = w - \mathrm{wt}(x)$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `(-2, -1)` in `interaction_constitution:passive_storage_balance` ($|K| = 25$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 8$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:passive_storage_balance`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`GR-sigma`)**: What observable $O(\text{role}; x)$ and variation law does `GR-sigma` evaluate on `interaction_constitution:passive_storage_balance`, and how does its 7-bit mirror `0x7F ^ 0x43` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 8 - 1 = 7$ and $E(x; a) = |K| - |H(p)| = 25 - 8 = 17$, with $7 + 17 = 24 = M(x)$ (`7/24 + 17/24 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 150$ marginal grid combinations, $|A(R)| = 25$ occur, leaving **$|N(R)| = 125$** impossible joint output pairs.
- **Answer 3**: `GR-sigma` evaluates `O(sigma; x) = (15 ^ x, wt(x)); Planck-eliminated loop 15*sigma_SB*e^4*m_e*c = 16*pi^5*k_B^4*eps_0^2*R_inf` with variation law `Sigma_sum merges {2,5} and {7} (resolved by Pi_prod); 6-axis tomography pins 12-DoF (Sigma_xx, Sigma_vv) leaving 9-DoF Sigma_xv null`. Its 7-bit ASCII mirror is `0x7F ^ 0x43 = 0x3C` (`60` = `'<'`, `67 + 60 = 127`, bit weight `3 + 4 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 17`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [GR-08 (θ/Θ)](GR_08_THETA_DOSSIER.md) · **[Field 06 · Description](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [Field 06 Atlas](00_DESCRIPTION_ATLAS.md) →
<!-- COSMIC-NAV-BOTTOM -->
