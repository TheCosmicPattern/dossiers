# `PRES-03-SUPERSCRIPT-ONE` (`DISPLACEMENT 3: SUPERSCRIPT (x^k)`) — Upward Superscript Seat (x^k & Contravariant Order)

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[2D Presentation & Tenets](README.md)** · ← [PRES-02 Fraction Bar](PRES_02_SPATIAL_LINE_TOP_BOTTOM_AND_KAPPA_R_DOSSIER.md) \| [PRES-04 Subscript](PRES_04_SUBSCRIPT_DOWNWARD_ONE_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: Spatial Displacement 3 — Upward Superscript Seat (`x^k` via `[8,4,4]` Bounds `1000..1011`)

## 1. Overview, Intuition & Concrete Witness (`x^k` Upward Seat & `'1'` Null-Alias Anchor)

- **Mathematical Insight (`PRES-03-SUPERSCRIPT-ONE`)**: Upward superscripting (Spatial Displacement `3`: `'^' ^ '!' = 0x7F`, `[8,4,4]` limits `1000..1011`) assigns `x^1` to power/iteration/transpose distinct from bitwise XOR, forcing immediate priority before base scaling (`alphabet_encoding_return`).
- **7-Bit Complement & Parity Geometry**: `0x5E` ('^') $\oplus \mathtt{0x7F} = \mathtt{0x21}$ ('!'; `94 + 33 = 127`, bit-weights `5 + 2 = 7`) — distinct from carrier exclusion ($E = 116$).
- **Concrete Picture (`PRES-03-SUPERSCRIPT-ONE` on `alphabet encoding return`)**: Raising `2` half a line higher turns `x2` into `x^2`, yet `x^2` (product `x*x`), `f^2(x)` (`f(f(x))` vs `(f(x))^2`), and tensor `T^2` (contravariant index `2`, not squared) share the exact same upward visual slot.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`PRES-03-SUPERSCRIPT-ONE`** | Flattens 2D mathematical layout into linear 1D text without recording the spatial displacement channel; folds case or compatibility glyphs together without recording the omitted case bit or codepoint branch. | Adjoins discrete codepoint and case-posture metadata to glyph family (`U -> 0`); separates exponentiation `x^n`, function iteration `f^(n)`, contravariant indices, and bitwise XOR `^` across cross-language compiler frontends. |

- **Minimal Executable Witness (`interaction_constitution:alphabet_encoding_return`, $|K| = 117$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `('1', 49)` retains $|H(p)| = 1$ compatible candidates (**$U = 0$ unresolved aliases** — active null-alias singleton, so no alias row appears below because Observation 1 already pins this state) and leaves **$E = 116$ excluded states** ($U + E = 0 + 116 = 116 = M(x)$), with **$|N(R)| = 7722$** impossible `(Obs 1, Obs 2)` pairs; at this anchor Observation 1 already isolates a singleton fiber ($U = 0$ null primary aliasing), while Observation 2 resolves multi-state fibers ($U \le 1$) elsewhere on `interaction_constitution:alphabet_encoding_return` (`python3 methodologies/implicative_math_engine.py --lookup "PRES-03-SUPERSCRIPT-ONE"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('1', 49)` | `('numeral', 1)` | `('DIGIT-1', 'Numeral:digit:1', cp=49)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('A', 65)` | `('case-family', 'Latin', 'A')` | `('LAT-A', 'Latin:upper:A', cp=65)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('B', 66)` | `('case-family', 'Latin', 'B')` | `('LAT-B', 'Latin:upper:B', cp=66)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('C', 67)` | `('case-family', 'Latin', 'C')` | `('LAT-C', 'Latin:upper:C', cp=67)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`PRES-03-SUPERSCRIPT-ONE`) |
|---|---|
| **Identifier & Notation** | `PRES-03-SUPERSCRIPT-ONE` (`DISPLACEMENT 3: SUPERSCRIPT (x^k)`) — **Upward Superscript Seat (`x^k` via `[8,4,4]` Bounds `1000..1011`)** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x5E` (`94`, `0b1011110`, 4-bit codeword `0000`) $\leftrightarrow$ `0x21` (`33` = `'!'`; `94 + 33 = 127`, bit weight `5 + 2 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:alphabet_encoding_return` ($\lvert K \rvert = 117$, $\lvert H(p) \rvert \in [1, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('1', 49)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `Upward script seat x^k ('1', 49 anchor with U = 0) across power, derivative, dual, contravariant` \| **Evaluation**: `O(PRES-03; base, k) = (power base^k, iterate f^(k), contravariant T^i, transpose A^T)` \| **Difference**: `Same 2D upward shift x^2 vs f^(2) vs dx^2 carries 4 distinct algebraic meanings unless base type is declared` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | **Typed `<msup>` Evaluation (`(base, k, kind) -> power \| iterate \| contravariant \| transpose`)**: Evaluates $(x, k)$ according to declared base/tag types, and on `alphabet_encoding_return` maps `'1'` (`49`) to `('numeral', 'digit', '1')` (`\|H(p)\| = 1, U = 0`). |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | **Implicit Unit-Exponent Section (`s(x) = x^1`)**: Embeds every baseline quantity $x$ at upward unit `1` (`('1', 49)` singleton anchor, `U = 0`). |
| **Kernel Residual ($\ker(q; s)$)** | **Four-Way `<msup>` Homograph Fiber ($x^2$ Power vs. $f^2$ Iterate vs. $T^2$ Contravariant Index vs. $\mathrm{d}x^2$ Differential Square)**: Identical 2D upward placement carries four incompatible algebraic operations unless the base's category is retained. |
| **Annihilator ($C \cdot E = 0$) & Closure** | **Superscript Affine-Flat Null (`0x8E ^ 0x99 ^ 0xA5 ^ 0xB2 == 0x00`)**: Vanishes identically in $\mathbb{F}_2^8$. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** ($U = 0$ at anchor (Obs 1 isolates this state; Obs 2 guards singular/coarser folds); aliases $U=0$, excluded $E=116$, $U+E=116$, forbidden joint pairs $\lvert N(R) \rvert = 7722$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: All-ones unit exponent sequence $(1, 1, \dots)$ ($x = x^1$), dyadic powers $2^s$, slice-start derivative weight $s \cdot 2^{s-1}$ \| **Complementary**: Identically zero case-alias $U('1') = 0$ and zero-exponent residual $x^0 - 1 = 0$, $2$-adic valuation $v_2(n)$ \| `python3 methodologies/implicative_math_engine.py --lookup "PRES-03-SUPERSCRIPT-ONE"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `^` (`U+005E` = 94 = `0x5E`, 7-bit `0b1011110`, `[7,4,3]` codeword `0x1E`, syndrome `7`, leader `0x40`, 7-bit complement `0x7F ^ 0x5E = 0x21` = `'!'`); `!` (`U+0021` = 33 = `0x21`, 7-bit `0b0100001`, `[7,4,3]` codeword `0x61`, syndrome `7`, leader `0x40`, 7-bit complement `0x7F ^ 0x21 = 0x5E` = `'^'`); `1` (`U+0031` = 49 = `0x31`, 7-bit `0b0110001`, `[7,4,3]` codeword `0x33`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x31 = 0x4E` = `'N'`); `P` (`U+0050` = 80 = `0x50`, 7-bit `0b1010000`, `[7,4,3]` codeword `0x52`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x50 = 0x2F` = `'/'`)

### Domain & Projection Structure

- **Full Domain ($K$)**: Codifies **Spatial Displacement 3 (`Upward Superscript Seat: x^k` & Implicit Unit `x = x^1`)** on `interaction_constitution:alphabet_encoding_return` ($|K| = 117$, anchored on `'1'` = `('1', 49)` where **`U = 0` null case-alias** holds because numerals have no uppercase/lowercase partner): 1. **Weight-4 `[8,4,4]` Coset `1000..1011` (`0x8E, 0x99, 0xA5, 0xB2`)**: Defined where high bit 3 (`1000`) is `1` with bit 2 (`0100`) clear: `1000` (`0x8E`, `1.3` — *Do not alter base level*), `1001` (`0x99`, `4.3` — *Do not materialize infinite continuation*), `1010` (`0xA5`, `3.3` — *Do not bypass operator precedence*), and `1011` (`0xB2`, `2.2` — *Do not stand alone without base context*). 2. **Upward Dimensional, Iterated & Contravariant Seat**: Every baseline symbol $x$ carries implicit upward exponent `1` ($x = x^1$, anchored on `'1'` with `U = 0`); elevating $k$ half a line higher encodes algebraic powers $x^k$, function iterates $f^{(k)}$, contravariant tensor indices $T^\mu$, or transposes $H^T$.
- **Forward Projection ($q : K \twoheadrightarrow I_p$)**: 1. **Typed `<msup>` Evaluation (`(base, k, kind) -> power | iterate | contravariant | transpose`)**: Evaluates $(x, k)$ according to declared base/tag types, and on `alphabet_encoding_return` maps `'1'` (`49`) to `('numeral', 'digit', '1')` (`|H(p)| = 1, U = 0`). 2. **Logarithmic Exponent Projection (`nu_p(p^k) = k`, $A\log q = \log C$)**: Extracts exponent vectors from monomial laws (`dependent_constants`).
- **Right-Inverse Section ($s : I_p \hookrightarrow K$)**: 1. **Implicit Unit-Exponent Section (`s(x) = x^1`)**: Embeds every baseline quantity $x$ at upward unit `1` (`('1', 49)` singleton anchor, `U = 0`). 2. **Content MathML Semantic Binding (`ISO/IEC 40314`)**: Binds visual `<msup>` to `<apply><power/>`, `<apply><compose/>`, or `<selector/>` via `<semantics>`.
- **Kernel Residual ($\ker(q; s)$)**: 1. **Four-Way `<msup>` Homograph Fiber ($x^2$ Power vs. $f^2$ Iterate vs. $T^2$ Contravariant Index vs. $\mathrm{d}x^2$ Differential Square)**: Identical 2D upward placement carries four incompatible algebraic operations unless the base's category is retained. 2. **Even-Exponent Sign & Zero-Exponent Base Erasure**: $x^2 = (-x)^2$ folds $\pm 1$ into $\ker(x \mapsto x^2)$, and $x^0 = 1$ ($x \ne 0$) collapses all nonzero bases onto `1`.

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

**7-Bit Hardware Complement `'^' ^ '!' == 0x7F`, `'1'` Null-Alias Anchor (`U = 0`) & Closed Flat `0x8E ^ 0x99 ^ 0xA5 ^ 0xB2 == 0x00`**: ASCII caret `'^'` (`0x5E = 94`) and factorial/bang `'!'` (`0x21 = 33`) satisfy `'^' ^ '!' = 0x7F` (`94 + 33 = 127`), while numeral `'1'` (`0x31 = 49`, `'1' ^ 'N' = 0x7F`) stands in `alphabet_encoding_return` as a singleton (`|H(p)| = 1, U = 0` null primary aliasing) because digits carry zero case ambiguity.

### Co-Present Coordinates Across the Shared Scene

Pairs with **Displacement 4 (`Subscript x_i`, [`PRES_04`](PRES_04_SUBSCRIPT_DOWNWARD_ONE_DOSSIER.md))** as dual vertical seats (`<msubsup>` $x_i^k$, tensor $T^\mu_\nu$) and with **Displacement 2 (`Fraction Bar`, [`PRES_02`](PRES_02_SPATIAL_LINE_TOP_BOTTOM_AND_KAPPA_R_DOSSIER.md))** via `10xx ^ 1111 = 01xx` ($x^{-1} = 1/x$).

### Involutions, Complements & Annihilators

1. **Superscript (`1000..1011`) $\leftrightarrow$ Vinculum (`0111..0100`) Under `1111` (`0xFF`)**: Bitwise complementation maps upward exponents onto denominator division ($x^{-k} = 1/x^k$). 2. **Right-Associative Power Tower (`a^(b^c) != (a^b)^c`)**: Unlike left-associative subtraction/division, nested upward displacement associates top-down ($2^{3^2} = 2^9 = 512 \ne 8^2 = 64$).

## 4. Coset Capability & Colliding-Expression Disambiguation Table

### `[8,4,4]` Coset Capabilities Corresponding to This Displacement

Flat baseline tokens cannot shift dimensional degree (`m` vs `m^2`), compress $k$-fold composition without infinite string growth, or bind tighter than adjacency `3x^2 = 3(x^2)` without parentheses; codewords `1000..1011` define the upward `<msup>` seat:

| Seat `#` | `[8,4,4]` Codeword & Weight | 1D Operator Null-Capability | Structural Guard & Corresponding 2D Displacement |
|---:|---|---|---|
| `8` (`1000`) | 1000 (`0x8E`, wt `4`) | **1.3 Generate Axioms** | Do not alter base level (places scale/exponent in Superscript) $\longrightarrow$ 3. Superscript ($x^1$) |
| `9` (`1001`) | 1001 (`0x99`, wt `4`) | **4.3 Compute Non-Computable Functions** | Do not materialize infinite continuation (packs index above) $\longrightarrow$ 3. Superscript ($x^1$) |
| `10` (`1010`) | 1010 (`0xA5`, wt `4`) | **3.3 Displace Structural Hierarchy (PEMDAS)** | Do not bypass operator precedence (evaluates exponent before base) $\longrightarrow$ 3. Superscript ($x^1$) |
| `11` (`1011`) | 1011 (`0xB2`, wt `4`) | **2.2 Prove Their Own Consistency** | Do not stand alone without base context $\longrightarrow$ 3. Superscript ($x^1$) |

- **Coset Parity & Affine-Flat Identity**: `1000 ^ 1001 ^ 1010 ^ 1011 = 0000` (`0x8E ^ 0x99 ^ 0xA5 ^ 0xB2 = 0x00`, closed 4-element weight-4 affine flat) (live XOR across listed codewords `= 0x00`).
- **Scene Null-Place Anchor**: `PRES-03` anchors on numeral `'1'` (`('1', 49)` in `interaction_constitution:alphabet_encoding_return`, `|K| = 117`) with active **`U = 0` null case-alias** (`|H(p)| = |H(Omega)| = 1`), reflecting that implicit unit exponent `x^1` introduces zero case-fold ambiguity.

### Colliding-Expression Disambiguation Under Naive 1D Flattening

| Naive 1D / Overloaded Form | Distinct Mathematical Expressions Sharing Visual Form | Hidden Type / Null Assumption | Lossless Disambiguated Representation (`ISO/IEC 40314` / `ISO 80000-2`) |
|---|---|---|---|
| `x2` vs. $x^2$ | `x2` (2-character variable identifier or $x \cdot 2$) vs. $x^2 = x \cdot x$ (quadratic power) | 1D plain text without `^` or `<msup>` collapses vertical $+1$ exponent seat back onto the baseline | `<msup><mi>x</mi><mn>2</mn></msup>` bound to Content `<apply><power/><ci>x</ci><cn>2</cn></apply>` |
| $x^2$ vs. $f^2(x)$ vs. $\sin^{-1} x$ | $x \cdot x$ (ring product) vs. $(f \circ f)(x)$ (2-fold iterate) vs. $(\sin x)^2$ vs. $\arcsin(x)$ (functional inverse) | Trigonometric shorthand writes $\sin^2 x = (\sin x)^2$ (pointwise power) right beside $\sin^{-1} x = \arcsin x$ (composition inverse, distinct from $1/\sin x$) | Write $(\sin x)^2$, $f^{\circ 2}(x)$ for iteration, $\arcsin x$ or $f^{-1}$ with declared monoid (`ring` vs. `End(X)`) |
| $T^2$ (Tensor) vs. $A^2$ (Matrix) | $T^2 = T^{\mu=2}$ (contravariant component `#2` of vector/tensor $T^\mu$) vs. $A^2 = A \cdot A$ (matrix square) | Einstein contravariant upper index occupies the exact same visual `<msup>` slot as an algebraic exponent | Content `<apply><selector/><ci>T</ci><cn>2</cn></apply>` vs. `<apply><power/><ci>A</ci><cn>2</cn></apply>` |
| $\mathrm{d}x^2$ vs. $\mathrm{d}^2 f / \mathrm{d}x^2$ | $(\mathrm{d}x)^2$ (metric line-element square, NOT $\mathrm{d}(x^2) = 2x\,\mathrm{d}x$) vs. 2nd derivative order $\mathrm{d}^2 f$ | Exterior/metric convention binds $\mathrm{d}x$ before squaring, reversing naive `d(x^2)` grouping | Explicit $(\mathrm{d}x)^2$ vs. $\mathrm{d}(x^2)$ and parenthesized derivative order $f^{(2)}(x)$ |
| $-x^2$ vs. $(-x)^2$ | $-(x^2) \le 0$ (unary minus outside upward power) vs. $(-x)^2 = +x^2 \ge 0$ (even-power sign erasure) | Some calculators/languages (`Excel`, `bash`) bind unary `-` before `^`, turning `-3^2` into `+9` instead of `-9` | Apply `R2` (`^` binds tighter than unary `-`: $-x^2 = -(x^2)$) and parenthesize `(-x)^2` explicitly |

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:alphabet_encoding_return`, $|K| = 117$)**: Evaluating Observation 1 at anchor `('1', 49)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 1 - 1 = 0$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 116$ states ($M(x) = 116$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -115$ across $[-115, -113]$):

$$U(x; a) + E(x; a) = 0 + 116 = 116 = M(x), \qquad \frac{0}{116} + \frac{116}{116} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `('1', 49)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 0, 0, 116)` (summing to `|K| = 117`) exhibits `U_1(x) = 0` (null primary aliasing at anchor — Obs 1 already isolates this fiber); `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor). Caseless numerals (`0..9`), punctuation, and technical variants (`VAR-*`) already sit at null primary aliasing (`U = 0`, singleton fiber), whereas ordinary Latin and Greek letters form 2-state uppercase/lowercase fibers (`U = 1`, bit-5 `0x20` shift) until Observation 2 restores exact codepoints. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `7839` marginal output combinations, only `117` occur on valid states, leaving **`|N(R)| = 7722` impossible joint pairs** (for instance `(('numeral', 1), (('LAT-A', 'Channel Admission, Coordinate Frame Datum & Case Bit Split'), ('Latin', 'upper', 'A'), ('discrete-codepoint', 65))), (('numeral', 1), (('LAT-A', 'Channel Admission, Coordinate Frame Datum & Case Bit Split'), ('Latin', 'lower', 'A'), ('discrete-codepoint', 97)))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:alphabet_encoding_return` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 7722$ inadmissible `(Obs 1, Obs 2)` pairs (`7839 - 117 = 7722`). Minimal cross-boundary interaction requires `1` bit(s) from Observation 2 ($\lceil \log_2(2) \rceil = 1$ across $U \in [0, 1]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:alphabet_encoding_return` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: At this role's anchor `('1', 49)`, primary aliasing vanishes (`U(x; a) = 0`, `|H(p)| = 1`), forming a regular singleton locus; across other strata of `interaction_constitution:alphabet_encoding_return` where fiber size reaches `|H(p)| <= 2` (`U <= 1`), pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:alphabet_encoding_return`).
- **Additional Domain Note**: At numeral anchor `('1', 49)` in `alphabet_encoding_return`, `U = 0` holds because digits have no uppercase/lowercase partner, whereas on visual `<msup>` trees (`x^2` vs `f^2` vs `T^2`) semantic disambiguation requires Content MathML operator binding.
- **Verified Equation Domains**:
  - **`interaction_constitution:alphabet_encoding_return`** (`|K| = 117`, attained output pairs `|A(R)| = 117`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 67 x 117 = 7839`, **impossible joint pairs `|N(R)| = 7722`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [116, 116]`, contrast `D in [-115, -113]`. Anchor `('1', 49)` -> `Obs 1 = ('numeral', 1)`, `Obs 2 = (('DIGIT-1', 'numeral value 1'), ('Numeral', 'digit', '1'), ('discrete-codepoint', 49))` (`|H(p)|=1`, `E=116`, `|H(Omega)|=1`, `U=0`, `M=116`, `D=-115`).
  - **`interaction_constitution:dependent_constants`** (`|K| = 16`, attained output pairs `|A(R)| = 16`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 2 x 16 = 32`, **impossible joint pairs `|N(R)| = 16`**): `|H(p)| in [8, 8]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [7, 7]`, span `M in [15, 15]`, contrast `D in [0, 0]`. Anchor `(1/137, 1, 1, 1)` -> `Obs 1 = 1`, `Obs 2 = (1/137, 2/137, 137/2)` (`|H(p)|=8`, `E=8`, `|H(Omega)|=1`, `U=7`, `M=15`, `D=0`).
  - **`magnetic:nonlinear_feedforward_composes`** (`|K| = 30`, attained output pairs `|A(R)| = 30`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 20 x 11 = 220`, **impossible joint pairs `|N(R)| = 190`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 20]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [29, 29]`, contrast `D in [-28, -26]`. Anchor `('direct', -2, -2)` -> `Obs 1 = (-58, 186)`, `Obs 2 = ('direct',)` (`|H(p)|=2`, `E=28`, `|H(Omega)|=1`, `U=1`, `M=29`, `D=-26`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`PRES-03-SUPERSCRIPT-ONE`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 116` excluded (distinct from 7-bit complement `0x7F ^ 0x5E = 0x21` = `'!'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 0` at anchor (**Active Null Alias**: Obs 1 already isolates this state; domain range `U in [0, 1]`, `U + E = 116 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 7722$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 117 \hookrightarrow K'$; 12-bit vector `0xD77` (`512/4096` closures, key `A1_PRINTABLE_MIRROR`, `A2_EVEN_PARITY_INDEX`, `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`, `A11_STAIRCASE_OR_SLICE_INVARIANT`; attribute `A3_INTERIOR_SLOT` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 6. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md`](00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: `Displacement 3` (Superscript $x^k$ / upward unit $x^1$), `'^' ^ '!' == 0x7F`, `[8,4,4]` Bounds `1000` (`0x8E`, `1.3 Generate Axioms`), `1001` (`0x99`, `4.3 Compute Non-Computable Functions`), `1010` (`0xA5`, `3.3 Displace Structural Hierarchy`), `1011` (`0xB2`, `2.2 Prove Their Own Consistency`), `ISO/IEC 40314` (`<msup>`)
- **Typed Greek Operations**: `nu_p` ($p^v$ prime-power exponent $v$), `epsilon` & `kappa` (`^` XOR syndrome split), `Delta` ($\Delta^k$ difference order superscript)
- **Latin & Companion Roles**: [`FOUNDATIONAL-PRESENTATION`](PRESENTATION_DOSSIER.md), [`PRES-04-SUBSCRIPT-ONE`](PRES_04_SUBSCRIPT_DOWNWARD_ONE_DOSSIER.md), [`DIGIT-1`](../NUMERALS/NUM_01_ONE_UNIT_ATOM_AND_CARRY_SEAM_DOSSIER.md), [`OP-CARET`](../OPERATORS/OP_07_CARET_BIT_XOR_SURFACE_DOSSIER.md) (`^`), [`OP-BANG`](../OPERATORS/OP_09_BANG_NOT_COMPLEMENT_DOSSIER.md) (`!`)
- **Verified Equation Domains**: `interaction_constitution:alphabet_encoding_return`, `interaction_constitution:dependent_constants`, `magnetic:nonlinear_feedforward_composes`
- **Primary Integer & Combinatorial Invariants**: All-ones unit exponent sequence $(1, 1, \dots)$ ($x = x^1$), dyadic powers $2^s$, slice-start derivative weight $s \cdot 2^{s-1}$
- **Complementary & Kernel Invariants**: Identically zero case-alias $U('1') = 0$ and zero-exponent residual $x^0 - 1 = 0$, $2$-adic valuation $v_2(n)$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('1', 49)` in `interaction_constitution:alphabet_encoding_return` ($|K| = 117$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 1$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:alphabet_encoding_return`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`PRES-03-SUPERSCRIPT-ONE`)**: What observable $O(\text{role}; x)$ and variation law does `PRES-03-SUPERSCRIPT-ONE` evaluate on `interaction_constitution:alphabet_encoding_return`, and how does its 7-bit mirror `0x7F ^ 0x5E` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 1 - 1 = 0$ and $E(x; a) = |K| - |H(p)| = 117 - 1 = 116$, with $0 + 116 = 116 = M(x)$ (`0/116 + 116/116 = 1`). Active null primary aliasing ($U = 0$) isolates this anchor on Observation 1 alone.
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 7839$ marginal grid combinations, $|A(R)| = 117$ occur, leaving **$|N(R)| = 7722$** impossible joint output pairs.
- **Answer 3**: `PRES-03-SUPERSCRIPT-ONE` evaluates `O(PRES-03; base, k) = (power base^k, iterate f^(k), contravariant T^i, transpose A^T)` with variation law `Same 2D upward shift x^2 vs f^(2) vs dx^2 carries 4 distinct algebraic meanings unless base type is declared`. Its 7-bit ASCII mirror is `0x7F ^ 0x5E = 0x21` (`33` = `'!'`, `94 + 33 = 127`, bit weight `5 + 2 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 116`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [PRES-02 Fraction Bar](PRES_02_SPATIAL_LINE_TOP_BOTTOM_AND_KAPPA_R_DOSSIER.md) · **[2D Presentation & Tenets](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [PRES-04 Subscript](PRES_04_SUBSCRIPT_DOWNWARD_ONE_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
