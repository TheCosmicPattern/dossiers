# `GR-alpha` (`α / Α`) — Fine-Structure Coupling, Composition Ground Shift & Primitive Root

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 07 · Common LingCode](README.md)** · ← [LAT-X (x/X)](LAT_X_DOSSIER.md) \| [GR-20 (υ/Υ)](GR_20_UPSILON_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`GR-alpha`)**: Unifies fine-structure coupling `alpha` (`dependent_constants`), the Galois primitive root `alpha^3 = alpha + 1` in `GF(8)`, and positive composition shift `alpha_i = nu_i + 1`; lowercase and uppercase differ by `32` under both `-` and `^` (`U+03B1 - U+0391 = U+03B1 ^ U+0391 = 32`, matching `'a' ^ 'A' = 32`).
- **7-Bit Complement & Parity Geometry**: `0x31` ('1') $\oplus \mathtt{0x7F} = \mathtt{0x4E}$ ('N'; `49 + 78 = 127`, bit-weights `3 + 4 = 7`) — distinct from carrier exclusion ($E = 8$).
- **Concrete Picture (`GR-alpha` on `dependent constants`)**: Multiply vacuum permeability `mu0 = 2*alpha*h/(e^2*c)` by permittivity `eps0 = e^2/(2*alpha*h*c)`: the coupling factor `2*alpha*h/e^2` cancels out completely (`mu0*eps0 = 1/c^2`), hiding 8 combinations of `(alpha, h, e)` behind the same light speed `c` until `(alpha, mu0, eps0)` are read separately.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`GR-alpha`** | Assigns Greek `alpha` across domains without tracking its Unicode case-bit seam; fixes wave speed `c` alone without resolving how `(alpha, h, e)` partition vacuum impedance. | Connects dimensionless physical coupling ratios with primitive-element trace arithmetic in `GF(2^3)` cyclic error-control encoders. |

- **Minimal Executable Witness (`interaction_constitution:dependent_constants`, $|K| = 16$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `(1/137, 1, 1, 1)` retains $|H(p)| = 8$ compatible candidates (`1` reference state + **$U = 7$ unresolved aliases**) and leaves **$E = 8$ excluded states** ($U + E = 7 + 8 = 15 = M(x)$), with **$|N(R)| = 16$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 7$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "GR-alpha"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `(1/137, 1, 1, 1)` | `1` | `(1/137, 2/137, 137/2)` | **Reference State** ($x \in H(\Omega; x)$) |
| `(1/137, 1, 2, 1)` | `1` | `(1/137, 1/274, 274)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `(1/137, 1, 1, 2)` | `1/4` | `(1/137, 1/137, 137/4)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`GR-alpha`) |
|---|---|
| **Identifier & Notation** | `GR-alpha` (α / Α) — **Fine-Structure Coupling, Composition Ground Shift & Primitive Root** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x31` (`49`, `0b0110001`, 4-bit codeword `0011`) $\leftrightarrow$ `0x4E` (`78` = `'N'`; `49 + 78 = 127`, bit weight `3 + 4 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:dependent_constants` ($\lvert K \rvert = 16$, $\lvert H(p) \rvert \in [8, 8]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `(1/137, 1, 1, 1)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(alpha, h, e, c) in {1/137, 1/136} x {1, 2}^3 (\|K\| = 16)` \| **Evaluation**: `O(alpha) = (1/c^2, (alpha, mu0, eps0)) where mu0 = 2*alpha*h/(e^2*c), eps0 = e^2/(2*alpha*h*c)` \| **Difference**: `mu0 * eps0 = 1/c^2 cancels 2*alpha*h/e^2 identically (\|H(p)\| = 8, U = 7 -> \|H(Omega)\| = 1)` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:dependent_constants` into `2` primary classes ($\lvert H(p)\rvert \in [8, 8]$). Physical α=e²/(2ε0hc); distinguish generic α parameters from this calibrated dimensionless coupling. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s('1') = (1/137, 1, 1, 1)$ ($q \circ s = \mathrm{id}$ across `2` classes of `interaction_constitution:dependent_constants`). |
| **Kernel Residual ($\ker(q; s)$)** | Kernel fiber $x - s(q(x)) \in \ker(q; s)$ ($U \in [7, 7]$ aliases, complementary reading `(1/137, 2/137, 137/2)`); Retain the actual role occurrence, units, source domain, script/case and any context branch; conventional uses are alternatives, not interchangeable laws. |
| **Annihilator ($C \cdot E = 0$) & Closure** | In logarithmic constant coordinates $(\delta \ln \alpha, \delta \ln h, \delta \ln e, \delta \ln c)^T$, the wave-speed reading $\delta \ln(\mu_0 \varepsilon_0) = -2\,\delta \ln c$ applies $C_{\mathrm{wave}} = \begin{pmatrix} 0 & 0 & 0 & -2 \end{pmatrix}$, selectively annihilating the entire 3D electromagnetic coupling subspace $B = \mathrm{span}(e_\alpha, e_h, e_e)$ ($C B = 0$). \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=7$, excluded $E=8$, $U+E=15$, forbidden joint pairs $\lvert N(R) \rvert = 16$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Fine-structure coupling constant $\alpha \approx 1/137.036$, positive compositions $\alpha$ prior to unit ground shift $\nu = \alpha - 1$ \| **Complementary**: Weak compositions $\nu = \alpha - 1$ where zero parts $\nu(r) = 0$ emerge from $\alpha_r = 1$ \| `python3 methodologies/implicative_math_engine.py --lookup "GR-alpha"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 07 · Common LingCode](00_COMMON_LINGCODE_ATLAS.md)** ($\mathcal{E}_{\mathrm{lico}}$ — Common `LingCode`: Dual-Alphabet Scientific Natures, Case-Seam Calibration & Continuous Readhead Algebra; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x07` IMPULSE `η` / `χ`-center (bits `{0:WHERE, 1:WHAT, 2:WHEN}`) $\leftrightarrow$ `0x78` HORIZON `'x'` (bits `{3:WHO, 4:WHICH, 5:HOW, 6:WHY}`), 7-bit complement shell `IMPULSE` (`0x07 = 0b0000111`, `{WHERE, WHAT, WHEN}` / `in` parity-zero closure) $\leftrightarrow$ `HORIZON` (`'x' = 0x78 = 0b1111000`, `{WHO, WHICH, HOW, WHY}` / `xR` locus); co-hosted field peers: [`LAT-A`](LAT_A_DOSSIER.md), [`LAT-X`](LAT_X_DOSSIER.md), [`GR-upsilon`](GR_20_UPSILON_DOSSIER.md))
- **Family & Kind**: `alpha` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `α` (`U+03B1` = 945, 7-bit `0x31`), `Α` (`U+0391` = 913, 7-bit `0x11`)
- **Case & Bitwise Arithmetic**: `ord('α') - ord('Α') = 945 - 913 = 32`, `ord('α') ^ ord('Α') = 32` (`0x20`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 945 = 128*7 + (51 ^ 2)` (`low7 = 0x31 = 0b0110001`, `syndrome = 2`, `codeword = 0x33`, `coset_leader = 0x02`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x31 = 0x4E` (`78` = `'N'`, `0b1001110`, `cw = 0x4C`, `syn = 2`, `leader = 0x02`; `49 + 78 = 127`, bit weight `3 + 4 = 7`)
- **Systems Role**: Couples electromagnetic constants in vacuum wave-speed cancellation mu_0 eps_0 = 1/c^2 while shifting positive compositions to weak compositions nu = alpha - 1 and generating GF(2^3).
- **Constant & SI Bindings**: Coupled-constant slots: `alpha`; Physical constant serializations: `alpha=7.2973525643e-3 1 (est)`.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: In `dependent_constants` ($|K|=16$ states $(\alpha, h, e, c)$ with $\alpha \in \{1/137, 1/136\}$ and $h, e, c \in \{1, 2\}$), the wave-speed invariant $\mu_0 \varepsilon_0 = 1/c^2$ (Observation 1) arises because the coupling factor $2\alpha h / e^2$ in $\mu_0 = \frac{2\alpha h}{e^2 c}$ is **exact-inverse cancelled** by $\frac{e^2}{2\alpha h}$ in $\varepsilon_0 = \frac{e^2}{2\alpha h c}$. And in `terms_via_positive_compositions()`, subtracting the unit ground $\nu(r) = \alpha_r - 1$ from positive compositions $\alpha$ of $s+1$ produces all weak compositions $\nu$ of $N = s - k$.
- **Co-Present Coordinates Across the Shared Scene**: Because $\mu_0 \varepsilon_0 = 1/c^2$ cancels $(\alpha, h, e)$ completely ($|H(p)| = 8$), Observation 2 $(\alpha, \mu_0, \varepsilon_0)$ records the impedance split alongside [`GR-epsilon`](../04_NUMERALS_AND_CODES/GR_05_EPSILON_DOSSIER.md) ($\varepsilon_0$) and [`GR-mu`](../03_ARITHMETIC/GR_12_MU_DOSSIER.md) ($\mu_0$).
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x31 = 0x4E` (`'N'`) satisfies `49 + 78 = 127` with bit weight `3 + 4 = 7`.
  - **Greek Unicode `Ο/Π` Block-Seam Duality (`GR-alpha`)**: For `'α' / 'Α'` (`U+03B1 / U+0391`, decimal 945 and 913) on the pre-seam half `α..ο` (`U+0391..U+03BF`), bit 5 (`0x20`) of uppercase `'Α'` (`0b1110010001`) is `0` (`913 & 32 = 0`), so `ord('α') - ord('Α') = ord('α') ^ ord('Α') = 32` (`0x20`) with zero carry (`2 * (913 & 32) = 0`) — whereas starting at `π / Π` (`U+03C0 / U+03A0`, shifted across the block where `U+03A2` was reserved for final `ς`), `lower - upper = 32` still holds while **`lower ^ upper = 96` (`0x60`)** because adding `32` carries from bit 5 into bit 6.
  - **Selective-Null Matrix ($C \cdot E = 0$)**: In logarithmic constant coordinates $(\delta \ln \alpha, \delta \ln h, \delta \ln e, \delta \ln c)^T$, the wave-speed reading $\delta \ln(\mu_0 \varepsilon_0) = -2\,\delta \ln c$ applies $C_{\mathrm{wave}} = \begin{pmatrix} 0 & 0 & 0 & -2 \end{pmatrix}$, selectively annihilating the entire 3D electromagnetic coupling subspace $B = \mathrm{span}(e_\alpha, e_h, e_e)$ ($C B = 0$).

### Scientific Natures, Case Considerations & Common `LingCode` (`α / Α`)

- **Uppercase Scientific & Structural Nature**: Uppercase Alpha `Α` (`U+0391`, `G_U = 0x11`): Milesian numeral `1` header and Latin `'A'` homograph counterpart.
- **Lowercase Scientific & Local Nature**: Lowercase alpha `α` (`U+03B1`, `G_U = 0x31 = '1'`): fine-structure constant $\alpha \approx 1/137.036$, polarizability $\alpha$, positive composition $\alpha_i = \nu_i + 1$, and $\mathbb{F}_8$ root $\alpha^3 + \alpha + 1 = 0$.
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: Pre-seam Greek pair #1 (`0x31 - 0x11 = 0x31 ^ 0x11 = 0x20`, zero bit-5 carry); in Unicode scalar arithmetic, `α (0x03B1) + '&' (0x0026) = ϗ (0x03D7)` (Greek kai ampersand), and `{α, ζ, ω}` forms the unique isolated $K_3$ codeword triangle in lowercase Greek.
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 07 · Common LingCode](00_COMMON_LINGCODE_ATLAS.md)**; equation scene(s): `interaction_constitution:dependent_constants` ([Field 08 · Physics](../08_PHYSICS/00_PHYSICS_ATLAS.md)).

## 4. Ambiguity Resolution, Boundary Cases & Scope Limits

- **Distinguishability Partition (`interaction_constitution:dependent_constants`, $|K| = 16$)**: Evaluating Observation 1 at anchor `(1/137, 1, 1, 1)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 8 - 1 = 7$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 8$ states ($M(x) = 15$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = 0$ across $[0, 0]$):

$$U(x; a) + E(x; a) = 7 + 8 = 15 = M(x), \qquad \frac{7}{15} + \frac{8}{15} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype III (`U_min > 0, |H(Omega)| = 1`) — Uniform Positive-Alias Fiber Bundle (No Singular Rank Seam)**: At anchor `(1/137, 1, 1, 1)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 7, 0, 8)` (summing to `|K| = 16`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor). Wave-speed product `mu0 * eps0 = 1/c^2` cancels the coupling factor `2*alpha*h/e^2` uniformly across every state (`U = 7` everywhere, regular 8-element fiber bundle), closing to singletons (`|H(Omega)| = 1`) when `(alpha, mu0, eps0)` are read. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `32` marginal output combinations, only `16` occur on valid states, leaving **`|N(R)| = 16` impossible joint pairs** (for instance `(1, (1/137, 1/137, 137/4)), (1, (1/137, 1/548, 137))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:dependent_constants` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 16$ inadmissible `(Obs 1, Obs 2)` pairs (`32 - 16 = 16`). Minimal cross-boundary interaction requires `3` bit(s) from Observation 2 ($\lceil \log_2(8) \rceil = 3$ across $U \in [7, 7]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:dependent_constants` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:dependent_constants`, Observation 1 fiber size reaches `|H(p)| <= 8` (with `U(x; a) = 7` here and `U <= 7` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:dependent_constants`).
- **Additional Domain Note**: Script-and-case scope guard for `GR-alpha` (`'α'` `U+03B1` vs. `'Α'` `U+0391`): uppercase and lowercase Greek symbols carry distinct mathematical arities across `interaction_constitution:dependent_constants` and must not be folded without an explicit `case_return` quotient.
- **Verified Equation Domains**:
  - **`interaction_constitution:dependent_constants`** (`|K| = 16`, distinct outputs `|I(p)| x |I(f)| = 2 x 16 = 32`, `|A(R)| = 16` attained pairs, impossible joint pairs `|N(R)| = 16`): `|H(p)| in [8, 8]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [7, 7]`, `M(x) in [15, 15]`, `D in [0, 0]`. Anchor `(1/137, 1, 1, 1)` -> Obs 1 = `1`, Obs 2 = `(1/137, 2/137, 137/2)` (`|H(p)| = 8`, `E = 8`, `|H(Omega)| = 1`, `U = 7`, `M(x) = 15`, `D = 0`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`GR-alpha`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 8` excluded (distinct from 7-bit complement `0x7F ^ 0x31 = 0x4E` = `'N'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 7` unresolved (`U in [7, 7]`, `U + E = 15 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 16$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 16 \hookrightarrow K'$; 12-bit vector `0x15B` (`64/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A3_INTERIOR_SLOT`, `A6_HAS_FORBIDDEN_JOINT_PAIRS`, `A8_OBS2_DETERMINES_OBS1`; attribute `A2_EVEN_PARITY_INDEX` is `0` here and `1` at [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](../../CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md)) |

## 5. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 07 · Common LingCode](00_COMMON_LINGCODE_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`LAT-A`](LAT_A_DOSSIER.md) (`a/A`, channel admission & coordinate datum)
- **Companion Operations**: Composition Shift ($\nu(r) = \alpha_r - 1$), Addition ([`+`](../../OPERATORS/OP_03_PLUS_ADD_SUM_DOSSIER.md)), $\mathrm{GF}(8)$ Primitive Root ($\alpha^3 + \alpha + 1 = 0$) ([Operator Symbology Atlas](../../OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))
- **Primary Integer & Combinatorial Invariants**: Fine-structure coupling constant $\alpha \approx 1/137.036$, positive compositions $\alpha$ prior to unit ground shift $\nu = \alpha - 1$
- **Complementary & Kernel Invariants**: Weak compositions $\nu = \alpha - 1$ where zero parts $\nu(r) = 0$ emerge from $\alpha_r = 1$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `(1/137, 1, 1, 1)` in `interaction_constitution:dependent_constants` ($|K| = 16$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 8$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:dependent_constants`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`GR-alpha`)**: What observable $O(\text{role}; x)$ and variation law does `GR-alpha` evaluate on `interaction_constitution:dependent_constants`, and how does its 7-bit mirror `0x7F ^ 0x31` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 8 - 1 = 7$ and $E(x; a) = |K| - |H(p)| = 16 - 8 = 8$, with $7 + 8 = 15 = M(x)$ (`7/15 + 8/15 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 32$ marginal grid combinations, $|A(R)| = 16$ occur, leaving **$|N(R)| = 16$** impossible joint output pairs.
- **Answer 3**: `GR-alpha` evaluates `O(alpha) = (1/c^2, (alpha, mu0, eps0)) where mu0 = 2*alpha*h/(e^2*c), eps0 = e^2/(2*alpha*h*c)` with variation law `mu0 * eps0 = 1/c^2 cancels 2*alpha*h/e^2 identically (|H(p)| = 8, U = 7 -> |H(Omega)| = 1)`. Its 7-bit ASCII mirror is `0x7F ^ 0x31 = 0x4E` (`78` = `'N'`, `49 + 78 = 127`, bit weight `3 + 4 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 8`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [LAT-X (x/X)](LAT_X_DOSSIER.md) · **[Field 07 · Common LingCode](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [GR-20 (υ/Υ)](GR_20_UPSILON_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
