# `GR-omicron` (`ο / Ο`) — Cross-Script Homograph Witness & Pre-Seam Greek Case Boundary

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 05 · Notation](README.md)** · ← [LAT-V (v/V)](LAT_V_DOSSIER.md) \| [VAR-* (6 Variants & ς)](VAR_TECHNICAL_BRANCHES_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`GR-omicron`)**: Anchors the contextual origin label just below the `pi` hex boundary (`U+039F / U+03BF`, where `lower ^ upper` still equals `32`), marking zero-order or little-o negligible remainder terms in `alphabet_encoding_return`.
- **7-Bit Complement & Parity Geometry**: `0x3F` ('?') $\oplus \mathtt{0x7F} = \mathtt{0x40}$ ('@'; `63 + 64 = 127`, bit-weights `6 + 1 = 7`) — distinct from carrier exclusion ($E = 115$).
- **Concrete Picture (`GR-omicron` on `alphabet encoding return`)**: On a page or screen, Greek Omicron `Ο` (`U+039F`), Latin `O` (`U+004F`), and digit `0` (`U+0030`) can look like identical ovals; `alphabet_encoding_return` separates their scripts immediately while leaving `Ο/ο` as a 2-state case pair (`U = 1`) resolved by codepoint.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`GR-omicron`** | Assigns Greek `omicron` across domains without tracking its Unicode case-bit seam; folds case or compatibility glyphs together without recording the omitted case bit or codepoint branch. | Marks the exact codepoint threshold (`U+039F / U+03BF`) where single-bit `0x20` XOR case toggling still holds prior to the `U+03A0` block carry. |

- **Minimal Executable Witness (`interaction_constitution:alphabet_encoding_return`, $|K| = 117$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `('U+03BF', 959)` retains $|H(p)| = 2$ compatible candidates (`1` reference state + **$U = 1$ unresolved aliases**) and leaves **$E = 115$ excluded states** ($U + E = 1 + 115 = 116 = M(x)$), with **$|N(R)| = 7722$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 1$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "GR-omicron"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('U+03BF', 959)` | `('case-family', 'Greek', 'omicron')` | `('GR-omicron', 'Greek:lower:omicron', cp=959)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('U+039F', 927)` | `('case-family', 'Greek', 'omicron')` | `('GR-omicron', 'Greek:upper:omicron', cp=927)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('A', 65)` | `('case-family', 'Latin', 'A')` | `('LAT-A', 'Latin:upper:A', cp=65)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('B', 66)` | `('case-family', 'Latin', 'B')` | `('LAT-B', 'Latin:upper:B', cp=66)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`GR-omicron`) |
|---|---|
| **Identifier & Notation** | `GR-omicron` (ο / Ο) — **Cross-Script Homograph Witness & Pre-Seam Greek Case Boundary** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x3F` (`63`, `0b0111111`, 4-bit codeword `1100`) $\leftrightarrow$ `0x40` (`64` = `'@'`; `63 + 64 = 127`, bit weight `6 + 1 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:alphabet_encoding_return` ($\lvert K \rvert = 117$, $\lvert H(p) \rvert \in [1, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('U+03BF', 959)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(glyph, codepoint) in glyph_multiplex_rows (\|K\| = 117; U+039F = 927, U+03BF = 959)` \| **Evaluation**: `O(omicron) = ('case-family', 'Greek', 'omicron') paired with ('discrete-codepoint', cp)` \| **Difference**: `959 ^ 927 = 32 (last Greek letter with XOR case jump 32 before pi jumps to 96); separates 'O', '0', 'Ο'` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:alphabet_encoding_return` into `67` primary classes ($\lvert H(p)\rvert \in [1, 2]$). No unique physical law follows from Ο/ο. Its operational use is an explicitly encoded port/state label, preserving script and context. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s(('case-family', 'Greek', 'omicron')) = ('U+03BF', 959)$ ($q \circ s = \mathrm{id}$ across `67` classes of `interaction_constitution:alphabet_encoding_return`). |
| **Kernel Residual ($\ker(q; s)$)** | Kernel fiber $x - s(q(x)) \in \ker(q; s)$ ($U \in [0, 1]$ aliases, complementary reading `(('GR-omicron', 'Cross- ... odepoint', 959))`); Retain the actual role occurrence, units, source domain, script/case and any context branch; conventional uses are alternatives, not interchangeable laws. |
| **Annihilator ($C \cdot E = 0$) & Closure** | In `alphabet_encoding_return` ($\lvert K\rvert=117$), Observation 1 is `case_return = ('case-family', 'Greek', 'omicron')`, which selectively merges the uppercase and lowercase distinction (`U+039F` and `U+03BF`, $\lvert H\rvert = 2, E = 115, U = 1, M(x) = 116$); adjoining Observation 2 `(role, (script, form, family), ('discrete-codepoint', cp))` closes both glyphs to singletons ($\lvert H(\Omega)\rvert = 1, U = 0$). \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=1$, excluded $E=115$, $U+E=116$, forbidden joint pairs $\lvert N(R) \rvert = 7722$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: 15th Greek ordinal index, ASCII and Unicode bit-plane powers $2^k$ (`lower ^ upper = 2^5 = 32`) \| **Complementary**: Additive zero numeral `0` (`('numeral', 0)` at `0x30 = 48`, distinct from `GR-omicron` at `U+039F = 927` and `U+03BF = 959`) \| `python3 methodologies/implicative_math_engine.py --lookup "GR-omicron"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 05 · Notation](00_NOTATION_ATLAS.md)** ($\mathcal{E}_{\mathrm{not}}$ — 2D Spatial Grammar, SI/ISO Case-Space Metrology (`ms/Ms/m s`), `MathClass-15`, MathML3 & UTF-8 Seams; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x61` FORM `'a'` / `Ρ` (bits `{0:WHERE, 5:HOW, 6:WHY}`) $\leftrightarrow$ `0x1E` METHOD `Ξ` (bits `{1:WHAT, 2:WHEN, 3:WHO, 4:WHICH}`), 7-bit complement shell `FORM` (`'a' = 0x61`, shared Latin/Greek case-invariant center) $\leftrightarrow$ `METHOD` (`0x1E = Ξ = '!' ^ '?'`, silent terminal punctuation codeword); co-hosted field peers: [`LAT-D`](LAT_D_DOSSIER.md), [`LAT-M`](LAT_M_DOSSIER.md), [`LAT-V`](LAT_V_DOSSIER.md), [`VAR-epsilon`](VAR_TECHNICAL_BRANCHES_DOSSIER.md))
- **Family & Kind**: `omicron` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `ο` (`U+03BF` = 959, 7-bit `0x3F`), `Ο` (`U+039F` = 927, 7-bit `0x1F`)
- **Case & Bitwise Arithmetic**: `ord('ο') - ord('Ο') = 959 - 927 = 32`, `ord('ο') ^ ord('Ο') = 32` (`0x20`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 959 = 128*7 + (127 ^ 64)` (`low7 = 0x3F = 0b0111111`, `syndrome = 7`, `codeword = 0x7F`, `coset_leader = 0x40`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x3F = 0x40` (`64` = `'@'`, `0b1000000`, `cw = 0x00`, `syn = 7`, `leader = 0x40`; `63 + 64 = 127`, bit weight `6 + 1 = 7`)
- **Systems Role**: Disambiguates Greek omicron from Latin O and numeral 0 via script-tagged codepoint metadata while marking the final Greek letter where case subtraction and XOR both equal 32.
- **Constant & SI Bindings**: None directly bound in the coupled-constant or SI serialization tables.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: `GR-omicron` (`U+039F` $\mathrm{O}$ = 927, `U+03BF` $\omicron$ = 959) is the **decisive script-disambiguation witness** in `alphabet_encoding_return` ($|K|=117$ glyphs). Visually in many fonts, Greek $\mathrm{O}/\omicron$, Latin `O/o` (`0x4F = 79` / `0x6F = 111`), and numeral `0` (`0x30 = 48`) share an oval loop topology. `GR-omicron` is resolved by the script and codepoint metadata `(role, (script, form, family), ('discrete-codepoint', cp))` (Observation 2) that pure visual loop geometry omits.
- **Co-Present Coordinates Across the Shared Scene**: Furthermore, in Greek Unicode, `GR-omicron` (index 14, the 15th letter) is the **exact boundary letter** where `lower ^ upper = 32` (`959 ^ 927 = 32`) holds for the last time before [`GR-pi`](../03_ARITHMETIC/GR_16_PI_DOSSIER.md) (`index 15`, `960 ^ 928 = 96`) switches the bitwise XOR case jump from `32` to `96`.
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x3F = 0x40` (`'@'`) satisfies `63 + 64 = 127` with bit weight `6 + 1 = 7`.
  - **Greek Unicode `Ο/Π` Block-Seam Duality (`GR-omicron`)**: For `'ο' / 'Ο'` (`U+03BF / U+039F`, decimal 959 and 927) — the **exact 15th-letter threshold** (`0x039F` has low 5 bits `11111_2 = 31`) immediately before `π / Π` (`U+03C0 / U+03A0`) crosses the seam, bit 5 (`0x20`) of uppercase `'Ο'` (`0b1110011111`) is `0` (`927 & 32 = 0`), so `ord('ο') - ord('Ο') = ord('ο') ^ ord('Ο') = 32` (`0x20`) with zero carry (`2 * (927 & 32) = 0`) — whereas starting at `π / Π` (`U+03C0 / U+03A0`, shifted across the block where `U+03A2` was reserved for final `ς`), `lower - upper = 32` still holds while **`lower ^ upper = 96` (`0x60`)** because adding `32` carries from bit 5 into bit 6.
  - **Selective-Null Matrix ($C \cdot E = 0$)**: In `alphabet_encoding_return` ($|K|=117$), Observation 1 is `case_return = ('case-family', 'Greek', 'omicron')`, which selectively merges the uppercase and lowercase distinction (`U+039F` and `U+03BF`, $|H| = 2, E = 115, U = 1, M(x) = 116$); adjoining Observation 2 `(role, (script, form, family), ('discrete-codepoint', cp))` closes both glyphs to singletons ($|H(\Omega)| = 1, U = 0$).

### Scientific Natures, Case Considerations & Common `LingCode` (`ο / Ο`)

- **Uppercase Scientific & Structural Nature**: Uppercase Omicron `Ο` (`U+039F`, `G_U = 0x1F` = `US` unit separator): **15th-letter pre-seam ceiling** (`low5 = 11111_2 = 31`) and script-disambiguated homograph witness against Latin `'O'` (`0x4F`) & `'0'` (`0x30`).
- **Lowercase Scientific & Local Nature**: Lowercase omicron `ο` (`U+03BF`, `G_U = 0x3F = '?'`): pre-seam ceiling lowercase glyph (`0x3F - 0x1F = 0x3F ^ 0x1F = 0x20`) and homograph benchmark against Latin `'o'` (`0x6F`).
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](../07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: **Exact Binary Seam Threshold**: `Ο/ο` (`U+039F/U+03BF`) is the last Greek pair with bit 5 clear in uppercase (`XOR = 0x20`, UTF-8 `CE 9F / CE BF`); the next letter `Π/π` (`U+03A0/U+03C0`) carries from bit 5 into bit 6 (`XOR = 0x60`, UTF-8 `CE A0 / CF 80`).
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 05 · Notation](00_NOTATION_ATLAS.md)**; equation scene(s): `interaction_constitution:alphabet_encoding_return` ([Field 07 · Common LingCode](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md)).

## 4. Ambiguity Resolution, Boundary Cases & Scope Limits

- **Distinguishability Partition (`interaction_constitution:alphabet_encoding_return`, $|K| = 117$)**: Evaluating Observation 1 at anchor `('U+03BF', 959)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 115$ states ($M(x) = 116$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -113$ across $[-115, -113]$):

$$U(x; a) + E(x; a) = 1 + 115 = 116 = M(x), \qquad \frac{1}{116} + \frac{115}{116} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `('U+03BF', 959)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 1, 0, 115)` (summing to `|K| = 117`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor); `U_min = 0 < U_max = 1` (mixed regular/singular rank-drop seam across `K`). Caseless numerals (`0..9`), punctuation, and technical variants (`VAR-*`) already sit at null primary aliasing (`U = 0`, singleton fiber), whereas ordinary Latin and Greek letters form 2-state uppercase/lowercase fibers (`U = 1`, bit-5 `0x20` shift) until Observation 2 restores exact codepoints. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `7839` marginal output combinations, only `117` occur on valid states, leaving **`|N(R)| = 7722` impossible joint pairs** (for instance `(('case-family', 'Greek', 'omicron'), (('LAT-A', 'Channel Admission, Coordinate Frame Datum & Case Bit Split'), ('Latin', 'upper', 'A'), ('discrete-codepoint', 65))), (('case-family', 'Greek', 'omicron'), (('LAT-A', 'Channel Admission, Coordinate Frame Datum & Case Bit Split'), ('Latin', 'lower', 'A'), ('discrete-codepoint', 97)))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:alphabet_encoding_return` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 7722$ inadmissible `(Obs 1, Obs 2)` pairs (`7839 - 117 = 7722`). Minimal cross-boundary interaction requires `1` bit(s) from Observation 2 ($\lceil \log_2(2) \rceil = 1$ across $U \in [0, 1]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:alphabet_encoding_return` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:alphabet_encoding_return`, Observation 1 fiber size reaches `|H(p)| <= 2` (with `U(x; a) = 1` here and `U <= 1` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:alphabet_encoding_return`).
- **Additional Domain Note**: Script-and-case scope guard for `GR-omicron` (`'ο'` `U+03BF` vs. `'Ο'` `U+039F`): uppercase and lowercase Greek symbols carry distinct mathematical arities across `interaction_constitution:alphabet_encoding_return` and must not be folded without an explicit `case_return` quotient.
- **Verified Equation Domains**:
  - **`interaction_constitution:alphabet_encoding_return`** (`|K| = 117`, distinct outputs `|I(p)| x |I(f)| = 67 x 117 = 7839`, `|A(R)| = 117` attained pairs, impossible joint pairs `|N(R)| = 7722`): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [0, 1]`, `M(x) in [116, 116]`, `D in [-115, -113]`. Anchor `('U+03BF', 959)` -> Obs 1 = `('case-family', 'Greek', 'omicron')`, Obs 2 = `(('GR-omicron', 'Cross-Script Homograph Witness & Pre-Seam Greek Case Boundary'), ('Greek', 'lower', 'omicron'), ('discrete-codepoint', 959))` (`|H(p)| = 2`, `E = 115`, `|H(Omega)| = 1`, `U = 1`, `M(x) = 116`, `D = -113`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`GR-omicron`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 115` excluded (distinct from 7-bit complement `0x7F ^ 0x3F = 0x40` = `'@'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 1` unresolved (`U in [0, 1]`, `U + E = 116 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 7722$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 117 \hookrightarrow K'$; 12-bit vector `0x17F` (`256/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A2_EVEN_PARITY_INDEX`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`; all 12 specimen attributes active) |

## 5. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 05 · Notation](00_NOTATION_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`LAT-O`](../01_RELATIONS/LAT_O_DOSSIER.md) (`o/O`, origin & cyclic orbit) and [`DIGIT-0`](../../NUMERALS/NUM_00_ZERO_VACUUM_APEX_AND_SEAM_DOSSIER.md) (`0` oval-loop homograph)
- **Companion Operations**: Notational Context Role, Glyph Multiplex Disambiguation ([Operator Symbology Atlas](../../OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))
- **Primary Integer & Combinatorial Invariants**: 15th Greek ordinal index, ASCII and Unicode bit-plane powers $2^k$ (`lower ^ upper = 2^5 = 32`)
- **Complementary & Kernel Invariants**: Additive zero numeral `0` (`('numeral', 0)` at `0x30 = 48`, distinct from `GR-omicron` at `U+039F = 927` and `U+03BF = 959`)

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('U+03BF', 959)` in `interaction_constitution:alphabet_encoding_return` ($|K| = 117$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 2$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:alphabet_encoding_return`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`GR-omicron`)**: What observable $O(\text{role}; x)$ and variation law does `GR-omicron` evaluate on `interaction_constitution:alphabet_encoding_return`, and how does its 7-bit mirror `0x7F ^ 0x3F` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ and $E(x; a) = |K| - |H(p)| = 117 - 2 = 115$, with $1 + 115 = 116 = M(x)$ (`1/116 + 115/116 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 7839$ marginal grid combinations, $|A(R)| = 117$ occur, leaving **$|N(R)| = 7722$** impossible joint output pairs.
- **Answer 3**: `GR-omicron` evaluates `O(omicron) = ('case-family', 'Greek', 'omicron') paired with ('discrete-codepoint', cp)` with variation law `959 ^ 927 = 32 (last Greek letter with XOR case jump 32 before pi jumps to 96); separates 'O', '0', 'Ο'`. Its 7-bit ASCII mirror is `0x7F ^ 0x3F = 0x40` (`64` = `'@'`, `63 + 64 = 127`, bit weight `6 + 1 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 115`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [LAT-V (v/V)](LAT_V_DOSSIER.md) · **[Field 05 · Notation](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [VAR-* (6 Variants & ς)](VAR_TECHNICAL_BRANCHES_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
