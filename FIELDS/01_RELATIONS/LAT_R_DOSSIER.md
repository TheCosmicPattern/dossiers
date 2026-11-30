# `LAT-R` (`r / R`) — Euclidean Remainder, Section Residual & Telescoping Return

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 01 · Relations](README.md)** · ← [LAT-O (o/O)](LAT_O_DOSSIER.md) \| [LAT-Y (y/Y)](LAT_Y_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Misunderstanding Addressed, Intuition & Concrete Witness

- **Misunderstanding Addressed:** Treating a direct endpoint difference $s(2) - s(0)$ as if it captured intermediate waypoint states, or discarding the remainder $r = x - s(q(x))$ after quotienting.
- **Space Bridged:** Between a coarse 2-step endpoint increment $(s_2 - s_0)$ and the full composed path $(s_2 - s_1, s_1 - s_0)$ via the noncommuting Duhamel zipper $R_{u \gg v} = R_v D_u + S_v R_u$.
- **Concrete Picture (`5-Step Relay` & `3-Station Drift`):** In the 5-step return relay `(0,0)->(0,1)->(1,1)->(1,2)->(2,0)`, neither forward yield `a` nor return `b` alone pins step `k`, yet their intersection $H_a \cap H_b$ locks every step uniquely. Across three sensor stations $s_0, s_1, s_2$, subtracting $(s_2 - s_1) + (s_1 - s_0) = s_2 - s_0$ cancels intermediate drift $s_1$ (`U = 1` alias between direct and split routes) until the midpoint is retained.
- **Reason:** Composing two stages `u >> v` transports the first stage's residual `R_1` forward through `S_2 R_1` (`R_21 = R_2 D_1 + S_2 R_1`); endpoint equality `D_2 D_1 - S_2 S_1 = 0` can hide nonzero interior discrepancy.
- **Failing Twin:** Reading only `(s_2 - s_0)` on `section_independent_calibration` (`|K|=32`) or `nonlinear_feedforward_composes` (`|K|=30`) merges `'direct'` and `'split'` routes (`U = 1`).
- **7-Bit Complement & Parity Geometry:** `0x72` (`'r'`) $\oplus \mathtt{0x7F} = \mathtt{0x0D}$ (`CR`; `114 + 13 = 127`, bit-weights `4 + 3 = 7`) — fixed-width bitwise duality, distinct from carrier exclusion ($E = 3$).

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`LAT-R`** | Treats `r / R` as an unanchored variable label independent of its ASCII parity seat; merges distinct state occurrences whenever their primary projected values coincide. | Tracks exact section residuals across composed transformations via the noncommuting Duhamel zipper `R_{u>>v} = R_v D_u + S_v R_u`. |

- **Minimal Executable Witness (`interaction_constitution:finite_return`, $|K| = 5$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `('return', 0, 0, 0)` retains $|H(p)| = 2$ compatible candidates (`1` reference state + **$U = 1$ unresolved aliases**) and leaves **$E = 3$ excluded states** ($U + E = 1 + 3 = 4 = M(x)$), with **$|N(R)| = 4$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 1$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "LAT-R"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('return', 0, 0, 0)` | `0` | `0` | **Reference State** ($x \in H(\Omega; x)$) |
| `('return', 1, 0, 1)` | `0` | `1` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('return', 2, 1, 1)` | `1` | `1` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('return', 4, 2, 0)` | `2` | `0` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`LAT-R`) |
|---|---|
| **Identifier & Notation** | `LAT-R` (r / R) — **Euclidean Remainder, Section Residual & Telescoping Return** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x72` (`114`, `0b1110010`, 4-bit codeword `0001`) $\leftrightarrow$ `0x0D` (`13` = `0x0D (CR)`; `114 + 13 = 127`, bit weight `4 + 3 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:finite_return` ($\lvert K \rvert = 5$, $\lvert H(p) \rvert \in [1, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('return', 0, 0, 0)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(k, a, b) in {(0,0,0),(1,0,1),(2,1,1),(3,1,2),(4,2,0)} & calibration (s0, s1, s2)` \| **Evaluation**: `O(R; k, a, b) = b (phase-shifted return coordinate); r(x; s) = x - s(q(x))` \| **Difference**: `Telescoping (s2 - s1) + (s1 - s0) = s2 - s0 cancels intermediate datum s1; H_a intersect H_b = {k}` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:finite_return` into `3` primary classes ($\lvert H(p)\rvert \in [1, 2]$). Voltage, magnetic acquisition and shared calibration return the required continued targets through their exact nonlinear increments. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s('0') = ('return', 0, 0, 0)$ ($q \circ s = \mathrm{id}$ across `3` classes of `interaction_constitution:finite_return`). |
| **Kernel Residual ($\ker(q; s)$)** | On `finite_return`, the paired yield `a` dropped by reading `b` alone (`U in [0, 1]` aliases); on `section_independent_calibration`, the intermediate datum `s(1)` cancelled by `s(2) - s(0)`; on `nonlinear_feedforward_composes`, the intermediate split waypoint. |
| **Annihilator ($C \cdot E = 0$) & Closure** | In `section_independent_calibration` ($\lvert K\rvert=32$), the outer calibration difference $\Delta(s(0), s(2)) = s(2) - s(0)$ (Observation 1) applies the telescoping annihilator $C_{\mathrm{telescope}} = \begin{pmatrix} I & I \end{pmatrix}$ to the intermediate reference section $s(1)$ in $(\Delta(s(0), s(1)), \Delta(s(1), s(2)))$, annihilating the middle reference offset across each 2-state calibration fiber. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (adjoin Obs 2 to set $U = 0$; aliases $U=1$, excluded $E=3$, $U+E=4$, forbidden joint pairs $\lvert N(R) \rvert = 4$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Modular remainder table $n \bmod k$, cumulative remainder sum $\sum_{k=1}^n (n \bmod k)$, squarefree radical $\mathrm{rad}(n)$ \| **Complementary**: Floor quotient $\lfloor n/k \rfloor$, complementary remainder $k - 1 - (n \bmod k)$ \| `python3 methodologies/implicative_math_engine.py --lookup "LAT-R"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 01 · Relations](00_RELATIONS_ATLAS.md)** ($\mathcal{E}_{\mathrm{rel}}$ — Relations, Incidence Cores, Joins, Elimination & Trajectory Return; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x52` STATE `'R'` (bits `{1:WHAT, 3:WHO, 6:WHY}`) $\leftrightarrow$ `0x2D` CAUSE `'-'` (bits `{0:WHERE, 2:WHEN, 4:WHICH, 5:HOW}`), 7-bit complement shell `STATE` (`'R' = 0x52`, shared `[7,3,3]` core) $\leftrightarrow$ `CAUSE` (`'-' = 0x2D`, shared `[7,3,3]` core); co-hosted field peers: [`LAT-I`](LAT_I_DOSSIER.md), [`LAT-J`](LAT_J_DOSSIER.md), [`LAT-K`](LAT_K_DOSSIER.md), [`LAT-O`](LAT_O_DOSSIER.md), [`LAT-Y`](LAT_Y_DOSSIER.md), [`GR-xi`](GR_14_XI_DOSSIER.md), [`GR-chi`](GR_22_CHI_DOSSIER.md))
- **Family & Kind**: `R` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `r` (`U+0072` = 114, 7-bit `0x72`), `R` (`U+0052` = 82, 7-bit `0x52`)
- **Case & Bitwise Arithmetic**: `ord('r') - ord('R') = 114 - 82 = 32`, `ord('r') ^ ord('R') = 32` (`0x20`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 114 = 128*0 + (82 ^ 32)` (`low7 = 0x72 = 0b1110010`, `syndrome = 6`, `codeword = 0x52`, `coset_leader = 0x20`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x72 = 0x0D` (`13` = `0x0D (CR)`, `0b0001101`, `cw = 0x2D`, `syn = 6`, `leader = 0x20`; `114 + 13 = 127`, bit weight `4 + 3 = 7`)
- **Systems Role**: Captures the section residual r(x; s) = x - s(q(x)) and telescoping calibration returns while binding Rydberg constant R_infty, molar gas constant R, and subtraction mirror ('R' ^ '-' = 0x7F).
- **Constant & SI Bindings**: Coupled-constant slots: `Rinfty, Rgas`; Physical constant serializations: `none`.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: `LAT-R` (Euclidean remainder & section residual) is routed across **3 checked scenes** (`finite_return`, `section_independent_calibration`, and `nonlinear_feedforward_composes`) and **2 constant bindings** (`Rinfty` in Coupled Constant Law 3 and `Rgas` in Coupled Constant Law 4). In `nonlinear_feedforward_composes` ($|K|=30$), the total endpoint increment $(\Delta \lambda, \Delta E)$ over a 2-step displacement $\Delta i \in \{-2, 2\}$ arises from the exact telescoping cancellation of the intermediate midpoint state $i + \Delta i / 2$ between the two half-steps.
- **Co-Present Coordinates Across the Shared Scene**: Because the direct endpoint reading $(\Delta \lambda, \Delta E)$ (Observation 1) collapses `'direct'` and `'split'` routes into a 2-element fiber ($|H| = 2, U = 1$), Observation 2 retains the intermediate split pair `(endpoint(start, step), endpoint(start+step, step))` alongside [`LAT-Y`](LAT_Y_DOSSIER.md) (phase-shifted yield) and [`GR-chi`](GR_22_CHI_DOSSIER.md).
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x72 = 0x0D` (`0x0D (CR)`) satisfies `114 + 13 = 127` with bit weight `4 + 3 = 7`.
  - **Bitwise Upper-Mirror & Case-Bit Duality (`LAT-R`)**: Complementing uppercase `'R'` (`0x52` = 82) across the 7-bit wall gives `0x7F ^ ord('R') = 0x2D` (`'-'`, decimal 45; `82 + 45 = 127`) — subtraction minus `-` (`0x2D`), pairing section residual `'R'` with $x - s(q(x))$ difference operator `'-'`. Meanwhile, because bit 5 (`0x20` = 32) of `'R'` (`0b1010010`) is `0` (`82 & 32 = 0`), the exact carry decomposition $\mathrm{upper} + 32 = (\mathrm{upper} \oplus 32) + 2(\mathrm{upper} \mathbin{\&} 32)$ has vanishing carry, forcing integer subtraction and bitwise XOR to coincide: `ord('r') - ord('R') = ord('r') ^ ord('R') = 32` (`0x20`).
  - **Selective-Null Matrix ($C \cdot E = 0$)**: In `section_independent_calibration` ($|K|=32$), the outer calibration difference $\Delta(s(0), s(2)) = s(2) - s(0)$ (Observation 1) applies the telescoping annihilator $C_{\mathrm{telescope}} = \begin{pmatrix} I & I \end{pmatrix}$ to the intermediate reference section $s(1)$ in $(\Delta(s(0), s(1)), \Delta(s(1), s(2)))$, annihilating the middle reference offset across each 2-state calibration fiber ($|H(p)| = 2, E = 30, U = 1, M(x) = 31$, closing to $|H(\Omega)| = 1, U = 0$ under Observation 2).

### Scientific Natures, Case Considerations & Common `LingCode` (`r / R`)

- **Uppercase Scientific & Structural Nature**: Molar gas constant $R = N_A k_B$, Rydberg constant $R_\infty$, electrical resistance $R$, curvature scalar $R$, relational substrate $R$, SI prefix ronna $\mathrm{R}$ (`10^{27}`), and codeword `'R' = 0x52`.
- **Lowercase Scientific & Local Nature**: Radial/ Euclidean remainder $r = bx - m g(x)$, parity redundancy $r = 3$, SI prefix ronto $\mathrm{r}$ (`10^{-27}`, $\Delta\exp = 54$), and unattained whole-facing relation `r` in `rX <-> xR`.
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](../07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: Case-invariant `[7,4,3]` center `0x52` (`'R'=0x52, s=0` in shared `[7,3,3]` core $\leftrightarrow$ `'r'=0x72, s=6`), paired with `'-'` (`0x2D`) via `'R' ^ '-' = 0x7F`; in purified `LingCode`, `rX <-> xR` serializes nonlocal `r` vs. retained local `R`.
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 01 · Relations](00_RELATIONS_ATLAS.md)**; equation scene(s): `interaction_constitution:finite_return` ([Field 01 · Relations](00_RELATIONS_ATLAS.md)), `magnetic:section_independent_calibration` ([Field 01 · Relations](00_RELATIONS_ATLAS.md)), `magnetic:nonlinear_feedforward_composes` ([Field 01 · Relations](00_RELATIONS_ATLAS.md)).

## 4. Ambiguity Resolution, Boundary Cases & Scope Limits

- **Distinguishability Partition (`interaction_constitution:finite_return`, $|K| = 5$)**: Evaluating Observation 1 at anchor `('return', 0, 0, 0)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 3$ states ($M(x) = 4$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -1$ across $[-3, -1]$):

$$U(x; a) + E(x; a) = 1 + 3 = 4 = M(x), \qquad \frac{1}{4} + \frac{3}{4} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `('return', 0, 0, 0)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 1, 1, 2)` (summing to `|K| = 5`) exhibits `U_min = 0 < U_max = 1` (mixed regular/singular rank-drop seam across `K`). Injective return steps already sit at `U = 0`, whereas modular wrap-around collisions (`U = 1` across `|N(R)| = 4` forbidden pairs) require the retained quotient step in Observation 2 to separate. Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`).
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: Neither observation alone determines the other; only their joint intersection $H(x; \{0\}) \cap H(x; \{1\})$ closes ambiguity. Out of `9` marginal output combinations, only `5` occur on valid states, leaving **`|N(R)| = 4` impossible joint pairs** (for instance `(0, 2), (1, 0)`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:finite_return` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 4$ inadmissible `(Obs 1, Obs 2)` pairs (`9 - 5 = 4`). Minimal cross-boundary interaction requires `1` bit(s) from Observation 2 ($\lceil \log_2(2) \rceil = 1$ across $U \in [0, 1]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:finite_return` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:finite_return`, Observation 1 fiber size reaches `|H(p)| <= 2` (with `U(x; a) = 1` here and `U <= 1` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:finite_return`).
- **Additional Domain Note**: Case-scope guard for `LAT-R` (`'r'` vs. `'R'`): case-insensitive folding merges upper-level operator or matrix symbols (`'R'`) with lower-level scalar parameters (`'r'`), so `'r'` and `'R'` remain distinct tokens unless explicitly quotiented on `interaction_constitution:finite_return`.
- **Verified Equation Domains**:
  - **`interaction_constitution:finite_return`** (`|K| = 5`, distinct outputs `|I(p)| x |I(f)| = 3 x 3 = 9`, `|A(R)| = 5` attained pairs, impossible joint pairs `|N(R)| = 4`): `|H(p)| in [1, 2]`, `|H(f)| in [1, 2]`, `|H(Omega)| in [1, 1]`, `U in [0, 1]`, `M(x) in [4, 4]`, `D in [-3, -1]`. Anchor `('return', 0, 0, 0)` -> Obs 1 = `0`, Obs 2 = `0` (`|H(p)| = 2`, `E = 3`, `|H(Omega)| = 1`, `U = 1`, `M(x) = 4`, `D = -1`).
  - **`magnetic:section_independent_calibration`** (`|K| = 32`, distinct outputs `|I(p)| x |I(f)| = 16 x 32 = 512`, `|A(R)| = 32` attained pairs, impossible joint pairs `|N(R)| = 480`): `|H(p)| in [2, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [1, 1]`, `M(x) in [31, 31]`, `D in [-28, -28]`. Anchor `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` -> Obs 1 = `(2, -10/3, -4/3, -2, -4, 0, 21)`, Obs 2 = `((1, -5/2, -1, -1, -2, 0, 21/2), (1, -5/6, -1/3, -1, -2, 0, 21/2))` (`|H(p)| = 2`, `E = 30`, `|H(Omega)| = 1`, `U = 1`, `M(x) = 31`, `D = -28`).
  - **`magnetic:nonlinear_feedforward_composes`** (`|K| = 30`, distinct outputs `|I(p)| x |I(f)| = 20 x 11 = 220`, `|A(R)| = 30` attained pairs, impossible joint pairs `|N(R)| = 190`): `|H(p)| in [1, 2]`, `|H(f)| in [1, 20]`, `|H(Omega)| in [1, 1]`, `U in [0, 1]`, `M(x) in [29, 29]`, `D in [-28, -26]`. Anchor `('direct', -2, -2)` -> Obs 1 = `(-58, 186)`, Obs 2 = `('direct',)` (`|H(p)| = 2`, `E = 28`, `|H(Omega)| = 1`, `U = 1`, `M(x) = 29`, `D = -26`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`LAT-R`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 3` excluded (distinct from 7-bit complement `0x7F ^ 0x72 = 0x0D` = `0x0D (CR)`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 1` unresolved (`U in [0, 1]`, `U + E = 4 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 4$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 5 \hookrightarrow K'$; 12-bit vector `0xC79` (`128/4096` closures, key `A0_SINGLETON_JOINT`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A10_MULTI_SCENE_ROLE`, `A11_STAIRCASE_OR_SLICE_INVARIANT`; attribute `A1_PRINTABLE_MIRROR` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 5. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 01 · Relations](00_RELATIONS_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`GR-rho`](../03_ARITHMETIC/GR_17_RHO_DOSSIER.md) ($\rho/\mathrm{P}$, modular residue `(b*r) % m` & Gram norm)
- **Companion Operations**: Remainder ($\mathrm{rem}$, [`%`](../../OPERATORS/OP_08_PERCENT_MOD_RESIDUE_DOSSIER.md)), Rank, Radical ($\mathrm{rad}$), Root, Rotation, Reflection, Section Residual ([R Dossier](../../R/R_DOSSIER.md))
- **Primary Integer & Combinatorial Invariants**: Modular remainder table $n \bmod k$, cumulative remainder sum $\sum_{k=1}^n (n \bmod k)$, squarefree radical $\mathrm{rad}(n)$
- **Complementary & Kernel Invariants**: Floor quotient $\lfloor n/k \rfloor$, complementary remainder $k - 1 - (n \bmod k)$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('return', 0, 0, 0)` in `interaction_constitution:finite_return` ($|K| = 5$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 2$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:finite_return`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`LAT-R`)**: What observable $O(\text{role}; x)$ and variation law does `LAT-R` evaluate on `interaction_constitution:finite_return`, and how does its 7-bit mirror `0x7F ^ 0x72` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ and $E(x; a) = |K| - |H(p)| = 5 - 2 = 3$, with $1 + 3 = 4 = M(x)$ (`1/4 + 3/4 = 1`).
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 9$ marginal grid combinations, $|A(R)| = 5$ occur, leaving **$|N(R)| = 4$** impossible joint output pairs.
- **Answer 3**: `LAT-R` evaluates `O(R; k, a, b) = b (phase-shifted return coordinate); r(x; s) = x - s(q(x))` with variation law `Telescoping (s2 - s1) + (s1 - s0) = s2 - s0 cancels intermediate datum s1; H_a intersect H_b = {k}`. Its 7-bit ASCII mirror is `0x7F ^ 0x72 = 0x0D` (`13` = `0x0D (CR)`, `114 + 13 = 127`, bit weight `4 + 3 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 3`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [LAT-O (o/O)](LAT_O_DOSSIER.md) · **[Field 01 · Relations](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [LAT-Y (y/Y)](LAT_Y_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
