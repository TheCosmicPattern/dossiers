# `OP-PERCENT` (`%` (`mod`)) — Modulo Operator, Cyclic Remainder Projection, Parity Check & Scale/Format-Channel Prefix

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Operators & Punctuation](README.md)** · ← [OP-07 ^](OP_07_CARET_BIT_XOR_SURFACE_DOSSIER.md) \| [OP-09 !](OP_09_BANG_NOT_COMPLEMENT_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`OP-PERCENT`)**: `'%'` (`37`) complements `'Z'` (`90`) via `0x7F`: `x % m` executes cyclic remainder projection `r_m(x)`, routing completed quotient multiples `floor(x/m)` into the complementary quotient fiber (`alphabet_encoding_return`).
- **Misunderstanding Addressed**: People routinely treat `x % m` as an invertible state or discard the winding quotient `floor(x/m)`, forgetting that `m*Z` collapses onto `0` modulo `m` and that format-channel `%` tags must stay separate from arithmetic residue.
- **Space Bridged**: Bridges cyclic residue projection `r_m(x) in {0..m-1}` (`ker(mod m) = m*Z`, `U = 2..24` in `rho`) with its complementary floor quotient `floor(x/m)` and caseless `alphabet_encoding_return` parity mirror `'%' ^ 'Z' = 0x7F`.
- **7-Bit Complement & Parity Geometry**: `0x25` ('%') $\oplus \mathtt{0x7F} = \mathtt{0x5A}$ ('Z'; `37 + 90 = 127`, bit-weights `3 + 4 = 7`) — distinct from carrier exclusion ($E = 115$).
- **Concrete Picture (`OP-PERCENT` on `alphabet encoding return`)**: Modular reduction `x % m` projects integers onto the `m`-state cycle `{0..m-1}` while omitting winding count `floor(x/m)`; in `alphabet_encoding_return` (`|K| = 117`), `'%'` (`0x25`) occupies a caseless singleton fiber (`U = 0`) and pairs with `'Z'` (`0x5A`) under `0x7F` complementation.
  - **Reason:** Pairing `(b * r) % m` with `floor((b * r) / m)` reconstructs `b * r = m * q + rem` without loss (`U = 0` on units), and keeping `'%'` (`0x25`) distinct from `'Z'` (`0x5A`) preserves exact `0x7F` complementation.
  - **Failing Twin:** Reporting `x % m` alone erases `m * floor(x/m)` (`|H(p)| = 26` in `rho`), and naive case-folding collapses `'Z'` (`90`) onto `'z'` (`122`).

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Arithmetic · Logic · Description) |
|---|---|---|
| **`OP-PERCENT`** | Retains residue `x % m` alone while discarding integer winding multiple `m * (x // m)` in `m*Z`; folds case or compatibility glyphs together without recording the omitted case bit or codepoint branch. | Adjoins discrete codepoint and case-posture metadata to glyph family (`U -> 0`); pairs cyclic ring-buffer remainder `x mod m` with quotient winding `floor(x/m)` for invertible Euclidean address reconstruction. |

- **Minimal Executable Witness (`interaction_constitution:alphabet_encoding_return`, $|K| = 117$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `('Z', 90)` retains $|H(p)| = 2$ compatible candidates (`1` reference state + **$U = 1$ unresolved aliases**) and leaves **$E = 115$ excluded states** ($U + E = 1 + 115 = 116 = M(x)$), with **$|N(R)| = 7722$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 1$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "OP-PERCENT"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('Z', 90)` | `('case-family', 'Latin', 'Z')` | `('LAT-Z', 'Latin:upper:Z', cp=90)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('z', 122)` | `('case-family', 'Latin', 'Z')` | `('LAT-Z', 'Latin:lower:Z', cp=122)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('A', 65)` | `('case-family', 'Latin', 'A')` | `('LAT-A', 'Latin:upper:A', cp=65)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('B', 66)` | `('case-family', 'Latin', 'B')` | `('LAT-B', 'Latin:upper:B', cp=66)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`OP-PERCENT`) |
|---|---|
| **Identifier & Notation** | `OP-PERCENT` (`%` (`mod`)) — **Modulo Operator, Cyclic Remainder Projection, Parity Check & Scale/Format-Channel Prefix** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x25` (`37`, `0b0100101`, 4-bit codeword `0011`) $\leftrightarrow$ `0x5A` (`90` = `'Z'`; `37 + 90 = 127`, bit weight `3 + 4 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:alphabet_encoding_return` ($\lvert K \rvert = 117$, $\lvert H(p) \rvert \in [1, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('Z', 90)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `('%', 37) in glyph_multiplex_rows (\|K\| = 117) & Euclidean remainder r_m(x) = x - m*floor(x/m)` \| **Evaluation**: `O(PERCENT; x, m) = x mod m in {0..m-1} (cyclic residue projection & singleton operator glyph U = 0)` \| **Difference**: `'%' (0x25) ^ 'Z' (0x5A) == 0x7F; ker(mod m) = m*Z is retained by floor quotient q_m(x) = floor(x/m)` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Canonical remainder $q_\%(x, m) = x \bmod m = x - m\lfloor x / m \rfloor \in \{0, \dots, m-1\}$. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Least-nonnegative representative section $s(r) = r \in \{0, \dots, m-1\}$. |
| **Kernel Residual ($\ker(q; s)$)** | The discarded integer winding multiple $m\lfloor x / m \rfloor$, whose block count $\lfloor x / m \rfloor$ is tracked separately by `Q` / `//` (Observation 2 in `rho`). |
| **Annihilator ($C \cdot E = 0$) & Closure** | At fixed modulus $m$, $C_\%(x) = x \bmod m$ annihilates the entire period lattice $m\mathbb{Z}$ ($C_\%(x + k m) = C_\%(x)$). In `rho` ($\lvert K(op)\rvert=112$), Observation 1 `(b * r) % m` has $\lvert H(p)\rvert \in [6, 26], \lvert H(f)\rvert \in [1, 62], \lvert H(\Omega)\rvert \in [1, 21], U \in [2, 24], M \in [91, 111]$. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=1$, excluded $E=115$, $U+E=116$, forbidden joint pairs $\lvert N(R) \rvert = 7722$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Euclidean remainder triangle $n \bmod k = n - k\lfloor n/k \rfloor$, binary parity sequence $n \bmod 2 \in \{0, 1\}$, and fixed-modulus periodic remainder sequences $n \bmod m$ \| **Complementary**: Euclidean floor quotient $\lfloor n/k \rfloor$ (dropped by `%`) and reflected complement remainder $(k - 1) - (n \bmod k)$ \| `python3 methodologies/implicative_math_engine.py --lookup "OP-PERCENT"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `%` (`U+0025` = 37 = `0x25`, 7-bit `0b0100101`, `[7,4,3]` codeword `0x2D`, syndrome `4`, leader `0x08`, 7-bit complement `0x7F ^ 0x25 = 0x5A` = `'Z'`)

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

Cross-linked directly with [`MOD/MOD_DOSSIER.md`](../MOD/MOD_DOSSIER.md), `%` serves two complementary roles:
1. **Arithmetic Bound & Winding Split (`rho`, `phi`, `chi`, `Eta_unit`)**: `(b * r) % m` (Observation 1 in `rho`) discards the winding quotient `(b * r) // m` (Observation 2) so that $b r = m((b r) // m) + ((b r) \bmod m)$. When $x = k m$, `x % m == 0` certifies exact divisibility without erasing the quotient block count $k = x // m$.
2. **Normalized Percentage Ratio & Format-Channel Specifier (`x% = x / 100`, `%d / %x / %s`)**: In quantitative exposition and typed formatting, `%` either normalizes a dimensionless ratio per hundred ($x\% = x/100$) or introduces a typed format/metadata channel tag without conflating channel syntax with the underlying integer residue.

### Co-Present Coordinates Across the Shared Scene

What `%` drops—the floor quotient $\lfloor (b r) / m \rfloor$—is the primary coordinate of [`Q/Q_DOSSIER.md`](../Q/Q_DOSSIER.md) and [`OP-SLASH`](OP_05_SLASH_DIV_QUOTIENT_DOSSIER.md) (`//`), while its divisibility test `(x % k == 0)` constructs the divisor lattice `divisors(n)` used by [`GR-zeta`](../FIELDS/03_ARITHMETIC/GR_06_ZETA_DOSSIER.md), [`GR-mu`](../FIELDS/03_ARITHMETIC/GR_12_MU_DOSSIER.md), [`GR-tau`](../FIELDS/03_ARITHMETIC/GR_19_TAU_DOSSIER.md), [`GR-phi`](../FIELDS/08_PHYSICS/GR_21_PHI_DOSSIER.md), and [`GR-omega`](../FIELDS/08_PHYSICS/GR_24_OMEGA_DOSSIER.md).

### Involutions, Complements & Annihilators

ASCII `%` (`0x25` = `37` = `0b0100101`) has 7-bit bitwise complement `0x7F ^ 0x25 = 0x5A` (`90` = `'Z'`, cyclic zero closure [`LAT-Z`](../FIELDS/08_PHYSICS/LAT_Z_DOSSIER.md) / [`GR-zeta`](../FIELDS/03_ARITHMETIC/GR_06_ZETA_DOSSIER.md)). Thus `%` (`37`, modular cycle residue) and `'Z'` (`90`, cyclic zero closure) satisfy `37 + 90 = 127` (`0x7F`) with `popcount(37) + popcount(90) = 3 + 4 = 7`.

## 4. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:alphabet_encoding_return`, $|K| = 117$)**: Evaluating Observation 1 at anchor `('Z', 90)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 115$ states ($M(x) = 116$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -113$ across $[-115, -113]$):

$$U(x; a) + E(x; a) = 1 + 115 = 116 = M(x), \qquad \frac{1}{116} + \frac{115}{116} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `('Z', 90)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 1, 0, 115)` (summing to `|K| = 117`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor); `U_min = 0 < U_max = 1` (mixed regular/singular rank-drop seam across `K`). Caseless numerals (`0..9`), punctuation, and technical variants (`VAR-*`) already sit at null primary aliasing (`U = 0`, singleton fiber), whereas ordinary Latin and Greek letters form 2-state uppercase/lowercase fibers (`U = 1`, bit-5 `0x20` shift) until Observation 2 restores exact codepoints. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `7839` marginal output combinations, only `117` occur on valid states, leaving **`|N(R)| = 7722` impossible joint pairs** (for instance `(('case-family', 'Latin', 'Z'), (('LAT-A', 'Channel Admission, Coordinate Frame Datum & Case Bit Split'), ('Latin', 'upper', 'A'), ('discrete-codepoint', 65))), (('case-family', 'Latin', 'Z'), (('LAT-A', 'Channel Admission, Coordinate Frame Datum & Case Bit Split'), ('Latin', 'lower', 'A'), ('discrete-codepoint', 97)))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:alphabet_encoding_return` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 7722$ inadmissible `(Obs 1, Obs 2)` pairs (`7839 - 117 = 7722`). Minimal cross-boundary interaction requires `1` bit(s) from Observation 2 ($\lceil \log_2(2) \rceil = 1$ across $U \in [0, 1]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:alphabet_encoding_return` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:alphabet_encoding_return`, Observation 1 fiber size reaches `|H(p)| <= 2` (with `U(x; a) = 1` here and `U <= 1` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:alphabet_encoding_return`).
- **Verified Equation Domains**:
  - **`interaction_constitution:alphabet_encoding_return`** (`|K| = 117`, attained output pairs `|A(R)| = 117`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 67 x 117 = 7839`, **impossible joint pairs `|N(R)| = 7722`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [116, 116]`, contrast `D in [-115, -113]`. Anchor `('Z', 90)` -> `Obs 1 = ('case-family', 'Latin', 'Z')`, `Obs 2 = (('LAT-Z', 'Integer Ring, Zero-Holonomy Loop & Modulo Mirror'), ('Latin', 'upper', 'Z'), ('discrete-codepoint', 90))` (`|H(p)|=2`, `E=115`, `|H(Omega)|=1`, `U=1`, `M=116`, `D=-113`).
  - **`interaction_constitution:finite_return`** (`|K| = 5`, attained output pairs `|A(R)| = 5`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 3 x 3 = 9`, **impossible joint pairs `|N(R)| = 4`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 2]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [4, 4]`, contrast `D in [-3, -1]`. Anchor `('return', 0, 0, 0)` -> `Obs 1 = 0`, `Obs 2 = 0` (`|H(p)|=2`, `E=3`, `|H(Omega)|=1`, `U=1`, `M=4`, `D=-1`).
  - **`interaction_constitution:action_coefficient_return`** (`|K| = 54`, attained output pairs `|A(R)| = 46`, `unique_occurrence_by_state = False`, marginal grid `|U(R)| = 13 x 18 = 234`, **impossible joint pairs `|N(R)| = 188`**): `|H(p)| in [1, 14]`, `|H(f)| in [3, 3]`, `|H(Omega)| in [1, 3]`, aliases `U in [0, 12]`, span `M in [51, 53]`, contrast `D in [-52, -26]`. Anchor `(0, 1, -1, 0)` -> `Obs 1 = ('empty',)`, `Obs 2 = (0, 1, -1)` (`|H(p)|=14`, `E=40`, `|H(Omega)|=2`, `U=12`, `M=52`, `D=-26`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`OP-PERCENT`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 115` excluded (distinct from 7-bit complement `0x7F ^ 0x25 = 0x5A` = `'Z'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 1` unresolved (`U in [0, 1]`, `U + E = 116 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 7722$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 117 \hookrightarrow K'$; 12-bit vector `0xD7B` (`512/4096` closures, key `A1_PRINTABLE_MIRROR`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`, `A10_MULTI_SCENE_ROLE`, `A11_STAIRCASE_OR_SLICE_INVARIANT`; attribute `A2_EVEN_PARITY_INDEX` is `0` here and `1` at [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](../CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md)) |

## 5. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md`](00_OPERATOR_SYMBOLOGY_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: modulo congruence (`mod`), remainder (`rem`), Euclidean `divmod`, and multiplicative order `ord`
- **Typed Greek Operations**: `rho` (`(b * r) % m` with `(b * r) // m`), `Phi` & `phi` (`length % k == 0`), `chi` (`1 if x % 2 == 0 else -1`), `Eta_unit` (`(-x) % (1 << width)`)
- **Latin & Companion Roles**: [`MOD`](../MOD/MOD_DOSSIER.md), [`LAT-R`](../FIELDS/01_RELATIONS/LAT_R_DOSSIER.md) (Euclidean remainder & section return), [`LAT-M`](../FIELDS/05_NOTATION/LAT_M_DOSSIER.md) (modulus $m$), [`LAT-Q`](../FIELDS/03_ARITHMETIC/LAT_Q_DOSSIER.md) (`//` floor-quotient companion)
- **Verified Equation Domains**: `interaction_constitution:alphabet_encoding_return`, `interaction_constitution:finite_return`, `interaction_constitution:action_coefficient_return`
- **Primary Integer & Combinatorial Invariants**: Euclidean remainder triangle $n \bmod k = n - k\lfloor n/k \rfloor$, binary parity sequence $n \bmod 2 \in \{0, 1\}$, and fixed-modulus periodic remainder sequences $n \bmod m$
- **Complementary & Kernel Invariants**: Euclidean floor quotient $\lfloor n/k \rfloor$ (dropped by `%`) and reflected complement remainder $(k - 1) - (n \bmod k)$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('Z', 90)` in `interaction_constitution:alphabet_encoding_return` ($|K| = 117$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 2$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:alphabet_encoding_return`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`OP-PERCENT`)**: What observable $O(\text{role}; x)$ and variation law does `OP-PERCENT` evaluate on `interaction_constitution:alphabet_encoding_return`, and how does its 7-bit mirror `0x7F ^ 0x25` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ and $E(x; a) = |K| - |H(p)| = 117 - 2 = 115$, with $1 + 115 = 116 = M(x)$ (`1/116 + 115/116 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 7839$ marginal grid combinations, $|A(R)| = 117$ occur, leaving **$|N(R)| = 7722$** impossible joint output pairs.
- **Answer 3**: `OP-PERCENT` evaluates `O(PERCENT; x, m) = x mod m in {0..m-1} (cyclic residue projection & singleton operator glyph U = 0)` with variation law `'%' (0x25) ^ 'Z' (0x5A) == 0x7F; ker(mod m) = m*Z is retained by floor quotient q_m(x) = floor(x/m)`. Its 7-bit ASCII mirror is `0x7F ^ 0x25 = 0x5A` (`90` = `'Z'`, `37 + 90 = 127`, bit weight `3 + 4 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 115`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [OP-07 ^](OP_07_CARET_BIT_XOR_SURFACE_DOSSIER.md) · **[Operators & Punctuation](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [OP-09 !](OP_09_BANG_NOT_COMPLEMENT_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
