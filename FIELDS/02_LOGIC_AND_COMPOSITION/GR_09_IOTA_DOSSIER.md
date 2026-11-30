# `GR-iota` (`ι / Ι`) — Bitmask Intersection, Kernel Fiber Inclusion & Incidence Weight

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 02 · Logic & Composition](README.md)** · ← [GR-07 (η/Η)](GR_07_ETA_DOSSIER.md) \| [Field 02 Atlas](00_LOGIC_AND_COMPOSITION_ATLAS.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`GR-iota`)**: Marks the split-exact kernel inclusion `iota : ker(q; s) -> K` injecting omitted kernel fibers back into the whole carrier without loss (`port_dual_transport`).
- **7-Bit Complement & Parity Geometry**: `0x39` ('9') $\oplus \mathtt{0x7F} = \mathtt{0x46}$ ('F'; `57 + 70 = 127`, bit-weights `4 + 3 = 7`) — distinct from carrier exclusion ($E = 48$).
- **Concrete Picture (`GR-iota` on `port dual transport`)**: Comparing two 4-bit masks `(x, y)` by intersection count `wt(x & y)` alone pools all `81` disjoint mask pairs `(x & y = 0)` together; adding union count `wt(x | y)` fixes Hamming distance `wt(x ^ y)` while leaving bit-slot permutation symmetry intact.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`GR-iota`** | Assigns Greek `iota` across domains without tracking its Unicode case-bit seam; records scalar port power `e * f` alone without separating reciprocal impedance scaling `(e/s, s*f)`. | Splits port power `e * f` into dual `(e/s, s*f)` (`U -> 0`); embeds kernel fibers explicitly as typed reversible coordinates in bijective data transformations and exact sequence splits. |

- **Minimal Executable Witness (`interaction_constitution:port_dual_transport`, $|K| = 75$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `(-2, 0, 1)` retains $|H(p)| = 27$ compatible candidates (`1` reference state + **$U = 26$ unresolved aliases**) and leaves **$E = 48$ excluded states** ($U + E = 26 + 48 = 74 = M(x)$), with **$|N(R)| = 390$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 26$ down to `0` (with an explicit datum anchor pinning surviving internal gauge fibers $|H(\Omega)| \in [1, 3]$) (`python3 methodologies/implicative_math_engine.py --lookup "GR-iota"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `(-2, 0, 1)` | `0` | `(-2, 0)` | **Reference State** ($x \in H(\Omega; x)$) |
| `(-2, 0, 2)` | `0` | `(-1, 0)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `(-2, -2, 1)` | `4` | `(-2, -2)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `(-2, -1, 1)` | `2` | `(-2, -1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`GR-iota`) |
|---|---|
| **Identifier & Notation** | `GR-iota` (ι / Ι) — **Bitmask Intersection, Kernel Fiber Inclusion & Incidence Weight** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x39` (`57`, `0b0111001`, 4-bit codeword `1001`) $\leftrightarrow$ `0x46` (`70` = `'F'`; `57 + 70 = 127`, bit weight `4 + 3 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:port_dual_transport` ($\lvert K \rvert = 75$, $\lvert H(p) \rvert \in [6, 27]$, $\lvert H(\Omega) \rvert \in [1, 3]$; anchor `(-2, 0, 1)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(x, y) in {0..15}^2 in op Iota_incidence (\|K\| = 256) & split-exact kernel inclusion iota` \| **Evaluation**: `O(Iota_incidence; x, y) = wt(x & y) paired with wt(x \| y); iota : ker(q; s) -> K` \| **Difference**: `wt(x ^ y) = wt(x \| y) - wt(x & y); S_4 bit-permutation symmetry leaves \|H(Omega)\| > 1 gauge orbits` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:port_dual_transport` into `7` primary classes ($\lvert H(p)\rvert \in [6, 27]$); typed Greek op(s): `Iota_incidence` ($\lvert K_{\mathrm{op}}\rvert=256$). A source embedding must intertwine observations and continuations; losslessness alone does not preserve a fixed Euclidean norm. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s('0') = (-2, 0, 1)$ ($q \circ s = \mathrm{id}$ across `7` classes of `interaction_constitution:port_dual_transport`); typed op anchor lift(s): `Iota_incidence` (`'0'` -> `(0, 0)`). |
| **Kernel Residual ($\ker(q; s)$)** | Kernel fiber $x - s(q(x)) \in \ker(q; s)$ ($U \in [5, 26]$ aliases, complementary reading `(-2, 0)`); Retain the actual role occurrence, units, source domain, script/case and any context branch; conventional uses are alternatives, not interchangeable laws. |
| **Annihilator ($C \cdot E = 0$) & Closure** | In `Iota_incidence` ($\lvert K\rvert=256$), $x \mathbin{\&} y$ selectively annihilates all non-overlapping bits in $x \oplus y$ ($\lvert H((0,0); p)\rvert = 81$ disjoint pairs $x \mathbin{\&} y = 0$); adjoining Observation 2 $\mathrm{wt}(x \cup y)$ refines the 81 disjoint pairs by union weight $\mathrm{wt}(x \cup y) \in \{0..4\}$, leaving non-overlapping bit-assignment symmetry orbits $\lvert H(\Omega)\rvert \in [1, 32]$. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$ + gauge anchor ($\lvert H(\Omega) \rvert \in [1, 3]$); aliases $U=26$, excluded $E=48$, $U+E=74$, forbidden joint pairs $\lvert N(R) \rvert = 390$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Bitwise intersection weight $\mathrm{wt}(x \mathbin{\&} y)$, poset incidence indicator $[k \mid n]$, binomial subset counts \| **Complementary**: Symmetric-difference non-overlap $x \oplus y$ where $\mathrm{wt}(x \cup y) - \mathrm{wt}(x \mathbin{\&} y) = \mathrm{wt}(x \oplus y)$ \| `python3 methodologies/implicative_math_engine.py --lookup "GR-iota"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 02 · Logic & Composition](00_LOGIC_AND_COMPOSITION_ATLAS.md)** ($\mathcal{E}_{\mathrm{log}}$ — Boolean Connectives, Overlap Pullbacks, Adjoint Modalities & Carrier-Relative Exclusion; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x2A` FRAME `'*'` (bits `{1:WHAT, 3:WHO, 5:HOW}`) $\leftrightarrow$ `0x55` LENS `'U'` (bits `{0:WHERE, 2:WHEN, 4:WHICH, 6:WHY}`), 7-bit complement shell `FRAME` (`'*' = 0x2A`, multiplicative/intersection frame) $\leftrightarrow$ `LENS` (`'U' = 0x55`, alternating parity mask `01010101`); co-hosted field peers: [`LAT-B`](LAT_B_DOSSIER.md), [`LAT-N`](LAT_N_DOSSIER.md), [`GR-gamma`](GR_03_GAMMA_DOSSIER.md), [`GR-delta`](GR_04_DELTA_DOSSIER.md), [`GR-eta`](GR_07_ETA_DOSSIER.md))
- **Family & Kind**: `iota` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `ι` (`U+03B9` = 953, 7-bit `0x39`), `Ι` (`U+0399` = 921, 7-bit `0x19`)
- **Case & Bitwise Arithmetic**: `ord('ι') - ord('Ι') = 953 - 921 = 32`, `ord('ι') ^ ord('Ι') = 32` (`0x20`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 953 = 128*7 + (25 ^ 32)` (`low7 = 0x39 = 0b0111001`, `syndrome = 6`, `codeword = 0x19`, `coset_leader = 0x20`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x39 = 0x46` (`70` = `'F'`, `0b1000110`, `cw = 0x66`, `syn = 6`, `leader = 0x20`; `57 + 70 = 127`, bit weight `4 + 3 = 7`)
- **Systems Role**: Pins shared bit positions via bitwise intersection x & y paired with union weight wt(x | y) and embeds the omitted kernel fiber ker(q; s) -> K in split-exact decompositions.
- **Constant & SI Bindings**: None directly bound in the coupled-constant or SI serialization tables.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: In `greek_operation_rows('Iota_incidence')` ($|K|=256$ pairs $(x, y) \in \{0..15\}^2$), the labeled intersection bitmask $I_{\mathrm{incidence}}(x,y) = x \mathbin{\&} y$ (Observation 1) pins the exact shared seats while pairing with union weight $\mathrm{wt}(x \cup y)$ (Observation 2). In the split-exact sequence $(K, q, s, \iota)$, $\iota : \ker(q; s) \hookrightarrow K$ is literally the inclusion of the omitted kernel fiber that $q$ forgets.
- **Co-Present Coordinates Across the Shared Scene**: In `Iota_incidence`, Observation 1 $x \mathbin{\&} y$ and Observation 2 $\mathrm{wt}(x \cup y)$ determine both symmetric-difference distance $\mathrm{wt}(x \oplus y) = \mathrm{wt}(x \cup y) - \mathrm{wt}(x \mathbin{\&} y)$ and double-overlap $\Gamma_{\mathrm{overlap}}(x,y) = 2\,\mathrm{wt}(x \mathbin{\&} y)$ ([`GR-gamma`](GR_03_GAMMA_DOSSIER.md)).
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x39 = 0x46` (`'F'`) satisfies `57 + 70 = 127` with bit weight `4 + 3 = 7`.
  - **Greek Unicode `Ο/Π` Block-Seam Duality (`GR-iota`)**: For `'ι' / 'Ι'` (`U+03B9 / U+0399`, decimal 953 and 921) on the pre-seam half `α..ο` (`U+0391..U+03BF`), bit 5 (`0x20`) of uppercase `'Ι'` (`0b1110011001`) is `0` (`921 & 32 = 0`), so `ord('ι') - ord('Ι') = ord('ι') ^ ord('Ι') = 32` (`0x20`) with zero carry (`2 * (921 & 32) = 0`) — whereas starting at `π / Π` (`U+03C0 / U+03A0`, shifted across the block where `U+03A2` was reserved for final `ς`), `lower - upper = 32` still holds while **`lower ^ upper = 96` (`0x60`)** because adding `32` carries from bit 5 into bit 6. Paired typed Greek operation(s): `Iota_incidence` (Regime G4 (`max |H(Omega)| > 1`), $\lvert K_{\mathrm{op}}\rvert=256$, $\lvert N(R)\rvert=32$).
  - **Selective-Null Matrix ($C \cdot E = 0$)**: In `Iota_incidence` ($|K|=256$), $x \mathbin{\&} y$ selectively annihilates all non-overlapping bits in $x \oplus y$ ($|H((0,0); p)| = 81$ disjoint pairs $x \mathbin{\&} y = 0$); adjoining Observation 2 $\mathrm{wt}(x \cup y)$ refines the 81 disjoint pairs by union weight $\mathrm{wt}(x \cup y) \in \{0..4\}$, leaving non-overlapping bit-assignment symmetry orbits $|H(\Omega)| \in [1, 32]$.

### Scientific Natures, Case Considerations & Common `LingCode` (`ι / Ι`)

- **Uppercase Scientific & Structural Nature**: Uppercase Iota `Ι` (`U+0399`, `G_U = 0x19`): `Iota_incidence` bitwise mask intersection/union operator and shared `[7,3,3]` `[7,4,3]` SIGNAL codeword `0x19`.
- **Lowercase Scientific & Local Nature**: Lowercase iota `ι` (`U+03B9`, `G_U = 0x39 = '9'`): canonical subspace/monomorphism inclusion $\iota : A \hookrightarrow X$, interior product $\iota_X \omega$, and port current scaling.
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](../07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: Case-invariant `[7,4,3]` center `0x19` (`Ι=0x19, s=0` in shared `[7,3,3]` core $\leftrightarrow$ `ι=0x39, s=6`), paired across `0x7F` with `'f'`/`Φ` (`0x66`); completes the `'1'..'9'` (`α..ι`) Greek-digit ASCII alignment.
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 02 · Logic & Composition](00_LOGIC_AND_COMPOSITION_ATLAS.md)**; equation scene(s): `interaction_constitution:port_dual_transport` ([Field 08 · Physics](../08_PHYSICS/00_PHYSICS_ATLAS.md)); typed operation(s): `Iota_incidence` ([Field 02 · Logic & Composition](00_LOGIC_AND_COMPOSITION_ATLAS.md)).

## 4. Typed Greek Operation Witness & Null-Place Regime (`Iota_incidence`)

- **Null-Place Regime (`Iota_incidence`)**: **Regime G4 (`max |H(Omega)| > 1`) — Non-Singleton Symmetry / Torsion Fiber (`phi`, `lambda`, `nu_p`, `rho`, `Iota_incidence`, `Gamma_overlap`, `Eta_unit`)**. Joint `(Obs 1, Obs 2)` invariants intentionally quotient out a finite symmetry or non-divisibility fiber (`S_4` bit-position permutations in `Iota_incidence` / `Gamma_overlap`, `k nmid L` zero-gated pairs in `phi`, `nu_p(n) = 0` prime independence in `nu_p`, or `r = 0` zero-absorber in `rho`).
- **Exact Mathematical Action (`|K(op)| = 256`)**: On Ordered $4$-bit mask pairs $(x, y) \in \{0..15\}^2$ ($\lvert K_{\mathrm{op}}\rvert = 256$), Observation 1 evaluates Bitwise intersection mask $x \mathbin{\&} y$ ($\lvert H(p)\rvert \in [1, 81]$, $U \in [0, 80]$) and Observation 2 evaluates Bitwise union population $\mathrm{wt}(x \cup y)$ ($\lvert H(f)\rvert \in [1, 108]$, joint horizon $\lvert H(\Omega)\rvert \in [1, 32]$, $\lvert N(R)\rvert = 32$ impossible joint pairs ($16 \times 5 = 80$ grid vs. $48$ attained)). Fixing overlap mask $x \mathbin{\&} y = 0$ pools all $3^4 = 81$ disjoint pairs ($U = 80$); adjoining union population $\mathrm{wt}(x \cup y)$ determines Hamming distance $\mathrm{wt}(x \oplus y) = \mathrm{wt}(x \cup y) - \mathrm{wt}(x \mathbin{\&} y)$ while leaving non-overlapping bit-assignment symmetry orbits $\lvert H(\Omega)\rvert \in [1, 32]$.

| Operation Input ($x \in K_{\mathrm{op}}$) | Primary Reading (Obs 1) | Complementary Reading (Obs 2) | Classification |
|---|---|---|---|
| `(0, 0)` | `0` | `0` | **Reference State** ($x \in H(\Omega; x)$) |
| `(0, 1)` | `0` | `1` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, distinct Obs 2) |
| `(1, 1)` | `1` | `1` | **Excluded State** ($y \in K_{\mathrm{op}} \setminus H(x; p)$: ruled out by Obs 1) |
| `(2, 2)` | `2` | `1` | **Excluded State** ($y \in K_{\mathrm{op}} \setminus H(x; p)$: ruled out by Obs 1) |

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:port_dual_transport`, $|K| = 75$)**: Evaluating Observation 1 at anchor `(-2, 0, 1)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 27 - 1 = 26$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 48$ states ($M(x) = 74$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -21$ across $[-63, -21]$):

$$U(x; a) + E(x; a) = 26 + 48 = 74 = M(x), \qquad \frac{26}{74} + \frac{48}{74} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype V (`max |H(Omega)| > 1`) — Intrinsic Gauge / Symmetry Nullspace Surviving Joint Observation**: At anchor `(-2, 0, 1)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 26, 0, 48)` (summing to `|K| = 75`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor); `|H(Omega)| in [1, 3]` (surviving internal gauge/symmetry nullspace). Bilinear port power `e * f` hides reciprocal transformer scaling `(e/s)*(s*f)` (`U in [5, 26]`), and at the zero-effort/zero-flow origin `(0, 0, s)` a 3-state turns-ratio gauge (`|H(Omega)| = 3`) survives joint observation. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `455` marginal output combinations, only `65` occur on valid states, leaving **`|N(R)| = 390` impossible joint pairs** (for instance `(0, (-2, -2)), (0, (-1, -4))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:port_dual_transport` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 390$ inadmissible `(Obs 1, Obs 2)` pairs (`455 - 65 = 390`). Minimal cross-boundary interaction requires `5` observation bit(s) ($U \in [5, 26]$) **first**, followed **next** by `2` external reference-pin bit(s) ($\lceil \log_2(3) \rceil = 2$) to select a unique representative inside the surviving symmetry fiber $\lvert H(\Omega)\rvert \in [1, 3]$.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:port_dual_transport` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:port_dual_transport`, Observation 1 fiber size reaches `|H(p)| <= 27` (with `U(x; a) = 26` here and `U <= 26` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates observation aliasing (`U = 0`), leaving an intrinsic symmetry/scale fiber `|H(Omega)|` in `[1, 3]` that requires a separate reference/gauge pin to select a single point.
- **Additional Domain Note**: Script-and-case scope guard for `GR-iota` (`'ι'` `U+03B9` vs. `'Ι'` `U+0399`): uppercase and lowercase Greek symbols carry distinct mathematical arities across `interaction_constitution:port_dual_transport` and must not be folded without an explicit `case_return` quotient.
- **Verified Equation Domains**:
  - **`interaction_constitution:port_dual_transport`** (`|K| = 75`, distinct outputs `|I(p)| x |I(f)| = 7 x 65 = 455`, `|A(R)| = 65` attained pairs, impossible joint pairs `|N(R)| = 390`): `|H(p)| in [6, 27]`, `|H(f)| in [1, 3]`, `|H(Omega)| in [1, 3]`, `U in [5, 26]`, `M(x) in [72, 74]`, `D in [-63, -21]`. Anchor `(-2, 0, 1)` -> Obs 1 = `0`, Obs 2 = `(-2, 0)` (`|H(p)| = 27`, `E = 48`, `|H(Omega)| = 1`, `U = 26`, `M(x) = 74`, `D = -21`).
  - **Typed Greek Operation `greek_operation_rows('Iota_incidence')`** (`|K(op)| = 256`, distinct outputs `|I(p)| x |I(f)| = 16 x 5 = 80`, `|A(R)| = 48` attained pairs, impossible joint pairs `|N(R)| = 32`): `|H(p)| in [1, 81]`, `|H(f)| in [1, 108]`, `|H(Omega)| in [1, 32]`, `U in [0, 80]`, `M(x) in [224, 255]`, `D in [-254, -94]`. Sample `(0, 0)` -> Obs 1 = `0`, Obs 2 = `0`.

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`GR-iota`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 48` excluded (distinct from 7-bit complement `0x7F ^ 0x39 = 0x46` = `'F'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 26` unresolved (`U in [5, 26]`, `U + E = 74 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 390$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Obs 2 resolves `U -> 0`, leaving **Internal Gauge Nullspace** $\lvert H(\Omega)\rvert \in [1, 3]$ requiring an external datum pin |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 75 \hookrightarrow K'$; 12-bit vector `0x17A` (`64/4096` closures, key `A1_PRINTABLE_MIRROR`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`; attribute `A0_SINGLETON_JOINT` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 6. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 02 · Logic & Composition](00_LOGIC_AND_COMPOSITION_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`LAT-I`](../01_RELATIONS/LAT_I_DOSSIER.md) (`i/I`, identity & instance) and [`LAT-J`](../01_RELATIONS/LAT_J_DOSSIER.md) (`j/J`, relational join)
- **Companion Operations**: Set Intersection ([`&`](../../OPERATORS/OP_06_AMPERSAND_BIT_AND_OVERLAP_DOSSIER.md)), Fiber Inclusion ($\iota$), Direct-Sum Inclusion ([Operator Symbology Atlas](../../OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md)); typed Greek operations: `Iota_incidence`
- **Primary Integer & Combinatorial Invariants**: Bitwise intersection weight $\mathrm{wt}(x \mathbin{\&} y)$, poset incidence indicator $[k \mid n]$, binomial subset counts
- **Complementary & Kernel Invariants**: Symmetric-difference non-overlap $x \oplus y$ where $\mathrm{wt}(x \cup y) - \mathrm{wt}(x \mathbin{\&} y) = \mathrm{wt}(x \oplus y)$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `(-2, 0, 1)` in `interaction_constitution:port_dual_transport` ($|K| = 75$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 27$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:port_dual_transport`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`GR-iota`)**: What observable $O(\text{role}; x)$ and variation law does `GR-iota` evaluate on `interaction_constitution:port_dual_transport`, and how does its 7-bit mirror `0x7F ^ 0x39` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 27 - 1 = 26$ and $E(x; a) = |K| - |H(p)| = 75 - 27 = 48$, with $26 + 48 = 74 = M(x)$ (`26/74 + 48/74 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 455$ marginal grid combinations, $|A(R)| = 65$ occur, leaving **$|N(R)| = 390$** impossible joint output pairs.
- **Answer 3**: `GR-iota` evaluates `O(Iota_incidence; x, y) = wt(x & y) paired with wt(x | y); iota : ker(q; s) -> K` with variation law `wt(x ^ y) = wt(x | y) - wt(x & y); S_4 bit-permutation symmetry leaves |H(Omega)| > 1 gauge orbits`. Its 7-bit ASCII mirror is `0x7F ^ 0x39 = 0x46` (`70` = `'F'`, `57 + 70 = 127`, bit weight `4 + 3 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 48`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [GR-07 (η/Η)](GR_07_ETA_DOSSIER.md) · **[Field 02 · Logic & Composition](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [Field 02 Atlas](00_LOGIC_AND_COMPOSITION_ATLAS.md) →
<!-- COSMIC-NAV-BOTTOM -->
