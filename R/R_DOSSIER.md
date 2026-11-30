# `FOUNDATIONAL-R` (`R`) — Surviving Relational Substrate, Affine Division Sheet & Curvature-Radius Identity

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **Foundational Core** · ← [Q (Quotient)](../Q/Q_DOSSIER.md) \| [RESIDUAL](../RESIDUAL/RESIDUAL_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: The Foundational Relational Dossier `R` — Surviving Relational Substrate, Affine Division Sheet $V(m; d, x, h)$ & Curvature-Radius Identity $\kappa R = 1$

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`FOUNDATIONAL-R`)**: Represents any relation as an exact 2-DOF transition difference `R = D - S` with conserved Stokes/Hermite interior cancellation and arbitrary-cardinality zero-discrepancy closure (`'R' ^ '-' = 0x7F`, `finite_return`).
- **7-Bit Complement & Parity Geometry**: `0x52` ('R') $\oplus \mathtt{0x7F} = \mathtt{0x2D}$ ('-'; `82 + 45 = 127`, bit-weights `3 + 4 = 7`) — distinct from carrier exclusion ($E = 3$).
- **Concrete Picture (`FOUNDATIONAL-R` on `finite return`)**: A relation `R` is the actual table of valid states linking channels `1` and `2`: in `finite_return` (`|K| = 5`), `4` of the `9` marginal combinations are forbidden (`|N(R)| = 4`), and intersecting `H_1` with `H_2` returns each valid state `x`.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Logic · Arithmetic · Description) |
|---|---|---|
| **`FOUNDATIONAL-R`** | Merges distinct state occurrences whenever their primary projected values coincide. | Replaces lossy boolean projections with invertible transition differentials `R = D - S` in state-space recurrences and relational specifications. |

- **Minimal Executable Witness (`interaction_constitution:finite_return`, $|K| = 5$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `('return', 0, 0, 0)` retains $|H(p)| = 2$ compatible candidates (`1` reference state + **$U = 1$ unresolved aliases**) and leaves **$E = 3$ excluded states** ($U + E = 1 + 3 = 4 = M(x)$), with **$|N(R)| = 4$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 1$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "FOUNDATIONAL-R"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('return', 0, 0, 0)` | `0` | `0` | **Reference State** ($x \in H(\Omega; x)$) |
| `('return', 1, 0, 1)` | `0` | `1` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('return', 2, 1, 1)` | `1` | `1` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('return', 4, 2, 0)` | `2` | `0` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`FOUNDATIONAL-R`) |
|---|---|
| **Identifier & Notation** | `FOUNDATIONAL-R` (`R`) — **Surviving Relational Substrate, Affine Division Sheet $V(m; d, x, h)$** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x52` (`82`, `0b1010010`, 4-bit codeword `0110`) $\leftrightarrow$ `0x2D` (`45` = `'-'`; `82 + 45 = 127`, bit weight `3 + 4 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:finite_return` ($\lvert K \rvert = 5$, $\lvert H(p) \rvert \in [1, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('return', 0, 0, 0)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(k, a, b) in finite_return (\|K\| = 5) & relational graph R subseteq K x I_1 x I_2` \| **Evaluation**: `O(R; x) = (O_1(x), O_2(x)) in A(R) = (I_1 x I_2) \ N(R); PRCT R = D - S` \| **Difference**: `'R' (0x52) ^ '-' (0x2D) == 0x7F; cocycle R_{u>>v} = R_v * D_u + S_v * R_u tracks non-commuting composition` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | On the affine division cube $K_m$: the quotient sheet $V(m; d, x, h) = \lfloor(d x + h)/m\rfloor$ (with total $T_m = \sum_{d,x,h} V(m; d, x, h) = \frac{m^2(m-1)^2}{4} = \left(\frac{m(m-1)}{2}\right)^2 = \sum_{k=1}^{m-1} k^3$). |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | On $K_m$: the Hermite phase-averaging section $\sum_{h=0}^{m-1} V(m; d, x, h) = d x$, which reconstructs $d x$ from the $m$ floor sheets without knowing individual $P(m; d, x, h)$. |
| **Kernel Residual ($\ker(q; s)$)** | **On $K_m$**: For a single phase $h$, $V(m; d, x, h)$ drops the remainder $P(m; d, x, h) = (d x + h) \bmod m = d x + h - m V(m; d, x, h)$, leaving the centered phase discrepancy $\Omega(m; d, x, h) = h - P(m; d, x, h)$ (which sums to zero over $h = 0..m-1$). |
| **Annihilator ($C \cdot E = 0$) & Closure** | **Phase-Sum Annihilator ($\sum_h V_m = d x$)**: Summing $V(m; d, x, h)$ over $h = 0..m-1$ annihilates the zero-sum discrepancy vector $(\Omega(m; d,x,0), \dots, \Omega(m; d,x,m-1))^T$. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (adjoin Obs 2 to set $U = 0$; aliases $U=1$, excluded $E=3$, $U+E=4$, forbidden joint pairs $\lvert N(R) \rvert = 4$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Squared triangular cube-sheet sums $\sum_{d,x,h} V(m; d, x, h) = (m(m-1)/2)^2 = \sum_{k=1}^{m-1} k^3$, Euclidean quotient staircase $\lfloor n/k \rfloor$, modular residue table $n \bmod k$, squarefree radical $\mathrm{rad}(n) = \prod_{p \mid n} p$ \| **Complementary**: Triangular root $m(m-1)/2$ of the cube-sheet sum, ceiling transition locus $\lceil m y / b \rceil$, reflected remainder $(k - 1) - (n \bmod k)$ \| `python3 methodologies/implicative_math_engine.py --lookup "FOUNDATIONAL-R"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `R` (`U+0052` = 82 = `0x52`, 7-bit `0b1010010`, `[7,4,3]` codeword `0x52`, syndrome `0`, leader `0x00`, 7-bit complement `0x7F ^ 0x52 = 0x2D` = `'-'`); `r` (`U+0072` = 114 = `0x72`, 7-bit `0b1110010`, `[7,4,3]` codeword `0x52`, syndrome `6`, leader `0x20`, 7-bit complement `0x7F ^ 0x72 = 0x0D` = `0x0D (CR)`); `℞` (`U+211E` = 8478 = `0x211E`, 7-bit `0b0011110`, `[7,4,3]` codeword `0x1E`, syndrome `0`, leader `0x00`, 7-bit complement `0x7F ^ 0x1E = 0x61` = `'a'`); `ρ` (`U+03C1` = 961 = `0x3C1`, 7-bit `0b1000001`, `[7,4,3]` codeword `0x61`, syndrome `6`, leader `0x20`, 7-bit complement `0x7F ^ 0x41 = 0x3E` = `'>'`)

### Domain & Projection Structure

- **Full Domain ($K$)**: Unites the **six primary realizations of `R`**: 
  1. **The Surviving Relational Substrate**: For any source carrier $X$, reading family $Q = (q_a)_{a \in A}$, and chosen section $s$, the full tuple $\mathcal{R}_Q(x) = \bigl((q_a(x))_{a \in A},\, x - s(q(x)),\, \Sigma_x\bigr)$ is the invariant incidence structure that survives after stripping incomplete closures; 
  2. **The $m \times m \times m$ Affine Division Relation & Constructive Joint Inverse (`rank = m - m/gcd(m,b) + 1`)**: On the discrete cube $K_m = \{(d, x, h) \in \mathbb{Z}^3 : 0 \le d, x, h < m\}$ of size $|K_m| = m^3$, $N(d,x,h) = d x + h$ splits into the **floor-quotient sheet** $V(m; d, x, h) = \lfloor(d x + h)/m\rfloor$ and the **phase-residue sheet** $P(m; d, x, h) = (d x + h) \bmod m$, with phase sum $T_m(d,x) = \sum_{h=0}^{m-1} V(m; d, x, h) = d x$ (independent of $m$) and centered phase discrepancy $\Omega(m; d, x, h) = m V(m; d, x, h) - d x = h - P(m; d, x, h) \in [-(m-1), m-1]$. For nonunit multiplier $b$ ($g = \gcd(m, b) > 1$), neither nonunit source circulation nor phase-jump step indicators invert alone, yet stacking both yields exact joint rank $m - m/\gcd(m, b) + 1$ (`minimal interface` transverse kernel intersection); 
  3. **The 3 Checked [`LAT-R`](../FIELDS/01_RELATIONS/LAT_R_DOSSIER.md) Equation Scenes**: `finite_return` ($|K|=5$), `section_independent_calibration` ($|K|=32$), and `nonlinear_feedforward_composes` ($|K|=30$), plus `R_inf` and `R_gas` in coupled constant laws; 
  4. **Case-Bit Distinction (`'r'` vs. `'R'`) & Reciprocal Scale ($\kappa = 1/R$)**: In `pinned_code_description`, `'r'` (`0x72 = 114`) and `'R'` (`0x52 = 82`, or `℞ = U+211E = 8478`) are separated at index 4 by the case bit `0x20` (`82 ^ 114 = 32`) or block quotient `8478 // 128 = 66`, while across the fraction bar $\frac{\kappa}{1} = \frac{1}{R}$, curvature $\kappa$ and radius $R$ satisfy the reciprocal identity $\kappa \cdot R = 1$; 
  5. **Affine Record Centering Before Multiplication (`evaluation order` Precedence)**: For any affine-biased record $R(x) = R_0(x) + \beta$ carrying ground datum $\beta \ne 0$, subtracting $\beta$ FIRST ($R(x) - \beta$) and multiplying by $a$ NEXT preserves linear equivariance $a(R(x) - \beta) = a R_0(x)$, whereas multiplying before centering ($a R(x) - \beta$) leaves the non-zero defect $(a - 1)\beta$, failing on **`880 / 1,023`** bounded non-zero test instances; 
  6. **Exact Rational Barycentric Eviction Return & 3-Body Rømer vs. $1/r^3$ Tidal Sieve**: Evicting member $j$ (weight $b_j$, value $V_j$) from weighted mean $\mu = \frac{1}{B}\sum_i b_i V_i$ ($B = \sum_i b_i$) shifts the complementary barycenter by $D_j = \frac{b_j}{B - b_j}(\mu - V_j)$ with exact rest balance $\sum_j (B - b_j) D_j = 0$, while in 3-body timing observations a linear Rømer null-fiber projector annihilates uniform barycentric light-time delay shifts prior to isolating the $1/r^3$ tidal quadrupole residual.
- **Forward Projection ($q : K \twoheadrightarrow I_p$)**: 1. On the affine division cube $K_m$: the quotient sheet $V(m; d, x, h) = \lfloor(d x + h)/m\rfloor$ (with total $T_m = \sum_{d,x,h} V(m; d, x, h) = \frac{m^2(m-1)^2}{4} = \left(\frac{m(m-1)}{2}\right)^2 = \sum_{k=1}^{m-1} k^3$). 2. On any scene $K$: the return projection $q_R(x)$ (`primary_reading` in `finite_return`, `section_independent_calibration`, and `nonlinear_feedforward_composes`).
- **Right-Inverse Section ($s : I_p \hookrightarrow K$)**: 1. On $K_m$: the Hermite phase-averaging section $\sum_{h=0}^{m-1} V(m; d, x, h) = d x$, which reconstructs $d x$ from the $m$ floor sheets without knowing individual $P(m; d, x, h)$. 2. On `section_independent_calibration` ($|K|=32$): the reference calibration section $s(0)$ in $\Delta(s(0), s(2)) = \Delta(s(0), s(1)) + \Delta(s(1), s(2))$.
- **Kernel Residual ($\ker(q; s)$)**: 1. **On $K_m$**: For a single phase $h$, $V(m; d, x, h)$ drops the remainder $P(m; d, x, h) = (d x + h) \bmod m = d x + h - m V(m; d, x, h)$, leaving the centered phase discrepancy $\Omega(m; d, x, h) = h - P(m; d, x, h)$ (which sums to zero over $h = 0..m-1$). Under unit/non-unit stratification $\gcd(d, m) = g$: when $g = 1$ ($d \in (\mathbb{Z}/m\mathbb{Z})^\times$, count $\varphi(m)$), $x \mapsto (d x + h) \bmod m$ is a bijection with fiber size $1$; when $g > 1$, the fiber size is $g = \gcd(d, m) > 1$ and only residues $r \equiv h \pmod g$ occur. 2. **On `nonlinear_feedforward_composes` ($|K|=30$)**: The intermediate split-step waypoint `(endpoint(start, step), endpoint(start+step, step))` omitted by the direct 2-step increment $(\Delta\lambda, \Delta E)$.

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

1. **Surviving Incidence Under Falsification**: When candidate single-coordinate closures (mod-only, quotient-only, marginal product, unpinned chart) fail on omitted fibers, the full incidence tuple `(source, primary_reading, further_reading)` with its section residual is the exact structure that survives every counterexample test. 
  2. **Hermite's Phase-Discrepancy Cancellation**: At any single phase $h \in \{0, \dots, m-1\}$, $m V(m; d, x, h) = d x + \Omega(m; d, x, h)$ differs from $d x$ by $\Omega(m; d, x, h) = h - ((d x + h) \bmod m)$. By Hermite's identity $\sum_{h=0}^{m-1} \lfloor y + h/m \rfloor = \lfloor m y \rfloor$ applied to $y = d x / m$ where $m y = d x \in \mathbb{Z}$, the phase discrepancies sum to zero identically for every $(d, x)$ regardless of $\gcd(d, m)$:

     $$\sum_{h=0}^{m-1} V(m; d, x, h) = d x, \qquad \sum_{h=0}^{m-1} \Omega(m; d, x, h) = \sum_{h=0}^{m-1} \bigl(h - ((d x + h) \bmod m)\bigr) = 0.$$

  3. **Endpoint Reversal Involution**: Reflecting $d \mapsto (m - 1) - d$ and $h \mapsto (m - 1) - h$ pairs sheets across $x$:

     $$V(m; d, x, h) + V(m; m - 1 - d,\, x,\, m - 1 - h) = x \qquad (x, d, h \in \{0..m-1\}).$$

### Co-Present Coordinates Across the Shared Scene

1. On $K_m$, $V(m; d, x, h)$ (`Q`) and $P(m; d, x, h)$ ([`MOD`](../MOD/MOD_DOSSIER.md)) satisfy $m V(m; d, x, h) + P(m; d, x, h) = d x + h$, while the phase step $V(m; d, x, h) - V(m; d, x, h-1) \in \{0, 1\}$ is the carry-jump indicator $J_h$. 2. In 7-bit ASCII (`SHARED_733_CORE`), uppercase `'R'` (`0x52 = 82 = 0b1010010`) is the exact 7-bit complement of `'-'` (`0x2D = 45 = 0b0101101`): `'R' ^ '-' == 0x7F` (`82 + 45 = 127`).

### Involutions, Complements & Annihilators

1. **Cube Sheet Reflection Symmetry**: On $K_m$, $V(m; d, x, h)$ and $V(m; m-1-d, x, m-1-h)$ sum to $x$, while their remainders sum to $m - 1 - x$:

   $$V(m; d, x, h) + V(m; m - 1 - d,\, x,\, m - 1 - h) = x, \qquad P(m; d, x, h) + P(m; m - 1 - d,\, x,\, m - 1 - h) = m - 1 - x.$$

   2. **7-Bit Hardware Complements**: `'R'` (`0x52 = 82`) $\oplus$ `'-'` (`0x2D = 45`) $= \mathtt{0x7F}$ (`127`), and lowercase `'r'` (`0x72 = 114`) $\oplus$ `'\r'` (`0x0D = 13`, Carriage Return `CR`) $= \mathtt{0x7F}$ (`114 + 13 = 127`).

## 4. Free Cartesian Product (`|N(R)| = 0`) vs. Coupled Relation (`|N(R)| > 0`) & PRCT Semidirect Defect `R = D - S`

Every two-observation system $x \mapsto (O_1(x), O_2(x))$ inside marginal grid $U(\mathfrak{R}) = I_1 \times I_2$ splits into attained joint pairs $A(\mathfrak{R})$ and impossible joint pairs $N(\mathfrak{R}) = U(\mathfrak{R}) \setminus A(\mathfrak{R})$, while stage composition $u \gg v$ tracks the operator defect $R = D - S$:

| Relational Regime | Defining Criterion | Canonical Verified Witness | Structural Meaning |
|---|---|---|---|
| **Free Cartesian Product** | $\lvert N(\mathfrak{R})\rvert = 0 \iff A(\mathfrak{R}) = I_1 \times I_2$ | `admission_joint_parameters` ($\lvert K\rvert = 4, 2 \times 2 = 4$); `epsilon` $\times$ `kappa` ($8 \times 16 = 128$) | Channels vary independently with zero cross-channel constraints |
| **Coupled Incidence Relation** | $\lvert N(\mathfrak{R})\rvert > 0 \iff A(\mathfrak{R}) \subsetneq I_1 \times I_2$ | `finite_return` ($\lvert K\rvert = 5$, $3 \times 3 = 9$, $\lvert N(\mathfrak{R})\rvert = 4$); `section_independent_calibration` ($\lvert N(\mathfrak{R})\rvert = 480$) | Shared physical/algebraic law forbids off-locus marginal combinations |
| **PRCT Defect `R = D - S`** | $R_{u \gg v} = R_v D_u + S_v R_u = D_v R_u + R_v S_u$ | Noncommuting $2 \times 2$ Duhamel zipper (`general_mathematics_continuum.py` Pillar 3) | Preserves interior excursion $S_v R_u \ne 0$ even when endpoint $R_{u \gg v} = 0$ |

## 5. Affine Centering Precedence (`880/1,023`), Constructive Joint Inverse (`m - m/gcd(m,b) + 1`) & Barycentric Eviction Return

Three cross-domain laws characterize `evaluation order` centering and `minimal interface` joint inversion on `R`:

1. **Affine Record Centering Before Multiplication (`evaluation order`)**: Given an affine-referenced record $R(x) = R_0(x) + \beta$ with ground datum $\beta$, centering FIRST and scaling NEXT yields $a(R(x) - \beta) = a R_0(x)$, whereas scaling before centering yields $a R(x) - \beta = a R_0(x) + (a - 1)\beta$ (commutator defect $(a - 1)\beta$, failing on **`880 / 1,023`** bounded non-zero test triples).
2. **Nonunit Source Circulation + Phase-Jump Constructive Joint Inverse**: For general $(m, b)$ with $g = \gcd(m, b) \ge 1$, nonunit source circulation $\mathcal{C}_{m,b}$ collapses $g$-periodic cosets while phase-jump step indicators $\mathcal{J}_{m,b}$ annihilate constant baselines; stacked together, $(\mathcal{C}_{m,b}, \mathcal{J}_{m,b})$ achieves exact joint rank:

   $$\mathrm{rank}(\mathcal{C}_{m,b};\, \mathcal{J}_{m,b}) = m - \frac{m}{\gcd(m, b)} + 1,$$

   proving why two individually singular operators invert constructively on their $m - m/g + 1$ joint quotient.
3. **Exact Rational Barycentric Eviction Return & 3-Body Rømer vs. $1/r^3$ Tidal Sieve**: Removing member $j$ (weight $b_j$, value $V_j$) from a pool of total weight $B = \sum_i b_i > b_j$ and mean $\mu = \frac{1}{B}\sum_i b_i V_i$ shifts the remaining barycenter by an exact rational return satisfying weighted zero-sum conservation:

   $$D_j = \frac{b_j}{B - b_j}(\mu - V_j), \qquad \sum_j (B - b_j) D_j = \sum_j b_j(\mu - V_j) = 0,$$

   while in hierarchical 3-body timing streams, projecting out the linear Rømer light-time null fiber FIRST isolates the genuine $1/r^3$ third-body tidal curvature residual NEXT without kinematic contamination.

## 6. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:finite_return`, $|K| = 5$)**: Evaluating Observation 1 at anchor `('return', 0, 0, 0)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 3$ states ($M(x) = 4$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -1$ across $[-3, -1]$):

$$U(x; a) + E(x; a) = 1 + 3 = 4 = M(x), \qquad \frac{1}{4} + \frac{3}{4} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `('return', 0, 0, 0)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 1, 1, 2)` (summing to `|K| = 5`) exhibits `U_min = 0 < U_max = 1` (mixed regular/singular rank-drop seam across `K`). Injective return steps already sit at `U = 0`, whereas modular wrap-around collisions (`U = 1` across `|N(R)| = 4` forbidden pairs) require the retained quotient step in Observation 2 to separate. Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`).
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: Neither observation alone determines the other; only their joint intersection $H(x; \{0\}) \cap H(x; \{1\})$ closes ambiguity. Out of `9` marginal output combinations, only `5` occur on valid states, leaving **`|N(R)| = 4` impossible joint pairs** (for instance `(0, 2), (1, 0)`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:finite_return` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 4$ inadmissible `(Obs 1, Obs 2)` pairs (`9 - 5 = 4`). Minimal cross-boundary interaction requires `1` bit(s) from Observation 2 ($\lceil \log_2(2) \rceil = 1$ across $U \in [0, 1]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:finite_return` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:finite_return`, Observation 1 fiber size reaches `|H(p)| <= 2` (with `U(x; a) = 1` here and `U <= 1` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:finite_return`).
- **Verified Equation Domains**:
  - **`interaction_constitution:finite_return`** (`|K| = 5`, attained output pairs `|A(R)| = 5`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 3 x 3 = 9`, **impossible joint pairs `|N(R)| = 4`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 2]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [4, 4]`, contrast `D in [-3, -1]`. Anchor `('return', 0, 0, 0)` -> `Obs 1 = 0`, `Obs 2 = 0` (`|H(p)|=2`, `E=3`, `|H(Omega)|=1`, `U=1`, `M=4`, `D=-1`).
  - **`magnetic:section_independent_calibration`** (`|K| = 32`, attained output pairs `|A(R)| = 32`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 16 x 32 = 512`, **impossible joint pairs `|N(R)| = 480`**): `|H(p)| in [2, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [1, 1]`, span `M in [31, 31]`, contrast `D in [-28, -28]`. Anchor `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` -> `Obs 1 = (2, -10/3, -4/3, -2, -4, 0, 21)`, `Obs 2 = ((1, -5/2, -1, -1, -2, 0, 21/2), (1, -5/6, -1/3, -1, -2, 0, 21/2))` (`|H(p)|=2`, `E=30`, `|H(Omega)|=1`, `U=1`, `M=31`, `D=-28`).
  - **`magnetic:nonlinear_feedforward_composes`** (`|K| = 30`, attained output pairs `|A(R)| = 30`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 20 x 11 = 220`, **impossible joint pairs `|N(R)| = 190`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 20]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [29, 29]`, contrast `D in [-28, -26]`. Anchor `('direct', -2, -2)` -> `Obs 1 = (-58, 186)`, `Obs 2 = ('direct',)` (`|H(p)|=2`, `E=28`, `|H(Omega)|=1`, `U=1`, `M=29`, `D=-26`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`FOUNDATIONAL-R`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 3` excluded (distinct from 7-bit complement `0x7F ^ 0x52 = 0x2D` = `'-'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 1` unresolved (`U in [0, 1]`, `U + E = 4 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 4$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 5 \hookrightarrow K'$; 12-bit vector `0xE7F` (`1024/4096` closures, key `A0_SINGLETON_JOINT`, `A2_EVEN_PARITY_INDEX`, `A5_MAJORITY_EXCLUDED`, `A9_CODEWORD_743_UNION`, `A10_MULTI_SCENE_ROLE`; all 12 specimen attributes active) |

## 7. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: remainder (`rem`), quotient-remainder pair (`divmod`), equivalence kernel (`Eq`), section (`s`), quotient (`q`), rank, squarefree radical (`rad`), rotation, reflection, operation residual
- **Typed Greek Operations**: `rho` (`(b*r) % m` and `(b*r) // m` on 112 triples), `Delta` (coboundary difference), `chi` ($\chi_m = 2\kappa_m - 1$), `Phi` & `phi` (unit stratification $\gcd(d,m)=1$)
- **Latin & Companion Roles**: [`LAT-R`](../FIELDS/01_RELATIONS/LAT_R_DOSSIER.md), [`OP-MINUS`](../OPERATORS/OP_02_MINUS_SUB_DIFF_DOSSIER.md) (7-bit complement `'R' ^ '-' = 0x7F` in `SHARED_733_CORE`), [`MOD`](../MOD/MOD_DOSSIER.md), [`FOUNDATIONAL-Q`](../Q/Q_DOSSIER.md), [`RESIDUAL`](../RESIDUAL/RESIDUAL_DOSSIER.md), [`UNDERSCORE`](../UNDERSCORE/UNDERSCORE_DOSSIER.md)
- **Verified Equation Domains**: `interaction_constitution:finite_return`, `magnetic:section_independent_calibration`, `magnetic:nonlinear_feedforward_composes`
- **Primary Integer & Combinatorial Invariants**: Squared triangular cube-sheet sums $\sum_{d,x,h} V(m; d, x, h) = (m(m-1)/2)^2 = \sum_{k=1}^{m-1} k^3$, Euclidean quotient staircase $\lfloor n/k \rfloor$, modular residue table $n \bmod k$, squarefree radical $\mathrm{rad}(n) = \prod_{p \mid n} p$
- **Complementary & Kernel Invariants**: Triangular root $m(m-1)/2$ of the cube-sheet sum, ceiling transition locus $\lceil m y / b \rceil$, reflected remainder $(k - 1) - (n \bmod k)$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('return', 0, 0, 0)` in `interaction_constitution:finite_return` ($|K| = 5$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 2$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:finite_return`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`FOUNDATIONAL-R`)**: What observable $O(\text{role}; x)$ and variation law does `FOUNDATIONAL-R` evaluate on `interaction_constitution:finite_return`, and how does its 7-bit mirror `0x7F ^ 0x52` differ from carrier exclusion?
4. **Free Product vs. Coupled Relation (`|N(R)|`) & `R = D - S`**: How does `|N(R)|` distinguish an independent Cartesian product from a coupled relation in `finite_return`, and how does `R = D - S` compose across two stages `u >> v`?
5. **Affine Centering Precedence (`880/1,023`) & Constructive Joint Rank (`m - m/gcd(m,b) + 1`)**: What defect arises when $R(x) = R_0(x) + \beta$ is scaled by $a$ before subtracting $\beta$, and what joint rank do nonunit circulation and phase-jump operators achieve?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ and $E(x; a) = |K| - |H(p)| = 5 - 2 = 3$, with $1 + 3 = 4 = M(x)$ (`1/4 + 3/4 = 1`).
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 9$ marginal grid combinations, $|A(R)| = 5$ occur, leaving **$|N(R)| = 4$** impossible joint output pairs.
- **Answer 3**: `FOUNDATIONAL-R` evaluates `O(R; x) = (O_1(x), O_2(x)) in A(R) = (I_1 x I_2) \ N(R); PRCT R = D - S` with variation law `'R' (0x52) ^ '-' (0x2D) == 0x7F; cocycle R_{u>>v} = R_v * D_u + S_v * R_u tracks non-commuting composition`. Its 7-bit ASCII mirror is `0x7F ^ 0x52 = 0x2D` (`45` = `'-'`, `82 + 45 = 127`, bit weight `3 + 4 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 3`) depends strictly on the declared domain $K$.
- **Answer 4**: When `|N(R)| = 0` (`A(R) = I_1 x I_2`, as in `admission_joint_parameters`), every marginal pair is realizable; in `finite_return` (`|K| = 5`, marginal grid `3 x 3 = 9`), `|N(R)| = 9 - 5 = 4 > 0` proves genuine cross-channel coupling. Under stage composition `u >> v`, `S_{u>>v} = S_v S_u`, `D_{u>>v} = D_v D_u`, and `R = D - S` obeys the exact Duhamel zipper `R_{u>>v} = R_v D_u + S_v R_u`.
- **Answer 5**: Scaling before centering yields $(a R(x) - \beta) - a(R(x) - \beta) = (a - 1)\beta \ne 0$ whenever $a \ne 1$ and $\beta \ne 0$ (failing on `880 / 1,023` non-zero bounded instances). Stacking nonunit source circulation with phase-jump step indicators intersects their kernels transversely to achieve exact joint rank $m - m/\gcd(m, b) + 1$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Q (Quotient)](../Q/Q_DOSSIER.md) · **[Foundational Core](../ALPHABET_DOSSIER_INDEX.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [RESIDUAL](../RESIDUAL/RESIDUAL_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
