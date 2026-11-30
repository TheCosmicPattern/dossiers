# `GR-upsilon` (`υ / Υ`) — Four-Way Latin Vowel-Consonant Ancestor & High-Block Case Pair

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 07 · Common LingCode](README.md)** · ← [GR-01 (α/Α)](GR_01_ALPHA_DOSSIER.md) \| [Field 07 Atlas](00_COMMON_LINGCODE_ATLAS.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`GR-upsilon`)**: Marks upper potential degrees of freedom just above the `pi..tau` shift band (`alphabet_encoding_return`), separating high-weight bit positions from grounded scalar channels.
- **7-Bit Complement & Parity Geometry**: `0x45` ('E') $\oplus \mathtt{0x7F} = \mathtt{0x3A}$ (':'; `69 + 58 = 127`, bit-weights `3 + 4 = 7`) — distinct from carrier exclusion ($E = 115$).
- **Concrete Picture (`GR-upsilon` on `alphabet encoding return`)**: Where Latin split archaic Waw/Upsilon into four separate letters (`U, V, W, Y`), Greek kept one 2-glyph case family `Υ/υ` (`933` and `965`, `965 ^ 933 = 96`), requiring exact codepoint metadata to separate lowercase `υ` from italic confusable `ν` (`U+03BD`).

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`GR-upsilon`** | Assigns Greek `upsilon` across domains without tracking its Unicode case-bit seam; folds case or compatibility glyphs together without recording the omitted case bit or codepoint branch. | Adjoins discrete codepoint and case-posture metadata to glyph family (`U -> 0`); maintains distinct symbol typing between upper-band Greek identifiers and Latin `u / v / y` look-alikes in symbolic ASTs. |

- **Minimal Executable Witness (`interaction_constitution:alphabet_encoding_return`, $|K| = 117$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `('U+03C5', 965)` retains $|H(p)| = 2$ compatible candidates (`1` reference state + **$U = 1$ unresolved aliases**) and leaves **$E = 115$ excluded states** ($U + E = 1 + 115 = 116 = M(x)$), with **$|N(R)| = 7722$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 1$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "GR-upsilon"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('U+03C5', 965)` | `('case-family', 'Greek', 'upsilon')` | `('GR-upsilon', 'Greek:lower:upsilon', cp=965)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('U+03A5', 933)` | `('case-family', 'Greek', 'upsilon')` | `('GR-upsilon', 'Greek:upper:upsilon', cp=933)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('A', 65)` | `('case-family', 'Latin', 'A')` | `('LAT-A', 'Latin:upper:A', cp=65)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('B', 66)` | `('case-family', 'Latin', 'B')` | `('LAT-B', 'Latin:upper:B', cp=66)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`GR-upsilon`) |
|---|---|
| **Identifier & Notation** | `GR-upsilon` (υ / Υ) — **Four-Way Latin Vowel-Consonant Ancestor & High-Block Case Pair** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x45` (`69`, `0b1000101`, 4-bit codeword `1111`) $\leftrightarrow$ `0x3A` (`58` = `':'`; `69 + 58 = 127`, bit weight `3 + 4 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:alphabet_encoding_return` ($\lvert K \rvert = 117$, $\lvert H(p) \rvert \in [1, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('U+03C5', 965)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(glyph, codepoint) in glyph_multiplex_rows (\|K\| = 117; U+03A5 = 933, U+03C5 = 965)` \| **Evaluation**: `O(upsilon) = ('case-family', 'Greek', 'upsilon') paired with ('discrete-codepoint', cp)` \| **Difference**: `965 ^ 933 = 96 (high-block Greek XOR case jump); single Greek family vs 4 Latin descendants U/V/W/Y` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:alphabet_encoding_return` into `67` primary classes ($\lvert H(p)\rvert \in [1, 2]$). A velocity symbol or particle label is admitted only with its actual state/dynamics and units; Υ itself holds no missing particle law. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s(('case-family', 'Greek', 'upsilon')) = ('U+03C5', 965)$ ($q \circ s = \mathrm{id}$ across `67` classes of `interaction_constitution:alphabet_encoding_return`). |
| **Kernel Residual ($\ker(q; s)$)** | Kernel fiber $x - s(q(x)) \in \ker(q; s)$ ($U \in [0, 1]$ aliases, complementary reading `(('GR-upsilon', 'Four-W ... odepoint', 965))`); Retain the actual role occurrence, units, source domain, script/case and any context branch; conventional uses are alternatives, not interchangeable laws. |
| **Annihilator ($C \cdot E = 0$) & Closure** | In `alphabet_encoding_return` ($\lvert K\rvert=117$), Observation 1 selectively nulls the case bit between `U+03A5` and `U+03C5` ($\lvert H\rvert = 2, E = 115, U = 1, M(x) = 116, U/M = 1/116$); adjoining Observation 2 `(role, ('Greek', form, 'upsilon'), ('discrete-codepoint', cp))` closes both to singletons ($\lvert H(\Omega)\rvert = 1, U = 0$). \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=1$, excluded $E=115$, $U+E=116$, forbidden joint pairs $\lvert N(R) \rvert = 7722$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: 20th Greek ordinal index, high-block case XOR invariant `965 ^ 933 = 96`, tetrahedral coordinate projections \| **Complementary**: Four-branch Latin split (`U`, `V`, `W`, `Y`) and italic lowercase $\nu$ (`U+03BD`) visual confusables \| `python3 methodologies/implicative_math_engine.py --lookup "GR-upsilon"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 07 · Common LingCode](00_COMMON_LINGCODE_ATLAS.md)** ($\mathcal{E}_{\mathrm{lico}}$ — Common `LingCode`: Dual-Alphabet Scientific Natures, Case-Seam Calibration & Continuous Readhead Algebra; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x07` IMPULSE `η` / `χ`-center (bits `{0:WHERE, 1:WHAT, 2:WHEN}`) $\leftrightarrow$ `0x78` HORIZON `'x'` (bits `{3:WHO, 4:WHICH, 5:HOW, 6:WHY}`), 7-bit complement shell `IMPULSE` (`0x07 = 0b0000111`, `{WHERE, WHAT, WHEN}` / `in` parity-zero closure) $\leftrightarrow$ `HORIZON` (`'x' = 0x78 = 0b1111000`, `{WHO, WHICH, HOW, WHY}` / `xR` locus); co-hosted field peers: [`LAT-A`](LAT_A_DOSSIER.md), [`LAT-X`](LAT_X_DOSSIER.md), [`GR-alpha`](GR_01_ALPHA_DOSSIER.md))
- **Family & Kind**: `upsilon` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `υ` (`U+03C5` = 965, 7-bit `0x45`), `Υ` (`U+03A5` = 933, 7-bit `0x25`)
- **Case & Bitwise Arithmetic**: `ord('υ') - ord('Υ') = 965 - 933 = 32`, `ord('υ') ^ ord('Υ') = 96` (`0x60`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 965 = 128*7 + (85 ^ 16)` (`low7 = 0x45 = 0b1000101`, `syndrome = 5`, `codeword = 0x55`, `coset_leader = 0x10`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x45 = 0x3A` (`58` = `':'`, `0b0111010`, `cw = 0x2A`, `syn = 5`, `leader = 0x10`; `69 + 58 = 127`, bit weight `3 + 4 = 7`)
- **Systems Role**: Anchors the single Greek case family from which Latin U, V, W, and Y diverged while separating Greek upsilon from italic nu confusables in the 117-glyph multiplex.
- **Constant & SI Bindings**: None directly bound in the coupled-constant or SI serialization tables.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: In `alphabet_encoding_return` ($|K|=117$), `GR-upsilon` (`U+03A5` $\Upsilon$ = 933, `U+03C5` $\upsilon$ = 965) is the historical and structural root from which the Latin alphabet derived **four distinct letters** ([`LAT-U`](../06_DESCRIPTION/LAT_U_DOSSIER.md), [`LAT-V`](../05_NOTATION/LAT_V_DOSSIER.md), [`LAT-W`](../04_NUMERALS_AND_CODES/LAT_W_DOSSIER.md), [`LAT-Y`](../01_RELATIONS/LAT_Y_DOSSIER.md)) while Greek retained a single case family (`GR-upsilon`). Within `GR-upsilon`, `upper ^ lower = 933 ^ 965 = 96` (the high-block Greek XOR case jump).
- **Co-Present Coordinates Across the Shared Scene**: In `alphabet_encoding_return`, Observation 1 `('case-family', 'Greek', 'upsilon')` groups `U+03A5` and `U+03C5` into a 2-element case fiber ($|H| = 2$) while separating them from all Latin `U, V, W, Y` and from [`GR-nu`](../03_ARITHMETIC/GR_13_NU_DOSSIER.md) ($\nu$, `U+03BD`, a frequent lowercase italic confusable); Observation 2 records the exact codepoint and case.
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x45 = 0x3A` (`':'`) satisfies `69 + 58 = 127` with bit weight `3 + 4 = 7`.
  - **Greek Unicode `Ο/Π` Block-Seam Carry Jump (`GR-upsilon`)**: Whereas pre-seam `α..ο` (`U+0391..U+03BF`) satisfy `lower - upper == lower ^ upper == 32`, starting at `π / Π` (`U+03C0 / U+03A0`, aligned past reserved `U+03A2` for final `ς`) uppercase `'Υ'` (`U+03A5` = 933 = `0b1110100101`) already has bit 5 = `1` and bit 6 = `0` (`933 & 32 = 32`). Adding `32` (`933 + 32 = (933 ^ 32) + 64 = 965`) therefore preserves `ord('υ') - ord('Υ') = 32` while propagating a **binary carry from bit 5 into bit 6**, flipping both bits so **`ord('υ') ^ ord('Υ') = 965 ^ 933 = 96` (`0x60 = 32 ^ 64`)**.
  - **Selective-Null Matrix ($C \cdot E = 0$)**: In `alphabet_encoding_return` ($|K|=117$), Observation 1 selectively nulls the case bit between `U+03A5` and `U+03C5` ($|H| = 2, E = 115, U = 1, M(x) = 116, U/M = 1/116$); adjoining Observation 2 `(role, ('Greek', form, 'upsilon'), ('discrete-codepoint', cp))` closes both to singletons ($|H(\Omega)| = 1, U = 0$).

### Scientific Natures, Case Considerations & Common `LingCode` (`υ / Υ`)

- **Uppercase Scientific & Structural Nature**: Uppercase Upsilon `Υ` (`U+03A5`, `G_U = 0x25 = '%'`, plus `U+03D2 ϒ` hooked symbol): Latin `{U, V, W, Y}` historical divergence root, bottomonium $\Upsilon$, and `StateField` `%`-view (`0x25`) twin.
- **Lowercase Scientific & Local Nature**: Lowercase upsilon `υ` (`U+03C5`, `G_U = 0x45 = 'E'`): four-way Latin vowel/semivowel/consonant ancestor in `alphabet_encoding_return` and shifted 7-bit `0x45` (`AGENT`) codeword.
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: Post-seam `XOR = 0x60` (`0x25='%'` $\leftrightarrow$ `0x45='E'`); anchors `alphabet_encoding_return` (`|K|=117`) by proving one historical root diverges into four non-collapsible modern roles `{LAT-U, LAT-V, LAT-W, LAT-Y}`.
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 07 · Common LingCode](00_COMMON_LINGCODE_ATLAS.md)**; equation scene(s): `interaction_constitution:alphabet_encoding_return` ([Field 07 · Common LingCode](00_COMMON_LINGCODE_ATLAS.md)).

## 4. Ambiguity Resolution, Boundary Cases & Scope Limits

- **Distinguishability Partition (`interaction_constitution:alphabet_encoding_return`, $|K| = 117$)**: Evaluating Observation 1 at anchor `('U+03C5', 965)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 115$ states ($M(x) = 116$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -113$ across $[-115, -113]$):

$$U(x; a) + E(x; a) = 1 + 115 = 116 = M(x), \qquad \frac{1}{116} + \frac{115}{116} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `('U+03C5', 965)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 1, 0, 115)` (summing to `|K| = 117`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor); `U_min = 0 < U_max = 1` (mixed regular/singular rank-drop seam across `K`). Caseless numerals (`0..9`), punctuation, and technical variants (`VAR-*`) already sit at null primary aliasing (`U = 0`, singleton fiber), whereas ordinary Latin and Greek letters form 2-state uppercase/lowercase fibers (`U = 1`, bit-5 `0x20` shift) until Observation 2 restores exact codepoints. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `7839` marginal output combinations, only `117` occur on valid states, leaving **`|N(R)| = 7722` impossible joint pairs** (for instance `(('case-family', 'Greek', 'upsilon'), (('LAT-A', 'Channel Admission, Coordinate Frame Datum & Case Bit Split'), ('Latin', 'upper', 'A'), ('discrete-codepoint', 65))), (('case-family', 'Greek', 'upsilon'), (('LAT-A', 'Channel Admission, Coordinate Frame Datum & Case Bit Split'), ('Latin', 'lower', 'A'), ('discrete-codepoint', 97)))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:alphabet_encoding_return` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 7722$ inadmissible `(Obs 1, Obs 2)` pairs (`7839 - 117 = 7722`). Minimal cross-boundary interaction requires `1` bit(s) from Observation 2 ($\lceil \log_2(2) \rceil = 1$ across $U \in [0, 1]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:alphabet_encoding_return` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:alphabet_encoding_return`, Observation 1 fiber size reaches `|H(p)| <= 2` (with `U(x; a) = 1` here and `U <= 1` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:alphabet_encoding_return`).
- **Additional Domain Note**: Script-and-case scope guard for `GR-upsilon` (`'υ'` `U+03C5` vs. `'Υ'` `U+03A5`): uppercase and lowercase Greek symbols carry distinct mathematical arities across `interaction_constitution:alphabet_encoding_return` and must not be folded without an explicit `case_return` quotient.
- **Verified Equation Domains**:
  - **`interaction_constitution:alphabet_encoding_return`** (`|K| = 117`, distinct outputs `|I(p)| x |I(f)| = 67 x 117 = 7839`, `|A(R)| = 117` attained pairs, impossible joint pairs `|N(R)| = 7722`): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [0, 1]`, `M(x) in [116, 116]`, `D in [-115, -113]`. Anchor `('U+03C5', 965)` -> Obs 1 = `('case-family', 'Greek', 'upsilon')`, Obs 2 = `(('GR-upsilon', 'Four-Way Latin Vowel-Consonant Ancestor & High-Block Case Pair'), ('Greek', 'lower', 'upsilon'), ('discrete-codepoint', 965))` (`|H(p)| = 2`, `E = 115`, `|H(Omega)| = 1`, `U = 1`, `M(x) = 116`, `D = -113`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`GR-upsilon`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 115` excluded (distinct from 7-bit complement `0x7F ^ 0x45 = 0x3A` = `':'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 1` unresolved (`U in [0, 1]`, `U + E = 116 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 7722$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 117 \hookrightarrow K'$; 12-bit vector `0x373` (`128/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A8_OBS2_DETERMINES_OBS1`, `A9_CODEWORD_743_UNION`; attribute `A2_EVEN_PARITY_INDEX` is `0` here and `1` at [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](../../CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md)) |

## 5. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 07 · Common LingCode](00_COMMON_LINGCODE_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`LAT-U`](../06_DESCRIPTION/LAT_U_DOSSIER.md), [`LAT-V`](../05_NOTATION/LAT_V_DOSSIER.md), [`LAT-W`](../04_NUMERALS_AND_CODES/LAT_W_DOSSIER.md), [`LAT-Y`](../01_RELATIONS/LAT_Y_DOSSIER.md) (the four Latin descendants of archaic Greek $\Upsilon$)
- **Companion Operations**: Contextual Script & Case Role Disambiguation ([Operator Symbology Atlas](../../OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))
- **Primary Integer & Combinatorial Invariants**: 20th Greek ordinal index, high-block case XOR invariant `965 ^ 933 = 96`, tetrahedral coordinate projections
- **Complementary & Kernel Invariants**: Four-branch Latin split (`U`, `V`, `W`, `Y`) and italic lowercase $\nu$ (`U+03BD`) visual confusables

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('U+03C5', 965)` in `interaction_constitution:alphabet_encoding_return` ($|K| = 117$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 2$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:alphabet_encoding_return`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`GR-upsilon`)**: What observable $O(\text{role}; x)$ and variation law does `GR-upsilon` evaluate on `interaction_constitution:alphabet_encoding_return`, and how does its 7-bit mirror `0x7F ^ 0x45` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ and $E(x; a) = |K| - |H(p)| = 117 - 2 = 115$, with $1 + 115 = 116 = M(x)$ (`1/116 + 115/116 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 7839$ marginal grid combinations, $|A(R)| = 117$ occur, leaving **$|N(R)| = 7722$** impossible joint output pairs.
- **Answer 3**: `GR-upsilon` evaluates `O(upsilon) = ('case-family', 'Greek', 'upsilon') paired with ('discrete-codepoint', cp)` with variation law `965 ^ 933 = 96 (high-block Greek XOR case jump); single Greek family vs 4 Latin descendants U/V/W/Y`. Its 7-bit ASCII mirror is `0x7F ^ 0x45 = 0x3A` (`58` = `':'`, `69 + 58 = 127`, bit weight `3 + 4 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 115`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [GR-01 (α/Α)](GR_01_ALPHA_DOSSIER.md) · **[Field 07 · Common LingCode](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [Field 07 Atlas](00_COMMON_LINGCODE_ATLAS.md) →
<!-- COSMIC-NAV-BOTTOM -->
