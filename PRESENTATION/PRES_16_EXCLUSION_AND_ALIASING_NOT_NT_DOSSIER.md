# `PRES-16-EXCLUSION-AND-ALIASING-NOT-NT` (`EXCLUSION & ALIASING`) — Dimension 9 (Not / Unresolved): Self-Return Law & Cross-Coupling

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[2D Presentation & Tenets](README.md)** · ← [PRES-15 With / And](PRES_15_RELATION_AND_COINCIDENCE_WITH_AND_DOSSIER.md) \| [PRES-17 Whether / Or](PRES_17_ALTERNATIVE_AND_CLOSURE_WHETHER_OR_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: Diagnostic Dimension 9 (`[142857]`) — `EXCLUSION & ALIASING` (`Not / Unresolved`): Self-Return Law & Cross-Coupling

## 1. Overview, Intuition & Concrete Witness for `Not / Unresolved`

- **Mathematical Insight (`PRES-16-EXCLUSION-AND-ALIASING-NOT-NT`)**: Interrogative axis `9` (3rd `{3,6,9}` omitted-digit boundary, linked to reptend period `142857`): separates eight distinct negative/boundary states—carrier-relative complement `E(x; J) = |K \ H(x; J)|`, unresolved look-alike excess `U(x; J)`, impossible joint pairs `|N(R)|`, missing records, omitted quotient blocks, jointly excluded states, out-of-domain values, and scope-extension limits (`empty_source_not_zero`).
- **7-Bit Complement & Parity Geometry**: `0x50` ('P') $\oplus \mathtt{0x7F} = \mathtt{0x2F}$ ('/'; `80 + 47 = 127`, bit-weights `2 + 5 = 7`) — distinct from carrier exclusion ($E = 2$).
- **Concrete Picture (`PRES-16-EXCLUSION-AND-ALIASING-NOT-NT` on `empty source not zero`)**: Not knowing whether candidate `y` is `x` (`y in H(x; J) \ H(Omega; x)`, unresolved alias `U`) is distinct from proving `y != x` (`y in K \ H(x; J)`, excluded state `E`), while their sum `U + E = M(x)` remains invariant.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`PRES-16-EXCLUSION-AND-ALIASING-NOT-NT`** | Evaluates a single diagnostic axis in isolation without its off-diagonal couplings and scope guard; collapses empty solution sets `()`, undefined inputs, and numeric `0` into a single untyped `False` or null state. | Maintains an explicit typed boundary discipline separating excluded states, unresolved aliases, forbidden pairs, and out-of-domain inputs. |

- **Minimal Executable Witness (`interaction_constitution:empty_source_not_zero`, $|K| = 5$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `('real-square', -1)` retains $|H(p)| = 3$ compatible candidates (`1` reference state + **$U = 2$ unresolved aliases**) and leaves **$E = 2$ excluded states** ($U + E = 2 + 2 = 4 = M(x)$), with **$|N(R)| = 5$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 2$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "PRES-16-EXCLUSION-AND-ALIASING-NOT-NT"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('real-square', -1)` | `False` | `('solutions', ())` | **Reference State** ($x \in H(\Omega; x)$) |
| `('reciprocal', 0)` | `False` | `('undefined', 'nonzero-domain')` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('real-square', 0)` | `True` | `('solutions', (0,))` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Algebraic Specification of `EXCLUSION & ALIASING` (Row 9 (`Not / Unresolved`))

| Mathematical Dimension | Exact Specification (`PRES-16-EXCLUSION-AND-ALIASING-NOT-NT`) |
|---|---|
| **Identifier & Notation** | `PRES-16-EXCLUSION-AND-ALIASING-NOT-NT` (`EXCLUSION & ALIASING`) — **`EXCLUSION & ALIASING` (`Not / Unresolved`): Self-Return Law & Cross-Coupling** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x50` (`80`, `0b1010000`, 4-bit codeword `0001`) $\leftrightarrow$ `0x2F` (`47` = `'/'`; `80 + 47 = 127`, bit weight `2 + 5 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:empty_source_not_zero` ($\lvert K \rvert = 5$, $\lvert H(p) \rvert \in [2, 3]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('real-square', -1)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(U(x; J), E(x; J)) on empty_source_not_zero (\|K\| = 5) & row 9 ('Not / Unresolved') of 10x10 Matrix` \| **Evaluation**: `O(NOT_ALIAS; x, J) = (U(x; J) = \|H(J) \ H(Omega)\|, E(x; J) = \|K \ H(J)\|)` \| **Difference**: `Conservation law U(x; J) + E(x; J) = M(x) keeps look-alike aliases U strictly separate from ruled-out E` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Four-shell PRCT disagreement partition $(\lvert F_\varnothing\rvert, \lvert F_{\{1\}}\rvert, \lvert F_{\{0\}}\rvert, \lvert F_{\{0,1\}}\rvert)$ where $\lvert F_{\{1\}}\rvert = U(x; a)$ and $\lvert F_{\{0\}}\rvert + \lvert F_{\{0,1\}}\rvert = E(x; a)$. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Carrier-bounded double-complement identity $K \setminus (K \setminus H(x; J)) = H(x; J)$ evaluated strictly inside declared domain $K$ without invoking an unbounded universal set. |
| **Kernel Residual ($\ker(q; s)$)** | The exact off-diagonal alias shell $H(x; J) \setminus H(x; \Omega)$ (`U = 2` on `False` in `empty_source_not_zero`) that shares `Obs 1` while disagreeing on `Obs 2`. |
| **Annihilator ($C \cdot E = 0$) & Closure** | At $x^2 = 0$ vs. $x^2 = 1$ (`Obs 1 = True` in `empty_source_not_zero`), $E = 3$ invalid/empty cases are excluded while $U = 1$ remains until solution tuple `(0,)` vs. `(-1, 1)` is read (`U -> 0`). \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=2$, excluded $E=2$, $U+E=4$, forbidden joint pairs $\lvert N(R) \rvert = 5$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Full-reptend decimal period $(10^6 - 1)/7 = 142857$ (`(1, 4, 2, 8, 5, 7)`), positive multiples of three $3k \in \{3, 6, 9\}$ omitted by $\{\lfloor 10x/7 \rfloor\}_{x=0}^6$ \| **Complementary**: Valid numeric zero singleton `(0,)`, strictly distinct from empty solution tuple `()` and `undefined` \| `python3 methodologies/implicative_math_engine.py --lookup "PRES-16-EXCLUSION-AND-ALIASING-NOT-NT"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `P` (`U+0050` = 80 = `0x50`, 7-bit `0b1010000`, `[7,4,3]` codeword `0x52`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x50 = 0x2F` = `'/'`); `N` (`U+004E` = 78 = `0x4E`, 7-bit `0b1001110`, `[7,4,3]` codeword `0x4C`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x4E = 0x31` = `'1'`); `/` (`U+002F` = 47 = `0x2F`, 7-bit `0b0101111`, `[7,4,3]` codeword `0x2D`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x2F = 0x50` = `'P'`); `_` (`U+005F` = 95 = `0x5F`, 7-bit `0b1011111`, `[7,4,3]` codeword `0x7F`, syndrome `6`, leader `0x20`, 7-bit complement `0x7F ^ 0x5F = 0x20` = `' '`)

### Domain & Projection Structure

- **Full Domain ($K$)**: Codifies **`EXCLUSION & ALIASING` (`Dimension 9: Not / Unresolved`, code `[142857]`)** on `interaction_constitution:empty_source_not_zero` ($|K| = 5$): `Not / Unresolved` strictly separates **carrier-relative ruled-out states $K \setminus H(x; J)$ (count $E$), within-fiber unresolved aliases $H(x; J) \setminus H(x; \Omega)$ (count $U$), impossible joint pairs $N(R) = (I_1 \times I_2) \setminus A(R)$, and valid numeric zero `0`**. Across the 5 states of `empty_source_not_zero`, boolean admissibility (`Obs 1 = False`) pools real $x^2 = -1$, reciprocal $1/0$, and $\log(0)$ on $x > 0$ (`|H(p)| = 3, U = 2, E = 2`), which `Obs 2` splits into `('solutions', ())`, `('undefined', 'nonzero-domain')`, and `('outside-domain', 'positive-real')`—all distinct from `('solutions', (0,))` at $x^2 = 0$.

  $$ E(x; J) = |K \setminus H(x; J)|, \qquad U(x; J) = |H(x; J) \setminus H(x; \Omega)|, \qquad U(x; J) + E(x; J) = M(x), \qquad N(R) = (I_1 \times I_2) \setminus A(R). $$

- **Forward Projection ($q : K \twoheadrightarrow I_p$)**: Four-shell PRCT disagreement partition $(|F_\varnothing|, |F_{\{1\}}|, |F_{\{0\}}|, |F_{\{0,1\}}|)$ where $|F_{\{1\}}| = U(x; a)$ and $|F_{\{0\}}| + |F_{\{0,1\}}| = E(x; a)$.
- **Right-Inverse Section ($s : I_p \hookrightarrow K$)**: Carrier-bounded double-complement identity $K \setminus (K \setminus H(x; J)) = H(x; J)$ evaluated strictly inside declared domain $K$ without invoking an unbounded universal set.
- **Kernel Residual ($\ker(q; s)$)**: The exact off-diagonal alias shell $H(x; J) \setminus H(x; \Omega)$ (`U = 2` on `False` in `empty_source_not_zero`) that shares `Obs 1` while disagreeing on `Obs 2`.

## 3. Scene Relations, Co-Present Coordinates & Involutions of `Not / Unresolved`

### How This Arises Within the Joint System

**Conservation of Distinguishability Span ($U + E = M(x)$ & $\Delta E = -\Delta U$)**: Every candidate outside the joint symmetry fiber $H(x; \Omega)$ is either *already ruled out* ($E$) or *still aliased* ($U$). Adding an informative observation transfers states one-for-one out of the unresolved alias pool $U$ directly into the declared exclusion pool $E$ ($\Delta E = -\Delta U$).

### Co-Present Coordinates Across the Shared Scene

Defines the 7-way Negative, Zero & Boundary typing table across all 139 dossiers alongside [`LAT-N`](../FIELDS/02_LOGIC_AND_COMPOSITION/LAT_N_DOSSIER.md), [`NUMERALS/NUM_00_ZERO_VACUUM_APEX_AND_SEAM_DOSSIER.md`](../NUMERALS/NUM_00_ZERO_VACUUM_APEX_AND_SEAM_DOSSIER.md), and [`PRES_17`](PRES_17_ALTERNATIVE_AND_CLOSURE_WHETHER_OR_DOSSIER.md).

### Involutions, Complements & Annihilators

Register complement `0x7F ^ c` on fixed $\mathbb{F}_2^7$ (`128` codes) is strictly distinct from carrier complement $K \setminus H(x; J)$ (whose size $E = |K| - |H|$ scales dynamically with $K$), while in `(7, 10)` reptend `142857` ($V \setminus \{0\}$) complements `{0, 3, 6, 9}`.

## 4. Ten-Way Interrogative Self-Return & Cross-Coupling Matrix (Row 9)

Loaded live from `norms_methods/TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv` (row `9: Not / Unresolved`), the 10-row cross-coupling table below pairs **`EXCLUSION & ALIASING` (`Not / Unresolved`)** against all 10 interrogative columns (`Who` through `Whether / Or`), highlighting the diagonal **Self-Return `(D_9, D_9)`** cell in bold:

| Partner Column $D_j$ | Live Relational Role (`Row 9: Not / Unresolved` $\times$ `Col j`) | Distinct Mathematical Formula for $(D_{9}, D_j)$ |
|---|---|---|
| `1:` [`Who`](PRES_08_INSTANTIATION_WHO_DOSSIER.md) `(D_9, D_1)` | Which source or identity is excluded | $K \setminus H(x; J) = \{y \in K : O(J; y) \ne O(J; x)\}$ ($E(x; J)$ excluded source identities) |
| `2:` [`What`](PRES_09_DISTINCTION_WHAT_DOSSIER.md) `(D_9, D_2)` | What relation value or interpretation fails | $(I_1 \times I_2) \setminus A(R) = N(R)$ and typed tags `('solutions', ())`, `('undefined', ...)`, `('outside-domain', ...)` |
| `3:` [`When`](PRES_10_PRESENCE_AND_ORDER_WHEN_DOSSIER.md) `(D_9, D_3)` | When negation reversal or complement changes | $E(x; J_1) \subseteq E(x; J_2)$ for $J_1 \subseteq J_2$ ($\Delta E = -\Delta U$ monotonic exclusion growth) |
| `4:` [`Where`](PRES_11_PRESENTATION_AND_LOCUS_WHERE_DOSSIER.md) `(D_9, D_4)` | Where exclusion or complement is valid | $\mathrm{Compl}_K(H) = K \setminus H$ restricting complementation strictly to the declared carrier $K$ |
| `5:` [`Why`](PRES_12_CAUSATION_AND_WARRANT_WHY_DOSSIER.md) `(D_9, D_5)` | Why the counterexample blocks the claim | $O_j(y) \ne O_j(x) \implies y \notin H(x; J)$ (explicit counterexample blocking false equivalence) |
| `6:` [`How`](PRES_13_MEDIATION_AND_OPERATION_HOW_DOSSIER.md) `(D_9, D_6)` | How failure is constructed and returned | $\Sigma(x; y) = \{j \in J : O_j(y) \ne O_j(x)\} \ne \varnothing$ constructing and returning the failure witness |
| `7:` [`Which way`](PRES_14_OPTION_AND_ORIENTATION_WHICH_WAY_DOSSIER.md) `(D_9, D_7)` | Which exclusions are empty singleton or multiple | $\lvert K \setminus H(x; J)\rvert \in \{0, 1, \dots, \lvert K\rvert - 1\}$ separating $E = 0$, $E = 1$, and bulk exclusion |
| `8:` [`With / And`](PRES_15_RELATION_AND_COINCIDENCE_WITH_AND_DOSSIER.md) `(D_9, D_8)` | Which opposed path involution or nonidentity applies | $\mathbf{1}_{K \setminus H}(y) = 1 - \mathbf{1}_H(y)$ paired with $\mathtt{0x7F} \oplus c$ without conflating register and carrier |
| **`9: Not / Unresolved` — Self-Return `(D_9, D_9)`** | **Exclusion self test without universal Boolean complement** | **$K \setminus (K \setminus H(x; J)) = H(x; J)$ and $U(x; J) + E(x; J) = M(x)$ (carrier-relative double-complement self-test)** |
| `10:` [`Whether / Or`](PRES_17_ALTERNATIVE_AND_CLOSURE_WHETHER_OR_DOSSIER.md) `(D_9, D_10)` | Failure invisible to current reader but visible elsewhere | $y \in H(x; J) \setminus H(x; \Omega)$ (aliases invisible to $O(J; -)$ yet separated by $\Omega \setminus J$) |

### What Breaks When This Dimension Is Left Null

If **`Not / Unresolved` (`Exclusion & Aliasing`)** is left null, *untested/unresolved* (`U > 0`, absence of separation) is conflated with *falsified/excluded* (`E > 0`, proof of incompatibility), and `NaN` / `None` / `()` is silently coerced to `0`. In `empty_source_not_zero` ($|K| = 5$), collapsing `()`, `undefined`, `outside-domain`, and `(0,)` into scalar `0` corrupts downstream equations by injecting phantom zero roots where no solution exists.

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:empty_source_not_zero`, $|K| = 5$)**: Evaluating Observation 1 at anchor `('real-square', -1)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 3 - 1 = 2$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 2$ states ($M(x) = 4$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = 1$ across $[-1, 1]$):

$$U(x; a) + E(x; a) = 2 + 2 = 4 = M(x), \qquad \frac{2}{4} + \frac{2}{4} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype III (`U_min > 0, |H(Omega)| = 1`) — Uniform Positive-Alias Fiber Bundle (No Singular Rank Seam)**: At anchor `('real-square', -1)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 2, 0, 2)` (summing to `|K| = 5`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor). Boolean solvability (`True` vs `False`) pools inhabited `x^2 = 0` with `x^2 = 1` (`U = 1`) and pools empty `()`, `undefined`, and `outside-domain` (`U = 2`), which Observation 2 separates into 5 distinct typed outcomes (`|H(Omega)| = 1`). Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `10` marginal output combinations, only `5` occur on valid states, leaving **`|N(R)| = 5` impossible joint pairs** (for instance `(False, ('solutions', (0,))), (False, ('solutions', (-1, 1)))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:empty_source_not_zero` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 5$ inadmissible `(Obs 1, Obs 2)` pairs (`10 - 5 = 5`). Minimal cross-boundary interaction requires `2` bit(s) from Observation 2 ($\lceil \log_2(3) \rceil = 2$ across $U \in [1, 2]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:empty_source_not_zero` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:empty_source_not_zero`, Observation 1 fiber size reaches `|H(p)| <= 3` (with `U(x; a) = 2` here and `U <= 2` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:empty_source_not_zero`).
- **Additional Domain Note**: Row `9` (`Not / Unresolved`, code `[142857]`) of `TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv` couples its self-return diagonal `(D_9, D_9)` with all 9 off-diagonal interrogative partners; lifting any finite check on $K$ to $K' \supsetneq K$ requires re-verifying rank constancy and in-bounds section hypotheses.
- **Verified Equation Domains**:
  - **`interaction_constitution:empty_source_not_zero`** (`|K| = 5`, attained output pairs `|A(R)| = 5`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 2 x 5 = 10`, **impossible joint pairs `|N(R)| = 5`**): `|H(p)| in [2, 3]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [1, 2]`, span `M in [4, 4]`, contrast `D in [-1, 1]`. Anchor `('real-square', -1)` -> `Obs 1 = False`, `Obs 2 = ('solutions', ())` (`|H(p)|=3`, `E=2`, `|H(Omega)|=1`, `U=2`, `M=4`, `D=1`).
  - **`interaction_constitution:alphabet_encoding_return`** (`|K| = 117`, attained output pairs `|A(R)| = 117`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 67 x 117 = 7839`, **impossible joint pairs `|N(R)| = 7722`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [116, 116]`, contrast `D in [-115, -113]`. Anchor `('P', 80)` -> `Obs 1 = ('case-family', 'Latin', 'P')`, `Obs 2 = (('LAT-P', 'Primary Projection, Momentum & Prime Modulus'), ('Latin', 'upper', 'P'), ('discrete-codepoint', 80))` (`|H(p)|=2`, `E=115`, `|H(Omega)|=1`, `U=1`, `M=116`, `D=-113`).
  - **`magnetic:common_reference_return`** (`|K| = 125`, attained output pairs `|A(R)| = 125`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 13 x 25 = 325`, **impossible joint pairs `|N(R)| = 200`**): `|H(p)| in [1, 19]`, `|H(f)| in [5, 5]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 18]`, span `M in [124, 124]`, contrast `D in [-123, -87]`. Anchor `('reference', -2, -2, 0)` -> `Obs 1 = 0`, `Obs 2 = (-2, -2)` (`|H(p)|=19`, `E=106`, `|H(Omega)|=1`, `U=18`, `M=124`, `D=-87`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`PRES-16-EXCLUSION-AND-ALIASING-NOT-NT`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 2` excluded (distinct from 7-bit complement `0x7F ^ 0x50 = 0x2F` = `'/'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 2` unresolved (`U in [1, 2]`, `U + E = 4 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 5$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 5 \hookrightarrow K'$; 12-bit vector `0x55B` (`128/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A3_INTERIOR_SLOT`, `A6_HAS_FORBIDDEN_JOINT_PAIRS`, `A8_OBS2_DETERMINES_OBS1`, `A10_MULTI_SCENE_ROLE`; attribute `A2_EVEN_PARITY_INDEX` is `0` here and `1` at [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](../CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md)) |

## 6. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md`](00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: `Dimension 9` (`[142857]: EXCLUSION & ALIASING / Not / Unresolved` in `TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv`), PRCT (Carrier exclusion $E(x; J)$ vs. unresolved alias $U(x; J)$ & $N(R)$), [`FOUNDATIONAL-PRESENTATION`](PRESENTATION_DOSSIER.md), [`PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md`](00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md)
- **Typed Greek Operations**: `kappa` ($\kappa_m(v, h) - \kappa_m(v,\sigma_m(u, h))$), `Delta` ($R = D - S$ & $\delta(i, j)$ cocycle), `Xi` ($\Xi(u, v, w)$ 4-point mixed defect), `Gamma_overlap`
- **Latin & Companion Roles**: [`FOUNDATIONAL-PRESENTATION`](PRESENTATION_DOSSIER.md), [`FOUNDATIONAL-OFFSET`](../OFFSET/OFFSET_DOSSIER.md), [`FOUNDATIONAL-ORDER`](../ORDER/ORDER_DOSSIER.md), [`PRES-07-SIXTEEN-SEATS-AND-ARBITRARY-SUBSET-LATTICE`](PRES_07_SIXTEEN_SEATS_P_PROSE_AND_ARBITRARY_SUBSET_PROJECTION_DOSSIER.md), [`CONCEPT-PRCT`](../CONCEPTS/PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md)
- **Verified Equation Domains**: `interaction_constitution:empty_source_not_zero`, `interaction_constitution:alphabet_encoding_return`, `magnetic:common_reference_return`
- **Primary Integer & Combinatorial Invariants**: Full-reptend decimal period $(10^6 - 1)/7 = 142857$ (`(1, 4, 2, 8, 5, 7)`), positive multiples of three $3k \in \{3, 6, 9\}$ omitted by $\{\lfloor 10x/7 \rfloor\}_{x=0}^6$
- **Complementary & Kernel Invariants**: Valid numeric zero singleton `(0,)`, strictly distinct from empty solution tuple `()` and `undefined`

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('real-square', -1)` in `interaction_constitution:empty_source_not_zero` ($|K| = 5$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 3$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:empty_source_not_zero`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`PRES-16-EXCLUSION-AND-ALIASING-NOT-NT`)**: What observable $O(\text{role}; x)$ and variation law does `PRES-16-EXCLUSION-AND-ALIASING-NOT-NT` evaluate on `interaction_constitution:empty_source_not_zero`, and how does its 7-bit mirror `0x7F ^ 0x50` differ from carrier exclusion?
4. **Self-Return Diagonal `(D_9, D_9)` & Null-Dimension Failure**: What does the diagonal cell `(Not / Unresolved, Not / Unresolved)` of `TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv` require, and what breaks when `Not / Unresolved` is left null?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 3 - 1 = 2$ and $E(x; a) = |K| - |H(p)| = 5 - 3 = 2$, with $2 + 2 = 4 = M(x)$ (`2/4 + 2/4 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 10$ marginal grid combinations, $|A(R)| = 5$ occur, leaving **$|N(R)| = 5$** impossible joint output pairs.
- **Answer 3**: `PRES-16-EXCLUSION-AND-ALIASING-NOT-NT` evaluates `O(NOT_ALIAS; x, J) = (U(x; J) = |H(J) \ H(Omega)|, E(x; J) = |K \ H(J)|)` with variation law `Conservation law U(x; J) + E(x; J) = M(x) keeps look-alike aliases U strictly separate from ruled-out E`. Its 7-bit ASCII mirror is `0x7F ^ 0x50 = 0x2F` (`47` = `'/'`, `80 + 47 = 127`, bit weight `2 + 5 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 2`) depends strictly on the declared domain $K$.
- **Answer 4**: The diagonal self-return `(Not / Unresolved, Not / Unresolved)` satisfies `Exclusion self test without universal Boolean complement` via $K \setminus (K \setminus H(x; J)) = H(x; J)$ and $U(x; J) + E(x; J) = M(x)$ (carrier-relative double-complement self-test). If **`Not / Unresolved` (`Exclusion & Aliasing`)** is left null, *untested/unresolved* (`U > 0`, absence of separation) is conflated with *falsified/excluded* (`E > 0`, proof of incompatibility), and `NaN` / `None` / `()` is silently coerced to `0`. In `empty_source_not_zero` ($|K| = 5$), collapsing `()`, `undefined`, `outside-domain`, and `(0,)` into scalar `0` corrupts downstream equations by injecting phantom zero roots where no solution exists.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [PRES-15 With / And](PRES_15_RELATION_AND_COINCIDENCE_WITH_AND_DOSSIER.md) · **[2D Presentation & Tenets](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [PRES-17 Whether / Or](PRES_17_ALTERNATIVE_AND_CLOSURE_WHETHER_OR_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
