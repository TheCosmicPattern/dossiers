# `FOUNDATIONAL-NOMINAL` (`NOMINAL`) — Equilibrium Form (`lhs - rhs = 0`) & Four-Direction Grid Invariance

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **Foundational Core** · ← [VINCULUM](../VINCULUM/VINCULUM_DOSSIER.md) \| [MOD (%)](../MOD/MOD_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: The 10th Foundational Dossier `NOMINAL` — Equilibrium Form (`lhs - rhs = 0`), Four-Direction Grid Invariance, Pointwise Zero Centered Sum & Global Reversal Cancellation

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`FOUNDATIONAL-NOMINAL`)**: Establishes four-direction grid balance (`OneObjectWindow(m, b)` across rows, columns, main diagonals $k - n = d$, and antidiagonals $n + k = s$), pointwise zero centered sum $\sum_{x=0}^{m-1}(m\Delta(m,b;x,d) - bd) = 0$, and reversal cancellation $\Delta(x, d) + \Delta(x+d, -d) = 0$, separating standing identities ($\mathrm{lhs} - \mathrm{rhs} = 0$) from step transitions ($x_{t+1} = T(x_t)$) (`section_independent_calibration`).
- **7-Bit Complement & Parity Geometry**: `0x4E` ('N') $\oplus \mathtt{0x7F} = \mathtt{0x31}$ ('1'; `78 + 49 = 127`, bit-weights `4 + 3 = 7`) — distinct from carrier exclusion ($E = 30$).
- **Concrete Picture (`FOUNDATIONAL-NOMINAL` on `section independent calibration`)**: Inside a scene, states step, carry, and transfer (Motion register); at the theorem boundary, a nominal equation states the standing relation `sum_{x=0}^{m-1} (m*Delta(x,d) - b*d) = 0` that holds at rest across every step `d` simultaneously.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`FOUNDATIONAL-NOMINAL`** | Reads net endpoint difference `s(2) - s(0)` without recording intermediate section shifts or reference datum `s(0)`. | Records leg increments `(s_1-s_0, s_2-s_1)` alongside net `s_2-s_0`; separates step-indexed trajectory updates from standing `lhs - rhs = 0` equilibrium identities while verifying 2D grid identities symmetrically across rows, columns, main diagonals, and antidiagonals. |

- **Minimal Executable Witness (`magnetic:section_independent_calibration`, $|K| = 32$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` retains $|H(p)| = 2$ compatible candidates (`1` reference state + **$U = 1$ unresolved aliases**) and leaves **$E = 30$ excluded states** ($U + E = 1 + 30 = 31 = M(x)$), with **$|N(R)| = 480$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 1$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "FOUNDATIONAL-NOMINAL"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` | `(2, -10/3, -4/3, -2, -4, 0, 21)` | `((1, -5/2, -1, -1, -2, 0, 21/2), (1, -5/6, -1/3, -1, -2, 0, 21/2))` | **Reference State** ($x \in H(\Omega; x)$) |
| `('calibrated-sections', 5, 2, -1, -2, (-2, -6, -6))` | `(2, -10/3, -4/3, -2, -4, 0, 21)` | `((2, -10/3, -4/3, -2, -4, 0, 21), (0, 0, 0, 0, 0, 0, 0))` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -8))` | `(3, -15/4, -3/2, -3, -6, 0, 63/2)` | `((1, -5/2, -1, -1, -2, 0, 21/2), (2, -5/4, -1/2, -2, -4, 0, 21))` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('calibrated-sections', 5, 2, -1, -2, (-4, -4, -6))` | `(1, -5/6, -1/3, -1, -2, 0, 21/2)` | `((0, 0, 0, 0, 0, 0, 0), (1, -5/6, -1/3, -1, -2, 0, 21/2))` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`FOUNDATIONAL-NOMINAL`) |
|---|---|
| **Identifier & Notation** | `FOUNDATIONAL-NOMINAL` (`NOMINAL`) — **Equilibrium Form (`lhs - rhs = 0`), Four-Direction Grid Invariance, Pointwise Zero Centered Sum** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x4E` (`78`, `0b1001110`, 4-bit codeword `1011`) $\leftrightarrow$ `0x31` (`49` = `'1'`; `78 + 49 = 127`, bit weight `4 + 3 = 7`) |
| **Verification Domain ($K$)** | `magnetic:section_independent_calibration` ($\lvert K \rvert = 32$, $\lvert H(p) \rvert \in [2, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(x, d, Delta(x, d)) across all steps d & Motion vs. Rest sentence register checks` \| **Evaluation**: `O(NOMINAL; d) = sum_{x=0}^{m-1} (m*Delta(m, b; x, d) - b*d) = 0 (standing criterion ... = 0)` \| **Difference**: `Separates inside-scene Motion (steps, carries, transfers) from across-scene Rest (standing ... = 0 invariants)` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | **Transition-vs.-Equilibrium Separation**: Distinguishes step-indexed transition trajectories $x_k \to x_{k+1}$ from standing conservation identities $\mathrm{lhs} - \mathrm{rhs} = 0$. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | **Equilibrium Identity Section (`lhs - rhs = 0`)**: States fixed-object invariants in zero-residual form paired with explicit step-indexed trajectory witnesses. |
| **Kernel Residual ($\ker(q; s)$)** | **Deconvolved Traversal-Order Choice**: Separates the 1D scan order (row, column, main diagonal, or antidiagonal) from the underlying 2D matrix relation. |
| **Annihilator ($C \cdot E = 0$) & Closure** | **Pointwise Centered Offset Null ($\forall d,\; \sum_{x=0}^{m-1}(m\,\Delta(m, b; x, d) - b d) = 0$)**: For any step $d$, the centered step difference sums to zero over the $m$ torus phases. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=1$, excluded $E=30$, $U+E=31$, forbidden joint pairs $\lvert N(R) \rvert = 480$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Identically zero centered step sum $\sum_x (m\Delta - bd) = 0$ and global reversal sum across all four grid directions, constant unit whole $1$ complementing `'N'`, Euclidean floor staircase $\lfloor bx/m \rfloor$, divisibility incidence $[k \mid n]$ \| **Complementary**: Local nonzero phase remainder $r(m, b; x) = (bx) \bmod m$ whose centered torus sum vanishes for every $d$, local binary step carry $c(m, b; x, d) \in \{0, 1\}$ \| `python3 methodologies/implicative_math_engine.py --lookup "FOUNDATIONAL-NOMINAL"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `N` (`U+004E` = 78 = `0x4E`, 7-bit `0b1001110`, `[7,4,3]` codeword `0x4C`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x4E = 0x31` = `'1'`); `O` (`U+004F` = 79 = `0x4F`, 7-bit `0b1001111`, `[7,4,3]` codeword `0x4B`, syndrome `3`, leader `0x04`, 7-bit complement `0x7F ^ 0x4F = 0x30` = `'0'`); `0` (`U+0030` = 48 = `0x30`, 7-bit `0b0110000`, `[7,4,3]` codeword `0x34`, syndrome `3`, leader `0x04`, 7-bit complement `0x7F ^ 0x30 = 0x4F` = `'O'`); `1` (`U+0031` = 49 = `0x31`, 7-bit `0b0110001`, `[7,4,3]` codeword `0x33`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x31 = 0x4E` = `'N'`)

### Domain & Projection Structure

- **Full Domain ($K$)**: Establishes **`NOMINAL`** (`FOUNDATIONAL-NOMINAL`, [`NOMINAL/NOMINAL_DOSSIER.md`](NOMINAL_DOSSIER.md)) uniting **Equilibrium Identity Form ($\mathrm{lhs} - \mathrm{rhs} = 0$)** with **Four-Direction Grid Invariance**: 
  1. **Step-Transition Map ($x_{t+1} = T(x_t)$) vs. Standing Equilibrium Relation ($\mathrm{lhs} - \mathrm{rhs} = 0$)**: Separates state-transition trajectories ($x \mapsto T(x)$ traced step-by-step across a scene) from invariant identities on fixed objects (masses $\mu$, offsets $C$, equivalence classes, semigroups, and matrices) expressed in conservation form $\mathrm{lhs} - \mathrm{rhs} = 0$. 
  2. **Both Pointwise Zero Centered Sum (Every Step $d$) AND Global Reversal Cancellation (All Steps $\{d\}$)**: In equilibrium form, the offset equations hold simultaneously in parallel at two levels: 
     - **Pointwise Zero Centered Sum for Every Individual Step $d$**:

       $$\begin{aligned} \sum_{h=0}^{m-1} \Omega(m; d, x, h) &= \sum_{h=0}^{m-1}\bigl(m\,V(m; d, x, h) - (d x + h) + \rho(m; d x, h)\bigr) = 0, \\ \sum_{x=0}^{m-1}\bigl(m\,\Delta(m, b; x, d) - b d\bigr) &= 0, \\ \sum_{h=1}^{m} \Gamma(m; u, v, h) &= \sum_{h=1}^{m}\bigl(\kappa(m; v, h) - \kappa(m; v, \sigma(m; u, h))\bigr) = 0, \\ \Delta(x, d) + \Delta(x+d, -d) &= \bigl(F(x+d) - F(x)\bigr) + \bigl(F(x) - F(x+d)\bigr) = 0. \end{aligned}$$

     - **Global Reversal Cancellation Across All Steps $\{d\}$ Simultaneously**:

       $$\begin{aligned} \sum_{j=1}^{m-1} \Xi(u, v, v + j) + \bigl(\rho(m; u, h) - \rho(m; v, h)\bigr) &= 0, \\ \sum_{j \in K} p_j = \sum_{j \in K} \sum_{k \in K} (z_j - z_k) &= 0, \\ \sum_{d=1}^{m-1} \sum_{x=0}^{m-1} \bigl(\Delta(m, b; x, d) + \Delta(m, b; (x+d)\bmod m, m-d)\bigr) &= 0. \end{aligned}$$

  3. **Time-Independent (Static) Offset Invariance Across All Four Parallel Grid Directions**: Scanning a 2D table $T(n, k) = \lfloor b n / m \rfloor + \lfloor b k / m \rfloor$ strictly along antidiagonals $n + k = s$ is a 1D traversal choice. Viewed symmetrically in parallel, the grid exhibits four co-equal directional families: 
     1. **Rows ($n = \text{const}$, varying $k$)**: $\Delta_{\mathrm{col}}(n, k; d) = q(m, b; k+d) - q(m, b; k)$ is independent of $n$; 
     2. **Columns ($k = \text{const}$, varying $n$)**: $\Delta_{\mathrm{row}}(n, k; d) = q(m, b; n+d) - q(m, b; n)$ is independent of $k$; 
     3. **Main Diagonals ($k - n = d = \text{const}$)**: For every step $d$, $\Delta(m, b; n, d) = q(m, b; n+d) - q(m, b; n) = q(m, b; d) + c(m, b; n, d) \in \{q(m, b; d), q(m, b; d) + 1\}$ takes at most 2 values (collapsing to 1 value when $m \mid b d$) and satisfies $\sum_{n=0}^{m-1}(m\,\Delta(m, b; n, d) - b d) = 0$; 
     4. **Antidiagonals ($n + k = s = \text{const}$)**: $\Sigma(m, b; n, s-n) = q(m, b; n) + q(m, b; s-n) = q(m, b; s) - c(m, b; n, s-n) \in \{q(m, b; s) - 1, q(m, b; s)\}$ is the reversal partner of the main-diagonal step difference, collapsing to 1 value when $b s \equiv -1 \pmod{m/\gcd(m, b)}$.
- **Forward Projection ($q : K \twoheadrightarrow I_p$)**: 1. **Transition-vs.-Equilibrium Separation**: Distinguishes step-indexed transition trajectories $x_k \to x_{k+1}$ from standing conservation identities $\mathrm{lhs} - \mathrm{rhs} = 0$. 2. **Pointwise & Global Offset Balance Quotient**: Evaluates both $\sum_{x=0}^{m-1}(m\,\Delta(m, b; x, d) - b d) = 0$ for each $d$ and $\sum_d (\Delta(x, d) + \Delta(x+d, -d)) = 0$ globally. 3. **Four-Direction Grid Projection**: Evaluates rows $n$, columns $k$, main diagonals $d = k - n$, and antidiagonals $s = n + k$ symmetrically without privileging $n + k = s$.
- **Right-Inverse Section ($s : I_p \hookrightarrow K$)**: 1. **Equilibrium Identity Section (`lhs - rhs = 0`)**: States fixed-object invariants in zero-residual form paired with explicit step-indexed trajectory witnesses. 2. **Zero-Origin Calibration Section ($s(0) = 0$ in `section_independent_calibration`)**: Anchors the reference set from which relative displacements $s(k) - s(0)$ stand in parallel.
- **Kernel Residual ($\ker(q; s)$)**: 1. **Deconvolved Traversal-Order Choice**: Separates the 1D scan order (row, column, main diagonal, or antidiagonal) from the underlying 2D matrix relation. 2. **Local Non-Integer Carry Coboundary $c(m, b; x, d) \in \{0, 1\}$**: Nonzero on $r(m, b; d)$ phases whenever $m \nmid b d$, summing to $r(m, b; d)$ so $m\sum_x \Delta(x, d) - m b d = 0$.

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

**Coupling Step Transitions With Standing Conservation Criteria**: Across the full torus grid, both pointwise zero centered sum (for every $d$) and global reversal cancellation (across all $\{d\}$) hold simultaneously in conservation form $\mathrm{lhs} - \mathrm{rhs} = 0$, paired cleanly with concrete step-by-step transition orbits ($W x_L - M x_0 - C = 0$).

### Co-Present Coordinates Across the Shared Scene

1. **Conservation Consistency Across Sibling Foundational Modules**: Aligns [`MOD`](../MOD/MOD_DOSSIER.md), `Q`, `R`, [`RESIDUAL`](../RESIDUAL/RESIDUAL_DOSSIER.md), [`UNDERSCORE`](../UNDERSCORE/UNDERSCORE_DOSSIER.md), `PRESENTATION`, [`OFFSET`](../OFFSET/OFFSET_DOSSIER.md), [`ORDER`](../ORDER/ORDER_DOSSIER.md), and [`VINCULUM`](../VINCULUM/VINCULUM_DOSSIER.md) on standing `lhs - rhs = 0` identities alongside concrete step witnesses. 2. **Removes Antidiagonal Enumeration Bias Across [`ORDER`](../ORDER/ORDER_DOSSIER.md), [`OFFSET`](../OFFSET/OFFSET_DOSSIER.md), and [`PRES-06-FIVE-MASKED-BIASES`](../PRESENTATION/PRES_06_FIVE_MASKED_BIASES_DECONVOLUTION_DOSSIER.md)**: Places constant-offset main diagonals $d = k - n$, rows $n$, columns $k$, and antidiagonals $s = n + k$ on equal mathematical footing.

### Involutions, Complements & Annihilators

**Main-Diagonal Step $\Delta(n, d) = q(n+d) - q(n)$ vs. Antidiagonal Sum $\Sigma(n, s-n) = q(n) + q(s-n)$**:

$$\Delta(m, b; n, d) = q(m, b; d) + c(m, b; n, d) \in \{q(d),\, q(d)+1\} \quad\text{alongside}\quad \Sigma(m, b; n, s-n) = q(m, b; s) - c(m, b; n, s-n) \in \{q(s)-1,\, q(s)\},$$

proving main diagonals and antidiagonals are exact $+c / -c$ carry duals of the same two-value law, while in 7-bit ASCII `'N' (78) ^ '1' (49) = 0x7F` and `'O' (79) ^ '0' (48) = 0x7F`.

## 4. Four-Direction Grid Balance & Step-vs.-Conservation Identities

For any positive integers $(m, b)$, the two-dimensional quotient array $T(n, k) = \lfloor b n / m \rfloor + \lfloor b k / m \rfloor$ satisfies exact balanced laws across all four directions simultaneously:

| Grid Direction | Index Relation | Local Two-Value Law | Exact Conservation Identity (`lhs - rhs = 0`) |
|---|---|---|---|
| **Row** | $n = \text{const}$, step $d$ in $k$ | $\Delta_{\mathrm{col}}(n, k; d) = q(m, b; k+d) - q(m, b; k)$ | Independent of $n$; $\sum_{k=0}^{m-1}(m\Delta_{\mathrm{col}} - bd) = 0$ |
| **Column** | $k = \text{const}$, step $d$ in $n$ | $\Delta_{\mathrm{row}}(n, k; d) = q(m, b; n+d) - q(m, b; n)$ | Independent of $k$; $\sum_{n=0}^{m-1}(m\Delta_{\mathrm{row}} - bd) = 0$ |
| **Main Diagonal** | $k - n = d = \text{const}$ | $\Delta(m, b; n, d) = q(m, b; d) + c(m, b; n, d) \in \{q(d), q(d)+1\}$ | $\sum_{n=0}^{m-1}(m\,\Delta(m, b; n, d) - b d) = 0$ |
| **Antidiagonal** | $n + k = s = \text{const}$ | $\Sigma(m, b; n, s-n) = q(m, b; s) - c(m, b; n, s-n) \in \{q(s)-1, q(s)\}$ | Exact $+c / -c$ carry dual of the main diagonal |

- **Step Transition vs. Equilibrium Identity**:
  - *Step transition*: Advancing phase $x \mapsto x + d$ crosses a carry boundary whenever $r(m, b; x) + r(m, b; d) \ge m$, yielding $\Delta(m, b; x, d) = q(m, b; d) + 1$.
  - *Equilibrium identity*: Summed over $\mathbb{Z}/m\mathbb{Z}$, the centered step discrepancy vanishes for every step $d$:

    $$\sum_{x=0}^{m-1} \bigl(m\,\Delta(m, b; x, d) - b d\bigr) = 0, \qquad \Delta(x, d) + \Delta(x+d, -d) = 0.$$

  - *Affine run conservation*: Along a parity run of length $L$ with $\mu = W - M > 0$, descent $v < u$ holds iff $C \notin \langle M, \mu \rangle$ and $C \notin \langle W, \mu \rangle$, with $(x_L - c) - \frac{M}{W}(x_0 - c) = 0$ at $c = C / (W - M)$.

### 4b. Why Nominal Equilibrium Is NOT Numerology (Three-Part Structural Proof)

Throughout the history of science, exact discrete regularities have been mistaken for numerology until their underlying symmetry group or conservation law was exposed (Balmer's 1885 spectral integers $\to$ $SO(4)$ hydrogen symmetry; Mendeleev's 1869 periodic gaps $\to$ $SO(3)$ shell representations; Gell-Mann's Eightfold Way $\to$ $SU(3)$ root lattices — in sharp contrast to Bode's Law, which fits one finite planetary table with ad-hoc knobs and breaks outside it). **Nominal equilibrium (`lhs - rhs = 0`) separates structural invariance from numerology on three falsifiable criteria:**

1. **Zero Free Parameters (Forced by Bijection / Involution):** On the centered discrete Dirichlet Green's kernel $T(s, r, h) = u(s, h) - u(s, (r - h) \bmod s)$ with $u(s, t) = t(s - t)$, the Period-complement involution $\tau_r(h) = (r - h) \bmod s$ negates every entry ($T(s, r, \tau_r(h)) = -T(s, r, h)$), forcing all odd row moments $\sum_{h=0}^{s-1} T(s, r, h)^{2k+1} = 0$ and forcing every omitted entry from the rest of its row: $T(s, r, h_0) = -\sum_{h \ne h_0} T(s, r, h)$. Likewise, $\operatorname{tr}(T_+(s)^{-1}) = 1$ holds for every $s \ge 2$ because $(I + J)L$ has diagonal $(3, 2, \dots, 2, 3)$ summing to $2s$.
2. **Parameter-Free Scaling Across All Carriers $(s, m, b, w)$:** Numerology collapses when a specimen number changes. Every nominal law here scales to arbitrary side $s \ge 1$, modulus $m \ge 1$, base $b \ge 1$, and bit-width $w \ge 1$. Even the 7-bit ASCII pairings (`'9:;<=>' <-> 'FEDCBA'`, `'_' ^ ' ' = 0x7F`, `'N' ^ '1' = 0x7F`) are not coincidence: they are the $w = 7$ Window-complement law $c + ((2^w - 1) \oplus c) = 2^w - 1$ acting on the 1963 ASCII committee's aligned 32-slot columns `0x20..0x3F` and `0x40..0x5F`.
3. **Explicit Failing Twins & Collective Balance Across All Ten Foundational Dossiers:** Every nominal law pairs with an explicit failing twin (e.g., setting $\lambda_- = 0$ on rectangular $M \ne N$ matrices injects $+0.02$ bias; dropping the zero-row-sum constraint on $T(s, r, h)$ leaves a 1-parameter affine family). Together, the ten foundational dossiers form **one balanced collective scene** inheriting from $(s, r, h)$ ($r + h = s\Phi + \rho$): [`MOD`](../MOD/MOD_DOSSIER.md) and [`Q`](../Q/Q_DOSSIER.md) split window and period across the [`VINCULUM`](../VINCULUM/VINCULUM_DOSSIER.md) hinge, [`UNDERSCORE`](../UNDERSCORE/UNDERSCORE_DOSSIER.md) addresses omitted slots, [`OFFSET`](../OFFSET/OFFSET_DOSSIER.md) transports relative pairs, [`ORDER`](../ORDER/ORDER_DOSSIER.md) tracks non-commuting steps, [`PRESENTATION`](../PRESENTATION/PRESENTATION_DOSSIER.md) strips traversal bias ($I - I^T = 0$), [`R`](../R/R_DOSSIER.md) and [`RESIDUAL`](../RESIDUAL/RESIDUAL_DOSSIER.md) hold the surviving balance of the rest's exclusions, and `NOMINAL` closes the whole at rest (`lhs - rhs = 0`).

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`magnetic:section_independent_calibration`, $|K| = 32$)**: Evaluating Observation 1 at anchor `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 30$ states ($M(x) = 31$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -28$ across $[-28, -28]$):

$$U(x; a) + E(x; a) = 1 + 30 = 31 = M(x), \qquad \frac{1}{31} + \frac{30}{31} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype III (`U_min > 0, |H(Omega)| = 1`) — Uniform Positive-Alias Fiber Bundle (No Singular Rank Seam)**: At anchor `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 1, 0, 30)` (summing to `|K| = 32`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor). Two-point calibration differences cancel uniform section shifts identically across every state (`U = 1` regular 2-sheet bundle across all `|K| = 32` profiles), closing to `|H(Omega)| = 1` once the basepoint section is recorded. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `512` marginal output combinations, only `32` occur on valid states, leaving **`|N(R)| = 480` impossible joint pairs** (for instance `((2, -10/3, -4/3, -2, -4, 0, 21), ((1, -5/2, -1, -1, -2, 0, 21/2), (2, -5/4, -1/2, -2, -4, 0, 21))), ((2, -10/3, -4/3, -2, -4, 0, 21), ((2, -10/3, -4/3, -2, -4, 0, 21), (1, -5/12, -1/6, -1, -2, 0, 21/2)))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `magnetic:section_independent_calibration` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 480$ inadmissible `(Obs 1, Obs 2)` pairs (`512 - 32 = 480`). Minimal cross-boundary interaction requires `1` bit(s) from Observation 2 ($\lceil \log_2(2) \rceil = 1$ across $U \in [1, 1]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `magnetic:section_independent_calibration` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `magnetic:section_independent_calibration`, Observation 1 fiber size reaches `|H(p)| <= 2` (with `U(x; a) = 1` here and `U <= 1` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `magnetic:section_independent_calibration`).
- **Verified Equation Domains**:
  - **`magnetic:section_independent_calibration`** (`|K| = 32`, attained output pairs `|A(R)| = 32`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 16 x 32 = 512`, **impossible joint pairs `|N(R)| = 480`**): `|H(p)| in [2, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [1, 1]`, span `M in [31, 31]`, contrast `D in [-28, -28]`. Anchor `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` -> `Obs 1 = (2, -10/3, -4/3, -2, -4, 0, 21)`, `Obs 2 = ((1, -5/2, -1, -1, -2, 0, 21/2), (1, -5/6, -1/3, -1, -2, 0, 21/2))` (`|H(p)|=2`, `E=30`, `|H(Omega)|=1`, `U=1`, `M=31`, `D=-28`).
  - **`interaction_constitution:linear_elimination`** (`|K| = 25`, attained output pairs `|A(R)| = 25`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 9 x 25 = 225`, **impossible joint pairs `|N(R)| = 200`**): `|H(p)| in [1, 5]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 4]`, span `M in [24, 24]`, contrast `D in [-23, -15]`. Anchor `(-2, 2)` -> `Obs 1 = 0`, `Obs 2 = (-2, 2)` (`|H(p)|=5`, `E=20`, `|H(Omega)|=1`, `U=4`, `M=24`, `D=-15`).
  - **`interaction_constitution:empty_source_not_zero`** (`|K| = 5`, attained output pairs `|A(R)| = 5`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 2 x 5 = 10`, **impossible joint pairs `|N(R)| = 5`**): `|H(p)| in [2, 3]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [1, 2]`, span `M in [4, 4]`, contrast `D in [-1, 1]`. Anchor `('real-square', -1)` -> `Obs 1 = False`, `Obs 2 = ('solutions', ())` (`|H(p)|=3`, `E=2`, `|H(Omega)|=1`, `U=2`, `M=4`, `D=1`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`FOUNDATIONAL-NOMINAL`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 30` excluded (distinct from 7-bit complement `0x7F ^ 0x4E = 0x31` = `'1'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 1` unresolved (`U in [1, 1]`, `U + E = 31 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 480$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 32 \hookrightarrow K'$; 12-bit vector `0xD7B` (`512/4096` closures, key `A1_PRINTABLE_MIRROR`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`, `A10_MULTI_SCENE_ROLE`, `A11_STAIRCASE_OR_SLICE_INVARIANT`; attribute `A2_EVEN_PARITY_INDEX` is `0` here and `1` at [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](../CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md)) |

## 6. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: `FOUNDATIONAL-NOMINAL`, [`FOUNDATIONAL-OFFSET`](../OFFSET/OFFSET_DOSSIER.md), [`FOUNDATIONAL-PRESENTATION`](../PRESENTATION/PRESENTATION_DOSSIER.md), [`FOUNDATIONAL-VINCULUM`](../VINCULUM/VINCULUM_DOSSIER.md), [`FOUNDATIONAL-ORDER`](../ORDER/ORDER_DOSSIER.md), [`PRES-06-FIVE-MASKED-BIASES`](../PRESENTATION/PRES_06_FIVE_MASKED_BIASES_DECONVOLUTION_DOSSIER.md)
- **Typed Greek Operations**: `Delta` ($\Delta(x, d) + \Delta(x+d, -d) = 0$ for every step $d$ and all steps $\{d\}$), `Gamma_overlap` ($\sum_{h=1}^m \Gamma(m; u, v, h) = 0$ for any $u, v$), `Xi` ($-\sum_{j \ne 0} \Xi(u, v, v+j) = \rho(m; u, h) - \rho(m; v, h)$), `Omega` ($\sum_{h=0}^{m-1} \Omega(m; d, x, h) = 0$)
- **Latin & Companion Roles**: [`LAT-N`](../FIELDS/02_LOGIC_AND_COMPOSITION/LAT_N_DOSSIER.md) (`'N' ^ '1' == 0x7F`), [`LAT-O`](../FIELDS/01_RELATIONS/LAT_O_DOSSIER.md) (`'O' ^ '0' == 0x7F`), [`DIGIT-0`](../NUMERALS/NUM_00_ZERO_VACUUM_APEX_AND_SEAM_DOSSIER.md) (`0`), [`DIGIT-1`](../NUMERALS/NUM_01_ONE_UNIT_ATOM_AND_CARRY_SEAM_DOSSIER.md) (`1`), [`FOUNDATIONAL-OFFSET`](../OFFSET/OFFSET_DOSSIER.md), [`FOUNDATIONAL-VINCULUM`](../VINCULUM/VINCULUM_DOSSIER.md), [`FOUNDATIONAL-PRESENTATION`](../PRESENTATION/PRESENTATION_DOSSIER.md), [`FOUNDATIONAL-ORDER`](../ORDER/ORDER_DOSSIER.md)
- **Verified Equation Domains**: `magnetic:section_independent_calibration`, `interaction_constitution:linear_elimination`, `interaction_constitution:empty_source_not_zero`
- **Primary Integer & Combinatorial Invariants**: Identically zero centered step sum $\sum_x (m\Delta - bd) = 0$ and global reversal sum across all four grid directions, constant unit whole $1$ complementing `'N'`, Euclidean floor staircase $\lfloor bx/m \rfloor$, divisibility incidence $[k \mid n]$
- **Complementary & Kernel Invariants**: Local nonzero phase remainder $r(m, b; x) = (bx) \bmod m$ whose centered torus sum vanishes for every $d$, local binary step carry $c(m, b; x, d) \in \{0, 1\}$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('calibrated-sections ...  (-2, -4, -6))` in `magnetic:section_independent_calibration` ($|K| = 32$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 2$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `magnetic:section_independent_calibration`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`FOUNDATIONAL-NOMINAL`)**: What observable $O(\text{role}; x)$ and variation law does `FOUNDATIONAL-NOMINAL` evaluate on `magnetic:section_independent_calibration`, and how does its 7-bit mirror `0x7F ^ 0x4E` differ from carrier exclusion?
4. **Four-Direction Grid Symmetry**: Why do main diagonals $k - n = d$ and antidiagonals $n + k = s$ of $T(n, k) = \lfloor bn/m\rfloor + \lfloor bk/m\rfloor$ satisfy exact $+c / -c$ dual two-value laws?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ and $E(x; a) = |K| - |H(p)| = 32 - 2 = 30$, with $1 + 30 = 31 = M(x)$ (`1/31 + 30/31 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 512$ marginal grid combinations, $|A(R)| = 32$ occur, leaving **$|N(R)| = 480$** impossible joint output pairs.
- **Answer 3**: `FOUNDATIONAL-NOMINAL` evaluates `O(NOMINAL; d) = sum_{x=0}^{m-1} (m*Delta(m, b; x, d) - b*d) = 0 (standing criterion ... = 0)` with variation law `Separates inside-scene Motion (steps, carries, transfers) from across-scene Rest (standing ... = 0 invariants)`. Its 7-bit ASCII mirror is `0x7F ^ 0x4E = 0x31` (`49` = `'1'`, `78 + 49 = 127`, bit weight `4 + 3 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 30`) depends strictly on the declared domain $K$.
- **Answer 4**: Because $q(n+d) - q(n) = q(d) + c(n, d)$ adds the binary carry $c(n, d) = \lfloor(r(n)+r(d))/m\rfloor \in \{0, 1\}$, whereas $q(n) + q(s-n) = q(s) - c(n, s-n)$ subtracts the same carry indicator, so summing $m\Delta(n, d) - bd$ over $n \in \{0..m-1\}$ vanishes identically for every $d$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [VINCULUM](../VINCULUM/VINCULUM_DOSSIER.md) · **[Foundational Core](../ALPHABET_DOSSIER_INDEX.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [MOD (%)](../MOD/MOD_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
