# Complement & Carry

> **[Dossiers study](../README.md)** · **Pure `Python 3.9+` Standard Library** · **License**: **[Apache-2.0](https://github.com/TheCosmicPattern/dossiers/blob/main/LICENSE)**
>
> **Run Verifier**: `python3 verify_complement_and_carry.py` · **Full Demonstrator**: [`collatz_seam_carry_and_horizon_bit.py`](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/collatz_seam_carry_and_horizon_bit.py)

## How far did it move?

The integer 7 moves to 11. Its complement −8 moves to −4. Both move by **+4**. If the instrument reports only the change, which integer did we start from?

Use the shortcut map $T(x)=x/2$ for even integers and $T(x)=(3x+1)/2$ for odd integers. Write $V(x)=-1-x$ and $d(x)=T(x)-x$. Every integer $d$ occurs **exactly twice** as a displacement. Solving on the even and odd branches gives

$$x=-2d \quad\text{or}\quad x=2d-1.$$

These alternatives sum to −1. Knowing the parity selects the starting value. There is another way to separate them. **Keep the next displacement as well.** The two possible first arrivals are $-d$ and $3d-1$. They cannot coincide since $4d=1$ has no integer solution. They give the same next displacement exactly when they are complements, hence when their sum $2d-1$ equals $-1$. That happens precisely at $d=0$.

For a reported pair $(d,e)$, keep each of the two candidate starts whose first arrival belongs to $\{-2e,2e-1\}$. An empty result rejects the record. The pair $(4,6)$ recovers 7, $(4,2)$ recovers −8, and $(4,3)$ has no source. Only $(0,0)$ keeps two possibilities. Those starts, 0 and −1, stay fixed. No longer record of changes can distinguish them. The [verifier](verify_complement_and_carry.py) checks this inverse against direct iteration.

### Why does the rule select 3 and 1?

Keep halving on even inputs. On odd inputs allow $(ax+q)/2$ for odd integers $a,q$. Fixing −1 forces $q=a-2$, so the two fixed points alone permit, for example, $(a,q)=(5,3)$. Now require **equal displacement from complementary starts**. The even input 2 moves by −1, so −3 must move by −1 too. Substitution gives $-3a+q=-8$. Together these conditions give $a=3$ and $q=1$. The two-source formula proves the converse on every integer.

Applying the rule to both starts is different from transporting their pairing. At 7, $T(V(7))=-4$ while $V(T(7))=-12$. The function `complement_step(7)` returns the paired values 11 and −12. It preserves their sum. Applying $T$ independently to 7 and −8 preserves their displacement instead. Bitwise complement is XOR with an all-ones mask. Ordinary addition of −1 sends 7 to 6.

Recovering the start from two changes leaves the long-run question intact. The [Collatz paper](https://github.com/TheCosmicPattern/collatz) follows the same positive start over arbitrarily many steps.

## From one step to a parity word

For an $L$-step affine parity run taking $u + Wq$ to $v + Mq$ with binary scale $W = 2^L$, ternary scale $M = 3^k$, mass $\mu = W - M$, path offset $C = Wv - Mu$, and complement offset $Z = C + \mu$, every coordinate pairs with its bitwise or semigroup complement across a common whole:

| Object | Complement | Whole |
| :--- | :--- | :--- |
| Integer $x \in \mathbb{Z}$ | $\sim x = -1 - x$ | $x + (\sim x) = -1$ |
| Least start $u \in [0, W)$ | $\bar{u} = W - 1 - u$ | $u + \bar{u} = W - 1$ |
| Arrival $v \in [0, M)$ | $\bar{v} = M - 1 - v$ | $v + \bar{v} = M - 1$ |
| Bit remainder $r_j \in \{0, 1\}$ | $1 - r_j$ | $1$ (each place belongs to one face) |
| Descent $\Delta = u - v$ | $\bar{\Delta} = \bar{u} - \bar{v}$ | $\Delta + \bar{\Delta} = \mu = (W - 1) - (M - 1)$ |
| Offset $C$ on $-1$ ($W\Delta = \mu u - C$) | Offset $Z$ on $0$ ($W\bar{\Delta} = \mu\bar{u} + Z$) | $Z - C = \mu$ |
| Gap $g \notin \langle W, M \rangle$ | Member $F - g \in \langle W, M \rangle$ | Frobenius number $F = WM - W - M$ |

### Seven Verified Structural Laws & Explicit Scope Boundary

1. **Two's-Complement Parity Transfer (`~z = -1 - z`)**: Because $x + (\sim x) = -1$ is odd, one member of $\{x, \sim x\}$ is even. Subtracting half of that even member from $x$ ($T(x) = q + r(x+1)$ for $(q, r) = \mathrm{divmod}(x, 2)$) equals $x/2$ when $x$ is even and $x - (-1 - x)/2 = (3x + 1)/2$ when $x$ is odd, deriving `3 = 2 - (-1)` and `+1 = -(-1)` from binary halving and bitwise complement without external constants. Odd-step preimages exist if and only if $3 \mid (-1 - x)$, and the complement-product contraction $M(r)M(\bar{r}) = 3^L < 4^L = W^2$ forces at least half of all length-$L$ parity words to contract (strictly $> 1/2$ for $L=2$ and all $L \ge 4$).
2. **Zero-Mass Couple ($\sum \mu = 0,\; \sum C = L \cdot 4^{L-1}$) & All-Length $k=1,2$ Exclusion**: Across all $2^L$ parity words $v \in \{0, 1\}^L$, run masses $\mu(v) = 2^L - 3^{\mathrm{wt}(v)}$ sum to $4^L - (1+3)^L = 0$, while path offsets sum to translation-invariant lever torque $\sum_v C(v) = L \cdot 4^{L-1}$. Analytically across all lengths $L \ge 1$ in $\mathbb{Z}$, $k=1$ yields only $\{-1, 1, 2\}$ and $k=2$ yields only $\{-1, -5, -7, -10, 1, 2\}$ (since $3 + 2^{L-1} < 2^L - 9$ for all $L \ge 5$), with negative-cycle complements matching exact powers of two: $(\sim(-1), \sim(-5), \sim(-17)) = (0, 4, 16)$.
3. **Six-Way Single-Scene Equipoise Collapse, Dual-Face Bend Ratios & Semigroup-Gap Descent**: For $W = 2^L > M = 3^k$ ($\mu = W - M > 0$, $\Delta = u - v$), omitted floor quotients strictly below $\lfloor Wx/M \rfloor$ number $\lfloor \mu x / M \rfloor$, collapsing six conditions onto one scene: $\Delta > 0 \iff C < \mu u \iff Z < \mu(u+1) \iff F_r(2u+1) < 2u+1 \iff \Delta\bar{\Delta} > 0 \iff C \notin \langle M, \mu \rangle \iff C \notin \langle W, \mu \rangle$, with antipode ceiling identity $2\Delta = (2u+1) - F_r(2u+1)$, single-ratio count $K = 3C/3^k = 3x_0(P-1)$, and Law 9 time-indexed equipoise $\mu x_i = \mu g_i + \Delta Q_i$.
4. **All-Splits Seam-Carry Equation (`96.4%` Suffix-Carry Dominance)**: Cutting a length-$m$ run $r = a \mid b$ at step $j$ ($1 \le j < m$) pairs [`MOD`](https://github.com/TheCosmicPattern/dossiers/blob/main/MOD/MOD_DOSSIER.md) remainders ($u_a = u_r \bmod W_a$, $v_b = v_r \bmod M_b$) with [`Q`](https://github.com/TheCosmicPattern/dossiers/blob/main/Q/Q_DOSSIER.md) quotient carries ($\eta = \lfloor u_r / W_a \rfloor$, $\xi = \lfloor v_r / M_b \rfloor$):

$$\Delta_r \;=\; \Delta_a + \Delta_b + \mu_a \eta + \mu_b \xi.$$

   Across all `1,536` interior cuts of first crossings for $3 \le m \le 14$ (`11,098` cuts through $m \le 16$), prefix descent $\Delta_a > 0$ occurs `0` times, **neither** part descends alone in `373` cuts (`2,115` through $m \le 16$), and the suffix carry $\mu_b\xi$ is the largest positive term in **`96.03%`** (`96.4%` through $m \le 16$) of cuts.
5. **Horizon-Bit Spill Selection, Shared Bézout Wrap & Four-Way Pinch**: Modulo $\mu$, $\Delta \equiv D = (-C \cdot W^{-1}) \bmod \mu \in [0, \mu)$. Inside $(-k/3, \mu)$, the only two $\mu$-aliases $D$ and $D - \mu$ have opposite parity ($\mu$ odd), selected uniquely by the bit $\delta = ((C + 3^k u) \gg m) \mathbin{\&} 1 = v \bmod 2$ spilling past $2^m$ ($3^k \Delta \equiv \mu\delta - C \pmod{2\mu}$, with placewise XOR closure $b \oplus r \oplus \delta_{\text{word}} = 0$). Choosing canonical Bézout inverses $W v_0 - M u_0 = 1$ ($u_0 \in [0, W), v_0 \in [0, M)$), scaling $(U_r, V_r) = (C u_0, C v_0)$ yields identical Euclidean integer wrap counts across both scales: $\lfloor U_r / W \rfloor = \lfloor V_r / M \rfloor = K(r)$ (`4,079` runs verified in [`verify_complement_and_carry.py`](verify_complement_and_carry.py)). By the integer chain $2kM < 3\mu(a+2)k^2$, any start $x_0$ failing to descend at its first crossing satisfies $(a + 2)k^2 > 2 x_0$ (whereas $(a + 2)k^2 \le 2 x_0$ holds computationally from $2,112$ through $2^{40}$).
6. **Law 10 Column-Carry Fault, Law 11 / Theorem M $3x+q$ Falsifiers, 47-Run Floor & Denjoy–Koksma Certificate**: On the 5-bit column-carry tower, `+27` and `-5` run in unison for `5` steps ($j=0..4$) before splitting at $j=5$ (`(3, 0, 2)` vs `(3, 1, 1)`). Under $3x+q$ ($q$ odd, $3 \nmid q$), Law 11 gives $\Delta_q = q\Delta_1 - \mu\lfloor q u / W \rfloor$: word `'1100'` fails to descend for **every** odd $q \ge 7$ coprime to $6$, and $3x+5$ admits exactly `13` failing starts (`7` with all-descending tails). Above $2^{40}$, any nontrivial cycle requires at least `47` odd runs (`B <= 46` excluded; first feasible `B = 47`), and conditional on $\lvert x\rvert \le 2^{40}$ verified in [`collatz_seam_carry_and_horizon_bit.py`](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/collatz_seam_carry_and_horizon_bit.py), cycle length bounds close to $L \le 17{,}087{,}914$ (positive) and sharp Denjoy–Koksma $L \le 10{,}444{,}046$ (negative).
7. **Proved at Every Length vs. Open Asymptotics**: Every structural identity in 1–6 is proved algebraically at all finite lengths $m$ (or conditional on $\lvert x\rvert \le 2^{40}$ where explicitly marked). Unconditional global closure of $(S)$ and cycle exclusion above $\lvert x\rvert \le 2^{40}$ remain open conjectures and are NOT claimed.

## Verification (`< 0.2s`)

```bash
python3 verify_complement_and_carry.py
```

Full 139-role encyclopedia & demonstrator suite: **[`TheCosmicPattern/dossiers`](https://github.com/TheCosmicPattern/dossiers)**.
