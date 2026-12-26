# `OP-NORM-SCENE` (`//s`) — Whole-Scene Span & Affine Contrast Bridge

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Operators & Punctuation](README.md)** · ← [OP-12 :](OP_12_COLON_SCENE_TYPE_RATIO_DOSSIER.md) \| [OP-14 <](OP_14_LT_ORDER_BRA_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Witness

- The whole observation family fixes the span $M$ at the reference. Every history outside its full fibre either still agrees on $J$ or has already separated. Thus $U+E=M$ even when all three vanish.
- **7-Bit Complement & Parity Geometry**: `0x2F` ('/') $\oplus \mathtt{0x7F} = \mathtt{0x50}$ ('P'; `47 + 80 = 127`, bit-weights `5 + 2 = 7`) — distinct from carrier exclusion ($E = 20$).
- **Concrete Picture (`OP-NORM-SCENE` on `linear elimination`)**: In `linear_elimination` (`|K| = 25, M = 24`), `z1 + z2 = -4` has `(U, E) = (0, 24)` while `z1 + z2 = 0` has `(U, E) = (4, 20)`: dividing by resolvable span `M(x) = |K| - |H(Omega; x)|` maps these two readings onto the common unit partition `U/M + E/M = 1` (`0 + 1` vs `1/6 + 5/6`).

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Arithmetic · Logic · Description) |
|---|---|---|
| **`OP-NORM-SCENE`** | Divides raw alias counts by `\|K\|` instead of `M(x) = \|K\| - \|H(Omega; x)\|`, conflating gauge symmetry with observation blur; retains only the scalar sum `z1 + z2`, omitting internal counter-balancing differences `z1 - z2`. | Couples sum `z1+z2` with antisymmetric difference `z1-z2` (`U -> 0`) and counts differences from the full fibre. |

- **Minimal Executable Witness (`interaction_constitution:linear_elimination`, $|K| = 25$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `(-2, 2)` retains $|H(p)| = 5$ compatible candidates (`1` reference state + **$U = 4$ unresolved aliases**) and leaves **$E = 20$ excluded states** ($U + E = 4 + 20 = 24 = M(x)$), with **$|N(R)| = 200$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 4$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "OP-NORM-SCENE"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `(-2, 2)` | `0` | `(-2, 2)` | **Reference State** ($x \in H(\Omega; x)$) |
| `(-1, 1)` | `0` | `(-1, 1)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `(-2, -2)` | `-4` | `(-2, -2)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `(-2, -1)` | `-3` | `(-2, -1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

### What changes when incidents share time?

Fix a reference history. Split at a time and let $s$ record the actual overlap, including any transition data needed to concatenate histories. Each history is uniquely a left and right restriction agreeing there. At each $s$ count all restrictions $T$, those agreeing with the reference on the observed coordinates $H$, and those agreeing on the full family $F$. The overlap can be hidden from the observer. Keep different paths with the same endpoint distinct.

When observations restrict to the two windows and agreement means agreement on both, the whole counts are

$$
X=\sum_s X_L(s)X_R(s)\quad(X=T,H,F),\qquad
M=T-F,\quad U=H-F,\quad E=T-H.
$$

Indeed, each summand counts a Cartesian product and different overlaps are disjoint. Thus $E=\sum_s(E_LT_R+H_LE_R)$ counts first separation exactly once. With more windows, keep both boundary indices on each interior window. Matrix multiplication counts the same histories in either bracketing. This associativity belongs to restriction and gluing. The incident operations may remain magmatic. A measurement crossing a cut must travel with enough data to evaluate it.

**Same local counts, different whole.** Write F for full agreement, U for partial agreement only and E for separation. The left has one F at a and two U at b. The right has one F at a and one U at b. Place its remaining E at a or at b. Both local summaries stay fixed. The joined counts $(F,U,E)$ change from $(1,2,1)$ to $(1,2,2)$, moving the span from three to four. The reference is the F pair at a. Erasing the overlap before joining loses exactly this distinction.

### Every incident receives its own share of the whole

For a chain of windows, let $L_i(a)$ count histories up to state $a$ at cut $i$, and $R_i(a)$ count continuations from there. For **each labelled incident** $e:a\to b$ between consecutive cuts, its whole-history multiplicity is $L_i(a)R_{i+1}(b)$. Cutting on its two sides gives a bijection with those pairs. Summing over the incidents at any one time recovers the whole count. The same calculation on the observed and full agreement families gives the two other counts, provided the interface retains every shared condition. Subtract within each incident to obtain $U_e,E_e,M_e$. Their sums recover $U,E,M$.

When $M>0$, the whole share $U/M$ is the weighted mean of $U_e/M_e$ over positive spans with weights $M_e/M$. A zero-span incident still participates in the history count. No local fraction has to be assigned to it. [For a circuit the two sides meet again](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#each-from-all), so their boundary states must travel together.

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`OP-NORM-SCENE`) |
|---|---|
| **Identifier & Notation** | `OP-NORM-SCENE` (`//s`) — **Whole-Scene Span & Affine Contrast Bridge** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x2F` (`47`, `0b0101111`, 4-bit codeword `0000`) $\leftrightarrow$ `0x50` (`80` = `'P'`; `47 + 80 = 127`, bit weight `5 + 2 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:linear_elimination` ($\lvert K \rvert = 25$, $\lvert H(p) \rvert \in [1, 5]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `(-2, 2)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(z1, z2) in {-2..2}^2 in linear_elimination (\|K\| = 25, M(x) = 24) & arbitrary scene carrier K` \| **Evaluation**: `O(NORM; x, J) = (U(x; J)/M(x), E(x; J)/M(x)) with U/M + E/M = 1 for M(x) = \|K\| - \|H(Omega; x)\| > 0` \| **Difference**: `Divides raw counts (U, E) by resolvable span M(x), mapping z1 + z2 = 0 (U=4, E=20) to (1/6, 5/6) and corners to (0, 1)` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | The pair of shares for $M>0$ $\bigl(\frac{U(x; J)}{M(x)}, \frac{E(x; J)}{M(x)}\bigr)$ where $U(x; J) = \lvert H(x; J)\rvert - \lvert H(\Omega; x)\rvert$, $E(x; J) = \lvert K\rvert - \lvert H(x; J)\rvert$, and $M(x) = \lvert K\rvert - \lvert H(\Omega; x)\rvert = U(x; J) + E(x; J)$. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Fix the finite observation family and reference at positive span. For each attained fraction choose any retained subset with that fraction. This selects a representative, leaving other compatible subsets possible. The complete family realizes $(0,1)$. At zero span the quotient is undefined. |
| **Kernel Residual ($\ker(q; s)$)** | The ambient cardinality $\lvert K\rvert$, the intrinsic symmetry multiplicity $\lvert H(\Omega; x)\rvert = \lvert K\rvert - M(x)$, and the disagreement-signature fiber partition across $J_{\text{avail}}$. |
| **Annihilator ($C \cdot E = 0$) & Closure** | The whole scene subtracts the irreducible joint horizon $\lvert H(\Omega; x)\rvert$ from both $\lvert H(x; J)\rvert$ ($U(x; J) = \lvert H(x; J)\rvert - \lvert H(\Omega; x)\rvert$) and $\lvert K\rvert$ ($M(x) = \lvert K\rvert - \lvert H(\Omega; x)\rvert$). Thus `//s` measures ambiguity **strictly relative to what the full observation set $J_{\text{avail}}$ can distinguish**, never manufacturing a false singleton when $\lvert H(\Omega; x)\rvert > 1$. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (joint agreement has $U = 0$; aliases $U=4$, excluded $E=20$, $U+E=24$, forbidden joint pairs $\lvert N(R) \rvert = 200$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Signed contrast profile $D(J; x) = 2\lvert H(x; J)\rvert - \lvert K\rvert$, slice index $s = N + m - 1$, and Euclidean floor quotient $\lfloor n/k \rfloor$ \| **Complementary**: Modular remainder $n \bmod M(x)$ and observation-subset binomial counts $\binom{\lvert J_{\text{avail}}\rvert}{k}$ \| `python3 methodologies/implicative_math_engine.py --lookup "OP-NORM-SCENE"` |

An additive quotient with a section gives [exact residual reconstruction](../RESIDUAL/RESIDUAL_DOSSIER.md); a split exact sequence additionally requires an additive section.

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `/` (`U+002F` = 47 = `0x2F`, 7-bit `0b0101111`, `[7,4,3]` codeword `0x2D`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x2F = 0x50` = `'P'`); `/` (`U+002F` = 47 = `0x2F`, 7-bit `0b0101111`, `[7,4,3]` codeword `0x2D`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x2F = 0x50` = `'P'`); `s` (`U+0073` = 115 = `0x73`, 7-bit `0b1110011`, `[7,4,3]` codeword `0x33`, syndrome `7`, leader `0x40`, 7-bit complement `0x7F ^ 0x73 = 0x0C` = `0x0C (FF)`)

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

For positive span, `//s` compares the unresolved occurrences with all occurrences distinguishable from the reference by the full observations.
1. **Separation and remaining ambiguity**: For $M(x)>0$, the excluded fraction $E(x; J) / M(x) = |K \setminus H(x; J)| / (|K| - |H(\Omega; x)|)$ records the share of distinguishable non-equivalent peers already ruled out, while the surviving compatible horizon $H(x; J) = K \setminus (K \setminus H(x; J))$ keeps all candidate alternatives still consistent with $J$.
2. **Signed contrast.** Put $D(J; x) = 2|H(x; J)| - |K|$. The count identity remains valid even at zero span.

$$(D_{\text{empty}} - D_{\text{full}})\,U(x; J) = (D(J; x) - D_{\text{full}}(x))\,M(x).$$

### Co-Present Coordinates Across the Shared Scene

At fixed positive span and known full contrast, $D-D_{\text{full}}=2U$ converts either observation into the other. At zero span the identity reduces to zero on both sides.

### Involutions, Complements & Annihilators

For every observation subset $J$ at a reference with $M(x)>0$, the shares sum to one. The count difference remains valid at zero span.

$$\frac{U(x; J)}{M(x)} + \frac{E(x; J)}{M(x)} = 1, \qquad D(J; x) - D_{\text{full}}(x) = 2\,U(x; J).$$

## 4. Which occurrences are removed from both counts?

Which other occurrences can the full record distinguish from the reference? Their number is $M(x) = \lvert K\rvert - \lvert H(\Omega; x)\rvert$. Of these, $U$ remain unresolved at the retained observations and $E$ are excluded. When $M>0$, `//s` expresses each count as a fraction of this same population.

| Domain / Boundary Specimen | $\lvert K\rvert$ | $\lvert H(\Omega; x)\rvert$ | Span $M(x) = \lvert K\rvert - \lvert H(\Omega)\rvert$ | Anchor $(U,\, E)$ | Normalized Completion Pair |
|---|---:|---:|---:|---|---|
| `admission_joint_parameters` | `4` | `1` | `3` | `(1, 2)` | `(1/3, 2/3)` (`1/3 + 2/3 = 1`) |
| `holonomy_not_emission` (`E = 0`) | `4` | `1` | `3` | `(3, 0)` | `(1, 0)` (`3/3 + 0/3 = 1` at null boundary exclusion) |
| `linear_elimination` | `25` | `1` | `24` | `(4, 20)` | `(4/24, 20/24)` (`1/6 + 5/6 = 1`) |
| `port_dual_transport` at `(-2, 0, 1)` | 75 | 1 | 74 | (26, 48) | (26/74, 48/74) |
| `port_dual_transport` at `(0, 2, 1)` | 75 | 2 | 73 | (25, 48) | (25/73, 48/73) |
| `port_dual_transport` at `(0, 0, 1)` | 75 | 3 | 72 | (24, 48) | (24/72, 48/72) |
| **Singleton / Pure-Gauge Limit** | `1` | `1` | **`0`** | `(0, 0)` | **`(U, M) = (0, 0)` guard** — no `0/0` ratio is manufactured when $\lvert H(\Omega)\rvert = \lvert K\rvert$ |

All three port references have zero power. Of the 27 matching inputs, [the full record](https://github.com/TheCosmicPattern/dossiers/blob/main/OPERATORS/OP_04_STAR_MULT_CONVOLVE_DOSSIER.md#4-which-scales-fit-the-same-report) still identifies a class of size $k=1,2,3$. Remove that same class from both counts. The unresolved fraction is $(27-k)/(75-k)$ and the other 48 inputs remain excluded throughout.

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:linear_elimination`, $|K| = 25$)**: Evaluating Observation 1 at anchor `(-2, 2)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 5 - 1 = 4$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 20$ states ($M(x) = 24$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -15$ across $[-23, -15]$):

$$U(x; a) + E(x; a) = 4 + 20 = 24 = M(x), \qquad \frac{4}{24} + \frac{20}{24} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`)**. At `(-2, 2)` the counts agreeing on both, 1 alone, 2 alone and neither are `(1, 4, 0, 20)` out of `|K| = 25`, with `U_2(x) = 0` (agreement on 2 implies agreement on 1 here), `U_min = 0 < U_max = 4` (the implication from 1 to 2 holds elsewhere). Boundary sums (`z1 + z2 = +-4`) already isolate corners (`U = 0`), whereas balanced interior sums like `z1 + z2 = 0` pool up to 5 counter-flowing pairs (`U = 4`, `(-z, +z)`) until a second independent coordinate closes `|H(Omega)| = 1`. One XOR of present disagreement patterns is missing (`xor_gap = 1`).
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Agreement on 2 implies agreement on 1 throughout. Agreement on 1 permits different values of 2 somewhere in this table. Out of `225` marginal output combinations, only `25` occur on valid states, leaving **`|N(R)| = 200` impossible joint pairs** (for instance `(0, (-2, -2)), (0, (-2, -1))`).
- **Shared record**: At most 5 distinct joint records agree on Observation 1 and at most 1 on Observation 2. With either column available at decoding, one code for the records needs exactly 5 labels (3 fixed-width bits). See SCENE §1.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:linear_elimination` (explicit operator annihilator in Section 2).
- **Occurrences**: Each of the 25 records occurs once in this table.
- **Additional Domain Note**: Whenever $M(x) = \lvert K\rvert - \lvert H(\Omega; x)\rvert > 0$, `//s` places $(U/M, E/M)$ on the unit interval $U/M + E/M = 1$; at the singleton or pure-gauge boundary $M(x) = 0$ ($\lvert H(\Omega; x)\rvert = \lvert K\rvert$), `scene_completion_balance` returns `(U, M) = (0, 0)` directly rather than dividing `0/0`.
- **Verified Equation Domains**:
  - **`interaction_constitution:linear_elimination`** (`|K| = 25`, attained output pairs `|A(R)| = 25`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 9 x 25 = 225`, **impossible joint pairs `|N(R)| = 200`**): `|H(p)| in [1, 5]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 4]`, span `M in [24, 24]`, contrast `D in [-23, -15]`. Anchor `(-2, 2)` -> `Obs 1 = 0`, `Obs 2 = (-2, 2)` (`|H(p)|=5`, `E=20`, `|H(Omega)|=1`, `U=4`, `M=24`, `D=-15`).
  - **`interaction_constitution:passive_storage_balance`** (`|K| = 25`, attained output pairs `|A(R)| = 25`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 6 x 25 = 150`, **impossible joint pairs `|N(R)| = 125`**): `|H(p)| in [1, 8]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 7]`, span `M in [24, 24]`, contrast `D in [-23, -9]`. Anchor `(-2, -1)` -> `Obs 1 = 5/2`, `Obs 2 = ((-1, 3), -1, -1)` (`|H(p)|=8`, `E=17`, `|H(Omega)|=1`, `U=7`, `M=24`, `D=-9`).
  - **`interaction_constitution:alphabet_encoding_return`** (`|K| = 117`, attained output pairs `|A(R)| = 117`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 67 x 117 = 7839`, **impossible joint pairs `|N(R)| = 7722`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [116, 116]`, contrast `D in [-115, -113]`. Anchor `('P', 80)` -> `Obs 1 = ('case-family', 'Latin', 'P')`, `Obs 2 = (('LAT-P', 'Primary Projection, Momentum & Prime Modulus'), ('Latin', 'upper', 'P'), ('discrete-codepoint', 80))` (`|H(p)|=2`, `E=115`, `|H(Omega)|=1`, `U=1`, `M=116`, `D=-113`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`OP-NORM-SCENE`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 20` excluded (distinct from 7-bit complement `0x7F ^ 0x2F = 0x50` = `'P'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 4` unresolved (`U in [0, 4]`, `U + E = 24 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 200$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Joint agreement** | All occurrences with the same recorded values $H(x; \Omega)$ | Every joint record occurs once. |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 25 \hookrightarrow K'$; 12-bit vector `0xD77` (`512/4096` closures, key `A1_PRINTABLE_MIRROR`, `A2_EVEN_PARITY_INDEX`, `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`, `A11_STAIRCASE_OR_SLICE_INVARIANT`; attribute `A3_INTERIOR_SLOT` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 6. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md`](00_OPERATOR_SYMBOLOGY_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: quotient wrap (`quo`), `divmod`, `floor`, kernel pair `Eq`, section `s`, and quotient `q`
- **Typed Greek Operations**: All 21 typed Greek operations and all 33 verified equation domains obey the exact completion balance $U(x; J)/M(x) + E(x; J)/M(x) = 1$
- **Latin & Companion Roles**: [`LAT-S`](../FIELDS/08_PHYSICS/LAT_S_DOSSIER.md) (scene span index $s$), [`LAT-A`](../FIELDS/07_LINGCODE/LAT_A_DOSSIER.md) (compatible horizon), [`LAT-N`](../FIELDS/02_LOGIC_AND_COMPOSITION/LAT_N_DOSSIER.md) (excluded complement), [`LAT-Q`](../FIELDS/03_ARITHMETIC/LAT_Q_DOSSIER.md), [`MOD`](../MOD/MOD_DOSSIER.md)
- **Verified Equation Domains**: `interaction_constitution:linear_elimination`, `interaction_constitution:passive_storage_balance`, `interaction_constitution:alphabet_encoding_return`
- **Primary Integer & Combinatorial Invariants**: Signed contrast profile $D(J; x) = 2\lvert H(x; J)\rvert - \lvert K\rvert$, slice index $s = N + m - 1$, and Euclidean floor quotient $\lfloor n/k \rfloor$
- **Complementary & Kernel Invariants**: Modular remainder $n \bmod M(x)$ and observation-subset binomial counts $\binom{\lvert J_{\text{avail}}\rvert}{k}$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `(-2, 2)` in `interaction_constitution:linear_elimination` ($|K| = 25$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 5$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Joint constraints**: Which agreements force others across `interaction_constitution:linear_elimination`? How many combinations of the separate values never occur together?
3. **Coordinate Law & 7-Bit Mirror Guard (`OP-NORM-SCENE`)**: What observable $O(\text{role}; x)$ and variation law does `OP-NORM-SCENE` evaluate on `interaction_constitution:linear_elimination`, and how does its 7-bit mirror `0x7F ^ 0x2F` differ from carrier exclusion?
4. **Singleton-Carrier Boundary Guard (`M(x) = 0`) vs. Unit-Simplex Balance (`U/M + E/M = 1`)**: Why does `//s` divide by $M(x) = \lvert K\rvert - \lvert H(\Omega; x)\rvert$ rather than $\lvert K\rvert$, and what happens when $\lvert H(\Omega; x)\rvert = \lvert K\rvert$?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 5 - 1 = 4$ and $E(x; a) = |K| - |H(p)| = 25 - 5 = 20$, with $4 + 20 = 24 = M(x)$ (`4/24 + 20/24 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 225$ marginal grid combinations, $|A(R)| = 25$ occur, leaving **$|N(R)| = 200$** impossible joint output pairs.
- **Answer 3**: `OP-NORM-SCENE` evaluates `O(NORM; x, J) = (U(x; J)/M(x), E(x; J)/M(x)) with U/M + E/M = 1 for M(x) = |K| - |H(Omega; x)| > 0` with variation law `Divides raw counts (U, E) by resolvable span M(x), mapping z1 + z2 = 0 (U=4, E=20) to (1/6, 5/6) and corners to (0, 1)`. Its 7-bit ASCII mirror is `0x7F ^ 0x2F = 0x50` (`80` = `'P'`, `47 + 80 = 127`, bit weight `5 + 2 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 20`) depends strictly on the declared domain $K$.
- **Answer 4**: At zero power the full record excludes one, two or three inputs from the comparison with the reference. The three unresolved fractions are 26/74, 25/73 and 24/72. At zero span `scene_completion_balance` returns counts (0, 0). Their quotient is undefined.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [OP-12 :](OP_12_COLON_SCENE_TYPE_RATIO_DOSSIER.md) · **[Operators & Punctuation](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [OP-14 <](OP_14_LT_ORDER_BRA_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
