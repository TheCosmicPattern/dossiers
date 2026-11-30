# Numeral `DIGIT-5` (`5`) — Quinary Midpoint, Inverse 5 * 10 === 1 (mod 7), Five Constant Laws & C9(5) = 4

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Numerals & Radix](README.md)** · ← [Digit 4](NUM_04_FOUR_MESSAGE_DIMENSION_AND_QUARTIC_DOSSIER.md) \| [Digit 6](NUM_06_SIX_REPTEND_PERIOD_AND_SECOND_GAP_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: Numeral `5` — Quinary Midpoint Offset `5` & Modular Inverse `5 * 10 === 1 (mod 7)`, Five Coupled Constant Equations, Rank-5 Intertwiner `W*c <-> G*c` & `C9(5) = 4`

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`DIGIT-5`)**: ASCII `'5'` (`0x35 = 0b0110101`) complements `'J'` (`74`, the `J_5` reversal & `5` coupled constant laws) via `0x7F`, sitting at the exact Midy complement pivot (`4 + 5 = 9`) and `5/2` equipotential midpoint.
- **Misunderstanding Addressed**: People routinely treat `5` as just half of base `10`, missing that `5 * 10 === 1 (mod 7)` is the exact CRT inverse (`e_7 = 50 mod 70`) and that `5` is the rank of both the `J_5` complement intertwiner and the 5-equation SI constant system.
- **Space Bridged**: Bridges `empty_source_not_zero` (`|K| = 5` typed outcome separation) with `5 * 10 === 1 (mod 7)` on `Z/70Z`, rank-5 `J_5` eigenpair intertwiner `W*c <-> G*c`, and the `5` coupled SI constant equations.
- **7-Bit Complement & Parity Geometry**: `0x35` ('5') $\oplus \mathtt{0x7F} = \mathtt{0x4A}$ ('J'; `53 + 74 = 127`, bit-weights `4 + 3 = 7`) — distinct from carrier exclusion ($E = 2$).
- **Concrete Picture (`DIGIT-5` on `empty source not zero`)**: Across the 5-state domain `empty_source_not_zero` (`|K| = 5`), raw boolean solvability splits the 5 inputs into `2` inhabited cases (`x^2 = 0`, `x^2 = 1`) and `3` distinct non-attained cases (`()`, `undefined`, `outside-domain`), while modulo `7` multiplication by `5` inverts decimal scaling by `10` (`10 * 5 === 1 mod 7`).
  - **Reason:** Keeping `50 = 5 * 10` as the CRT idempotent (`50 === 1 mod 7, 50 === 0 mod 10`) inverts `10*x mod 7` in one step, and keeping all `5` states of `empty_source_not_zero` typed resolves `U = 2 -> 0`.
  - **Failing Twin:** Collapsing `False` across `()`, `undefined`, and `outside-domain` conflates `('real-square', -1)` with `('reciprocal', 0)` (`|H(p)| = 3`), and confusing index `5` with `|a(j)| > 1` (`j = 4` 0-based) breaks `1`-based vs `0`-based alignment.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Arithmetic · Logic · Description) |
|---|---|---|
| **`DIGIT-5`** | Treats numeral `5` as an unindexed base-10 scalar literal independent of its binary carry/parity seat; collapses empty solution sets `()`, undefined inputs, and numeric `0` into a single untyped `False` or null state. | Separates empty `()`, `undefined`, `outside-domain`, and `(0,)` by typed status (`U -> 0`); anchors 5-relation dimensional consistency checks where coupled SI constant definitions overconstrain metrological calibration. |

- **Minimal Executable Witness (`interaction_constitution:empty_source_not_zero`, $|K| = 5$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `('real-square', -1)` retains $|H(p)| = 3$ compatible candidates (`1` reference state + **$U = 2$ unresolved aliases**) and leaves **$E = 2$ excluded states** ($U + E = 2 + 2 = 4 = M(x)$), with **$|N(R)| = 5$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 2$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "DIGIT-5"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('real-square', -1)` | `False` | `('solutions', ())` | **Reference State** ($x \in H(\Omega; x)$) |
| `('reciprocal', 0)` | `False` | `('undefined', 'nonzero-domain')` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('real-square', 0)` | `True` | `('solutions', (0,))` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`DIGIT-5`) |
|---|---|
| **Identifier & Notation** | `DIGIT-5` (`5`) — **Quinary Midpoint Offset `5` & Modular Inverse `5 * 10 === 1 (mod 7)`, Five Coupled Constant Equations** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x35` (`53`, `0b0110101`, 4-bit codeword `0101`) $\leftrightarrow$ `0x4A` (`74` = `'J'`; `53 + 74 = 127`, bit weight `4 + 3 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:empty_source_not_zero` ($\lvert K \rvert = 5$, $\lvert H(p) \rvert \in [2, 3]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('real-square', -1)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(kind, x) in empty_source_not_zero (\|K\| = 5) & Midy midpoint 4 + 5 = 9` \| **Evaluation**: `O(5; kind, x) = 5-state typed outcome carrier separating (), undefined, outside-domain, (0,), and (-1, 1); 10^(-1) === 5 (mod 7)` \| **Difference**: `'5' (0x35) ^ 'J' (0x4A) == 0x7F; Boolean solvability pools 3 unsolvable states (U = 2) and 2 inhabited states (U = 1) across \|K\| = 5` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | 5-adic valuation $\nu_5(n)$, residue $x \bmod 5$, and 5-component residual `constant_equations(q) == 0`. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | `constant_completion(independent)` lifting 11 independent slots to 16 coordinates, and CRT inverse $5 \cdot 10 \equiv 1 \pmod 7$. |
| **Kernel Residual ($\ker(q; s)$)** | Size-2 primary fibers (`U = 1, M = 4`) on `finite_return` & `join_projection_order`; 5D $J_5$ eigen-intertwiner. |
| **Annihilator ($C \cdot E = 0$) & Closure** | Jacobian $C_{5 \times 16}$ of `constant_equations(q)` annihilates the 11D tangent space of `constant_completion`. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=2$, excluded $E=2$, $U+E=4$, forbidden joint pairs $\lvert N(R) \rvert = 5$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Quinary powers $5^n$, 5-adic valuation $\nu_5(n)$, multiples of five $5n$, CRT inverse $5 \cdot 10 \equiv 1 \pmod 7$ \| **Complementary**: Integers coprime to `5` ($n \bmod 5 \ne 0$), odd prime progression $p_n$ ($p_3 = 5$) \| `python3 methodologies/implicative_math_engine.py --lookup "DIGIT-5"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

### Numeral Identity, Nine's-Complement & Constant Census

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `5` (`U+0035` = 53 = `0x35`, 7-bit `0b0110101`, `[7,4,3]` `cw=0x34, syn=1, lead=0x01`, 7-bit complement `0x7F ^ 0x35 = 0x4A` = `'J'`)
- **Nine's-Complement ($C_9(d) = 9 - d$) & `(7, 10)` Status**: Under nine's-complement $C_9(x) = 9 - x$, `5` pairs with `4` (`5 + 4 = 9`). Because $10 = 2 \times 5$, `5` is the odd prime divisor of base `10` that joins `2` to give terminating decimals (`1/2 = 0.5`, `1/5 = 0.2`), while primes coprime to `2` and `5` (starting with `3` and `7`) generate purely periodic reptends (`1/3 = 0.333...`, `1/7 = 0.142857...`).
- **Physical Constant Character Census (`numeral_character_rows()`, 165 total)**: Appears **8 times** across `numeral_character_rows()`: `('c', 7)`, `('h', 9)`, `('alpha', 6)`, `('alpha', 8)`, `('m_p_over_m_e', 6)`, `('mu0', 3)`, `('eps0', 3)`, and `('G_F', 11)` (`1.1663787e-5`), plus fixture base value `zeta = 5*scale`.

### Five-Axis Scaling Profile (Scale, Phase, Gap Space, Carry Time & Unimodular Matrix)

- **Quinary Midpoint Offset & Modular Inverse Scaling (`5 * 10 === 1 (mod 7)`)**: (1) In the signed profile sequence `0, 1, 0, 0, 2, 1, 1, -1, ...`, **1-based position `5`** (0-based $j = 4$, slice $s = 2, k = 0, \nu = (2), h = 1 \implies D(1) = 2$) is the **first position where $|a(j)| > 1$**, while `5 = 10 / 2` marks the quinary half-radix midpoint of base `10`; (2) modulo `7`, **`5` is the exact multiplicative inverse of `10`** ($5 \cdot 10 = 50 = 7 \cdot 7 + 1 \equiv 1 \pmod 7$), defining the CRT weight $50 \equiv 1 \pmod 7$ in $x \bmod 70 = (50(x \bmod 7) + 21(x \bmod 10)) \bmod 70$.
- **Gap-Shift Address Scaling ($q_4 = \lfloor 40/7 \rfloor = 5$)**: In `(7, 10)`, index $x = 4$ shifts across omitted gap `3` ($\beta_{7,10}(4) = \lfloor 12/7 \rfloor = 1$) to land on **`5`** ($4 + 1 = 5$), the 5th digit of `142857` (`5/7 = 0.714285...`, row $r = 2$ of the cyclic carry table).
- **Algebraic Constant-System Scaling (`5` Coupled Constant Equations & `5` Dependent Slots)**: `constant_equations(q)` specifies **5 joint equations** solving for **5 dependent constants** (`S, sigma, epsilon, Rinfty, Rgas`) from $16 - 5 = 11$ independent slots, with Jacobian minor $5760\,\alpha\,h^5\,c^3$ (exponent **`5`** on $h^5$, matching $2\pi^5 k^4$ in Coupled Constant Law 1).
- **Eigenpair Intertwiner Scaling (`rank(W) = rank(G) = 5` & $J_5 = \mathrm{diag}(1,1,1,-1,-1)$)**: The 5 decimal $C_9$-complement pairs (`(1+8), (4+5), (2+7)` of eigenvalue $+1$ and `(3-6), (0-9)` of eigenvalue $-1$) form a **rank-5 subspace** satisfying $T_{\text{word}} W = W J_5$ and $C_9 G = G J_5$.
- **Matrix & Code-Seat Scaling ($H_{16}$ Col 4 & 2nd Free Seat `5`)**: In `integer_h_prime_matrix()`, `5` is Column 4 (`bits = (1, 0, 1, 0)`, $\nu_5(5) = 1$), and in `hamming7_kernel_chart`, seat **`5`** is the **2nd free data seat** in `(3, 5, 6, 7)` (and 2nd active bit of `{3, 5, 7}`).

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System
**How the 5-Dimensional $J_5 = \mathrm{diag}(1,1,1,-1,-1)$ Split Emerges from `(7, 10)`**: Partitioning the 10 decimal digits `0..9` into the 5 $C_9$-complement pairs `(1,8), (4,5), (2,7), (3,6), (0,9)` places the **3 reptend pairs of `142857` in the $+1$ symmetric block (dim `3`)** and the **2 complementary pairs of `{0,3,6,9}` in the $-1$ antisymmetric block (dim `2`)**, summing to $3 + 2 = 5 = \mathrm{rank}(J_5)$.

### Co-Present Coordinates Across the Shared Scene
In the least-companion-base index sequence $a(n) = 2, 3, 10, 6, 15, \dots$, $p_3 = 5$ has least companion base $a(3) = 3$, directly linking [`DIGIT-3`](NUM_03_THREE_FIRST_GAP_AND_FANO_TRIAD_DOSSIER.md) and `DIGIT-5`.

### Bitwise & Nine's-Complement Involutions
ASCII `'5'` (`0x35 = 53 = 0b0110101`, weight 4, alternating low 6 bits `10101`) has 7-bit bitwise complement `0x7F ^ 0x35 = 0x4A` (`74 = 'J'`, [`LAT-J`](../FIELDS/01_RELATIONS/LAT_J_DOSSIER.md) / $J_5$): `53 + 74 = 127` and bit-weight sum `4 + 3 = 7`.

## 4. Quinary Midpoint Offset `5` & Modular Inverse $5 \cdot 10 \equiv 1 \pmod 7$ on the 70-Cell Torus

Across both the signed balance sequence and the `(7, 10)` Chinese Remainder Theorem torus ([`MOD/MOD_DOSSIER.md`](../MOD/MOD_DOSSIER.md), [`Q/Q_DOSSIER.md`](../Q/Q_DOSSIER.md)), numeral `5` anchors two exact algebraic inversions without external catalog conventions:

1. **Modular Inverse of Base `10` Modulo `7` (`5 * 10 === 1 (mod 7)`)**: Because $5 \cdot 10 = 50 = 7 \cdot 7 + 1$, multiplying any remainder $r = (10x) \bmod 7$ by **`5`** modulo `7` inverts the decimal shift $x \mapsto 10x \bmod 7$ in one step ($s(7, 10; r) = 5r \bmod 7$), and defines the orthogonal idempotent $e_7 = 50$ ($50 \equiv 1 \pmod 7$, $50 \equiv 0 \pmod{10}$) on $\mathbb{Z}/70\mathbb{Z}$:

$$5 \cdot 10 \;\equiv\; 1 \pmod 7, \qquad x \bmod 70 \;=\; \bigl(50\,(x \bmod 7) + 21\,(x \bmod 10)\bigr) \bmod 70.$$

2. **Quinary Half-Radix Midpoint & First Non-Unit Profile Amplitude**: In base $B = 10 = 2 \cdot 5$, `5` bisects the radix interval (`1/2 = 5/10`) and pairs with `4` across the nine's-complement mirror `4.5`. Simultaneously, in the flattened signed-balance sequence `0, 1, 0, 0, 2, 1, 1, -1, ...`, 1-based index **`5`** ($s = 2, \nu = (2), D(1) = 2$) is the exact threshold where $|D(h)|$ first exceeds `1`, while on $K_6$ (`6` vertices), `5 = 6 - 1` is the exact dimension of the cut-potential subspace $\mathrm{im}(D)$.

## 5. Ambiguity Resolution, Boundary Cases & Scope Limits

- **Distinguishability Partition (`interaction_constitution:empty_source_not_zero`, $|K| = 5$)**: Evaluating Observation 1 at anchor `('real-square', -1)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 3 - 1 = 2$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 2$ states ($M(x) = 4$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = 1$ across $[-1, 1]$):

$$U(x; a) + E(x; a) = 2 + 2 = 4 = M(x), \qquad \frac{2}{4} + \frac{2}{4} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype III (`U_min > 0, |H(Omega)| = 1`) — Uniform Positive-Alias Fiber Bundle (No Singular Rank Seam)**: At anchor `('real-square', -1)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 2, 0, 2)` (summing to `|K| = 5`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor). Boolean solvability (`True` vs `False`) pools inhabited `x^2 = 0` with `x^2 = 1` (`U = 1`) and pools empty `()`, `undefined`, and `outside-domain` (`U = 2`), which Observation 2 separates into 5 distinct typed outcomes (`|H(Omega)| = 1`). Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `10` marginal output combinations, only `5` occur on valid states, leaving **`|N(R)| = 5` impossible joint pairs** (for instance `(False, ('solutions', (0,))), (False, ('solutions', (-1, 1)))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:empty_source_not_zero` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 5$ inadmissible `(Obs 1, Obs 2)` pairs (`10 - 5 = 5`). Minimal cross-boundary interaction requires `2` bit(s) from Observation 2 ($\lceil \log_2(3) \rceil = 2$ across $U \in [1, 2]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:empty_source_not_zero` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:empty_source_not_zero`, Observation 1 fiber size reaches `|H(p)| <= 3` (with `U(x; a) = 2` here and `U <= 2` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:empty_source_not_zero`).
- **Additional Domain Note**: At `(7, 10)` index $x$, digit `5` is attained inside $V = \{0,1,2,4,5,7,8\}$ via shift $\beta_{7,10}(x)$, while in `integer_h_prime_matrix()` single column values still require the full 16-row unimodular system to invert.
- **Verified Equation Domains**:
  - **`interaction_constitution:empty_source_not_zero`** (`|K| = 5`, attained joint outputs `|A(R)| = 5`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 2 x 5 = 10`, impossible joint pairs `|N(R)| = 5`): `|H(p)| in [2, 3]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [1, 2]`, `M in [4, 4]`, `D in [-1, 1]`. Anchor `('real-square', -1)` -> `Obs 1 = False`, `Obs 2 = ('solutions', ())` (`|H(p)| = 3`, `E = 2`, `|H(Omega)| = 1`, `U = 2`, `M = 4`, `D = 1`).
  - **`interaction_constitution:finite_return`** (`|K| = 5`, attained joint outputs `|A(R)| = 5`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 3 x 3 = 9`, impossible joint pairs `|N(R)| = 4`): `|H(p)| in [1, 2]`, `|H(f)| in [1, 2]`, `|H(Omega)| in [1, 1]`, `U in [0, 1]`, `M in [4, 4]`, `D in [-3, -1]`. Anchor `('return', 0, 0, 0)` -> `Obs 1 = 0`, `Obs 2 = 0` (`|H(p)| = 2`, `E = 3`, `|H(Omega)| = 1`, `U = 1`, `M = 4`, `D = -1`).
  - **`interaction_constitution:join_projection_order`** (`|K| = 5`, attained joint outputs `|A(R)| = 5`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 3 x 3 = 9`, impossible joint pairs `|N(R)| = 4`): `|H(p)| in [1, 2]`, `|H(f)| in [1, 2]`, `|H(Omega)| in [1, 1]`, `U in [0, 1]`, `M in [4, 4]`, `D in [-3, -1]`. Anchor `(0, 0, 0)` -> `Obs 1 = 0`, `Obs 2 = 0` (`|H(p)| = 2`, `E = 3`, `|H(Omega)| = 1`, `U = 1`, `M = 4`, `D = -1`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`DIGIT-5`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 2` excluded (distinct from 7-bit complement `0x7F ^ 0x35 = 0x4A` = `'J'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 2` unresolved (`U in [1, 2]`, `U + E = 4 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 5$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 5 \hookrightarrow K'$; 12-bit vector `0x55B` (`128/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A3_INTERIOR_SLOT`, `A6_HAS_FORBIDDEN_JOINT_PAIRS`, `A8_OBS2_DETERMINES_OBS1`, `A10_MULTI_SCENE_ROLE`; attribute `A2_EVEN_PARITY_INDEX` is `0` here and `1` at [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](../CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md)) |

## 6. Related Dossiers, Closed-Form Sequences & Quick Verification

- **7-Bit Bitwise Complement Partner**: [`LAT-J`](../FIELDS/01_RELATIONS/LAT_J_DOSSIER.md) (`0x7F ^ 0x35 = 0x4A` = `'J'`)
- **Latin & Concept Counterparts**: [`LAT-J`](../FIELDS/01_RELATIONS/LAT_J_DOSSIER.md) (exact 7-bit bitwise complement `'5' ^ 'J' == 0x7F` — $J_5 = \mathrm{diag}(1,1,1,-1,-1)$), [`LAT-E`](../FIELDS/08_PHYSICS/LAT_E_DOSSIER.md) (5th letter), [`LAT-S`](../FIELDS/08_PHYSICS/LAT_S_DOSSIER.md) (5 dependent constants `S, sigma, epsilon, Rinfty, Rgas`)
- **Greek Operation Interlocks**: `nu_p` ($\nu_5(n)$ at $p = 5$, third prime in `(2, 3, 5)`), `Pi_prod` (third prime `5` in `(2,3,5,7)`), `sigma` (Stefan-Boltzmann `2*pi^5*k^4`)
- **Arithmetic & Logical Operators**: Quinary midpoint offset `5` (`|a(4)| = 2 > 1` at 1-based term `5`), modular inverse `5 * 10 === 1 (mod 7)`, 5 coupled constant equations (`constant_equations` / `constant_completion`), rank-5 eigenpair intertwiner (`rank(W) = rank(G) = 5`)
- **Numeral Atlas & Master Index**: [`00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md`](00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Primary Integer & Combinatorial Invariants**: Quinary powers $5^n$, 5-adic valuation $\nu_5(n)$, multiples of five $5n$, CRT inverse $5 \cdot 10 \equiv 1 \pmod 7$
- **Complementary & Kernel Invariants**: Integers coprime to `5` ($n \bmod 5 \ne 0$), odd prime progression $p_n$ ($p_3 = 5$)

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('real-square', -1)` in `interaction_constitution:empty_source_not_zero` ($|K| = 5$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 3$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:empty_source_not_zero`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`DIGIT-5`)**: What observable $O(\text{role}; x)$ and variation law does `DIGIT-5` evaluate on `interaction_constitution:empty_source_not_zero`, and how does its 7-bit mirror `0x7F ^ 0x35` differ from carrier exclusion?
4. **Modular Inverse `5 * 10 === 1 (mod 7)` & CRT Check**: Why does $s(r) = 5r \bmod 7$ invert $r = 10x \bmod 7$ on $\{0..6\}$, and what role does $50 = 5 \cdot 10$ play modulo `70`?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 3 - 1 = 2$ and $E(x; a) = |K| - |H(p)| = 5 - 3 = 2$, with $2 + 2 = 4 = M(x)$ (`2/4 + 2/4 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 10$ marginal grid combinations, $|A(R)| = 5$ occur, leaving **$|N(R)| = 5$** impossible joint output pairs.
- **Answer 3**: `DIGIT-5` evaluates `O(5; kind, x) = 5-state typed outcome carrier separating (), undefined, outside-domain, (0,), and (-1, 1); 10^(-1) === 5 (mod 7)` with variation law `'5' (0x35) ^ 'J' (0x4A) == 0x7F; Boolean solvability pools 3 unsolvable states (U = 2) and 2 inhabited states (U = 1) across |K| = 5`. Its 7-bit ASCII mirror is `0x7F ^ 0x35 = 0x4A` (`74` = `'J'`, `53 + 74 = 127`, bit weight `4 + 3 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 2`) depends strictly on the declared domain $K$.
- **Answer 4**: Since $5 \cdot 10 = 50 = 7(7) + 1 \equiv 1 \pmod 7$, $5(10x) \equiv x \pmod 7$ for every $x \in \{0..6\}$, and $50$ is the unique CRT idempotent satisfying $50 \equiv 1 \pmod 7$ and $50 \equiv 0 \pmod{10}$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Digit 4](NUM_04_FOUR_MESSAGE_DIMENSION_AND_QUARTIC_DOSSIER.md) · **[Numerals & Radix](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [Digit 6](NUM_06_SIX_REPTEND_PERIOD_AND_SECOND_GAP_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
