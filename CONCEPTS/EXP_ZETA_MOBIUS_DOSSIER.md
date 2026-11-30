# `CONCEPT-EXP-ZETA-MU` (`EXP / ZETA / MU`) — Exponential Flow, Poset Zeta Cumulation & Möbius Inversion Triad (exp, zeta, mu)

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Concepts & Continuum](README.md)** · ← [Pi & Products](PI_DOSSIER.md) \| [Fourier & Walsh](FOURIER_WALSH_TRIG_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: The Exponential, Poset Zeta Cumulation & Möbius Inversion Triad (`exp`, `zeta`, `mu`) — Propagators, Divisor Sums & Inclusion-Exclusion Sieves

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`CONCEPT-EXP-ZETA-MU`)**: Couples forward matrix propagators `exp(t*A)` and flat smooth barriers `exp(-1/t^2)` with poset accumulation `y = P*f` and exact Möbius inversion `f = P^{-1}*y` across divisive lattices (`regular_lift_counterexample`).
- **Misunderstanding Addressed**: People routinely assume a smooth function with zero Taylor series at `t = 0` must be identically zero, or assume forward exponential decay `exp(t*A)` preserves skew-symmetric circulation `J` without asymmetric derivative tomography.
- **Space Bridged**: Bridges flat non-analytic barriers (`exp(-1/t^2)` on `regular_lift_counterexample`), divisor-poset accumulation (`zeta`) and exact Möbius inversion (`mu`), and matrix propagator split `(Q, J)` into one unified inversion framework.
- **7-Bit Complement & Parity Geometry**: `0x65` ('e') $\oplus \mathtt{0x7F} = \mathtt{0x1A}$ (SUB; `101 + 26 = 127`, bit-weights `4 + 3 = 7`) — distinct from carrier exclusion ($E = 7$).
- **Concrete Picture (`CONCEPT-EXP-ZETA-MU` on `regular lift counterexample`)**: In `regular_lift_counterexample` (`|K| = 9`), `exp(-1/t^2)` has identically zero Taylor jet at `t = 0` and merges `+-t` off-origin (`U = 1`), while on finite divisibility posets `(N_+, |)`, `zeta` cumulates divisors and Möbius `mu` inverts `zeta` with zero series truncation.
  - **Reason:** Pairing `exp(-1/t^2)` with branch orientation `('unique', +-1)` separates symmetric `+-t` pairs (`U = 1 -> 0`), and `mu(n/d)` cancels over-counted divisors cleanly by nulling squareful quotients `p^2 | (n/d)`.
  - **Failing Twin:** Extrapolating from the `t = 0` Taylor jet predicts `0` for all `t != 0`, and truncating `zeta` inversion instead of applying exact `mu(n/d)` leaves divisor aliasing intact.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Arithmetic · Logic · Description) |
|---|---|---|
| **`CONCEPT-EXP-ZETA-MU`** | Extrapolates from local smooth derivatives across a flat singular locus where rank drops. | Pairs non-analytic flat transition boundaries (`exp(-1/t^2)`) with exact upper-triangular Möbius inversion on finite dependency posets. |

- **Minimal Executable Witness (`interaction_constitution:regular_lift_counterexample`, $|K| = 9$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `('lift', -4)` retains $|H(p)| = 2$ compatible candidates (`1` reference state + **$U = 1$ unresolved aliases**) and leaves **$E = 7$ excluded states** ($U + E = 1 + 7 = 8 = M(x)$), with **$|N(R)| = 6$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 1$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "CONCEPT-EXP-ZETA-MU"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('lift', -4)` | `('exp', -1/16)` | `('unique', -1)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('lift', 4)` | `('exp', -1/16)` | `('unique', 1)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('lift', -3)` | `('exp', -1/9)` | `('unique', -1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('lift', -2)` | `('exp', -1/4)` | `('unique', -1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`CONCEPT-EXP-ZETA-MU`) |
|---|---|
| **Identifier & Notation** | `CONCEPT-EXP-ZETA-MU` (`EXP / ZETA / MU`) — **Propagators, Divisor Sums & Inclusion-Exclusion Sieves** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x65` (`101`, `0b1100101`, 4-bit codeword `1100`) $\leftrightarrow$ `0x1A` (`26` = `0x1A (SUB)`; `101 + 26 = 127`, bit weight `4 + 3 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:regular_lift_counterexample` ($\lvert K \rvert = 9$, $\lvert H(p) \rvert \in [1, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('lift', -4)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `t in {-4..4} under exp(-1/t^2) in regular_lift_counterexample (\|K\| = 9) & divisor poset (N_+, \|) (zeta * mu = id)` \| **Evaluation**: `O(EXP_ZETA_MU; t, f) = (exp(-1/t^2), sum_{d\|n} f(d), sum_{d\|n} mu(n/d)*g(d))` \| **Difference**: `At t = 0 all Taylor derivatives of exp(-1/t^2) vanish ('all-real' lift); on (N_+, \|), mu(n/d) inverts zeta by nulling p^2 \| (n/d)` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | For `exp`: state $R(t) = \exp(t A) C$, or $\exp(-1/t^2)$ (`primary_reading` in `regular_lift_counterexample`). |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | For `zeta` ($P$) and `mu` ($P^{-1}$): mutual two-sided inverses ($P P^{-1} = P^{-1} P = I$ on any locally finite poset). |
| **Kernel Residual ($\ker(q; s)$)** | **For `exp(-1/t^2)` (`regular_lift_counterexample`)**: Sign $\mathrm{sgn}(t) \in \{-1, +1\}$ for $t \ne 0$, and at $t = 0$ all Taylor derivatives $\frac{d^k}{dt^k}\exp(-1/t^2)\big\rvert_{t=0} = 0$ vanish while the function is nonzero away from $0$. |
| **Annihilator ($C \cdot E = 0$) & Closure** | **Squareful Annihilation by $\mu(n)$**: $\mu(n) = 0$ vanishes on every integer $n$ divisible by a square $p^2$ ($\Omega(n) > \omega(n)$). \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (adjoin Obs 2 to set $U = 0$; aliases $U=1$, excluded $E=7$, $U+E=8$, forbidden joint pairs $\lvert N(R) \rvert = 6$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Arithmetic Möbius function $\mu(n) \in \{-1, 0, +1\}$, divisor-poset zeta matrix $P(d, n) = [d \mid n]$, Möbius inverse matrix $P^{-1}(d, n) = \mu(n/d)[d \mid n]$, Euler's constant $\mathrm{e} = \sum_{k \ge 0} 1/k!$ \| **Complementary**: Squareful integers $n$ ($p^2 \mid n$) where $\mu(n) = 0$, squarefree integers $n$ ($\Omega(n) = \omega(n)$) where $\mu(n) = (-1)^{\omega(n)} \ne 0$ \| `python3 methodologies/implicative_math_engine.py --lookup "CONCEPT-EXP-ZETA-MU"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `e` (`U+0065` = 101 = `0x65`, 7-bit `0b1100101`, `[7,4,3]` codeword `0x61`, syndrome `3`, leader `0x04`, 7-bit complement `0x7F ^ 0x65 = 0x1A` = `0x1A (SUB)`); `ζ` (`U+03B6` = 950 = `0x3B6`, 7-bit `0b0110110`, `[7,4,3]` codeword `0x34`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x36 = 0x49` = `'I'`); `μ` (`U+03BC` = 956 = `0x3BC`, 7-bit `0b0111100`, `[7,4,3]` codeword `0x34`, syndrome `4`, leader `0x08`, 7-bit complement `0x7F ^ 0x3C = 0x43` = `'C'`)

### Domain & Projection Structure

- **Full Domain ($K$)**:
  1. **Continuous & Matrix Exponential Flow (`regular_lift_counterexample`, $|K|=9$)**: State propagators $R(t) = \exp(t A) C$ generated by $A$, and the flat non-analytic function $\exp(-1/t^2)$ on $t \in \{-4..4\}$; 
  2. **Divisor & Subset Poset Zeta Cumulation (`greek_operation_rows('zeta')`, $|K(\mathrm{op})|=16$)**: Upper-triangular cumulation $y(n) = (P f)(n) = \sum_{d \mid n} f(d)$ across $n \in \{1..16\}$ (`primary_reading` $\sum_{d \mid n} \varphi(d) = n$, `further_reading` $((d, \varphi(d)))_{d \mid n}$, $|N(\mathfrak R)| = 240$); 
  3. **Möbius Inversion (`greek_operation_rows('mu')`, $|K(\mathrm{op})|=16$)**: Exact inverse matrix $P^{-1}(d, n) = \mu(n/d)[d \mid n]$ recovering $f(n) = \sum_{d \mid n} \mu(n/d)\,y(d)$ across $n \in \{1..16\}$ (`primary_reading` $\sum_{d \mid n} \mu(n/d) d = \varphi(n)$ with $|H(p)| \in [1, 4], U(x; J) \in [0, 3]$, `further_reading` $((d, \mu(n/d)))_{d \mid n}$ with $|H(\Omega)| = 1$).
- **Forward Projection ($q : K \twoheadrightarrow I_p$)**: 1. For `exp`: state $R(t) = \exp(t A) C$, or $\exp(-1/t^2)$ (`primary_reading` in `regular_lift_counterexample`). 2. For `zeta`: cumulative divisor sum $y(n) = \sum_{d \mid n} f(d)$ ($\sum_{d \mid n} \varphi(d) = n$ in `greek_operation_rows('zeta')`). 3. For `mu`: Möbius-inverted totient $\sum_{d \mid n} \mu(n/d) d = \varphi(n)$ (`primary_reading` in `greek_operation_rows('mu')`) and squarefree parity sign $\mu(n) \in \{-1, 0, +1\}$.
- **Right-Inverse Section ($s : I_p \hookrightarrow K$)**: 1. For `zeta` ($P$) and `mu` ($P^{-1}$): mutual two-sided inverses ($P P^{-1} = P^{-1} P = I$ on any locally finite poset). 2. For `exp`: `log` ([`CONCEPT-LOG`](LOG_DOSSIER.md)) on the positive branch, or generator extraction $A = \dot{R}(0) C^{-1}$.
- **Kernel Residual ($\ker(q; s)$)**: 1. **For `exp(-1/t^2)` (`regular_lift_counterexample`)**: Sign $\mathrm{sgn}(t) \in \{-1, +1\}$ for $t \ne 0$, and at $t = 0$ all Taylor derivatives $\frac{d^k}{dt^k}\exp(-1/t^2)\big|_{t=0} = 0$ vanish while the function is nonzero away from $0$. 2. **For `greek_operation_rows('mu')` ($|K(\mathrm{op})|=16$)**: Observation 1 $\varphi(n) = \sum_{d \mid n} \mu(n/d) d$ equates totient-matched integers ($|H(p)| \in [1, 4], U(x; J) \in [0, 3]$) until Observation 2 $((d, \mu(n/d)))_{d \mid n}$ resolves all 16 rows ($|H(\Omega)| = 1$), while raw $\mu(n) \in \{-1, 0, +1\}$ partitions $\{1..16\}$ into 6 primes ($-1$), 5 even-weight squarefree integers (`1, 6, 10, 14, 15`, $+1$), and 5 squareful integers (`4, 8, 9, 12, 16`, $0$).

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

1. **Möbius Isolation of Primitive Contributions**: In a divisor poset, $y(n) = \sum_{d \mid n} f(d)$ (`zeta`) aggregates primitive terms $f(n)$ with proper divisor terms $\sum_{d \mid n, d < n} f(d)$. Möbius inversion $f(n) = \sum_{d \mid n} \mu(n/d) y(d)$ subtracts over-counted sub-divisors using $(-1)^{\omega(n/d)}$ on squarefree quotients while vanishing on squareful quotients. 
  2. **Symmetric vs. Skew Parts of Exponential Propagators**: Along $R(t) = \exp(t A) C$, $\frac{d}{dt}(R^T R) = R^T (A^T + A) R = -R^T Q R$ sees only symmetric dissipation $Q = -(A^T + A)$ and annihilates skew circulation $J = (A - A^T)/2$, which requires the asymmetric derivative $S = \dot{R}(0) R(0)^T = A (C C^T)$.

### Co-Present Coordinates Across the Shared Scene

In `greek_operation_rows('zeta')` ($|K(\mathrm{op})|=16$) and `greek_operation_rows('mu')` ($|K(\mathrm{op})|=16$), `further_reading` records the explicit divisor-by-divisor tuples $((d, \varphi(d)))_{d \mid n}$ and $((d, \mu(n/d)))_{d \mid n}$ co-present with `tau` ($|\mathrm{divisors}(n)|$), `omega`, and `Phi`.

### Involutions, Complements & Annihilators

**Zero-Sum Orthogonality of $\mu$ and $\zeta$**: For every integer $n > 1$, the divisor sum of $\mu(d)$ vanishes identically:

$$\sum_{d \mid n} \mu(d) = [n == 1] = \begin{cases} 1 & n = 1, \\ 0 & n > 1, \end{cases}$$

since among the $2^{\omega(n)}$ squarefree divisors of $n$, exactly half ($2^{\omega(n)-1}$) carry $\mu = +1$ and half carry $\mu = -1$.

## 4. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:regular_lift_counterexample`, $|K| = 9$)**: Evaluating Observation 1 at anchor `('lift', -4)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 7$ states ($M(x) = 8$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -5$ across $[-7, -5]$):

$$U(x; a) + E(x; a) = 1 + 7 = 8 = M(x), \qquad \frac{1}{8} + \frac{7}{8} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `('lift', -4)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 1, 3, 4)` (summing to `|K| = 9`) exhibits `U_min = 0 < U_max = 1` (mixed regular/singular rank-drop seam across `K`). Away from the origin (`t != 0`) the trajectory is injective (`U = 0`), whereas at the flat seam `t = 0` (`exp(-1/t^2)` vs `0`) value and all Taylor derivatives agree (`U = 1`) until global branch identity is adjoined. Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`).
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: Neither observation alone determines the other; only their joint intersection $H(x; \{0\}) \cap H(x; \{1\})$ closes ambiguity. Out of `15` marginal output combinations, only `9` occur on valid states, leaving **`|N(R)| = 6` impossible joint pairs** (for instance `(('exp', -1/16), ('all-real',)), (0, ('unique', -1))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:regular_lift_counterexample` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 6$ inadmissible `(Obs 1, Obs 2)` pairs (`15 - 9 = 6`). Minimal cross-boundary interaction requires `1` bit(s) from Observation 2 ($\lceil \log_2(2) \rceil = 1$ across $U \in [0, 1]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:regular_lift_counterexample` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:regular_lift_counterexample`, Observation 1 fiber size reaches `|H(p)| <= 2` (with `U(x; a) = 1` here and `U <= 1` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:regular_lift_counterexample`).
- **Verified Equation Domains**:
  - **`interaction_constitution:regular_lift_counterexample`** (`|K| = 9`, attained output pairs `|A(R)| = 9`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 5 x 3 = 15`, **impossible joint pairs `|N(R)| = 6`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 4]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [8, 8]`, contrast `D in [-7, -5]`. Anchor `('lift', -4)` -> `Obs 1 = ('exp', -1/16)`, `Obs 2 = ('unique', -1)` (`|H(p)|=2`, `E=7`, `|H(Omega)|=1`, `U=1`, `M=8`, `D=-5`).
  - **`interaction_constitution:dependent_constants`** (`|K| = 16`, attained output pairs `|A(R)| = 16`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 2 x 16 = 32`, **impossible joint pairs `|N(R)| = 16`**): `|H(p)| in [8, 8]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [7, 7]`, span `M in [15, 15]`, contrast `D in [0, 0]`. Anchor `(1/137, 1, 1, 1)` -> `Obs 1 = 1`, `Obs 2 = (1/137, 2/137, 137/2)` (`|H(p)|=8`, `E=8`, `|H(Omega)|=1`, `U=7`, `M=15`, `D=0`).
  - **`interaction_constitution:alphabet_encoding_return`** (`|K| = 117`, attained output pairs `|A(R)| = 117`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 67 x 117 = 7839`, **impossible joint pairs `|N(R)| = 7722`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [116, 116]`, contrast `D in [-115, -113]`. Anchor `('e', 101)` -> `Obs 1 = ('case-family', 'Latin', 'E')`, `Obs 2 = (('LAT-E', 'Excluded Horizon, Elementary Charge & Euler Base'), ('Latin', 'lower', 'E'), ('discrete-codepoint', 101))` (`|H(p)|=2`, `E=115`, `|H(Omega)|=1`, `U=1`, `M=116`, `D=-113`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`CONCEPT-EXP-ZETA-MU`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 7` excluded (distinct from 7-bit complement `0x7F ^ 0x65 = 0x1A` = `0x1A (SUB)`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 1` unresolved (`U in [0, 1]`, `U + E = 8 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 6$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 9 \hookrightarrow K'$; 12-bit vector `0x47D` (`128/4096` closures, key `A0_SINGLETON_JOINT`, `A2_EVEN_PARITY_INDEX`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A10_MULTI_SCENE_ROLE`; attribute `A1_PRINTABLE_MIRROR` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 5. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`CONCEPTS/00_SCENE_AND_INDEX_ATLAS.md`](00_SCENE_AND_INDEX_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: matrix/scalar exponential (`exp`), poset zeta cumulation (`y = P f`), Möbius inversion (`f = P^{-1} y`), arithmetic Möbius function `mu(n)`
- **Typed Greek Operations**: `zeta` (`greek_operation_rows('zeta')`, $|K(\mathrm{op})|=16$), `mu` (`greek_operation_rows('mu')`, $|K(\mathrm{op})|=16$), `tau`, `phi`, `Phi`, `omega`
- **Latin & Companion Roles**: [`GR-zeta`](../FIELDS/03_ARITHMETIC/GR_06_ZETA_DOSSIER.md), [`GR-mu`](../FIELDS/03_ARITHMETIC/GR_12_MU_DOSSIER.md), [`LAT-E`](../FIELDS/08_PHYSICS/LAT_E_DOSSIER.md) (`exp`), [`LAT-Z`](../FIELDS/08_PHYSICS/LAT_Z_DOSSIER.md) (`zeta`), [`LAT-M`](../FIELDS/05_NOTATION/LAT_M_DOSSIER.md) (`mu`)
- **Verified Equation Domains**: `interaction_constitution:regular_lift_counterexample`, `interaction_constitution:dependent_constants`, `interaction_constitution:alphabet_encoding_return`
- **Primary Integer & Combinatorial Invariants**: Arithmetic Möbius function $\mu(n) \in \{-1, 0, +1\}$, divisor-poset zeta matrix $P(d, n) = [d \mid n]$, Möbius inverse matrix $P^{-1}(d, n) = \mu(n/d)[d \mid n]$, Euler's constant $\mathrm{e} = \sum_{k \ge 0} 1/k!$
- **Complementary & Kernel Invariants**: Squareful integers $n$ ($p^2 \mid n$) where $\mu(n) = 0$, squarefree integers $n$ ($\Omega(n) = \omega(n)$) where $\mu(n) = (-1)^{\omega(n)} \ne 0$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('lift', -4)` in `interaction_constitution:regular_lift_counterexample` ($|K| = 9$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 2$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:regular_lift_counterexample`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`CONCEPT-EXP-ZETA-MU`)**: What observable $O(\text{role}; x)$ and variation law does `CONCEPT-EXP-ZETA-MU` evaluate on `interaction_constitution:regular_lift_counterexample`, and how does its 7-bit mirror `0x7F ^ 0x65` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ and $E(x; a) = |K| - |H(p)| = 9 - 2 = 7$, with $1 + 7 = 8 = M(x)$ (`1/8 + 7/8 = 1`).
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 15$ marginal grid combinations, $|A(R)| = 9$ occur, leaving **$|N(R)| = 6$** impossible joint output pairs.
- **Answer 3**: `CONCEPT-EXP-ZETA-MU` evaluates `O(EXP_ZETA_MU; t, f) = (exp(-1/t^2), sum_{d|n} f(d), sum_{d|n} mu(n/d)*g(d))` with variation law `At t = 0 all Taylor derivatives of exp(-1/t^2) vanish ('all-real' lift); on (N_+, |), mu(n/d) inverts zeta by nulling p^2 | (n/d)`. Its 7-bit ASCII mirror is `0x7F ^ 0x65 = 0x1A` (`26` = `0x1A (SUB)`, `101 + 26 = 127`, bit weight `4 + 3 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 7`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Pi & Products](PI_DOSSIER.md) · **[Concepts & Continuum](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [Fourier & Walsh](FOURIER_WALSH_TRIG_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
