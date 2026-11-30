# `OP-COMMA` (`,`) — Tuple Join, Joint Observation Pairing & {3, 6, 9} Layer-Break Separators

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Operators & Punctuation](README.md)** · ← [OP-10 ?](OP_10_QUESTION_INTERROGATIVE_PROBE_DOSSIER.md) \| [OP-12 :](OP_12_COLON_SCENE_TYPE_RATIO_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`OP-COMMA`)**: `','` (`44`) complements `'S'` (`83`) via `0x7F`: joining `(Observation 1, Observation 2)` on shared occurrences intersects `H_0 cap H_1` (`U -> 0`), `{3,6,9}` punctuate decimal layer breaks, and ordered binary pairs `(u, v)` require only `wt(u ^ v)` orientation bits `s = u & (u ^ v)` beyond `(u & v, u ^ v)` (`admission_joint_parameters`).
- **7-Bit Complement & Parity Geometry**: `0x2C` (',') $\oplus \mathtt{0x7F} = \mathtt{0x53}$ ('S'; `44 + 83 = 127`, bit-weights `3 + 4 = 7`) — distinct from carrier exclusion ($E = 2$).
- **Concrete Picture (`OP-COMMA` on `admission joint parameters`)**: Writing `(a, b)` with `,` keeps slots ordered (`(0, 1) != (1, 0)`) and intersects `H_a intersect H_b` on shared occurrences first; for binary pairs `(u, v)`, symmetric invariants `(h, k) = (u & v, u ^ v)` require only `wt(k)` bits `s = u & k` to orient `(u, v)`.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`OP-COMMA`** | Re-pairs marginal projections `(q_a(x), q_b(y))` across separate occurrences without checking shared-source compatibility; evaluates a single channel in isolation without tracking companion-channel constraints on joint outcomes. | Eliminates single-column projection collisions via shared-source tuple intersection `H_0 cap H_1` and codes ordered pair orientation in `wt(u ^ v)` bits. |

- **Minimal Executable Witness (`interaction_constitution:admission_joint_parameters`, $|K| = 4$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `(0, 0, 0)` retains $|H(p)| = 2$ compatible candidates (`1` reference state + **$U = 1$ unresolved aliases**) and leaves **$E = 2$ excluded states** ($U + E = 1 + 2 = 3 = M(x)$), with **$|N(R)| = 0$** forbidden joint pairs (free Cartesian product $A(R) = I_1 \times I_2$); adjoining Observation 2 drops unresolved aliases from $U = 1$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "OP-COMMA"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `(0, 0, 0)` | `0` | `0` | **Reference State** ($x \in H(\Omega; x)$) |
| `(1, 0, 1)` | `0` | `1` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `(2, 1, 1)` | `1` | `1` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`OP-COMMA`) |
|---|---|
| **Identifier & Notation** | `OP-COMMA` (`,`) — **Tuple Join, Joint Observation Pairing & {3, 6, 9} Layer-Break Separators** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x2C` (`44`, `0b0101100`, 4-bit codeword `1010`) $\leftrightarrow$ `0x53` (`83` = `'S'`; `44 + 83 = 127`, bit weight `3 + 4 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:admission_joint_parameters` ($\lvert K \rvert = 4$, $\lvert H(p) \rvert \in [2, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `(0, 0, 0)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(k, a, b) in admission_joint_parameters (\|K\| = 4, \|N(R)\| = 0) & pair orientation s = u & (u ^ v)` \| **Evaluation**: `O(COMMA; a, b) = (a, b) (shared-source tuple pairing H_a intersect H_b & wt(u ^ v)-bit slot orientation)` \| **Difference**: `',' (0x2C) ^ 'S' (0x53) == 0x7F; (0, 1) != (1, 0); u = h ^ s, v = h ^ (k ^ s) on h = u & v, k = u ^ v` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Joint product observation $q_{(a, b)}(x) = (q_a(x), q_b(x))$, whose fiber is the exact intersection $H(x; (a, b)) = H(x; (a)) \cap H(x; (b))$. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Diagonal embedding $s(v) = (v, v)$ or projection recovery from `(Obs 1, Obs 2)`. |
| **Kernel Residual ($\ker(q; s)$)** | The cross-term compatibility constraint $\mathcal{R} \subsetneq A \times B$: separate marginal attainability of `a` and `b` does **not** imply the joint tuple `(a, b)` is attained ($\lvert N(R)\rvert = \lvert (I_1 \times I_2) \setminus A(R)\rvert$ impossible joint pairs), together with the three omitted gap slots $C = \{3, 6, 9\}$ separating the 7 attained slots $V = \{0, 1, 2, 4, 5, 7, 8\}$. |
| **Annihilator ($C \cdot E = 0$) & Closure** | Projecting a comma-joined pair `(a, b)` onto its first slot `a` applies $C_0 = \begin{pmatrix} I & 0 \end{pmatrix}$ (annihilating `b`), while projecting onto `b` applies $C_1 = \begin{pmatrix} 0 & I \end{pmatrix}$ (annihilating `a`). \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (adjoin Obs 2 to set $U = 0$; aliases $U=1$, excluded $E=2$, $U+E=3$, forbidden joint pairs $\lvert N(R) \rvert = 0$ (free direct product)) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Comma-separated alternating signed integers $0, 1, -1, 2, -2, \dots$ and tetrahedral combinadic coordinates $(s, k, h)$ (`s = N + m - 1, k = m - 1, 1 <= h <= m`) \| **Complementary**: Weak-composition divider-bar counts $\binom{N+m-1}{m-1}$ across $(m-1)$ comma-separated bar slots \| `python3 methodologies/implicative_math_engine.py --lookup "OP-COMMA"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `,` (`U+002C` = 44 = `0x2C`, 7-bit `0b0101100`, `[7,4,3]` codeword `0x2D`, syndrome `1`, leader `0x01`, 7-bit complement `0x7F ^ 0x2C = 0x53` = `'S'`)

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

Comma juxtaposition `,` acts as the structural glue across both joint observations and segmented code towers:
1. **Joint Observation Intersection**: Because a single scalar projection $q_a$ routinely leaves unresolved aliases ($U(x; a) > 0$), pairing two incomplete observations into an ordered tuple `(q_0(x), q_1(x))` intersects their equivalence fibers ($\mathrm{Eq}(q_0, q_1) = \mathrm{Eq}(q_0) \cap \mathrm{Eq}(q_1)$), collapsing $U$ to zero without introducing new arithmetic.
2. **Three `{3, 6, 9}` Layer-Break Separators**: On the 10-slot `[10,6,4]` carrier `0..9`, the 7 attained `[7,4,3]` positions $V = \{0, 1, 2, 4, 5, 7, 8\}$ are separated by the three omitted positions `3, 6, 9` at normalized wall cuts `1/3, 2/3, 1`, paired with the 6-digit period-6 cyclic orbit `142857`.
3. **Minimal Ordered-Pair Interface (evaluation-order and minimal-interface)**: Intersect observations on shared source occurrences **first** before forming Cartesian pairs `(a, b)` (projecting separately first fabricates `|N(R)|` phantom tuples); for binary word pairs $(u, v)$, given symmetric invariants $(h, k) = (u \mathbin{\&} v,\, u \oplus v)$, comma-ordered slot orientation requires **only** $\mathrm{wt}(k)$ bits $s = u \mathbin{\&} k$ (`u = h ^ s`, `v = h ^ (k ^ s)`).

### Co-Present Coordinates Across the Shared Scene

Across the verification domains, `,` separates consecutive terms of the signed cut-balance sequence `0, 1, 0, 0, 2, 1, 1, -1, ...`, joins `(nu, h) = decode(j)`, carries signed character pairs `(left_sign, right_sign)`, and pairs with bracket delimiters ([`OP-PAREN`](OP_01_PAREN_ENCLOSURE_DOSSIER.md)) to mark the `{3, 6, 9}` transitions between structural strata.

### Involutions, Complements & Annihilators

ASCII `,` (`0x2C` = `44` = `0b0101100`, an even-weight word one bit-flip from codeword `45`) has 7-bit bitwise complement `0x7F ^ 0x2C = 0x53` (`83` = `'S'`, canonical section & slice carrier [`LAT-S`](../FIELDS/08_PHYSICS/LAT_S_DOSSIER.md)). Thus `,` (`44`, tuple join within a domain) and `'S'` (`83`, the domain/slice carrier itself) sum to `44 + 83 = 127` (`0x7F`) with bit weight `3 + 4 = 7`.

## 4. Free Cartesian Pairing (|N(R)| = 0) vs. Constrained Relational Tuple Join

Writing an ordered pair `(a, b)` with `,` has two sharply distinct behaviors depending on whether $N(R) = (I_1 \times I_2) \setminus A(R)$ is empty. On `admission_joint_parameters` ($\lvert K\rvert = 4$), `(a, b)` spans the full $2 \times 2 = 4$ Cartesian grid ($\lvert N(R)\rvert = 0$); on coupled domains, `(q_1(x), q_2(x))` is restricted to the shared-occurrence graph $A(R) \subsetneq I_1 \times I_2$:

| Carrier / Operation | $\lvert K\rvert$ | Marginal Grid $\lvert U(R)\rvert$ | Attained $\lvert A(R)\rvert$ | Forbidden $\lvert N(R)\rvert$ | Null-Place vs. Coupled Behavior |
|---|---:|---|---:|---:|---|
| `admission_joint_parameters` | `4` | `2x2=4` | `4` | **`0`** | Free product $A(R) = I_1 \times I_2$: ordered slots `(0,1) != (1,0)` vary independently without coupling |
| `join_projection_order` | `5` | `3x3=9` | `5` | `4` | Projecting channels separately then pairing fabricates 4 phantom tuples absent from the 5-row table |
| `section_independent_calibration` | `32` | `16x32=512` | `32` | `480` | Telescoping law $(s_2 - s_1) + (s_1 - s_0) = s_2 - s_0$ rules out inconsistent leg-sum combinations |

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:admission_joint_parameters`, $|K| = 4$)**: Evaluating Observation 1 at anchor `(0, 0, 0)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 2$ states ($M(x) = 3$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = 0$ across $[0, 0]$):

$$U(x; a) + E(x; a) = 1 + 2 = 3 = M(x), \qquad \frac{1}{3} + \frac{2}{3} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype II (`|N(R)| = 0, |H(Omega)| = 1`) — Null Forbidden Joint Pairs (Free Cartesian Product)**: At anchor `(0, 0, 0)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 1, 1, 1)` (summing to `|K| = 4`) exhibits `|N(R)| = 0` (null forbidden joint pairs — free direct-product independence `A(R) = I_1 x I_2`). Zero joint output pairs are forbidden (`|N(R)| = 0`, `A(R) = I_1 x I_2 = 2 x 2 = 4`), so all four contingency cells carry unit weight `(1, 1, 1, 1)` and independent marginal channels `(a, b)` intersect uniquely without cross-channel coupling defects. Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`).
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: Neither observation alone determines the other; only their joint intersection $H(x; \{0\}) \cap H(x; \{1\})$ closes ambiguity. All `4` marginal combinations occur (`|N(R)| = 0` — independent Cartesian product on `interaction_constitution:admission_joint_parameters`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 on `interaction_constitution:admission_joint_parameters` **first** to partition the carrier into fibers of size $\lvert H(p)\rvert \in [2, 2]$, **next** intersect with Observation 2 across the free product $\lvert N(R)\rvert = 0$ (`4` joint pairs, `0` cross-channel coupling overhead). Minimal cross-boundary interaction requires `1` bit(s) from Observation 2 ($\lceil \log_2(2) \rceil = 1$ across $U \in [1, 1]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:admission_joint_parameters` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:admission_joint_parameters`, Observation 1 fiber size reaches `|H(p)| <= 2` (with `U(x; a) = 1` here and `U <= 1` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:admission_joint_parameters`).
- **Additional Domain Note**: Ordered tuple pairing `(a, b)` via `,` spans the full Cartesian square $I_1 \times I_2 = 2 \times 2 = 4$ (`|N(R)| = 0`) on `admission_joint_parameters`, yet on coupled domains (`join_projection_order` `|N(R)| = 4`, `section_independent_calibration` `|N(R)| = 480`) separate marginal projections cannot be re-paired freely without creating phantom tuples.
- **Verified Equation Domains**:
  - **`interaction_constitution:admission_joint_parameters`** (`|K| = 4`, attained output pairs `|A(R)| = 4`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 2 x 2 = 4`, **impossible joint pairs `|N(R)| = 0`**): `|H(p)| in [2, 2]`, `|H(f)| in [2, 2]`, `|H(Omega)| in [1, 1]`, aliases `U in [1, 1]`, span `M in [3, 3]`, contrast `D in [0, 0]`. Anchor `(0, 0, 0)` -> `Obs 1 = 0`, `Obs 2 = 0` (`|H(p)|=2`, `E=2`, `|H(Omega)|=1`, `U=1`, `M=3`, `D=0`).
  - **`interaction_constitution:join_projection_order`** (`|K| = 5`, attained output pairs `|A(R)| = 5`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 3 x 3 = 9`, **impossible joint pairs `|N(R)| = 4`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 2]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [4, 4]`, contrast `D in [-3, -1]`. Anchor `(0, 0, 0)` -> `Obs 1 = 0`, `Obs 2 = 0` (`|H(p)|=2`, `E=3`, `|H(Omega)|=1`, `U=1`, `M=4`, `D=-1`).
  - **`magnetic:section_independent_calibration`** (`|K| = 32`, attained output pairs `|A(R)| = 32`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 16 x 32 = 512`, **impossible joint pairs `|N(R)| = 480`**): `|H(p)| in [2, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [1, 1]`, span `M in [31, 31]`, contrast `D in [-28, -28]`. Anchor `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` -> `Obs 1 = (2, -10/3, -4/3, -2, -4, 0, 21)`, `Obs 2 = ((1, -5/2, -1, -1, -2, 0, 21/2), (1, -5/6, -1/3, -1, -2, 0, 21/2))` (`|H(p)|=2`, `E=30`, `|H(Omega)|=1`, `U=1`, `M=31`, `D=-28`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`OP-COMMA`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 2` excluded (distinct from 7-bit complement `0x7F ^ 0x2C = 0x53` = `'S'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 1` unresolved (`U in [1, 1]`, `U + E = 3 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 0$ (**Active Null Forbidden Set**: free Cartesian product $A(R) = I_1 \times I_2$) |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 4 \hookrightarrow K'$; 12-bit vector `0x41F` (`64/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A2_EVEN_PARITY_INDEX`, `A3_INTERIOR_SLOT`, `A10_MULTI_SCENE_ROLE`; attribute `A5_MAJORITY_EXCLUDED` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 6. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md`](00_OPERATOR_SYMBOLOGY_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: direct sum / product tuple, set intersection of observations, `divmod` pair `(q, r)`, and `{3, 6, 9}` comma separators
- **Typed Greek Operations**: All 21 typed Greek operations (each row joins `(source, Obs 1, Obs 2)` with `,`), `Delta` (`(b-a, c-b, a-c)`), `psi` (`divmod(2x+b, 2) = (x, b)`)
- **Latin & Companion Roles**: [`LAT-I`](../FIELDS/01_RELATIONS/LAT_I_DOSSIER.md) & [`LAT-J`](../FIELDS/01_RELATIONS/LAT_J_DOSSIER.md) (Joint admission and join-projection order), [`LAT-A`](../FIELDS/07_LINGCODE/LAT_A_DOSSIER.md) & [`LAT-B`](../FIELDS/02_LOGIC_AND_COMPOSITION/LAT_B_DOSSIER.md) (Paired channels `(a, b)`), [`CONCEPT-EQUIPOISE`](../CONCEPTS/EQUIPOISE_DOSSIER.md) (`{3, 6, 9}` layer cuts)
- **Verified Equation Domains**: `interaction_constitution:admission_joint_parameters`, `interaction_constitution:join_projection_order`, `magnetic:section_independent_calibration`
- **Primary Integer & Combinatorial Invariants**: Comma-separated alternating signed integers $0, 1, -1, 2, -2, \dots$ and tetrahedral combinadic coordinates $(s, k, h)$ (`s = N + m - 1, k = m - 1, 1 <= h <= m`)
- **Complementary & Kernel Invariants**: Weak-composition divider-bar counts $\binom{N+m-1}{m-1}$ across $(m-1)$ comma-separated bar slots

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `(0, 0, 0)` in `interaction_constitution:admission_joint_parameters` ($|K| = 4$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 2$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:admission_joint_parameters`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`OP-COMMA`)**: What observable $O(\text{role}; x)$ and variation law does `OP-COMMA` evaluate on `interaction_constitution:admission_joint_parameters`, and how does its 7-bit mirror `0x7F ^ 0x2C` differ from carrier exclusion?
4. **Ordered Tuple Pairing vs. Marginal Product (`|N(R)| = 0` vs. `|N(R)| > 0`)**: How does comma pairing `(a, b)` on `admission_joint_parameters` differ structurally from `(a, b)` on `join_projection_order`?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ and $E(x; a) = |K| - |H(p)| = 4 - 2 = 2$, with $1 + 2 = 3 = M(x)$ (`1/3 + 2/3 = 1`).
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 4$ marginal grid combinations, $|A(R)| = 4$ occur, leaving **$|N(R)| = 0$** (free Cartesian product — zero forbidden pairs).
- **Answer 3**: `OP-COMMA` evaluates `O(COMMA; a, b) = (a, b) (shared-source tuple pairing H_a intersect H_b & wt(u ^ v)-bit slot orientation)` with variation law `',' (0x2C) ^ 'S' (0x53) == 0x7F; (0, 1) != (1, 0); u = h ^ s, v = h ^ (k ^ s) on h = u & v, k = u ^ v`. Its 7-bit ASCII mirror is `0x7F ^ 0x2C = 0x53` (`83` = `'S'`, `44 + 83 = 127`, bit weight `3 + 4 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 2`) depends strictly on the declared domain $K$.
- **Answer 4**: On `admission_joint_parameters` ($\lvert K\rvert = 4$), all $2 \times 2 = 4$ ordered pairs `(0,0), (0,1), (1,1), (1,0)` occur (`|N(R)| = 0`). On `join_projection_order` ($\lvert K\rvert = 5$), the marginals span $3 \times 3 = 9$ pairs while only `5` occur on shared states, leaving `|N(R)| = 4` forbidden tuples.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [OP-10 ?](OP_10_QUESTION_INTERROGATIVE_PROBE_DOSSIER.md) · **[Operators & Punctuation](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [OP-12 :](OP_12_COLON_SCENE_TYPE_RATIO_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
