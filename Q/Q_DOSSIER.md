# `FOUNDATIONAL-Q` (`Q` / `div`) — Quotient Staircase, 70-Cell Torus & Pair Height Field

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **Foundational Core** · ← [MOD (%)](../MOD/MOD_DOSSIER.md) \| [R (Relation)](../R/R_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **[TheCosmicPattern](https://github.com/TheCosmicPattern)** · **License**: **[Apache-2.0](../LICENSE)**  
> **Quick Lookup**: `python3 methodologies/implicative_math_engine.py --lookup "FOUNDATIONAL-Q"` · **One-Object Specimen**: `python3 methodologies/implicative_math_engine.py --one-object 7 10`  
> **Companion Remainder Dossier**: [`MOD/MOD_DOSSIER.md`](../MOD/MOD_DOSSIER.md) · **Demonstrator**: [`demonstrators/collatz_seam_carry_and_horizon_bit.py`](../demonstrators/collatz_seam_carry_and_horizon_bit.py) · **Parameter-Free Continuum**: [`CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md`](../CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md)

---

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`FOUNDATIONAL-Q`)**: `q(m, b; x) = floor(bx/m)` (`'Q' ^ '.' = 0x7F`) equals the completed-block count `(bx - r(m, b; x)) / m` across 10 equivalent forms, forms invertible `(T, D)` height fields, satisfies unimodular basis equivalence `H^T = Q K = S D K`, and extracts seam carries `(eta, xi)` plus the horizon bit `delta = ((C + 3^k u) >> m) & 1` (`passive_storage_balance`).
- **2026 Systems Context**: Zero-outlier `.rxp13` per-row BF16 exponent winding ($w = \lfloor(\mathrm{exp}-\min\_\mathrm{exp})/8\rfloor$ with `base_r = min_exp + 8`, `13.125` bits/weight across 32 octaves and `0` outliers in [`demonstrators/lossless_bf16_weight_compression.py`](../demonstrators/lossless_bf16_weight_compression.py)), $O(1)$ clockless packet-drop phase recovery from two consecutive quotients $(q_t, q_{t+1})$, seam-carry accounting, and division-free Apéry ALUs all rely on keeping `Q` coupled to its [`MOD`](../MOD/MOD_DOSSIER.md) kernel residual and distinct from divisibility incidence $D(n, k) = [k \mid n]$.
- **Concrete Picture (`Euclidean Staircase & Pair Sums at (7, 10)`)**: Evaluating $\lfloor 10x / 7 \rfloor$ over $x = 0..6$ yields $(0, 1, 2, 4, 5, 7, 8)$, summing to semigroup genus `27` and omitting `{3, 6, 9}`. Observing unordered pair sums $\Sigma(u, v) = q(u) + q(v) = 9$ alone leaves `(1, 6)`, `(2, 5)`, and `(3, 4)` in one fiber; adjoining the antisymmetric difference $\Delta(u, v) = q(v) - q(u)$ separates them (`+7` vs. `+5` vs. `+1`).
- **Cross-Scene Verification & 7-Bit Mirror**: On `interaction_constitution:passive_storage_balance` ($\lvert K\rvert = 25$), total stored energy exhibits **Strict Refinement (`Obs 1 -/-> Obs 2`, `Obs 2 -> Obs 1`)** with `U = 7` unresolved aliases, `E = 17` excluded states ($U + E = 24 = M(x)$), and **$\lvert N(R)\rvert = 125$** forbidden `(Obs 1, Obs 2)` pairs. Under the 7-bit hardware involution, `'Q' (0x51 = 81) ^ 0x7F = '.' (0x2E = 46)` pairs integer quotient `Q` with the radix point `.`.

### Isolated Reduction vs. Split-Exact Formulation

| Dimension | Isolated Reduction | Split-Exact Formulation (`FOUNDATIONAL-Q`) |
| :--- | :--- | :--- |
| **Integer Floor (`bx // m`)** | Truncates fractional parts toward $-\infty$ and discards intra-block phase. | Retains remainder $r(m, b; x) = bx - m\,q(m, b; x) \in \{0..m-1\}$ in $\ker(q; s)$ via [`MOD/MOD_DOSSIER.md`](../MOD/MOD_DOSSIER.md). |
| **Omitted Staircase Values** | Treats skipped values (such as `{3, 6, 9}` in $\lfloor 10x/7 \rfloor$) as rounding artifacts. | Counts omitted integers strictly below $\lfloor Wx/M \rfloor$ as $\lfloor \mu x/M \rfloor$ ($\mu = W - M$), establishing Three-Rulers semigroup descent. |
| **Matrix Basis (`Q` vs. `D`)** | Treats divisibility $D(n, k) = [k \mid n]$ as a fixed parent of floor quotients $Q(n, k) = \lfloor n/k \rfloor$. | Establishes unimodular equivalence $H^T = QK = SDK$ ($Q = H^T K^{-1}$ and $K = Q^{-1} H^T$), so neither matrix is an absolute parent. |
| **Trajectory Cuts & Horizon Spill** | Evaluates half-runs $\Delta_a, \Delta_b$ in isolation and ignores the bit spilling past $2^m$. | Extracts seam carries $\eta = \lfloor u_r / 2^j \rfloor, \xi = \lfloor v_r / 3^{k_b} \rfloor$ in $\Delta_r = \Delta_a + \Delta_b + \mu_a\eta + \mu_b\xi$ and horizon bit $\delta = ((C + 3^k u) \gg m) \mathbin{\&} 1$ selecting between $D$ and $D - \mu$. |

| Sample State ($y \in K$) | Observation 1 (Primary: $\Sigma = q(u)+q(v)$) | Observation 2 (Complementary: $\Delta = q(v)-q(u)$) | Classification |
| :--- | :--- | :--- | :--- |
| `(1, 6)` | `9` | `+7` | **Reference State** ($q(1)+q(6)=1+8=9$, difference $\Delta = 8 - 1 = +7$) |
| `(2, 5)` | `9` | `+5` | **Unresolved Alias** (matches $\Sigma = 9$; separated by $\Delta = 7 - 2 = +5$) |
| `(3, 4)` | `9` | `+1` | **Unresolved Alias** (matches $\Sigma = 9$; separated by $\Delta = 5 - 4 = +1$) |
| `(1, 2)` | `3` | `+1` | **Excluded State** (distinct pair sum $\Sigma = 1 + 2 = 3 \ne 9$) |

---

## 2. Mathematical Specification & Ten Equivalent Representations of $q(m, b; x)$

For any modulus $m \in \mathbb{Z}_{>0}$ and multiplier $b \in \mathbb{Z}_{\ge 1}$, the quotient map $q(m, b; -) : \mathbb{Z} \to \mathbb{Z}$ equals the completed-block count of size $m$ inside $bx$:

$$q(m, b; x) \;:=\; \left\lfloor \frac{bx}{m} \right\rfloor \;=\; \frac{bx - r(m, b; x)}{m}.$$

| Specification Slot | Exact Mathematical Definition (`FOUNDATIONAL-Q`) |
| :--- | :--- |
| **1. Identifier & Codeword Index** | `FOUNDATIONAL-Q` (`Q` / `div`) — Quotient Staircase, 70-Cell Torus & Pair Height Field \| `[8,4,4]` codeword index `#4` (`0100`) |
| **2. 7-Bit ASCII Hardware Mirror** | `0x51` (`81` = `'Q'`, `0b1010001`) $\oplus \mathtt{0x7F} = \mathtt{0x2E}$ (`46` = `'.'`; `81 + 46 = 127`, bit weight `3 + 4 = 7`) |
| **3. Primary Carrier $K$ & Arithmetic Domain** | `interaction_constitution:passive_storage_balance` ($\lvert K\rvert = 25$, `U = 7`, `E = 17`) alongside $(m, b)$ staircase on $\mathbb{Z}$ |
| **4. Role Observable & Variation** | $g(n) = \lfloor bn/m \rfloor$; height field $T(n, k) = g(n)+g(k)$, $D(n, k) = g(k)-g(n)$; horizon spill $\delta = ((C + 3^k u) \gg m) \mathbin{\&} 1$ |
| **5. Forward Quotient Map** | $q(m, b; x) = \lfloor bx/m \rfloor \in \mathbb{Z}$ (`10` equivalent representations below & `10` structural senses in §5) |
| **6. Right-Inverse Section ($q \circ s = \mathrm{id}$)** | $s(m; j) = m j$ at $b = 1$, where $q \circ s = \mathrm{id}$. For general $b$ the left adjoint $s(m, b; j) = \lceil m j / b \rceil = \lfloor (mj + b - 1)/b \rfloor$ satisfies $s(j) \le x \iff j \le q(x)$, so $q(s(j))$ is the least attained value $\ge j$: it is $j$ for every $j$ when $b \le m$ and exactly on the attained values when $b > m$ (at $(7, 10)$ the omitted $3, 6, 9$ go to $4, 7, 10$) |
| **7. Retained Kernel Residual ($\ker(q; s)$)** | Intra-block remainder $r(m, b; x) = bx - m \cdot q(m, b; x) \in \{0, \dots, m-1\}$ retained by [`MOD`](../MOD/MOD_DOSSIER.md) |
| **8. Linear Annihilator & Implication** | Offset cycle sum $\sum_{x=0}^{m-1} \Delta(x, d) = 0$; `Obs 1 -/-> Obs 2`, `Obs 2 -> Obs 1`; $(\Sigma, \Delta)$ bijection |
| **9. Closed-Form Triangles & Live CLI** | Quotient triangle $Q(n, k) = \lfloor n/k \rfloor$, divisibility incidence $D(n, k) = [k \mid n]$, remainder triangle $n \bmod k$, carry cocycle $c(m, b; n, k)$ \| `--lookup "FOUNDATIONAL-Q"` |

### Split-Exact Decomposition

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} \mathbb{Z} \underset{s}{\stackrel{q}{\rightleftarrows}} \mathbb{Z} \longrightarrow 0 \;\;(\text{at } b = 1:\; \ker(q; s) = \{0..m-1\}), \qquad x \;=\; s(q(m, 1; x)) \;+\; \underbrace{r(m, 1; x)}_{\in \ker(q; s)},$$

and for general $b \ge 1$, $bx = m \cdot q(m, b; x) + r(m, b; x)$ couples quotient and remainder identically.

### Ten Equivalent Representations of $q(m, b; x)$

1. **Floor of Rational Slope**: $q(m, b; x) = \lfloor bx/m \rfloor$.
2. **Division-Free Multiple Counter**: For $x \ge 0$, $q(m, b; x) = \#\{j \in \mathbb{Z}_{\ge 1} : j \cdot m \le b \cdot x\}$.
3. **Quotient of the [`MOD`](../MOD/MOD_DOSSIER.md) Kernel Multiple**: $q(m, b; x) = \bigl(bx - (bx \bmod m)\bigr)/m$.
4. **Prefix Sum of Divisibility Indicators ($Q = S D$)**: At $b = 1$, $Q(n, m) = \lfloor n/m \rfloor = \sum_{j=1}^{n} [m \mid j] = (S D)(n, m)$ for lower-triangular summation $S$ and $D(j, m) = [m \mid j]$.
5. **Mechanical / Christoffel Word Height**: $q(m, b; x) = \sum_{j=1}^{x} \bigl(\lfloor bj/m \rfloor - \lfloor b(j-1)/m \rfloor\bigr)$.
6. **Numerical Semigroup Apéry Gap Count ($\langle m, b \rangle$)**: For $\gcd(m, b) = 1$ and $x \in \{0, \dots, m-1\}$, positive gaps $\notin \langle m, b \rangle$ congruent to $bx \pmod m$ number $q(m, b; x)$, summing to the Sylvester genus:

$$g(m, b) \;=\; \sum_{x=0}^{m-1} q(m, b; x) \;=\; \frac{(m-1)(b-1)}{2}.$$

7. **Base-$b$ Radix Digit of $x/m$**: For $x \in \{0, \dots, m-1\}$, the $k$-th base-$b$ digit after the radix point of $x/m$ equals $d(k; x) = q(m, b;\, (x b^{k-1}) \bmod m)$.
8. **Dedekind / Finite Fourier Expansion**: For $\omega = \exp(2\pi i / m)$,

$$q(m, b; x) \;=\; \frac{bx}{m} \;-\; \frac{m-1}{2m} \;+\; \frac{1}{m}\sum_{j=1}^{m-1} \frac{\omega^{j b x}}{1 - \omega^{-j}}.$$

9. **Rational Generating Function**:

$$\sum_{x=0}^{\infty} q(m, b; x)\, t^x \;=\; \frac{1}{1 - t^m}\left(\sum_{x=0}^{m-1} q(m, b; x)\, t^x \;+\; \frac{b\, t^m}{1-t}\right).$$

   Because $q(m, b; x+m) = q(m, b; x) + b$, subtracting the series shifted by $m$ places leaves the first $m$ coefficients and then $b$ at every later place. The coefficient at $t^m$ is $q(m, b; m) = b$: at $(7, 10)$ the series runs $0, 1, 2, 4, 5, 7, 8, 10, 11, 12, 14, \dots$, so a check that stops at $x = m - 1$ cannot tell this formula from one that is wrong from $t^m$ on.

10. **Galois Adjoint of the Transposed Staircase ($q(b, m; y) = \lfloor my/b \rfloor$)**: For coprime $(m, b)$, $1 \le x < m$, $1 \le y < b$,

$$y \;\le\; q(m, b; x) \quad\Longleftrightarrow\quad q(b, m; y) \;<\; x,$$

    partitioning the $(m-1) \times (b-1)$ lattice rectangle into two triangles of cardinality $(m-1)(b-1)/2$.

---

## 3. Two-Sided Pair Height Field $(T, D)$ & Antidiagonal Carry Law

On $(n, k) \in \mathbb{Z}_{\ge 0}^2$, the **Two-Sided Pair Height Field** is defined by:

$$T(n, k) \;:=\; q(m, b; n) + q(m, b; k) \quad\text{(Symmetric Sum)}, \qquad D(n, k) \;:=\; q(m, b; k) - q(m, b; n) \quad\text{(Antisymmetric Difference)}.$$

### 3.1 Pair Inversion
Because $T(n, k) \equiv D(n, k) \pmod 2$, sum and difference reconstruct both individual quotients:

$$q(m, b; n) \;=\; \frac{T(n, k) - D(n, k)}{2}, \qquad q(m, b; k) \;=\; \frac{T(n, k) + D(n, k)}{2}.$$

### 3.2 Antidiagonal Two-Value Law & Constant-Antidiagonal Criterion
Along each antidiagonal $n + k = s$ ($0 \le k \le s$),

$$T(s-k, k) \;=\; q(m, b; s-k) + q(m, b; k) \;=\; q(m, b; s) - c(m, b; s-k, k) \;\in\; \{q(m, b; s),\; q(m, b; s) - 1\}.$$

- **Palindrome Symmetry**: $T(s-k, k) = T(k, s-k)$ takes at most two consecutive values, while $D(s-k, k) = -D(k, s-k)$.
- **Constant-Antidiagonal Theorem**: For $\gcd(m, b) = 1$ and $s \ge m - 1$, $T(s-k, k) = q(m, b; s)$ holds for all $0 \le k \le s$ ($c = 0$ identically) **if and only if** $b s \equiv -1 \pmod m$. At $(m, b) = (7, 10)$, constant antidiagonals for $s \ge 6$ stand at $s = 9, 16, 23, 30, \dots$ ($7j + 2$).

### 3.3 Uncarried Debase Stereoscopic Depth, $O(1)$ Packet-Drop Phase Recovery & Primal/Dual Reciprocity
Standard positional addition resolves carries across digits (collapsing uncarried `[3, 12, 7, 15, 6, 11]` for $1/7 + 2/7$ into flat `428571`) and discards both the uncarried sum $T = q(u) + q(v)$ and directional difference $D = q(v) - q(u)$ ([`demonstrators/spectral_deconvolution_and_secded_stream.py`](../demonstrators/spectral_deconvolution_and_secded_stream.py)):
1. **Stereoscopic Pair Recovery**: Retaining the uncarried pair $(T, D)$ preserves all `14` off-diagonal contact sums on $(7, 10)$ and inverts $(u, v)$ in $O(1)$ without carry propagation.
2. **Instant $O(1)$ Clockless Packet-Drop Phase Recovery**: For coprime $(m, b)$ with $b > m$ (or primitive-root orbit steps), the ordered pair of **two consecutive observed quotients** $(q_t, q_{t+1}) = (\lfloor b s_t / m\rfloor,\, \lfloor b((b s_t) \bmod m)/m\rfloor)$ is injective across all states $s_t \in \{0, \dots, m - 1\}$. Any distributed cyclic state machine that drops arbitrary packets recovers its exact absolute phase $s_t$ from two consecutive received quotients in $O(1)$ with **zero master-clock retransmission**, audited by the zero-sum loop invariant $\oint D = 0$.
3. **Primal/Dual $(m, b) \leftrightarrow (b, m)$ Genus Reciprocity**: Across all positive integer pairs $(m, b)$ with $d = \gcd(m, b) \ge 1$, the generalized staircase sums $g_{(m,b)} = \sum_{x=0}^{m-1} [\text{non-seam}]\, q(m, b; x)$ satisfy exact lattice-rectangle reciprocity $\sum_{x=1}^{m-1}\lfloor bx/m\rfloor + \sum_{y=1}^{b-1}\lfloor my/b\rfloor - (d - 1) = (m - 1)(b - 1)$ (splitting cleanly into two Sylvester triangles of size $(m-1)(b-1)/2$ when $d = 1$).

---

## 4. The 70-Cell Torus & Semigroup Genus $27$ at $(m, b) = (7, 10)$

At $(m, b) = (7, 10)$, the CRT torus $(\mathbb{Z}/7\mathbb{Z}) \times (\mathbb{Z}/10\mathbb{Z})$ has $70$ cells, and the fundamental staircase on $x \in \{0, \dots, 6\}$ is:

$$\bigl(q(7, 10; 0),\, q(7, 10; 1),\, q(7, 10; 2),\, q(7, 10; 3),\, q(7, 10; 4),\, q(7, 10; 5),\, q(7, 10; 6)\bigr) \;=\; (0, 1, 2, 4, 5, 7, 8).$$

- **Omitted Digits (`{3, 6, 9}`)**: Seven digits `{0, 1, 2, 4, 5, 7, 8}` occur on $0..6$, while **`{3, 6, 9}`** lie between the height-2 jumps $q(x+1) - q(x) = 2$ ($x = 2\to 3, 4\to 5, 6\to 7$).
- **Reflection Sum**: For $1 \le x \le 6$, $q(7, 10; x) + q(7, 10; 7 - x) = 9$ (`1+8 = 9`, `2+7 = 9`, `4+5 = 9`), summing to genus $27 = \frac{(7-1)(10-1)}{2}$.

---

## 5. Ten Structural Senses of Q & Fiber Resolution

| Sense | Name | Arity & Type | Defining Equation | Value / Invariant at $(m, b) = (7, 10)$ |
| :--- | :--- | :--- | :--- | :--- |
| **Sense 1** | **Unary Block Counter** | $1$-ary: $\mathbb{Z} \to \mathbb{Z}$ | $q(m, b; x) = \lfloor bx/m \rfloor$ | $(0, 1, 2, 4, 5, 7, 8)$ on $x \in 0..6$ |
| **Sense 2** | **Quotient of [`MOD`](../MOD/MOD_DOSSIER.md) Kernel** | $1$-ary: $m\mathbb{Z} \to \mathbb{Z}$ | $q(m, b; x) = (bx - r(m, b; x))/m$ | Inverse of $j \mapsto 7j$ on $7\mathbb{Z}$ |
| **Sense 3** | **Base-$b$ Digit Extractor** | $2$-ary: $\{0..m-1\} \times \mathbb{Z}_{\ge 1} \to \{0..b-1\}$ | $d(k; x) = q(m, b;\, (x b^{k-1}) \bmod m)$ | Period-6 reptend `142857` at $x=1$ |
| **Sense 4** | **Semigroup Apéry Height** | $1$-ary: $(\mathbb{Z}/m\mathbb{Z}) \to \mathbb{Z}_{\ge 0}$ | $g(u) = \lfloor w(u)/m \rfloor$ ($w(u) = bx$) | Genus $\sum_{x=0}^6 q(7, 10; x) = 27$, Frobenius `53` |
| **Sense 5** | **Divisibility Prefix Matrix ($Q = S D$)** | $2$-ary: $\mathbb{Z}_{\ge 1}^2 \to \mathbb{Z}_{\ge 0}$ | $Q(n, k) = \lfloor n/k \rfloor = \sum_{j=1}^n [k \mid j]$ | $H^T = Q K = S D K$ dyadic bit relation |
| **Sense 6** | **Symmetric Pair Sum ($\Sigma = T$)** | $2$-ary: $K^2 \to \mathbb{Z}$ | $\Sigma(x, y) = q(m, b; x) + q(m, b; y)$ | `14` sums $\{1..13, 15\}$ on $x \ne y \in 0..6$ |
| **Sense 7** | **Antisymmetric Difference ($\Delta = D$)** | $2$-ary: $K^2 \to \mathbb{Z}$ | $\Delta(x, y) = q(m, b; y) - q(m, b; x)$ | $(\Sigma, \Delta) \leftrightarrow (x, y)$ is 1-to-1 |
| **Sense 8** | **Binary Carry 2-Cocycle** | $2$-ary: $K \times K \to \{0, 1\}$ | $c(m, b; n, k) = q(m, b; n+k) - q(m, b; n) - q(m, b; k)$ | `21` pairs with $c=1$, `28` with $c=0$ on $0..6^2$ |
| **Sense 9** | **Iterated / Radix Composition** | $\mathrm{End}(\mathbb{Z})$ | $q(q(x))$ alongside $\lfloor b^2 x/m \rfloor = b q(x) + q(r(x))$ | $q(q(x)) = (0,1,2,5,7,10,11)$; $q(r(x)) = (0,4,8,2,7,1,5)$ |
| **Sense 10** | **Four-Point Step Stencil ($\Xi$)** | $3$-ary: $K^3 \to \{-1, 0, +1\}$ | $\Xi(u, v, w) = F(u) - F(v) + F(w) - F(u-v+w)$ | $-\sum_{j=1}^{m-1} \Xi(u, v, v+j) = \rho(m; u, h) - \rho(m; v, h)$ |

- **Ragged Off-Diagonal Fibers of $\Sigma$**: Over the $42$ off-diagonal pairs $(x, y)$ ($x \ne y \in \{0..6\}$), $\Sigma(x, y)$ attains `14` values $\{1..13, 15\}$ (`14 = 7 + 7` stands on the diagonal at $x = y = 5$) with multiplicities `2, 4, 6`: eight sums occur twice, five ($5, 6, 7, 8, 12$) four times and one ($9$) six times ($8(2) + 5(4) + 1(6) = 42$). Adjoining $\Delta(x, y)$ yields a bijection across all `42` cells.

---

## 6. Three-Rulers Semigroup Gaps, Seam Carries & Horizon-Bit Selection

On $x \ne y \in \{0..m-1\}$, three bijective coordinate frames hold:
1. **`P1` (Off-Diagonal Array)**: $(x, y) \in \{0..m-1\}^2$ ($x \ne y$) with deck lift $A(n+m, k) = A(n, k) + b$.
2. **`P2` (Offset Frame `(x, d)`)**: $x \in \{0..m-1\}$, $d = (y - x) \bmod m \in \{1..m-1\}$, satisfying $\sum_{x=0}^{m-1} \Delta(x, d) = 0$, reversal $(x, d) \mapsto ((x+d)\bmod m, (-d)\bmod m)$, and $\Sigma(x, d) + \Sigma(-x, -d) = 2(b-1)$ away from zero seams.
3. **`P3` (Orbit Triangle)**: When $\mathrm{ord}_m(b) = m - 1$, $d = b^{n-k} \bmod m$ and $x = (k b^{n-k}) \bmod m$ biject onto `P2` and `P1`.

### 6.1 Omitted Floor-Quotient Count $\lfloor \mu x / M \rfloor$ & Three-Rulers Descent
For coprime scales $W = 2^L > M = 3^k$ with positive mass $\mu := W - M > 0$ ($\gcd(W, M) = \gcd(M, \mu) = \gcd(W, \mu) = 1$), the strictly increasing staircase

$$V_{M, W} \;:=\; \left\{\left\lfloor \frac{W x}{M} \right\rfloor \;:\; 0 \le x < M\right\} \;\subset\; \{0, 1, \dots, W - 1\}$$

attains $M$ values and omits $\mu = W - M$ integers ([`general_mathematics_continuum.py`](../methodologies/general_mathematics_continuum.py), Pillar 8):

- **Exact Omitted-Quotient Counter**: Because $\lfloor W x / M \rfloor = x + \lfloor \mu x / M \rfloor$ stands above the $x$ values attained on $\{0, \dots, x - 1\}$, the omitted integers strictly below $\lfloor W x / M \rfloor$ number:

$$\#\bigl\{o \in \{0, \dots, \lfloor W x / M \rfloor - 1\} \;:\; o \notin V_{M, W}\bigr\} \;=\; \left\lfloor \frac{W x}{M} \right\rfloor - x \;=\; \left\lfloor \frac{\mu x}{M} \right\rfloor.$$

- **Three-Rulers Identity & Double Semigroup-Gap Criterion**: Every $L$-step run $W v = M u + C$ ($0 \le u < W$, $0 \le v < M$, $\mu = W - M > 0$, $C > 0$, $\Delta = u - v$) satisfies the **Three-Rulers Identity**:

$$C \;=\; W v - M u \;=\; \mu u - W \Delta \;=\; \mu v - M \Delta.$$

  Because $\mu v \equiv C \pmod M$, subtracting floor quotients expresses $\Delta$ directly and characterizes descent via two numerical semigroups ($C \notin \langle W, M \rangle$ holds on every run with $C > 0$):

$$\Delta \;=\; \left\lfloor \frac{\mu v}{M} \right\rfloor - \left\lfloor \frac{C}{M} \right\rfloor \;=\; \left\lfloor \frac{\mu u}{W} \right\rfloor - \left\lfloor \frac{C}{W} \right\rfloor \;\ge\; 1 \quad\Longleftrightarrow\quad C \notin \langle M, \mu \rangle \quad\Longleftrightarrow\quad C \notin \langle W, \mu \rangle.$$

- **Length-7 Witness (`(W, M, u, v, C) = (128, 81, 7, 5, 73)`)**: Along $(1, 1, 1, 0, 1, 0, 0)$, $\mu = 47$ and $\Delta = 7 - 5 = 2$, with $73 = 128 \cdot 5 - 81 \cdot 7 = 47 \cdot 7 - 128 \cdot 2 = 47 \cdot 5 - 81 \cdot 2 \notin \langle 81, 47 \rangle \cup \langle 128, 47 \rangle$ and $\Delta = \lfloor 235 / 81 \rfloor - \lfloor 73 / 81 \rfloor = 2 - 0 = 2$.

### 6.2 Cut-Carry Decomposition ($r = ab$) & All-Splits Return Equation
Cutting an $m$-step run $r$ ($W_r = 2^m$, $M_r = 3^{k_a + k_b}$) at step $j$ ($1 \le j < m$) into prefix $a$ and suffix $b$ decomposes $(u_r, v_r)$ via [`MOD`](../MOD/MOD_DOSSIER.md) and `Q`:

$$u_r \;=\; \underbrace{(u_r \bmod 2^j)}_{u_a \;\text{(MOD)}} \;+\; 2^j \underbrace{\left\lfloor \frac{u_r}{2^j} \right\rfloor}_{\eta \;\text{(Q)}}, \qquad v_r \;=\; \underbrace{(v_r \bmod 3^{k_b})}_{v_b \;\text{(MOD)}} \;+\; 3^{k_b} \underbrace{\left\lfloor \frac{v_r}{3^{k_b}} \right\rfloor}_{\xi \;\text{(Q)}}.$$

At the seam $w = v_a + 3^{k_a}\eta = u_b + 2^{m-j}\xi$, eliminating $v_a - u_b = W_b\xi - M_a\eta$ yields the **All-Splits Return Equation**:

$$\Delta_r \;=\; u_r - v_r \;=\; \Delta_a + \Delta_b + \mu_a \eta + \mu_b \xi.$$

- **Stratified Cut Census ($3 \le m \le 16$)**: Across all **`11,098` interior cuts** of the `789` first crossings with $3 \le m \le 16$, prefix descent $\Delta_a > 0$ occurs `0` times, **neither half descends alone** ($\Delta_a \le 0$ and $\Delta_b \le 0$) in **`2,115` cuts**, and the suffix carry $\mu_b\xi$ is the largest positive term in **`96.4%` (`10,701`)** of cuts.
- **Orthogonal $K_6$ Hodge Companion**: On $K_6$ (`15` edges), $D^*D = 6I - J$ decomposes $\mathbb{R}^{15}$ orthogonally into `5` cut $\oplus$ `10` cycle dimensions, preserving cycle circulation $c \in \ker(D^*)$ across vertex potential shifts.

### 6.3 Horizon-Bit Spill Selection, Adjacent Exchange Law & Count-vs-Size Inequality
Pairing [`MOD`](../MOD/MOD_DOSSIER.md) §3.6 ($D = (-C \cdot W^{-1}) \bmod \mu$) with quotient bit extraction at the $2^m$ horizon determines $\Delta$ uniquely inside $(-k/3, \mu)$ ([`demonstrators/collatz_seam_carry_and_horizon_bit.py`](../demonstrators/collatz_seam_carry_and_horizon_bit.py)):

1. **Horizon-Bit Spill Selection**: The only two $\mu$-aliases in $(-k/3, \mu)$ are $D$ and $D - \mu$. Because $\mu = 2^m - 3^k$ ($m, k \ge 1$) is odd, $D$ and $D - \mu$ have opposite parity. From $C + 3^k u = 2^m v$, the quotient $\lfloor (C + 3^k u) / 2^m \rfloor = v$ places the arrival parity directly in bit $m$ spilling past $2^m$:

$$\delta \;:=\; \bigl((C + 3^k u) \gg m\bigr) \mathbin{\&} 1 \;=\; v \bmod 2, \qquad 3^k \Delta \;\equiv\; \mu\,\delta - C \pmod{2\mu}.$$

   Since the interval $(-k/3, \mu)$ has width $\mu + k/3 < 2\mu$, $\Delta$ is the unique integer of $(-k/3, \mu)$ in that congruence class: for $m \ge 2$ ($u$ odd), $\Delta = D$ when $D + \delta$ is odd, and $\Delta = D - \mu$ when $D + \delta$ is even (verified at every first crossing through $m = 28$).
2. **Adjacent Exchange Law (`10 -> 01`), Shared Bézout Wrap Count $K(r)$ & Four-Way Pinch**: Moving the $i$-th odd step from place $j$ to $j + 1$ (`10 -> 01`) adds $2^j 3^{k-1-i}$ to $C$, translating $(u, v)$ on $\mathbb{Z}/2^m\mathbb{Z} \times \mathbb{Z}/3^k\mathbb{Z}$. Across the distributive first-crossing lattice $\mathcal{F}_m$, accumulating integer Bézout swap lifts $(U_r, V_r)$ from the bottom word $1^k 0^{m-k}$ produces an **identical integer wrap quotient** on both binary and ternary rulers, $K(r) := \lfloor U_r / W \rfloor = \lfloor V_r / M \rfloor$ (with $K(r) = 0 \implies \Delta_r \ge 1 + \sum_{i=2}^{k-1}\lambda_i$), while every $k \ge 2$ satisfies the **Four-Way Pinch** $\mu \ge k + 1,\; \mu \ge 2^{m-k},\; 6\mu^2 > W,\; (W - 2)\mu > 6 S_k$.
3. **Centered Discrete Dirichlet Green's Kernel $C(s)^2 = \frac{s}{2}T(s)$ & Sparse Möbius Inverse $Q^{-1}$**: For the cyclic carry-shift matrix $C(s, r, h) = s\lfloor(r + h)/s\rfloor - r$, $C(s)C(s)^T = s K(s)$ and $C(s)^2 = \frac{s}{2}T(s)$ where $T_+(s)$ has bounded-integer inverse $2s\,T_+(s)^{-1} = (I_{s-1} + J_{s-1})L_{s-1} \in \{-1, 0, 1, 2, 3\}$ ($s \ge 3$) and **universal unit trace $\mathrm{tr}(T_+(s)^{-1}) = 1$ for all $s \ge 2$**, while $Q = S D$ inverts over $\mathbb{Z}$ via the two-term Möbius formula $Q^{-1}(n, d) = [d \mid n]\mu(n/d) - [d + 1 \mid n]\mu(n/(d + 1))$ ([`demonstrators/dirichlet_greens_carry_and_schur_memory.py`](../demonstrators/dirichlet_greens_carry_and_schur_memory.py)).
4. **Count-vs-Size Inequality (`(a + 2)k^2 <= 2 x_0`)**: Let $a$ be the next continued-fraction partial quotient of $\log_2 3$ when $m/k$ is a convergent of $\log_2 3$, and $a = 1$ otherwise. Every first-crossing pair $(m, k)$ satisfies the exact integer bound $2 k M < 3 \mu (a + 2) k^2$ (verified through $m \le 3000$), whence any start $x_0$ failing to land below itself at its first crossing $(m, k)$ satisfies $(a + 2)k^2 > 2 x_0$. Conversely, $(a + 2)k^2 \le 2 x_0$ forces $\Delta > 0$ (verified computationally from $2,112$ through $2^{40}$, with `27` smaller odd exceptions all descending).
5. **Scope Guard (Proved vs. Open)**: Every identity in §§6.1–6.3 is proved at all finite lengths $m$ (with whole-class clearance verified through $m \le 45$ and trajectories through $\lvert x\rvert \le 2^{40}$). Proving global termination above $\lvert x\rvert \le 2^{40}$ (equivalently $\Delta > 0$ at every first crossing as $m \to \infty$ and finiteness of $k$) remains open: in $W\bar{\Delta} = \mu\bar{u} + Z$ the offset adds ($\bar{\Delta} > 0$ unconditionally when $\mu > 0$), whereas in $W\Delta = \mu u - C$ the offset subtracts.

---

## 7. Least-Base Index Sequence Across Prime Moduli $p(n)$

For non-square $b \ge 2$, let $P(b)$ be the least odd prime with $\mathrm{ord}_p(b) = p - 1$. Defining $a(n) := \min\{b \ge 2 : P(b) = p(n)\}$ for the $n$-th prime $p(n)$ ($n \ge 2$) situates $(7, 10)$ at $n = 4$ inside an infinite prime-radix family:

| Index $n$ | Prime $p(n)$ | Least Base $a(n)$ | Semigroup Genus $\frac{(p(n)-1)(a(n)-1)}{2}$ | Frobenius Number $p(n)\,a(n) - p(n) - a(n)$ | Primitive-Root Verification ($P(a(n)) = p(n)$) |
| ---: | ---: | ---: | ---: | ---: | :--- |
| `2` | `3` | **`2`** | `1` | `1` | $\mathrm{ord}_3(2) = 2 = 3 - 1$ |
| `3` | `5` | **`3`** | `4` | `7` | $3 \equiv 0 \pmod 3$, $\mathrm{ord}_5(3) = 4$ |
| **`4`** | **`7`** | **`10`** | **`27`** | **`53`** | $10 \equiv 1 \pmod 3$, $10 \equiv 0 \pmod 5$, $\mathrm{ord}_7(10) = 6$ |
| `5` | `11` | **`6`** | `25` | `49` | $6 \equiv 0 \pmod 3$, $\mathrm{ord}_7(6) = 2$, $\mathrm{ord}_{11}(6) = 10$ |
| `6` | `13` | **`15`** | `84` | `167` | Divisible by $3, 5$; $\mathrm{ord}_7(15)=1$, $\mathrm{ord}_{11}(15)=5$, $\mathrm{ord}_{13}(15)=12$ |
| `7` | `17` | **`91`** | `720` | `1439` | $\mathrm{ord}_{17}(91) = \mathrm{ord}_{17}(6) = 16$ |
| `8` | `19` | **`21`** | `180` | `359` | Divisible by $3, 7$; QR mod $5, 11, 13, 17$; $\mathrm{ord}_{19}(21) = 18$ |
| `9` | `23` | **`120`** | `1309` | `2617` | Least base with first primitive-root prime $23$ |
| `10` | `29` | **`55`** | `756` | `1511` | Least base with first primitive-root prime $29$ |
| `11` | `31` | **`1035`** | `15510` | `31019` | Least base with first primitive-root prime $31$ |
| `12` | `37` | **`616`** | `11070` | `22139` | Least base with first primitive-root prime $37$ |
| `13` | `41` | **`399`** | `7960` | `15919` | Least base with first primitive-root prime $41$ |

- **Unimodular Basis Equivalence ($H^T = Q K = S D K$)**: Because $Q = H^T K^{-1}$ and $K = Q^{-1} H^T$, neither $Q(n, k) = \lfloor n/k \rfloor$ nor $D(n, k) = [k \mid n]$ is a privileged parent matrix.
- **`4096 -> 1` Linear Section ($q_{\mathrm{sec}}$) & $S_7$ Projector Split**: Among all $16^3 = 4096$ linear `[7,4,3]` sections, cyclic difference equivariance $M(s(u)) = s(A(u))$ isolates the **1** weight-4 section $q_{\mathrm{sec}}$ ($E = S \oplus Q$), while across $7! = 5040$ column permutations rational projectors $Q_\sigma = H_\sigma^T(H_\sigma H_\sigma^T)^{-1}H_\sigma$ take `840` distinct values vs. `30` $\mathbb{F}_2$ kernels ([`demonstrators/sensor_calibration_permutation_tomography.py`](../demonstrators/sensor_calibration_permutation_tomography.py)).
- **Reciprocal `280/d` Fourier Rank Restoration**: On $W = (1, 4, 2, 8, 5, 7)$, half-turn complement sums (`9, 9, 9`) annihilate nonzero even DFT modes (`rank 4`); the reciprocal vector $280/d = (280, 70, 140, 35, 56, 40)$ restores **full rank `6`** ($\det = 295{,}421{,}079{,}335{,}031 = 9^3 \times 405{,}241{,}535{,}439$).

### 7.1 Quadratic Form $Q(x, y) = 169x^2 + 9y^2$, Centered Polynomial Fold $Q_o(T)$ & Rational GLS Whitening
Alongside floor-quotient `Q`, quadratic forms and centered polynomial folds exhibit three exact arithmetic invariants ([`demonstrators/prime_constants_lenses_and_ideal_splitting.py`](../demonstrators/prime_constants_lenses_and_ideal_splitting.py)):
1. **Binary Quadratic Norm Form $Q(x, y) = 169x^2 + 9y^2$ ($\Delta = -6084$, $h(-39) = 4$)**: On $T^2(13, 3)$, Cornacchia's $O(\log^2 p)$ Euclidean descent from $\sqrt{-1} \bmod p$ separates the `9,592` primes $\le 10^5$ into **`200` geodesic primes** (smallest $313 = 169(1)^2 + 9(4)^2$; composite $Q(2, 1) = 685 = 5 \times 137$) and **`9,392` void primes** (`97.91%`), with explicit scope guard that quadratic-form/void sieving provides constant wheel-level enrichment and zero asymptotic factoring speedup.
2. **Centered Polynomial Fold $Q_o(T) = N^N P_u\bigl((T + S)/N\bigr)$**: Given an $N$-tuple $u = (u_1, \dots, u_N)$ with sum $S = \sum u_i$, centered offsets $o_i = N u_i - S$ ($\sum o_i = 0$) transform $P_u(m) = \prod(m - u_i)$ into $Q_o(T) = \prod(T - o_i)$. Centering preserves the fixed-divisor valuation $v_p\bigl(\gcd_m P_u(m)\bigr)$ at every prime **$p \nmid N$**, whereas at **bad-arity primes $p \mid N$** scaling $N u_i \equiv 0 \pmod p$ collapses residue distinctness (e.g., on $u = (0,1,2,3)$ at $N = 4$, $\gcd_m P_u(m) = 24 = 2^3 \cdot 3$ drops to $\gcd_T Q_o(T) = 3$, preserving $v_3 = 1$ while collapsing $v_2 : 3 \to 0$).
3. **Exact Floor/Ceiling Partition of $\mathbb{Z}$ & Rational GLS Gap-Covariance Whitening**: For $1 \le m < B$, $f(x) = \lfloor B x / m \rfloor$ and $c(k) = \lfloor (B k - 1)/(B - m) \rfloor$ partition $\mathbb{Z} = \mathrm{Im}(f) \sqcup \mathrm{Im}(c)$ disjointly, while adjacent first-difference gaps $g_1 = e_2 - e_1,\, g_2 = e_3 - e_2$ of independent unit-variance increments carry tridiagonal covariance $\Sigma = \begin{smallmatrix} 2 & -1 \\ -1 & 2 \end{smallmatrix}$ (spurious lag-1 correlation $-1/2$). Generalized least squares weights the gaps by the rational inverse $\Sigma^{-1} = \frac{1}{3}\begin{smallmatrix} 2 & 1 \\ 1 & 2 \end{smallmatrix}$ and never forms a square root. $\Sigma\,\Sigma^{-1} = I_2$ states only that this is the inverse. A whitening matrix $W$ must satisfy $W \Sigma W^{T} = I_2$, which forces $\det W = \pm 1/\sqrt{3}$, so no rational $W$ whitens these gaps; $\Sigma^{-1}$ itself sends the covariance to $\Sigma^{-1} \ne I_2$.

---

## 8. Ambiguity Resolution, Boundary Cases & Scope Limits

On `interaction_constitution:passive_storage_balance` ($\lvert K\rvert = 25$), total stored energy (`Obs 1`) matches up to `8` states (`U = 7` unresolved aliases + `1` anchor, `E = 17` excluded, $U + E = 24 = M(x)$), with $\lvert N(R)\rvert = 125$ forbidden marginal pairs; adjoining `Obs 2` reduces $U$ to `0`.

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`FOUNDATIONAL-Q`) |
| :--- | :--- | :--- |
| **Excluded State** | States ruled out by quotient value or off-diagonal omission (`{3, 6, 9}`) | `E = 17` excluded on `passive_storage_balance`; `14` omitted in off-diagonal $\Sigma$ ($x \ne y$) |
| **Unresolved Alias** | Distinct inputs sharing $q(x) = q(x')$, pair sum $\Sigma = 9$, or window candidates $\{D, D-\mu\}$ | `U = 7` on `passive_storage_balance` (resolved by `Obs 2`); $\{D, D-\mu\}$ separated by horizon bit $\delta$ |
| **Impossible Joint Pair** | Cartesian pairs forbidden by $m q + r = bx$ or storage conservation | $\lvert N(R)\rvert = 125$ on `passive_storage_balance`; `42 = m(m-1)` forbidden `(q, r)` pairs at `(7, 10)` |
| **Balanced Zero** | Cyclic offset sum $\sum_{x=0}^{m-1} \Delta(x, d) = 0$ and phase cycle $\sum_h \Gamma = 0$ | Exact closed-cycle zero on realized states |
| **Omitted Kernel Residual** | Intra-block remainder $r(m, b; x) = bx - m \cdot q(m, b; x) \in \{0..m-1\}$ | Retained in [`MOD/MOD_DOSSIER.md`](../MOD/MOD_DOSSIER.md) |
| **Unavailable / Out-of-Domain** | Explicit unavailable tag `(0, unavailable)` at divisor $m = 0$ (`bx // 0`) | Preserved as undefined rather than cast to `0` or `False` |
| **Bitwise Complement & Domain-Extension Guard** | 7-bit ASCII flip `'Q' (0x51) ^ 0x7F = '.' (0x2E)`; 12-bit concept mask `0xD7F` (`1024/4096` closures) | `(7, 10)` is $n = 4$ of $a(n)$; positivity of $\Delta$ above $2^{40}$ ($m \to \infty$) remains open; see [`GENERAL_CONTINUATION...`](../CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md) & [`IMPLICATION_4096...`](../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md) |

---

## 9. Related Dossiers, Closed-Form Staircase Laws & Quick Verification

- **Foundational & Symbol Cross-Links**: [`MOD/MOD_DOSSIER.md`](../MOD/MOD_DOSSIER.md), [`OFFSET/OFFSET_DOSSIER.md`](../OFFSET/OFFSET_DOSSIER.md), [`ORDER/ORDER_DOSSIER.md`](../ORDER/ORDER_DOSSIER.md), [`R/R_DOSSIER.md`](../R/R_DOSSIER.md), [`RESIDUAL/RESIDUAL_DOSSIER.md`](../RESIDUAL/RESIDUAL_DOSSIER.md), [`LAT-Q`](../FIELDS/03_ARITHMETIC/LAT_Q_DOSSIER.md), [`LAT-M`](../FIELDS/05_NOTATION/LAT_M_DOSSIER.md), [`LAT-B`](../FIELDS/02_LOGIC_AND_COMPOSITION/LAT_B_DOSSIER.md), [`CONCEPTS/H_INCIDENCE_PAIR_RECONSTRUCTION_MIXED_DEFECT_AND_AMBIGUITY_BOUNDARY_DOSSIER.md`](../CONCEPTS/H_INCIDENCE_PAIR_RECONSTRUCTION_MIXED_DEFECT_AND_AMBIGUITY_BOUNDARY_DOSSIER.md), [`METHODS.md`](../METHODS.md).

### Related Integer Triangles & Closed-Form Staircase Laws

| Integer Triangle / Sequence Family | Role Relative to `Q` | Closed-Form Formula & Exact Identity |
| :--- | :--- | :--- |
| **Euclidean Quotient Triangle** | **Primary `Q` Staircase Table** | $Q(n, k) = \lfloor n/k \rfloor = q(k, 1; n)$ ($1 \le k \le n$), counting completed blocks of $k$ inside $n$. |
| **Divisibility Incidence Matrix** | **First-Difference Basis ($Q = S D$)** | $D(n, k) = [k \mid n] = Q(n, k) - Q(n-1, k)$, linked to dyadic bit selector $K$ via $H^T = Q K = S D K$. |
| **Euclidean Remainder Triangle** | **Retained Kernel Partner ([`MOD`](../MOD/MOD_DOSSIER.md))** | $R(n, k) = n \bmod k = n - k\,Q(n, k)$, reconstructing $n = k\,Q(n, k) + R(n, k)$. |
| **Addition Carry 2-Cocycle** | **Antidiagonal Defect ($T = q(s) - c$)** | $c(m, b; n, k) = q(m, b; n+k) - q(m, b; n) - q(m, b; k) \in \{0, 1\}$. |
| **Omitted Staircase Gap Counter** | **Three-Rulers Semigroup Height** | $\#\{o < \lfloor Wx/M \rfloor : o \notin V_{M,W}\} = \lfloor \mu x / M \rfloor$ ($\mu = W - M > 0$). Summed on $0..M-1$ it gives $\bigl((M-1)(\mu-1) + d - 1\bigr)/2$ with $d = \gcd(M, W)$: the multiplier is $\mu$, not $W$. At $(7, 10)$ the skipped $3, 6, 9$ have $4$, $2$ and $0$ attained values above them, so this sum is $6$ while the staircase itself sums to $27 = 21 + 6$; at $(6, 10)$ the sums are $8$ and $23$. |
| **Seam-Carry & Horizon-Bit Quotients** | **All-Splits & Alias Selectors** | $(\eta, \xi) = (\lfloor u_r / 2^j \rfloor,\, \lfloor v_r / 3^{k_b} \rfloor)$ in $\Delta_r = \Delta_a + \Delta_b + \mu_a\eta + \mu_b\xi$, and $\delta = ((C + 3^k u) \gg m) \mathbin{\&} 1$. |

```bash
python3 methodologies/implicative_math_engine.py --lookup "FOUNDATIONAL-Q"
python3 methodologies/implicative_math_engine.py --one-object 7 10
python3 demonstrators/collatz_seam_carry_and_horizon_bit.py
```

### Quick Verification Questions
1. **Staircase & Omitted Digits Check**: At $(m, b) = (7, 10)$, what are the 7 values of $q(7, 10; x)$ on $x = 0..6$, what is their sum, and which 3 decimal digits are omitted?
2. **Pair Field Check**: On the $42$ off-diagonal pairs $(x, y)$ ($x \ne y \in 0..6$), why does $\Sigma(x, y) = q(x) + q(y)$ collide at `9`, and how does $\Delta(x, y) = q(y) - q(x)$ invert $(x, y)$?
3. **Hardware & `4096` Section Check**: What is `'Q' ^ 0x7F`, and how many of the `4096` linear `[7,4,3]` sections commute with cyclic difference $M$?
4. **Seam-Carry & Horizon-Bit Check**: Across a cut $r = ab$ at step $j$, how do [`MOD`](../MOD/MOD_DOSSIER.md) and `Q` express $\Delta_r$, and how does the horizon bit $\delta = ((C + 3^k u) \gg m) \mathbin{\&} 1$ select between $D$ and $D - \mu$?
5. **Centered Polynomial Fold $Q_o(T)$ & Quadratic Torus Lens Check**: On $u = (0, 1, 2, 3)$ ($N = 4$), why does $\gcd_m P_u(m) = 24$ become $\gcd_T Q_o(T) = 3$, and what is the smallest prime represented by $169x^2 + 9y^2$?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: The staircase is $(0, 1, 2, 4, 5, 7, 8)$, summing to semigroup genus $27 = (7-1)(10-1)/2$ and omitting **`{3, 6, 9}`**.
- **Answer 2**: $\Sigma(x, y)$ takes `14` values `{1..13, 15}` with fiber sizes `2, 4, 6` (`(1, 6)`, `(2, 5)`, `(3, 4)` and their reversals all sum to `9`). Adjoining $\Delta(x, y)$ recovers $q(x) = (\Sigma - \Delta)/2$ and $q(y) = (\Sigma + \Delta)/2$ uniquely across all `42` cells.
- **Answer 3**: `'Q'` (`0x51 = 81`) $\oplus$ `0x7F` $= \mathtt{0x2E}$ (`46 = '.'`, the radix point). Exactly **`1`** of the `4096` linear sections ($q_{\mathrm{sec}}$) commutes with cyclic difference $M$.
- **Answer 4**: [`MOD`](../MOD/MOD_DOSSIER.md) extracts $u_a = u_r \bmod 2^j$ and $v_b = v_r \bmod 3^{k_b}$, while `Q` extracts $\eta = \lfloor u_r / 2^j \rfloor$ and $\xi = \lfloor v_r / 3^{k_b} \rfloor$, giving $\Delta_r = \Delta_a + \Delta_b + \mu_a\eta + \mu_b\xi$. Because $\mu = 2^m - 3^k$ is odd, the two window candidates $D$ and $D - \mu$ in $(-k/3, \mu)$ have opposite parity, and since $C + 3^k u = 2^m v$, $\delta = ((C + 3^k u) \gg m) \mathbin{\&} 1 = v \bmod 2$ fixes $3^k \Delta \equiv \mu\delta - C \pmod{2\mu}$ ($\Delta = D$ when $D + \delta$ is odd, $\Delta = D - \mu$ when $D + \delta$ is even).
- **Answer 5**: In $Q_o(T) = \prod_{k=0}^3 (T + 6 - 4k)$, prime $3 \nmid 4$ keeps a complete residue system mod $3$ ($v_3 = 1$ preserved), whereas bad-arity prime $2 \mid 4$ collapses $4k \equiv 0 \pmod 4$ so odd $T + 6$ gives odd $Q_o(T)$ ($v_2 : 3 \to 0$). Under Cornacchia's descent on $169x^2 + 9y^2$ ($x, y \ge 1$), the smallest represented prime is $169(1)^2 + 9(4)^2 = 169 + 144 = 313$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [MOD (%)](../MOD/MOD_DOSSIER.md) · **[Foundational Core](../ALPHABET_DOSSIER_INDEX.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [R (Relation)](../R/R_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
