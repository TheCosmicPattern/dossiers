# `FOUNDATIONAL-MOD` (`MOD` / `%`) — Remainder, Period Folding & Quotient Kernel

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **Foundational Core** · ← [NOMINAL](../NOMINAL/NOMINAL_DOSSIER.md) \| [Q (Quotient)](../Q/Q_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **[TheCosmicPattern](https://github.com/TheCosmicPattern)** · **License**: **[Apache-2.0](../LICENSE)**  
> **Quick Lookup**: `python3 methodologies/implicative_math_engine.py --lookup "FOUNDATIONAL-MOD"` · **One-Object Specimen**: `python3 methodologies/implicative_math_engine.py --one-object 7 10`  
> **Companion Quotient Dossier**: [`Q/Q_DOSSIER.md`](../Q/Q_DOSSIER.md) · **Demonstrator**: [`demonstrators/collatz_seam_carry_and_horizon_bit.py`](../demonstrators/collatz_seam_carry_and_horizon_bit.py) · **Parameter-Free Continuum**: [`CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md`](../CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md)

---

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`FOUNDATIONAL-MOD`)**: `r(m, b; x) = (bx) mod m` projects integers onto `{0..m-1}` with retained kernel multiple `m * q(m, b; x) = bx - r(m, b; x)` so `q(m, b; x) = (bx - r(m, b; x)) / m`, and identifies run descent modulo `mu = W - M` as the canonical residue `Delta === -C * W^(-1) (mod mu)` (`'%' ^ 'Z' = 0x7F`, `alphabet_encoding_return`).
- **2026 Systems Context**: Underpins zero-outlier `.rxp13` per-row BF16 exponent winding (`base_r = min_exp + 8` + 2-bit `winding`, `13.125` bits/weight across 32 octaves with `0` outliers and `0` bit errors in [`demonstrators/lossless_bf16_weight_compression.py`](../demonstrators/lossless_bf16_weight_compression.py), eliminating the `0x3157 -> 0xB57F` `303.63x` sentinel sign-flip), sequence-valued $\mathbb{F}_q$ rotation multiplication (`0` integer multiplies), and division-free RNS schedules.
- **Concrete Picture (`Euclidean Division at (7, 10)`)**: At $30 = 10 \times 3$ and $m = 7$, the remainder $30 \bmod 7 = 2$ records intra-period phase while the kernel coordinate $28 = 7 \times 4 \in 7\mathbb{Z}$ holds the completed periods. Observing remainder `2` alone leaves `30, 16, 23, 2, ...` in one congruence fiber; adjoining the floor quotient $\lfloor y / 7 \rfloor$ (`4` vs. `2` vs. `3` vs. `0`) reconstructs $7 \cdot 4 + 2 = 30$.
- **Cross-Scene Verification & 7-Bit Mirror**: On `interaction_constitution:alphabet_encoding_return` ($\lvert K\rvert = 117$), case-family projection exhibits **Strict Refinement (`Obs 1 -/-> Obs 2`, `Obs 2 -> Obs 1`)** with `U = 1` unresolved alias, `E = 115` excluded states ($U + E = 116 = M(x)$), and **$\lvert N(R)\rvert = 7722$** forbidden `(Obs 1, Obs 2)` pairs. Under the 7-bit hardware involution, `0x25 ('%') ^ 0x7F = 0x5A ('Z')` (`37 + 90 = 127`), distinct from carrier exclusion $K \setminus H(x; J)$.

### Isolated Reduction vs. Split-Exact Formulation

| Dimension | Isolated Reduction | Split-Exact Formulation (`FOUNDATIONAL-MOD`) |
| :--- | :--- | :--- |
| **Remainder Projection (`x % m`)** | Evaluates `%` as a wrap-around reduction and omits completed multiples of $m$. | Retains the kernel multiple $m \cdot q(m, b; x) = bx - r(m, b; x) \in m\mathbb{Z}$ alongside [`Q/Q_DOSSIER.md`](../Q/Q_DOSSIER.md) without loss. |
| **Modular Addition (`(n + k) % m`)** | Reduces $r(n) + r(k)$ modulo $m$ without recording period wrap-around. | Couples remainder addition to the binary carry 2-cocycle $c(m, b; n, k) \in \{0, 1\}$ so $bx = m\,q + r$ remains exact across sums. |
| **Remainder Computation** | Relies on hardware `/` or `%` instructions to extract residues. | Evaluates remainder differences $-\bigl(\rho(m; u, h) - \rho(m; v, h)\bigr) = \sum_{j=1}^{m-1} \Xi(u, v, v+j)$ from 4-point step stencils with **zero `%` or `/`**. |
| **Parity, Cuts & Mass Residue** | Uses `x % 2` as an isolated branch and reduces modulo $2^L$ or $3^k$ separately. | Pairs $n(z) = -1 - z$ with $(q_2, r_2) = \mathrm{divmod}(x, 2)$ so $T(x) = q_2 + r_2(x+1)$, extracts cut starts $u_a = u_r \bmod 2^j$, and collapses $2^m \equiv 3^k \pmod \mu$ so $\Delta \equiv -C \cdot W^{-1} \pmod \mu$. |

- **Euclidean Witness Table (`y = 7*q + r` under modulo `7`)**: Remainder `y mod 7 = 2` holds on an infinite congruence class in $\mathbb{Z}$; adjoining $\lfloor y / 7 \rfloor$ separates `30` from alias `16`, while `3` and `21` lie outside the congruence class.

| Sample State ($y \in K$) | Observation 1 (Primary: $y \bmod 7$) | Observation 2 (Complementary: $\lfloor y/7 \rfloor$) | Classification |
| :--- | :--- | :--- | :--- |
| `30` | `2` | `4` | **Reference State** ($30 = 7 \cdot 4 + 2$, residue `2` with quotient `4`) |
| `16` | `2` | `2` | **Unresolved Alias** (matches $30 \bmod 7 = 2$; separated by quotient `2 != 4`) |
| `3` | `3` | `0` | **Excluded State** (distinct residue $3 \ne 2$ modulo `7`) |
| `21` | `0` | `3` | **Excluded State** (divisibility seam $21 \bmod 7 = 0 \ne 2$) |

---

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

For any modulus $m \in \mathbb{Z}_{>0}$, multiplier $b \in \mathbb{Z}_{\ge 1}$, and integer $x \in \mathbb{Z}$, Euclidean division decomposes $bx$ into remainder projection and quotient kernel:

$$bx \;=\; m \cdot q(m, b; x) \;+\; r(m, b; x), \qquad q(m, b; x) = \left\lfloor \frac{bx}{m} \right\rfloor \in \mathbb{Z}, \qquad r(m, b; x) = (bx) \bmod m \in \{0, 1, \dots, m-1\}.$$

| Specification Slot | Exact Mathematical Definition (`FOUNDATIONAL-MOD`) |
| :--- | :--- |
| **1. Identifier & Codeword Index** | `FOUNDATIONAL-MOD` (`MOD` / `%`) — Remainder, Period Folding & Quotient Kernel \| `[8,4,4]` codeword index `#2` (`0010`) |
| **2. 7-Bit ASCII Hardware Mirror** | `0x25` (`37` = `'%'`, `0b0100101`) $\oplus \mathtt{0x7F} = \mathtt{0x5A}$ (`90` = `'Z'`; `37 + 90 = 127`, bit weight `3 + 4 = 7`) |
| **3. Primary Carrier $K$ & Arithmetic Domain** | `interaction_constitution:alphabet_encoding_return` ($\lvert K\rvert = 117$, `U = 1`, `E = 115`) alongside Euclidean $\mathbb{Z}$ ($m > 0$) |
| **4. Role Observable & Variation** | $r(m, b; x) = (bx) \bmod m$; 4-point stencil $\sum_{j=1}^{m-1} \Xi(u, v, v+j) = -(\rho_u - \rho_v)$; mass-alias residue $D = (-C \cdot W^{-1}) \bmod \mu$ |
| **5. Forward Projection Map** | $r(m, b; x) = bx - m \lfloor bx / m \rfloor : \mathbb{Z} \twoheadrightarrow \mathbb{Z}/m\mathbb{Z}$ |
| **6. Right-Inverse Section ($r \circ s = \mathrm{id}$)** | $s(m; r) = r \in [0, m-1]$ (at $b = 1$) or $s(m, b; r) = (b^{-1} r) \bmod m$ (when $\gcd(m, b) = 1$) |
| **7. Retained Kernel Residual ($\ker(q; s)$)** | Period lattice $m\mathbb{Z}$ holding $m \cdot q(m, b; x) = bx - r(m, b; x)$, yielding [`Q`](../Q/Q_DOSSIER.md) upon division by $m$ |
| **8. Linear Annihilator & Implication** | $r(m, b; x + m) - r(m, b; x) = 0$; $c(n, k) + c(n+k, \ell) - c(n, k+\ell) - c(k, \ell) = 0$; `Obs 1 -/-> Obs 2`, `Obs 2 -> Obs 1` |
| **9. Closed-Form Triangles & Live CLI** | Remainder triangle $R(n, k) = n \bmod k$, quotient triangle $Q(n, k) = \lfloor n/k \rfloor$, divisibility seam $D(n, k) = [k \mid n]$, parity $n \bmod 2$ \| `--lookup "FOUNDATIONAL-MOD"` |

### Split-Exact Decomposition & Three-Part Reconstruction

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} \mathbb{Z} \underset{s}{\stackrel{r}{\rightleftarrows}} \mathbb{Z}/m\mathbb{Z} \longrightarrow 0, \qquad \ker(q; s) = m\mathbb{Z}, \qquad x \;=\; s(r(x)) \;+\; \underbrace{\bigl(x - s(r(x))\bigr)}_{m \cdot q(m, 1; x) \in \ker(q; s)}.$$

1. **Intra-period remainder**: $r(m, b; x) = (bx) \bmod m \in \{0, \dots, m-1\}$ (idempotent onto the canonical window).
2. **Completed period count**: $q(m, b; x) = \lfloor bx/m \rfloor \in \mathbb{Z}$.
3. **Product identity**: $m \cdot q(m, b; x) + r(m, b; x) = bx$ (neither projection is injective on $\mathbb{Z}$ alone; the pair $(q, r)$ is bijective onto the image of $x \mapsto bx$).

- **Idempotency & Modulus Nesting**: $(x \bmod m) \bmod m = x \bmod m$ holds for all $x$, with $m \bmod m = 0$. Sequential reductions satisfy $(x \bmod m_1) \bmod m_2 = x \bmod m_2$ for all $x$ **if and only if** $m_2 \mid m_1$; coprime moduli $(7, 10)$ instead form a $70$-cell CRT torus.

---

## 3. Ten Equivalent Representations, Carry Cocycle & Mass-Alias Residue

Across algebra, Fourier analysis, and combinatorics, $r(m, b; x)$ admits **10 equivalent forms**:

1. **Arithmetic Normal Form**:

$$r(m, b; x) \;=\; bx - m\left\lfloor \frac{bx}{m} \right\rfloor \;=\; bx - m \cdot q(m, b; x).$$

2. **Canonical Coset Representative in $\mathbb{Z}/m\mathbb{Z}$**: The unique $r \in \{0, 1, \dots, m-1\}$ with $bx - r \in m\mathbb{Z}$.
3. **Fractional-Part Sawtooth**:

$$r(m, b; x) \;=\; m \cdot \left\{\frac{bx}{m}\right\}, \qquad \{t\} := t - \lfloor t \rfloor \in [0, 1).$$

4. **Finite Discrete Fourier Expansion**: For $\omega = \exp(2\pi i / m)$,

$$r(m, b; x) \;=\; \frac{m-1}{2} \;-\; \sum_{j=1}^{m-1} \frac{\omega^{j b x}}{1 - \omega^{-j}}.$$

5. **Residue Character Sum**:

$$r(m, b; x) \;=\; \sum_{k=1}^{m-1} k \cdot \mathbf{1}_{bx \equiv k \pmod m} \;=\; \frac{1}{m}\sum_{k=1}^{m-1} k \sum_{j=0}^{m-1} \omega^{j(bx - k)}.$$

6. **Division-Free Four-Point Stencil ($\Xi$)**: For $F(u) = \lfloor(u+h)/m\rfloor$,

$$\Xi(u, v, w) \;:=\; F(u) - F(v) + F(w) - F(u - v + w) \;\in\; \{-1, 0, +1\},$$

   summing over nonzero shifts $j \in \{1, \dots, m-1\}$ recovers the exact remainder difference without `%` or `/`:

$$\sum_{j=1}^{m-1} \Xi(u, v, v+j) \;=\; -\bigl(\rho(m; u, h) - \rho(m; v, h)\bigr), \qquad \rho(m; u, 0) = u \bmod m.$$

7. **Cyclic Shift Operator on $\mathbb{C}^m$**: For $(S(m, b))(u, v) = [v \equiv u + b \pmod m]$, $r(m, b; x) = \sum_{u=0}^{m-1} u \cdot (S(m, b)^x e_0)(u)$.
8. **Rational Generating Function**:

$$\sum_{x=0}^{\infty} r(m, b; x)\, t^x \;=\; \frac{\sum_{x=0}^{m-1} r(m, b; x)\, t^x}{1 - t^m}.$$

9. **Carry Coboundary Potential**: $\bar{r}(x) = r(m, b; x)/m \in [0, 1)$ is the unique bounded 0-cochain on $\mathbb{Z}$ whose coboundary $\delta \bar{r}(n, k) = \bar{r}(n) + \bar{r}(k) - \bar{r}(n+k)$ equals the carry 2-cocycle $c(m, b; n, k) \in \{0, 1\}$.
10. **Base-$b$ Long-Division State**: From state $x \in \{0, \dots, m-1\}$, one base-$b$ division step emits digit $q(m, b; x) = \lfloor bx/m \rfloor$ and steps to remainder $r(m, b; x) = bx \bmod m$.

### 3.1 Carry Coboundary Identity
Splitting $b(n+k)$ across `Q` and `MOD` couples modular addition to $c(m, b; n, k) \in \{0, 1\}$:

$$r(m, b; n+k) \;=\; r(m, b; n) + r(m, b; k) - m \cdot c(m, b; n, k), \qquad q(m, b; n+k) \;=\; q(m, b; n) + q(m, b; k) + c(m, b; n, k),$$

$$c(m, b; n, k) \;=\; \left\lfloor \frac{r(m, b; n) + r(m, b; k)}{m} \right\rfloor \;=\; \begin{cases} 1 & \text{if } r(m, b; n) + r(m, b; k) \ge m, \\ 0 & \text{if } r(m, b; n) + r(m, b; k) < m. \end{cases}$$

### 3.2 Reflection Symmetry & Period Totals
For every $x \in \mathbb{Z}$, $r(m, b; -x) = 0$ if $m \mid bx$, and $m - r(m, b; x)$ otherwise. When $\gcd(m, b) = 1$:

$$\sum_{x=0}^{m-1} r(m, b; x) \;=\; \frac{m(m-1)}{2}, \qquad \sum_{x=0}^{m-1} q(m, b; x) \;=\; \frac{(m-1)(b-1)}{2}.$$

### 3.3 Chinese Remainder Theorem (CRT) Torus
When $\gcd(m, b) = 1$, $(x \bmod m,\, x \bmod b) \leftrightarrow x \bmod mb$ is a ring isomorphism $\mathbb{Z}/mb\mathbb{Z} \xrightarrow{\sim} (\mathbb{Z}/m\mathbb{Z}) \times (\mathbb{Z}/b\mathbb{Z})$. At $(m, b) = (7, 10)$, $10^{-1} \bmod 7 = 5$ and $7^{-1} \bmod 10 = 3$:

$$x \bmod 70 \;=\; \bigl(50 \cdot (x \bmod 7) \;+\; 21 \cdot (x \bmod 10)\bigr) \bmod 70.$$

### 3.4 Complete Period Table at $(m, b) = (7, 10)$

| Input $x \in \{0..6\}$ | Scaled $10x$ | Quotient $q(7, 10; x) = \lfloor 10x/7 \rfloor$ | Remainder $r(7, 10; x) = 10x \bmod 7$ | Euclidean Identity $7q + r = 10x$ | Complement $r(7, 10; 7-x)$ ($x > 0$) | Orbit Step $10^k \bmod 7$ |
| ---: | ---: | ---: | ---: | :--- | ---: | :--- |
| `0` | `0` | `0` | **`0`** | $7(0) + 0 = 0$ | `0` (seam) | Fixed zero $0 \mapsto 0$ |
| `1` | `10` | `1` | **`3`** | $7(1) + 3 = 10$ | $7 - 3 = 4$ ($x=6$) | $10^0 \equiv 1 \xrightarrow{\times 10} 3$ |
| `2` | `20` | `2` | **`6`** | $7(2) + 6 = 20$ | $7 - 6 = 1$ ($x=5$) | $10^2 \equiv 2 \xrightarrow{\times 10} 6$ |
| `3` | `30` | `4` | **`2`** | $7(4) + 2 = 30$ | $7 - 2 = 5$ ($x=4$) | $10^1 \equiv 3 \xrightarrow{\times 10} 2$ |
| `4` | `40` | `5` | **`5`** | $7(5) + 5 = 40$ | $7 - 5 = 2$ ($x=3$) | $10^4 \equiv 4 \xrightarrow{\times 10} 5$ |
| `5` | `50` | `7` | **`1`** | $7(7) + 1 = 50$ | $7 - 1 = 6$ ($x=2$) | $10^5 \equiv 5 \xrightarrow{\times 10} 1$ |
| `6` | `60` | `8` | **`4`** | $7(8) + 4 = 60$ | $7 - 4 = 3$ ($x=1$) | $10^3 \equiv 6 \xrightarrow{\times 10} 4$ |
| **Sum** | **`210`** | **`27`** $=\frac{(7-1)(10-1)}{2}$ | **`21`** $=\frac{7(7-1)}{2}$ | $7(27) + 21 = 189 + 21 = 210$ | **`21`** | Cycle $(1 \to 3 \to 2 \to 6 \to 4 \to 5 \to 1)$ |

Starting from $x = 1$, iterating $x \mapsto r(7, 10; x)$ steps through $(1, 3, 2, 6, 4, 5)$ and emits the quotient reptend $(q(1), q(3), q(2), q(6), q(4), q(5)) = (1, 4, 2, 8, 5, 7)$ ($142857 \times 7 = 999999$).

### 3.5 Two's-Complement Parity Transfer ($n(z) = -1 - z$) & Trajectory Cut Remainders
On $\mathbb{Z}$ (and $\mathbb{Z}_2$), signed bitwise complement $n(z) := \sim z = -1 - z$ satisfies $z + n(z) = -1$. Because $-1$ is odd, $(x \bmod 2) + (n(x) \bmod 2) = 1$: **one member of $\{x, n(x)\}$ is even**. With $(q, r) = \mathrm{divmod}(x, 2)$ ($x = 2q + r$, $r \in \{0, 1\}$), let $h(x)$ be half of that even member ([`general_mathematics_continuum.py`](../methodologies/general_mathematics_continuum.py), Pillar 8):

$$h(x) \;:=\; \begin{cases} x / 2 = q & \text{if } r = 0 \;\;(x \text{ even}), \\ n(x) / 2 = (-1 - x)/2 = -(q + 1) & \text{if } r = 1 \;\;(n(x) \text{ even}). \end{cases}$$

Subtracting $h(x)$ from $x$ and adding $h(x)$ to $n(x)$ transfers half of the even coordinate between $x$ and $n(x)$:

$$T(x) \;=\; x - h(x) \;=\; q + r(x + 1) \;=\; \begin{cases} x / 2 & (r = 0), \\ (3x + 1) / 2 & (r = 1), \end{cases} \qquad n(T(x)) \;=\; n(x) + h(x) \;=\; n(q) + r\,n(x).$$

- **Quotient-Parity Identity ($T(x) \bmod 2 = q \bmod 2$)**: Because $r(x + 1) = 2r(q + 1)$ is even for both $r \in \{0, 1\}$, $T(x)$ has the same parity as $q = \lfloor x / 2 \rfloor$.
- **Odd-Preimage Criterion ($3 \mid (-1 - x)$)**: Since $3(y + 1) = 2(x + 1) = -2\,n(x)$ and $\gcd(3, 2) = 1$, an odd integer $y$ with $T(y) = x$ exists **if and only if** $3 \mid (-1 - x)$ ($x \equiv 2 \pmod 3$), where $y = (2x - 1)/3$.
- **Trajectory Cut Remainders (`r = ab`)**: At any interior cut $j$ of an $m$-step run $r = ab$, `MOD` determines the local prefix start $u_a = u_r \bmod 2^j$ and local suffix arrival $v_b = v_r \bmod 3^{k_b}$, paired with [`Q`](../Q/Q_DOSSIER.md) carries $\eta = \lfloor u_r / 2^j \rfloor$ and $\xi = \lfloor v_r / 3^{k_b} \rfloor$ in $\Delta_r = \Delta_a + \Delta_b + \mu_a\eta + \mu_b\xi$.

### 3.6 Descent Modulo the Mass ($\Delta \equiv -C \cdot W^{-1} \pmod \mu$) & Placewise XOR Balance
For an $m$-step run taking $u + Wq$ to $v + Mq$ with $W = 2^m$, $M = 3^k$, positive mass $\mu = W - M > 0$, and offset $C = Wv - Mu$, the congruence $W \equiv M \pmod \mu$ identifies the binary and ternary scales modulo $\mu$ ([`demonstrators/collatz_seam_carry_and_horizon_bit.py`](../demonstrators/collatz_seam_carry_and_horizon_bit.py)):

1. **Mass-Alias Congruence**: From $W\Delta_u = \mu u - C$, every start $u + Wq$ in the congruence class satisfies $\Delta(u + Wq) = \Delta_u + \mu q$: the class's descents are the $\mu$-spaced aliases of one canonical residue $D \in \{0, 1, \dots, \mu - 1\}$:

$$D \;:=\; (-C \cdot W^{-1}) \bmod \mu, \qquad \Delta_u \;\equiv\; D \pmod \mu.$$

2. **Admissible Window and Sliver**: Because $\bar{\Delta} = \mu - \Delta_u > 0$ and $\Delta_u > -k/3$ hold at every positive-mass run, $\Delta_u$ lies in the interval $(-k/3, \mu)$ of length $\mu + k/3$. Whenever $1 \le D \le \mu - k/3$, $\Delta_u = D \ge 1$ holds unconditionally; a least start can fail to descend only inside the narrow sliver $D > \mu - k/3$ (fraction $k / (3\mu)$ of residues) or at $D = 0$. Across all `502,522` first crossings with $3 \le m \le 27$, zero lie in the sliver and $\Delta_u = D$ holds at every record (with selection inside the window determined by the horizon spill bit $\delta$ in [`Q/Q_DOSSIER.md`](../Q/Q_DOSSIER.md) §6.3).
3. **Three-Word Placewise XOR Balance & Closed-Form Front Mod-3 Carry**: Across places $0 \le j < m$, the binary start bits $b_j = (u \gg j) \mathbin{\&} 1$, step parities $r_j \in \{0, 1\}$, and prefix-arrival parities $\delta_j \in \{0, 1\}$ satisfy $b_j \oplus r_j \oplus \delta_j = 0$ at every place, so any linear parity check $H$ closes as $H(b) \oplus H(r) \oplus H(\delta_{\text{word}}) = 0$. Moreover, peeling the initial odd step of $r = (1) + s$ ($W_r = 2 W_s,\; M_r = 3 M_s$) yields the **closed-form front mod-3 carry** $t = ((-1)^m(u_s + 1)) \bmod 3 \in \{0, 1, 2\}$ satisfying $T(u_r) = u_s + W_s t$ and $3\Delta_r = 3\Delta_s - (u_s + 1) + \mu_r t$ ($t \in \{1, 2\}$ forces $\Delta_r \ge 1$ whenever $\mu_r \ge k + 1$).
4. **Wrap-Eliminating Complement Product $u(s, t) = t(s - t)$**: Evaluating $u(s, t) = t(s - t)$ on modular differences $(r - h) \bmod s$ eliminates the modular wrap-around discontinuity identically—$u(s, (r - h) \bmod s) = u(s, \lvert r - h\rvert)$ for all $0 \le r, h < s$—turning cyclic carry-shift $C(s, r, h) = h - ((r + h) \bmod s)$ into the centered discrete Dirichlet Green's kernel $C(s)^2 = \frac{s}{2}T(s)$ ([`demonstrators/dirichlet_greens_carry_and_schur_memory.py`](../demonstrators/dirichlet_greens_carry_and_schur_memory.py)).
5. **Scope Guard**: The congruence $\Delta_u \equiv -C \cdot W^{-1} \pmod \mu$, the window $(-k/3, \mu)$, the closed-form front carry $t$, and the placewise XOR balance hold at every finite length $m$; global termination above $\lvert x\rvert \le 2^{40}$ (alongside sliver emptiness as $m \to \infty$) remains open.

### 3.7 Sequence-Valued Finite Field $\mathbb{F}_q$ via String Rotation & Unique $q < b$ Self-Indexing
Whenever a prime $q$ has primitive root $b$ ($\operatorname{ord}_q(b) = q - 1$, $E := b^{q-1} - 1$, $R := E/q$), retaining the full cyclic remainder-quotient orbit turns length-$(q-1)$ base-$b$ digit strings $S_k := \operatorname{digits}_b(k R \bmod E)$ ($0 \le k < q$, with $S_0 = 0^{q-1}$ representing $E \equiv 0 \pmod E$) into a **finite field isomorphic to $\mathbb{F}_q$ whose elements are sequences** ([`demonstrators/spectral_deconvolution_and_secded_stream.py`](../demonstrators/spectral_deconvolution_and_secded_stream.py)):
1. **Zero-Multiply Field Operations**: Addition is epoch-wrapped digitwise carry addition modulo $E$; **multiplication of nonzero elements is $O(1)$ cyclic string rotation composition** $j + j' \bmod (q - 1)$ (`0` integer multiplies), since rotating $S_1$ left by $j$ places multiplies $R$ by $b^j \equiv k \pmod q$; and additive negation $-S_k$, digitwise $(b-1)$-complementation, and half-period rotation by $(q-1)/2$ coincide identically.
2. **Unique Self-Indexing Characterization ($q < b$)**: Sorting the nonzero sequences $S_1, \dots, S_{q-1}$ lexicographically gives leading digits $\lfloor b k / q \rfloor$ ($1 \le k \le q - 1$). Every nonzero sequence announces its own residue index $k$ via distinct leading digits **if and only if $q < b$** (for $q > b$, $q - 1 > b - 1$ forces a pigeonhole collision). In decimal ($b = 10$), **$q = 7$ is the unique prime** whose sequence-field self-indexes (`142857, 285714, 428571, 571428, 714285, 857142` $\leftrightarrow$ `1, 2, 4, 5, 7, 8`), with `[1..7] = [-3..3] + 4` shifting the balanced residue window onto the `[7,4,3]` binary column-address window by $(q + 1)/2 = 4$.

### 3.8 Universal Unit-Group Order Census $T(n, k)$, Prime-Delta Bridge $D(p, k)$ & `OMNI_MOD = 904,356,180` Wheel
Evaluating multiplicative order across all coprime units $a \in (\mathbb{Z}/n\mathbb{Z})^\times$ defines the **Unit-Group Order Census** $T(n, k) := \#\{a \in (\mathbb{Z}/n\mathbb{Z})^\times : \operatorname{ord}_n(a) = k\}$ ($1 \le k \le \lambda(n)$, verified in [`demonstrators/prime_constants_lenses_and_ideal_splitting.py`](../demonstrators/prime_constants_lenses_and_ideal_splitting.py)):
1. **Abelian Order Surplus & Cyclic Characterization**: Every $n \ge 2$ satisfies $\Delta_n(k) := T(n, k) - \varphi(k)[k \mid \lambda(n)] \ge 0$ across all $1 \le k \le \lambda(n)$, with $\Delta_n(k) = 0$ identically **if and only if** $(\mathbb{Z}/n\mathbb{Z})^\times$ is cyclic ($n \in \{2, 4, p^e, 2p^e\}$).
2. **Forbidden `(0, 1)` Transition & Bitwise XOR Sylow-2 Law**: Because $\varphi(k + 1) = 1$ holds only at $k + 1 = 2$, the adjacent transition $\bigl(T(n, k),\, T(n, k + 1)\bigr) = (0, 1)$ **never occurs for any $k \ge 2$** across any modulus $n$. Moreover, the bitwise XOR across the entire row vanishes ($\bigoplus_{k=1}^{\lambda(n)} T(n, k) = 0$) **if and only if** the Sylow-2 subgroup of $(\mathbb{Z}/n\mathbb{Z})^\times$ has order $2$ ($v_2(\varphi(n)) = 1$, i.e., $\mathrm{Syl}_2 \cong C_2$).
3. **Prime-Delta Ramp Bridge $D(p, k)$**: Subtracting the cyclic prime-field order census $T(p, k) = \varphi(k)[k \mid p - 1]$ from the descending linear ramp $(p - k)$ defines:

$$D(p, k) \;:=\; (p - k) \;-\; \varphi(k)\,[k \mid p - 1] \qquad (1 \le k \le p - 1), \qquad \sum_{k=1}^{p-1} D(p, k) \;=\; \frac{p(p-1)}{2} - (p - 1) \;=\; \frac{(p - 1)(p - 2)}{2},$$

   giving exact row $D(5, \cdot) = (3, 2, 2, -1)$ ($D(5, 4) = 1 - \varphi(4) = -1$) and $D(7, \cdot) = (5, 4, 2, 3, 2, -1)$.
4. **Prime-Base `(3, 13, 31, 137)` CRT & `OMNI_MOD = 904,356,180` Wheel**: Cross-evaluating modulo $(3, 13, 31, 137)$ yields CRT period $M_{\mathrm{CRT}} = 165{,}633 = \mathtt{5A510}_{13}$, while $\operatorname{lcm}(210, 39, 31, 4, 9, 169, 137) = 904{,}356{,}180 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13^2 \cdot 31 \cdot 137$ has exact Euler totient $\varphi(\mathrm{OMNI\_MOD}) = 183{,}306{,}240$ (`20.2693%` wheel density, eliminating `79.7307%` of integers by residue coprimality).

---

## 4. Ambiguity Resolution, Boundary Cases & Scope Limits

On a single period $\{0, \dots, m-1\}$ ($\gcd(m, b) = 1$), $r(m, b; x)$ is a bijection onto $\{0, \dots, m-1\}$; on the $m \times m$ product grid, only $m$ diagonal pairs $(q(x), r(x))$ satisfy $mq + r = bx$, leaving $m(m-1) = 42$ forbidden $(q, r)$ pairs at $(7, 10)$. Over $\mathbb{Z}$, every congruence class has infinite fiber until paired with `Q`. On `interaction_constitution:alphabet_encoding_return` ($\lvert K\rvert = 117$), Observation 1 leaves `U = 1` alias (`E = 115` excluded, $\lvert N(R)\rvert = 7722$), and Observation 2 reduces $U$ to `0`.

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`FOUNDATIONAL-MOD`) |
| :--- | :--- | :--- |
| **Excluded State** | Elements ruled out by the declared congruence or primary lens ($K \setminus H(x; a)$) | $\lvert K \setminus H\rvert = m - 1$ on $\{0..m-1\}$, `42` on $7 \times 7$, `E = 115` on `alphabet_encoding_return` |
| **Unresolved Alias** | Distinct states sharing $r(m, b; x) = r(m, b; x')$ or mass residue $D \equiv \Delta \pmod \mu$ | Adjoining [`Q`](../Q/Q_DOSSIER.md) reduces $U(x; \{\mathrm{MOD}, \mathrm{Q}\})$ to `0`; `U = 1` on `alphabet_encoding_return` |
| **Impossible Joint Pair** | Cartesian `(q, r)` or `(Obs 1, Obs 2)` pairs forbidden by $m q + r = bx$ | `42` impossible `(q, r)` pairs in $7 \times 7$; $\lvert N(R)\rvert = 7722$ on `alphabet_encoding_return` |
| **Balanced Zero** | Period invariance, carry 2-cocycle closure, and $b \oplus r \oplus \delta_{\text{word}} = 0$ | $r(x+m) - r(x) = 0$ and $c(n,k) + c(n+k,\ell) - c(n,k+\ell) - c(k,\ell) = 0$ |
| **Omitted Kernel Residual** | Kernel multiple $m \cdot q(m, b; x) = bx - r(m, b; x) \in m\mathbb{Z}$ | Dividing kernel multiple by $m$ recovers `Q = (bx - r)/m` |
| **Unavailable / Out-of-Domain** | Explicit unavailable tag `(0, unavailable)` at modulus $m = 0$ ($x \bmod 0$) | Preserved as undefined rather than coerced to numeric `0` |
| **Bitwise Complement & Domain-Extension Guard** | 7-bit ASCII flip `0x25 ('%') ^ 0x7F = 0x5A ('Z')` vs. infinite-domain extension $K \hookrightarrow \mathbb{Z}$; 12-bit concept mask `0xD77` (`512/4096` closures) | Petrie cycle $10^k \bmod 7 = (1\to 3\to 2\to 6\to 4\to 5)$ locks `[7,4,3]` & `[8,4,4]` only at $\mathrm{lcm}(3,4,6)=12$; sliver emptiness above $m = 27$ is open; see [`GENERAL_CONTINUATION...`](../CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md) & [`IMPLICATION_4096...`](../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md) |

---

## 5. Related Dossiers, Closed-Form Staircase Laws & Quick Verification

- **Foundational & Symbol Cross-Links**: [`Q/Q_DOSSIER.md`](../Q/Q_DOSSIER.md), [`OFFSET/OFFSET_DOSSIER.md`](../OFFSET/OFFSET_DOSSIER.md), [`ORDER/ORDER_DOSSIER.md`](../ORDER/ORDER_DOSSIER.md), [`R/R_DOSSIER.md`](../R/R_DOSSIER.md), [`RESIDUAL/RESIDUAL_DOSSIER.md`](../RESIDUAL/RESIDUAL_DOSSIER.md), [`LAT-M`](../FIELDS/05_NOTATION/LAT_M_DOSSIER.md), [`LAT-B`](../FIELDS/02_LOGIC_AND_COMPOSITION/LAT_B_DOSSIER.md), [`LAT-U`](../FIELDS/06_DESCRIPTION/LAT_U_DOSSIER.md), [`OPERATORS/OP_08_PERCENT_MOD_RESIDUE_DOSSIER.md`](../OPERATORS/OP_08_PERCENT_MOD_RESIDUE_DOSSIER.md), [`METHODS.md`](../METHODS.md).

### Related Integer Triangles & Closed-Form Staircase Laws

| Integer Triangle / Sequence Family | Role Relative to `MOD` | Closed-Form Formula & Exact Identity |
| :--- | :--- | :--- |
| **Euclidean Remainder Triangle** | **Primary `MOD` Table** | $R(n, k) = n \bmod k = n - k\lfloor n/k \rfloor$ ($1 \le k \le n$), unscaled phase $r(k, 1; n)$. |
| **Euclidean Quotient Triangle** | **Retained Kernel Partner (`Q`)** | $Q(n, k) = \lfloor n/k \rfloor = q(k, 1; n)$, satisfying $k \cdot Q(n, k) + R(n, k) = n$. |
| **Divisibility Incidence Matrix** | **Zero-Remainder Seam ($r = 0$)** | Inverse Möbius matrix $D(n, k) = [k \mid n] = [n \bmod k = 0]$ with prefix-sum factorization $Q = S D$. |
| **Binary Parity Sequence** | **Two's-Complement Split (`mod 2`)** | Period-2 residue $r(2, 1; n) = n \bmod 2 \in \{0, 1\}$, satisfying $(n \bmod 2) + ((-1 - n) \bmod 2) = 1$. |
| **Mass-Alias Descent Residue** | **Congruence Class Descent (`mod mu`)** | $D = (-C \cdot W^{-1}) \bmod \mu \in [0, \mu)$ ($\mu = 2^m - 3^k > 0$), with $\Delta(u + Wq) = \Delta_u + \mu q$. |
| **Reflected Intra-Block Remainder** | **Reversed Period Orientation** | $\bar{R}(n, k) = k - 1 - (n \bmod k)$, satisfying $(n \bmod k) + \bar{R}(n, k) = k - 1$ across every block. |

```bash
python3 methodologies/implicative_math_engine.py --lookup "FOUNDATIONAL-MOD"
python3 methodologies/implicative_math_engine.py --one-object 7 10
python3 demonstrators/collatz_seam_carry_and_horizon_bit.py
```

### Quick Verification Questions
1. **Whole Reconstruction Check**: At $(m, b) = (7, 10)$ and $x = 3$, what are $r = 10x \bmod 7$, $q = \lfloor 10x/7 \rfloor$, and $7q + r$?
2. **Impossible Joint Pair Check**: In the $7 \times 7$ grid of attained $(q, r)$ marginals on $x \in \{0..6\}$, how many pairs occur and how many are forbidden?
3. **Hardware Mirror & Die Equator Check**: What is `'%' ^ 0x7F`, and what 6-cycle does $10^k \bmod 7$ trace on a standard 6-sided die ($f + f_{\mathrm{opp}} = 7$)?
4. **Complement-Transfer & Mass-Alias Check**: Given $(q, r) = \mathrm{divmod}(x, 2)$ and $n(x) = -1 - x$, how does $T(x) = x - h(x)$ simplify, and why does $\Delta_u \equiv -C \cdot W^{-1} \pmod \mu$ hold on any positive-mass run $\mu = W - M > 0$?
5. **Unit-Group Order Census & Prime-Delta Check**: Why can $(T(n, k), T(n, k+1)) = (0, 1)$ never occur for $k \ge 2$, when does $\bigoplus_k T(n, k) = 0$, and what is row $D(5, 1..4)$?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $r = 30 \bmod 7 = 2$, $q = \lfloor 30/7 \rfloor = 4$, and $7(4) + 2 = 30 = 10(3)$.
- **Answer 2**: Seven pairs $(q(x), r(x))$ satisfy $7q + r = 10x$, leaving $49 - 7 = 42 = m(m-1)$ forbidden `(q, r)` pairs.
- **Answer 3**: `'%'` (`0x25 = 37`) $\oplus$ `0x7F` $= \mathtt{0x5A}$ (`90 = 'Z'`, `37 + 90 = 127`). On a standard 6-sided die, $10^k \bmod 7$ steps around the Petrie equator $1 \to 3 \to 2 \to 6 \to 4 \to 5$, never stepping directly to an opposite face $7 - f$.
- **Answer 4**: $T(x) = q + r(x + 1)$ with odd-preimage criterion $3 \mid (-1 - x)$. From $W\Delta_u = \mu u - C$, reducing modulo $\mu = W - M$ annihilates $\mu u$ and leaves $W\Delta_u \equiv -C \pmod \mu$; since $\gcd(W, \mu) = \gcd(2^m, 2^m - 3^k) = 1$, $\Delta_u \equiv -C \cdot W^{-1} \pmod \mu$ (for example at $(W, M, u, v, C) = (128, 81, 7, 5, 73)$, $\mu = 47$, $128 \equiv 34 \pmod{47}$, $34^{-1} \equiv 36 \pmod{47}$, and $(-73 \cdot 36) \bmod 47 = 2 = \Delta_u$).
- **Answer 5**: Any element of order $k + 1 \ge 3$ generates $\varphi(k + 1) \ge 2$ distinct elements of order $k + 1$, so $T(n, k + 1) > 0 \implies T(n, k + 1) \ge \varphi(k + 1) \ge 2 \ne 1$. Bitwise XOR $\bigoplus_k T(n, k) = 0$ holds iff $v_2(\varphi(n)) = 1$ ($\mathrm{Syl}_2((\mathbb{Z}/n\mathbb{Z})^\times) \cong C_2$, pairing $T(n, 1) = 1$ with $T(n, 2) = 1$ while all higher order counts are even multiples). At $p = 5$, $D(5, 1..4) = (4 - 1,\, 3 - 1,\, 2 - 0,\, 1 - 2) = (3, 2, 2, -1)$, summing to $6 = (5-1)(5-2)/2$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [NOMINAL](../NOMINAL/NOMINAL_DOSSIER.md) · **[Foundational Core](../ALPHABET_DOSSIER_INDEX.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [Q (Quotient)](../Q/Q_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
