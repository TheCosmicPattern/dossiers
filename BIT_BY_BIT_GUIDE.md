# Down to the Bit: Carry Overlaps, 7-Bit Complements, Staircase Gaps & Parity Geometry

<!-- COSMIC-NAV-TOP -->
> **[Overview](README.md)** · **[Demonstrators](demonstrators/README.md)** · **[Master Index](ALPHABET_DOSSIER_INDEX.md)** · **Core Guides** · ← [Corpus Synthesis](WHY_2026_WORLD_IMPACT_AND_CORPUS_SYNTHESIS.md) \| [Methods & Proofs](METHODS.md) →
<!-- COSMIC-NAV-TOP -->

> **[TheCosmicPattern](https://github.com/TheCosmicPattern)** · **License**: **[Apache-2.0](LICENSE)**  
> **Companion Front Door**: [`README.md`](README.md) · **Standalone Demonstrators**: [`demonstrators/README.md`](demonstrators/README.md) · **2026 Synthesis**: [`WHY_2026_WORLD_IMPACT_AND_CORPUS_SYNTHESIS.md`](WHY_2026_WORLD_IMPACT_AND_CORPUS_SYNTHESIS.md) · **Live Bit Traces**: `python3 methodologies/explore.py --all` · **General Continuum**: [`CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md`](CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md)

Each of the nine worked lessons below traces a core identity across **Logic**, **Arithmetic**, **Physics**, and **Description** directly at the bit and integer level. Every calculation can be checked by hand or run interactively via `python3 methodologies/explore.py`.

---

## Lesson 1: Bitwise XOR and Carry Overlap (`x + y = (x ^ y) + 2(x & y)`)

Integer addition `5 + 3 = 8` decomposes into a **mod-2 bitwise sum** (`x ^ y`) and a **shifted carry residual** (`2 * (x & y)`). In 4-bit binary:

| Bit Position | `b_3` (8s) | `b_2` (4s) | `b_1` (2s) | `b_0` (1s) | Decimal Value |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **`x = 5`** | `0` | `1` | `0` | `1` | `5` |
| **`y = 3`** | `0` | `0` | `1` | `1` | `3` |
| **Mod-2 Bitwise Sum (`x ^ y`)** | `0` | `1` | `1` | `0` | **`6`** (`MOD 2` at each bit) |
| **Bitwise Overlap (`x & y`)** | `0` | `0` | `0` | `1` | `1` (both bits equal `1`) |
| **Shifted Carry Residual (`2 * (x & y)`)** | `0` | `0` | `1` | `0` | **`2`** (carries into `b_1`) |
| **Whole Integer Sum (`(x ^ y) + 2(x & y)`)** | `1` | `0` | `0` | `0` | **`8`** (`= 6 + 2`) |

- **Carryless logic ($\mathbb{F}_2^k$)** evaluates `x ^ y` alone and omits the overlap mask `x & y`.
- **Integer arithmetic ($\mathbb{Z}$)** shifts that overlap left by one place (`2 * (x & y)`), coupling quotient and remainder at every bit column.
- **Universal Commutation Criterion**: Across all $p^k$ modular residues, ordinary addition $(u + d) \bmod p^k$ and digitwise addition $u \oplus_p \delta$ coincide for every input $u$ **if and only if** $d = c \cdot p^{k-1}$. At $p = 2, k = 4$ ($2^4 = 16$), the only commuting shifts are `0` and `8` (`1000_2`), the top place where a carry leaves the window.

*Live trace*: `python3 methodologies/explore.py --topic add-xor 5 3`

---

## Lesson 2: 7-Bit ASCII Involution (`0x7F ^ c`) & Unicode Greek Carry Seam

For any 7-bit ASCII codepoint $c = [b_6 b_5 b_4 b_3 b_2 b_1 b_0]_2$, the bitwise complement $\bar{c} = \mathtt{0x7F} \oplus c$ flips all seven bits, satisfying the exact arithmetic and Hamming-weight identities $c + \bar{c} = 127$ and $\mathrm{wt}(c) + \mathrm{wt}(\bar{c}) = 7$:

| Symbol `c` | Hex & Binary (`b6..b0`) | Complement `0x7F ^ c` | Complement Hex & Binary | Sum & Weight | ASCII Block Pairing |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`'0'`** (`0x30`) | `011 0000` | **`'O'`** (`0x4F`) | `100 1111` | `48 + 79 = 127`, `wt 2+5 = 7` | Digits `0x30..0x39` $\leftrightarrow$ `0x4F..0x46` (`'O'..'F'`) |
| **`'9'`** (`0x39`) | `011 1001` | **`'F'`** (`0x46`) | `100 0110` | `57 + 70 = 127`, `wt 4+3 = 7` | `0x39 + 0x46 = 0x7F` |
| **`'<'`** (`0x3C`) | `011 1100` | **`'C'`** (`0x43`) | `100 0011` | `60 + 67 = 127`, `wt 4+3 = 7` | `0x3C..0x3E` (`'<=>'`) $\leftrightarrow$ `0x43..0x41` (`'CBA'`) |
| **`'Q'`** (`0x51`) | `101 0001` | **`'.'`** (`0x2E`) | `010 1110` | `81 + 46 = 127`, `wt 3+4 = 7` | `0x51 + 0x2E = 0x7F` |
| **`'P'`** (`0x50`) | `101 0000` | **`'/'`** (`0x2F`) | `010 1111` | `80 + 47 = 127`, `wt 2+5 = 7` | `0x50 + 0x2F = 0x7F` |
| **`'R'`** (`0x52`) | `101 0010` | **`'-'`** (`0x2D`) | `010 1101` | `82 + 45 = 127`, `wt 3+4 = 7` | `0x52 + 0x2D = 0x7F` |
| **`'T'`** (`0x54`) | `101 0100` | **`'+'`** (`0x2B`) | `010 1011` | `84 + 43 = 127`, `wt 3+4 = 7` | `0x54 + 0x2B = 0x7F` |
| **`'_'`** (`0x5F`) | `101 1111` | **`' '`** (`0x20`) | `010 0000` | `95 + 32 = 127`, `wt 6+1 = 7` | Top of `0x40..0x5F` $\leftrightarrow$ bottom of `0x20..0x3F` |

The top two bits `(b_6 b_5)` partition the 7-bit table:
- **`01`** (`0x20..0x3F`): punctuation, operators, numerals, space.
- **`10`** (`0x40..0x5F`): uppercase `A..Z` and `_`.
- **`11`** (`0x60..0x7E`): lowercase `a..z` (separated from uppercase at **bit 5 = `0x20 = 32`**).
- **Unicode Greek boundary**: Greek `Alpha..Omicron` (`U+0391..U+039F`) vs. `Pi..Omega` (`U+03A0..U+03A9`) crosses the `0x0F -> 0x10` hex seam: the integer difference remains `lower - upper = 32`, whereas `lower ^ upper` equals `32` before `Pi` and `96` (`32 | 64`) from `Pi` onward. Constant additive offset does not imply constant bitwise XOR across a carry boundary.

*Live trace*: `python3 methodologies/explore.py --topic ascii Q`

---

## Lesson 3: Euclidean Division (`bx = mq + r`) & Semigroup Gaps

For any positive modulus $m$ and multiplier $b$ (for instance $m = 7, b = 10$ or $m = 11, b = 17$):

$$b x \;=\; m \cdot \underbrace{q(x)}_{\lfloor bx/m \rfloor} \;+\; \underbrace{r(x)}_{bx \bmod m}.$$

At $(m = 7, b = 10)$:
1. **Remainder orbit**: Multiplying $1$ repeatedly by $10 \bmod 7$ steps through `1 -> 3 -> 2 -> 6 -> 4 -> 5`, the 6-face Petrie equator of a standard 6-sided die ($1+6 = 2+5 = 3+4 = 7$), never stepping directly to an opposite face.
2. **Binary expansion**: At $b = 2$, $1/7 = 0.\overline{001}_2$ (`0.001001001...`) has period $3$ ($2^3 \bmod 7 = 1$) with internal remainder states $1, 2, 4$.
3. **Quotient staircase and omitted values**: Evaluating $q(0..6) = [0, 1, 2, 4, 5, 7, 8]$ attains $7$ digits and omits **`{3, 6, 9}`**:
   - For any coprime $b > m$, the $m$ attained quotients $V_{m,b}(x) = x + \lfloor (b-m)x/m \rfloor$ and the $b - m$ omitted values $H_{m,b}(k) = \lfloor (bk-1)/(b-m) \rfloor$ form a disjoint partition of $\{0, \dots, b-1\}$.
   - Lattice points $(x, y)$ strictly below $ym = xb$ in the $(m-1) \times (b-1)$ rectangle correspond to the **gap set $\mathcal{G}(m, b)$ of the numerical semigroup $\langle m, b \rangle$**, of Sylvester genus $(m-1)(b-1)/2 = 27$ and Frobenius ceiling $F = 7 \cdot 10 - 7 - 10 = 53$.
   - Off-diagonal pair sums $q(u) + q(v)$ ($u \ne v$) omit `14` solely because removing the diagonal $u = v$ removes $q(5) + q(5) = 7 + 7 = 14$.

*Live trace*: `python3 methodologies/explore.py --topic division 7 10`

---

## Lesson 4: `[7,4,3]` Parity Geometry, `4096 -> 1` Linear Section & $S_7$ Symmetry Split

On a 7-bit register $w = (b_0, \dots, b_6)$ with columns $1..7$ in binary (`001..111`), the 3-bit syndrome map $H(w) = (s_0, s_1, s_2)$ is defined by:
- **`s_0` (columns `1, 3, 5, 7`)**: $b_0 \oplus b_2 \oplus b_4 \oplus b_6$
- **`s_1` (columns `2, 3, 6, 7`)**: $b_1 \oplus b_2 \oplus b_5 \oplus b_6$
- **`s_2` (columns `4, 5, 6, 7`)**: $b_3 \oplus b_4 \oplus b_5 \oplus b_6$

1. **Nonlinear weight-1 leaders (`e_min`)**: Assigning single-bit error `2^{k-1}` to syndrome $k \in \{1..7\}$ breaks additivity: `e_min(1) ^ e_min(2) = 0b011` (`3`, weight 2) differs from `e_min(1 ^ 2) = e_min(3) = 0b100`, generating **21 coboundary defects** whose supports are the **7 lines of the Fano plane $PG(2,2)$**.
2. **Linear sections (`16^3 = 4096`)**: Choosing coset representatives on the 3 basis syndromes defines $16^3 = 4096$ $\mathbb{F}_2$-linear sections $s(u \oplus v) = s(u) \oplus s(v)$, all with `0` additive coboundary defects.
3. **Unique cyclic-equivariant section (`4096 -> 1`)**: Requiring commutation $M(s(u)) = s(A(u))$ with cyclic difference $M(w) = w \oplus \mathrm{rot}_1(w)$ isolates **1 section** $q_{\mathrm{sec}} = \{0x00, 0x72, 0x65, 0x17, 0x4B, 0x39, 0x2E, 0x5C\}$, decomposing the 64 even-weight words as $E = S \oplus Q$ (`64 = 8 x 8`).
4. **$\mathbb{F}_2$ vs. $\mathbb{Q}$ under $7! = 5040$ column permutations**: Permuting all 7 columns produces $5040 / \lvert\mathrm{GL}_3(\mathbb{F}_2)\rvert = 5040 / 168 = 30$ distinct $\mathbb{F}_2$ Hamming kernels (closing under intersection into `172` subspaces), whereas over $\mathbb{Q}$ the row-space projector $Q_\sigma = H_\sigma^T(H_\sigma H_\sigma^T)^{-1}H_\sigma$ takes $5040 / 3! = 840$ distinct values ([`demonstrators/sensor_calibration_permutation_tomography.py`](demonstrators/sensor_calibration_permutation_tomography.py)).
5. **General $PG(r-1, q)$**: Weight-3 parity-kernel supports form a $2$-$(N, 3, q-1)$ design of length $N = (q^r-1)/(q-1)$, which is square/symmetric ($S_3 = N$) **if and only if** $(q,r) \in \{(2,3), (3,2)\}$.

*Live trace*: `python3 methodologies/explore.py --topic fano 0x51`

---

## Lesson 5: Zero-Multiply Coset Contraction, 40-Bit Remainder Recovery & Sketch-Filled SwiGLU

For an activation vector $x \in \mathbb{R}^K$ and weights quantized to 7 nonzero 3-bit cosets $V[1..7]$ ($V[0] = 0$), the inner product

$$\sum_{k=0}^{K-1} x_k \cdot V[w_k] \;=\; \sum_{c=1}^{7} V[c] \cdot \left(\sum_{k : w_k = c} x_k\right)$$

groups all $K$ inner-loop terms into pure bucket additions indexed by $c = w_k \in \{1..7\}$, leaving at most $7$ outer multiplications at the boundary ([`demonstrators/multiply_free_quantized_matmul.py`](demonstrators/multiply_free_quantized_matmul.py)). Three residual extensions eliminate silent precision and sparsity losses:
1. **40-bit sub-alignment remainder (`(1, 1, 2^-41)` witness)**: Shared block-exponent quantization at $E = \max_i e_i$ rounds $x_2 = 2^{-41} \to 0$ and collapses $w \cdot (q 2^E) = 1 - 1 + 0 = 0$ (`100.0%` error); retaining $r_i = x_i - q_i 2^E$ in two-face carry-save buckets (`RX_CSA1` + `rx_meet` end-around carry) recovers $2^{-41}$ bit-exact.
2. **Routing-sketch reuse in sparse SwiGLU**: Reusing the already-computed 4-bit `(sign, oct3)` routing sketch $a_{\mathrm{oct}}$ to populate un-fetched $(1 - \mathrm{keep})$ channels eliminates zero-fill truncation bias and cuts layer L2 error `5.13x` below even an omniscient zero-fill `oracle` router at `87.5%` channel skip.
3. **`.rxp13` (`13.125` bpw) & headerless Fano-Octave `[8,4,4]` packer (`11.36` bpw)**: Per-row `.rxp13` winding (`base_r = min_exp + 8` + 2-bit `winding`) gives $O(1)$ random-access rows across 32 BF16 octaves with `0` outliers, while 3-bit modal Fano octave coding (`0..6` + `0b111` escape) + hinge-aligned `[8,4,4]` packing beats `zlib -9`, `bz2 -9`, and `lzma` with `0` entropy coder on synthetic multi-octave weights ([`demonstrators/lossless_bf16_weight_compression.py`](demonstrators/lossless_bf16_weight_compression.py)).

*Live trace*: `python3 methodologies/explore.py --topic dot-product`

---

## Lesson 6: Non-Commuting Interiors, Cauchy-Jacobi Pole Inversion, Torsion & $H_\infty$

1. **Semidirect interior residual ($R_{u \gg v} = R_v D_u + S_v R_u$)**: Two composed stages can satisfy endpoint equality $R_{21} = D_2 D_1 - S_2 S_1 = 0$ while carrying nonzero intermediate discrepancy $S_2 R_1 \ne 0$.
2. **Cauchy-Jacobi pole inversion, `{0,1}` cyclotomic classifier & anchor-free stencils ([`demonstrators/coalescing_nodes_divided_differences.py`](demonstrators/coalescing_nodes_divided_differences.py))**: Confluent Cauchy-Jacobi Hankel residuals reconstruct unknown rational poles $Q(x)$ from black-box coalescing jets without $0/0$ cancellation; $Q_n(X) = (\Phi_n(X)-\Phi_n(1))/(X-1)$ has `{0,1}` coefficients if and only if $n=1, 2^a,$ or $\omega(n)=2$ (with $Q_6(X)=X$ uniquely); and black-box ternary carry defects $\Xi(j,0,1) \in \{-1,0,1\}$ invert unknown floor phase $h$ with zero reference anchors.
3. **Bockstein integral torsion & torsion-safe `ROX` overlap ([`demonstrators/integer_lattice_torsion_solver.py`](demonstrators/integer_lattice_torsion_solver.py))**: For the 7-line Fano incidence matrix ($\lvert\det L\rvert = 24 = 3 \times 2^3$), $\beta_L(\bar{v}) = \frac{1}{p} L v \bmod \operatorname{im}_{\mathbb{Z}}(L)$ exposes $2$- and $3$-torsion in $(\operatorname{im}_{\mathbb{Q}} \cap \mathbb{Z}^7) \setminus \operatorname{im}_{\mathbb{Z}}$, while $(I+S+S^2) - S(I+S) = I$ ($x_i = z_i - y_{i+1}$) inverts torsion streams at $N = 6k$ where both 2-sums and 3-sums are singular.
4. **Rank-free bit chart ($H_\infty$)**: Over arbitrary signed two's-complement integers, $H_\infty(x) = \bigoplus_{j \ge 1 : \text{bit}_j = 1} j$ has zero congruence defect on XOR, whereas OR (`H_inf(x & y)`), AND (`H_inf(x | y)`), and ADD (`H_inf((x+y)^x^y)`) retain cross-bit carry terms.

---

## Lesson 7: Two's-Complement Transfer (`~x = -1 - x`), Seam Carries & Horizon Bit

In two's-complement arithmetic, bitwise complement $n(x) := \sim x = -1 - x$ satisfies $x + n(x) = -1$. Because $-1$ is odd, **one member of $\{x, n(x)\}$ is even**:

| Integer `x` | Complement `n(x) = -1 - x` | Even Member | Half-Transfer `h` | Next State `T(x) = x - h` | Next Complement `n(T(x)) = n(x) + h` |
| ---: | ---: | :--- | ---: | ---: | ---: |
| `6` | `-7` | `x = 6` | `6 / 2 = +3` | `6 - 3 = 3` | `-7 + 3 = -4` |
| `7` | `-8` | `n(x) = -8` | `-8 / 2 = -4` | `7 - (-4) = 11` | `-8 + (-4) = -12` |
| `11` | `-12` | `n(x) = -12` | `-12 / 2 = -6` | `11 - (-6) = 17` | `-12 + (-6) = -18` |

1. **Zero-Constant Step Formula**: Writing $(q_2, r_2) = \mathrm{divmod}(x, 2)$, subtracting half of whichever member of $\{x, n(x)\}$ is even gives $T(x) = q_2 + r_2(x + 1)$. When $x$ is odd ($r_2 = 1$), $x - \frac{-1 - x}{2} = \frac{(2 - (-1))x - (-1)}{2} = \frac{3x + 1}{2}$, deriving `3 = 2 - (-1)` and `+1 = -(-1)` directly from $x + n(x) = -1$.
2. **Zero-Mass Couple ($\sum \mu = 0$)**: An $L$-step run with $W = 2^L$, $M = 3^k$, mass $\mu = W - M$, and offset $C(v)$ is a dilation $x_L - c = (M/W)(x_0 - c)$ about $c = C/\mu$. Across $\{0, 1\}^L$, $\sum_v (2^L - 3^{\mathrm{wt}(v)}) = 4^L - (1 + 3)^L = 0$ while $\sum_v C(v) = L \cdot 4^{L-1}$.
3. **Three-Rulers Semigroup Criterion**: At $x_0 = 7$ over $L = 7$ steps ($v = (1,1,1,0,1,0,0)$, $W = 128$, $M = 81$, $\mu = 47$, arrival $x_7 = 5$, $\Delta = 2$), offset $C = 73$ satisfies:

$$73 \;=\; 128 \cdot 5 - 81 \cdot 7 \;=\; 47 \cdot 7 - 128 \cdot 2 \;=\; 47 \cdot 5 - 81 \cdot 2,$$

   and $\Delta \ge 1$ holds **if and only if** $C \notin \langle M, \mu \rangle$ and $C \notin \langle W, \mu \rangle$ ($\Delta = \lfloor 235 / 81 \rfloor - \lfloor 73 / 81 \rfloor = 2 - 0 = 2$).
4. **All-Splits Seam-Carry Identity & Horizon-Bit Selection ([`demonstrators/collatz_seam_carry_and_horizon_bit.py`](demonstrators/collatz_seam_carry_and_horizon_bit.py))**: Cutting any $m$-step run $r = ab$ at step $j$ splits $(u_r, v_r)$ into [`MOD`](MOD/MOD_DOSSIER.md) remainders $(u_a, v_b)$ and [`Q`](Q/Q_DOSSIER.md) carries $(\eta, \xi) = (\lfloor u_r / 2^j \rfloor, \lfloor v_r / 3^{k_b} \rfloor)$:

$$\Delta_r \;=\; \Delta_a + \Delta_b + \mu_a \eta + \mu_b \xi.$$

   Across all `11,098` cuts of first crossings ($3 \le m \le 16$), the suffix carry $\mu_b\xi$ is the largest positive term in **`96.4%` (`10,701`)** of cuts, and neither half descends alone in **`2,115` cuts**. Modulo $\mu$, $\Delta \equiv D = -C \cdot W^{-1} \pmod \mu$; in $(-k/3, \mu)$ the two opposite-parity aliases $D$ and $D - \mu$ are selected uniquely by the horizon spill bit $\delta = ((C + 3^k u) \gg m) \mathbin{\&} 1 = v \bmod 2$. *(Scope guard: this demonstrator verifies the finite-length identities at every $m$ and conditional bounds through $2^{40}$; scene-level nonsymmetric closure at $n = 0$ via unrestricted pure-order uniqueness and the uniform `-2` $2$-adic complement-carry defect lives in sibling repos `collatz` and `relational-distinction`, with start-free variable-word exhaustion above $2^{40}$ tracked separately in the single-carrier register.)*
5. **$K_6$ Cut–Cycle Hodge Decomposition ($D^*D = 6I - J$)**: On $K_6$ (`15` edges), the coboundary Laplacian orthogonally splits $\mathbb{R}^{15}$ into **`5` cut dimensions $\oplus$ `10` cycle dimensions**, leaving cycle circulation $c \in \ker(D^*)$ invariant under vertex potential shifts ([`demonstrators/dirichlet_greens_carry_and_schur_memory.py`](demonstrators/dirichlet_greens_carry_and_schur_memory.py)).

---

## Lesson 8: `1.000x` Self-Pinned `[8,4,4]` Stream Carrier, Word-Free $\mathrm{GF}(8)$ Trace ALU & Chiral Multiplication

Standard `[8,4,4]` SECDED framing splits each 8-bit byte into two 4-bit nibbles, doubling stream size (`2.0x`). Maintaining a prefix-XOR accumulator $W_t = W_{t-1} \oplus b_t$ alongside a content-pinned reference $P_t$ (`P_t <- W_t` iff `syn4 == 0`) transduces bytes **bijectively at `1.000x` (`1 Byte -> 1 Byte`)**:

1. **Non-Commuting Evaluation Order ([`demonstrators/non_von_neumann_epoch_and_untime_control.py`](demonstrators/non_von_neumann_epoch_and_untime_control.py))**:
   - **Forward**: Update `W_t = W_{t-1} ^ b_t` **first**, form relative surface `Y_t = W_t ^ P_{t-1}` **before** `[8,4,4]` projection `(info4, syn4)`, emit `J_t = (info4 << 4) | syn4`, and update `P_t = W_t` **afterward** when `syn4 == 0` (natural closure density `16/256 = 1/16`). Updating `P_t` before projection collapses all `16` codewords onto `J = 0x00`.
   - **Inverse (`FOR ^ AFT ^ UN == WHOLE`)**: Reconstruct `Y_t = cw(info4) ^ leader(syn4)` **first**, unpin `W_t = Y_t ^ P_{t-1}`, and recover `b_t = W_t ^ W_{t-1}`. Recording `2` bytes `(W, P)` at page boundaries enables $O(1)$ parallel random-access decoding.
2. **Word-Free $\mathrm{GF}(8)$ Trace Bitwise-AND & Popcount (`0` Lookup Tables)**: Representing $w \in \mathbb{F}_2^7$ over $\mathrm{GF}(8) = \mathbb{F}_2[\alpha]/(\alpha^3 + \alpha + 1)$ by power-sum moments $(s, t, a) = (\bigoplus w_p p,\, \bigoplus w_p p^3,\, \bigoplus w_p)$ evaluates bitwise AND $w_1 \mathbin{\&} w_2$ and exact weight change $\mathrm{wt}(w \oplus \Delta) - \mathrm{wt}(w) = \mathrm{wt}(\Delta) - 2\,\mathrm{wt}(w \mathbin{\&} \Delta)$ across all `16,384` pairs without unpacking bits.
3. **Zero-Overhead Chiral Coset Multiplication**: Every 7-bit integer $m \in \{0..127\}$ decomposes as $m = c + s \cdot 2^p$ ($c \in \mathcal{C}_7$, $p = \mathrm{syn}_7(m) - 1$, $s \in \{-1, 0, +1\}$ read directly off bit $p$ of $m$), reducing $128 \times 128$ multiplication to a $16 \times 16$ codeword product plus two shifts: $a b = c_a c_b + s_b(c_a \ll p_b) + s_a(b \ll p_a)$.

*Live trace*: `python3 methodologies/explore.py --topic epoch-stream`

---

## Lesson 9: Unit-Trace Dirichlet Green's Inverse, Dispersive-Gravitational Sieve & `136 + 120` Symplectic Paulis

Across discrete Green's functions, deep-space radio science, statistical memory, and quantum error correction, stage order and minimal boundary pins determine observability ([`demonstrators/dirichlet_greens_carry_and_schur_memory.py`](demonstrators/dirichlet_greens_carry_and_schur_memory.py), [`demonstrators/relativistic_ephemeris_and_lensing_tomography.py`](demonstrators/relativistic_ephemeris_and_lensing_tomography.py), [`demonstrators/boson_fermion_stabilizer_and_symplectic_pauli.py`](demonstrators/boson_fermion_stabilizer_and_symplectic_pauli.py)):

1. **Centered Discrete Dirichlet Green's Kernel & Universal Unit-Trace Inverse**: The cyclic carry-shift matrix $C(s, r, h) = s\lfloor(r+h)/s\rfloor - r$ satisfies $C(s)^2 = \frac{s}{2}T(s)$, and its active $(s-1)\times(s-1)$ block $T_+(s)$ has exact bounded-integer inverse $2s\,T_+(s)^{-1} = (I_{s-1}+J_{s-1})L_{s-1} \in \{-1,0,1,2,3\}$ ($s \ge 3$) with diagonal $(3, 2, \dots, 2, 3)$ and **universal unit trace $\operatorname{tr}(T_+(s)^{-1}) = (3 + 2(s-3) + 3)/(2s) = 1$ for every $s \ge 2$**.
2. **Dispersive-Gravitational Homogeneity Sieve, Lens Curl & Dynamic Schur Split**: Applying $(\partial_\omega - \omega^{-1})\omega^p = (p-1)\omega^{p-1}$ annihilates weak-field GR ($1+\gamma=2$, $p=1$) delay while doubling cold-plasma phase ($p=-1$), whereas two scalar gravitational lens planes with non-commuting symmetric shears $[U_2, U_1] \ne 0$ generate skew-symmetric image rotation $A - A^T = b[U_2, U_1] \ne 0$. Meanwhile, $K_2 = \begin{pmatrix}3 & -1\\-1 & 2\end{pmatrix}$ and $K_8 = \begin{pmatrix}9/2 & -4\\-4 & 8\end{pmatrix}$ share identical static boundary Schur stiffness $K_{\mathrm{eff}} = 5/2$, yet differ $4\times$ in conditional interior thermal variance ($\Theta/2$ vs. $\Theta/8$) and Mori–Zwanzig relaxation ($e^{-2t}$ vs. $16 e^{-8t}$).
3. **Unimodular $\hbar$-Elimination & Bose–Fermi `[7,4,3]` Stabilizers**: Subtracting integer exponent rows of $R_\infty$ and $\sigma_{\mathrm{SB}}$ over the 7 SI base units cancels $\hbar^{-3}$ unimodularly to yield $15\sigma_{\mathrm{SB}} e^4 m_e c = 16\pi^5 k_B^4 \varepsilon_0^2 R_\infty$ ([`demonstrators/integer_lattice_torsion_solver.py`](demonstrators/integer_lattice_torsion_solver.py)). For four qubits, transposition in the computational basis preserves 136 Hermitian Pauli matrices and negates 120. Count the $Y$ factors in a Pauli tensor product to find its sign. In the thermal example, independent bosonic modes have the same parity syndrome law as independent binary modes of the same fugacities at infinite Fock cutoff. See the [worked letter](shipping_pack/E2_BOSE_FERMI_LETTER_BRIEF.md) for the assumptions of each calculation.

*Live trace*: `python3 methodologies/explore.py --topic physics-quantum` · *Verify all 12 continuum pillars*: `python3 methodologies/general_mathematics_continuum.py --self-test`

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Corpus Synthesis](WHY_2026_WORLD_IMPACT_AND_CORPUS_SYNTHESIS.md) · **[Core Guides](README.md)** · **[Demonstrators](demonstrators/README.md)** · **[Master Index](ALPHABET_DOSSIER_INDEX.md)** · **[Overview](README.md)** · [Methods & Proofs](METHODS.md) →
<!-- COSMIC-NAV-BOTTOM -->
