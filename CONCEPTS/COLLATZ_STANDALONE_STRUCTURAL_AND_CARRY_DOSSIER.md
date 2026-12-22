# Collatz Shortcut Dynamics: Pure-Order Uniqueness, Affine Carry Transport, and Carry-Zone Automaton

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Concepts & Continuum](README.md)** · ← [DTT & Topos](DTT_TOPOS_AUGMENTATION_AND_OPERATOR_DISSOLUTION_DOSSIER.md) \| [Certified Intervals & Arrow](CERTIFIED_INTERVALS_CAUSAL_DO_AND_ARROW_KKT_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> The derivations here use the shortcut clock. The larger computer searches are reported separately from the arguments and the checks in the [demonstrator](../demonstrators/collatz_seam_carry_and_horizon_bit.py).

---

## 1. Misunderstanding Addressed, Setup & Honest Standing

- **Misunderstanding Addressed:** Treating radix digit sums, modular congruences, or 1-step order comparisons as if they could settle infinite Collatz orbits on their own—or, conversely, conflating proved finite-length affine/carry theorems with an unproved global termination proof.
- **Concrete Picture (`x_0 = 7`, `L = 7` Steps):** Starting at $x_0 = 7$ under the shortcut Collatz map $T(x) = (3x+1)/2$ (odd $x$) and $x/2$ (even $x$), seven steps trace $7 \to 11 \to 17 \to 26 \to 13 \to 20 \to 10 \to 5$, following the parity word $w = (1,1,1,0,1,0,0)$ of length $L = 7$ with $k = 4$ odd steps. Writing $W = 2^7 = 128$, $M = 3^4 = 81$, $\mu = W - M = 47$, and $C = 73$, the entire 7-step trajectory collapses into one linear integer identity:

  $$128 \cdot 5 \;=\; 81 \cdot 7 + 73 \qquad (W\,T^L(x_0) = M x_0 + C).$$

  Subtracting arrival from start gives positive descent $\Delta = 7 - 5 = 2 > 0$.

### The signed steps inside the drop

In [Figure 1](https://github.com/TheCosmicPattern/collatz/blob/main/manuscript/figures/F1_seam_cascade.svg) these seven transfers $h=x-T(x)$ are $-4,-6,-9,13,-7,10,5$. Their sum is 2. The last one also occurs at $-11$. Its continuation there is $-8$, while the actual step from 10 has continuation $-3$. After a transfer of 5 no integer admits $-7$, although $-7$ already occurs in this very run. These are different grounds for exclusion.

Continue through $5,8,4,2,1,2$. Every net crossing of $2\to1\to2$ cancels. In $1+1=2$ and $2+(-1)=1$ a carry occurs at the first step at width two and at the second step at every larger width, using least nonnegative residues. At the fixed states $0,-1$ both tests vanish. With the order removed entirely, the [inverse for every odd offset](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#what-survives-a-change-of-rule) uses crossings and carries on the whole collection. The correct transfer counts at departures and arrivals can still conceal the wrong integer assignments. Test the offset 13 in the [implementation](../demonstrators/collatz_seam_carry_and_horizon_bit.py).

### Clear Three-Tier Standing

| Standing | Exact Scope |
| :--- | :--- |
| **1. Unconditionally Proved (All $x$ / All $L$)** | 1-step pure-order uniqueness of $3x+1$ ($\mathrm{Inv}^\downarrow(\text{odd } x) = x$, $\sum_{x=1}^{2N}\mathrm{Inv}^\downarrow(x) = N^2$); two's-complement commutation $3V(x)+q = V(3x+q)$ iff $q=1$; affine transport $W T^L(x) = Mx + qC$ & `10 -> 01` swap decomposition; square settling under the bounds below; $B=1$ ($1^k 0^{m-k}$) descent at $q=1$; duality $T + VTV = 2I$; exact 3-state `m -> 3m` carry automaton moments $\mathbb{E}_b[d_2], \mathrm{Var}_b[d_2]$ ($b \ge 3$); and reverse-sieve 3-adic saturation $\mu_3(\mathbb{Z}_3 \setminus V_\infty) > 1/2$. |
| **2. Reported searches (separate runs)** | `99.139%` whole-class exclusion modulo $2^{18} 3^{14} = 1{,}253{,}826{,}625{,}536$; bounded first-crossing audit through $k \le 1000$ ($L \le 1586$, sole hit $x_0 = 1$, distinct from the Axioms check through 500); trajectories verified through $\lvert x \rvert \le 2^{40}$. |
| **3. Open Global Bridge** | Proving $\mathcal{M}^\circ(T) := \{m \in \mathbb{Z}_{>1} : T^j(m) \ge m \text{ for all } j \ge 1\} = \varnothing$ for all $m > 2^{40}$ (equivalently, ruling out nontrivial cycles and unbounded orbits at all lengths). |

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
| :--- | :--- | :--- | :--- |
| `x_0 = 7, w = (1,1,1,0,1,0,0)` | `Delta(x_0) = 2 > 0` | `128 * 5 = 81 * 7 + 73` (`mu = 47 > 0`) | **Reference State** (7-step descent) |
| `q = 61, w = (1,1,0,0)` | `W = 16, M = 9, mu = 7 > 0` | `q = 61 > 2^k = 4` (`Delta < 0`) | **Unresolved Alias** (large-`q` non-descent) |
| `x_0 = 1, w = (1,0)` | `4 * 1 = 3 * 1 + 1` | `Delta = 0` (trivial cycle) | **Excluded State** (fixed-point boundary) |

---

## 2. All-$x$ Pure-Order Uniqueness & Two's-Complement Commutation

For any odd integer $q = 2t + 1$, define $T_{3,q}(x) = (3x + q)/2$ for odd $x$ and $x/2$ for even $x$. Define the downward inversion count $\mathrm{Inv}^\downarrow_F(x) := \#\{y > x : F(y) < F(x)\}$ and order rank $\mathrm{rank}_F(x) := \#\{y \ge 1 : F(y) < F(x)\}$.

**Theorem 1 (All-$x$ Order-Inversion Uniqueness — Proved for All $x \ge 1, N \ge 1$):**
Write $[a]_+=\max(a,0)$. On positive inputs the counts for any odd $q=2t+1$ are

$$I(2m+1)=[2m+1+t]_+,\qquad I(2m)=[\lceil(-2m-t-2)/3\rceil]_+.$$

The later even indices below the odd output have halves from $m+1$ through $3m+t+1$. The later odd outputs below the even output are $3m+2+t+3h<m$ with $h\ge0$. Within either parity the outputs increase. Sum the first formula for $0\le m<N$ and the second for $1\le m\le N$. For $t\ge-1$ this gives $N^2+tN$. At $t=-5$ the even input 2 already contributes one and the odd input 1 contributes zero. Even the total $1^2$ then fails to identify the map.

**All-map converse.** Suppose $F$ takes integer values, $F(2k)=k$ and $I(x)=x$ at every odd input. If a later odd $y$ fell below $F(x)$, every inversion counted at $y$, and $y$ itself, would count at $x$. This forces $x\ge1+y$, impossible. Thus the only contributors at $2m+1$ are the even indices, giving $[F(2m+1)-m-1]_+=2m+1$. Consequently $F(2m+1)=3m+2$. The formulas give the converse and the total $N^2$. In the affine family $I(1)=1$ already forces $t=0$.

*Failing Twin:* Pure 1-step order uniqueness does not by itself prove $\mathcal{M}^\circ(T) = \varnothing$: after dropping the even-output calibration, the strictly increasing postcomposition by $f(n) = 2n$ ($n \ge 3$), $f(n) = n$ ($n \le 2$) matches every 1-step order comparison of $T$ while fixing $6$ ($f(T(6)) = f(3) = 6$).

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

Because $\gcd(W, M) = \gcd(2^L, 3^k) = 1$, there is a unique canonical start $u_w = (-q C_w M^{-1}) \bmod W \in (0, W)$ with arrival $v_w = (M u_w + q C_w)/W \in \mathbb{Z}$, generating the whole arithmetic progression $x = u_w + t W \mapsto T_{3,q}^L(x) = v_w + t M$ ($t \in \mathbb{Z}$). Write $\Delta_w := u_w - v_w$ for the canonical descent.

**Theorem 3 (`10 -> 01` Swap & Upper Bound on $C_w$):**
Replacing an adjacent `01` at positions $(j, j+1)$ by `10` (moving one odd step earlier, leaving $k_b$ odd steps after $j+1$) changes $C_w$ by $2^j 3^{k_b} - 2^{j+1} 3^{k_b} = -2^j 3^{k_b} < 0$. Pushing all $k$ odd steps as far right as possible therefore maximizes $C_w$ on $0^{L-k} 1^k$:

$$C_w \;\le\; 2^{L-k}\sum_{r=0}^{k-1} 2^r 3^{k-1-r} \;=\; 2^{L-k}(3^k - 2^k) \;<\; \frac{W M}{2^k}.$$

**Theorem 4 ($w^2$ Square Settling & `B = 1` Anchor Descent):**
1. **Contracting squares ($\mu = W - M > 0$):** Repeating $w$ twice gives $\Delta_{w^2} = (W + M) E_2$ where $W^2 E_2 := \mu u_{w^2} - q C_w$. Here $E_2$ is integral since $W+M$ is odd and $\Delta_{w^2}$ integral. Since $u_{w^2} \ge 0$ and $C_w < W M / 2^k < W^2 / 2^k$, every odd $1 \le q \le 2^k$ satisfies $q C_w < W^2$, forcing $E_2 > -1$ and hence $E_2 \ge 0$ (and $\Delta_{w^2} > 0$ whenever $q C_w / \mu \notin \mathbb{Z}$).
2. **Expanding squares ($\mu = W - M < 0$, $q = 1$):** Again $W^2 E_2 = \mu u_{w^2} - C_w < 0$, so $E_2 \le -1 < 0$. If $E_2 \le \mu - 1$, then $u_{w^2} \le W^2 - 1$ forces $C_w \ge W^2(1 - \mu) + \mu u_{w^2} \ge W^2 + M - W$; since $C_w<W(3/2)^k<W^2<W^2+M-W$, we obtain $\mu \le E_2 < 0$.
3. **Single-run $B = 1$ anchor ($w = 1^k 0^{m-k}$, $\mu = 2^m - 3^k > 0$, $q = 1$):** Here $C_w = 3^k - 2^k$, so $3^k u + (3^k - 2^k) \equiv 0 \pmod{2^m}$ forces $2^k \mid (u + 1)$, i.e. $u = 2^k q_1 - 1$ for some integer $q_1 \ge 1$. Substituting into $2^m \Delta = \mu u - (3^k - 2^k) = \mu(2^k q_1 - 1) - (2^m - 2^k - \mu) = 2^k(\mu q_1 + 1) - 2^m$ gives:

   $$\Delta(1^k 0^{m-k}) = \frac{\mu q_1 + 1}{2^{m-k}} - 1 \;\ge\; 0.$$

   Indeed $\Delta+1$ is a positive integer. Equality $\Delta=0$ requires $\mu q_1=2^{m-k}-1$. The stronger strict bound for $k\ge2$ follows given $\mu\ge2^{m-k}$, a separate exponential difference estimate. Nonnegativity here needs no such estimate.

   At $q=61$, word `1100` gives $7\to23$ in four steps and its square $7\to32$ in eight. At $q=5>4$, $5C=25<256$ still settles the square.

---

## 4. Exact 3-State `m -> 3m` Carry-Zone Automaton (Bound-Free for All `b >= 3`)

Let $s_2(m)$ be the binary popcount (sum of bits) of $m$, and define the single-step bit-weight bounce $d_2(m) := s_2(3m) - s_2(m)$. Reading the bits of an odd integer $m$ from least significant to most significant with carry $c_i \in \{0, 1\}$ from adding $2m + m = 3m$, the pair $(m_{i-1}, c_i) \in \{0,1\}^2$ collapses to **3 states**:
- $P_0 = (0, 0)$ (zero run, zero carry),
- $P_1 = (1, 1)$ (ones run, active carry),
- $Z_1 = \{(0, 1), (1, 0)\}$ (transition/excursion zone).

Use rows for source states and columns for destinations. Label the edge by $t^{\text{output bit}-\text{input bit}}$. In either mixed state the sum before adding the input is one. This gives

$$M(t)=\begin{pmatrix}1&0&1\\0&1&1\\t&t^{-1}&0\end{pmatrix},\quad \det(\lambda I-M)=(\lambda-1)(\lambda^2-\lambda-t-t^{-1}).$$

The dominant root near $1$ in the variable $t$ is invariant under inversion, so its logarithmic derivative at $1$ vanishes. The first forced one enters $Z_1$. The last one and the carry flush give the terminal column $(t,t,1)^T$. Thus the weight sum $F_b=(0,0,1)M^{b-2}(t,t,1)^T$ satisfies $F_2=1$, $F_3=t^2+1$ and $F_{b+2}=F_{b+1}+(t+t^{-1})F_b$ by row multiplication.
Apply $D=t\,d/dt$ at one and divide by $2^{b-2}$. The normalized first and second moments satisfy $A_{b+2}=(A_{b+1}+A_b)/2$ and $B_{b+2}=(B_{b+1}+B_b+1)/2$. Starting with $(0,0),(1,2)$, substitution gives for $b\ge3$

$$A_b=\frac23+\frac{(-1)^{b-1}}{3\cdot2^{b-3}},\qquad B_b-A_b^2=\frac b3-\frac{(-1)^b}{9\cdot2^{b-3}}-\frac1{9\cdot2^{2b-6}}.$$

Notice that the constant term in $\mathrm{Var}_b[d_2] - b/3$ cancels identically to $0$. On a positive cycle each odd step also adds one to $3m$, erasing $\nu_2(3m+1)$ trailing ones. Telescoping therefore gives $\sum_{\rm odd} d_2=\sum_{\rm odd}(\nu_2(3m+1)-1)$. The unit cycle gives one per odd step. A general average of one would require the additional mean valuation two. Likewise the comparison value $\frac12\log_2 3$ for $(s_2(3^a m)-s_2(m))/a$ needs a sampling law and a limit regime.

---

## 5. Two reverse questions at the same positive integer

### Can the residue occur on a path to 1?

Every residue modulo $3^k$ occurs with **one** odd step. Put $x_t=(4^t-1)/3$, $t\ge1$. In reverse, double 1 exactly $2t-1$ times and take the odd predecessor. Forward, $T(x_t)=2^{2t-1}$ and $T^{2t}(x_t)=1$. For $t>u\ge0$,

$$\nu_3(x_t-x_u)=\nu_3(t-u).$$

Indeed $4-1=3$, cubing a number $1+3^j c$ with $j\ge1$ and $3\nmid c$ increases the valuation of its difference from 1 by exactly one. Raising to an exponent prime to three leaves it unchanged by the geometric sum. Cancel the factor three. Hence $1\le t\le3^k$ gives a bijection and $t,t+3^k,t+2\cdot3^k$ return the three next lifts. Every class has infinitely many such positive representatives. For a specified integer $x$, membership in this family requires $3x+1$ itself to be a power of four. For example 3 passes every residue test and fails this exact test.

### Can this be the least start that fails to reach 1?

Let $V_k$ be the union of the cylinders $Wx\equiv C_w\bmod M$ for **expanding** words ($M=3^j>W=2^L$, $1\le j\le k$). The negative witness is a smaller predecessor $y=(Wx-C_w)/M<x$. The numerator identity forces the first parity modulo two. Peel the first step and repeat to get $T^L(y)=x$. Nonpositive inputs stay nonpositive, so $x>0$ forces $y>0$. If $x$ failed to converge then $y$ would fail too. At 11 the witness is 7, even though 11 **didn't** descend at the next step, which goes to 17. The author’s nonsymmetric comparison also distinguishes the positivity cut and the complement carry. Its constant odd-step defect $-2$ does not specify the subsequent word.

At depth two `1` gives $2,5,8\bmod9$ and `110` adds 4 ($8x\equiv5$). Thus $V_2=\{2,4,5,8\}$. A shortest expanding witness starts with 1 and has no expanding proper suffix, since such a suffix would certify the same endpoint. With $L_j=\lfloor\log_2(3^j)\rfloor$, this forces $L_{j-1}+2\le L\le L_j$ for $j>1$. The difference of successive length bounds is one or two. Only a jump of two can contribute.

Count strictly contracting suffixes by prepending a bit. Start $D(0,0)=1$ with missing entries zero. Keep $D(s,h)=D(s-1,h)+D(s-1,h-1)$ only if $2^s>3^h$, else set it to zero. The new fraction at $j$ is at most $D(L_j-1,j-1)/3^j$. For the tail use $z=20/11$ and $\binom{L_j}j\le(1+z)^{L_j}/z^j$. Since $(1+z)^2<8$, the squared fraction is below $(3/z^2)^j<(21/22)^{2j}$. The [exact check](../demonstrators/collatz_seam_carry_and_horizon_bit.py) counts the union through 14 and evaluates

$$\frac{2233499}{3^{14}}+\sum_{j=15}^{200}\frac{D(L_j-1,j-1)}{3^j}+22(21/22)^{201}<12/25.$$

So more than $13/25$ of the 3-adic space **cannot** have this kind of witness at any depth. Every finite cylinder still contains converging starts. Absence of this predecessor certificate decides neither forward descent nor divergence of an individual survivor.

---

## 6. Null-Place & Boundary Conditions

| Condition | Exact Behavior |
| :--- | :--- |
| **1-Step Order vs. Multi-Step** | $\mathrm{Inv}^\downarrow(\text{odd } x) = x$ holds for $3x+1$, yet does not by itself rule out multi-step cycles. |
| **Finite Exhaustion Boundary** | Trajectories are verified through $\lvert x \rvert \le 2^{40}$, leaving $m > 2^{40}$ explicitly open. |
| **Large-`q` Exit** | For $q>2^k$ test $qC_w<W^2$ separately. Failure of a sufficient bound alone gives no sign. |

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

**Navigate**: ← [DTT & Topos](DTT_TOPOS_AUGMENTATION_AND_OPERATOR_DISSOLUTION_DOSSIER.md) · **[Concepts & Continuum](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [Certified Intervals & Arrow](CERTIFIED_INTERVALS_CAUSAL_DO_AND_ARROW_KKT_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
