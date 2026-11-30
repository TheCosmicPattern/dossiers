# `LAT-N` (`n / N`) — Logical Complement, Forbidden Joint Pairs & Null-Domain Separation

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 02 · Logic & Composition](README.md)** · ← [LAT-B (b/B)](LAT_B_DOSSIER.md) \| [GR-03 (γ/Γ)](GR_03_GAMMA_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Misunderstanding Addressed, Intuition & Concrete Witness

- **Misunderstanding Addressed:** Collapsing empty solution sets `()`, division-by-zero singularities (`undefined`), out-of-domain inputs (`outside-domain`), and numeric `0` into one untyped `False` or `0` sentinel.
- **Space Bridged:** Between a coarse boolean admissibility check (`True` / `False`) and the five distinct typed outcomes of partial algebraic and analytic equations.
- **Concrete Picture (`5` Equations, `5` Distinct Outcomes):** Ask five basic equations for a real solution:
  1. `x^2 = -1` -> real solution set is empty `()` (well-defined question, zero real roots);
  2. `1 / 0` -> `undefined` (division by zero has no value);
  3. `log(0)` on `x > 0` -> `outside-domain` (argument violates the domain constraint `x > 0`);
  4. `x^2 = 0` -> valid balanced zero `(0,)` (an actual root, not absence);
  5. `x^2 = 1` -> valid pair `(-1, 1)`.
  A single `False` merges cases 1–3 (`U = 2` aliases); coercing "no answer" to `0` merges cases 1–3 with case 4.
- **Reason:** Emptiness (`()`), undefinedness, domain violation, and zero (`(0,)`) sit in distinct fibers of the outcome space; only retaining the typed tag separates them cleanly.
- **Failing Twin:** Returning `0` or untyped `False` for `x^2 = -1` and `1/0` makes `1/0 == (x^2 = -1)` and risks downstream division or averaging with `x^2 = 0`.
- **7-Bit Complement & Parity Geometry:** `0x6E` (`'n'`) $\oplus \mathtt{0x7F} = \mathtt{0x11}$ (`DC1`; `110 + 17 = 127`, bit-weights `5 + 2 = 7`) — fixed-width bitwise duality, distinct from carrier exclusion ($E = 2$).

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`LAT-N`** | Treats `n / N` as an unanchored variable label independent of its ASCII parity seat; collapses empty solution sets `()`, undefined inputs, and numeric `0` into a single untyped `False` or null state. | Separates empty solution sets, undefined domain inputs, boolean `False`, and numeric `0` across relational outer joins, serialization schemas, and partial-function evaluators. |

- **Minimal Executable Witness (`interaction_constitution:empty_source_not_zero`, $|K| = 5$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `('real-square', -1)` retains $|H(p)| = 3$ compatible candidates (`1` reference state + **$U = 2$ unresolved aliases**) and leaves **$E = 2$ excluded states** ($U + E = 2 + 2 = 4 = M(x)$), with **$|N(R)| = 5$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 2$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "LAT-N"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('real-square', -1)` | `False` | `('solutions', ())` | **Reference State** ($x \in H(\Omega; x)$) |
| `('reciprocal', 0)` | `False` | `('undefined', 'nonzero-domain')` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('real-square', 0)` | `True` | `('solutions', (0,))` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`LAT-N`) |
|---|---|
| **Identifier & Notation** | `LAT-N` (n / N) — **Logical Complement, Forbidden Joint Pairs & Null-Domain Separation** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x6E` (`110`, `0b1101110`, 4-bit codeword `1101`) $\leftrightarrow$ `0x11` (`17` = `0x11 (DC1)`; `110 + 17 = 127`, bit weight `5 + 2 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:empty_source_not_zero` ($\lvert K \rvert = 5$, $\lvert H(p) \rvert \in [2, 3]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('real-square', -1)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(kind, x) in {('real-square',-1), ('real-square',0), ('real-square',1), ('reciprocal',0), ('positive-domain',0)}` \| **Evaluation**: `O(N; kind, x) = (admissible_bool, exact_fiber_or_domain_tag)` \| **Difference**: `Separates ('solutions', ()), ('undefined', 'nonzero-domain'), ('outside-domain', 'positive-real'), and ('solutions', (0,))` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:empty_source_not_zero` into `2` primary classes ($\lvert H(p)\rvert \in [2, 3]$). Distinguish attained zero, admissible unobserved, excluded support, and undefined operation. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s('False') = ('real-square', -1)$ ($q \circ s = \mathrm{id}$ across `2` classes of `interaction_constitution:empty_source_not_zero`). |
| **Kernel Residual ($\ker(q; s)$)** | The typed failure/root tag dropped by a boolean `True`/`False` check (`U in [1, 2]` aliases): `False` hides whether the equation had zero real roots `()`, divided by zero `undefined`, or left its domain `outside-domain`. |
| **Annihilator ($C \cdot E = 0$) & Closure** | In `empty_source_not_zero` ($\lvert K\rvert=5$), the coarse boolean admissibility gate (Observation 1) merges all three negative or inadmissible states ($\lvert H_{\mathrm{False}}\rvert = 3$, $\lvert H_{\mathrm{True}}\rvert = 2$, $U = 2$ or $1$); adjoining Observation 2 resolves all 5 states into singletons ($\lvert H(\Omega)\rvert = 1, U = 0$). \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=2$, excluded $E=2$, $U+E=4$, forbidden joint pairs $\lvert N(R) \rvert = 5$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Total histogram weight $N = \sum \nu$, non-divisor complement $n - d(n)$, fixed-point-free derangements $!n$ \| **Complementary**: Positive divisor count $d(n)$, full binary hypercube cardinality $2^n$ \| `python3 methodologies/implicative_math_engine.py --lookup "LAT-N"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 02 · Logic & Composition](00_LOGIC_AND_COMPOSITION_ATLAS.md)** ($\mathcal{E}_{\mathrm{log}}$ — Boolean Connectives, Overlap Pullbacks, Adjoint Modalities & Carrier-Relative Exclusion; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x2A` FRAME `'*'` (bits `{1:WHAT, 3:WHO, 5:HOW}`) $\leftrightarrow$ `0x55` LENS `'U'` (bits `{0:WHERE, 2:WHEN, 4:WHICH, 6:WHY}`), 7-bit complement shell `FRAME` (`'*' = 0x2A`, multiplicative/intersection frame) $\leftrightarrow$ `LENS` (`'U' = 0x55`, alternating parity mask `01010101`); co-hosted field peers: [`LAT-B`](LAT_B_DOSSIER.md), [`GR-gamma`](GR_03_GAMMA_DOSSIER.md), [`GR-delta`](GR_04_DELTA_DOSSIER.md), [`GR-eta`](GR_07_ETA_DOSSIER.md), [`GR-iota`](GR_09_IOTA_DOSSIER.md))
- **Family & Kind**: `N` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `n` (`U+006E` = 110, 7-bit `0x6E`), `N` (`U+004E` = 78, 7-bit `0x4E`)
- **Case & Bitwise Arithmetic**: `ord('n') - ord('N') = 110 - 78 = 32`, `ord('n') ^ ord('N') = 32` (`0x20`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 110 = 128*0 + (102 ^ 8)` (`low7 = 0x6E = 0b1101110`, `syndrome = 4`, `codeword = 0x66`, `coset_leader = 0x08`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x6E = 0x11` (`17` = `0x11 (DC1)`, `0b0010001`, `cw = 0x19`, `syn = 4`, `leader = 0x08`; `110 + 17 = 127`, bit weight `5 + 2 = 7`)
- **Systems Role**: Separates empty root fibers, division singularities, excluded domains, and numeric zero into four distinct mathematical states while counting total weight N and impossible joint pairs N(R) ('N' ^ '1' = 0x7F).
- **Constant & SI Bindings**: Coupled-constant slots: `NA`; Physical constant serializations: `N_A=6.02214076e23 mol^-1 (exact)`.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: `LAT-N` (logical complement & null-domain separation) is routed to `interaction_constitution:empty_source_not_zero` ($|K|=5$ states: `('real-square', -1)`, `('real-square', 0)`, `('real-square', 1)`, `('reciprocal', 0)`, `('positive-domain', 0)`). Here the coarse boolean admissibility check (Observation 1 $\in \{\mathrm{False}, \mathrm{True}\}$) conflates three distinct failure modes into `False`: empty real root fiber (`rhs = -1`), division-by-zero singularity (`reciprocal at 0`), and domain exclusion (`positive-domain at 0`), while `rhs = 0` yields `True` with solution `(0)`. Thus `LAT-N` proves on disk that **an empty solution fiber, an undefined operation, a domain exclusion, and numeric `0` are four distinct mathematical objects**.
- **Co-Present Coordinates Across the Shared Scene**: By separating `('solutions', ())`, `('undefined', 'nonzero-domain')`, `('outside-domain', 'positive-real')`, and `('solutions', (0,))` in Observation 2, `LAT-N` records the exact four-way distinction among empty set, undefined input, excluded domain, and balanced zero across the corpus.
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x6E = 0x11` (`0x11 (DC1)`) satisfies `110 + 17 = 127` with bit weight `5 + 2 = 7`.
  - **Bitwise Upper-Mirror & Case-Bit Duality (`LAT-N`)**: Complementing uppercase `'N'` (`0x4E` = 78) across the 7-bit wall gives `0x7F ^ ord('N') = 0x31` (`'1'`, decimal 49; `78 + 49 = 127`) — digit `1` (`0x31`, `78 + 49 = 127`, `0x4E ^ 0x31 = 0x7F`). Meanwhile, because bit 5 (`0x20` = 32) of `'N'` (`0b1001110`) is `0` (`78 & 32 = 0`), the exact carry decomposition $\mathrm{upper} + 32 = (\mathrm{upper} \oplus 32) + 2(\mathrm{upper} \mathbin{\&} 32)$ has vanishing carry, forcing integer subtraction and bitwise XOR to coincide: `ord('n') - ord('N') = ord('n') ^ ord('N') = 32` (`0x20`).
  - **Selective-Null Matrix ($C \cdot E = 0$)**: In `empty_source_not_zero` ($|K|=5$), the coarse boolean admissibility gate (Observation 1) merges all three negative or inadmissible states ($|H_{\mathrm{False}}| = 3$, $|H_{\mathrm{True}}| = 2$, $U = 2$ or $1$); adjoining Observation 2 resolves all 5 states into singletons ($|H(\Omega)| = 1, U = 0$).

### Scientific Natures, Case Considerations & Common `LingCode` (`n / N`)

- **Uppercase Scientific & Structural Nature**: Avogadro constant $N_A$, upright newton $\mathrm{N}$, amount-of-substance dimension $\mathrm{N}$, total sample count $N$, and Boolean negation modulator `'N'` (`0x4E`).
- **Lowercase Scientific & Local Nature**: Integer/quantum index $n$, refractive index $n$, molar amount $n$, number density $n = N/V$, and code blocklength $n = 2^r - 1$.
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](../07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: `'N' ^ '1' = 0x7F`; in Boolean word algebra, inserting `'N'` (`AND->NAND`, `OR->NOR`, `XOR->XNOR`) shifts ASCII fold by `0x4E` and truth table by `1111` (`TRUE`), while `LingCode` separates annihilated exclusion (`P_X R P_X`) from complementary-block exclusion (`E_X R E_X`).
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 02 · Logic & Composition](00_LOGIC_AND_COMPOSITION_ATLAS.md)**; equation scene(s): `interaction_constitution:empty_source_not_zero` ([Field 02 · Logic & Composition](00_LOGIC_AND_COMPOSITION_ATLAS.md)).

## 4. Ambiguity Resolution, Boundary Cases & Scope Limits

- **Distinguishability Partition (`interaction_constitution:empty_source_not_zero`, $|K| = 5$)**: Evaluating Observation 1 at anchor `('real-square', -1)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 3 - 1 = 2$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 2$ states ($M(x) = 4$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = 1$ across $[-1, 1]$):

$$U(x; a) + E(x; a) = 2 + 2 = 4 = M(x), \qquad \frac{2}{4} + \frac{2}{4} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype III (`U_min > 0, |H(Omega)| = 1`) — Uniform Positive-Alias Fiber Bundle (No Singular Rank Seam)**: At anchor `('real-square', -1)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 2, 0, 2)` (summing to `|K| = 5`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor). Boolean solvability (`True` vs `False`) pools inhabited `x^2 = 0` with `x^2 = 1` (`U = 1`) and pools empty `()`, `undefined`, and `outside-domain` (`U = 2`), which Observation 2 separates into 5 distinct typed outcomes (`|H(Omega)| = 1`). Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `10` marginal output combinations, only `5` occur on valid states, leaving **`|N(R)| = 5` impossible joint pairs** (for instance `(False, ('solutions', (0,))), (False, ('solutions', (-1, 1)))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:empty_source_not_zero` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 5$ inadmissible `(Obs 1, Obs 2)` pairs (`10 - 5 = 5`). Minimal cross-boundary interaction requires `2` bit(s) from Observation 2 ($\lceil \log_2(3) \rceil = 2$ across $U \in [1, 2]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:empty_source_not_zero` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:empty_source_not_zero`, Observation 1 fiber size reaches `|H(p)| <= 3` (with `U(x; a) = 2` here and `U <= 2` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:empty_source_not_zero`).
- **Additional Domain Note**: Case-scope guard for `LAT-N` (`'n'` vs. `'N'`): case-insensitive folding merges upper-level operator or matrix symbols (`'N'`) with lower-level scalar parameters (`'n'`), so `'n'` and `'N'` remain distinct tokens unless explicitly quotiented on `interaction_constitution:empty_source_not_zero`.
- **Verified Equation Domains**:
  - **`interaction_constitution:empty_source_not_zero`** (`|K| = 5`, distinct outputs `|I(p)| x |I(f)| = 2 x 5 = 10`, `|A(R)| = 5` attained pairs, impossible joint pairs `|N(R)| = 5`): `|H(p)| in [2, 3]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [1, 2]`, `M(x) in [4, 4]`, `D in [-1, 1]`. Anchor `('real-square', -1)` -> Obs 1 = `False`, Obs 2 = `('solutions', ())` (`|H(p)| = 3`, `E = 2`, `|H(Omega)| = 1`, `U = 2`, `M(x) = 4`, `D = 1`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`LAT-N`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 2` excluded (distinct from 7-bit complement `0x7F ^ 0x6E = 0x11` = `0x11 (DC1)`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 2` unresolved (`U in [1, 2]`, `U + E = 4 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 5$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 5 \hookrightarrow K'$; 12-bit vector `0x159` (`32/4096` closures, key `A0_SINGLETON_JOINT`, `A3_INTERIOR_SLOT`, `A6_HAS_FORBIDDEN_JOINT_PAIRS`, `A8_OBS2_DETERMINES_OBS1`; attribute `A1_PRINTABLE_MIRROR` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 5. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 02 · Logic & Composition](00_LOGIC_AND_COMPOSITION_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`GR-nu`](../03_ARITHMETIC/GR_13_NU_DOSSIER.md) ($\nu/\mathrm{N}$, frequency, $p$-adic valuation $\nu_p$ & histogram count $\nu$)
- **Companion Operations**: Logical Complement ([`!`](../../OPERATORS/OP_09_BANG_NOT_COMPLEMENT_DOSSIER.md)), Joint Exclusion, Non-Co-Occurrence, Norm, Unattained Output Set ([Operator Symbology Atlas](../../OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))
- **Primary Integer & Combinatorial Invariants**: Total histogram weight $N = \sum \nu$, non-divisor complement $n - d(n)$, fixed-point-free derangements $!n$
- **Complementary & Kernel Invariants**: Positive divisor count $d(n)$, full binary hypercube cardinality $2^n$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('real-square', -1)` in `interaction_constitution:empty_source_not_zero` ($|K| = 5$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 3$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:empty_source_not_zero`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`LAT-N`)**: What observable $O(\text{role}; x)$ and variation law does `LAT-N` evaluate on `interaction_constitution:empty_source_not_zero`, and how does its 7-bit mirror `0x7F ^ 0x6E` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 3 - 1 = 2$ and $E(x; a) = |K| - |H(p)| = 5 - 3 = 2$, with $2 + 2 = 4 = M(x)$ (`2/4 + 2/4 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 10$ marginal grid combinations, $|A(R)| = 5$ occur, leaving **$|N(R)| = 5$** impossible joint output pairs.
- **Answer 3**: `LAT-N` evaluates `O(N; kind, x) = (admissible_bool, exact_fiber_or_domain_tag)` with variation law `Separates ('solutions', ()), ('undefined', 'nonzero-domain'), ('outside-domain', 'positive-real'), and ('solutions', (0,))`. Its 7-bit ASCII mirror is `0x7F ^ 0x6E = 0x11` (`17` = `0x11 (DC1)`, `110 + 17 = 127`, bit weight `5 + 2 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 2`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [LAT-B (b/B)](LAT_B_DOSSIER.md) · **[Field 02 · Logic & Composition](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [GR-03 (γ/Γ)](GR_03_GAMMA_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
