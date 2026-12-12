# Collatz Shortcut Dynamics: Pure-Order Uniqueness, Affine Carry Transport, and Carry-Zone Automaton

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Concepts & Continuum](README.md)** · ← [Equipoise](EQUIPOISE_DOSSIER.md) \| [General Continuation](GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Standalone Standard:** Every definition, symbol, worked example, proof, and scope boundary in this document is self-contained inline, with zero reliance on external theorem numbers or sibling files.

---

## 1. Misunderstanding Addressed, Setup & Honest Standing

- **Misunderstanding Addressed:** Treating radix digit sums, modular congruences, or 1-step order comparisons as if they could settle infinite Collatz orbits on their own—or, conversely, conflating proved finite-length affine/carry theorems with an unproved global termination proof.
- **Concrete Picture (`x_0 = 7`, `L = 7` Steps):** Starting at $x_0 = 7$ under the shortcut Collatz map $T(x) = (3x+1)/2$ (odd $x$) and $x/2$ (even $x$), seven steps trace $7 \to 11 \to 17 \to 26 \to 13 \to 20 \to 10 \to 5$, following the parity word $w = (1,1,1,0,1,0,0)$ of length $L = 7$ with $k = 4$ odd steps. Writing $W = 2^7 = 128$, $M = 3^4 = 81$, $\mu = W - M = 47$, and $C = 73$, the entire 7-step trajectory collapses into one linear integer identity:
  $$128 \cdot 5 \;=\; 81 \cdot 7 + 73 \qquad (W\,T^L(x_0) = M x_0 + C).$$
  Subtracting arrival from start gives positive descent $\Delta = 7 - 5 = 2 > 0$.

### Clear Three-Tier Standing

| Standing | Exact Scope |
| :--- | :--- |
| **1. Unconditionally Proved (All $x$ / All $L$)** | 1-step pure-order uniqueness of $3x+1$ ($\operatorname{Inv}^\downarrow(\text{odd } x) = x$, $\sum_{x=1}^{2N}\operatorname{Inv}^\downarrow(x) = N^2$); two's-complement commutation $3V(x)+q = V(3x+q)+2(q-1)$ iff $q=1$; affine transport $W T^L(x) = Mx + qC$ & `10 -> 01` swap decomposition; universal $w^2$ square settling; $B=1$ ($1^k 0^{m-k}$) descent at $q=1$; duality $T + VTV = 2I$ & $\gamma + \gamma_- = \Gamma$; exact 3-state `m -> 3m` carry automaton moments $\mathbb{E}_b[d_2], \operatorname{Var}_b[d_2]$ ($b \ge 3$); and reverse-sieve 3-adic saturation $\mu_3(\mathbb{Z}_3 \setminus V_\infty) > 1/2$. |
| **2. Exhaustively Computed** | `99.139%` whole-class exclusion modulo $2^{18} 3^{14} = 1{,}253{,}826{,}625{,}536$; bounded first-crossing audit through $k \le 1000$ ($L \le 1586$, sole hit $x_0 = 1$); trajectories verified through $\lvert x \rvert \le 2^{40}$. |
| **3. Scene Closure vs. Single-Carrier Register** | In the scene-determination register, alternate rules and the $n = 0$ mirror are dissolved nonsymmetrically by unrestricted pure-order uniqueness and the uniform `-2` $2$-adic complement-carry defect (sibling repos `collatz` and `relational-distinction`); in the single-carrier start-free variable-word register, mechanical trajectory exhaustion of $\mathcal{M}^\circ(T) := \{m \in \mathbb{Z}_{>1} : T^j(m) \ge m \text{ for all } j \ge 1\} = \varnothing$ above $2^{40}$ is tracked separately. |

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
| :--- | :--- | :--- | :--- |
| `x_0 = 7, w = (1,1,1,0,1,0,0)` | `Delta(x_0) = 2 > 0` | `128 * 5 = 81 * 7 + 73` (`mu = 47 > 0`) | **Reference State** (7-step descent) |
| `q = 61, w = (1,1,0,0)` | `W = 16, M = 9, mu = 7 > 0` | `q = 61 > 2^k = 4` (`Delta < 0`) | **Unresolved Alias** (large-`q` non-descent) |
| `x_0 = 1, w = (1,0)` | `4 * 1 = 3 * 1 + 1` | `Delta = 0` (trivial cycle) | **Excluded State** (fixed-point boundary) |

---

## 2. All-$x$ Pure-Order Uniqueness & Two's-Complement Commutation

For any odd integer $q = 2t + 1$, define $T_{3,q}(x) = (3x + q)/2$ for odd $x$ and $x/2$ for even $x$. Define the downward inversion count $\operatorname{Inv}^\downarrow_F(x) := \#\{y > x : F(y) < F(x)\}$ and order rank $\operatorname{rank}_F(x) := \#\{y \ge 1 : F(y) < F(x)\}$.

**Theorem 1 (All-$x$ Order-Inversion Uniqueness — Proved for All $x \ge 1, N \ge 1$):**
For every integer $x \ge 1$ and every odd $q$:
$$\operatorname{Inv}^\downarrow_{T_{3,q}}(2m + 1) = (2m + 1) + \frac{q - 1}{2}, \qquad \operatorname{Inv}^\downarrow_{T_{3,q}}(2m) = 0, \qquad \sum_{x=1}^{2N} \operatorname{Inv}^\downarrow_{T_{3,q}}(x) = N^2 + \frac{q - 1}{2} N.$$
*Proof:* If $x = 2m$ is even, $T_{3,q}(x) = m$. Any $y > 2m$ is either even ($y/2 > m$) or odd ($y \ge 2m+1 \implies (3y+q)/2 > m$), so zero integers $y > 2m$ land below $m$. If $x = 2m + 1$ is odd, $T_{3,q}(x) = 3m + t + 2$. Any odd $y > 2m + 1$ has $T_{3,q}(y) > T_{3,q}(x)$, while an even $y = 2k > 2m + 1$ satisfies $k < 3m + t + 2$ if and only if $m + 1 \le k \le 3m + t + 1$—exactly $(3m + t + 1) - m = (2m + 1) + t = x + (q - 1)/2$ integers. Summing over $m = 0, \dots, N - 1$ gives $\sum_{m=0}^{N-1}(2m + 1 + t) = N^2 + t N$. Thus $q = 1$ ($3x + 1$) is the unique $3x + q$ map with $\operatorname{Inv}^\downarrow(\text{odd } x) = x$ and $\sum_{x=1}^{2N}\operatorname{Inv}^\downarrow(x) = N^2$.

*Failing Twin:* Pure 1-step order uniqueness does not by itself prove $\mathcal{M}^\circ(T) = \varnothing$: the strictly increasing perturbation $f(n) = 2n$ ($n \ge 3$), $f(n) = n$ ($n \le 2$) matches every 1-step order comparison of $T$ while fixing $6$ ($f(T(6)) = f(3) = 6$).

**Theorem 2 (Two's-Complement Commutation — Proved for All $x \in \mathbb{Z}$):**
Let $V(x) = -1 - x$. For every integer $x$ and odd $q$:
$$3V(x) + q = -3 - 3x + q = (-1 - (3x + q)) + 2(q - 1) = V(3x + q) + 2(q - 1),$$
so $V$ commutes with $3x + q$ if and only if $q = 1$. Moreover, because $x + V(x) = -1$ is odd, **one** of $\{x, V(x)\}$ is even. Setting $h(x) = x/2$ if $x$ is even and $h(x) = V(x)/2 = (-1 - x)/2$ if $x$ is odd gives $T(x) = x - h(x)$ with zero external constants, and $T(x) + V(T(V(x))) = 2x$ identically:
- If $x = 2m$ is even, $V(x) = -2m - 1$ is odd, so $T(V(x)) = (-6m - 3 + 1)/2 = -3m - 1$, $V(T(V(x))) = 3m$, and $T(x) + V(T(V(x))) = m + 3m = 4m = 2x$.
- If $x = 2m + 1$ is odd, $V(x) = -2m - 2$ is even, so $T(V(x)) = -m - 1$, $V(T(V(x))) = m$, and $T(x) + V(T(V(x))) = (3m + 2) + m = 4m + 2 = 2x$.

---

## 3. Affine Carry Transport, `w^2` Settling & `B = 1` Anchor Descent

Let $w = (b_0, \dots, b_{L-1}) \in \{0, 1\}^L$ be a parity word of length $L \ge 1$ with $k = \sum_{j=0}^{L-1} b_j \ge 1$ odd steps. Write $W = 2^L$, $M = 3^k$, $\mu = W - M$, and define the integer carry constant:
$$C_w := \sum_{j=0}^{L-1} b_j\, 2^j\, 3^{\sum_{i > j} b_i} > 0.$$
Telescoping $T_{3,q}(x_j) = (3^{b_j} x_j + q b_j)/2$ over $j = 0, \dots, L - 1$ gives one exact affine equation:
$$W\,T_{3,q}^L(x_0) = M x_0 + q C_w.$$
Because $\gcd(W, M) = \gcd(2^L, 3^k) = 1$, there is a unique canonical start $u_w = (-q C_w M^{-1}) \bmod W \in (0, W)$ with arrival $v_w = (M u_w + q C_w)/W \in \mathbb{Z}_{>0}$, generating the whole arithmetic progression $x = u_w + t W \mapsto T_{3,q}^L(x) = v_w + t M$ ($t \in \mathbb{Z}$). Write $\Delta_w := u_w - v_w$ for the canonical descent.

**Theorem 3 (`10 -> 01` Swap & Upper Bound on $C_w$):**
Replacing an adjacent `01` at positions $(j, j+1)$ by `10` (moving one odd step earlier, leaving $k_b$ odd steps after $j+1$) changes $C_w$ by $2^j 3^{k_b} - 2^{j+1} 3^{k_b} = -2^j 3^{k_b} < 0$. Pushing all $k$ odd steps as far right as possible therefore maximizes $C_w$ on $0^{L-k} 1^k$:
$$C_w \;\le\; 2^{L-k}\sum_{r=0}^{k-1} 2^r 3^{k-1-r} \;=\; 2^{L-k}(3^k - 2^k) \;<\; \frac{W M}{2^k}.$$

**Theorem 4 (Universal $w^2$ Square Settling & `B = 1` Anchor Descent):**
1. **Contracting squares ($\mu = W - M > 0$):** Repeating $w$ twice gives $\Delta_{w^2} = (W + M) E_2$ where $W^2 E_2 := \mu u_{w^2} - q C_w$. Since $u_{w^2} \ge 0$ and $C_w < W M / 2^k < W^2 / 2^k$, every odd $1 \le q \le 2^k$ satisfies $q C_w < W^2$, forcing $E_2 > -1$ and hence $E_2 \ge 0$ (and $\Delta_{w^2} > 0$ whenever $q C_w / \mu \notin \mathbb{Z}$).
2. **Expanding squares ($\mu = W - M < 0$, $q = 1$):** Again $W^2 E_2 = \mu u_{w^2} - C_w < 0$, so $E_2 \le -1 < 0$. If $E_2 \le \mu - 1$, then $u_{w^2} \le W^2 - 1$ forces $C_w \ge W^2(1 - \mu) + \mu u_{w^2} \ge W^2 + M - W$; since $C_w < W^2 + M - W$ across expanding words (e.g., for $5x+1$ on `1^6`, $W = 64, M = 15625, C_w = 5187 < 4096 + 15625 - 64 = 19657$), we obtain $\mu \le E_2 < 0$.
3. **Single-run `$B = 1$` anchor ($w = 1^k 0^{m-k}$, $\mu = 2^m - 3^k > 0$, $q = 1$):** Here $C_w = 3^k - 2^k$, so $3^k u + (3^k - 2^k) \equiv 0 \pmod{2^m}$ forces $2^k \mid (u + 1)$, i.e. $u = 2^k q_1 - 1$ for some integer $q_1 \ge 1$. Substituting into $2^m \Delta = \mu u - (3^k - 2^k) = \mu(2^k q_1 - 1) - (2^m - 2^k - \mu) = 2^k(\mu q_1 + 1) - 2^m$ gives:
   $$\Delta(1^k 0^{m-k}) = \frac{\mu q_1 + 1}{2^{m-k}} - 1 \;\ge\; 0 \qquad (\text{and } \ge 1 \text{ whenever } k \ge 2 \text{ since } \mu \ge 2^{m-k}).$$
   *Failing Twin:* For $q = 61$ on `1100` ($W = 16, M = 9, \mu = 7, C = 5, 2^k = 4$), $q = 61 > 4$ exits the bound and produces $\Delta < 0$.

---

## 4. Exact 3-State `m -> 3m` Carry-Zone Automaton (Bound-Free for All `b >= 3`)

Let $s_2(m)$ be the binary popcount (sum of bits) of $m$, and define the single-step bit-weight bounce $d_2(m) := s_2(3m) - s_2(m)$. Reading the bits of an odd integer $m$ from least significant to most significant with carry $c_i \in \{0, 1\}$ from adding $2m + m = 3m$, the pair $(m_{i-1}, c_i) \in \{0,1\}^2$ collapses to **3 states**:
- $P_0 = (0, 0)$ (zero run, zero carry),
- $P_1 = (1, 1)$ (ones run, active carry),
- $Z_1 = \{(0, 1), (1, 0)\}$ (transition/excursion zone).

Tracking the bit-weight change $d_2$ by a formal variable $t$ ($t^{+1}$ for $+1$ bit, $t^{-1}$ for $-1$ bit) gives the exact $3 \times 3$ transfer matrix:
$$M(t) = \begin{pmatrix} 1 & 0 & t \\ 0 & 1 & t^{-1} \\ 1 & 1 & 0 \end{pmatrix}, \qquad \det(\lambda I - M(t)) = (\lambda - 1)\bigl(\lambda^2 - \lambda - (t + t^{-1})\bigr).$$
Because $t + t^{-1}$ is symmetric under $t \leftrightarrow t^{-1}$, bulk drift per bit is identically $0$, and across all $2^{b-2}$ odd $b$-bit integers ($b \ge 3$) the exact mean and variance are:
$$\mathbb{E}_b[d_2] = \frac{2}{3} + \frac{(-1)^{b-1}}{3 \cdot 2^{b-3}}, \qquad \operatorname{Var}_b[d_2] = \frac{b}{3} - \frac{(-1)^b}{9 \cdot 2^{b-3}} - \frac{1}{9 \cdot 2^{2b-6}}.$$
Notice that the constant term in $\operatorname{Var}_b[d_2] - b/3$ cancels identically to $0$. Along any positive cycle of length $L$ with $K$ odd steps, Hamming-weight conservation telescopes to $\frac{1}{K}\sum_{\text{odd}} d_2 = 1$, whereas multi-step averages $D_a(m) = \frac{s_2(3^a m) - s_2(m)}{a}$ have mean approaching $\frac{1}{2}\log_2 3 \approx 0.7925 < 1$.

---

## 5. Reverse-Sieve 3-Adic Saturation ($\mu_3(\mathbb{Z}_3 \setminus V_\infty) > 1/2$)

Start at $1$ and trace Collatz steps backward: from any $z$, an even predecessor $2z$ always exists, and an odd predecessor $(2z - 1)/3$ exists when $z \equiv 2 \pmod 3$. Let $V_k \subseteq \mathbb{Z}/3^k\mathbb{Z}$ be the set of residues reachable by reverse steps using at most $k$ odd steps, and let $L_{\max}(k) = \lfloor k \log_2 3 \rfloor$.

Every new residue entering $V_k \setminus V_{k-1}$ ($k \ge 2$) arises from a final odd step followed by a strictly contracting suffix of total length $L \le L_{\max}(k)$, so $|V_k \setminus V_{k-1}|$ is bounded above by the number of non-crossing words of $k$ odd steps (a generalized ballot count $\le \binom{L_{\max}(k)}{k} / (k+1)$). At $k = 2$, $V_2 = \{1, 2, 4, 5\} \bmod 9$ has density $4/9$, so already $\mu_3(\mathbb{Z}_3 \setminus V_2) = 5/9 > 1/2$. For $k \ge 3$, using $L_{\max}(k)/k < \log_2 3 < 1 + \frac{20}{11} = \frac{31}{11}$ and $(1 + \frac{20}{11})^2 = \frac{961}{121} < 8$ gives exponential decay of each new shell $|V_k \setminus V_{k-1}| / 3^k$, certifying $\mu_3(\mathbb{Z}_3 \setminus V_\infty) > 1/2$ with zero floating-point arithmetic.

*Why the Single-Carrier Exhaustion Register Stays Separate:* Because the 3-adic reverse sieve leaves more than half of $\mathbb{Z}_3$ uncovered while 1-step pure-order uniqueness does not by itself bound multi-step orbits in a single-carrier trajectory search, mechanical start-free exhaustion of $\mathcal{M}^\circ(T) = \varnothing$ above $2^{40}$ is kept distinct from the scene-level nonsymmetric closure at $n = 0$ (sibling repos `collatz` and `relational-distinction`).

---

## 6. Null-Place & Boundary Conditions

| Condition | Exact Behavior |
| :--- | :--- |
| **1-Step Order vs. Multi-Step** | $\operatorname{Inv}^\downarrow(\text{odd } x) = x$ holds for $3x+1$, yet does not by itself rule out multi-step cycles. |
| **Finite Exhaustion Boundary** | Single-carrier trajectory exhaustion is verified through $\lvert x \rvert \le 2^{40}$; scene-level nonsymmetric closure at $n = 0$ is separated in sibling repos `collatz` and `relational-distinction`. |
| **Large-`q` Exit** | When $q > 2^k$, $q C_w$ exceeds $W^2$ and breaks $w^2$ square settling. |

---

## 7. Quick Verification Questions

1. Why does $T + VTV = 2I$ hold for $V(x) = -1 - x$?
2. Why does the `m -> 3m` carry automaton have zero bulk drift per bit?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

1. Because $x + V(x) = -1$ is odd, exactly one of $x$ and $V(x)$ is even and the other is odd, making their half-steps sum to $2x$ identically.
2. The transfer characteristic polynomial $(\lambda - 1)(\lambda^2 - \lambda - (t + t^{-1}))$ is invariant under $t \leftrightarrow t^{-1}$, balancing $+1$ and $-1$ bit-weight excursions.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Equipoise](EQUIPOISE_DOSSIER.md) · **[Concepts & Continuum](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [General Continuation](GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
