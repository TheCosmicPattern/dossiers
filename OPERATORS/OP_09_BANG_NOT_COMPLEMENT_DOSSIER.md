# `OP-BANG` (`!` ($K \setminus H$, `!=`, $n!$, $!n$)) — Carrier-Relative Complement, Inequality, Factorial & Derangement Subfactorial

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Operators & Punctuation](README.md)** · ← [OP-08 %](OP_08_PERCENT_MOD_RESIDUE_DOSSIER.md) \| [OP-10 ?](OP_10_QUESTION_INTERROGATIVE_PROBE_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`OP-BANG`)**: `'!'` (`33`) complements `'^'` (`94`) via `0x7F`: rather than an unanchored global boolean toggle, `!` computes declared carrier complement `!H(x; J) = K \ H(x; J)`, separated from unresolved aliases (`U`), impossible joint pairs (`|N(R)|`), missing records, omitted quotient blocks, jointly excluded states, out-of-domain values, and scope-extension limits (`empty_source_not_zero`).
- **7-Bit Complement & Parity Geometry**: `0x21` ('!') $\oplus \mathtt{0x7F} = \mathtt{0x5E}$ ('^'; `33 + 94 = 127`, bit-weights `2 + 5 = 7`) — distinct from carrier exclusion ($E = 2$).
- **Concrete Picture (`OP-BANG` on `empty source not zero`)**: Negation `!` depends on its declared universe `K`: flipping a 7-bit register (`0x7F ^ c`) stays inside `128` codes, whereas excluding non-matching states `K \ H` in `empty_source_not_zero` separates admissible `0` from empty and undefined inputs.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Logic · Arithmetic · Description) |
|---|---|---|
| **`OP-BANG`** | Negates isolated predicates without declaring ambient carrier `K`, merging empty, undefined, and excluded states into `False`; collapses empty solution sets `()`, undefined inputs, and numeric `0` into a single untyped `False` or null state. | Evaluates negation strictly relative to a declared carrier `K \ H(x; J)`, preventing conflation of missing records with proved falsity in closed- vs. open-world queries. |

- **Minimal Executable Witness (`interaction_constitution:empty_source_not_zero`, $|K| = 5$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `('real-square', -1)` retains $|H(p)| = 3$ compatible candidates (`1` reference state + **$U = 2$ unresolved aliases**) and leaves **$E = 2$ excluded states** ($U + E = 2 + 2 = 4 = M(x)$), with **$|N(R)| = 5$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 2$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "OP-BANG"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('real-square', -1)` | `False` | `('solutions', ())` | **Reference State** ($x \in H(\Omega; x)$) |
| `('reciprocal', 0)` | `False` | `('undefined', 'nonzero-domain')` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('real-square', 0)` | `True` | `('solutions', (0,))` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`OP-BANG`) |
|---|---|
| **Identifier & Notation** | `OP-BANG` (`!` ($K \setminus H$, `!=`, $n!$, $!n$)) — **Carrier-Relative Complement, Inequality, Factorial & Derangement Subfactorial** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x21` (`33`, `0b0100001`, 4-bit codeword `1001`) $\leftrightarrow$ `0x5E` (`94` = `'^'`; `33 + 94 = 127`, bit weight `2 + 5 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:empty_source_not_zero` ($\lvert K \rvert = 5$, $\lvert H(p) \rvert \in [2, 3]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('real-square', -1)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(kind, x) in empty_source_not_zero (\|K\| = 5) & carrier complement K \ H(x; J)` \| **Evaluation**: `O(BANG; H, K) = K \ H (declared-domain complement, distinct from 0x7F ^ c and empty ())` \| **Difference**: `'!' (0x21) ^ '^' (0x5E) == 0x7F; separates boolean False, empty fiber (), undefined, and numeric 0` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Domain-relative excluded set $K \setminus H(x; J) = \{y \in K : q(J; y) \ne q(J; x)\}$, of size $E(x; J) = \lvert K\rvert - \lvert H(x; J)\rvert$. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Double-complement involution on a fixed carrier $K$: $K \setminus (K \setminus H(x; J)) = H(x; J)$ (involutive **only** while the ambient domain $K$ stays fixed). |
| **Kernel Residual ($\ker(q; s)$)** | The unresolved alias excess $U(x; J) = \lvert H(x; J)\rvert - \lvert H(\Omega; x)\rvert = M(x) - E(x; J)$, together with the strict four-way separation of excluded states, unresolved aliases, valid numeric zero, and empty/out-of-domain fibers in `empty_source_not_zero`. |
| **Annihilator ($C \cdot E = 0$) & Closure** | The coarse inequality check $q_!(y; x) = [q_a(y) \ne q_a(x)]$ merges all mutually distinct excluded elements $y, y' \in K \setminus H(x; a)$ into a single `False` bucket until complementary details are retained. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=2$, excluded $E=2$, $U+E=4$, forbidden joint pairs $\lvert N(R) \rvert = 5$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Subfactorial derangements $!n = n!\sum_{k=0}^n (-1)^k/k!$ (zero fixed points), factorials $n!$, and non-divisor count $n - \tau(n)$ \| **Complementary**: Rencontres numbers $\binom{n}{k}!(n-k)$ (permutations with $k$ fixed points, summing to $n!$) and binary subset count $2^n$ \| `python3 methodologies/implicative_math_engine.py --lookup "OP-BANG"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `!` (`U+0021` = 33 = `0x21`, 7-bit `0b0100001`, `[7,4,3]` codeword `0x61`, syndrome `7`, leader `0x40`, 7-bit complement `0x7F ^ 0x21 = 0x5E` = `'^'`)

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

`!` defines operational discrimination by specifying exactly which states in a declared domain $K$ an observation rules out:
1. **Normalized Exclusion Fraction**: At state $x \in K$, the discriminating power of observation family $J$ comes from the states it excludes, $E(x; J) = |K \setminus H(x; J)|$, normalized by the domain's maximum resolving span $M(x) = |K| - |H(\Omega; x)|$ (`E(x; J) / M(x)`).
2. **Separating Distinct Failure & Zero Modes**: In `empty_source_not_zero` and `holonomy_not_emission`, four distinct phenomena are kept strictly separate:
   - **Excluded states**: $y \in K \setminus H(x; J)$ with count $E(x; J)$;
   - **Unresolved aliases**: $y \in H(x; J) \setminus H(\Omega; x)$ agreeing on Observation 1 yet separated by Observation 2, with count $U(x; J) = M(x) - E(x; J)$;
   - **Balanced zero**: valid numeric zero `(0)` or vanishing loop integral $\oint E \cdot dl = 0$ with non-zero interior flux $E \times B \ne 0$;
   - **Empty / out-of-domain fiber**: empty real solution set `()`, undefined `1/0`, or forgotten kernel residual $x - s(q(x))$.
3. **Combinatorial Derangements ($n!$ and $!n$)**: Out of $n!$ permutations, forbidding every fixed point $\sigma(i) = i$ isolates the subfactorial derangements $!n = n! \sum_{k=0}^n (-1)^k / k!$, yielding $n! = \sum_{k=0}^n \binom{n}{k} !(n-k)$.

### Co-Present Coordinates Across the Shared Scene

Because $E(x; J) = |K \setminus H(x; J)|$ and $U(x; J) = |H(x; J) \setminus H(\Omega; x)|$ satisfy $U(x; J) + E(x; J) = M(x)$, every additional state excluded by adjoining a new observation ($\Delta E > 0$) produces an equal and opposite reduction in alias ambiguity ($\Delta U = -\Delta E$).

### Involutions, Complements & Annihilators

ASCII `!` (`0x21` = `33` = `0b0100001`) and ASCII `^` (`0x5E` = `94` = `0b1011110`) satisfy **`'!' ^ '^' == 0x7F` (`33 + 94 = 127`)**. On every finite domain $K$, the indicator of compatible states $\mathbf{1}_{H(x; a)}$ and the indicator of excluded states $\mathbf{1}_{K \setminus H(x; a)}$ are exact bitwise complements: $\mathbf{1}_{H(x; a)}(y) \oplus \mathbf{1}_{K \setminus H(x; a)}(y) = 1$, with signed balance $D = |H(x; a)| - |K \setminus H(x; a)| = 2|H(x; a)| - |K|$.

## 4. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:empty_source_not_zero`, $|K| = 5$)**: Evaluating Observation 1 at anchor `('real-square', -1)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 3 - 1 = 2$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 2$ states ($M(x) = 4$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = 1$ across $[-1, 1]$):

$$U(x; a) + E(x; a) = 2 + 2 = 4 = M(x), \qquad \frac{2}{4} + \frac{2}{4} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype III (`U_min > 0, |H(Omega)| = 1`) — Uniform Positive-Alias Fiber Bundle (No Singular Rank Seam)**: At anchor `('real-square', -1)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 2, 0, 2)` (summing to `|K| = 5`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor). Boolean solvability (`True` vs `False`) pools inhabited `x^2 = 0` with `x^2 = 1` (`U = 1`) and pools empty `()`, `undefined`, and `outside-domain` (`U = 2`), which Observation 2 separates into 5 distinct typed outcomes (`|H(Omega)| = 1`). Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `10` marginal output combinations, only `5` occur on valid states, leaving **`|N(R)| = 5` impossible joint pairs** (for instance `(False, ('solutions', (0,))), (False, ('solutions', (-1, 1)))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:empty_source_not_zero` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 5$ inadmissible `(Obs 1, Obs 2)` pairs (`10 - 5 = 5`). Minimal cross-boundary interaction requires `2` bit(s) from Observation 2 ($\lceil \log_2(3) \rceil = 2$ across $U \in [1, 2]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:empty_source_not_zero` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:empty_source_not_zero`, Observation 1 fiber size reaches `|H(p)| <= 3` (with `U(x; a) = 2` here and `U <= 2` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:empty_source_not_zero`).
- **Verified Equation Domains**:
  - **`interaction_constitution:empty_source_not_zero`** (`|K| = 5`, attained output pairs `|A(R)| = 5`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 2 x 5 = 10`, **impossible joint pairs `|N(R)| = 5`**): `|H(p)| in [2, 3]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [1, 2]`, span `M in [4, 4]`, contrast `D in [-1, 1]`. Anchor `('real-square', -1)` -> `Obs 1 = False`, `Obs 2 = ('solutions', ())` (`|H(p)|=3`, `E=2`, `|H(Omega)|=1`, `U=2`, `M=4`, `D=1`).
  - **`interaction_constitution:holonomy_not_emission`** (`|K| = 4`, attained output pairs `|A(R)| = 4`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 1 x 4 = 4`, **impossible joint pairs `|N(R)| = 0`**): `|H(p)| in [4, 4]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [3, 3]`, span `M in [3, 3]`, contrast `D in [4, 4]`. Anchor `('constant-field', (1, 0), (0, 0), ((2, 0), (-1, 1), (-1, -1)))` -> `Obs 1 = (0, 0)`, `Obs 2 = (0, 1/2)` (`|H(p)|=4`, `E=0`, `|H(Omega)|=1`, `U=3`, `M=3`, `D=4`).
  - **`magnetic:sensor_law_not_storage_law`** (`|K| = 20`, attained output pairs `|A(R)| = 18`, `unique_occurrence_by_state = False`, marginal grid `|U(R)| = 9 x 10 = 90`, **impossible joint pairs `|N(R)| = 72`**): `|H(p)| in [2, 4]`, `|H(f)| in [2, 2]`, `|H(Omega)| in [1, 2]`, aliases `U in [1, 2]`, span `M in [18, 19]`, contrast `D in [-16, -12]`. Anchor `('sensor', 0, 1, 0)` -> `Obs 1 = 0`, `Obs 2 = 0` (`|H(p)|=4`, `E=16`, `|H(Omega)|=2`, `U=2`, `M=18`, `D=-12`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`OP-BANG`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 2` excluded (distinct from 7-bit complement `0x7F ^ 0x21 = 0x5E` = `'^'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 2` unresolved (`U in [1, 2]`, `U + E = 4 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 5$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 5 \hookrightarrow K'$; 12-bit vector `0x55B` (`128/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A3_INTERIOR_SLOT`, `A6_HAS_FORBIDDEN_JOINT_PAIRS`, `A8_OBS2_DETERMINES_OBS1`, `A10_MULTI_SCENE_ROLE`; attribute `A2_EVEN_PARITY_INDEX` is `0` here and `1` at [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](../CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md)) |

## 5. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md`](00_OPERATOR_SYMBOLOGY_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: logical complement, inequality (`!=`), joint exclusion, set complement, and binomial/factorial
- **Typed Greek Operations**: `sigma` (`(2^w - 1) ^ x`), `Eta_unit` (`(~x + 1) mod 2^w`), `chi` (signed contrast $D = |H| - |K \setminus H|$)
- **Latin & Companion Roles**: [`LAT-N`](../FIELDS/02_LOGIC_AND_COMPOSITION/LAT_N_DOSSIER.md) (logical complement & null-domain separation), [`LAT-E`](../FIELDS/08_PHYSICS/LAT_E_DOSSIER.md) ($e^{-1} = \lim !n / n!$), [`LAT-Z`](../FIELDS/08_PHYSICS/LAT_Z_DOSSIER.md) (`holonomy_not_emission`)
- **Verified Equation Domains**: `interaction_constitution:empty_source_not_zero`, `interaction_constitution:holonomy_not_emission`, `magnetic:sensor_law_not_storage_law`
- **Primary Integer & Combinatorial Invariants**: Subfactorial derangements $!n = n!\sum_{k=0}^n (-1)^k/k!$ (zero fixed points), factorials $n!$, and non-divisor count $n - \tau(n)$
- **Complementary & Kernel Invariants**: Rencontres numbers $\binom{n}{k}!(n-k)$ (permutations with $k$ fixed points, summing to $n!$) and binary subset count $2^n$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('real-square', -1)` in `interaction_constitution:empty_source_not_zero` ($|K| = 5$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 3$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:empty_source_not_zero`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`OP-BANG`)**: What observable $O(\text{role}; x)$ and variation law does `OP-BANG` evaluate on `interaction_constitution:empty_source_not_zero`, and how does its 7-bit mirror `0x7F ^ 0x21` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 3 - 1 = 2$ and $E(x; a) = |K| - |H(p)| = 5 - 3 = 2$, with $2 + 2 = 4 = M(x)$ (`2/4 + 2/4 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 10$ marginal grid combinations, $|A(R)| = 5$ occur, leaving **$|N(R)| = 5$** impossible joint output pairs.
- **Answer 3**: `OP-BANG` evaluates `O(BANG; H, K) = K \ H (declared-domain complement, distinct from 0x7F ^ c and empty ())` with variation law `'!' (0x21) ^ '^' (0x5E) == 0x7F; separates boolean False, empty fiber (), undefined, and numeric 0`. Its 7-bit ASCII mirror is `0x7F ^ 0x21 = 0x5E` (`94` = `'^'`, `33 + 94 = 127`, bit weight `2 + 5 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 2`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [OP-08 %](OP_08_PERCENT_MOD_RESIDUE_DOSSIER.md) · **[Operators & Punctuation](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [OP-10 ?](OP_10_QUESTION_INTERROGATIVE_PROBE_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
