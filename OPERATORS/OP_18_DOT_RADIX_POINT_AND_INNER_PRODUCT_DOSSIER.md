# `OP-DOT` (`.`) — Radix Point ., Bilinear Dot Product u . v, Attribute Selector & Complement '.' ^ 'Q' = 0x7F

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Operators & Punctuation](README.md)** · ← [OP-17 =](OP_17_EQUAL_EQUIPOISE_KERNEL_DOSSIER.md) \| [OP-19 ;](OP_19_SEMICOLON_SCENE_HEADER_AND_STRATUM_SEAM_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: Radix/Decimal Point `.` (`10` Occurrences in `numeral_character_rows()`), Inner/Scalar Dot Product $\langle u \cdot v \rangle$, Attribute Selector `.` & Complement `'.' ^ 'Q' == 0x7F`

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`OP-DOT`)**: `'.'` (`46`) complements `'Q'` (`81`) via `0x7F`: separating integer quotient `Q` before the dot from remainder sequence after it, carrying inner products, and emerging geometrically as the bottom vertex of `'V'` (`alphabet_encoding_return`).
- **Misunderstanding Addressed**: People routinely treat `'.'` in decimal strings as a character to strip or assume inner product `u . v = 0` forces `v = 0` (forgetting the transverse wedge `u ^ v` and `det G = |u ^ v|^2`).
- **Space Bridged**: Bridges the 0D radix seam `'.' ^ 'Q' = 0x7F` (`floor(b*x/m) . d_1 d_2 ...`), float-free Beatty–Wythoff floors (`(2k - n)^2 < 5n^2`), and Lagrange–Gram splitting `(u.u)(v.v) = (u.v)^2 + |u ^ v|^2`.
- **7-Bit Complement & Parity Geometry**: `0x2E` ('.') $\oplus \mathtt{0x7F} = \mathtt{0x51}$ ('Q'; `46 + 81 = 127`, bit-weights `4 + 3 = 7`) — distinct from carrier exclusion ($E = 115$).
- **Concrete Picture (`OP-DOT` on `alphabet encoding return`)**: In `alphabet_encoding_return` (`|K| = 117`), `'.'` (`0x2E`, singleton `U = 0`) is the exact 7-bit complement of `'Q'` (`0x51`): in `10/7 = 1.428571...`, the radix dot stands at the 0D seam between integer floor quotient `1 = floor(10/7)` on the left and the cycling remainder stream on the right.
  - **Reason:** Keeping `'.'` position `p_.` scales significands by `10^{frac_len}` without floating-point rounding, and pairing `u . v` with `det G = |u ^ v|^2` preserves orthogonal Poynting flux `E x B` even when `E . J = 0`.
  - **Failing Twin:** Stripping `'.'` from `6.62607015e-34` corrupts place value by `10^8`, and reading `E . J = 0` without `E x B` mistakes transverse electromagnetic flux for zero energy transport.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`OP-DOT`** | Evaluates inner dot `u . v` without transverse wedge `u ^ v` (or strips radix-point position from decimal significands); folds case or compatibility glyphs together without recording the omitted case bit or codepoint branch. | Adjoins discrete codepoint and case-posture metadata to glyph family (`U -> 0`); separates positional radix points, record field selectors, and bilinear inner products across typed mathematical compilers. |

- **Minimal Executable Witness (`interaction_constitution:alphabet_encoding_return`, $|K| = 117$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `('Q', 81)` retains $|H(p)| = 2$ compatible candidates (`1` reference state + **$U = 1$ unresolved aliases**) and leaves **$E = 115$ excluded states** ($U + E = 1 + 115 = 116 = M(x)$), with **$|N(R)| = 7722$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 1$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "OP-DOT"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('Q', 81)` | `('case-family', 'Latin', 'Q')` | `('LAT-Q', 'Latin:upper:Q', cp=81)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('q', 113)` | `('case-family', 'Latin', 'Q')` | `('LAT-Q', 'Latin:lower:Q', cp=113)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('A', 65)` | `('case-family', 'Latin', 'A')` | `('LAT-A', 'Latin:upper:A', cp=65)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('B', 66)` | `('case-family', 'Latin', 'B')` | `('LAT-B', 'Latin:upper:B', cp=66)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`OP-DOT`) |
|---|---|
| **Identifier & Notation** | `OP-DOT` (`.`) — **Radix/Decimal Point `.` (`10` Occurrences in `numeral_character_rows()`)** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x2E` (`46`, `0b0101110`, 4-bit codeword `0111`) $\leftrightarrow$ `0x51` (`81` = `'Q'`; `46 + 81 = 127`, bit weight `4 + 3 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:alphabet_encoding_return` ($\lvert K \rvert = 117$, $\lvert H(p) \rvert \in [1, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('Q', 81)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `('.', 46) in glyph_multiplex_rows (\|K\| = 117) & radix seam floor(b*x/m) . d_1 d_2 ...` \| **Evaluation**: `O(DOT; m, b, x) = floor(b*x/m) . d_1 d_2 ... (0D radix seam separating integer Q from fractional R; U = 0 glyph)` \| **Difference**: `'.' (0x2E) ^ 'Q' (0x51) == 0x7F; inner product u . v = 0 certifies orthogonality without forcing v = 0` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | **For Radix Point `.` (`numeral_character_rows()`)**: Splits a decimal string $s = s_{\text{int}} \mathbin{\mathtt{.}} s_{\text{frac}}$ into integer part $\lfloor x \rfloor$ and fractional part $\{x\} = x - \lfloor x \rfloor \in [0, 1)$. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | **For Radix Point `.`**: Terminating canonical decimal section with no trailing redundant zeros (`'1.5'`, not `'1.500'`). |
| **Kernel Residual ($\ker(q; s)$)** | **For Radix Point `.` in `numeral_character_rows()`**: First, `'.'` has no isolated digit value (`('undefined', 'not-a-decimal-digit')`), yet dropping its index $p_{\mathtt{.}}$ scales the significand by $10^{\text{frac\_len}}$. Second, a finite decimal prefix after `'.'` omits the unwritten tail remainder $r_k / m \cdot 10^{-k}$ unless closed by a periodic reptend cycle (`142857` for $m=7$). |
| **Annihilator ($C \cdot E = 0$) & Closure** | **Orthogonal Null (`u . v = 0`)**: For fixed nonzero $u$, $v \mapsto u \cdot v$ annihilates the $(n-1)$-dimensional orthogonal complement $u^\perp = \{v : u \cdot v = 0\}$. In `maxwell_flux_bound`, when $J \perp E$ or $J = 0$, ohmic work $E \cdot J = 0$ vanishes while transverse Poynting flux $E \times B \ne 0$ propagates. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=1$, excluded $E=115$, $U+E=116$, forbidden joint pairs $\lvert N(R) \rvert = 7722$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Multiplicative order $\mathrm{ord}_p(10)$ giving the decimal period after `.` for $1/p$ ($\gcd(p, 10) = 1$), cyclic 6-digit reptend $142857$ after `0.` in $1/7 = 0.\overline{142857}$ \| **Complementary**: Regular $10$-smooth denominators $2^a 5^b$ where the decimal tail after `.` terminates to `0`, transverse wedge defect $\lvert u \wedge v\rvert^2 = \det G$ nulled by collinear $u \cdot v$ \| `python3 methodologies/implicative_math_engine.py --lookup "OP-DOT"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `.` (`U+002E` = 46 = `0x2E`, 7-bit `0b0101110`, `[7,4,3]` codeword `0x2A`, syndrome `3`, leader `0x04`, 7-bit complement `0x7F ^ 0x2E = 0x51` = `'Q'`); `⋅` (`U+22C5` = 8901 = `0x22C5`, 7-bit `0b1000101`, `[7,4,3]` codeword `0x55`, syndrome `5`, leader `0x10`, 7-bit complement `0x7F ^ 0x45 = 0x3A` = `':'`)

### Domain & Projection Structure

- **Full Domain ($K$)**: Unites the **four realizations of `.` / $\cdot$**: 
  1. **The Radix / Decimal Point `.` (`0x2E = 46`, 10 occurrences in `numeral_character_rows()`)**: Separates the non-negative integer power stratum ($B^i, i \ge 0$, floor quotient `Q`) from the negative fractional power stratum ($B^{-j}, j \ge 1$, scaled remainder sequence $q_r = \lfloor B^j r / m \rfloor$) across physical constant serializations (`h`, `e`, `k`, `N_A`, `G`, `alpha`, `m_p_over_m_e`, `R_inf`, `mu_0`, `G_F`), where `numeral_character_rows()` types `'.'` as `digit_value = ('undefined', 'not-a-decimal-digit')` while retaining its 0-based string position; 
  2. **The Bilinear Inner / Scalar Dot Product `dot(u, v)` (`quantum_gram_bound` $|K|=36$, `maxwell_flux_bound` $|K|=81$, `linear_response_reading` $|K|=81$)**: Contracts two vectors $u, v$ into $u \cdot v = \sum_i u_i v_i$ (or Hermitian $\langle u, v \rangle = \sum_i \overline{u_i} v_i$), bounded by the Gram determinant $\det G = (u \cdot u)(v \cdot v) - (u \cdot v)^2 \ge 0$; 
  3. **The Object / Record Attribute Selector `obj.attr`**: Selects a named projection coordinate from a structured record (`row.primary_reading`); 
  4. **ISO/IEC 40314 MathML `<mn>` Decimal Point Alongside `<mo>&#x22C5;</mo>` Center Dot & `U+2062 INVISIBLE TIMES`**: Separates `.` inside `<mn>6.62607015e-34</mn>` from an infix contraction operator `<mo>&#x22C5;</mo>`.
- **Forward Projection ($q : K \twoheadrightarrow I_p$)**: 1. **For Radix Point `.` (`numeral_character_rows()`)**: Splits a decimal string $s = s_{\text{int}} \mathbin{\mathtt{.}} s_{\text{frac}}$ into integer part $\lfloor x \rfloor$ and fractional part $\{x\} = x - \lfloor x \rfloor \in [0, 1)$. 2. **For Inner Dot Product $u \cdot v$ (`quantum_gram_bound`, $|K|=36$)**: `primary_reading` is the Gram invariant triple `(u . u, v . v, (u . v)^2)` (or scalar work $E \cdot J$ in `maxwell_flux_bound`).
- **Right-Inverse Section ($s : I_p \hookrightarrow K$)**: 1. **For Radix Point `.`**: Terminating canonical decimal section with no trailing redundant zeros (`'1.5'`, not `'1.500'`). 2. **For Inner Dot Product $u \cdot v$**: Collinear positive-aligned section $v = \lambda u$ ($\lambda \ge 0$), where the Gram defect $(u \cdot u)(v \cdot v) - (u \cdot v)^2 = 0$ vanishes identically.
- **Kernel Residual ($\ker(q; s)$)**:
  1. **For Radix Point `.` in `numeral_character_rows()`**: First, `'.'` has no isolated digit value (`('undefined', 'not-a-decimal-digit')`), yet dropping its index $p_{\mathtt{.}}$ scales the significand by $10^{\text{frac\_len}}$. Second, a finite decimal prefix after `'.'` omits the unwritten tail remainder $r_k / m \cdot 10^{-k}$ unless closed by a periodic reptend cycle (`142857` for $m=7$). 
  2. **For Inner Dot Product $u \cdot v$ (`quantum_gram_bound` $|K|=36$ & `maxwell_flux_bound` $|K|=81$)**: The **transverse exterior wedge component** $u \wedge v$ (whose squared norm is $\det G = (u \cdot u)(v \cdot v) - (u \cdot v)^2$ in `quantum_gram_bound` and Poynting cross flux $E \times B$ in `maxwell_flux_bound`) and orthogonal rotation/sign gauge $(u, v) \mapsto (O u, O v)$ ($|H(p)| \in [1, 9], |H(\Omega)| \in [1, 4], U(x; J) \in [0, 7]$).

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

1. **7-Bit Complement Between Radix Point `.` (`0x2E = 46`) and Floor Quotient `'Q'` (`0x51 = 81`)**: `'.'` is `46 = 0b0101110` (`hamming7_return(46)`: `cw = 0x2A = 42 = '*', syn = 3, lead = 4`) and `'Q'` is `81 = 0b1010001` (`hamming7_return(81)`: `cw = 0x55 = 85 = 'U', syn = 3, lead = 4`):

   $$\mathtt{'.'} \;(46) \;\oplus\; \mathtt{'Q'} \;(81) = \mathtt{0x7F} \;(127), \qquad 46 + 81 = 127, \qquad \mathrm{popcount}(46) + \mathrm{popcount}(81) = 4 + 3 = 7.$$

   `Q(x) = b x // m` extracts the integer quotient before the radix point, while `.` opens the fractional remainder expansion ($b x / m = Q(x) \mathbin{\mathtt{.}} d_1 d_2 d_3 \dots$). Moreover, `'.'` (`46`) sits one bit-2 flip from `'*'` (`42 = 0b0101010`), placing both in the same `[7,4,3]` Hamming coset (`cw = 0x2A`).
  2. **Lagrange–Gram Identity ($u \cdot v$ Alongside $u \wedge v$)**: In `quantum_gram_bound` ($|K|=36$), $(u \cdot u)(v \cdot v) = (u \cdot v)^2 + |u \wedge v|^2$, where the transverse defect $|u \wedge v|^2 = \det G$ is returned in `further_reading` (`(u . v, det_G, u, v)`). 
  3. **Float-Free Golden-Ratio Beatty–Wythoff Partition & Spine-$\times$-Midy Reptend Quadrature Across `.`**: Evaluating the irrational slope $\varphi = (1 + \sqrt{5})/2$ across the radix point requires zero floating-point arithmetic: the lower Wythoff floor $\lfloor n\varphi \rfloor$ equals the greatest integer $k \ge n$ satisfying $(2k - n)^2 < 5n^2$, paired with $\lfloor n\varphi^2 \rfloor - \lfloor n\varphi \rfloor = n$. For rational composite reptends across `.`, at $(m = 57 = 3 \times 19,\, b = 10)$ the period-$18$ remainder orbit $r_s = 10^s \bmod 57$ holds a constant $\bmod\,3$ spine $r_s \equiv 1 \pmod 3$ alongside a $\bmod\,19$ Midy half-turn $(r_s \bmod 19) + (r_{s+9} \bmod 19) = 19$ ($F = 503$, $g_{\mathrm{NOT}} = 252$ unattained gaps).

### Co-Present Coordinates Across the Shared Scene

1. In `numeral_character_rows()` (165 rows), the 10 occurrences of `'.'` partition each decimal string into integer digits ($10^k, k \ge 0$) and fractional digits ($10^{-k}, k \ge 1$), working alongside `'e'` (exponent shift) and `'-'` (sign) so the exact rational value is reconstructed without floating-point rounding. 2. In `maxwell_flux_bound` ($|K|=81$), `primary_reading` `(E . J, E^2 + B^2)` pairs with `further_reading` `(E x B, E, B)`.

### Involutions, Complements & Annihilators

$$\mathtt{'.'} \;(\mathtt{0x2E} = 46 = \mathtt{0b0101110}) \;\oplus\; \mathtt{'Q'} \;(\mathtt{0x51} = 81 = \mathtt{0b1010001}) = \mathtt{0x7F} \;(127),$$

with `hamming7_return(46) = (0x2A '*', syn=3, lead=4)` and `hamming7_return(81) = (0x55 'U', syn=3, lead=4)`, so their `[7,4,3]` codewords also flip (`'*' ^ 'U' = 0x7F`) with shared syndrome `3`.

## 4. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:alphabet_encoding_return`, $|K| = 117$)**: Evaluating Observation 1 at anchor `('Q', 81)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 115$ states ($M(x) = 116$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -113$ across $[-115, -113]$):

$$U(x; a) + E(x; a) = 1 + 115 = 116 = M(x), \qquad \frac{1}{116} + \frac{115}{116} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `('Q', 81)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 1, 0, 115)` (summing to `|K| = 117`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor); `U_min = 0 < U_max = 1` (mixed regular/singular rank-drop seam across `K`). Caseless numerals (`0..9`), punctuation, and technical variants (`VAR-*`) already sit at null primary aliasing (`U = 0`, singleton fiber), whereas ordinary Latin and Greek letters form 2-state uppercase/lowercase fibers (`U = 1`, bit-5 `0x20` shift) until Observation 2 restores exact codepoints. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `7839` marginal output combinations, only `117` occur on valid states, leaving **`|N(R)| = 7722` impossible joint pairs** (for instance `(('case-family', 'Latin', 'Q'), (('LAT-A', 'Channel Admission, Coordinate Frame Datum & Case Bit Split'), ('Latin', 'upper', 'A'), ('discrete-codepoint', 65))), (('case-family', 'Latin', 'Q'), (('LAT-A', 'Channel Admission, Coordinate Frame Datum & Case Bit Split'), ('Latin', 'lower', 'A'), ('discrete-codepoint', 97)))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:alphabet_encoding_return` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 7722$ inadmissible `(Obs 1, Obs 2)` pairs (`7839 - 117 = 7722`). Minimal cross-boundary interaction requires `1` bit(s) from Observation 2 ($\lceil \log_2(2) \rceil = 1$ across $U \in [0, 1]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:alphabet_encoding_return` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:alphabet_encoding_return`, Observation 1 fiber size reaches `|H(p)| <= 2` (with `U(x; a) = 1` here and `U <= 1` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:alphabet_encoding_return`).
- **Verified Equation Domains**:
  - **`interaction_constitution:alphabet_encoding_return`** (`|K| = 117`, attained output pairs `|A(R)| = 117`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 67 x 117 = 7839`, **impossible joint pairs `|N(R)| = 7722`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [116, 116]`, contrast `D in [-115, -113]`. Anchor `('Q', 81)` -> `Obs 1 = ('case-family', 'Latin', 'Q')`, `Obs 2 = (('LAT-Q', 'Floor Quotient, Query Channel & Complementary Projector'), ('Latin', 'upper', 'Q'), ('discrete-codepoint', 81))` (`|H(p)|=2`, `E=115`, `|H(Omega)|=1`, `U=1`, `M=116`, `D=-113`).
  - **`interaction_constitution:quantum_gram_bound`** (`|K| = 36`, attained output pairs `|A(R)| = 15`, `unique_occurrence_by_state = False`, marginal grid `|U(R)| = 9 x 7 = 63`, **impossible joint pairs `|N(R)| = 48`**): `|H(p)| in [1, 9]`, `|H(f)| in [2, 15]`, `|H(Omega)| in [1, 4]`, aliases `U in [0, 7]`, span `M in [32, 35]`, contrast `D in [-34, -18]`. Anchor `('gram', ((1, 0), (1, 0)), ((0, 1), (1, 0)))` -> `Obs 1 = (2, 2)`, `Obs 2 = (1, 1)` (`|H(p)|=9`, `E=27`, `|H(Omega)|=2`, `U=7`, `M=34`, `D=-18`).
  - **`interaction_constitution:maxwell_flux_bound`** (`|K| = 81`, attained output pairs `|A(R)| = 10`, `unique_occurrence_by_state = False`, marginal grid `|U(R)| = 5 x 5 = 25`, **impossible joint pairs `|N(R)| = 15`**): `|H(p)| in [1, 32]`, `|H(f)| in [4, 33]`, `|H(Omega)| in [1, 16]`, aliases `U in [0, 20]`, span `M in [65, 80]`, contrast `D in [-79, -17]`. Anchor `((-1, 0), (0, -1))` -> `Obs 1 = 2`, `Obs 2 = 1` (`|H(p)|=24`, `E=57`, `|H(Omega)|=4`, `U=20`, `M=77`, `D=-33`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`OP-DOT`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 115` excluded (distinct from 7-bit complement `0x7F ^ 0x2E = 0x51` = `'Q'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 1` unresolved (`U in [0, 1]`, `U + E = 116 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 7722$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 117 \hookrightarrow K'$; 12-bit vector `0x57B` (`256/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`, `A10_MULTI_SCENE_ROLE`; attribute `A2_EVEN_PARITY_INDEX` is `0` here and `1` at [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](../CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md)) |

## 5. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md`](00_OPERATOR_SYMBOLOGY_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: scalar and inner product, positional radix decomposition, index vs. value distinction, `ISO/IEC 40314` (`<mn>` decimal separator & `U+2062`), `ISO 80000-2` (radix marker & $\mathbf{a} \cdot \mathbf{b}$)
- **Typed Greek Operations**: `Iota_incidence` ($\mathrm{wt}(u \mathbin{\&} v)$ inner overlap over $\mathbb{F}_2$), `Gamma_overlap`, `rho` (`(b*r) // m` & `(b*r) % m` fractional radix expansion)
- **Latin & Companion Roles**: [`LAT-Q`](../FIELDS/03_ARITHMETIC/LAT_Q_DOSSIER.md), [`FOUNDATIONAL-Q`](../Q/Q_DOSSIER.md) (7-bit complement `'.' ^ 'Q' = 0x7F`, `46 + 81 = 127`), [`LAT-D`](../FIELDS/05_NOTATION/LAT_D_DOSSIER.md) (inner dot product), [`DIGIT-0`](../NUMERALS/NUM_00_ZERO_VACUUM_APEX_AND_SEAM_DOSSIER.md)..[`DIGIT-9`](../NUMERALS/NUM_09_NINE_DECIMAL_WALL_AND_SEAM_COMPLEMENT_DOSSIER.md) (`numeral_character_rows()`)
- **Verified Equation Domains**: `interaction_constitution:alphabet_encoding_return`, `interaction_constitution:quantum_gram_bound`, `interaction_constitution:maxwell_flux_bound`
- **Primary Integer & Combinatorial Invariants**: Multiplicative order $\mathrm{ord}_p(10)$ giving the decimal period after `.` for $1/p$ ($\gcd(p, 10) = 1$), cyclic 6-digit reptend $142857$ after `0.` in $1/7 = 0.\overline{142857}$
- **Complementary & Kernel Invariants**: Regular $10$-smooth denominators $2^a 5^b$ where the decimal tail after `.` terminates to `0`, transverse wedge defect $\lvert u \wedge v\rvert^2 = \det G$ nulled by collinear $u \cdot v$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('Q', 81)` in `interaction_constitution:alphabet_encoding_return` ($|K| = 117$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 2$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:alphabet_encoding_return`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`OP-DOT`)**: What observable $O(\text{role}; x)$ and variation law does `OP-DOT` evaluate on `interaction_constitution:alphabet_encoding_return`, and how does its 7-bit mirror `0x7F ^ 0x2E` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ and $E(x; a) = |K| - |H(p)| = 117 - 2 = 115$, with $1 + 115 = 116 = M(x)$ (`1/116 + 115/116 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 7839$ marginal grid combinations, $|A(R)| = 117$ occur, leaving **$|N(R)| = 7722$** impossible joint output pairs.
- **Answer 3**: `OP-DOT` evaluates `O(DOT; m, b, x) = floor(b*x/m) . d_1 d_2 ... (0D radix seam separating integer Q from fractional R; U = 0 glyph)` with variation law `'.' (0x2E) ^ 'Q' (0x51) == 0x7F; inner product u . v = 0 certifies orthogonality without forcing v = 0`. Its 7-bit ASCII mirror is `0x7F ^ 0x2E = 0x51` (`81` = `'Q'`, `46 + 81 = 127`, bit weight `4 + 3 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 115`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [OP-17 =](OP_17_EQUAL_EQUIPOISE_KERNEL_DOSSIER.md) · **[Operators & Punctuation](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [OP-19 ;](OP_19_SEMICOLON_SCENE_HEADER_AND_STRATUM_SEAM_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
