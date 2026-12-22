# `OP-SEMICOLON` (`;`) — Scene Header Seam, Conditioning Stratum Separator U(x; J), Stage Composition & ';' ^ 'D' = 0x7F

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Operators & Punctuation](README.md)** · ← [OP-18 .](OP_18_DOT_RADIX_POINT_AND_INNER_PRODUCT_DOSSIER.md) \| [OP-20 _](OP_20_UNDERSCORE_BLANK_AND_SUBSCRIPT_SUPERSCRIPT_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: Semicolon `;` — Scene Header Seam, Conditioning Stratum Separator $U(x; J)$ / $\Delta_F(L; N)$, Sequential Composition & Complement `';' ^ 'D' == 0x7F`

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`OP-SEMICOLON`)**: `;` (`59`) complements `'D'` (`68`) via `0x7F`: `;` separates basepoint from increment in `Delta(F; p, d)` and sequences non-commuting stages `S1 ; S2` where multiplying before affine centering fails on `880 / 1,023` nonzero reptend-block pairs (`nonlinear_feedforward_composes`).
- **7-Bit Complement & Parity Geometry**: `0x3B` (';') $\oplus \mathtt{0x7F} = \mathtt{0x44}$ ('D'; `59 + 68 = 127`, bit-weights `5 + 2 = 7`) — distinct from carrier exclusion ($E = 28$).
- **Concrete Picture (`OP-SEMICOLON` on `nonlinear feedforward composes`)**: In `nonlinear_feedforward_composes` (`|K| = 30`), a two-stage sequence `S1 ; S2` (`start -> start + step ; start + step -> start + 2*step`) produces the same net `(Delta lambda, Delta E)` as a single jump (`U = 1`), while in `Delta(F; p, d)` the semicolon separates basepoint `p` from perturbation `d`.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`OP-SEMICOLON`** | Flattens basepoint-step strata `(L; N)` or sequential stage compositions `S_1 ; S_2` into unstratified tuples; records two-step endpoint increments alone, omitting intermediate stage basepoints. | Delimits basepoint-versus-perturbation strata `Delta(F; p, d)` and maintains centering-before-product stage ordering `S1 ; S2` across composed pipelines. |

- **Minimal Executable Witness (`magnetic:nonlinear_feedforward_composes`, $|K| = 30$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `('direct', -2, -2)` retains $|H(p)| = 2$ compatible candidates (`1` reference state + **$U = 1$ unresolved aliases**) and leaves **$E = 28$ excluded states** ($U + E = 1 + 28 = 29 = M(x)$), with **$|N(R)| = 190$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 1$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "OP-SEMICOLON"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('direct', -2, -2)` | `(-58, 186)` | `('direct',)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('split', -2, -2)` | `(-58, 186)` | `((-20, 205/4), (-38, 539/4))` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('direct', -2, -1)` | `(-20, 205/4)` | `('direct',)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('direct', -2, 1)` | `(8, -51/4)` | `('direct',)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`OP-SEMICOLON`) |
|---|---|
| **Identifier & Notation** | `OP-SEMICOLON` (`;`) — **Scene Header Seam, Conditioning Stratum Separator $U(x; J)$ / $\Delta_F(L; N)$, Sequential Composition** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x3B` (`59`, `0b0111011`, 4-bit codeword `0111`) $\leftrightarrow$ `0x44` (`68` = `'D'`; `59 + 68 = 127`, bit weight `5 + 2 = 7`) |
| **Verification Domain ($K$)** | `magnetic:nonlinear_feedforward_composes` ($\lvert K \rvert = 30$, $\lvert H(p) \rvert \in [1, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('direct', -2, -2)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `('direct' vs 'split', start, 2*step) in nonlinear_feedforward_composes (\|K\| = 30) & Delta(F; p, d)` \| **Evaluation**: `O(SEMICOLON; params, vars) = Delta(G; F(p), Delta(F; p, d)) sequencing stage S1 ; S2 across displaced basepoint F(p)` \| **Difference**: `';' (0x3B) ^ 'D' (0x44) == 0x7F; endpoint Delta merges direct and two-stage S1 ; S2 routes (U = 1) until intermediate step is logged` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | **In `nonlinear_feedforward_composes` ($\lvert K\rvert=30$)**: `primary_reading` is the composite two-stage increment $\Delta(g \circ f)(x; dx) = g(f(x + dx)) - g(f(x))$ across the `;` stage boundary. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | **In `nonlinear_feedforward_composes`**: Zero-increment section $dx = 0$ ($\Delta_F(x; 0) = 0$) or affine stage section where $\Delta^2 g = 0$. |
| **Kernel Residual ($\ker(q; s)$)** | **For Composite Stage Evaluation across `;` (`nonlinear_feedforward_composes`, $\lvert K\rvert=30$)**: The **intermediate interface state and first-stage increment** $(f(x), \Delta_f(x; dx))$ at the `;` seam (`further_reading`, resolving $\lvert H(p)\rvert \in [1, 2], U(x; J) \in [0, 1]$ to singletons $\lvert H(\Omega)\rvert = 1, U(x; J) = 0$). |
| **Annihilator ($C \cdot E = 0$) & Closure** | In `nonlinear_feedforward_composes` ($\lvert K\rvert=30$), when the outer stage $g$ is purely linear ($g(y) = a y$), basepoint dependence on $F(L)$ to the left of `;` in $\Delta_g(F(L); \Delta_f(L; N)) = a\,\Delta_f(L; N)$ vanishes ($\partial_{F(L)} \Delta_g = 0$); when $g(y) = y^2$ is quadratic, the bilinear cross-term $2\,F(L)\,\Delta_f(L; N)$ couples both sides of `;` non-trivially. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (joint agreement has $U = 0$; aliases $U=1$, excluded $E=28$, $U+E=29$, forbidden joint pairs $\lvert N(R) \rvert = 190$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Catalan numbers $C_n = \frac{1}{n+1}\binom{2n}{n}$ counting multi-stage composition bracketings across `;`, dyadic slice lengths $L(s) = (s+2)2^{s-1}$ separated by `;` \| **Complementary**: Ordered Bell (Fubini) numbers $F_n = \sum_{k=0}^n k! \left\{n \atop k\right\}$ counting stratified weak orderings separated by `;` alongside intra-stratum ties `,` \| `python3 methodologies/implicative_math_engine.py --lookup "OP-SEMICOLON"` |

An additive quotient with a section gives [exact residual reconstruction](../RESIDUAL/RESIDUAL_DOSSIER.md); a split exact sequence additionally requires an additive section.

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `;` (`U+003B` = 59 = `0x3B`, 7-bit `0b0111011`, `[7,4,3]` codeword `0x33`, syndrome `4`, leader `0x08`, 7-bit complement `0x7F ^ 0x3B = 0x44` = `'D'`)

### Domain & Projection Structure

- **Full Domain ($K$)**: Unites the **four realizations of `;` (`0x3B = 59`)**: 
  1. **Scene Header Boundary**: Separates the ambient scene declaration (`Slot 0: SCENE = K`) from internal coordinates in the 9-slot scene grammar; 
  2. **Argument-from-Parameter Stratum Separator in $U(x; J)$, $E(x; J)$, and $\Delta_F(L; N)$**: Separates the state/basepoint ($x \in K$ or $L$) on the left from the reading subset ($J \subseteq I$) or perturbation direction ($\Delta L = N$) on the right—preventing a comma from conflating a point with a tangent step or attribute subset; 
  3. **Sequential Composition & Block-Matrix Row Break (`S_1 ; S_2` and `[A, B; C, D]`)**: In `nonlinear_feedforward_composes` ($|K|=30$) and `join_projection_order` ($|K|=5$, $3 \times 3 = 9$ marginal grid, $|N(\mathfrak R)| = 4$ forbidden pairs), encodes ordered stage composition $F_2 \circ F_1$ where $S_1$'s output feeds $S_2$'s basepoint; 
  4. **ISO 10303-21 (STEP `#id = ENTITY(...);`) & ISO/IEC 40314 (MathML `&entity;` / `<mfenced separators=";">`)**: Terminates entity records in STEP and separates stratified tuple fields in MathML.
- **Forward Projection ($q : K \twoheadrightarrow I_p$)**: 1. **In `nonlinear_feedforward_composes` ($|K|=30$)**: `primary_reading` is the composite two-stage increment $\Delta(g \circ f)(x; dx) = g(f(x + dx)) - g(f(x))$ across the `;` stage boundary. 2. **In `join_projection_order` ($|K|=5$)**: `primary_reading` is the ordered two-step operation output (`project_then_join` alongside `join_then_project`, with $|N(\mathfrak R)| = 4$ forbidden pairs on the $3 \times 3 = 9$ marginal grid).
- **Right-Inverse Section ($s : I_p \hookrightarrow K$)**: 1. **In `nonlinear_feedforward_composes`**: Zero-increment section $dx = 0$ ($\Delta_F(x; 0) = 0$) or affine stage section where $\Delta^2 g = 0$. 2. **In `join_projection_order`**: Commuting zero-defect section where `project_then_join == join_then_project` (`defect == 0`).
- **Kernel Residual ($\ker(q; s)$)**:
  1. **For Composite Stage Evaluation across `;` (`nonlinear_feedforward_composes`, $|K|=30$)**: The **intermediate interface state and first-stage increment** $(f(x), \Delta_f(x; dx))$ at the `;` seam (`further_reading`, resolving $|H(p)| \in [1, 2], U(x; J) \in [0, 1]$ to singletons $|H(\Omega)| = 1, U(x; J) = 0$). 
  2. **For Stratum Flattenings (Replacing `;` with `,`)**: Flattening $U(x; J)$ or $\Delta_F(L; N)$ into a flat tuple $(x, J)$ or $(L, N)$ drops the tangent-bundle / conditioning stratification (that $N$ is anchored at basepoint $L$, and $J$ acts on $K$).

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

1. **Punctuation Hierarchy `,` (`0x2C`) < `:` (`0x3A`) < `;` (`0x3B`) & 7-Bit Complement**: Under `0x7F ^ c`, the five consecutive ASCII operators `':', ';', '<', '=', '>'` (`58..62`) map in reverse order onto `'E', 'D', 'C', 'B', 'A'` (`69..65`). Specifically, `';'` (`59 = 0b0111011`, `hamming7_return(59) = (0x33 = 51 = '3', syn=4, lead=8)`) satisfies:

   $$\mathtt{';'} \;(59) \;\oplus\; \mathtt{'D'} \;(68) = \mathtt{0x7F} \;(127), \qquad 59 + 68 = 127, \qquad \mathrm{popcount}(59) + \mathrm{popcount}(68) = 5 + 2 = 7.$$

  2. **Why Placed-Difference Composition Requires `;` (`nonlinear_feedforward_composes`)**: In $\Delta(G \circ F)(L; N) = \Delta_G\bigl(F(L);\, \Delta_F(L; N)\bigr)$, when $G$ is nonlinear, $\Delta_G$ cannot be evaluated on $\Delta_F(L; N)$ alone: it requires basepoint $F(L)$ to the left of `;` and step $\Delta_F(L; N)$ to the right of `;`.

### Co-Present Coordinates Across the Shared Scene

Separating strata with `;` allows `,` ([`OP-COMMA`](OP_11_COMMA_TUPLE_JOIN_DOSSIER.md)) to remain unambiguous as the intra-stratum tuple builder $(x(1), x(2))$ on the left of `;` and the reading-set builder $(j_1, j_2)$ on the right of `;`, while key-value binding `k: v` stands on `:` ([`OP-COLON`](OP_12_COLON_SCENE_TYPE_RATIO_DOSSIER.md)).

### Involutions, Complements & Annihilators

**The Extended 6-Element Consecutive ASCII Complement Ladder (`'9' : ; < = >` $\leftrightarrow$ `F E D C B A`)**:

$$\begin{aligned} \mathtt{'9'}\;(57) \oplus \mathtt{'F'}\;(70) &= 127, & \mathtt{':'}\;(58) \oplus \mathtt{'E'}\;(69) &= 127, & \mathtt{';'}\;(59) \oplus \mathtt{'D'}\;(68) &= 127, \\ \mathtt{'<'}\;(60) \oplus \mathtt{'C'}\;(67) &= 127, & \mathtt{'='}\;(61) \oplus \mathtt{'B'}\;(66) &= 127, & \mathtt{'>'}\;(62) \oplus \mathtt{'A'}\;(65) &= 127. \end{aligned}$$

Every code in `57..62` (`'9', ':', ';', '<', '=', '>'`) is the exact 7-bit bitwise complement of `70..65` (`'F', 'E', 'D', 'C', 'B', 'A'`).

## 4. Affine Record Transport (`880 / 1,023` Uncentered Failures) & `7,680`-Pair Cyclotomic Overlap

Across the first `7` prime-base blocks $(p, b) \in \{(3,2), (5,3), (7,10), (11,6), (13,15), (17,91), (19,21)\}$ of the least-base reptend ladder ($\sum p^2 = 9 + 25 + 49 + 121 + 169 + 289 + 361 = 1{,}023$ state pairs), Euclidean records $(q_x, r_x) = \mathrm{divmod}(b x, p)$ transport all `5` binary operations (`+`, `*`, `-`, `gcd`, `min`) losslessly when centered, while exposing why naive affine/scaled multiplication fails:

$$\mathrm{divmod}\bigl((b x)(b y),\, p\bigr) \;=\; \Bigl(p q_x q_y + q_x r_y + q_y r_x + \lfloor r_x r_y / p \rfloor,\; (r_x r_y) \bmod p\Bigr), \qquad P(u)\,P(v) \;=\; P(u \oplus v)\,P(u \mathbin{\&} v)^2.$$

- **Uncentered / Unscaled Product Defect (`880 / 1023` Nonzero Pairs)**: Under any affine coding $R(x) = \alpha x + \beta$ ($\alpha \ne 1$ or $\beta \ne 0$, such as $R(x) = b x$ with $b \ge 2$), multiplying encoded records directly gives $R(x)R(y) - R(xy) = \alpha(\alpha - 1)xy + \alpha\beta(x + y) + \beta(\beta - 1)$, failing on all $\sum (p - 1)^2 = \mathbf{880 / 1023}$ nonzero pairs (`0` failures only on the `143` zero-absorber pairs where $x = 0$ or $y = 0$ at $\beta = 0$).
- **`7,680`-Pair Cyclotomic Bitmask Overlap (`b = 2..31`)**: Over the 4-atom cyclotomic tuple $A(b) = (b - 1,\, b + 1,\, b^2 + b + 1,\, b^2 - b + 1)$, additive subset sums collide in **every** base ($A_0 + A_1 + A_3 = A_2$, corresponding to mask `11 = 0b1011` colliding with `4 = 0b0100`, while $A_1 A_3 - A_0 A_2 = 2$), whereas subset products satisfy $P(u)P(v) = P(u \oplus v)P(u \mathbin{\&} v)^2$ across all `30 x 256 = 7,680` pairs—separating `P(11) = 9009 != 111 = P(4)` at $b = 10$ while collapsing to `6` distinct values at $b = 2$ where $A_0(2) = 1$ is a multiplicative unit.
- **Which products need separate names?** The encoded product is $\alpha^{-1}(R(x)-\beta)(R(y)-\beta)+\beta$ for invertible $\alpha$. The quotient calculation instead retains $q_x r_y + q_y r_x + \lfloor r_x r_y / p \rfloor$. For masks the minimum depends on the radix and the information requested.

Allow any $n\ge1$ labelled masks with all four positions independently available. Write $k_i$ for the number containing position $i$. The product is $\prod_i A_i^{k_i}$. All count vectors in $0,\ldots,n$ per position occur. For two masks, XOR marks count one and intersection marks count two. Across all masks, the number of distinct products, hence the smallest alphabet for the product alone, is

| Radix | Independent exponents | Products | At two masks |
|---|---|---:|---:|
| 2 | $k_1+k_3,k_2$ | $(2n+1)(n+1)$ | 15 |
| 3 | $k_0+2k_1,k_2,k_3$ | $(3n+1)(n+1)^2$ | 63 |
| Every integer $b\ge4$ | All four counts | $(n+1)^4$ | 81 |

At two the factors are 1,3,7,3. At three they are 2,4,13,7. The combined exponents fill their indicated ranges without gaps. For $b\ge4$ the quadratic factors are odd and coprime since their difference is $2b$ and each is prime to $b$. Substitution at $b=1,-1$ shows that each shares with either linear factor at most a divisor of 3. When divisible by 3 it equals 3 modulo 9 by expansion at the corresponding sign. Each exceeds 3, so it has a prime absent from all other factors. Its exponent is forced. The remaining factors differ by two. Equality of positive powers would require identical prime supports contained in $\{2\}$, and the only powers of two differing by two are 2 and 4. Thus all four counts are necessary.

Even when the counts are unique, $\prod_i\binom{n}{k_i}$ assignments of positions to labelled masks remain. At two masks, moving a singly present bit to the other mask preserves every product in every radix. Requiring those same masks again in another operation can distinguish the assignments.

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`magnetic:nonlinear_feedforward_composes`, $|K| = 30$)**: Evaluating Observation 1 at anchor `('direct', -2, -2)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 28$ states ($M(x) = 29$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -26$ across $[-28, -26]$):

$$U(x; a) + E(x; a) = 1 + 28 = 29 = M(x), \qquad \frac{1}{29} + \frac{28}{29} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`)**. At `('direct', -2, -2)` the counts agreeing on both, 1 alone, 2 alone and neither are `(1, 1, 19, 9)` out of `|K| = 30`, with `U_min = 0 < U_max = 1` (the implication from 1 to 2 holds elsewhere). At displacement ±2 the two unit increments sum to the direct change in flux and energy. The intermediate increments distinguish the routes. Every sampled displacement is nonzero. Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`).
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: In each column some value admits several values in the other. The intersection records all occurrences agreeing on both. Out of `220` marginal output combinations, only `30` occur on valid states, leaving **`|N(R)| = 190` impossible joint pairs** (for instance `((-58, 186), ((8, -51/4), (2, -5/4))), ((-58, 186), ((-8, 51/4), (-20, 205/4)))`).
- **Shared record**: At most 2 distinct joint records agree on Observation 1 and at most 20 on Observation 2. With either column available at decoding, one code for the records needs exactly 20 labels (5 fixed-width bits). See SCENE §1.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `magnetic:nonlinear_feedforward_composes` (explicit operator annihilator in Section 2).
- **Occurrences**: Each of the 30 records occurs once in this table.
- **Additional Domain Note**: Sequential staging `f ; g` is non-commutative whenever affine centering $R(x) = \alpha x + \beta$ precedes or follows bilinear multiplication: multiplying before uncentering fails on `880 / 1,023` nonzero pairs across the first `7` prime-base reptend blocks.
- **Verified Equation Domains**:
  - **`magnetic:nonlinear_feedforward_composes`** (`|K| = 30`, attained output pairs `|A(R)| = 30`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 20 x 11 = 220`, **impossible joint pairs `|N(R)| = 190`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 20]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [29, 29]`, contrast `D in [-28, -26]`. Anchor `('direct', -2, -2)` -> `Obs 1 = (-58, 186)`, `Obs 2 = ('direct',)` (`|H(p)|=2`, `E=28`, `|H(Omega)|=1`, `U=1`, `M=29`, `D=-26`).
  - **`interaction_constitution:join_projection_order`** (`|K| = 5`, attained output pairs `|A(R)| = 5`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 3 x 3 = 9`, **impossible joint pairs `|N(R)| = 4`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 2]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [4, 4]`, contrast `D in [-3, -1]`. Anchor `(0, 0, 0)` -> `Obs 1 = 0`, `Obs 2 = 0` (`|H(p)|=2`, `E=3`, `|H(Omega)|=1`, `U=1`, `M=4`, `D=-1`).
  - **`magnetic:section_independent_calibration`** (`|K| = 32`, attained output pairs `|A(R)| = 32`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 16 x 32 = 512`, **impossible joint pairs `|N(R)| = 480`**): `|H(p)| in [2, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [1, 1]`, span `M in [31, 31]`, contrast `D in [-28, -28]`. Anchor `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` -> `Obs 1 = (2, -10/3, -4/3, -2, -4, 0, 21)`, `Obs 2 = ((1, -5/2, -1, -1, -2, 0, 21/2), (1, -5/6, -1/3, -1, -2, 0, 21/2))` (`|H(p)|=2`, `E=30`, `|H(Omega)|=1`, `U=1`, `M=31`, `D=-28`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`OP-SEMICOLON`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 28` excluded (distinct from 7-bit complement `0x7F ^ 0x3B = 0x44` = `'D'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 1` unresolved (`U in [0, 1]`, `U + E = 29 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 190$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Joint agreement** | All occurrences with the same recorded values $H(x; \Omega)$ | Every joint record occurs once. |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 30 \hookrightarrow K'$; 12-bit vector `0x47B` (`128/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A10_MULTI_SCENE_ROLE`; attribute `A2_EVEN_PARITY_INDEX` is `0` here and `1` at [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](../CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md)) |

## 6. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md`](00_OPERATOR_SYMBOLOGY_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: parameter/stratum conditioning separator $f(x; \theta)$, sequential statement composition $S_1 ; S_2$, placed difference separator $\Delta_F(L; N)$, `ISO/IEC 40314` (`<mfenced separators=";">`), `ISO 10303-21` (STEP `;` record terminator)
- **Typed Greek Operations**: `Delta` ($\Delta_F(L; N)$ basepoint-increment stratum split), 9-slot code-matrix scene projection, `kappa` ($\kappa(s; y(1); y(2))$)
- **Latin & Companion Roles**: [`LAT-D`](../FIELDS/05_NOTATION/LAT_D_DOSSIER.md) (7-bit complement `';' ^ 'D' = 0x7F`, `59 + 68 = 127`), [`OP-COMMA`](OP_11_COMMA_TUPLE_JOIN_DOSSIER.md) (`,`, intra-stratum separator), [`OP-COLON`](OP_12_COLON_SCENE_TYPE_RATIO_DOSSIER.md) (`:`, key-value / ratio binder)
- **Verified Equation Domains**: `magnetic:nonlinear_feedforward_composes`, `interaction_constitution:join_projection_order`, `magnetic:section_independent_calibration`
- **Primary Integer & Combinatorial Invariants**: Catalan numbers $C_n = \frac{1}{n+1}\binom{2n}{n}$ counting multi-stage composition bracketings across `;`, dyadic slice lengths $L(s) = (s+2)2^{s-1}$ separated by `;`
- **Complementary & Kernel Invariants**: Ordered Bell (Fubini) numbers $F_n = \sum_{k=0}^n k! \left\{n \atop k\right\}$ counting stratified weak orderings separated by `;` alongside intra-stratum ties `,`

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('direct', -2, -2)` in `magnetic:nonlinear_feedforward_composes` ($|K| = 30$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 2$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Joint constraints**: Which agreements force others across `magnetic:nonlinear_feedforward_composes`? How many combinations of the separate values never occur together?
3. **Coordinate Law & 7-Bit Mirror Guard (`OP-SEMICOLON`)**: What observable $O(\text{role}; x)$ and variation law does `OP-SEMICOLON` evaluate on `magnetic:nonlinear_feedforward_composes`, and how does its 7-bit mirror `0x7F ^ 0x3B` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ and $E(x; a) = |K| - |H(p)| = 30 - 2 = 28$, with $1 + 28 = 29 = M(x)$ (`1/29 + 28/29 = 1`).
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 220$ marginal grid combinations, $|A(R)| = 30$ occur, leaving **$|N(R)| = 190$** impossible joint output pairs.
- **Answer 3**: `OP-SEMICOLON` evaluates `O(SEMICOLON; params, vars) = Delta(G; F(p), Delta(F; p, d)) sequencing stage S1 ; S2 across displaced basepoint F(p)` with variation law `';' (0x3B) ^ 'D' (0x44) == 0x7F; endpoint Delta merges direct and two-stage S1 ; S2 routes (U = 1) until intermediate step is logged`. Its 7-bit ASCII mirror is `0x7F ^ 0x3B = 0x44` (`68` = `'D'`, `59 + 68 = 127`, bit weight `5 + 2 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 28`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [OP-18 .](OP_18_DOT_RADIX_POINT_AND_INNER_PRODUCT_DOSSIER.md) · **[Operators & Punctuation](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [OP-20 _](OP_20_UNDERSCORE_BLANK_AND_SUBSCRIPT_SUPERSCRIPT_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
