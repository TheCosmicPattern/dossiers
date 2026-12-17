# Functionality Field 05 (`FIELD-05-NOTATION`) — 2D Spatial Grammar, SI/ISO Case-Space Metrology (`ms/Ms/m s`), `MathClass-15`, MathML3 & UTF-8 Seams

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 05 · Notation](README.md)** · ← [VAR-* (6 Variants & ς)](VAR_TECHNICAL_BRANCHES_DOSSIER.md) \| [LAT-D (d/D)](LAT_D_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Location**: `FIELDS/05_NOTATION/` · **Field Carrier**: $\mathcal{E}_{\mathrm{not}}$ · **[Field of Fields Hub](../README.md)** · **[Common `LingCode` Crosswalk](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md)**  
> **`[7,4,3]` / `[8,4,4]` Right-Scoping Pair**: `0x61` FORM `'a'` / `Ρ` (bits `{0:WHERE, 5:HOW, 6:WHY}`) $\leftrightarrow$ `0x1E` METHOD `Ξ` (bits `{1:WHAT, 2:WHEN, 3:WHO, 4:WHICH}`) (`0x61 ^ 0x1E = 0x7F`) · **7-Bit Complement Shell**: `FORM` (`'a' = 0x61`, shared Latin/Greek case-invariant center) $\leftrightarrow$ `METHOD` (`0x1E = Ξ = '!' ^ '?'`, silent terminal punctuation codeword)

<details>
<summary><strong>Mathematical Specification Summary for <code>ATLAS-FIELD-05-NOTATION</code> (Click to Expand)</strong></summary>

| Mathematical Dimension | Exact Specification (`ATLAS-FIELD-05-NOTATION`) |
|---|---|
| **Identifier & Notation** | `ATLAS-FIELD-05-NOTATION` (`FIELD-05-NOTATION` ($\mathcal{E}_{\mathrm{not}}$)) — **2D Spatial Grammar, SI/ISO Case-Space Metrology (`ms/Ms/m s`), `MathClass-15`, MathML3 & UTF-8 Seams** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x61` (`97`, `0b1100001`, 4-bit codeword `0101`) $\leftrightarrow$ `0x1E` (`30` = `0x1E (RS)`; `97 + 30 = 127`, bit weight `3 + 4 = 7`) |
| **Verification Domain ($K$)** | `magnetic:common_reference_return` ($\lvert K \rvert = 125$, $\lvert H(p) \rvert \in [1, 19]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('reference', -2, -2, 0)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `5 co-hosted Latin/Greek/Variant dossiers, 2 hosted scene(s), and 0 hosted typed operation(s)` \| **Evaluation**: `j_not: proves raw case/space bytes (0x20) and NFKC folds require 2D spatial, posture, and SI grammar` \| **Difference**: `Complementary axis pair WHAT (010) <-> WHICH (101) (Surface Glyph/Byte Carrier vs. Dimensional/Operator Grammar)` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | $j_{\mathrm{not}}$: proves raw case/space bytes (`0x20`) and Unicode compatibility folds (`NFKC`) cannot be evaluated without their 2D spatial displacement, typeface posture (italic variable vs. upright unit/constant vs. bold tensor), SI prefix-attachment grammar, and UTF-8 continuation invariants. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Right-scoped `[7,4,3]`/`[8,4,4]` complement pair `0x61` (FORM `'a'` / `Ρ` (bits `{0:WHERE, 5:HOW, 6:WHY}`)) $\leftrightarrow$ `0x1E` (METHOD `Ξ` (bits `{1:WHAT, 2:WHEN, 3:WHO, 4:WHICH}`)) with `0x61 ^ 0x1E = 0x7F` ($H c^\top = 0$) |
| **Kernel Residual ($\ker(q; s)$)** | Complementary axis pair `WHAT (010) <-> WHICH (101)` (Surface Glyph/Byte Carrier vs. Dimensional/Operator Grammar); silent axes held in `METHOD` (`0x1E = Ξ = '!' ^ '?'`, silent terminal punctuation codeword) and cross-field pullback intertwiners |
| **Annihilator ($C \cdot E = 0$) & Closure** | $H c^\top = 0$ on active support; overclaiming silent axis $j$ yields nonzero syndrome $H(c \oplus e_j)^\top = H_{\mathrm{col}}(j) \ne 0$ \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (adjoin Obs 2 to set $U = 0$; aliases $U=18$, excluded $E=106$, $U+E=124$, forbidden joint pairs $\lvert N(R) \rvert = 200$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Floor quotient $\lfloor n/k \rfloor$, modular remainder $n \bmod k$, divisibility incidence $[d \mid n]$, `[7,4,3]` weight enumerator $1 + 7z^3 + 7z^4 + z^7$ \| **Complementary**: Zero overclaim syndrome $H c^\top = 0$ on right-scoped active axes; zero closed-loop coboundary $\oint \Delta = 0$ \| `python3 methodologies/implicative_math_engine.py --lookup "ATLAS-FIELD-05-NOTATION"` |

</details>

## 1. Corpus Warrants, Field Scope Condition & Hamming Right-Scoping

- **Field Scope & Compatibility Condition ($\mathcal{E}_{\mathrm{not}}$)**: $j_{\mathrm{not}}$: proves raw case/space bytes (`0x20`) and Unicode compatibility folds (`NFKC`) cannot be evaluated without their 2D spatial displacement, typeface posture (italic variable vs. upright unit/constant vs. bold tensor), SI prefix-attachment grammar, and UTF-8 continuation invariants.
- **Primary Corpus Warrants**: `RFC 20 8x16 ASCII aperture, Unicode MathClass-15 (2,763 mathematical characters), and omitted-codepoint carrier tracking; SI Brochure v4.01 & NIST SP 811 / ISO 80000-2 metrology (ms/Ms/m s/M s square, 6 opposite-case SI prefix pairs, u/mu micro triplet); MathML3 invisible operators U+2061..2064 (B, U, H(S)) recovery via ker = {0, 0x41} and U+2044 fraction slash`.
- **Hamming `[7,4,3]` / `[8,4,4]` Right-Scoping**: Field 05 pairs `0x61` (FORM `'a'` / `Ρ` (bits `{0:WHERE, 5:HOW, 6:WHY}`); `FORM` (`'a' = 0x61`, shared Latin/Greek case-invariant center)) with its exact 7-bit complement `0x1E` (METHOD `Ξ` (bits `{1:WHAT, 2:WHEN, 3:WHO, 4:WHICH}`); `METHOD` (`0x1E = Ξ = '!' ^ '?'`, silent terminal punctuation codeword), `0x61 ^ 0x1E = 0x7F`). Overclaiming an unclaimed axis $j$ yields nonzero syndrome $s = H(c \oplus e_j)^\top = H_{\mathrm{col}}(j) \ne 0$, while lifting to self-dual `[8,4,4]` ($C_8 = C_8^\perp$) separates 1-bit displacements from 2-bit boundary aliases.
- **Complementary Axis Pair**: `WHAT (010) <-> WHICH (101)` (Surface Glyph/Byte Carrier vs. Dimensional/Operator Grammar).

### Co-Inhabiting Foundational, Operator, Numeral, Presentation, Concept & Demonstrator Modules
- **Foundational & Spatial Grammar**: [`PRESENTATION/PRESENTATION_DOSSIER.md`](../../PRESENTATION/PRESENTATION_DOSSIER.md), [`PRES_01`..`PRES_05` (5 Spatial Displacements)](../../PRESENTATION/README.md), [`UNDERSCORE/UNDERSCORE_DOSSIER.md`](../../UNDERSCORE/UNDERSCORE_DOSSIER.md), [`VINCULUM/VINCULUM_DOSSIER.md`](../../VINCULUM/VINCULUM_DOSSIER.md), [`ORDER/ORDER_DOSSIER.md`](../../ORDER/ORDER_DOSSIER.md)
- **Four ISO Standards Dossiers**: [`ISO80000_TYPOGRAPHIC_AND_UNIT_DISAMBIGUATION`](../../CONCEPTS/ISO80000_TYPOGRAPHIC_AND_UNIT_DISAMBIGUATION_DOSSIER.md), [`MATHML_PRESENTATION_AND_CONTENT`](../../CONCEPTS/MATHML_PRESENTATION_AND_CONTENT_DOSSIER.md), [`X3D_SCENE_GRAPH`](../../CONCEPTS/X3D_SCENE_GRAPH_LIGHTING_AND_VIEWPOINT_DOSSIER.md), [`STEP_BREP_TOPOLOGY`](../../CONCEPTS/STEP_BREP_TOPOLOGY_AND_DATUM_DOSSIER.md)
- **Standalone Demonstrator**: [`unicode_math_homograph_sanitizer.py`](../../demonstrators/unicode_math_homograph_sanitizer.py) (UTF-8 `1B/B` `EpochInverse`, `VAR-*` AST guard, SI `ms/Ms/m s/M s` square, `U+2061..2064` recovery & `LingCode` calibration)

### Cross-Field Pullback Intertwiners ($\epsilon_2(Tx, c') = \epsilon_1(x, T^\sharp c')$)
- To **Field 06 (`06_DESCRIPTION`)**: Five 2D spatial displacements (`Adjacency`, `Vinculum`, `Superscript`, `Subscript`, `Enclosure`) map onto the `1 + 3 + 4 + 4 + 3 + 1 = 16` `[8,4,4]` operator-limit partition.
- To **Field 07 (`07_LINGCODE`)**. Compare `cos x`, `cos⁡x` and `cosx`. The middle expression contains U+2061. For a three-byte UTF-8 scalar c, let B be the prefix after removing k low bits, U the low seven bits of the XOR of its bytes and H the standard syndrome of its low seven scalar bits. At k = 6, B and U already suffice. At k = 7, U+2061 and U+2020 coincide in B and U. Their XOR is 0x41, with syndrome 6. At k = 9 the changes preserving B and U are generated by 0x41, 0x82 and 0x104. Each toggles matching positions of the last two bytes. Their syndromes 6, 2 and 3 are independent over the binary field. All eight candidates are therefore separated. At k = 10 even H agrees for U+2061 and U+22AA. Recovering a scalar still leaves its use in the expression to be established.
- To **Field 08 (`08_PHYSICS`)**: [`LAT-D`](LAT_D_DOSSIER.md) (`power_preserving_interconnection` $e_1 f_1 + e_2 f_2 = 0$), [`LAT-M`](LAT_M_DOSSIER.md) (`rlc_mechanical_return`), and [`LAT-V`](LAT_V_DOSSIER.md) (`port_dual_transport`) anchor physical port metrology.

## 2. Multi-Role Scene Relations Across Latin, Greek & Symbolic Coordinates

| Co-Present Roles in the Scene | Standardized Relation, Scene or Law | Simultaneous Scene Equation & Retained Distinctions |
|---|---|---|
| [`LAT-M`](LAT_M_DOSSIER.md) (`m/M` milli/metre vs. mega/molar) $\leftrightarrow$ Space `0x20` (`ms, Ms, m s, M s`) | SI Brochure v4.01 Case-Space Square | Case toggle (`m <-> M`) and space insertion (`SP = 0x20`) share raw byte `0x20`, making `Ms` ($10^6\,\mathrm{s}$) and `m s` ($\mathrm{m}\cdot\mathrm{s}$) co-alias on `(F=62, H=6, c=30)` despite quotient $10^{-6}\,\mathrm{m}$, while standalone `M s` is invalid. |
| [`GR-omicron`](GR_15_OMICRON_DOSSIER.md) (`ο/Ο` `U+039F/03BF`) $\leftrightarrow$ `VAR-*` (`ϵ, ϑ, ϰ, ϖ, ϱ, ϕ` + `ς`) | `alphabet_encoding_return` (`\|K\|=117`) + UTF-8 Homograph & `NFKC` Guard | [`GR-omicron`](GR_15_OMICRON_DOSSIER.md) marks the exact 15th-letter pre-seam ceiling (`XOR = 0x20`) and script-separates Greek `ο/Ο` from Latin `o/O` & `0`, while `VAR-*` (`U=0` caseless singletons) block `NFKC` `1 -> 3` intra-formula operator collapse. |
| [`LAT-V`](LAT_V_DOSSIER.md) (`v/V` differential datum & fourfold V-vertex) $\leftrightarrow$ [`LAT-D`](LAT_D_DOSSIER.md) (`d/D` upright `d` vs. $d=3/D=3$) | `common_reference_return` (`\|K\|=125`), `magnetic_absolute_scale_return` (`\|K\|=81`) | Differential voltage `signal - reference - path` annihilates the 2D common-mode plane, while at the $dv=0$ V-vertex (`'.' ^ 'Q' = 0x7F`, `'V' ^ ')' = 0x7F`) dynamic current nulls out unless static datum `(C,L,r)` is retained. |

### Hosted Equation Scenes in Field 05 (`2` of `33`)

| # | Scene Reference | Null-Place Archetype | $\lvert K\rvert$ | $\lvert H(p)\rvert$ | $\lvert H(\Omega)\rvert$ | `U(Obs 1)` | Impossible Pairs $\lvert N(R)\rvert$ |
|---:|---|---|---:|---|---|---|---:|
| 1 | `magnetic:common_reference_return` | Archetype IV (`U_min = 0 < U_max, \|H(Omega)\| = 1`) | `125` | `(1, 19)` | `(1, 1)` | `(0, 18)` | `200` |
| 2 | `magnetic:magnetic_absolute_scale_return` | Archetype IV (`U_min = 0 < U_max, \|H(Omega)\| = 1`) | `81` | `(1, 3)` | `(1, 1)` | `(0, 2)` | `1890` |

## 3. Co-Hosted Latin, Greek & Variant Role Dossiers in Field 05 (`5` Files)

| # | Role ID & Dossier Link | Glyphs | Functional & Mathematical Title | Checked Scene(s) | `[7,4,3]` Case-Center & Typed Ops | Domain & Impossible-Pair Metrics |
|---:|---|---|---|---|---|---|
| 1 | [`LAT-D`](LAT_D_DOSSIER.md) | `d / D` | Directed Difference, Divisor Lattice & Signed Contrast | `interaction_constitution:power_preserving_interconnection` | `0x66` (`s=2`) / `0x4C` (`s=4`) | $\lvert K\rvert=50$, $\lvert H(p)\rvert=(2, 16)$, $\lvert N(R)\rvert=197$ |
| 2 | [`LAT-M`](LAT_M_DOSSIER.md) | `m / M` | Modulus, Ternary Gain & Coupled Mass | `interaction_constitution:rlc_mechanical_return` | `0x2D` (`s=7`) / `0x4C` (`s=1`) | $\lvert K\rvert=144$, $\lvert H(p)\rvert=(8, 16)$, $\lvert N(R)\rvert=757$ |
| 3 | [`LAT-V`](LAT_V_DOSSIER.md) | `v / V` | Differential Potential, Prime Valuation & Vinculum Vertex | `interaction_constitution:port_dual_transport, magnetic:common_reference_return, magnetic:magnetic_absolute_scale_return` | `0x66` (`s=5`) / `0x52` (`s=3`) | $\lvert K\rvert=75$, $\lvert H(p)\rvert=(6, 27)$, $\lvert N(R)\rvert=390$ |
| 4 | [`GR-omicron`](GR_15_OMICRON_DOSSIER.md) | `ο / Ο` | Cross-Script Homograph Witness & Pre-Seam Greek Case Boundary | `interaction_constitution:alphabet_encoding_return` | `0x7F` (`s=7`) / `0x1E` (`s=1`) | $\lvert K\rvert=117$, $\lvert H(p)\rvert=(1, 2)$, $\lvert N(R)\rvert=7722$ |
| 5 | [`VAR-*` (6 Branches + `ς`)](VAR_TECHNICAL_BRANCHES_DOSSIER.md) | `ϵ, ϑ, ϰ, ϖ, ϱ, ϕ, ς` | Caseless Technical Symbol Branches (`U = 0`) & Word-Final Sigma | `alphabet_encoding_return` | Parent-linked across Fields 02–08 | $\lvert K\rvert=117$, $\lvert H(p)\rvert=1$ at glyph, $\lvert N(R)\rvert=7722$ |

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [VAR-* (6 Variants & ς)](VAR_TECHNICAL_BRANCHES_DOSSIER.md) · **[Field 05 · Notation](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [LAT-D (d/D)](LAT_D_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
