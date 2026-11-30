# `LAT-D` (`d / D`) — Directed Difference, Divisor Lattice & Signed Contrast

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 05 · Notation](README.md)** · ← [Field 05 Atlas](00_NOTATION_ATLAS.md) \| [LAT-M (m/M)](LAT_M_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`LAT-D`)**: Upright differential operator `d`, italic step variable `d`, and the suffix-minus-prefix cut `D(h) = 2A(h) - N` share the same letter family (`'D' ^ ';' = 0x7F`, `68 ^ 59 = 127`) yet occupy incompatible quotient roles separating reversible differences from boundary drains.
- **7-Bit Complement & Parity Geometry**: `0x64` ('d') $\oplus \mathtt{0x7F} = \mathtt{0x1B}$ (ESC; `100 + 27 = 127`, bit-weights `3 + 4 = 7`) — distinct from carrier exclusion ($E = 34$).
- **Concrete Picture (`LAT-D` on `power preserving interconnection`)**: Like an ideal gyroscope or lossless magnetic coupling `J_k y = (-k*y2, k*y1)`, perpendicular circulation spins the state around constant-norm circles `y1^2 + y2^2 = const` (`y . J_k y = 0`), hiding both rotation speed `k` and phase quadrant until velocity is read.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`LAT-D`** | Treats `d / D` as an unanchored variable label independent of its ASCII parity seat; reads zero net absorbed power while omitting lossless skew-symmetric state circulation. | Pairs conserved norm `\|y\|^2` with skew-symmetric velocity `(-k*y_2, k*y_1)` (`U -> 0`); disambiguates total differentials `dx`, finite differences `Delta x`, and divisor indices sharing `'d'` in symbolic differentiation and computer algebra parsers. |

- **Minimal Executable Witness (`interaction_constitution:power_preserving_interconnection`, $|K| = 50$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `((-2, -1), 1)` retains $|H(p)| = 16$ compatible candidates (`1` reference state + **$U = 15$ unresolved aliases**) and leaves **$E = 34$ excluded states** ($U + E = 15 + 34 = 49 = M(x)$), with **$|N(R)| = 197$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 15$ down to `0` (with an explicit datum anchor pinning surviving internal gauge fibers $|H(\Omega)| \in [1, 2]$) (`python3 methodologies/implicative_math_engine.py --lookup "LAT-D"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `((-2, -1), 1)` | `5` | `(1, -2)` | **Reference State** ($x \in H(\Omega; x)$) |
| `((-2, -1), 2)` | `5` | `(2, -4)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `((-2, -2), 1)` | `8` | `(2, -2)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `((-2, 0), 1)` | `4` | `(0, -2)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`LAT-D`) |
|---|---|
| **Identifier & Notation** | `LAT-D` (d / D) — **Directed Difference, Divisor Lattice & Signed Contrast** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x64` (`100`, `0b1100100`, 4-bit codeword `0011`) $\leftrightarrow$ `0x1B` (`27` = `0x1B (ESC)`; `100 + 27 = 127`, bit weight `3 + 4 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:power_preserving_interconnection` ($\lvert K \rvert = 50$, $\lvert H(p) \rvert \in [2, 16]$, $\lvert H(\Omega) \rvert \in [1, 2]$; anchor `((-2, -1), 1)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(y1, y2, k) in {-2..2}^2 x {1, 2} (\|K\| = 50)` \| **Evaluation**: `O(D; y1, y2, k) = y1^2 + y2^2 (norm/drain invariant orthogonal to gyroscopic J_k y)` \| **Difference**: `y^T (J_k y) = y1*(-k*y2) + y2*(k*y1) = 0 (lossless skew-circulation nulling radial drain)` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:power_preserving_interconnection` into `6` primary classes ($\lvert H(p)\rvert \in [2, 16]$). Use incidence D and the declared inward/outward orientation to compute balance. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s('5') = ((-2, -1), 1)$ ($q \circ s = \mathrm{id}$ across `6` classes of `interaction_constitution:power_preserving_interconnection`). |
| **Kernel Residual ($\ker(q; s)$)** | Kernel fiber $x - s(q(x)) \in \ker(q; s)$ ($U \in [0, 15]$ aliases, complementary reading `(1, -2)`); Kernel circulation and boundary throughflow survive a zero divergence. |
| **Annihilator ($C \cdot E = 0$) & Closure** | In `power_preserving_interconnection`, the energy-balance dot product $y^T (J_k y) = 0$ applies the annihilator covector $C_y = y^T$ to the skew-interconnection vector $B_k = J_k y$ ($C_y B_k = 0$), annihilating all orthogonal rotational velocity components until Observation 2 $(-k y(2), k y(1))$ is retained. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (adjoin Obs 2 to set $U = 0$ + gauge anchor ($\lvert H(\Omega) \rvert \in [1, 2]$); aliases $U=15$, excluded $E=34$, $U+E=49$, forbidden joint pairs $\lvert N(R) \rvert = 197$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Signed contrast sequence $D(h)$, lower-triangular divisibility incidence $D(n,k) = [k \mid n]$, divisor count $d(n)$ \| **Complementary**: Möbius inverse matrix $D^{-1}(n,k) = \mu(n/k)[k \mid n]$, non-divisor complement $n - d(n)$ \| `python3 methodologies/implicative_math_engine.py --lookup "LAT-D"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 05 · Notation](00_NOTATION_ATLAS.md)** ($\mathcal{E}_{\mathrm{not}}$ — 2D Spatial Grammar, SI/ISO Case-Space Metrology (`ms/Ms/m s`), `MathClass-15`, MathML3 & UTF-8 Seams; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x61` FORM `'a'` / `Ρ` (bits `{0:WHERE, 5:HOW, 6:WHY}`) $\leftrightarrow$ `0x1E` METHOD `Ξ` (bits `{1:WHAT, 2:WHEN, 3:WHO, 4:WHICH}`), 7-bit complement shell `FORM` (`'a' = 0x61`, shared Latin/Greek case-invariant center) $\leftrightarrow$ `METHOD` (`0x1E = Ξ = '!' ^ '?'`, silent terminal punctuation codeword); co-hosted field peers: [`LAT-M`](LAT_M_DOSSIER.md), [`LAT-V`](LAT_V_DOSSIER.md), [`GR-omicron`](GR_15_OMICRON_DOSSIER.md), [`VAR-epsilon`](VAR_TECHNICAL_BRANCHES_DOSSIER.md))
- **Family & Kind**: `D` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `d` (`U+0064` = 100, 7-bit `0x64`), `D` (`U+0044` = 68, 7-bit `0x44`)
- **Case & Bitwise Arithmetic**: `ord('d') - ord('D') = 100 - 68 = 32`, `ord('d') ^ ord('D') = 32` (`0x20`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 100 = 128*0 + (102 ^ 2)` (`low7 = 0x64 = 0b1100100`, `syndrome = 2`, `codeword = 0x66`, `coset_leader = 0x02`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x64 = 0x1B` (`27` = `0x1B (ESC)`, `0b0011011`, `cw = 0x19`, `syn = 2`, `leader = 0x02`; `100 + 27 = 127`, bit weight `3 + 4 = 7`)
- **Systems Role**: Evaluates finite coboundary differences, signed cut contrasts, and power-preserving gyroscopic norms while indexing divisor incidence matrices and hexadecimal digit 13 ('D' ^ ';' = 0x7F).
- **Constant & SI Bindings**: Coupled-constant slots: `none`; Physical constant serializations: `K_cd=683 lm W^-1 (exact)`.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: In `power_preserving_interconnection` ($|K|=50$ states $(y, k)$ with $y = (y(1), y(2)) \in \{-2..2\}^2, k \in \{1,2\}$), the quadratic norm reading $y(1)^2 + y(2)^2$ (Observation 1) preserves energy precisely because the skew-symmetric gyroscopic circulation $J_k y = (-k y(2), k y(1))$ satisfies $y \cdot J_k y = 0$ identically as a lossless orthogonal flow.
- **Co-Present Coordinates Across the Shared Scene**: And in the signed cut profile $D(h) = \sum_{r \ge m-h} \nu(r) - \sum_{r < m-h} \nu(r)$, prefix-complement subtraction enables two-step histogram recovery $D(h) - D(h-1) = 2\,\nu(m-h)$.
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x64 = 0x1B` (`0x1B (ESC)`) satisfies `100 + 27 = 127` with bit weight `3 + 4 = 7`.
  - **Bitwise Upper-Mirror & Case-Bit Duality (`LAT-D`)**: Complementing uppercase `'D'` (`0x44` = 68) across the 7-bit wall gives `0x7F ^ ord('D') = 0x3B` (`';'`, decimal 59; `68 + 59 = 127`) — statement separator `;` (`0x3B`), pairing directed difference `'D'` with sequential parameter staging. Meanwhile, because bit 5 (`0x20` = 32) of `'D'` (`0b1000100`) is `0` (`68 & 32 = 0`), the exact carry decomposition $\mathrm{upper} + 32 = (\mathrm{upper} \oplus 32) + 2(\mathrm{upper} \mathbin{\&} 32)$ has vanishing carry, forcing integer subtraction and bitwise XOR to coincide: `ord('d') - ord('D') = ord('d') ^ ord('D') = 32` (`0x20`).
  - **Selective-Null Matrix ($C \cdot E = 0$)**: In `power_preserving_interconnection`, the energy-balance dot product $y^T (J_k y) = 0$ applies the annihilator covector $C_y = y^T$ to the skew-interconnection vector $B_k = J_k y$ ($C_y B_k = 0$), annihilating all orthogonal rotational velocity components until Observation 2 $(-k y(2), k y(1))$ is retained.

### Scientific Natures, Case Considerations & Common `LingCode` (`d / D`)

- **Uppercase Scientific & Structural Nature**: Electric displacement $\mathbf{D}$, spatial rendering dimension $D = 3$ (chart-specific coordinate), diffusion tensor $D$, and differential operator $D$.
- **Lowercase Scientific & Local Nature**: Discrete Hamming minimum distance $d = 3$ (basis-independent invariant), upright differential $\mathrm{d}x$ (`ISO 80000-2`), divisor $d \mid n$, and step offset $d$.
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](../07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: `'D'=0x44 (s=3, c=0x40)` vs. `'d'=0x64 (s=5, c=0x74)`: `LingCode` strictly separates basis-independent minimum distance `d` from ambient chart dimension $D = \Phi_6 - \Phi_2$; in `G_U`, `0x44 = 'D'` is the 7-bit twin of Greek `τ` (`U+03C4`) and transport delta `0x34 ^ 0x70 = 0x44`.
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 05 · Notation](00_NOTATION_ATLAS.md)**; equation scene(s): `interaction_constitution:power_preserving_interconnection` ([Field 08 · Physics](../08_PHYSICS/00_PHYSICS_ATLAS.md)).

## 4. Ambiguity Resolution, Boundary Cases & Scope Limits

- **Distinguishability Partition (`interaction_constitution:power_preserving_interconnection`, $|K| = 50$)**: Evaluating Observation 1 at anchor `((-2, -1), 1)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 16 - 1 = 15$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 34$ states ($M(x) = 49$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -18$ across $[-46, -18]$):

$$U(x; a) + E(x; a) = 15 + 34 = 49 = M(x), \qquad \frac{15}{49} + \frac{34}{49} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype V (`max |H(Omega)| > 1`) — Intrinsic Gauge / Symmetry Nullspace Surviving Joint Observation**: At anchor `((-2, -1), 1)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 15, 0, 34)` (summing to `|K| = 50`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor); `U_min = 0 < U_max = 15` (mixed regular/singular rank-drop seam across `K`); `|H(Omega)| in [1, 2]` (surviving internal gauge/symmetry nullspace). Skew-symmetric gyrator/interconnection couplings conserve net port sum `e.f = 0` across `U <= 15` internal circulation states, retaining a 2-state orientation symmetry (`|H(Omega)| in [1, 2]`) on degenerate zero-transfer loci. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: Neither observation alone determines the other; only their joint intersection $H(x; \{0\}) \cap H(x; \{1\})$ closes ambiguity. Out of `246` marginal output combinations, only `49` occur on valid states, leaving **`|N(R)| = 197` impossible joint pairs** (for instance `(5, (2, -2)), (5, (4, -4))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:power_preserving_interconnection` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 197$ inadmissible `(Obs 1, Obs 2)` pairs (`246 - 49 = 197`). Minimal cross-boundary interaction requires `4` observation bit(s) ($U \in [0, 15]$) **first**, followed **next** by `1` external reference-pin bit(s) ($\lceil \log_2(2) \rceil = 1$) to select a unique representative inside the surviving symmetry fiber $\lvert H(\Omega)\rvert \in [1, 2]$.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:power_preserving_interconnection` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:power_preserving_interconnection`, Observation 1 fiber size reaches `|H(p)| <= 16` (with `U(x; a) = 15` here and `U <= 15` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates observation aliasing (`U = 0`), leaving an intrinsic symmetry/scale fiber `|H(Omega)|` in `[1, 2]` that requires a separate reference/gauge pin to select a single point.
- **Additional Domain Note**: Case-scope guard for `LAT-D` (`'d'` vs. `'D'`): case-insensitive folding merges upper-level operator or matrix symbols (`'D'`) with lower-level scalar parameters (`'d'`), so `'d'` and `'D'` remain distinct tokens unless explicitly quotiented on `interaction_constitution:power_preserving_interconnection`.
- **Verified Equation Domains**:
  - **`interaction_constitution:power_preserving_interconnection`** (`|K| = 50`, distinct outputs `|I(p)| x |I(f)| = 6 x 41 = 246`, `|A(R)| = 49` attained pairs, impossible joint pairs `|N(R)| = 197`): `|H(p)| in [2, 16]`, `|H(f)| in [1, 2]`, `|H(Omega)| in [1, 2]`, `U in [0, 15]`, `M(x) in [48, 49]`, `D in [-46, -18]`. Anchor `((-2, -1), 1)` -> Obs 1 = `5`, Obs 2 = `(1, -2)` (`|H(p)| = 16`, `E = 34`, `|H(Omega)| = 1`, `U = 15`, `M(x) = 49`, `D = -18`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`LAT-D`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 34` excluded (distinct from 7-bit complement `0x7F ^ 0x64 = 0x1B` = `0x1B (ESC)`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 15` unresolved (`U in [0, 15]`, `U + E = 49 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 197$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Obs 2 resolves `U -> 0`, leaving **Internal Gauge Nullspace** $\lvert H(\Omega)\rvert \in [1, 2]$ requiring an external datum pin |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 50 \hookrightarrow K'$; 12-bit vector `0x878` (`32/4096` closures, key `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A11_STAIRCASE_OR_SLICE_INVARIANT`; attribute `A0_SINGLETON_JOINT` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 5. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 05 · Notation](00_NOTATION_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`GR-delta`](../02_LOGIC_AND_COMPOSITION/GR_04_DELTA_DOSSIER.md) ($\delta/\Delta$, directed difference & cycle coboundary)
- **Companion Operations**: Subtraction ([`-`](../../OPERATORS/OP_02_MINUS_SUB_DIFF_DOSSIER.md)), Set Difference, Derivative & Gradient, Finite Difference, Boundary ([Operator Symbology Atlas](../../OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))
- **Primary Integer & Combinatorial Invariants**: Signed contrast sequence $D(h)$, lower-triangular divisibility incidence $D(n,k) = [k \mid n]$, divisor count $d(n)$
- **Complementary & Kernel Invariants**: Möbius inverse matrix $D^{-1}(n,k) = \mu(n/k)[k \mid n]$, non-divisor complement $n - d(n)$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `((-2, -1), 1)` in `interaction_constitution:power_preserving_interconnection` ($|K| = 50$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 16$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:power_preserving_interconnection`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`LAT-D`)**: What observable $O(\text{role}; x)$ and variation law does `LAT-D` evaluate on `interaction_constitution:power_preserving_interconnection`, and how does its 7-bit mirror `0x7F ^ 0x64` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 16 - 1 = 15$ and $E(x; a) = |K| - |H(p)| = 50 - 16 = 34$, with $15 + 34 = 49 = M(x)$ (`15/49 + 34/49 = 1`).
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 246$ marginal grid combinations, $|A(R)| = 49$ occur, leaving **$|N(R)| = 197$** impossible joint output pairs.
- **Answer 3**: `LAT-D` evaluates `O(D; y1, y2, k) = y1^2 + y2^2 (norm/drain invariant orthogonal to gyroscopic J_k y)` with variation law `y^T (J_k y) = y1*(-k*y2) + y2*(k*y1) = 0 (lossless skew-circulation nulling radial drain)`. Its 7-bit ASCII mirror is `0x7F ^ 0x64 = 0x1B` (`27` = `0x1B (ESC)`, `100 + 27 = 127`, bit weight `3 + 4 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 34`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Field 05 Atlas](00_NOTATION_ATLAS.md) · **[Field 05 · Notation](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [LAT-M (m/M)](LAT_M_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
