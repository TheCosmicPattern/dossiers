# `PRES-04-SUBSCRIPT-ONE` (`DISPLACEMENT 4: SUBSCRIPT (x_i / _)`) — Downward Subscript Seat (x_i / _ & Covariant Address)

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[2D Presentation & Tenets](README.md)** · ← [PRES-03 Superscript](PRES_03_SUPERSCRIPT_UPWARD_ONE_DOSSIER.md) \| [PRES-05 Enclosure](PRES_05_OPERATOR_MASK_AND_ANGULATED_APERTURE_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: Spatial Displacement 4 — Downward Subscript Seat (`x_i / _` via `[8,4,4]` Bounds `1100..1110`)

## 1. Overview, Intuition & Concrete Witness (`x_i` Address Seat on `|N(R)| = 0` Channels)

- **Mathematical Insight (`PRES-04-SUBSCRIPT-ONE`)**: Downward subscripting (Spatial Displacement `4`: `'_' ^ ' ' = 0x7F`, `[8,4,4]` limits `1100..1110`) binds `x(1)` as covariant occurrence addresses (`occurrence != state`) and replaces fixed numeric subscripts with functional slots in general laws (`admission_joint_parameters`).
- **7-Bit Complement & Parity Geometry**: `0x5F` ('_') $\oplus \mathtt{0x7F} = \mathtt{0x20}$ (SPACE; `95 + 32 = 127`, bit-weights `6 + 1 = 7`) — distinct from carrier exclusion ($E = 2$).
- **Concrete Picture (`PRES-04-SUBSCRIPT-ONE` on `admission joint parameters`)**: Dropping `2` half a line lower turns `101` into binary `101_2 = 5` or vector component `x_2`: downward displacement attaches provenance, radix, or coordinate address without altering the algebraic degree of `x`.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`PRES-04-SUBSCRIPT-ONE`** | Flattens 2D mathematical layout into linear 1D text without recording the spatial displacement channel; evaluates a single channel in isolation without tracking companion-channel constraints on joint outcomes. | Intersects channel fibers `H_a(x) cap H_b(x)` across independent `(a, b)` (`U -> 0`); maintains unambiguous covariant axis indexing (`batch, channel, slot`) in multi-index tensor contractions and typed physical equations. |

- **Minimal Executable Witness (`interaction_constitution:admission_joint_parameters`, $|K| = 4$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `(0, 0, 0)` retains $|H(p)| = 2$ compatible candidates (`1` reference state + **$U = 1$ unresolved aliases**) and leaves **$E = 2$ excluded states** ($U + E = 1 + 2 = 3 = M(x)$), with **$|N(R)| = 0$** forbidden joint pairs (free Cartesian product $A(R) = I_1 \times I_2$); adjoining Observation 2 drops unresolved aliases from $U = 1$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "PRES-04-SUBSCRIPT-ONE"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `(0, 0, 0)` | `0` | `0` | **Reference State** ($x \in H(\Omega; x)$) |
| `(1, 0, 1)` | `0` | `1` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `(2, 1, 1)` | `1` | `1` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`PRES-04-SUBSCRIPT-ONE`) |
|---|---|
| **Identifier & Notation** | `PRES-04-SUBSCRIPT-ONE` (`DISPLACEMENT 4: SUBSCRIPT (x_i / _)`) — **Downward Subscript Seat (`x_i / _` via `[8,4,4]` Bounds `1100..1110`)** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x5F` (`95`, `0b1011111`, 4-bit codeword `0000`) $\leftrightarrow$ `0x20` (`32` = `' '`; `95 + 32 = 127`, bit weight `6 + 1 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:admission_joint_parameters` ($\lvert K \rvert = 4$, $\lvert H(p) \rvert \in [2, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `(0, 0, 0)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `Downward script seat x_i on (k, a, b) (\|K\| = 4, \|N(R)\| = 0) across index, base, partial, restriction` \| **Evaluation**: `O(PRES-04; base, i) = (coordinate x_i, radix N_b, partial f_x, fiber restriction H_J)` \| **Difference**: `Separates address/provenance index i from value magnitude x_i (e.g. 101_2 = 5 != 101_10)` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | **Subscripted Channel Evaluation (`k -> a_k` vs. `(a_k, b_k)`)**: Evaluates family $(a_k, b_k)$ at subscript $k \in \{0, 1, 2, 3\}$ across independent channels (`\|N(R)\| = 0`). |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | **Unit-Subscript Embedding (`s(x) = x_1`)**: Places an unindexed scalar $x$ at its 1st coordinate slot $x_1$. |
| **Kernel Residual ($\ker(q; s)$)** | **Four-Way `<msub>` Homograph Fiber ($101_2$ Radix vs. $x_2$ Component vs. $f_x$ Partial Derivative vs. $H_J$ Restriction)**: Identical downward placement encodes radix base, tuple coordinate, differentiation variable, or sub-family scope depending on base type. |
| **Annihilator ($C \cdot E = 0$) & Closure** | **Subscript-to-Horizon Affine Flat (`0xC3 ^ 0xD4 ^ 0xE8 ^ 0xFF == 0x00`)**: Vanishes identically in $\mathbb{F}_2^8$. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (adjoin Obs 2 to set $U = 0$; aliases $U=1$, excluded $E=2$, $U+E=3$, forbidden joint pairs $\lvert N(R) \rvert = 0$ (free direct product)) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Unit-subscript embedding $(x \mapsto x_1)$, 1-based natural indices $(1, 2, 3, \dots)$, 0-based non-negative indices $(0, 1, 2, \dots)$ \| **Complementary**: Identically zero forbidden joint pairs $\lvert N(R)\rvert = 0$ on `admission_joint_parameters` and flat closure `0xC3 ^ 0xD4 ^ 0xE8 ^ 0xFF = 0` \| `python3 methodologies/implicative_math_engine.py --lookup "PRES-04-SUBSCRIPT-ONE"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `_` (`U+005F` = 95 = `0x5F`, 7-bit `0b1011111`, `[7,4,3]` codeword `0x7F`, syndrome `6`, leader `0x20`, 7-bit complement `0x7F ^ 0x5F = 0x20` = `' '`); ` ` (`U+0020` = 32 = `0x20`, 7-bit `0b0100000`, `[7,4,3]` codeword `0x00`, syndrome `6`, leader `0x20`, 7-bit complement `0x7F ^ 0x20 = 0x5F` = `'_'`); `1` (`U+0031` = 49 = `0x31`, 7-bit `0b0110001`, `[7,4,3]` codeword `0x33`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x31 = 0x4E` = `'N'`); `P` (`U+0050` = 80 = `0x50`, 7-bit `0b1010000`, `[7,4,3]` codeword `0x52`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x50 = 0x2F` = `'/'`)

### Domain & Projection Structure

- **Full Domain ($K$)**: Codifies **Spatial Displacement 4 (`Downward Subscript Seat: x_i / _`)** on `interaction_constitution:admission_joint_parameters` ($|K| = 4$, $(k, a_k, b_k) \in \{(0,0,0), (1,0,1), (2,1,1), (3,1,0)\}$, where **`|N(R)| = 0` independent `(a, b)` channels** realize the full $2 \times 2 = 4$ Cartesian product cleanly separating downward instance subscript $k$ from stored channel values): 1. **Weight-4 `[8,4,4]` Triad `1100..1110` (`0xC3, 0xD4, 0xE8`)**: `1100` (`0xC3`, `2.1` — *Do not alter base identity*), `1101` (`0xD4`, `4.5` — *Do not alter precision*, canonical seat of [`FOUNDATIONAL-PRESENTATION`](PRESENTATION_DOSSIER.md)), and `1110` (`0xE8`, `2.3` — *Do not assign truth value*). 2. **Provenance, Radix & Coordinate Indexing Below the Baseline**: Dropping $i$ into the downward seat $x_i$ attaches coordinate address, numeral radix ($101_2 = 5$), or restriction scope ($H_J$) without changing the algebraic degree or scaling of $x$.
- **Forward Projection ($q : K \twoheadrightarrow I_p$)**: 1. **Subscripted Channel Evaluation (`k -> a_k` vs. `(a_k, b_k)`)**: Evaluates family $(a_k, b_k)$ at subscript $k \in \{0, 1, 2, 3\}$ across independent channels (`|N(R)| = 0`). 2. **Radix-Tagged Value Projection (`digits_B -> sum d_j B^j`)**: Evaluates numeral string `101_B` relative to explicit downward radix $B$.
- **Right-Inverse Section ($s : I_p \hookrightarrow K$)**: 1. **Unit-Subscript Embedding (`s(x) = x_1`)**: Places an unindexed scalar $x$ at its 1st coordinate slot $x_1$. 2. **ISO 80000-2 Upright Descriptive vs. Italic Running Subscript Section**: Separates fixed upright labels ($K_{\mathrm{cd}}, k_{\mathrm{B}}, N_{\mathrm{A}}, G_{\mathrm{F}}$) from italic index variables ($x_i, a_k$).
- **Kernel Residual ($\ker(q; s)$)**: 1. **Four-Way `<msub>` Homograph Fiber ($101_2$ Radix vs. $x_2$ Component vs. $f_x$ Partial Derivative vs. $H_J$ Restriction)**: Identical downward placement encodes radix base, tuple coordinate, differentiation variable, or sub-family scope depending on base type. 2. **Unobserved Companion Channel (`b_k` when only `a_k` is read)**: Leaves `U = 1` on `admission_joint_parameters` (`(0,0,0)` vs `(1,0,1)`) until `b_k` is adjoined.

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

**Horizon-Closing Subscript Triad (`0xC3 ^ 0xD4 ^ 0xE8 == 0xFF`) & Free-Channel Independence (`|N(R)| = 0`)**: Whereas the 3 Adjacency codewords (`0x17 ^ 0x2B ^ 0x3C = 0x00`) sum to origin `0x00`, the 3 Subscript codewords satisfy `0xC3 ^ 0xD4 ^ 0xE8 = 0xFF` (`1100 ^ 1101 ^ 1110 = 1111`), closing directly onto horizon `0xFF`. On `admission_joint_parameters`, `|N(R)| = 0` certifies that subscripted coordinates $(a_k, b_k)$ vary across all $2 \times 2 = 4$ joint combinations without cross-channel distortion.

### Co-Present Coordinates Across the Shared Scene

Bridges [`UNDERSCORE/UNDERSCORE_DOSSIER.md`](../UNDERSCORE/UNDERSCORE_DOSSIER.md) (`'_' ^ ' ' == 0x7F`), [`CONCEPTS/INDEX_DOSSIER.md`](../CONCEPTS/INDEX_DOSSIER.md) (`address != value`), [`PRES_03`](PRES_03_SUPERSCRIPT_UPWARD_ONE_DOSSIER.md) ($x_i^k$), and [`PRES_05`](PRES_05_OPERATOR_MASK_AND_ANGULATED_APERTURE_DOSSIER.md) (`0xFF` closure).

### Involutions, Complements & Annihilators

1. **Subscript Triad (`1100, 1101, 1110`) $\leftrightarrow$ Adjacency Triad (`0011, 0010, 0001`)**: `0xC3 ^ 0x3C = 0xFF`, `0xD4 ^ 0x2B = 0xFF`, `0xE8 ^ 0x17 = 0xFF`. 2. **`'_' ^ ' ' == 0x7F`**: ASCII underscore `'_'` (`95`, weight 6, `[7,4,3]` codeword `0x7F`) complements Space `' '` (`32`, weight 1, codeword `0x00`).

## 4. Coset Capability & Colliding-Expression Disambiguation Table

### `[8,4,4]` Coset Capabilities Corresponding to This Displacement

Inline symbols cannot attach provenance, radix, or array-slot coordinates without colliding with multiplication (`x2`) or changing polynomial degree (`x^2`); weight-4 `[8,4,4]` seats `1100..1110` define the downward `<msub>` subscript slot:

| Seat `#` | `[8,4,4]` Codeword & Weight | 1D Operator Null-Capability | Structural Guard & Corresponding 2D Displacement |
|---:|---|---|---|
| `12` (`1100`) | 1100 (`0xC3`, wt `4`) | **2.1 Assign Context or Semantics** | Do not alter base identity (places occurrence/state tag in Subscript `_`) $\longrightarrow$ 4. Subscript ($x_1$ / `_`) |
| `13` (`1101`) | 1101 (`0xD4`, wt `4`) | **4.5 Guarantee Exact Real-World Precision** | Do not alter precision (isolates discrete step index below) $\longrightarrow$ 4. Subscript ($x_1$ / `_`) |
| `14` (`1110`) | 1110 (`0xE8`, wt `4`) | **2.3 Decide Truth Values** | Do not assign truth value (uses subscript strictly as address coordinate) $\longrightarrow$ 4. Subscript ($x_1$ / `_`) |

- **Coset Parity & Affine-Flat Identity**: `1100 ^ 1101 ^ 1110 = 1111` (`0xC3 ^ 0xD4 ^ 0xE8 = 0xFF`, summing directly onto ceiling codeword `0xFF`) (live XOR across listed codewords `= 0xFF`).
- **Scene Null-Place Anchor**: `PRES-04` evaluates `interaction_constitution:admission_joint_parameters` (`|K| = 4`), which exhibits active **`|N(R)| = 0` independent `(a, b)` channels** (`A(R) = I_1 x I_2 = 2 x 2 = 4`), cleanly separating instance subscript `k in {0,1,2,3}` from channel payload `(a_k, b_k)`.

### Colliding-Expression Disambiguation Under Naive 1D Flattening

| Naive 1D / Overloaded Form | Distinct Mathematical Expressions Sharing Visual Form | Hidden Type / Null Assumption | Lossless Disambiguated Representation (`ISO/IEC 40314` / `ISO 80000-2`) |
|---|---|---|---|
| `1012` vs. $101_2$ | $1012_{10}$ (four-digit decimal integer) vs. $101_2 = 1\cdot 2^2 + 0\cdot 2^1 + 1\cdot 2^0 = 5$ (binary radix) | Flattening downward radix tag `_2` onto the baseline inflates value from `5` to `1012` | `<msub><mn>101</mn><mn>2</mn></msub>` bound to Content `<cn type="integer" base="2">101</cn>` |
| $x_2$ vs. `x2` vs. $x^2$ | $x_2$ (`2`-nd coordinate of vector $x \in R^n$, linear degree `1`) vs. $2x$ vs. $x^2$ (degree `2`) | 1D plain text merges covariant/component subscripting with identifier suffixes and powers | Explicit `x_2` / `<msub><mi>x</mi><mn>2</mn></msub>` (`selector(x, 2)`) keeping algebraic degree `1` |
| $f_x$ vs. $f_i$ | $f_x = \partial f / \partial x$ (partial derivative operator) vs. $f_i \in \{f_1, \dots, f_m\}$ ($i$-th indexed map) | PDE shorthand uses italic variable subscript `_x` for differentiation right beside sequence index `_i` | Write $\partial_x f$ or $\frac{\partial f}{\partial x}$ when indexed function families $f_i$ are also in scope |
| $k_{\mathrm{B}}, N_{\mathrm{A}}$ vs. $k_i, N_j$ | Boltzmann $k_{\mathrm{B}}$, Avogadro $N_{\mathrm{A}}$, luminous $K_{\mathrm{cd}}$ (descriptive label) vs. running index $i, j$ | Stripping ISO 80000-2 upright-vs.-italic posture on the subscript treats `'B'` or `'A'` as a free variable | Upright roman `<mi mathvariant="normal">B</mi>` for descriptive labels vs. italic `<mi>i</mi>` for indices |
| $H_J(x)$ vs. $\mathrm{Tr}_B(\rho_{AB})$ | $H_J(x)$ (retaining observations *in* $J$) vs. $\mathrm{Tr}_B(\rho_{AB})$ (summing/tracing *out* subsystem $B$, retaining $A$) | Subscript on $H_J$ names what is *kept*, whereas subscript on $\mathrm{Tr}_B$ names what is *eliminated* | Declare projection vs. fiber-sum polarity (`kept subset J` vs. `integrated-out factor B`) explicitly |

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:admission_joint_parameters`, $|K| = 4$)**: Evaluating Observation 1 at anchor `(0, 0, 0)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 2$ states ($M(x) = 3$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = 0$ across $[0, 0]$):

$$U(x; a) + E(x; a) = 1 + 2 = 3 = M(x), \qquad \frac{1}{3} + \frac{2}{3} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype II (`|N(R)| = 0, |H(Omega)| = 1`) — Null Forbidden Joint Pairs (Free Cartesian Product)**: At anchor `(0, 0, 0)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 1, 1, 1)` (summing to `|K| = 4`) exhibits `|N(R)| = 0` (null forbidden joint pairs — free direct-product independence `A(R) = I_1 x I_2`). Zero joint output pairs are forbidden (`|N(R)| = 0`, `A(R) = I_1 x I_2 = 2 x 2 = 4`), so all four contingency cells carry unit weight `(1, 1, 1, 1)` and independent marginal channels `(a, b)` intersect uniquely without cross-channel coupling defects. Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`).
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: Neither observation alone determines the other; only their joint intersection $H(x; \{0\}) \cap H(x; \{1\})$ closes ambiguity. All `4` marginal combinations occur (`|N(R)| = 0` — independent Cartesian product on `interaction_constitution:admission_joint_parameters`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 on `interaction_constitution:admission_joint_parameters` **first** to partition the carrier into fibers of size $\lvert H(p)\rvert \in [2, 2]$, **next** intersect with Observation 2 across the free product $\lvert N(R)\rvert = 0$ (`4` joint pairs, `0` cross-channel coupling overhead). Minimal cross-boundary interaction requires `1` bit(s) from Observation 2 ($\lceil \log_2(2) \rceil = 1$ across $U \in [1, 1]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:admission_joint_parameters` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:admission_joint_parameters`, Observation 1 fiber size reaches `|H(p)| <= 2` (with `U(x; a) = 1` here and `U <= 1` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:admission_joint_parameters`).
- **Additional Domain Note**: On `admission_joint_parameters` (`|K| = 4`), `|N(R)| = 0` means `(a_k, b_k)` vary independently across all 4 pairs, while subscript `k` never determines numeric value (`k = 3` holds `(1, 0)` whereas `k = 2` holds `(1, 1)`).
- **Verified Equation Domains**:
  - **`interaction_constitution:admission_joint_parameters`** (`|K| = 4`, attained output pairs `|A(R)| = 4`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 2 x 2 = 4`, **impossible joint pairs `|N(R)| = 0`**): `|H(p)| in [2, 2]`, `|H(f)| in [2, 2]`, `|H(Omega)| in [1, 1]`, aliases `U in [1, 1]`, span `M in [3, 3]`, contrast `D in [0, 0]`. Anchor `(0, 0, 0)` -> `Obs 1 = 0`, `Obs 2 = 0` (`|H(p)|=2`, `E=2`, `|H(Omega)|=1`, `U=1`, `M=3`, `D=0`).
  - **`interaction_constitution:passive_storage_balance`** (`|K| = 25`, attained output pairs `|A(R)| = 25`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 6 x 25 = 150`, **impossible joint pairs `|N(R)| = 125`**): `|H(p)| in [1, 8]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 7]`, span `M in [24, 24]`, contrast `D in [-23, -9]`. Anchor `(-2, -1)` -> `Obs 1 = 5/2`, `Obs 2 = ((-1, 3), -1, -1)` (`|H(p)|=8`, `E=17`, `|H(Omega)|=1`, `U=7`, `M=24`, `D=-9`).
  - **`interaction_constitution:alphabet_encoding_return`** (`|K| = 117`, attained output pairs `|A(R)| = 117`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 67 x 117 = 7839`, **impossible joint pairs `|N(R)| = 7722`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [116, 116]`, contrast `D in [-115, -113]`. Anchor `('1', 49)` -> `Obs 1 = ('numeral', 1)`, `Obs 2 = (('DIGIT-1', 'numeral value 1'), ('Numeral', 'digit', '1'), ('discrete-codepoint', 49))` (`|H(p)|=1`, `E=116`, `|H(Omega)|=1`, `U=0`, `M=116`, `D=-115`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`PRES-04-SUBSCRIPT-ONE`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 2` excluded (distinct from 7-bit complement `0x7F ^ 0x5F = 0x20` = `' '`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 1` unresolved (`U in [1, 1]`, `U + E = 3 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 0$ (**Active Null Forbidden Set**: free Cartesian product $A(R) = I_1 \times I_2$) |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 4 \hookrightarrow K'$; 12-bit vector `0x417` (`32/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A2_EVEN_PARITY_INDEX`, `A10_MULTI_SCENE_ROLE`; attribute `A3_INTERIOR_SLOT` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 6. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md`](00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: `Displacement 4` (Subscript $x_i$ / `_` downward address seat), `'_' ^ ' ' == 0x7F`, `[8,4,4]` Bounds `1100` (`0xC3`, `2.1 Assign Context or Semantics`), `1101` (`0xD4`, `4.5 Guarantee Exact Real-World Precision`), `1110` (`0xE8`, `2.3 Decide Truth Values`), [`FOUNDATIONAL-UNDERSCORE`](../UNDERSCORE/UNDERSCORE_DOSSIER.md)
- **Typed Greek Operations**: `nu_p` ($p$-adic prime subscript $p$), `Delta_nu_Cs` ($\Delta\nu_{\mathrm{Cs}}$), `kappa` ($\kappa_m$ modulus subscript $m$)
- **Latin & Companion Roles**: [`FOUNDATIONAL-UNDERSCORE`](../UNDERSCORE/UNDERSCORE_DOSSIER.md), [`FOUNDATIONAL-PRESENTATION`](PRESENTATION_DOSSIER.md), [`PRES-03-SUPERSCRIPT-ONE`](PRES_03_SUPERSCRIPT_UPWARD_ONE_DOSSIER.md), [`OP-UNDERSCORE-SCRIPT`](../OPERATORS/OP_20_UNDERSCORE_BLANK_AND_SUBSCRIPT_SUPERSCRIPT_DOSSIER.md) (`_`)
- **Verified Equation Domains**: `interaction_constitution:admission_joint_parameters`, `interaction_constitution:passive_storage_balance`, `interaction_constitution:alphabet_encoding_return`
- **Primary Integer & Combinatorial Invariants**: Unit-subscript embedding $(x \mapsto x_1)$, 1-based natural indices $(1, 2, 3, \dots)$, 0-based non-negative indices $(0, 1, 2, \dots)$
- **Complementary & Kernel Invariants**: Identically zero forbidden joint pairs $|N(R)| = 0$ on `admission_joint_parameters` and flat closure `0xC3 ^ 0xD4 ^ 0xE8 ^ 0xFF = 0`

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `(0, 0, 0)` in `interaction_constitution:admission_joint_parameters` ($|K| = 4$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 2$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:admission_joint_parameters`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`PRES-04-SUBSCRIPT-ONE`)**: What observable $O(\text{role}; x)$ and variation law does `PRES-04-SUBSCRIPT-ONE` evaluate on `interaction_constitution:admission_joint_parameters`, and how does its 7-bit mirror `0x7F ^ 0x5F` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ and $E(x; a) = |K| - |H(p)| = 4 - 2 = 2$, with $1 + 2 = 3 = M(x)$ (`1/3 + 2/3 = 1`).
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 4$ marginal grid combinations, $|A(R)| = 4$ occur, leaving **$|N(R)| = 0$** (free Cartesian product — zero forbidden pairs).
- **Answer 3**: `PRES-04-SUBSCRIPT-ONE` evaluates `O(PRES-04; base, i) = (coordinate x_i, radix N_b, partial f_x, fiber restriction H_J)` with variation law `Separates address/provenance index i from value magnitude x_i (e.g. 101_2 = 5 != 101_10)`. Its 7-bit ASCII mirror is `0x7F ^ 0x5F = 0x20` (`32` = `' '`, `95 + 32 = 127`, bit weight `6 + 1 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 2`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [PRES-03 Superscript](PRES_03_SUPERSCRIPT_UPWARD_ONE_DOSSIER.md) · **[2D Presentation & Tenets](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [PRES-05 Enclosure](PRES_05_OPERATOR_MASK_AND_ANGULATED_APERTURE_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
