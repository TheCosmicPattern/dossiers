# `OP-PLUS` (`+`) — Addition, Direct Sum, Positional Shift, Carry Generator & Telescoping Sum

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Operators & Punctuation](README.md)** · ← [OP-02 -](OP_02_MINUS_SUB_DIFF_DOSSIER.md) \| [OP-04 *](OP_04_STAR_MULT_CONVOLVE_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Misunderstanding Addressed, Intuition & Concrete Witness

- **Misunderstanding Addressed:** Treating integer addition `u + v` as carry-free bitwise `XOR` (`u ^ v`), or assuming a summed port reading `z1 + z2 = 0` pins `(z1, z2) = (0, 0)`.
- **Space Bridged:** Between carry-free `u ^ v` and full integer addition `u + v = (u ^ v) + 2*(u & v)`, and between scalar sum `z1 + z2` and internal counter-flow `z1 - z2`.
- **Concrete Picture (`Carry Overlap 2(u & v)` & `wt(u ^ v)` Orientation Bits):**
  1. Knowing both the bitwise meet `h = u & v` and symmetric difference `k = u ^ v` fixes `u + v = 2h + k` completely, and recovering the ordered pair `(u, v)` needs **only** `wt(k)` orientation bits `s = u & k` (`u = h ^ s, v = h ^ (k ^ s)`), with zero bits spent on bits where `u` and `v` agree.
  2. On `{-2..2}^2`, five distinct counter-flows `(-2,2), (-1,1), (0,0), (1,-1), (2,-2)` all sum to `z1 + z2 = 0` (`U = 4` aliases) until `z1 - z2` is retained.
- **Reason:** Addition differs from `XOR` by the doubled carry `2*(u & v)`, and `z1 + z2` annihilates `(1, -1)`.
- **Failing Twin:** Replacing `u + v` with `u ^ v` drops `2*(u & v)` whenever `u & v != 0`; masking carry before Kogge–Stone propagation breaks multi-bit addition.
- **7-Bit Complement & Parity Geometry:** `0x2B` (`'+'`) $\oplus \mathtt{0x7F} = \mathtt{0x54}$ (`'T'`; `43 + 84 = 127`, bit-weights `4 + 3 = 7`) — fixed-width bitwise duality, distinct from carrier exclusion ($E = 20$).

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Arithmetic · Logic · Description) |
|---|---|---|
| **`OP-PLUS`** | Evaluates sum `u + v` without separating `CROSS(Lp, Lg, Lc, Ln)` prefix-carry propagation or `wt(u ^ v)`-bit pair orientation; retains only the scalar sum `z1 + z2`, omitting internal counter-balancing differences `z1 - z2`. | Unifies parallel prefix-carry addition with Boolean gates (`CROSS(Lp, Lg, Lc, Ln)`), couples `z1 + z2` with `z1 - z2`, and codes ordered pairs in `wt(u ^ v)` bits. |

- **Minimal Executable Witness (`interaction_constitution:linear_elimination`, $|K| = 25$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `(-2, 2)` retains $|H(p)| = 5$ compatible candidates (`1` reference state + **$U = 4$ unresolved aliases**) and leaves **$E = 20$ excluded states** ($U + E = 4 + 20 = 24 = M(x)$), with **$|N(R)| = 200$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 4$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "OP-PLUS"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `(-2, 2)` | `0` | `(-2, 2)` | **Reference State** ($x \in H(\Omega; x)$) |
| `(-1, 1)` | `0` | `(-1, 1)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `(-2, -2)` | `-4` | `(-2, -2)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `(-2, -1)` | `-3` | `(-2, -1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`OP-PLUS`) |
|---|---|
| **Identifier & Notation** | `OP-PLUS` (`+`) — **Addition, Direct Sum, Positional Shift, Carry Generator & Telescoping Sum** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x2B` (`43`, `0b0101011`, 4-bit codeword `0000`) $\leftrightarrow$ `0x54` (`84` = `'T'`; `43 + 84 = 127`, bit weight `4 + 3 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:linear_elimination` ($\lvert K \rvert = 25$, $\lvert H(p) \rvert \in [1, 5]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `(-2, 2)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(z1, z2) in {-2..2}^2 (\|K\| = 25), u + v = 2*(u & v) + (u ^ v), & CROSS(M, 0, M, 0; a, b)` \| **Evaluation**: `O(PLUS; z1, z2) = z1 + z2; prefix-carry sum (a ^ b) ^ (carry(a, b) << 1) with wt(u ^ v) pair orientation bits` \| **Difference**: `'+' (0x2B) ^ 'T' (0x54) == 0x7F; ker(z1 + z2) has 5 states; s = u & (u ^ v) recovers ordered (u, v) from (u & v, u ^ v)` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Additive total $q_+(z_1, z_2) = z_1 + z_2$ (or $N = \sum_{r=0}^{m-1} \nu(r)$). |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Grounded first-coordinate section $s(S) = (S, 0)$, concentrating the entire sum in the first coordinate. |
| **Kernel Residual ($\ker(q; s)$)** | The relative internal redistribution / antisymmetric difference $z_1 - z_2$ (or the weak-composition simplex $\mathrm{Comp}_m(N)$ of size $\binom{N+m-1}{m-1}$). |
| **Annihilator ($C \cdot E = 0$) & Closure** | On $\mathbb{Z}^m$, the total-sum covector $C_+ = \begin{pmatrix} 1 & 1 & \dots & 1 \end{pmatrix}$ annihilates the entire $(m-1)$-dimensional zero-sum coboundary subspace $B_\Delta = \{v \in \mathbb{Z}^m : \sum v_i = 0\}$ ($C_+ B_\Delta = 0$). \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=4$, excluded $E=20$, $U+E=24$, forbidden joint pairs $\lvert N(R) \rvert = 200$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Positive integers $n = \sum_{k=1}^n 1$, triangular partial sums $T_n = n(n+1)/2$, Pascal binomial recurrence $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$, and slice coordinate $s = N + m - 1$ \| **Complementary**: Section addition carry cocycle $\Gamma(m; u, v) = \Phi(m; u) + \Phi(m; v) - \Phi(m; u+v)$ and carry-free bitwise XOR $x \oplus y = (x + y) - 2(x \mathbin{\&} y)$ \| `python3 methodologies/implicative_math_engine.py --lookup "OP-PLUS"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `+` (`U+002B` = 43 = `0x2B`, 7-bit `0b0101011`, `[7,4,3]` codeword `0x2A`, syndrome `1`, leader `0x01`, 7-bit complement `0x7F ^ 0x2B = 0x54` = `'T'`)

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

In integer and binary arithmetic, `+` is not a carry-free juxtaposition. Instead, integer addition combines the carry-free bitwise `XOR` surface $x \oplus y$ with the exact doubled overlap carry $2(x \mathbin{\&} y)$:

$$x + y = (x \oplus y) + 2(x \mathbin{\&} y), \qquad \mathrm{CROSS}(M, 0, M, 0;\, a, b) = (a \oplus b) \oplus (\mathrm{carry}(a, b) \ll 1).$$

1. **16-Op Prefix-Carry Unification & Evaluation Precedence (`evaluation order`)**: In $\mathrm{CROSS}(L_p, L_g, L_c, L_n;\, a, b) = (P \mathbin{\&} L_p) \oplus (G \mathbin{\&} L_g) \oplus ((C \ll 1) \mathbin{\&} L_c) \oplus L_n$, parallel Kogge–Stone carry $C$ must propagate from $(P, G) = (a \oplus b,\, a \mathbin{\&} b)$ **first** before applying mask $L_c = M$; gating before carry propagation drops multi-bit ripple carries.
2. **Support-Restricted Pair Orientation (`minimal interface`)**: Given $h = u \mathbin{\&} v$ and $k = u \oplus v$ ($h \mathbin{\&} k = 0$), recovering the ordered pair $(u, v)$ from $u + v = 2h + k$ requires **only** $\mathrm{wt}(k)$ orientation bits $s = u \mathbin{\&} k \subseteq k$ ($u = h \oplus s$, $v = h \oplus (k \oplus s)$).
3. **Gap-Shift & Completion Conservation**: In discrete complement sections, $V(m, B; x) = x + \beta(m, B; x)$ shifts index $x$ by omitted gaps below it, while $U(x; J) + E(x; J) = M(x)$ conserves the domain's full resolving span.

### Co-Present Coordinates Across the Shared Scene

What `+` discards when forming a sum $z_1 + z_2$ or $\sum p_j$ is the internal partition or factor ownership: in `Sigma_sum` on `(2,3,5,7)`, $2 + 5 = 7$ collides with $7$, separated on the same subset by `*` ([`OP-STAR`](OP_04_STAR_MULT_CONVOLVE_DOSSIER.md) / `Pi_prod`, where $2 \times 5 = 10 \ne 7$), and in `linear_elimination`, $z_1 + z_2$ stands paired on $(z_1, z_2)$ with the antisymmetric difference $z_1 - z_2$ in `-` ([`OP-MINUS`](OP_02_MINUS_SUB_DIFF_DOSSIER.md)) and [`LAT-K`](../FIELDS/01_RELATIONS/LAT_K_DOSSIER.md).

### Involutions, Complements & Annihilators

ASCII `+` (`0x2B` = `43` = `0b0101011`, one bit-flip `42 ^ 1` from the alternating `[7,4,3]` codeword `*`) has 7-bit bitwise complement `0x7F ^ 0x2B = 0x54` (`84` = `'T'`, transition matrix & additive total, with `43 + 84 = 127` and weight `4 + 3 = 7`). Under componentwise histogram addition `add_histograms(nu, mu)`, the signed contrast profile satisfies exact linearity: $D(\nu + \mu) = D(\nu) + D(\mu)$.

## 4. 16-Operation Prefix-Carry Unification & Support-Restricted Pair Orientation

Over bitwise propagate $P = a \oplus b$, generate $G = a \mathbin{\&} b$, and parallel Kogge–Stone prefix carry $C = \mathrm{carry}(a, b)$, a single 4-mask selector unifies all Boolean gates with modular addition and subtraction:

$$\mathrm{CROSS}(L_p, L_g, L_c, L_n;\, a, b) \;=\; (P \mathbin{\&} L_p) \;\oplus\; (G \mathbin{\&} L_g) \;\oplus\; \bigl((C \ll 1) \mathbin{\&} L_c\bigr) \;\oplus\; L_n.$$

| Operation | Selector Masks `(Lp, Lg, Lc, Ln)` | Algebraic Formula | Carry / Complement Coupling |
|---|---|---|---|
| **Bitwise `XOR` (`^`)** | `(M, 0, 0, 0)` | $P = a \oplus b$ | Zero carry mask (`Lc = 0`), linear over $\mathbb{F}_2$ |
| **Bitwise `AND` (`&`)** | `(0, M, 0, 0)` | $G = a \mathbin{\&} b$ | Doubly occupied carry-generator seats |
| **Bitwise `OR` (`\|`)** | `(M, M, 0, 0)` | $P \oplus G = a \mathbin{\vert} b$ | Disjoint union of single-bit $P$ and overlap $G$ |
| **Modular `ADD` (`+`)** | `(M, 0, M, 0)` | $P \oplus (C \ll 1) = (a + b) \bmod 2^w$ | Prefix carry tree $C$ folded into bit $i + 1$ |
| **Modular `SUB` (`-`)** | `~CROSS(M, 0, M, 0; ~a, b)` | $\lnot(\lnot a + b) \equiv a - b \pmod{2^w}$ | Ones'-complement conjugation avoids extra `+1` chain |

- **Support-Restricted Pair Orientation (`wt(k)` Bits)**: In $u + v = 2(u \mathbin{\&} v) + (u \oplus v)$, shared meet $h = u \mathbin{\&} v$ and symmetric difference $k = u \oplus v$ satisfy $h \mathbin{\&} k = 0$. Reconstructing the ordered pair $(u, v)$ requires **only** $\mathrm{wt}(k)$ orientation bits $s = u \mathbin{\&} k \subseteq k$ via $u = h \oplus s$ and $v = h \oplus (k \oplus s)$ (`0` bits needed on agreed-`0` or agreed-`1` seats).
- **Evaluation Precedence (`evaluation order`) & Minimal Interface (`minimal interface`)**: Compute parallel prefix carry $C$ from $(P, G)$ **first** before masking $(C \ll 1) \mathbin{\&} L_c$; gating before prefix propagation severs multi-bit carry chains. Across `1,023` pairs of the first `7` prime-base blocks `(3,2)..(19,21)`, `divmod(b(x+y), p)` transports additively via `(q_x + q_y + (r_x + r_y)//p, (r_x + r_y)%p)`, passing only the single carry bit `(r_x + r_y)//p in {0, 1}`.

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:linear_elimination`, $|K| = 25$)**: Evaluating Observation 1 at anchor `(-2, 2)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 5 - 1 = 4$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 20$ states ($M(x) = 24$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -15$ across $[-23, -15]$):

$$U(x; a) + E(x; a) = 4 + 20 = 24 = M(x), \qquad \frac{4}{24} + \frac{20}{24} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `(-2, 2)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 4, 0, 20)` (summing to `|K| = 25`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor); `U_min = 0 < U_max = 4` (mixed regular/singular rank-drop seam across `K`). Boundary sums (`z1 + z2 = +-4`) already isolate corners (`U = 0`), whereas balanced interior sums like `z1 + z2 = 0` pool up to 5 counter-flowing pairs (`U = 4`, `(-z, +z)`) until a second independent coordinate closes `|H(Omega)| = 1`. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `225` marginal output combinations, only `25` occur on valid states, leaving **`|N(R)| = 200` impossible joint pairs** (for instance `(0, (-2, -2)), (0, (-2, -1))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:linear_elimination` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 200$ inadmissible `(Obs 1, Obs 2)` pairs (`225 - 25 = 200`). Minimal cross-boundary interaction requires `3` bit(s) from Observation 2 ($\lceil \log_2(5) \rceil = 3$ across $U \in [0, 4]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:linear_elimination` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:linear_elimination`, Observation 1 fiber size reaches `|H(p)| <= 5` (with `U(x; a) = 4` here and `U <= 4` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:linear_elimination`).
- **Additional Domain Note**: Over cyclotomic atoms $A(b) = (b-1, b+1, b^2+b+1, b^2-b+1)$, additive subset sums collide in every base ($A_0 + A_1 + A_3 = A_2$), whereas subset products separate them ($9009 \ne 111$ at $b = 10$); reconstructing $(u, v)$ from $(u \mathbin{\&} v, u \oplus v)$ needs exactly $\mathrm{wt}(u \oplus v)$ orientation bits.
- **Verified Equation Domains**:
  - **`interaction_constitution:linear_elimination`** (`|K| = 25`, attained output pairs `|A(R)| = 25`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 9 x 25 = 225`, **impossible joint pairs `|N(R)| = 200`**): `|H(p)| in [1, 5]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 4]`, span `M in [24, 24]`, contrast `D in [-23, -15]`. Anchor `(-2, 2)` -> `Obs 1 = 0`, `Obs 2 = (-2, 2)` (`|H(p)|=5`, `E=20`, `|H(Omega)|=1`, `U=4`, `M=24`, `D=-15`).
  - **`magnetic:cycle_flux_return`** (`|K| = 27`, attained output pairs `|A(R)| = 27`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 7 x 27 = 189`, **impossible joint pairs `|N(R)| = 162`**): `|H(p)| in [1, 7]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 6]`, span `M in [26, 26]`, contrast `D in [-25, -13]`. Anchor `('cycle', -1, 0, 1)` -> `Obs 1 = 0`, `Obs 2 = (-1, 0, 1)` (`|H(p)|=7`, `E=20`, `|H(Omega)|=1`, `U=6`, `M=26`, `D=-13`).
  - **`magnetic:grounded_harmonic_offset`** (`|K| = 108`, attained output pairs `|A(R)| = 108`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 91 x 12 = 1092`, **impossible joint pairs `|N(R)| = 984`**): `|H(p)| in [1, 6]`, `|H(f)| in [9, 9]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 5]`, span `M in [107, 107]`, contrast `D in [-106, -96]`. Anchor `('harmonic', -1, 1, 1, 1)` -> `Obs 1 = (0, 0, 0, 0)`, `Obs 2 = (-1, 1)` (`|H(p)|=6`, `E=102`, `|H(Omega)|=1`, `U=5`, `M=107`, `D=-96`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`OP-PLUS`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 20` excluded (distinct from 7-bit complement `0x7F ^ 0x2B = 0x54` = `'T'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 4` unresolved (`U in [0, 4]`, `U + E = 24 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 200$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 25 \hookrightarrow K'$; 12-bit vector `0x577` (`256/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A2_EVEN_PARITY_INDEX`, `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`, `A10_MULTI_SCENE_ROLE`; attribute `A3_INTERIOR_SLOT` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 6. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md`](00_OPERATOR_SYMBOLOGY_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: addition (`+`), direct sum, mean/total, `Sum`, and translation
- **Typed Greek Operations**: `Theta_total` (`a + b + c`), `Sigma_sum` (`sum_{j in mask} p_j`), `zeta` (`sum_{d|n} phi(d) = n`), `Eta_unit` (`+ 1` carry step)
- **Latin & Companion Roles**: [`LAT-A`](../FIELDS/07_LINGCODE/LAT_A_DOSSIER.md) (channel admission & additive shift), [`LAT-B`](../FIELDS/02_LOGIC_AND_COMPOSITION/LAT_B_DOSSIER.md) (bridge sum $z(1) + z(2)$), [`LAT-G`](../FIELDS/04_NUMERALS_AND_CODES/LAT_G_DOSSIER.md) (ground offset $g + v_n$), [`LAT-S`](../FIELDS/08_PHYSICS/LAT_S_DOSSIER.md) (prefix summation & slice index)
- **Verified Equation Domains**: `interaction_constitution:linear_elimination`, `magnetic:cycle_flux_return`, `magnetic:grounded_harmonic_offset`
- **Primary Integer & Combinatorial Invariants**: Positive integers $n = \sum_{k=1}^n 1$, triangular partial sums $T_n = n(n+1)/2$, Pascal binomial recurrence $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$, and slice coordinate $s = N + m - 1$
- **Complementary & Kernel Invariants**: Section addition carry cocycle $\Gamma(m; u, v) = \Phi(m; u) + \Phi(m; v) - \Phi(m; u+v)$ and carry-free bitwise XOR $x \oplus y = (x + y) - 2(x \mathbin{\&} y)$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `(-2, 2)` in `interaction_constitution:linear_elimination` ($|K| = 25$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 5$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:linear_elimination`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`OP-PLUS`)**: What observable $O(\text{role}; x)$ and variation law does `OP-PLUS` evaluate on `interaction_constitution:linear_elimination`, and how does its 7-bit mirror `0x7F ^ 0x2B` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 5 - 1 = 4$ and $E(x; a) = |K| - |H(p)| = 25 - 5 = 20$, with $4 + 20 = 24 = M(x)$ (`4/24 + 20/24 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 225$ marginal grid combinations, $|A(R)| = 25$ occur, leaving **$|N(R)| = 200$** impossible joint output pairs.
- **Answer 3**: `OP-PLUS` evaluates `O(PLUS; z1, z2) = z1 + z2; prefix-carry sum (a ^ b) ^ (carry(a, b) << 1) with wt(u ^ v) pair orientation bits` with variation law `'+' (0x2B) ^ 'T' (0x54) == 0x7F; ker(z1 + z2) has 5 states; s = u & (u ^ v) recovers ordered (u, v) from (u & v, u ^ v)`. Its 7-bit ASCII mirror is `0x7F ^ 0x2B = 0x54` (`84` = `'T'`, `43 + 84 = 127`, bit weight `4 + 3 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 20`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [OP-02 -](OP_02_MINUS_SUB_DIFF_DOSSIER.md) · **[Operators & Punctuation](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [OP-04 *](OP_04_STAR_MULT_CONVOLVE_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
