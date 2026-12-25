# `FOUNDATIONAL-OFFSET` (`OFFSET`) — Affine Run Levers, Complement-Transfer, Horizon Bit & Scope Re-Centering

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **Foundational Core** · ← [PRESENTATION](../PRESENTATION/PRESENTATION_DOSSIER.md) \| [ORDER](../ORDER/ORDER_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: The 7th Foundational Dossier `OFFSET` — Second-Order Step Difference $\Xi(u,v,w)$, Discrete Pair-Relation Set $R_{\mathrm{set}}(m,b)$, Step-Reversal Symmetry $\tau(x,d)=(x+d,-d)$, Idempotent Representation Reduction ($P \circ P = P$) & Zero-Sum Phase Balance

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`FOUNDATIONAL-OFFSET`)**: Unites step-reversal cancellation `Delta(x, d) + Delta(x+d, -d) = 0` (`'O' ^ '0' = 0x7F`), 7-row complement duality (`Z - C = mu`, `Delta + Delta_bar = mu`), horizon-bit alias selection `3^k Delta == mu*delta - C (mod 2*mu)`, `bits(u) ^ r ^ delta_word = 0`, and `10 -> 01` exchange translations on `Z/2^m x Z/3^k` (`section_independent_calibration`).
- **7-Bit Complement & Parity Geometry**: `0x4F` ('O') $\oplus \mathtt{0x7F} = \mathtt{0x30}$ ('0'; `79 + 48 = 127`, bit-weights `5 + 2 = 7`) — distinct from carrier exclusion ($E = 30$).
- **Concrete Picture (`FOUNDATIONAL-OFFSET` on `section independent calibration`)**: Stepping by `+d` and reversing `-d` cancels centered slope discrepancy to `0` (`Delta + (-Delta) = 0`), while across all `2^L` binary parity runs of length `L`, lever masses `mu = 2^L - 3^k` sum to `0` (`4^L - 4^L = 0`) with pure positive torque `L * 4^(L-1)`.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Arithmetic · Logic · Description) |
|---|---|---|
| **`FOUNDATIONAL-OFFSET`** | Reads net endpoint difference `s(2) - s(0)` without recording intermediate section shifts or reference datum `s(0)`. | Establishes shift-gauge invariance, division-free remainder recovery via `Xi(u, v, w)`, and exact carry/horizon-bit accounting across multi-scale affine runs. |

- **Minimal Executable Witness (`magnetic:section_independent_calibration`, $|K| = 32$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` retains $|H(p)| = 2$ compatible candidates (`1` reference state + **$U = 1$ unresolved aliases**) and leaves **$E = 30$ excluded states** ($U + E = 1 + 30 = 31 = M(x)$), with **$|N(R)| = 480$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 1$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "FOUNDATIONAL-OFFSET"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` | `(2, -10/3, -4/3, -2, -4, 0, 21)` | `((1, -5/2, -1, -1, -2, 0, 21/2), (1, -5/6, -1/3, -1, -2, 0, 21/2))` | **Reference State** ($x \in H(\Omega; x)$) |
| `('calibrated-sections', 5, 2, -1, -2, (-2, -6, -6))` | `(2, -10/3, -4/3, -2, -4, 0, 21)` | `((2, -10/3, -4/3, -2, -4, 0, 21), (0, 0, 0, 0, 0, 0, 0))` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -8))` | `(3, -15/4, -3/2, -3, -6, 0, 63/2)` | `((1, -5/2, -1, -1, -2, 0, 21/2), (2, -5/4, -1/2, -2, -4, 0, 21))` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('calibrated-sections', 5, 2, -1, -2, (-4, -4, -6))` | `(1, -5/6, -1/3, -1, -2, 0, 21/2)` | `((0, 0, 0, 0, 0, 0, 0), (1, -5/6, -1/3, -1, -2, 0, 21/2))` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`FOUNDATIONAL-OFFSET`) |
|---|---|
| **Identifier & Notation** | `FOUNDATIONAL-OFFSET` (`OFFSET`) — **Second-Order Step Difference $\Xi(u,v,w)$, Discrete Pair-Relation Set $R_{\mathrm{set}}(m,b)$** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x4F` (`79`, `0b1001111`, 4-bit codeword `0111`) $\leftrightarrow$ `0x30` (`48` = `'0'`; `79 + 48 = 127`, bit weight `5 + 2 = 7`) |
| **Verification Domain ($K$)** | `magnetic:section_independent_calibration` ($\lvert K \rvert = 32$, $\lvert H(p) \rvert \in [2, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(x, d, Sigma(x,d), Delta(x,d)) & affine run lever (W, M, C, mu = W - M, c = C/mu)` \| **Evaluation**: `O(OFFSET; x, d) = (g(x+d) + g(x), g(x+d) - g(x)); run dilation x_L - c = (M/W)*(x_0 - c)` \| **Difference**: `Step reversal (x, d) -> (x+d, -d) sends (Sigma, Delta) -> (Sigma, -Delta); couple sum_{v in {0,1}^L} mu(v) = 0` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | **Discrete Pair-Relation Quotient**: Maps $(x, d) \in \{0..m-1\} \times \{1..m-1\}$ to $(x, d, \Sigma(m, b; x, d), \Delta(m, b; x, d))$ where $\Sigma = q(m, b; x) + q(m, b; x+d)$ and $\Delta = q(m, b; x+d) - q(m, b; x)$. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | **Zero-Origin Calibration Section ($s(0) = 0$)**: Anchors relative offsets $\Delta(s(0), s(k)) = s(k) - s(0)$ in `section_independent_calibration` and `grounded_harmonic_offset`. |
| **Kernel Residual ($\ker(q; s)$)** | **For a Single First-Order Offset $\Delta(s(0), s(2))$**: The intermediate waypoint $s(1)$ in $\Delta(s(0), s(2)) = \Delta(s(0), s(1)) + \Delta(s(1), s(2))$ (`section_independent_calibration`, $\lvert K\rvert=32$, where $\lvert H(p)\rvert = 2, U(x; J) = 1$ resolves to singletons $\lvert H(\Omega)\rvert = 1, U(x; J) = 0$ upon adjoining $(\Delta(s(0), s(1)), \Delta(s(1), s(2)))$). |
| **Annihilator ($C \cdot E = 0$) & Closure** | **Step-Reversal Antisymmetric Cancellation (`Delta(x, d) + Delta(x+d, -d) = 0`)**: Summing forward and reverse steps under $\tau(x, d) = (x+d, -d)$ cancels $\Delta$ identically and isolates $2\,\Sigma(x, d)$. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (joint agreement has $U = 0$; aliases $U=1$, excluded $E=30$, $U+E=31$, forbidden joint pairs $\lvert N(R) \rvert = 480$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Scaled Euclidean quotient staircase $q(m, b; x) = \lfloor b x / m \rfloor$, first-difference divisibility indicator $D(n, k) = q(k, 1; n) - q(k, 1; n-1) = [k \mid n]$, binary step-carry cocycle $c(m, b; x, d) \in \{0, 1\}$, signed suffix-prefix balance sequence $a(n) = D(\nu; h)$ \| **Complementary**: Identically zero centered phase/step sum $\sum_x (m\Delta - bd) = 0$ and zero linear slope in $\Xi(u, v, w)$, remainder difference $\rho(m; u, h) - \rho(m; v, h)$ recovered via $-\sum_{j \ne 0} \Xi(u, v, v+j)$ \| `python3 methodologies/implicative_math_engine.py --lookup "FOUNDATIONAL-OFFSET"` |

An additive quotient with a section gives [exact residual reconstruction](../RESIDUAL/RESIDUAL_DOSSIER.md); a split exact sequence additionally requires an additive section.

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `O` (`U+004F` = 79 = `0x4F`, 7-bit `0b1001111`, `[7,4,3]` codeword `0x4B`, syndrome `3`, leader `0x04`, 7-bit complement `0x7F ^ 0x4F = 0x30` = `'0'`); `Δ` (`U+0394` = 916 = `0x394`, 7-bit `0b0010100`, `[7,4,3]` codeword `0x34`, syndrome `6`, leader `0x20`, 7-bit complement `0x7F ^ 0x14 = 0x6B` = `'k'`); `Ξ` (`U+039E` = 926 = `0x39E`, 7-bit `0b0011110`, `[7,4,3]` codeword `0x1E`, syndrome `0`, leader `0x00`, 7-bit complement `0x7F ^ 0x1E = 0x61` = `'a'`); `0` (`U+0030` = 48 = `0x30`, 7-bit `0b0110000`, `[7,4,3]` codeword `0x34`, syndrome `3`, leader `0x04`, 7-bit complement `0x7F ^ 0x30 = 0x4F` = `'O'`)

### Domain & Projection Structure

- **Full Domain ($K$)**: Establishes **`OFFSET`** (`FOUNDATIONAL-OFFSET`, [`OFFSET/OFFSET_DOSSIER.md`](OFFSET_DOSSIER.md)) as the **7th Foundational Pillar**, uniting six exact laws: 
  1. **Full Discrete Pair-Relation Set $R_{\mathrm{set}}(m, b)$ & Second-Order Step/Parallelogram Difference $\Xi(u, v, w)$**: A single translation $x \mapsto x + d$ shifts the origin without closing a relation; evaluating relative shifts $(x, x+d)$ across base $x \in \{0..m-1\}$ and nonzero step $d \in \{1..m-1\}$ generates the full discrete pair-relation set:

     $$R_{\mathrm{set}}(m, b) = \Bigl\{\bigl(x,\; d,\; \Sigma(m, b; x, d),\; \Delta(m, b; x, d)\bigr) : x \in \{0..m-1\},\; d \in \{1..m-1\}\Bigr\},$$

     where $\Sigma(m, b; x, d) = q(m, b; x) + q(m, b; x+d)$ and $\Delta(m, b; x, d) = q(m, b; x+d) - q(m, b; x) = q(m, b; d) + c(m, b; x, d)$. Across three calibration sections $(s(0), s(1), s(2))$ in `section_independent_calibration`, $\Delta(s(0), s(2)) = \Delta(s(0), s(1)) + \Delta(s(1), s(2))$ cancels $s(1)$, while the 4-point **second-order step/parallelogram difference**:

     $$\Xi(u, v, w) = \bigl(F(u) - F(v)\bigr) - \bigl(F(u - v + w) - F(w)\bigr) \in \{-1, 0, +1\}$$

     cancels linear drift identically and recovers exact remainder differences without division or `mod`:

     $$-\sum_{j \in (\mathbb{Z}/m\mathbb{Z})\setminus\{0\}} \Xi(u, v, v + j) = \rho(m; u, h) - \rho(m; v, h).$$

  2. **Step-Reversal Symmetry $\tau(x, d) = (x+d, -d)$**: Under the involution $\tau(x, d) = (x + d, -d)$ ($\tau \circ \tau = \mathrm{id}$), the symmetric sum is invariant ($\Sigma(x+d, -d) = \Sigma(x, d)$) while the antisymmetric difference negates ($\Delta(x+d, -d) = -\Delta(x, d)$), yielding exact cancellation $\Delta(x, d) + \Delta(x+d, -d) = 0$ (and $\Delta(m, b; x, m-d) + \Delta(m, b; x+m-d, d) = b$ on the cyclic window). 
  3. **Idempotent Representation Reduction ($D(J; P) = \varnothing \implies P \circ P = P$)**: Whenever a representation layer $P$ adds zero distinguishing power relative to $J$ ($D(J; P) = \varnothing$, so $E(J \cup \{P\}) = E(J)$), it satisfies the idempotent reduction $P \circ P = P$ and collapses redundant presentation wrappers without changing any implication $J \Longrightarrow q$. 
  4. **Zero-Sum Centered Phase Balance on Non-Integer Rational Slopes ($bd/m \notin \mathbb{Z}$)**: Whenever the rational slope $p(m, b; d) = b d / m = q(m, b; d) + r(m, b; d)/m \notin \mathbb{Z}$ ($m \nmid b d$) is non-integer, floor quantization produces local carry steps $c(m, b; x, d) \in \{0, 1\}$ and phase discrepancies $\Omega(m; d, x, h) = m V(m; d, x, h) - d x$, yet their centered phase and step sums cancel identically to zero:

     $$\sum_{h=0}^{m-1} \Omega(m; d, x, h) = 0, \qquad \sum_{x=0}^{m-1}\bigl(m\,\Delta(m, b; x, d) - b d\bigr) = 0, \qquad U(x; A) = 0, \qquad I - I^T = 0,$$

     paired in 7-bit ASCII via **`'O'` (`0x4F = 79`) $\oplus$ `'0'` (`0x30 = 48`) $= \mathtt{0x7F}$ (`127`)**.
  5. **Operational Transform Intertwining & Static Parallel Grid Invariance**: Given carrier $K$, reading $O(J; -)$, and transform $T : K \to K'$, an induced map $\widehat{T} : O(J; K) \to O(J'; K')$ exists if and only if the operation residual vanishes:

     $$R(T, O; x) := O(J'; T(x)) - \widehat{T}\bigl(O(J; x)\bigr) = 0 \iff \mathrm{Eq}(O, J) \subseteq \mathrm{Eq}(O(J'; -) \circ T) \iff D(J; O(J'; -) \circ T) = \varnothing.$$

     When $D(J; O(J'; -) \circ T) \ne \varnothing$, the nonzero residual identifies the missing fiber coordinate $J' \setminus J$. In static form (free of traversal-order artifacts), pointwise centered zero sum holds for every step $d$ and global reversal cancellation holds across all steps $\{d\}$ across all four grid directions (rows, columns, main diagonals, antidiagonals).
  6. **Seven-Row Complement Balance ($Z - C = \mu$), Horizon-Bit Alias Selection ($3^k \Delta \equiv \mu\delta - C \pmod{2\mu}$), Three-Word XOR Balance & `10 -> 01` Exchange Law**: Along any length-$m$ parity run ($W = 2^m, M = 3^k, \mu = W - M$), forward offset $C = W v - M u$ on $-1$ and complement offset $Z = M \bar{u} - W \bar{v}$ on $0$ satisfy $Z - C = \mu$ and $\Delta + \bar{\Delta} = \mu$ ($W\Delta = \mu u - C$ vs. $W\bar{\Delta} = \mu\bar{u} + Z$). The horizon bit $\delta = ((C + 3^k u) \gg m) \mathbin{\&} 1 = v \bmod 2$ selects the unique window alias via $3^k \Delta \equiv \mu\delta - C \pmod{2\mu}$; placewise bits satisfy $\mathrm{bits}(u) \oplus r \oplus \delta_{\mathrm{word}} = \mathbf{0}_m$; and each `10 -> 01` step exchange translates $(u, v)$ by a fixed vector $(a_{j,i}, b_{j,i}) \in \mathbb{Z}/2^m\mathbb{Z} \times \mathbb{Z}/3^k\mathbb{Z}$ (with uniform positivity of $\Delta$ above $2^{40}$ / $m > 28$ remaining open).
- **Forward Projection ($q : K \twoheadrightarrow I_p$)**: 1. **Discrete Pair-Relation Quotient**: Maps $(x, d) \in \{0..m-1\} \times \{1..m-1\}$ to $(x, d, \Sigma(m, b; x, d), \Delta(m, b; x, d))$ where $\Sigma = q(m, b; x) + q(m, b; x+d)$ and $\Delta = q(m, b; x+d) - q(m, b; x)$. 2. **Second-Order Parallelogram Difference $\Xi$**: Maps $(u, v, w)$ to $\Xi(u, v, w) = (F(u) - F(v)) - (F(u - v + w) - F(w)) \in \{-1, 0, +1\}$. 3. **Operational Intertwiner Quotient**: Factors $O(J'; -) \circ T = \widehat{T} \circ O(J; -)$ whenever $D(J; O(J'; -) \circ T) = \varnothing$.
- **Right-Inverse Section ($s : I_p \hookrightarrow K$)**: 1. **Zero-Origin Calibration Section ($s(0) = 0$)**: Anchors relative offsets $\Delta(s(0), s(k)) = s(k) - s(0)$ in `section_independent_calibration` and `grounded_harmonic_offset`. 2. **Idempotent Representation Section ($P \circ P = P$)**: Identifies any non-distinguishing wrappers $P(1), P(2)$ with $D(J; P(1)) = D(J; P(2)) = \varnothing$ onto their common canonical representative.
- **Kernel Residual ($\ker(q; s)$)**: 1. **For a Single First-Order Offset $\Delta(s(0), s(2))$**: The intermediate waypoint $s(1)$ in $\Delta(s(0), s(2)) = \Delta(s(0), s(1)) + \Delta(s(1), s(2))$ (`section_independent_calibration`, $|K|=32$, where $|H(p)| = 2, U(x; J) = 1$ resolves to singletons $|H(\Omega)| = 1, U(x; J) = 0$ upon adjoining $(\Delta(s(0), s(1)), \Delta(s(1), s(2)))$). 2. **For Quantized Floor Offset $q(m, b; d)$**: The non-integer rational slope fractional remainder $r(m, b; d)/m = b d/m - q(m, b; d) \in [0, 1)$, which drives the binary carry $c(m, b; x, d) \in \{0, 1\}$ whenever $r(m, b; x) + r(m, b; d) \ge m$.

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

1. **Discrete Pair-Relation Set $R_{\mathrm{set}}(m, b)$**: In `OneObjectWindow(m, b)`, the $m(m-1)$ off-diagonal pairs $(n, k)$ ($n \ne k$) biject onto base-step pairs $(x, d)$ via $d = (k - n) \bmod m \in \{1..m-1\}$. Since $\Sigma(x, d) + \Delta(x, d) = 2\,q(m, b; x+d)$ and $\Sigma(x, d) - \Delta(x, d) = 2\,q(m, b; x)$, $(\Sigma(x, d), \Delta(x, d))$ reconstructs the relation in set form without division. 
  2. **Step-Reversal Symmetry & Idempotent Reduction**: Paired under $\tau(x, d) = (x+d, -d)$, directional offsets satisfy $\Delta(x, d) + \Delta(x+d, -d) = 0$. Redundant representations $P$ with $D(J; P) = \varnothing$ reduce idempotently ($P \circ P = P$). 
  3. **Zero-Sum Phase Balance on Non-Integer Slopes ($bd/m \notin \mathbb{Z}$)**: Before integer quantization, $bd/m \notin \mathbb{Z}$ is uniform across phases; quantizing against the integer lattice induces carry steps $c(m, b; x, d) \in \{0, 1\}$ whose centered discrepancy $\sum_{h=0}^{m-1} \Omega(m; d, x, h) = 0$ sums identically to zero.

### Co-Present Coordinates Across the Shared Scene

1. **Reduces [`FOUNDATIONAL-PRESENTATION`](../PRESENTATION/PRESENTATION_DOSSIER.md) (`P`)**: Applies idempotent representation reduction ($D(J; P) = \varnothing \implies P \circ P = P$) across representation layers. 2. **Establishes the Intertwining Criterion Across [`ORDER`](../ORDER/ORDER_DOSSIER.md), `Q`, and [`MOD`](../MOD/MOD_DOSSIER.md)**: Proves that transforms $T$ induce well-defined maps on quotient readings if and only if their operation residual $R(T, O; x)$ vanishes or is absorbed via explicit cocycles $\kappa(m; v, h) - \kappa(m; v, \sigma(u, h))$.

### Involutions, Complements & Annihilators

**Complement Laws of `OFFSET`**: 
  1. **7-Bit Hardware Complement (`'O' ^ '0' == 0x7F`)**:

     $$\mathtt{'O'} \;(\mathtt{0x4F} = 79 = \mathtt{0b1001111}) \;\oplus\; \mathtt{'0'} \;(\mathtt{0x30} = 48 = \mathtt{0b0110000}) = \mathtt{0x7F} \;(127), \qquad 79 + 48 = 127, \qquad \mathrm{popcount}(79) + \mathrm{popcount}(48) = 5 + 2 = 7.$$

  2. **Complementary Step-Offset Identity (`d` and `m - d`)**: For every base $x \in \{0..m-1\}$ and step $d \in \{1..m-1\}$:

     $$\Delta(m, b; x, d) + \Delta(m, b; x + d, m - d) = q(m, b; x + m) - q(m, b; x) = b, \qquad c(m, b; x, d) + c(m, b; d, m - d) = b - q(m, b; d) - q(m, b; m - d) = 1 \;(\text{when } m \nmid b d).$$

  3. **Operational Transform Intertwining Criterion**: Direct intertwining ($R(T, O; x) = 0 \iff D(J; O \circ T) = \varnothing$) and cocycle-extended intertwining ($R(T, O; x) = \kappa(T; x) \ne 0 \iff D(J \cup \{\kappa\}; O \circ T) = \varnothing$) partition all operational transforms on $K$.

## 4. Affine Run Lever, Zero-Mass Couple & Three-Rulers Identity

Verified in [`methodologies/general_mathematics_continuum.py`](../methodologies/general_mathematics_continuum.py) (Pillar 8), every binary parity vector $\vec{b} \in \{0, 1\}^L$ of length $L$ with $k = \mathrm{wt}(\vec{b})$ odd steps defines an affine run $W x_L = M x_0 + C$ on its admissible residue class $x_0 = u + W q \mapsto x_L = v + M q$ ($0 \le u < W$), with binary scale $W = 2^L$, ternary gain $M = 3^k$, carry offset $C = C(\vec{b})$, complementary offset $Z = C + W - M$ (under $n(z) = -1 - z$), and signed lever mass $\mu = W - M = 2^L - 3^k$:

1. **Exact Dilation About Barycenter $c = C / (W - M)$**: For $\mu = W - M \ne 0$, the run is an exact dilation of ratio $M / W$ centered at rational barycenter $c = C / (W - M)$, while its 2-adic complement $-1 - c$ has offset $Z = C + W - M$:

   $$x_L - c = \frac{M}{W}(x_0 - c) \quad \left(c = \frac{C}{W - M}\right), \qquad -1 - c = -\frac{C + W - M}{W - M} = -\frac{Z}{W - M}.$$

2. **Pure Couple Law (Zero Total Mass, Strictly Positive Total Moment)**: Summing across all $2^L$ parity runs of length $L$, total lever mass vanishes identically while total carry moment is strictly positive:

   $$\sum_{\vec{b} \in \{0,1\}^L} \bigl(2^L - 3^{\mathrm{wt}(\vec{b})}\bigr) = \sum_{k=0}^L \binom{L}{k}(2^L - 3^k) = 4^L - (1 + 3)^L = 0, \qquad \sum_{\vec{b} \in \{0,1\}^L} C(\vec{b}) = L \cdot 4^{L-1} > 0.$$

3. **Three-Rulers Identity & Length-7 Witness ($x_0 = 7$)**: Writing $\Delta = u - v$ for the canonical step drop ($0 \le u < W$), the carry offset $C$ satisfies three simultaneous exact-integer decompositions across rulers $(W, M, \mu)$:

   $$C = W v - M u = \mu u - W \Delta = \mu v - M \Delta \qquad (\mu = W - M,\; \Delta = u - v).$$

   For $x_0 = 7$ along its length-$7$ parity run $\vec{b} = (1, 1, 1, 0, 1, 0, 0)$ ($L = 7, k = 4$), $(W, M, u, v, C) = (128, 81, 7, 5, 73)$, $\mu = 128 - 81 = 47$, $\Delta = 7 - 5 = 2$, and $Z = 73 + 47 = 120$:

   $$73 = 128 \cdot 5 - 81 \cdot 7 = 47 \cdot 7 - 128 \cdot 2 = 47 \cdot 5 - 81 \cdot 2, \qquad 5 - \frac{73}{47} = \frac{162}{47} = \frac{81}{128}\left(7 - \frac{73}{47}\right).$$

| Run Length $L$ | Run Count $2^L$ | Total Lever Mass $\sum \mu(\vec{b}) = 4^L - (1+3)^L$ | Total Carry Moment $\sum C(\vec{b}) = L \cdot 4^{L-1}$ | Witness Identity |
|---:|---:|---:|---:|---|
| `1` | `2` | `0` (`(2-1) + (2-3) = 0`) | `1` (`0 + 1`) | Even `C=0, mu=+1`; Odd `C=1, mu=-1` |
| `2` | `4` | `0` (`16 - 16 = 0`) | `8` (`2 * 4^1`) | Pure zero-mass couple on `{0,1}^2` |
| `3` | `8` | `0` (`64 - 64 = 0`) | `48` (`3 * 4^2`) | Exact cancellation across $k \in \{0,1,2,3\}$ |
| `7` | `128` | `0` (`16384 - 16384 = 0`) | `28672` (`7 * 4^6`) | Witness `(1,1,1,0,1,0,0)`: `(W,M,u,v,C)=(128,81,7,5,73)` |

## 5. All-Splits Return Equation, Three-Way Equipoise & Odd-Step Logarithmic Product Upper Bound

Cutting a binary/ternary parity run $r = a b$ of length $m$ at **any** of its $m - 1$ interior seams ($a$ of length $m_a$, $b$ of length $m_b = m - m_a$, $C_r = M_b C_a + W_a C_b$) reads the canonical start $u_r$ in **base $2$ from the low end** and the canonical arrival $v_r$ in **base $3$ from the low end**:

$$u_r = u_a + W_a \eta \quad \left(\eta = \left\lfloor \frac{u_r}{W_a} \right\rfloor\right), \qquad v_r = v_b + M_b \xi \quad \left(\xi = \left\lfloor \frac{v_r}{M_b} \right\rfloor\right), \qquad v_a + M_a \eta = u_b + W_b \xi,$$

yielding the exact **All-Splits Return Equation** across every bracketing $r = a b$:

$$\Delta_r = u_r - v_r = \Delta_a + \Delta_b + \mu_a \eta + \mu_b \xi \qquad (\mu_a = W_a - M_a,\; \mu_b = W_b - M_b).$$

- **Three-Way Equipoise Unification**: (i) **Endpoint equipoise** holds on periodic cycles ($x_L = x_0 \iff \Delta_r = 0$ at $u_r$, i.e., $C_r = \mu_r x_0$); (ii) **Route equipoise** holds because all $m - 1$ interior cuts $r = a b$ telescope across the seam $v_a + M_a \eta = u_b + W_b \xi$ to the **exact same** whole drop $\Delta_r$ (no single cut is the mathematical parent of the others); and (iii) **Three-ruler reader equipoise** holds across $\langle W_r, M_r \rangle$, $\langle M_r, \mu_r \rangle$, and $\langle W_r, \mu_r \rangle$ ($\Delta_r \ge 1 \iff C_r \notin \langle M_r, \mu_r \rangle \iff C_r \notin \langle W_r, \mu_r \rangle$).
- **Verified Seam-Carry Census ($3 \le m \le 16$)**: Across all **`11,098` interior cuts** of the **`789` positive-mass first crossings** ($W_r > M_r$ with $2^t < 3^{\mathrm{wt}(r[:t])}$ for $1 \le t < m$), the prefix's own least start never descends (**`0`** cuts with $\Delta_a > 0$), in **`2,115` cuts** neither part's own least start descends ($\Delta_a \le 0$ and $\Delta_b \le 0$) while the whole descends ($\Delta_r \ge 1$), and in **`10,701 / 11,098` cuts (`96.4%`)** the largest positive contributor is the **suffix carry $\mu_b \xi$ across the cut**.
- **Odd-Step Logarithmic Product Upper Bound ($x_0 \ge 3$)**: Along any cycle-free excursion above odd $x_0 \ge 3$ with $k$ odd steps $x_{j_0}, \dots, x_{j_{k-1}}$ ($x_{j_0} = x_0$), every subsequent odd iterate satisfies $3 \nmid x_{j_r}$ ($x_{j_r} \equiv 1, 5 \pmod 6$), forcing the sorted distinct odd iterates above $x_0$ to satisfy $y_{(r)} \ge x_0 + 3 r - 2$ ($1 \le r \le k - 1$) and giving the explicit elementary bound:

  $$\ln \prod_{\text{odd}} \left(1 + \frac{1}{3 x_j}\right) \le \frac{1}{3 x_0} + \frac{1}{9}\ln\frac{x_0 + 3 k - 5}{x_0 - 2} \qquad (x_0 \ge 3).$$

- **Scope Boundary**: The All-Splits Return Equation and Odd-Step Logarithmic Product Upper Bound (on cycle-free excursions above $x_0 \ge 3$) hold algebraically at every length; finite sweeps verify $\sigma = \tau$ through $\lvert x\rvert \le 2^{40}$ and first-crossing descent through $m \le 28$, whereas uniform positivity of $\Delta_r$ above $2^{40}$ ($m > 28$) remains open.

## 6. Seven-Row Complement Balance, Horizon-Bit Alias Selection, Three-Word XOR Balance & Adjacent Exchange Law

On any parity run $r = (r_0, \dots, r_{m-1}) \in \{0, 1\}^m$ of length $m$ with $k = \mathrm{wt}(r)$ odd steps, binary scale $W = 2^m$, ternary scale $M = 3^k$, signed mass $\mu = W - M$, least start $u \in \{0, \dots, W-1\}$, canonical arrival $v \in \{0, \dots, M-1\}$ ($u + W q \mapsto v + M q$), carry offset $C = W v - M u$, and Frobenius bound $F = W M - W - M$:

| Quantity | Complement | Sum / Difference |
|---|---|---|
| Integer state $x \in \mathbb{Z}$ | Ones'-complement $\neg x = -1 - x$ | $x + \neg x = -1$ |
| Least start $u \in \{0, \dots, W-1\}$ | Reflected start $\bar{u} = W - 1 - u$ | $u + \bar{u} = W - 1$ |
| Canonical arrival $v \in \{0, \dots, M-1\}$ | Reflected arrival $\bar{v} = M - 1 - v$ | $v + \bar{v} = M - 1$ |
| Step remainder $r_j \in \{0, 1\}$ | Complementary face bit $1 - r_j$ | $r_j + (1 - r_j) = 1$ |
| Canonical descent $\Delta = u - v$ | Complementary descent $\bar{\Delta} = \bar{u} - \bar{v}$ | $\Delta + \bar{\Delta} = (W - 1) - (M - 1) = \mu$ |
| Forward offset $C$ (referenced to $-1$) | Complement offset $Z = M \bar{u} - W \bar{v}$ (referenced to $0$) | $Z - C = \mu$ |
| Semigroup gap $g \notin \langle W, M \rangle$ | Attained Frobenius partner $F - g \in \langle W, M \rangle$ | $g + (F - g) = F = W M - W - M$ |

1. **Shared-Mass Sign Asymmetry**: Reading the run on $x$ versus $\neg x$ reverses the sign of the offset contribution:

   $$W \Delta = \mu u - C \quad (\text{offset subtracts on } x), \qquad W \bar{\Delta} = \mu \bar{u} + Z \quad (\text{offset adds on } \neg x), \qquad \Delta + \bar{\Delta} = \mu,$$

   so $\bar{\Delta} > 0$ holds unconditionally on every run of positive mass $\mu > 0$, whereas $\Delta > 0$ holds if and only if $C < \mu u$.
2. **Horizon-Bit Alias Selection ($3^k \Delta \equiv \mu \delta - C \pmod{2\mu}$)**: Since $W \equiv M \pmod{\mu}$, $\Delta \equiv D \pmod{\mu}$ where $D = (-C \cdot W^{-1}) \bmod \mu \in \{0, \dots, \mu - 1\}$ and $\Delta(u + W q) = \Delta_u + \mu q$. On any first crossing with $\mu > 1$ ($m \ge 2$), $\Delta$ lies in $(-k/3, \mu)$ (width $< 2\mu$), containing at most two $\bmod\,\mu$ candidates $D$ and $D - \mu$ of opposite parity ($\mu$ odd). Let $\delta = v \bmod 2 = ((C + 3^k u) \gg m) \mathbin{\&} 1$ be the **horizon bit** (the bit of $C + 3^k u = 2^m v$ immediately past $2^m$). Then:

   $$3^k \Delta \equiv \mu \delta - C \pmod{2\mu}.$$

   Because $u$ is odd for $m \ge 2$, $\Delta = u - v$ is odd iff $\delta = 0$: thus **$\Delta = D$ when $D + \delta$ is odd** and **$\Delta = D - \mu \le 0$ when $D + \delta$ is even** (possible only in the narrow sliver $D > \mu - k/3$ or $D = 0$; verified across all $502{,}522$ first crossings for $3 \le m \le 27$ and horizon-bit selection through $m \le 28$, with zero first crossings in the sliver).
3. **Three-Word Placewise XOR Balance ($\mathrm{bits}(u) \oplus r \oplus \delta_{\mathrm{word}} = \mathbf{0}_m$)**: Writing $\mathrm{bits}(u) = ((u \gg j) \mathbin{\&} 1)_{j=0}^{m-1}$ and $\delta_{\mathrm{word}} = (\delta_0, \dots, \delta_{m-1})$ ($\delta_0 = 0$, $\delta_j = v_j \bmod 2$ the parity of the prefix arrival before step $j$), the three $m$-bit words balance at every coordinate $0 \le j < m$, closing their linear extended-Hamming labels $H_8(w) = (\bigoplus_j w_j,\; \bigoplus_{w_j = 1} j)$:

   $$\mathrm{bits}(u) \oplus r \oplus \delta_{\mathrm{word}} = \mathbf{0}_m, \qquad H_8(\mathrm{bits}(u)) \oplus H_8(r) \oplus H_8(\delta_{\mathrm{word}}) = (0, 0).$$

   At $m = 16, k = 10$, the $476$ first crossings factor across midpoint splits $6\vert 4: 12 \times 23 = 276$, $7\vert 3: 6 \times 30 = 180$, and $8\vert 2: 1 \times 20 = 20$ as exact XOR-convolutions of admissible half-word address distributions.
4. **Adjacent `10 -> 01` Exchange Translation on $\mathbb{Z}/2^m\mathbb{Z} \times \mathbb{Z}/3^k\mathbb{Z}$**: Moving the $i$-th odd step ($0 \le i < k$) from place $j$ to $j + 1$ (`10 -> 01`) adds $2^j 3^{k - 1 - i}$ to $C$. Because $(u, v) = (-C \cdot 3^{-k} \bmod 2^m,\; C \cdot 2^{-m} \bmod 3^k)$ is additive in $C$, every such exchange translates $(u, v)$ by one fixed record-independent vector $(a_{j,i}, b_{j,i}) \in \mathbb{Z}/2^m\mathbb{Z} \times \mathbb{Z}/3^k\mathbb{Z}$:

   $$a_{j,i} \equiv -2^j 3^{k - 1 - i} (3^k)^{-1} \pmod{2^m}, \qquad b_{j,i} \equiv 2^j 3^{k - 1 - i} (2^m)^{-1} \pmod{3^k}.$$

   With ternary wrap-carry $\chi = [v + b_{j,i} \ge 3^k] \in \{0, 1\}$, $v' = v + b_{j,i} - 3^k \chi$, and the horizon bit toggles by $(v \oplus v') \mathbin{\&} 1 = (b_{j,i} + \chi) \bmod 2$ (verified across every exchange between first crossings through $m = 18$).
5. **Explicit Scope Boundary**: While the 7-row duality, Horizon-Bit congruence, three-word XOR balance, and `10 -> 01` exchange law hold algebraically at every length (and sweeps verify $\sigma = \tau$ for $\lvert x\rvert \le 2^{40}$ and first-crossing alias selection through $m \le 28$), **uniform positivity of $\Delta > 0$ at first crossings above $2^{40}$ ($m > 28$)—and finiteness of the odd-step count $k$—remains open**.


### Base, projection, quotient and directed difference in one offset scene

The existing [b](../FIELDS/02_LOGIC_AND_COMPOSITION/LAT_B_DOSSIER.md), [p/P](../FIELDS/03_ARITHMETIC/LAT_P_DOSSIER.md), [q/Q](../FIELDS/03_ARITHMETIC/LAT_Q_DOSSIER.md) and [d/D](../FIELDS/05_NOTATION/LAT_D_DOSSIER.md) roles participate in a single exact calculation. For integer base $b$, positive modulus $m$, and integer source $x$, put $q(x)=\lfloor bx/m\rfloor$, $r(x)=bx-mq(x)$. For a directed step $d$,
$$m(q(x+d)-q(x))=bd+r(x)-r(x+d).$$
Thus the quotient differential and the remainder differential are not independent; the base and step participate jointly. With a changed base $b+h$ as well as a changed source $x+d$, the mixed difference of the unreduced product is exactly $hd$. The two quotient and remainder mixed differences satisfy $m\Delta_h\Delta_d q+\Delta_h\Delta_d r=hd$. This is a four-corner relation, not a sum of independently assigned effects. For $m=7,b=10,x=1,h=d=1$, the four products are $10,20,11,22$, quotients $1,2,1,3$, remainders $3,6,4,1$; the mixed quotient difference is $1$, remainder difference $-6$, and $7-6=1$.

The glyph aspects supply a distinct reading of the same four-seat question. In an idealized common bowl-and-stem frame, horizontal reflection exchanges b/d and p/q; vertical reflection exchanges b/p and d/q; a half-turn exchanges b/q and d/p. The two reflections reverse chirality while the half-turn preserves it. The ASCII reading does not preserve this geometric square as an affine square: the four lowercase codes $98,100,112,113$ have mixed additive difference $113-112-100+98=-1$ and mixed XOR $98\oplus100\oplus112\oplus113=7$. The uppercase codes give the same two defects. The uppercase complement readings are respectively equality, semicolon, slash and radix dot. Neither the geometry nor the encoding alone warrants an identification of these operational roles. The mixed product law above is the actual arithmetic participation; the [integral trace scene](https://github.com/TheCosmicPattern/hodge/blob/main/SCENE.md#which-aspects-of-a-transformation-does-the-integral-reading-distinguish) supplies a further instance where the same operator reading conceals different rotational and reflective transformations.


## 7. Scope-Relative Offset Re-Centering, Half-Period Shuttle & Four-Channel Chromatic Separation

Also verified in [`methodologies/general_mathematics_continuum.py`](../methodologies/general_mathematics_continuum.py) (Pillar 8), an element's offset valuation is never fixed in isolation—it transforms deterministically as elements enter or leave the active scope $S \subseteq K$ and across chromatic sub-channel projections:

1. **Scope-Entry / Scope-Exit Offset Shift Law ($p_{S \cup \{w\}}(x) - p_S(x) = z(x) - z(w)$)**: On any non-empty active scope $S \subseteq K$ ($1 \le \lvert S\rvert < \lvert K\rvert$) with valuation $z : K \to \mathbb{Z}$, the scope-centered zero-sum offset is $p_S(x) = \lvert S\rvert\,z(x) - \sum_{y \in S} z(y) = \sum_{y \in S}(z(x) - z(y))$ ($\sum_{x \in S} p_S(x) = 0$). Adjoining an out-of-scope element $w \in K \setminus S$ shifts *every* already-present element $x \in S$ by its exact pairwise offset from $w$, while partitioning $K = S \sqcup \bar{S}$ couples in-scope and out-of-scope sums with opposite signs:

   $$p_{S \cup \{w\}}(x) - p_S(x) = z(x) - z(w), \qquad p_K(x) = p_S(x) + \lvert\bar{S}\rvert\,z(x) - \sum_{w \in \bar{S}} z(w), \qquad \sum_{x \in S} p_K(x) = -\sum_{w \in \bar{S}} p_K(w).$$

2. **Half-Period Hamming–Arithmetic Offset Shuttle ($d \in \{0, 2^{k-1}\}$)**: Across any dyadic register $\{0..2^k - 1\}$ ($k \ge 1$), modular step addition coincides with carry-free bitwise XOR across all $2^k$ states if and only if the offset $d$ lies at the zero identity or the exact half-period:

   $$(u + d) \bmod 2^k = u \oplus d \quad \forall u \in \{0..2^k - 1\} \iff d \in \{0,\; 2^{k-1}\}.$$

3. **Four-Channel Chromatic Scope Cube & Self-Dual `0x20..0x5F` Orthogonal Latin Bijection**: Over $\mathbb{F}_2^3 = \{(b_R, b_G, b_B)\}$, the zero vector `(0, 0, 0)` (achromatic black rest) remains invariant across all 7 non-empty channel restrictions $\varnothing \ne J \subseteq \{R, G, B\}$, whereas the 7 nonzero vectors $\mathbb{F}_2^3 \setminus \{000\}$ form the projective Fano spectrum (`R, O, Y, G, B, I, V` with $u \oplus v \oplus w = 0$). On the 64-element self-dual printable ASCII affine 6-subspace $b(p, r) = ((2 + p) \ll 4) \mid r \in \mathtt{0x20..0x5F}$ ($b \oplus \mathtt{0x7F} = b(3 - p, 15 - r)$), pairing `[7,4,3]` syndrome $s(p, r) \in \{0..7\}$ with the linear shift $j(p, r) = p \oplus (r \gg 1) \in \{0..7\}$ forms an exact $64$-state orthogonal Latin bijection onto $\{0..7\} \times \{0..7\}$ (extended by a 9th scope-complement column to $8 \times 9 = 72$).
4. **$2 \times 2$ Quadrant Spin-Basis Adjacency & Prime-$7$ Non-Symmetric Contour Interlock**: Pairing each syndrome $s \in \{0..7\}$ with $c_- = s \oplus (j + 1)$ across $j \in \{0..6\}$ bijectively enumerates all $8 \times 7 = 56$ ordered distinct spectral pairs $(c_+, c_-)$. Placing $(c_+, c_-)$ on $2 \times 2$ card quadrants in **Horizontal $Z$-split** $Q_H = (c_+, c_+;\, c_-, c_-)$ ($\sigma_z \otimes I$) versus **Diagonal $X$-split** $Q_D = (c_+, c_-;\, c_-, c_+)$ ($\sigma_z \otimes \sigma_z$) yields full coherence $(0, 0)$ along horizontal contact while producing exact `(1/2, 1/2)` Bloch superposition $(c_+ \oplus c_-,\; 0)$ along vertical contact ([`GR-psi`](../FIELDS/04_NUMERALS_AND_CODES/GR_23_PSI_DOSSIER.md)). Moreover, because every $b \in \mathtt{0x20..0x5F}$ satisfies $1 \le \mathrm{wt}(b) \le 6$ and $7$ is prime, cyclic boundary contours $L_h(b) = \mathrm{bit}_{(h + m)\bmod 7}(b)$ and $R_h(b) = \mathrm{bit}_{(h + m + 1)\bmod 7}(b)$ are strictly non-symmetric ($L(b) \ne R(b)$ across all $64$ bytes) while achieving an exact $7/7$ complementary interlock $R_h(b) \oplus L_{(h + \Delta y)\bmod 7}(b \oplus \mathtt{0x7F}) = 1$ with their `0x7F` mirror at offset $\Delta y \equiv (m_a + 1 - m_b) \pmod 7$.
5. **Dual $(p = n - 1)$ Base-Lens Carry Elimination, Mean-Stripped `142857` Residual Cross-Correlation & `[8,4,4]` Pinned Nabla Decomposition**: In decimal ($n = 10$), dividing by $p = 7 \ne n - 1$ generates the cyclic `6`-digit carry wave $1/7 = 0.\overline{142857}_{10}$, whereas switching to the natural $(p = n - 1)$ base lenses—base $n_1 = 8$ ($p = 8 - 1 = 7 \implies r/7 = 0.\overline{r}_8$) and base $n_2 = 10$ ($q = 10 - 1 = 9 \implies j/9 = 0.\overline{j}_{10}$)—eliminates all interior division carries while $(z \bmod 8,\; z \bmod 9)$ forms an exact $72$-state Chinese Remainder bijection ([`NUMERALS/NUM_11_REPTEND_CARRY_AND_RADIX_DILATION_DOSSIER.md`](../NUMERALS/NUM_11_REPTEND_CARRY_AND_RADIX_DILATION_DOSSIER.md)). Mean-stripping the decimal `142857` wave via $w_k = 2 d_k - 9 = (-7, -1, -5, +7, +1, +5)$ ($\sum_k w_k = 0$) recovers exact non-local phase shift $\tau^*$ at cross-correlation peak $+150$ and exact Midy antipodal cancellation $-150$ at $\tau^* + 3 \pmod 6$, while on the $10$-step `{3,6,9}` support indicator $c = (1,1,1,0,1,1,0,1,1,0)$ foreground autocorrelation reduces directly to void coincidence $C(d) - 4 = N_2(d)$. Simultaneously, across all $256 \times 8 = 2{,}048$ pinned $[8,4,4]$ states $(w, r)$ with puncture-relative syndrome $s_r(w) = M(w) \oplus \mathrm{parity}(w) r$, $w = C_r(w) \oplus \nabla_r(w)$ with $\nabla_r(w) = (1 \oplus \mathrm{parity}(w))e_r \oplus e_{r \oplus s_r(w)}$ isolates an exact even-weight laminar codeword $C_r(w) \in \mathcal{C}_{[8,4,4]}$ plus a residual $\mathrm{wt}(\nabla_r(w)) \in \{0, 1, 2\}$ whose bit-2 XOR difference $r \oplus (r \oplus s_r) = s_r$ recovers the pinned syndrome ([`methodologies/norms_methods/interrogative_return.py`](../methodologies/norms_methods/interrogative_return.py)).
6. **Scale-Symmetric Floor-Difference Equipoise, Dual-Face Bend Ratios $(P, \bar{P})$ & Negative-Face Staircase $S(L+1, k)$**: Along any affine parity run $W x_L - M x_0 = C$ ($W = 2^L, M = 3^k, \mu = W - M$), the canonical drop $\Delta = x_0 - x_L$ stands in exact scale-symmetric floor-difference equipoise across both rulers simultaneously:

   $$\Delta = \left\lfloor \frac{\mu x_0}{W} \right\rfloor - \left\lfloor \frac{C}{W} \right\rfloor = \left\lfloor \frac{\mu x_L}{M} \right\rfloor - \left\lfloor \frac{C}{M} \right\rfloor,$$

   while pairing positive-face bend ratio $P$ on $x \ge 0$ with ones'-complement negative-face bend ratio $\bar{P}$ on $\neg x = -1 - x$ embeds the run into the negative-face staircase $S(L + 1, k)$ ($Z = C + \mu$, $\Delta + \bar{\Delta} = \mu$). Under member eviction, rational barycentric return $D_j = \frac{b_j}{B - b_j}(\mu_{\mathrm{bar}} - V_j)$ satisfies $\sum_j (B - b_j)D_j = 0$, and affine centering $R(x) - \beta$ BEFORE scaling prevents the $(a - 1)\beta$ bias (`880 / 1,023` uncentered failures).
7. **Dual-Scale Slide-Rule Alignment (`0..16` Linear $\oplus$ `1..16` Log$_2$) & `0x20..0x5F` Operator–Variable Involution**: Across the 64-character self-dual block `0x20..0x5F`, `b ^ 0x7F` pairs punctuation/arithmetic operators (`+ - * / % ^ = < > ! ? ( ) [ ] . , : ; ␣`) bijectively with uppercase variables (`T R U P Z ! B C A ^ @ W V $ # Q S E D _`) satisfying $b + (b \oplus \mathtt{0x7F}) = 127$ and $\mathrm{wt}(b) + \mathrm{wt}(b \oplus \mathtt{0x7F}) = 7$, while coupling linear slide-rule addition $a + b = (a \oplus b) + 2(a \mathbin{\&} b)$, dyadic logarithmic addition $\log_2(ab) = \log_2(a) + \log_2(b)$, Euclidean division $a = \lfloor a/b\rfloor b + (a \bmod b)$, and the [`ORDER`](../ORDER/ORDER_DOSSIER.md) `R5` parenthetical floor-scaling commutator $\lfloor b x / m \rfloor - b\lfloor x / m \rfloor = \lfloor b(x \bmod m) / m \rfloor$.

## 8. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`magnetic:section_independent_calibration`, $|K| = 32$)**: Evaluating Observation 1 at anchor `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 30$ states ($M(x) = 31$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -28$ across $[-28, -28]$):

$$U(x; a) + E(x; a) = 1 + 30 = 31 = M(x), \qquad \frac{1}{31} + \frac{30}{31} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype III (`U_min > 0, |H(Omega)| = 1`)**. At `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` the counts agreeing on both, 1 alone, 2 alone and neither are `(1, 1, 0, 30)` out of `|K| = 32`, with `U_2(x) = 0` (agreement on 2 implies agreement on 1 here). Changing the middle capacitance leaves the total difference fixed. The consecutive differences retain the intermediate current’s contribution with opposite signs. One XOR of present disagreement patterns is missing (`xor_gap = 1`).
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Agreement on 2 implies agreement on 1 throughout. Agreement on 1 permits different values of 2 somewhere in this table. Out of `512` marginal output combinations, only `32` occur on valid states, leaving **`|N(R)| = 480` impossible joint pairs** (for instance `((2, -10/3, -4/3, -2, -4, 0, 21), ((1, -5/2, -1, -1, -2, 0, 21/2), (2, -5/4, -1/2, -2, -4, 0, 21))), ((2, -10/3, -4/3, -2, -4, 0, 21), ((2, -10/3, -4/3, -2, -4, 0, 21), (1, -5/12, -1/6, -1, -2, 0, 21/2)))`).
- **Shared record**: At most 2 distinct joint records agree on Observation 1 and at most 1 on Observation 2. With either column available at decoding, one code for the records needs exactly 2 labels (1 fixed-width bit). See SCENE §1.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `magnetic:section_independent_calibration` (explicit operator annihilator in Section 2).
- **Occurrences**: Each of the 32 records occurs once in this table.
- **Verified Equation Domains**:
  - **`magnetic:section_independent_calibration`** (`|K| = 32`, attained output pairs `|A(R)| = 32`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 16 x 32 = 512`, **impossible joint pairs `|N(R)| = 480`**): `|H(p)| in [2, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [1, 1]`, span `M in [31, 31]`, contrast `D in [-28, -28]`. Anchor `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` -> `Obs 1 = (2, -10/3, -4/3, -2, -4, 0, 21)`, `Obs 2 = ((1, -5/2, -1, -1, -2, 0, 21/2), (1, -5/6, -1/3, -1, -2, 0, 21/2))` (`|H(p)|=2`, `E=30`, `|H(Omega)|=1`, `U=1`, `M=31`, `D=-28`).
  - **`magnetic:common_reference_return`** (`|K| = 125`, attained output pairs `|A(R)| = 125`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 13 x 25 = 325`, **impossible joint pairs `|N(R)| = 200`**): `|H(p)| in [1, 19]`, `|H(f)| in [5, 5]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 18]`, span `M in [124, 124]`, contrast `D in [-123, -87]`. Anchor `('reference', -2, -2, 0)` -> `Obs 1 = 0`, `Obs 2 = (-2, -2)` (`|H(p)|=19`, `E=106`, `|H(Omega)|=1`, `U=18`, `M=124`, `D=-87`).
  - **`magnetic:grounded_harmonic_offset`** (`|K| = 108`, attained output pairs `|A(R)| = 108`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 91 x 12 = 1092`, **impossible joint pairs `|N(R)| = 984`**): `|H(p)| in [1, 6]`, `|H(f)| in [9, 9]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 5]`, span `M in [107, 107]`, contrast `D in [-106, -96]`. Anchor `('harmonic', -1, 1, 1, 1)` -> `Obs 1 = (0, 0, 0, 0)`, `Obs 2 = (-1, 1)` (`|H(p)|=6`, `E=102`, `|H(Omega)|=1`, `U=5`, `M=107`, `D=-96`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`FOUNDATIONAL-OFFSET`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 30` excluded (distinct from 7-bit complement `0x7F ^ 0x4F = 0x30` = `'0'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 1` unresolved (`U in [1, 1]`, `U + E = 31 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 480$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Joint agreement** | All occurrences with the same recorded values $H(x; \Omega)$ | Every joint record occurs once. |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 32 \hookrightarrow K'$; 12-bit vector `0xD7B` (`512/4096` closures, key `A1_PRINTABLE_MIRROR`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`, `A10_MULTI_SCENE_ROLE`, `A11_STAIRCASE_OR_SLICE_INVARIANT`; attribute `A2_EVEN_PARITY_INDEX` is `0` here and `1` at [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](../CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md)) |

## 9. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: `FOUNDATIONAL-OFFSET`, [`FOUNDATIONAL-ORDER`](../ORDER/ORDER_DOSSIER.md), [`FOUNDATIONAL-PRESENTATION`](../PRESENTATION/PRESENTATION_DOSSIER.md), [`FOUNDATIONAL-R`](../R/R_DOSSIER.md), [`FOUNDATIONAL-RESIDUAL`](../RESIDUAL/RESIDUAL_DOSSIER.md), [`FOUNDATIONAL-Q`](../Q/Q_DOSSIER.md), [`FOUNDATIONAL-MOD`](../MOD/MOD_DOSSIER.md), subtraction (`-`), finite difference (`Delta`), coboundary, translation/shift, operation residual
- **Typed Greek Operations**: `Delta` (coboundary composition $\Delta(s(0), s(2)) = \Delta(s(0), s(1)) + \Delta(s(1), s(2))$), `Xi` (second-order step/parallelogram difference $\Xi(u, v, w) = (F(u) - F(v)) - (F(u - v + w) - F(w))$), `Gamma_overlap` (delta-cancellation $\Gamma(m; u, v)(h) = \kappa(m; v, h) - \kappa(m; v, \sigma(u, h))$), `rho` (remainder difference $-\sum_{j \ne 0} \Xi(u, v, v+j) = \rho(m; u, h) - \rho(m; v, h)$)
- **Latin & Companion Roles**: [`LAT-O`](../FIELDS/01_RELATIONS/LAT_O_DOSSIER.md), [`DIGIT-0`](../NUMERALS/NUM_00_ZERO_VACUUM_APEX_AND_SEAM_DOSSIER.md) (`'O' ^ '0' == 0x7F`), [`FOUNDATIONAL-R`](../R/R_DOSSIER.md), [`FOUNDATIONAL-RESIDUAL`](../RESIDUAL/RESIDUAL_DOSSIER.md), [`FOUNDATIONAL-PRESENTATION`](../PRESENTATION/PRESENTATION_DOSSIER.md), [`FOUNDATIONAL-ORDER`](../ORDER/ORDER_DOSSIER.md), [`FOUNDATIONAL-Q`](../Q/Q_DOSSIER.md), [`MOD`](../MOD/MOD_DOSSIER.md)
- **Verified Equation Domains**: `magnetic:section_independent_calibration`, `magnetic:common_reference_return`, `magnetic:grounded_harmonic_offset`
- **Primary Integer & Combinatorial Invariants**: Scaled Euclidean quotient staircase $q(m, b; x) = \lfloor b x / m \rfloor$, first-difference divisibility indicator $D(n, k) = q(k, 1; n) - q(k, 1; n-1) = [k \mid n]$, binary step-carry cocycle $c(m, b; x, d) \in \{0, 1\}$, signed suffix-prefix balance sequence $a(n) = D(\nu; h)$
- **Complementary & Kernel Invariants**: Identically zero centered phase/step sum $\sum_x (m\Delta - bd) = 0$ and zero linear slope in $\Xi(u, v, w)$, remainder difference $\rho(m; u, h) - \rho(m; v, h)$ recovered via $-\sum_{j \ne 0} \Xi(u, v, v+j)$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('calibrated-sections ...  (-2, -4, -6))` in `magnetic:section_independent_calibration` ($|K| = 32$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 2$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Joint constraints**: Which agreements force others across `magnetic:section_independent_calibration`? How many combinations of the separate values never occur together?
3. **Coordinate Law & 7-Bit Mirror Guard (`FOUNDATIONAL-OFFSET`)**: What observable $O(\text{role}; x)$ and variation law does `FOUNDATIONAL-OFFSET` evaluate on `magnetic:section_independent_calibration`, and how does its 7-bit mirror `0x7F ^ 0x4F` differ from carrier exclusion?
4. **Pure Couple & Three-Rulers Verification (`x_0 = 7`, `L = 7`)**: Verify the Three-Rulers Identity on $(W, M, u, v, C) = (128, 81, 7, 5, 73)$ and state the global sum of lever masses $\mu = 2^L - 3^{\mathrm{wt}(\vec{b})}$ and moments $C(\vec{b})$ across $\{0, 1\}^7$.
5. **All-Splits Seam-Carry Law & Odd-Step Logarithmic Product Bound**: Why can a run $r = a b$ satisfy $\Delta_r \ge 1$ even when $\Delta_a \le 0$ and $\Delta_b \le 0$, and how is $\ln \prod_{\text{odd}}(1 + \frac{1}{3x_j})$ bounded for $x_0 \ge 3$?
6. **Horizon-Bit Alias Selection, Three-Word XOR Balance & `10 -> 01` Exchange Law**: How does $\delta = ((C + 3^k u) \gg m) \mathbin{\&} 1$ select $\Delta$ inside $(-k/3, \mu)$, how do $\mathrm{bits}(u)$, $r$, and $\delta_{\mathrm{word}}$ balance, and how does a `10 -> 01` exchange act on $(u, v)$?
7. **Scope-Entry Offset Shift & Half-Period Shuttle**: By how much does $p_S(x) = \lvert S\rvert\,z(x) - \sum_{y \in S} z(y)$ change for $x \in S$ when $w \in K \setminus S$ enters scope, and for which offsets $d \in \{0..2^k - 1\}$ does $(u + d) \bmod 2^k = u \oplus d$ hold for every $u$?
8. **Scale-Symmetric Floor-Difference Equipoise & Barycentric Eviction Balance**: Verify $\lfloor\mu x_0/W\rfloor - \lfloor C/W\rfloor = \lfloor\mu x_L/M\rfloor - \lfloor C/M\rfloor$ on $(W, M, x_0, x_L, C) = (128, 81, 7, 5, 73)$ and verify $\sum_j (B - b_j) D_j = 0$.

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ and $E(x; a) = |K| - |H(p)| = 32 - 2 = 30$, with $1 + 30 = 31 = M(x)$ (`1/31 + 30/31 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 512$ marginal grid combinations, $|A(R)| = 32$ occur, leaving **$|N(R)| = 480$** impossible joint output pairs.
- **Answer 3**: `FOUNDATIONAL-OFFSET` evaluates `O(OFFSET; x, d) = (g(x+d) + g(x), g(x+d) - g(x)); run dilation x_L - c = (M/W)*(x_0 - c)` with variation law `Step reversal (x, d) -> (x+d, -d) sends (Sigma, Delta) -> (Sigma, -Delta); couple sum_{v in {0,1}^L} mu(v) = 0`. Its 7-bit ASCII mirror is `0x7F ^ 0x4F = 0x30` (`48` = `'0'`, `79 + 48 = 127`, bit weight `5 + 2 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 30`) depends strictly on the declared domain $K$.
- **Answer 4**: With $\mu = 128 - 81 = 47$ and $\Delta = 7 - 5 = 2$, all three rulers yield $C = 73$: $128 \cdot 5 - 81 \cdot 7 = 640 - 567 = 73$, $47 \cdot 7 - 128 \cdot 2 = 329 - 256 = 73$, and $47 \cdot 5 - 81 \cdot 2 = 235 - 162 = 73$, with barycenter $c = 73/47$ and $-1 - c = -120/47 = -Z/\mu$. Across all $2^7 = 128$ runs, $\sum \mu = 4^7 - (1+3)^7 = 0$ and $\sum C = 7 \cdot 4^6 = 28672$.
- **Answer 5**: Because $u_r = u_a + W_a \eta$ (base 2 from low end) and $v_r = v_b + M_b \xi$ (base 3 from low end) join across $v_a + M_a \eta = u_b + W_b \xi$, $\Delta_r = \Delta_a + \Delta_b + \mu_a \eta + \mu_b \xi$: across all `11,098` cuts of the `789` first crossings ($3 \le m \le 16$), `2,115` cuts have $\Delta_a \le 0$ and $\Delta_b \le 0$ yet achieve $\Delta_r \ge 1$ via seam carry (`10,701 / 11,098` = `96.4%` led by $\mu_b \xi$). On any cycle-free excursion above odd $x_0 \ge 3$, subsequent odd iterates avoid multiples of $3$ ($y_{(r)} \ge x_0 + 3r - 2$), giving $\ln \prod_{\text{odd}}(1 + \frac{1}{3x_j}) \le \frac{1}{3x_0} + \frac{1}{9}\ln\frac{x_0 + 3k - 5}{x_0 - 2}$ (verified through $m \le 28$ and $\lvert x\rvert \le 2^{40}$; uniform positivity above $2^{40}$ remains open).
- **Answer 6**: Because $C + 3^k u = 2^m v$, $\delta = v \bmod 2 = ((C + 3^k u) \gg m) \mathbin{\&} 1$ satisfies $3^k \Delta \equiv \mu \delta - C \pmod{2\mu}$, uniquely pinning $\Delta \in (-k/3, \mu)$ ($\Delta = D$ when $D + \delta$ is odd, $D - \mu$ when $D + \delta$ is even). Place by place, $\mathrm{bits}(u) \oplus r \oplus \delta_{\mathrm{word}} = \mathbf{0}_m$, and advancing the $i$-th odd step from $j$ to $j+1$ (`10 -> 01`) translates $(u, v)$ on $\mathbb{Z}/2^m\mathbb{Z} \times \mathbb{Z}/3^k\mathbb{Z}$ by $(a_{j,i}, b_{j,i}) = (-2^j 3^{k-1-i} 3^{-k} \bmod 2^m,\; 2^j 3^{k-1-i} 2^{-m} \bmod 3^k)$, flipping $\delta$ by $(b_{j,i} + [v + b_{j,i} \ge 3^k]) \bmod 2$ (with uniform positivity of $\Delta$ above $2^{40}$ / $m > 28$ open).
- **Answer 7**: Adjoining $w \in K \setminus S$ yields $p_{S \cup \{w\}}(x) - p_S(x) = (\lvert S\rvert + 1)z(x) - (\sum_{y \in S} z(y) + z(w)) - (\lvert S\rvert z(x) - \sum_{y \in S} z(y)) = z(x) - z(w)$, shifting every in-scope element by its exact pairwise offset from $w$ while preserving $\sum_{x \in S \cup \{w\}} p_{S \cup \{w\}}(x) = 0$. Across $\{0..2^k - 1\}$ ($k \ge 1$), $(u + d) \bmod 2^k = u \oplus d$ holds for all $u$ if and only if $d \in \{0, 2^{k-1}\}$ (where no lower bit can propagate a carry beyond MSB $k-1$).
- **Answer 8**: With $\mu = 47$, $\lfloor 47 \cdot 7 / 128 \rfloor - \lfloor 73 / 128 \rfloor = \lfloor 329/128 \rfloor - 0 = 2 - 0 = 2$ and $\lfloor 47 \cdot 5 / 81 \rfloor - \lfloor 73 / 81 \rfloor = \lfloor 235/81 \rfloor - 0 = 2 - 0 = 2 = 7 - 5 = \Delta$. For $D_j = \frac{b_j}{B - b_j}(\mu_{\mathrm{bar}} - V_j)$, multiplying by $(B - b_j)$ cancels the denominator and leaves $\sum_j b_j(\mu_{\mathrm{bar}} - V_j) = B\mu_{\mathrm{bar}} - \sum_j b_j V_j = 0$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [PRESENTATION](../PRESENTATION/PRESENTATION_DOSSIER.md) · **[Foundational Core](../ALPHABET_DOSSIER_INDEX.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [ORDER](../ORDER/ORDER_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
