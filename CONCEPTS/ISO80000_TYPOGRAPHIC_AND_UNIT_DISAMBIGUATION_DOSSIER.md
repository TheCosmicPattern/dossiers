# `CONCEPT-ISO80000-TYPOGRAPHY` (`ISO 80000-2`) — Upright Constants, Differential d, Operators & SI Units vs. Italic Variables

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Concepts & Continuum](README.md)** · ← [ISO MathML](MATHML_PRESENTATION_AND_CONTENT_DOSSIER.md) \| [ISO X3D](X3D_SCENE_GRAPH_LIGHTING_AND_VIEWPOINT_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: ISO 80000-2 — Mathematical Signs, Symbols & Typographic Posture Law (Upright Roman Constants, Differential $\mathrm{d}$, Operators & SI Units vs. Italic Variables, Bold Tensors & $0 \in \mathbb{N}$)

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`CONCEPT-ISO80000-TYPOGRAPHY`)**: Maintains `ISO 80000-2` typographic posture (`upright Roman` fixed constants/units/operators `d, e, pi, i, C, m, s` vs *italic* ranging variables vs **bold** tensors, plus `0 in N` and `[0, m)`) as a formal type system (`alphabet_encoding_return`).
- **7-Bit Complement & Parity Geometry**: `0x64` ('d') $\oplus \mathtt{0x7F} = \mathtt{0x1B}$ (ESC; `100 + 27 = 127`, bit-weights `3 + 4 = 7`) — distinct from carrier exclusion ($E = 115$).
- **Concrete Picture (`CONCEPT-ISO80000-TYPOGRAPHY` on `alphabet encoding return`)**: On the 117-glyph multiplex of `alphabet_encoding_return`, ISO 80000-2 treats typographic posture and variant codepoints as formal type bits: upright `d x` is the differential of `x` whereas italic `dx` is product `d * x`, and straight `U+03D5` never aliases `U+03C6`.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`CONCEPT-ISO80000-TYPOGRAPHY`** | Folds case or compatibility glyphs together without recording the omitted case bit or codepoint branch. | Adjoins discrete codepoint and case-posture metadata to glyph family (`U -> 0`); prevents unit-versus-variable symbol collisions (`m` meter vs *m* mass, `d` differential vs *d* distance) in dimensional analysis and scientific compilers. |

- **Minimal Executable Witness (`interaction_constitution:alphabet_encoding_return`, $|K| = 117$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `('d', 100)` retains $|H(p)| = 2$ compatible candidates (`1` reference state + **$U = 1$ unresolved aliases**) and leaves **$E = 115$ excluded states** ($U + E = 1 + 115 = 116 = M(x)$), with **$|N(R)| = 7722$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 1$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "CONCEPT-ISO80000-TYPOGRAPHY"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('d', 100)` | `('case-family', 'Latin', 'D')` | `('LAT-D', 'Latin:lower:D', cp=100)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('D', 68)` | `('case-family', 'Latin', 'D')` | `('LAT-D', 'Latin:upper:D', cp=68)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('A', 65)` | `('case-family', 'Latin', 'A')` | `('LAT-A', 'Latin:upper:A', cp=65)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('B', 66)` | `('case-family', 'Latin', 'B')` | `('LAT-B', 'Latin:upper:B', cp=66)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`CONCEPT-ISO80000-TYPOGRAPHY`) |
|---|---|
| **Identifier & Notation** | `CONCEPT-ISO80000-TYPOGRAPHY` (`ISO 80000-2`) — **Mathematical Signs, Symbols** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x64` (`100`, `0b1100100`, 4-bit codeword `1010`) $\leftrightarrow$ `0x1B` (`27` = `0x1B (ESC)`; `100 + 27 = 127`, bit weight `3 + 4 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:alphabet_encoding_return` ($\lvert K \rvert = 117$, $\lvert H(p) \rvert \in [1, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('d', 100)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(glyph, inscription, codepoint) in alphabet_encoding_return (\|K\| = 117) & ISO 80000-2 posture rules` \| **Evaluation**: `O(ISO80000; token) = ('operator/constant/unit' if upright else 'variable/parameter', codepoint_branch)` \| **Difference**: `Separates upright d, e, pi, i from italic variables and keeps singleton variants (U+03D5 vs U+03C6, U = 0) distinct` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | **Plain-ASCII / Font-Stripped Quotient ($q_{\text{ascii}}$)**: Projects a styled token `(glyph, posture, weight, role, unit_vs_quantity)` onto its unstyled ASCII/Unicode character (`'d'`, `'e'`, `'C'`, `'A'`, `'s'`, `'m'`, `'N'`, `'K'`, `'F'`, `'W'`, `'J'`). |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | The ISO 80000-2 canonical typographic section $s_{\text{ISO80000}}$ preserving posture (`normal` vs. `italic` vs. `bold` vs. `double-struck`) and explicit `(role_id, scene_ref, unit_s)` bindings in `methodologies/alphabet_return_registry.json` and `PHYSICAL_CONSTANT_SERIALIZATIONS`. |
| **Kernel Residual ($\ker(q; s)$)** | When expressions are serialized to unstyled plain text ($q_{\text{ascii}}$), the discarded posture bit creates alias fibers: - `'d'` conflates differential $\mathrm{d}$ with divisor/step $d$; - `'e'` conflates $\mathrm{e} = \exp(1)$, scientific-notation marker `'e'`, elementary charge $e$, and occurrence $e \in K$; - `'i'` conflates imaginary unit $\mathrm{i}$ with running index $i$; - `'C', 'A', 's', 'm', 'N', 'K', 'F', 'W', 'J'`. |
| **Annihilator ($C \cdot E = 0$) & Closure** | **Dimensional Homogeneity Annihilator (`dependent_constants`, $\lvert K\rvert=16$)**: Valid physical relations $F(q_1, \dots, q_n) = 0$ lie in the kernel of the SI exponent matrix $D_{\text{SI}}$ (`[s, m, kg, A, K, mol, cd]`), annihilating dimensionally inconsistent products via Buckingham $\Pi$-theorem ($D_{\text{SI}} w = 0$). \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=1$, excluded $E=115$, $U+E=116$, forbidden joint pairs $\lvert N(R) \rvert = 7722$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Non-negative integers $\mathbb{N} = \{0, 1, 2, \dots\}$ (ISO 80000-2 Clause 6), positive integers $\mathbb{N}^* = \mathbb{Z}_{>0} = \{1, 2, 3, \dots\}$, upright constants $\mathrm{\pi} = 3.14159\dots$ and $\mathrm{e} = 2.71828\dots$ \| **Complementary**: Dimensionless binomial coefficients $\binom{n}{k}$ where all 7 SI base-unit exponents `[s, m, kg, A, K, mol, cd]` vanish \| `python3 methodologies/implicative_math_engine.py --lookup "CONCEPT-ISO80000-TYPOGRAPHY"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `d` (`U+0064` = 100 = `0x64`, 7-bit `0b1100100`, `[7,4,3]` codeword `0x66`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x64 = 0x1B` = `0x1B (ESC)`); `e` (`U+0065` = 101 = `0x65`, 7-bit `0b1100101`, `[7,4,3]` codeword `0x61`, syndrome `3`, leader `0x04`, 7-bit complement `0x7F ^ 0x65 = 0x1A` = `0x1A (SUB)`); `π` (`U+03C0` = 960 = `0x3C0`, 7-bit `0b1000000`, `[7,4,3]` codeword `0x00`, syndrome `7`, leader `0x40`, 7-bit complement `0x7F ^ 0x40 = 0x3F` = `'?'`); `i` (`U+0069` = 105 = `0x69`, 7-bit `0b1101001`, `[7,4,3]` codeword `0x61`, syndrome `4`, leader `0x08`, 7-bit complement `0x7F ^ 0x69 = 0x16` = `0x16 (SYN)`)

### Domain & Projection Structure

- **Full Domain ($K$)**: Unites the **five realizations of ISO 80000-2** across `methodologies/alphabet_return_registry.json` and the checked scenes: 
  1. **ISO 80000-2 Typographic Posture Law (Upright Roman Fixed Meaning vs. Italic Variable/Quantity)**: Fixed mathematical constants, defined operators, and SI measurement units take **upright roman type (`mathvariant="normal"`)**, whereas algebraic variables, running indices, unspecified functions, and physical quantities take ***italic* type (`mathvariant="italic"`)**: 
     - **Upright Constants**: $\mathrm{e} = 2.71828\dots$, $\mathrm{\pi} = 3.14159\dots$, $\mathrm{i}^2 = -1$; 
     - **Upright Differential & Named Operators**: $\mathrm{d}x$, finite difference $\Delta x$, and $\sin, \cos, \tan, \ln, \lg, \lb, \exp, \det, \mathrm{tr}, \mathrm{rank}, \mathrm{diag}, \gcd, \mathrm{lcm}, \mathrm{ord}, \mathrm{rad}, \bmod, \mathrm{Re}, \mathrm{Im}$; 
     - **Italic Variables & Quantities**: $x, y, z, t, m, n, k, s, h, d, q, r$, and $E, m_{\mathrm{e}}, e, c, h, k_{\mathrm{B}}, G, G_{\mathrm{F}}$; 
  2. **Disambiguation of the 13 `PHYSICAL_CONSTANT_SERIALIZATIONS` Unit Strings**: Separates upright SI unit symbols (`'Hz'`, `'m s^-1'`, `'J s'`, `'C'`, `'J K^-1'`, `'mol^-1'`, `'lm W^-1'`, `'m^3 kg^-1 s^-2'`, `'(dimensionless)'`, `'m^-1'`, `'N A^-2'`, `'F m^-1'`, `'GeV^-2'`) from italic quantity/role letters: `C` (Coulomb) vs. $C$ (capacitance) and $c$ (speed of light); `A` (Ampere) vs. $A$ (vector potential); `s` (second) vs. $s$ (slice parameter); `m` (meter) vs. $m$ (modulus/mass); `N` (Newton) vs. $N$ (Avogadro $N_{\mathrm{A}}$); `K` (Kelvin) vs. $K$ (carrier / $K_{\mathrm{cd}}$); `F` (Farad) vs. $F$ (Faraday / $G_{\mathrm{F}}$); `W` (Watt) vs. $W$ (reptend / work); `J` (Joule) vs. $J$ (current density / reading subset); 
  3. **Upright Descriptive Subscripts vs. Italic Index Subscripts (`CONSTANT_SLOT_BINDINGS`)**: Separates upright descriptive labels ($k_{\mathrm{B}}, N_{\mathrm{A}}, K_{\mathrm{cd}}, G_{\mathrm{F}}, \Delta\nu_{\mathrm{Cs}}, m_{\mathrm{e}}, m_{\mathrm{p}}, H_{\mathrm{full}}$) from italic index subscripts ($x_i, y(h), c_j, \nu_k$); 
  4. **Bold Vectors/Tensors ($\mathbf{E}, \mathbf{B}, \mathbf{J}, \mathbf{A}, \mathbf{G}, \mathbf{T}_m$) vs. Italic Scalars ($E, B, J, A$)**: Separates 3-vector fields (`maxwell_flux_bound` $|K|=81$) and matrices (`signed_matrix(m)` $\mathbf{T}_m$) from scalar magnitudes; 
  5. **ISO 80000-2 Clause 6 Number Sets ($0 \in \mathbb{N}$, $[0, m)$) & Static Posture Gate**: Defines $\mathbb{N} = \{0, 1, 2, 3, \dots\}$ (including `0`, matching `DIGIT-0` $h=0, \nu(i) \ge 0$) and $\mathbb{N}^* = \mathbb{Z}_{>0} = \{1, 2, 3, \dots\}$, standardizes half-open intervals $[0, m) = [0..m[$ for canonical residues $0 \le r < m$, and marks invariant definitions in upright Roman vs. ranging variables in italic.
- **Forward Projection ($q : K \twoheadrightarrow I_p$)**: 1. **Plain-ASCII / Font-Stripped Quotient ($q_{\text{ascii}}$)**: Projects a styled token `(glyph, posture, weight, role, unit_vs_quantity)` onto its unstyled ASCII/Unicode character (`'d'`, `'e'`, `'C'`, `'A'`, `'s'`, `'m'`, `'N'`, `'K'`, `'F'`, `'W'`, `'J'`). 2. **Dimensionless Value Quotient (`dependent_constants`, $|K|=16$)**: Projects physical constant tuples `(h, e, c, eps0, mu0, alpha)` onto dimensionless coupling invariants while `further_reading` retains unit gauges.
- **Right-Inverse Section ($s : I_p \hookrightarrow K$)**: The ISO 80000-2 canonical typographic section $s_{\text{ISO80000}}$ preserving posture (`normal` vs. `italic` vs. `bold` vs. `double-struck`) and explicit `(role_id, scene_ref, unit_s)` bindings in `methodologies/alphabet_return_registry.json` and `PHYSICAL_CONSTANT_SERIALIZATIONS`.
- **Kernel Residual ($\ker(q; s)$)**: When expressions are serialized to unstyled plain text ($q_{\text{ascii}}$), the discarded posture bit creates alias fibers: 
  - `'d'` conflates differential $\mathrm{d}$ with divisor/step $d$; 
  - `'e'` conflates $\mathrm{e} = \exp(1)$, scientific-notation marker `'e'`, elementary charge $e$, and occurrence $e \in K$; 
  - `'i'` conflates imaginary unit $\mathrm{i}$ with running index $i$; 
  - `'C', 'A', 's', 'm', 'N', 'K', 'F', 'W', 'J'` conflate SI units with physical quantities unless `numeral`, `unit`, and `bindings` are separated explicitly.

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

1. **Explicit Tuple Typing in ASCII Code**: Because plain source files map roman $\mathrm{d}$ and italic $d$ to the same ASCII code `0x64 = 100`, structured tuples `(name, numeral, unit, is_exact, uncertainty, role_bindings)` and `(role_id, ('Latin', form, family), ('discrete-codepoint', cp))` preserve exact ISO 80000-2 posture and unit/quantity typing. 
  2. **$0 \in \mathbb{N}$ vs. $\mathbb{N}^* = \mathbb{Z}_{>0}$ and Weak/Positive Compositions**: Weak $k$-part compositions $\nu(i) \in \mathbb{N}$ ($\binom{N+k-1}{k-1}$) biject via $\alpha_i = \nu(i) + 1$ onto positive $k$-part compositions $\alpha_i \in \mathbb{N}^*$ of $N + k$, while $[0, m)$ realizes the residue window.

### Co-Present Coordinates Across the Shared Scene

Maintains typographic and dimensional hygiene across `LAT-A..LAT-Z`, `GR-01..GR-24`, `VAR-*`, [`CONCEPT-MATHML`](MATHML_PRESENTATION_AND_CONTENT_DOSSIER.md) (`mathvariant` attributes), [`CONCEPT-PI`](PI_DOSSIER.md) (upright $\mathrm{\pi}$ vs. italic $O(S; -), \pi(x)$), and [`CONCEPT-EXP-ZETA-MU`](EXP_ZETA_MOBIUS_DOSSIER.md) (upright $\mathrm{e}$ vs. italic $e$).

### Involutions, Complements & Annihilators

In 7-bit ASCII, `'d'` (`100 = 0x64`), `'e'` (`101 = 0x65`), `'i'` (`105 = 0x69`), and `'C'` (`67 = 0x43`) have exact 7-bit complements `0x7F ^ 100 = 27` (`ESC`), `0x7F ^ 101 = 26` (`SUB`), `0x7F ^ 105 = 22` (`SYN`), and **`0x7F ^ 'C' (67) = '<' (60)`**, while case bit `0x20` separates lowercase quantity/unit symbols from uppercase.

## 4. Concrete Domain Witnesses (`w1 = 1`, `w2 = 0` & `w1..w6`) for Scale Covariance & Posture/Sign Disambiguation

Within the six-witness PRCT vector `w1..w6 = (1, 0, 2, 1, 10, 3)`, ISO 80000-2 directly specifies unit-scale covariance (`w1 = 1`) and posture/sign branch separation (`w2 = 0`):

| Witness | Value | Unstyled / Unguarded Failure Mode | ISO 80000-2 & SI Dimensional Resolution |
|---|---:|---|---|
| **`w1` (Scale Covariance)** | `1` | Rescaling unit $s \mapsto 2s$ shifts $\mathrm{cov}(2s, s) = 2 \ne \mathrm{cov}(s, s) = 1$ (excess `2 - 1 = 1`) | Explicit upright SI unit vector `[s, m, kg, A, K, mol, cd]` (`D_SI w = 0`) tracks every scale factor |
| **`w2` (Posture & Sign Collision)** | `0` | Plain ASCII `'d' - 'd' = 0` merges upright $\mathrm{d}x$ with italic $d \cdot x$, and $x^2$ merges $\pm 1$ ($1^2 - (-1)^2 = 0$) | Upright `mathvariant="normal"` ($\mathrm{d}, \mathrm{e}, \mathrm{i}, \mathrm{C}$) separates operators/constants/units from italic variables ($d, e, i, C$) and signed branches |
| **`w3` (Affine Offset Shift)** | `2` | Stripping ground offset (Celsius vs. Kelvin or $(L+N)^2 - L^2 - N^2 = 2LN = 2$) corrupts ratios | ISO 80000-1 separates absolute thermodynamic `K` from affine offset scales |
| **`w4..w6` (Vector, Metric, Binding)** | `(1, 10, 3)` | Scalar $E$ conflated with bold $\mathbf{E}$ (`w4=1` hidden axis), unguarded bounds (`w5=10`), and homographs (`w6=3`) | Bold tensors $\mathbf{E}, \mathbf{B}$, half-open intervals $[0, m)$, and `PHYSICAL_CONSTANT_SERIALIZATIONS` bindings |

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:alphabet_encoding_return`, $|K| = 117$)**: Evaluating Observation 1 at anchor `('d', 100)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 115$ states ($M(x) = 116$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -113$ across $[-115, -113]$):

$$U(x; a) + E(x; a) = 1 + 115 = 116 = M(x), \qquad \frac{1}{116} + \frac{115}{116} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `('d', 100)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 1, 0, 115)` (summing to `|K| = 117`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor); `U_min = 0 < U_max = 1` (mixed regular/singular rank-drop seam across `K`). Caseless numerals (`0..9`), punctuation, and technical variants (`VAR-*`) already sit at null primary aliasing (`U = 0`, singleton fiber), whereas ordinary Latin and Greek letters form 2-state uppercase/lowercase fibers (`U = 1`, bit-5 `0x20` shift) until Observation 2 restores exact codepoints. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `7839` marginal output combinations, only `117` occur on valid states, leaving **`|N(R)| = 7722` impossible joint pairs** (for instance `(('case-family', 'Latin', 'D'), (('LAT-A', 'Channel Admission, Coordinate Frame Datum & Case Bit Split'), ('Latin', 'upper', 'A'), ('discrete-codepoint', 65))), (('case-family', 'Latin', 'D'), (('LAT-A', 'Channel Admission, Coordinate Frame Datum & Case Bit Split'), ('Latin', 'lower', 'A'), ('discrete-codepoint', 97)))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:alphabet_encoding_return` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 7722$ inadmissible `(Obs 1, Obs 2)` pairs (`7839 - 117 = 7722`). Minimal cross-boundary interaction requires `1` bit(s) from Observation 2 ($\lceil \log_2(2) \rceil = 1$ across $U \in [0, 1]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:alphabet_encoding_return` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:alphabet_encoding_return`, Observation 1 fiber size reaches `|H(p)| <= 2` (with `U(x; a) = 1` here and `U <= 1` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:alphabet_encoding_return`).
- **Verified Equation Domains**:
  - **`interaction_constitution:alphabet_encoding_return`** (`|K| = 117`, attained output pairs `|A(R)| = 117`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 67 x 117 = 7839`, **impossible joint pairs `|N(R)| = 7722`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [116, 116]`, contrast `D in [-115, -113]`. Anchor `('d', 100)` -> `Obs 1 = ('case-family', 'Latin', 'D')`, `Obs 2 = (('LAT-D', 'Directed Difference, Divisor Lattice & Signed Contrast'), ('Latin', 'lower', 'D'), ('discrete-codepoint', 100))` (`|H(p)|=2`, `E=115`, `|H(Omega)|=1`, `U=1`, `M=116`, `D=-113`).
  - **`interaction_constitution:dependent_constants`** (`|K| = 16`, attained output pairs `|A(R)| = 16`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 2 x 16 = 32`, **impossible joint pairs `|N(R)| = 16`**): `|H(p)| in [8, 8]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [7, 7]`, span `M in [15, 15]`, contrast `D in [0, 0]`. Anchor `(1/137, 1, 1, 1)` -> `Obs 1 = 1`, `Obs 2 = (1/137, 2/137, 137/2)` (`|H(p)|=8`, `E=8`, `|H(Omega)|=1`, `U=7`, `M=15`, `D=0`).
  - **`interaction_constitution:cosmological_units`** (`|K| = 48`, attained output pairs `|A(R)| = 48`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 14 x 16 = 224`, **impossible joint pairs `|N(R)| = 176`**): `|H(p)| in [1, 5]`, `|H(f)| in [3, 3]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 4]`, span `M in [47, 47]`, contrast `D in [-46, -38]`. Anchor `(1, 1, 2, 1, 1)` -> `Obs 1 = 12`, `Obs 2 = (1, 1, 2, 1)` (`|H(p)|=5`, `E=43`, `|H(Omega)|=1`, `U=4`, `M=47`, `D=-38`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`CONCEPT-ISO80000-TYPOGRAPHY`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 115` excluded (distinct from 7-bit complement `0x7F ^ 0x64 = 0x1B` = `0x1B (ESC)`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 1` unresolved (`U in [0, 1]`, `U + E = 116 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 7722$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 117 \hookrightarrow K'$; 12-bit vector `0x57D` (`256/4096` closures, key `A0_SINGLETON_JOINT`, `A2_EVEN_PARITY_INDEX`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`, `A10_MULTI_SCENE_ROLE`; attribute `A1_PRINTABLE_MIRROR` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 6. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`CONCEPTS/00_SCENE_AND_INDEX_ATLAS.md`](00_SCENE_AND_INDEX_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: `ISO 80000-2` (`Quantities and units — Part 2: Mathematics`), `ISO 80000-1` (`SI units`), differential `dx` vs. difference `Delta x` vs. partial, encoding vs. mathematical role, `methodologies/alphabet_return_registry.json` ([`LAT-D`](../FIELDS/05_NOTATION/LAT_D_DOSSIER.md), [`LAT-C`](../FIELDS/08_PHYSICS/LAT_C_DOSSIER.md))
- **Typed Greek Operations**: `pi` (upright constant $\mathrm{\pi}$ vs. italic projection/prime-count $\pi$), `Delta` (upright increment $\Delta x$ vs. Laplacian), `mu` (SI prefix $\mathrm{\mu}$ / $\mu_0$ vs. Möbius $\mu(n)$), `Omega` (Ohm $\mathrm{\Omega}$ vs. $\Omega(n)$)
- **Latin & Companion Roles**: [`LAT-D`](../FIELDS/05_NOTATION/LAT_D_DOSSIER.md) (upright differential $\mathrm{d}x$ vs. italic divisor $d$), [`LAT-E`](../FIELDS/08_PHYSICS/LAT_E_DOSSIER.md) (upright Euler $\mathrm{e} = \exp(1)$ vs. italic charge $e$ and $E$), [`LAT-I`](../FIELDS/01_RELATIONS/LAT_I_DOSSIER.md) (upright $\mathrm{i}^2 = -1$ vs. italic index $i$ and current $I$), [`LAT-C`](../FIELDS/08_PHYSICS/LAT_C_DOSSIER.md), [`LAT-A`](../FIELDS/07_LINGCODE/LAT_A_DOSSIER.md), [`LAT-S`](../FIELDS/08_PHYSICS/LAT_S_DOSSIER.md), [`LAT-M`](../FIELDS/05_NOTATION/LAT_M_DOSSIER.md), [`LAT-N`](../FIELDS/02_LOGIC_AND_COMPOSITION/LAT_N_DOSSIER.md), [`LAT-K`](../FIELDS/01_RELATIONS/LAT_K_DOSSIER.md), [`LAT-F`](../FIELDS/04_NUMERALS_AND_CODES/LAT_F_DOSSIER.md), [`LAT-W`](../FIELDS/04_NUMERALS_AND_CODES/LAT_W_DOSSIER.md), [`LAT-J`](../FIELDS/01_RELATIONS/LAT_J_DOSSIER.md), [`LAT-V`](../FIELDS/05_NOTATION/LAT_V_DOSSIER.md)
- **Verified Equation Domains**: `interaction_constitution:alphabet_encoding_return`, `interaction_constitution:dependent_constants`, `interaction_constitution:cosmological_units`
- **Primary Integer & Combinatorial Invariants**: Non-negative integers $\mathbb{N} = \{0, 1, 2, \dots\}$ (ISO 80000-2 Clause 6), positive integers $\mathbb{N}^* = \mathbb{Z}_{>0} = \{1, 2, 3, \dots\}$, upright constants $\mathrm{\pi} = 3.14159\dots$ and $\mathrm{e} = 2.71828\dots$
- **Complementary & Kernel Invariants**: Dimensionless binomial coefficients $\binom{n}{k}$ where all 7 SI base-unit exponents `[s, m, kg, A, K, mol, cd]` vanish

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('d', 100)` in `interaction_constitution:alphabet_encoding_return` ($|K| = 117$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 2$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:alphabet_encoding_return`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`CONCEPT-ISO80000-TYPOGRAPHY`)**: What observable $O(\text{role}; x)$ and variation law does `CONCEPT-ISO80000-TYPOGRAPHY` evaluate on `interaction_constitution:alphabet_encoding_return`, and how does its 7-bit mirror `0x7F ^ 0x64` differ from carrier exclusion?
4. **ISO 80000-2 Witnesses `w1 = 1` & `w2 = 0`**: How do `w1 = 1` and `w2 = 0` illustrate why plain unstyled numerals and letters fail without ISO 80000-2 posture and SI unit tags?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ and $E(x; a) = |K| - |H(p)| = 117 - 2 = 115$, with $1 + 115 = 116 = M(x)$ (`1/116 + 115/116 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 7839$ marginal grid combinations, $|A(R)| = 117$ occur, leaving **$|N(R)| = 7722$** impossible joint output pairs.
- **Answer 3**: `CONCEPT-ISO80000-TYPOGRAPHY` evaluates `O(ISO80000; token) = ('operator/constant/unit' if upright else 'variable/parameter', codepoint_branch)` with variation law `Separates upright d, e, pi, i from italic variables and keeps singleton variants (U+03D5 vs U+03C6, U = 0) distinct`. Its 7-bit ASCII mirror is `0x7F ^ 0x64 = 0x1B` (`27` = `0x1B (ESC)`, `100 + 27 = 127`, bit weight `3 + 4 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 115`) depends strictly on the declared domain $K$.
- **Answer 4**: `w1 = 1` records the scale-covariance shift $\mathrm{cov}(2s, s) - \mathrm{cov}(s, s) = 2 - 1 = 1$ when unit scaling is omitted, while `w2 = 0` records zero ASCII/square separation ($1^2 - (-1)^2 = 0$ and `'d' - 'd' = 0`) when sign or roman-versus-italic posture is stripped, merging differential $\mathrm{d}x$ and Euler's $\mathrm{e}$ with product $d x$ and charge $e$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [ISO MathML](MATHML_PRESENTATION_AND_CONTENT_DOSSIER.md) · **[Concepts & Continuum](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [ISO X3D](X3D_SCENE_GRAPH_LIGHTING_AND_VIEWPOINT_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
