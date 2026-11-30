# Numeral `NUM-HEX-BRIDGE` (`A..F & 0/G`) — Hexadecimal Digits 10..15, 0/G Slot-15 Fork, Kernel Chart & Unimodular 16x16 H_16

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Numerals & Radix](README.md)** · ← [Digit 9](NUM_09_NINE_DECIMAL_WALL_AND_SEAM_COMPLEMENT_DOSSIER.md) \| [Reptend 142857](NUM_11_REPTEND_CARRY_AND_RADIX_DILATION_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: Hexadecimal & 16-Place Display Dossier (`10..15`, `123456789ABCDEF` `0/G`, `hamming7_kernel_chart` & Unimodular $16 \times 16$ `integer_h_prime_matrix()`)

## 1. Misunderstanding Addressed, Intuition & Concrete Witness

- **Misunderstanding Addressed:** Treating ordinal slot position (`index = 15`) as if it guaranteed numeric validity (`0` vs. `'G'`), or assuming the 4 bit rows and 6 prime valuations (`10` rows) span a full unimodular `16 x 16` integer basis without adding the `6` composite/zero rows `(9, 10, 12, 14, 15, 0)`.
- **Space Bridged:** Between 16-slot display position and hexadecimal value (`0..15` vs. `not-a-hexadecimal-digit`), and between a 10-row prime/bit projection (leaving a 6D integer kernel) and the unimodular `16 x 16` matrix `H_16` (`|det| = 1`).
- **Concrete Picture (`16-Slot Ruler` & `6 Missing Rows of H_16`):**
  1. Compare `123456789ABCDEF0` and `123456789ABCDEFG`: slots `0..14` carry digits `1..F`, while at slot `15` `'0'` wraps modulo `16` whereas `'G'` returns `('undefined', 'not-a-hexadecimal-digit')`.
  2. On addresses `1..15, 0`, the `4` binary bit rows plus `6` prime valuations (`p in {2,3,5,7,11,13}`) resolve `1, 2, 3, 4, 5, 6, 7, 8, 11, 13`—leaving the exact 6-dimensional kernel `(9, 10, 12, 14, 15, 0)` that completes `H_16` to `|det| = 1`.
- **Reason:** Positional index `15` does not encode radix membership, and prime powers `9 = 3^2` or higher composites `10, 12, 14, 15` plus `0` are linearly independent of the 10-row bit/prime-support basis.
- **Failing Twin:** Coercing `'G'` at slot `15` to `0` or `16` breaks hex validation; dropping the 6 residual rows `(9, 10, 12, 14, 15, 0)` leaves a 6D kernel.
- **7-Bit Complement & Parity Geometry:** `0x41` (`'A'`) $\oplus \mathtt{0x7F} = \mathtt{0x3E}$ (`'>'`; `65 + 62 = 127`, bit-weights `2 + 5 = 7`) — fixed-width bitwise duality, distinct from carrier exclusion ($E = 115$).

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Arithmetic · Logic · Description) |
|---|---|---|
| **`NUM-HEX-BRIDGE`** | Treats hexadecimal numerals `0..F` and slot-16 sentinel `'G'` as an unindexed scalar representation independent of its modular carry seat; folds case or compatibility glyphs together without recording the omitted case bit or codepoint branch. | Prevents out-of-radix boundary errors (`'G'` coerced to `16` or `0`) in hexadecimal decoders and 16-lane lookup tables. |

- **Minimal Executable Witness (`interaction_constitution:alphabet_encoding_return`, $|K| = 117$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `('A', 65)` retains $|H(p)| = 2$ compatible candidates (`1` reference state + **$U = 1$ unresolved aliases**) and leaves **$E = 115$ excluded states** ($U + E = 1 + 115 = 116 = M(x)$), with **$|N(R)| = 7722$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 1$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "NUM-HEX-BRIDGE"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('A', 65)` | `('case-family', 'Latin', 'A')` | `('LAT-A', 'Latin:upper:A', cp=65)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('a', 97)` | `('case-family', 'Latin', 'A')` | `('LAT-A', 'Latin:lower:A', cp=97)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('B', 66)` | `('case-family', 'Latin', 'B')` | `('LAT-B', 'Latin:upper:B', cp=66)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('C', 67)` | `('case-family', 'Latin', 'C')` | `('LAT-C', 'Latin:upper:C', cp=67)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`NUM-HEX-BRIDGE`) |
|---|---|
| **Identifier & Notation** | `NUM-HEX-BRIDGE` (`A..F & 0/G`) — **Hexadecimal & 16-Place Display Dossier** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x41` (`65`, `0b1000001`, 4-bit codeword `1010`) $\leftrightarrow$ `0x3E` (`62` = `'>'`; `65 + 62 = 127`, bit weight `2 + 5 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:alphabet_encoding_return` ($\lvert K \rvert = 117$, $\lvert H(p) \rvert \in [1, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('A', 65)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `16-slot display strings '123456789ABCDEF0' vs '123456789ABCDEFG' & 4-bit nibbles {0..15}` \| **Evaluation**: `O(HEX; slot) = hex_value in {0..15} on '0'..'F' vs ('undefined', 'not-a-hexadecimal-digit') on 'G'` \| **Difference**: `Separates 0-based slot index (0..15) from numeric value (1..15, 0) and out-of-radix sentinel 'G'` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | `symbol_pointer_rows` tuple `(symbol, position, role, hexadecimal, equation_refs, native_form)`. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | `hamming7_kernel_chart(digits)` mapping $\{0..15\} \leftrightarrow \ker(L) \subset \mathbb{F}_2^7$ linearly under XOR. |
| **Kernel Residual ($\ker(q; s)$)** | Position `15` merges `'0'` and `'G'` without hex tag; omitting 6 residual rows leaves a 6D kernel in $H_{16}$. |
| **Annihilator ($C \cdot E = 0$) & Closure** | Top $10 \times 16$ submatrix of $H_{16}$ has a 6D integer kernel on `(9, 10, 12, 14, 15, 0)` closed by rows `10..15`. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=1$, excluded $E=115$, $U+E=116$, forbidden joint pairs $\lvert N(R) \rvert = 7722$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Hexadecimal nibble cardinality $2^4 = 16$, unimodular divisor-bit determinant $\lvert \det H_{16}\rvert = 1$, binomial subset sum $\sum_k \binom{4}{k} = 16$ \| **Complementary**: Odd-digit-only base-10 integers, non-hexadecimal alphabetic labels (`'G'..'Z'`) \| `python3 methodologies/implicative_math_engine.py --lookup "NUM-HEX-BRIDGE"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

### Numeral Identity, Nine's-Complement & Constant Census

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `A` (`U+0041` = 65 = `0x41`, 7-bit `0b1000001`, `[7,4,3]` `cw=0x61, syn=6, lead=0x20`, 7-bit complement `0x7F ^ 0x41 = 0x3E` = `'>'`); `B` (`U+0042` = 66 = `0x42`, 7-bit `0b1000010`, `[7,4,3]` `cw=0x52, syn=5, lead=0x10`, 7-bit complement `0x7F ^ 0x42 = 0x3D` = `'='`); `C` (`U+0043` = 67 = `0x43`, 7-bit `0b1000011`, `[7,4,3]` `cw=0x4B, syn=4, lead=0x08`, 7-bit complement `0x7F ^ 0x43 = 0x3C` = `'<'`); `D` (`U+0044` = 68 = `0x44`, 7-bit `0b1000100`, `[7,4,3]` `cw=0x4C, syn=4, lead=0x08`, 7-bit complement `0x7F ^ 0x44 = 0x3B` = `';'`); `E` (`U+0045` = 69 = `0x45`, 7-bit `0b1000101`, `[7,4,3]` `cw=0x55, syn=5, lead=0x10`, 7-bit complement `0x7F ^ 0x45 = 0x3A` = `':'`); `F` (`U+0046` = 70 = `0x46`, 7-bit `0b1000110`, `[7,4,3]` `cw=0x66, syn=6, lead=0x20`, 7-bit complement `0x7F ^ 0x46 = 0x39` = `'9'`); `0` (`U+0030` = 48 = `0x30`, 7-bit `0b0110000`, `[7,4,3]` `cw=0x34, syn=3, lead=0x04`, 7-bit complement `0x7F ^ 0x30 = 0x4F` = `'O'`); `G` (`U+0047` = 71 = `0x47`, 7-bit `0b1000111`, `[7,4,3]` `cw=0x07, syn=7, lead=0x40`, 7-bit complement `0x7F ^ 0x47 = 0x38` = `'8'`)
- **Nine's-Complement ($C_9(d) = 9 - d$) & `(7, 10)` Status**: On 4-bit hex values `0..15`, bitwise complement `15 ^ x` equals arithmetic complement `15 - x`, partitioning the 4-element nilpotent kernel $\mathrm{im}(N) = \ker(N) = \{0, 6, 9, 15\}$ of the order-6 `[8,4,4]` action into two 15's-complement pairs: `(0, 15)` (`0b0000`, `0b1111`) and `(6, 9)` (`0b0110`, `0b1001`, whose base-10 partner relation uses $6 + 3 = 9$ and $9 + 0 = 9$).
- **Physical Constant Character Census (`numeral_character_rows()`, 165 total)**: In `numeral_character_rows()`, the non-digit symbols `'.'` (10 occurrences), `'e'` (9 occurrences, exponent `10^k`, [`LAT-E`](../FIELDS/08_PHYSICS/LAT_E_DOSSIER.md)), and `'-'` (8 occurrences, negative exponent sign) join the `'0'..'9'` digits (138 occurrences) to make all $138 + 27 = 165$ character occurrences across the 13 physical constants.

### Five-Axis Scaling Profile (Scale, Phase, Gap Space, Carry Time & Unimodular Matrix)

- **Ordinal Display-Fork Scaling (`symbol_pointer_rows('0')` vs. `symbol_pointer_rows('G')`)**: The two 16-character strings `'123456789ABCDEF0'` and `'123456789ABCDEFG'` place `'1'..'9'` at 0-based indices `0..8`, `'A'..'F'` at indices `9..14` (reading `('defined', 10)` .. `('defined', 15)`), and at **position `15`** place either **`'0'`** (`('defined', 0)`, [`DIGIT-0`](NUM_00_ZERO_VACUUM_APEX_AND_SEAM_DOSSIER.md)) or **`'G'`** (`('undefined', 'not-a-hexadecimal-digit')`, [`LAT-G`](../FIELDS/04_NUMERALS_AND_CODES/LAT_G_DOSSIER.md)). Thus `'0'` and `'G'` agree on ordinal index `15` while disagreeing on hexadecimal value and equation references—proving that shared slot address does not imply shared numeric or operational value.
- **Kernel Chart Scaling (`hamming7_kernel_chart(digits)`)**: Placing the 4 bits of a hex digit `digits in 0..15` at free seats `(3, 5, 6, 7)` and solving parity at `(1, 2, 4)` defines an XOR-linear bijection $C : \{0..15\} \stackrel{\sim}{\to} \ker(L) \subset \mathbb{F}_2^7$ with $C(a \oplus b) = C(a) \oplus C(b)$ (preserving digit XOR, not integer addition).
- **Unimodular 16-Address Matrix Scaling (`integer_h_prime_matrix()`, $16 \times 16$, $|\det| = 1$)**: Over `labels = (1, 2, ..., 15, 0)`, `integer_h_prime_matrix()` stacks **Rows 0..3** (the 4 binary bit totals `(n >> bit) & 1`), **Rows 4..9** (the 6 prime valuations $\nu_p(n)$ for $p \in \{2, 3, 5, 7, 11, 13\}$), and **Rows 10..15** (the 6 explicit indicator rows for `(9, 10, 12, 14, 15, 0)`, namely $9=3^2$, $10=2\cdot 5$, $12=2^2\cdot 3$, $14=2\cdot 7$, $15=3\cdot 5$, and $0$), yielding an exact unimodular $16 \times 16$ integer matrix ($|\det| = 1$).

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System
**Why `(9, 10, 12, 14, 15, 0)` Are the Exact 6 Residual Rows Needed for Unimodular $H_{16}$**: Among the 16 column labels `1..15, 0`, the 4 bit rows and 6 prime valuations ($p = 2, 3, 5, 7, 11, 13$) form $4 + 6 = 10$ rows. Those 10 rows independently resolve `1` (unit), `2, 4, 8` (powers of 2), `3, 5, 7, 11, 13` (odd primes), and `6 = 2 * 3` (first mixed composite); the remaining $16 - 10 = 6$ addresses are `(9, 10, 12, 14, 15, 0)`, whose 6 explicit indicator rows complete the unimodular $\mathbb{Z}$-basis ($|\det| = 1$).

### Co-Present Coordinates Across the Shared Scene
`symbol_equation_rows('0') + symbol_equation_rows('G')` traces every slot in `123456789ABCDEF` (`0/G`) across both the verified equation scenes (for `A..G`) and the 165 `numeral_character_rows()` entries (for `0..9`), bridging the Latin and Numeral dossiers.

### Bitwise & Nine's-Complement Involutions
Under 7-bit bitwise complement `0x7F ^ c`, the 10 decimal digits `'0'..'9'` (`0x30..0x39`) map in reverse order onto `'O'..'F'` (`0x4F..0x46`): `'0' <-> 'O'` (`48 + 79 = 127`), `'8' <-> 'G'` (`56 + 71 = 127`, pairing the `0/G` display partners), and `'9' <-> 'F'` (`57 + 70 = 127`, pairing the decimal ceiling `9` with the hex ceiling `15`).

## 4. `256 = 136 + 120` 4-Qubit Pauli Symplectic Boson–Fermion Split & Contragredient Invariance

Across $16 \times 16 = 256$ 4-qubit Pauli operators $P_{x, \alpha} = X^x Z^\alpha$ indexed by $(x, \alpha) \in \mathbb{F}_2^4 \times \mathbb{F}_2^4$ ($X^x Z^\alpha = (-1)^{x \cdot \alpha} Z^\alpha X^x$), transpose/time-reversal parity $P_{x, \alpha}^T = (-1)^{x \cdot \alpha} P_{x, \alpha}$ partitions all **`256` operators** into **`136` symmetric two-boson operators** and **`120` skew-symmetric/skew-Hermitian two-fermion operators**:

$$256 \;=\; \binom{17}{2} + \binom{16}{2} \;=\; 136 + 120, \qquad x \cdot \alpha \equiv 0 \pmod 2 \;\;(136\text{ symmetric}) \quad\text{vs.}\quad x \cdot \alpha \equiv 1 \pmod 2 \;\;(120\text{ skew}).$$

- **Exact Fiber Count (`1 + 15 x 9` vs. `0 + 15 x 8`)**: At $x = 0$, all $16$ pure-$Z$ operators satisfy $0 \cdot \alpha = 0$; at each of the $15$ nonzero $x \in \mathbb{F}_2^4 \setminus \{0\}$, the hyperplane $x \cdot \alpha \equiv 0 \pmod 2$ contains $8$ elements ($16 + 15 \times 8 = 136 = \binom{17}{2}$, matching symmetric two-boson bilinears on $16 + 1$ modes or $1 + 135$) while the affine coset $x \cdot \alpha \equiv 1 \pmod 2$ contains $8$ elements ($15 \times 8 = 120 = \binom{16}{2}$, matching Majorana/fermion wedge bilinears $\gamma_i \gamma_j$ for $1 \le i < j \le 16$).
- **Contragredient `GL_4(F_2)` Invariance (`evaluation order`)**: Under any invertible linear change of 4-qubit coordinates $T \in \mathrm{GL}_4(\mathbb{F}_2)$ (`|GL_4(F_2)| = 20,160`), transforming shift $x \mapsto T x$ and phase $\alpha \mapsto T^{-T}\alpha$ contragrediently FIRST preserves $(T x) \cdot (T^{-T}\alpha) = x^T T^T T^{-T}\alpha = x \cdot \alpha \pmod 2$ identically across all `256` operators, whereas co-transforming $(T x, T\alpha)$ introduces the parity defect $x^T(T^T T - I_4)\alpha \pmod 2$ whenever $T$ is non-orthogonal.

## 5. Ambiguity Resolution, Boundary Cases & Scope Limits

- **Distinguishability Partition (`interaction_constitution:alphabet_encoding_return`, $|K| = 117$)**: Evaluating Observation 1 at anchor `('A', 65)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 115$ states ($M(x) = 116$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -113$ across $[-115, -113]$):

$$U(x; a) + E(x; a) = 1 + 115 = 116 = M(x), \qquad \frac{1}{116} + \frac{115}{116} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `('A', 65)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 1, 0, 115)` (summing to `|K| = 117`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor); `U_min = 0 < U_max = 1` (mixed regular/singular rank-drop seam across `K`). Caseless numerals (`0..9`), punctuation, and technical variants (`VAR-*`) already sit at null primary aliasing (`U = 0`, singleton fiber), whereas ordinary Latin and Greek letters form 2-state uppercase/lowercase fibers (`U = 1`, bit-5 `0x20` shift) until Observation 2 restores exact codepoints. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `7839` marginal output combinations, only `117` occur on valid states, leaving **`|N(R)| = 7722` impossible joint pairs** (for instance `(('case-family', 'Latin', 'A'), (('LAT-B', 'Radix Base, Buffer Capacity & Bridge Coupling'), ('Latin', 'upper', 'B'), ('discrete-codepoint', 66))), (('case-family', 'Latin', 'A'), (('LAT-B', 'Radix Base, Buffer Capacity & Bridge Coupling'), ('Latin', 'lower', 'B'), ('discrete-codepoint', 98)))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:alphabet_encoding_return` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 7722$ inadmissible `(Obs 1, Obs 2)` pairs (`7839 - 117 = 7722`). Minimal cross-boundary interaction requires `1` bit(s) from Observation 2 ($\lceil \log_2(2) \rceil = 1$ across $U \in [0, 1]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:alphabet_encoding_return` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:alphabet_encoding_return`, Observation 1 fiber size reaches `|H(p)| <= 2` (with `U(x; a) = 1` here and `U <= 1` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:alphabet_encoding_return`).
- **Additional Domain Note**: Shared 0-based position `15` merges `'0'` and `'G'` unless hexadecimal validity is retained alongside ordinal position, and dropping the 6 residual rows `(9, 10, 12, 14, 15, 0)` from `integer_h_prime_matrix()` leaves a 6-dimensional kernel.
- **Verified Equation Domains**:
  - **`interaction_constitution:alphabet_encoding_return`** (`|K| = 117`, attained joint outputs `|A(R)| = 117`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 67 x 117 = 7839`, impossible joint pairs `|N(R)| = 7722`): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [0, 1]`, `M in [116, 116]`, `D in [-115, -113]`. Anchor `('A', 65)` -> `Obs 1 = ('case-family', 'Latin', 'A')`, `Obs 2 = (('LAT-A', 'Channel Admission, Coordinate Frame Datum & Case Bit Split'), ('Latin', 'upper', 'A'), ('discrete-codepoint', 65))` (`|H(p)| = 2`, `E = 115`, `|H(Omega)| = 1`, `U = 1`, `M = 116`, `D = -113`).
  - **`magnetic:section_independent_calibration`** (`|K| = 32`, attained joint outputs `|A(R)| = 32`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 16 x 32 = 512`, impossible joint pairs `|N(R)| = 480`): `|H(p)| in [2, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [1, 1]`, `M in [31, 31]`, `D in [-28, -28]`. Anchor `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` -> `Obs 1 = (2, -10/3, -4/3, -2, -4, 0, 21)`, `Obs 2 = ((1, -5/2, -1, -1, -2, 0, 21/2), (1, -5/6, -1/3, -1, -2, 0, 21/2))` (`|H(p)| = 2`, `E = 30`, `|H(Omega)| = 1`, `U = 1`, `M = 31`, `D = -28`).
  - **`interaction_constitution:dependent_constants`** (`|K| = 16`, attained joint outputs `|A(R)| = 16`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 2 x 16 = 32`, impossible joint pairs `|N(R)| = 16`): `|H(p)| in [8, 8]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [7, 7]`, `M in [15, 15]`, `D in [0, 0]`. Anchor `(1/137, 1, 1, 1)` -> `Obs 1 = 1`, `Obs 2 = (1/137, 2/137, 137/2)` (`|H(p)| = 8`, `E = 8`, `|H(Omega)| = 1`, `U = 7`, `M = 15`, `D = 0`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`NUM-HEX-BRIDGE`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 115` excluded (distinct from 7-bit complement `0x7F ^ 0x41 = 0x3E` = `'>'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 1` unresolved (`U in [0, 1]`, `U + E = 116 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 7722$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 117 \hookrightarrow K'$; 12-bit vector `0x57F` (`512/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A2_EVEN_PARITY_INDEX`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`, `A10_MULTI_SCENE_ROLE`; all 12 specimen attributes active) |

## 6. Related Dossiers, Closed-Form Sequences & Quick Verification

- **Display Fork Partners**: [`DIGIT-0`](NUM_00_ZERO_VACUUM_APEX_AND_SEAM_DOSSIER.md) (`('defined', 0)`) vs. [`LAT-G`](../FIELDS/04_NUMERALS_AND_CODES/LAT_G_DOSSIER.md) (`('undefined', 'not-a-hexadecimal-digit')`)
- **Latin & Concept Counterparts**: [`LAT-A`](../FIELDS/07_LINGCODE/LAT_A_DOSSIER.md)..[`LAT-F`](../FIELDS/04_NUMERALS_AND_CODES/LAT_F_DOSSIER.md) (`10..15` hex digits), [`LAT-G`](../FIELDS/04_NUMERALS_AND_CODES/LAT_G_DOSSIER.md) (`('undefined', 'not-a-hexadecimal-digit')` at position 15), [`DIGIT-0`](NUM_00_ZERO_VACUUM_APEX_AND_SEAM_DOSSIER.md) (`('defined', 0)` at position 15)
- **Greek Operation Interlocks**: `sigma` (`width = 4`, $0..15$), `kappa` & `epsilon` (16 codewords in $\ker L$), `Phi` & `phi` (totient/divisors on `1..15`), `nu_p` ($p \in \{2,3,5,7,11,13\}$)
- **Arithmetic & Logical Operators**: `symbol_pointer_rows`, `symbol_equation_rows`, XOR-linear `hamming7_kernel_chart` (`C(a XOR b) = C(a) XOR C(b)`), unimodular $16 \times 16$ `integer_h_prime_matrix()`
- **Numeral Atlas & Master Index**: [`00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md`](00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Primary Integer & Combinatorial Invariants**: Hexadecimal nibble cardinality $2^4 = 16$, unimodular divisor-bit determinant $|\det H_{16}| = 1$, binomial subset sum $\sum_k \binom{4}{k} = 16$
- **Complementary & Kernel Invariants**: Odd-digit-only base-10 integers, non-hexadecimal alphabetic labels (`'G'..'Z'`)

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('A', 65)` in `interaction_constitution:alphabet_encoding_return` ($|K| = 117$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 2$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:alphabet_encoding_return`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`NUM-HEX-BRIDGE`)**: What observable $O(\text{role}; x)$ and variation law does `NUM-HEX-BRIDGE` evaluate on `interaction_constitution:alphabet_encoding_return`, and how does its 7-bit mirror `0x7F ^ 0x41` differ from carrier exclusion?
4. **`256 = 136 + 120` 4-Qubit Pauli Symplectic Split**: How does $x \cdot \alpha \pmod 2$ partition $\mathbb{F}_2^4 \times \mathbb{F}_2^4$, and why is $(x, \alpha) \mapsto (T x, T^{-T}\alpha)$ invariant across all $T \in \mathrm{GL}_4(\mathbb{F}_2)$?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ and $E(x; a) = |K| - |H(p)| = 117 - 2 = 115$, with $1 + 115 = 116 = M(x)$ (`1/116 + 115/116 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 7839$ marginal grid combinations, $|A(R)| = 117$ occur, leaving **$|N(R)| = 7722$** impossible joint output pairs.
- **Answer 3**: `NUM-HEX-BRIDGE` evaluates `O(HEX; slot) = hex_value in {0..15} on '0'..'F' vs ('undefined', 'not-a-hexadecimal-digit') on 'G'` with variation law `Separates 0-based slot index (0..15) from numeric value (1..15, 0) and out-of-radix sentinel 'G'`. Its 7-bit ASCII mirror is `0x7F ^ 0x41 = 0x3E` (`62` = `'>'`, `65 + 62 = 127`, bit weight `2 + 5 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 115`) depends strictly on the declared domain $K$.
- **Answer 4**: For $x = 0$ all `16` vectors $\alpha$ have $x \cdot \alpha = 0$, and for each of the `15` nonzero $x$ exactly `8` vectors $\alpha$ have $x \cdot \alpha \equiv 0$ and `8` have $x \cdot \alpha \equiv 1$, yielding $16 + 120 = 136 = \binom{17}{2}$ symmetric two-boson Paulis and $15 \times 8 = 120 = \binom{16}{2}$ skew two-fermion Paulis; contragredient pairing satisfies $(Tx)^T(T^{-T}\alpha) = x^T(T^T T^{-T})\alpha = x \cdot \alpha \pmod 2$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Digit 9](NUM_09_NINE_DECIMAL_WALL_AND_SEAM_COMPLEMENT_DOSSIER.md) · **[Numerals & Radix](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [Reptend 142857](NUM_11_REPTEND_CARRY_AND_RADIX_DILATION_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
