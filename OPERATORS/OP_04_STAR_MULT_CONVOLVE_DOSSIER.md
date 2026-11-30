# `OP-STAR` (`*`) — Multiplication, Bilinear Leverage, Scale Dilation, Subset Product & Convolution

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Operators & Punctuation](README.md)** · ← [OP-03 +](OP_03_PLUS_ADD_SUM_DOSSIER.md) \| [OP-05 /](OP_05_SLASH_DIV_QUOTIENT_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`OP-STAR`)**: `'*'` (`42 = 0b0101010`) and `'U'` (`85 = 0b1010101`) satisfy `'*' ^ 'U' = 0x7F`: `divmod((b*x)*(b*y), p)` transports `*` across `1,023` prime-base pairs while uncentered affine products fail on `880 / 1,023` nonzero pairs, and cyclotomic masks satisfy `P(u)*P(v) = P(u ^ v)*P(u & v)^2` across `7,680` pairs (`port_dual_transport`).
- **Misunderstanding Addressed**: People routinely multiply affine-encoded records before uncentering/rescaling, or assume power product `e * f = 0` pins a port state uniquely without checking whether `(e/s, s*f)` leaves a transformer scale gauge.
- **Space Bridged**: Bridges two-port bilinear power `e * f` (`|H(p)| = 27`, `|H(Omega)| = 3` at `(0, 0, s)`) to centered modular transport `divmod((b*x)*(b*y), p)` and cyclotomic bitmask product `P(u)*P(v) = P(u^v)*P(u&v)^2`.
- **7-Bit Complement & Parity Geometry**: `0x2A` ('*') $\oplus \mathtt{0x7F} = \mathtt{0x55}$ ('U'; `42 + 85 = 127`, bit-weights `3 + 4 = 7`) — distinct from carrier exclusion ($E = 48$).
- **Concrete Picture (`OP-STAR` on `port dual transport`)**: Bilinear product `e * f` hides reciprocal scale `(e/s)*(s*f)` and leaves a 3-state scale gauge at `(0, 0, s)`; across `1,023` reptend-block pairs, multiplying affine records before centering fails on `880 / 1,023` nonzero pairs, while subset products obey `P(u)*P(v) = P(u ^ v)*P(u & v)^2` across all `7,680` cyclotomic pairs (`b = 2..31`).
  - **Reason:** Uncentering affine records first preserves exact `divmod((b*x)*(b*y), p)` transport across all `1,023` pairs, and keeping `(u ^ v, u & v)` separates `P(u)*P(v)` without collision.
  - **Failing Twin:** Multiplying affine records before subtracting `beta` and rescaling by `alpha^-1` fails on all `880 / 1,023` nonzero pairs, and reading only `e * f = 0` pools all `27` single-axis and double-zero port states together.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Arithmetic · Logic · Description) |
|---|---|---|
| **`OP-STAR`** | Multiplies affine/scaled records before centering (`880 / 1,023` failures) and collapses `0 * f = 0` and `(e/s)*(s*f)` fibers; records scalar port power `e * f` alone without separating reciprocal impedance scaling `(e/s, s*f)`. | Separates two-port `(e/s, s*f)` scaling, maintains centering-first affine record multiplication (`880 / 1,023` nonzero pairs), and factors subset products via `(u ^ v, u & v)`. |

- **Minimal Executable Witness (`interaction_constitution:port_dual_transport`, $|K| = 75$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `(-2, 0, 1)` retains $|H(p)| = 27$ compatible candidates (`1` reference state + **$U = 26$ unresolved aliases**) and leaves **$E = 48$ excluded states** ($U + E = 26 + 48 = 74 = M(x)$), with **$|N(R)| = 390$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 26$ down to `0` (with an explicit datum anchor pinning surviving internal gauge fibers $|H(\Omega)| \in [1, 3]$) (`python3 methodologies/implicative_math_engine.py --lookup "OP-STAR"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `(-2, 0, 1)` | `0` | `(-2, 0)` | **Reference State** ($x \in H(\Omega; x)$) |
| `(-2, 0, 2)` | `0` | `(-1, 0)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `(-2, -2, 1)` | `4` | `(-2, -2)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `(-2, -1, 1)` | `2` | `(-2, -1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`OP-STAR`) |
|---|---|
| **Identifier & Notation** | `OP-STAR` (`*`) — **Multiplication, Bilinear Leverage, Scale Dilation, Subset Product & Convolution** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x2A` (`42`, `0b0101010`, 4-bit codeword `0100`) $\leftrightarrow$ `0x55` (`85` = `'U'`; `42 + 85 = 127`, bit weight `3 + 4 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:port_dual_transport` ($\lvert K \rvert = 75$, $\lvert H(p) \rvert \in [6, 27]$, $\lvert H(\Omega) \rvert \in [1, 3]$; anchor `(-2, 0, 1)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(e, f, s) in port_dual_transport (\|K\| = 75), 1023-pair affine transport, & 7680-pair cyclotomic P(u)*P(v)` \| **Evaluation**: `O(STAR; e, f, s) = e * f; divmod((b*x)*(b*y), p) & cyclotomic overlap P(u)*P(v) = P(u ^ v)*P(u & v)^2` \| **Difference**: `'*' (0x2A) ^ 'U' (0x55) == 0x7F; 0*f = 0 scale gauge \|H(Omega)\| = 3; uncentered affine product fails on 880/1023 pairs` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Product value $q_*(e, f, s) = e \cdot f$ (or subset product $\prod_{j \in \mathrm{mask}} p_j$). |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Unit-scale section $s(P) = (P, 1, 1)$ (or squarefree prime-factorization section). |
| **Kernel Residual ($\ker(q; s)$)** | The hyperbolic transformer gauge $(e/s, s f)$ (Observation 2 in `port_dual_transport`), the zero-absorber fiber whenever $e=0$ or $f=0$, and the squared overlap factor $P(x \mathbin{\&} y)^2$ in $P(x) P(y) = P(x \oplus y) P(x \mathbin{\&} y)^2$. |
| **Annihilator ($C \cdot E = 0$) & Closure** | On non-zero factors, $q_*(e, f, s) = e * f$ annihilates the hyperbolic scale-gauge tangent $B_{\mathrm{scale}} = (e, -f, s)^T$ ($\delta(e f) = f\,\delta e + e\,\delta f = 0$ along $\delta e / e = -\delta f / f$), and at $e = 0$ it annihilates $\delta f$ and $\delta s$ completely. In `port_dual_transport` ($\lvert K\rvert=75$), $\lvert H(p)\rvert \in [6, 27], \lvert H(\Omega)\rvert \in [1, 3], U \in [5, 26], M \in [72, 74]$. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$ + gauge anchor ($\lvert H(\Omega) \rvert \in [1, 3]$); aliases $U=26$, excluded $E=48$, $U+E=74$, forbidden joint pairs $\lvert N(R) \rvert = 390$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Primorial products $p_n\# = \prod_{k=1}^n p_k$, factorials $n! = \prod_{k=1}^n k$, Cauchy binomial convolutions $\sum_j \binom{a}{j}\binom{b}{n-j} = \binom{a+b}{n}$, and slice product scalings \| **Complementary**: Additive prime-subset sums $\Sigma_{\mathrm{sum}}$ (companion of $\Pi_{\mathrm{prod}}$) and $p$-adic valuations $\nu_p(a b) = \nu_p(a) + \nu_p(b)$ converting `*` into `+` \| `python3 methodologies/implicative_math_engine.py --lookup "OP-STAR"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `*` (`U+002A` = 42 = `0x2A`, 7-bit `0b0101010`, `[7,4,3]` codeword `0x2A`, syndrome `0`, leader `0x00`, 7-bit complement `0x7F ^ 0x2A = 0x55` = `'U'`)

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

In the finite joint difference law, when both an operator $R$ and a state $z$ vary simultaneously across a transition,

$$\Delta(R z) = R\,\Delta z + (\Delta R)\,z + (\Delta R) * (\Delta z).$$

1. **Bilinear Cross-Term & Affine Record Transport (`880 / 1,023` Uncentered Failures)**: Multiplication `*` in $(\Delta R) * (\Delta z)$ gives the exact finite bilinear term where linear approximations break down. Across the `1,023` pairs of the first `7` prime-base reptend blocks `(3,2)..(19,21)`, `divmod((b x)(b y), p) = (p q_x q_y + q_x r_y + q_y r_x + (r_x r_y)//p, (r_x r_y)%p)` transports `*` exactly, whereas multiplying affine/scaled records $R(x) = \alpha x + \beta$ **before** centering/rescaling (`evaluation order`) fails on all **`880 / 1,023`** nonzero pairs.
2. **`7,680`-Pair Cyclotomic Bitmask Overlap (`minimal interface`)**: Across $b = 2..31$ (`30 x 256 = 7,680` pairs) on $A(b) = (b-1, b+1, b^2+b+1, b^2-b+1)$ ($A_1 A_3 - A_0 A_2 = 2$), subset products satisfy $P(u) P(v) = P(u \oplus v)\,P(u \mathbin{\&} v)^2$ with minimal pair interface `(u ^ v, u & v)`, separating additive collision $A_0 + A_1 + A_3 = A_2$ at $b = 10$ (`9009 != 111`) while losing injectivity at $b = 2$ where $A_0(2) = 1$.

### Co-Present Coordinates Across the Shared Scene

In `port_dual_transport` ($|K|=75$), the power product $e * f$ (Observation 1) is invariant under reciprocal scaling $(e/s) * (s f) = e * f$, paired on the same port state with the impedance ratio `(e/s, s*f)` in `/` ([`OP-SLASH`](OP_05_SLASH_DIV_QUOTIENT_DOSSIER.md)). At $e * f = 0$, `*` collapses all 27 zero-effort or zero-flow triples into a single 27-element zero fiber ($|H(p)| = 27, U \in \{24, 26\}$), requiring `(e/s, s*f)` and the scale $s$ to resolve.

### Involutions, Complements & Annihilators

ASCII `*` (`0x2A` = `42` = `0b0101010`, an exact alternating standard `[7,4,3]` codeword with syndrome `0`) has 7-bit bitwise complement `0x7F ^ 0x2A = 0x55` (`85` = `'U'` = `0b1010101`, the opposite alternating standard `[7,4,3]` codeword). Thus `42` (`*`) and `85` (`U`) are the two pure alternating `[7,4,3]` codewords: `0b0101010 ^ 0b1010101 = 0b1111111 = 127`.

## 4. Zero-Absorber Nullspace (`0 * f = 0`) & 3-State Transformer Scale Gauge (`|H(Omega)| = 3`)

Multiplication `*` exhibits an **Archetype V zero-absorber singularity** ($0 \cdot f = 0$) on `interaction_constitution:port_dual_transport` ($\lvert K\rvert = 75$ triples $(e, f, s) \in \{-2..2\}^2 \times \{1, 2, 3\}$), partitioning the carrier into three exact algebraic strata (`48 + 24 + 3 = 75`):

| Port Stratum on `port_dual_transport` | State Count | Primary Power $e \cdot f$ | Scaled Pair $(e/s,\, s f)$ | Joint Horizon $\lvert H(\Omega)\rvert$ | Null-Place / Gauge Mechanism |
|---|---:|---|---|---|---|
| **1. Active Nonzero Power ($e \ne 0,\, f \ne 0$)** | `48` | Nonzero ($\lvert H(p)\rvert \in [6, 12]$) | Nonzero in both slots | **`1`** (singleton) | Ratio $(s f)/(e f) = s/e$ and $e$ pin transformer scale $s \in \{1, 2, 3\}$ uniquely |
| **2. Single-Axis Open/Short ($e = 0 \oplus f = 0$)** | `24` | `0` (pooled in $\lvert H(p)\rvert = 27$) | One slot nonzero ($e/s \ne 0$ or $s f \ne 0$) | **`1`** (singleton) | Zero-absorber $0 \cdot x = 0$ hides the nonzero partner in Obs 1, resolved by Obs 2 |
| **3. Double-Zero Origin ($(0, 0, s)$, $s \in \{1,2,3\}$)** | **`3`** | `0` (pooled in $\lvert H(p)\rvert = 27$) | `(0, 0)` on all 3 scales | **`3`** (scale gauge) | Both $0 \cdot 0 = 0$ and $(0/s, s \cdot 0) = (0, 0)$ absorb $s$, leaving a 3-state scale gauge |

## 5. Affine Record Transport (`880 / 1,023` Uncentered Failures) & `7,680`-Pair Cyclotomic Overlap

Across the first `7` prime-base blocks $(p, b) \in \{(3,2), (5,3), (7,10), (11,6), (13,15), (17,91), (19,21)\}$ of the least-base reptend ladder ($\sum p^2 = 9 + 25 + 49 + 121 + 169 + 289 + 361 = 1{,}023$ state pairs), Euclidean records $(q_x, r_x) = \mathrm{divmod}(b x, p)$ transport all `5` binary operations (`+`, `*`, `-`, `gcd`, `min`) losslessly when centered, while exposing why naive affine/scaled multiplication fails:

$$\mathrm{divmod}\bigl((b x)(b y),\, p\bigr) \;=\; \Bigl(p q_x q_y + q_x r_y + q_y r_x + \lfloor r_x r_y / p \rfloor,\; (r_x r_y) \bmod p\Bigr), \qquad P(u)\,P(v) \;=\; P(u \oplus v)\,P(u \mathbin{\&} v)^2.$$

- **Uncentered / Unscaled Product Defect (`880 / 1023` Nonzero Pairs)**: Under any affine coding $R(x) = \alpha x + \beta$ ($\alpha \ne 1$ or $\beta \ne 0$, such as $R(x) = b x$ with $b \ge 2$), multiplying encoded records directly gives $R(x)R(y) - R(xy) = \alpha(\alpha - 1)xy + \alpha\beta(x + y) + \beta(\beta - 1)$, failing on all $\sum (p - 1)^2 = \mathbf{880 / 1023}$ nonzero pairs (`0` failures only on the `143` zero-absorber pairs where $x = 0$ or $y = 0$ at $\beta = 0$).
- **`7,680`-Pair Cyclotomic Bitmask Overlap (`b = 2..31`)**: Over the 4-atom cyclotomic tuple $A(b) = (b - 1,\, b + 1,\, b^2 + b + 1,\, b^2 - b + 1)$, additive subset sums collide in **every** base ($A_0 + A_1 + A_3 = A_2$, corresponding to mask `11 = 0b1011` colliding with `4 = 0b0100`, while $A_1 A_3 - A_0 A_2 = 2$), whereas subset products satisfy $P(u)P(v) = P(u \oplus v)P(u \mathbin{\&} v)^2$ across all `30 x 256 = 7,680` pairs—separating `P(11) = 9009 != 111 = P(4)` at $b = 10$ while collapsing to `6` distinct values at $b = 2$ where $A_0(2) = 1$ is a multiplicative unit.
- **Evaluation Precedence (`evaluation order`) & Minimal Interface (`minimal interface`)**: Center by subtracting $\beta$ and rescaling by $\alpha^{-1}$ **first** before multiplying ($\alpha^{-1}(R(x)-\beta)(R(y)-\beta) + \beta$), or carry the exact bilinear quotient-remainder cross-terms $q_x r_y + q_y r_x + \lfloor r_x r_y / p \rfloor$; multiplying before uncentering corrupts `880 / 1,023` pairs. For subset products, the minimal lossless pair interface is `(u ^ v, u & v)`.

## 6. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:port_dual_transport`, $|K| = 75$)**: Evaluating Observation 1 at anchor `(-2, 0, 1)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 27 - 1 = 26$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 48$ states ($M(x) = 74$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -21$ across $[-63, -21]$):

$$U(x; a) + E(x; a) = 26 + 48 = 74 = M(x), \qquad \frac{26}{74} + \frac{48}{74} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype V (`max |H(Omega)| > 1`) — Intrinsic Gauge / Symmetry Nullspace Surviving Joint Observation**: At anchor `(-2, 0, 1)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 26, 0, 48)` (summing to `|K| = 75`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor); `|H(Omega)| in [1, 3]` (surviving internal gauge/symmetry nullspace). Bilinear port power `e * f` hides reciprocal transformer scaling `(e/s)*(s*f)` (`U in [5, 26]`), and at the zero-effort/zero-flow origin `(0, 0, s)` a 3-state turns-ratio gauge (`|H(Omega)| = 3`) survives joint observation. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `455` marginal output combinations, only `65` occur on valid states, leaving **`|N(R)| = 390` impossible joint pairs** (for instance `(0, (-2, -2)), (0, (-1, -4))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:port_dual_transport` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 390$ inadmissible `(Obs 1, Obs 2)` pairs (`455 - 65 = 390`). Minimal cross-boundary interaction requires `5` observation bit(s) ($U \in [5, 26]$) **first**, followed **next** by `2` external reference-pin bit(s) ($\lceil \log_2(3) \rceil = 2$) to select a unique representative inside the surviving symmetry fiber $\lvert H(\Omega)\rvert \in [1, 3]$.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:port_dual_transport` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:port_dual_transport`, Observation 1 fiber size reaches `|H(p)| <= 27` (with `U(x; a) = 26` here and `U <= 26` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates observation aliasing (`U = 0`), leaving an intrinsic symmetry/scale fiber `|H(Omega)|` in `[1, 3]` that requires a separate reference/gauge pin to select a single point.
- **Additional Domain Note**: At the double-zero origin `(0, 0, s)` of `port_dual_transport`, zero-absorption `0 * f = 0` and `(0/s, s*0) = (0, 0)` annihilate the transformer ratio `s in {1, 2, 3}` in both observations, leaving an irreducible 3-state scale gauge nullspace `|H(Omega)| = 3`.
- **Verified Equation Domains**:
  - **`interaction_constitution:port_dual_transport`** (`|K| = 75`, attained output pairs `|A(R)| = 65`, `unique_occurrence_by_state = False`, marginal grid `|U(R)| = 7 x 65 = 455`, **impossible joint pairs `|N(R)| = 390`**): `|H(p)| in [6, 27]`, `|H(f)| in [1, 3]`, `|H(Omega)| in [1, 3]`, aliases `U in [5, 26]`, span `M in [72, 74]`, contrast `D in [-63, -21]`. Anchor `(-2, 0, 1)` -> `Obs 1 = 0`, `Obs 2 = (-2, 0)` (`|H(p)|=27`, `E=48`, `|H(Omega)|=1`, `U=26`, `M=74`, `D=-21`).
  - **`interaction_constitution:maxwell_flux_bound`** (`|K| = 81`, attained output pairs `|A(R)| = 10`, `unique_occurrence_by_state = False`, marginal grid `|U(R)| = 5 x 5 = 25`, **impossible joint pairs `|N(R)| = 15`**): `|H(p)| in [1, 32]`, `|H(f)| in [4, 33]`, `|H(Omega)| in [1, 16]`, aliases `U in [0, 20]`, span `M in [65, 80]`, contrast `D in [-79, -17]`. Anchor `((-1, 0), (0, -1))` -> `Obs 1 = 2`, `Obs 2 = 1` (`|H(p)|=24`, `E=57`, `|H(Omega)|=4`, `U=20`, `M=77`, `D=-33`).
  - **`magnetic:mutual_energy_cross_terms`** (`|K| = 25`, attained output pairs `|A(R)| = 25`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 9 x 25 = 225`, **impossible joint pairs `|N(R)| = 200`**): `|H(p)| in [1, 4]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 3]`, span `M in [24, 24]`, contrast `D in [-23, -17]`. Anchor `('mutual', -2, -1)` -> `Obs 1 = 19/2`, `Obs 2 = (-7, -5)` (`|H(p)|=4`, `E=21`, `|H(Omega)|=1`, `U=3`, `M=24`, `D=-17`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`OP-STAR`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 48` excluded (distinct from 7-bit complement `0x7F ^ 0x2A = 0x55` = `'U'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 26` unresolved (`U in [5, 26]`, `U + E = 74 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 390$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Obs 2 resolves `U -> 0`, leaving **Internal Gauge Nullspace** $\lvert H(\Omega)\rvert \in [1, 3]$ requiring an external datum pin |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 75 \hookrightarrow K'$; 12-bit vector `0x77E` (`512/4096` closures, key `A2_EVEN_PARITY_INDEX`, `A8_OBS2_DETERMINES_OBS1`, `A9_CODEWORD_743_UNION`, `A10_MULTI_SCENE_ROLE`; attribute `A0_SINGLETON_JOINT` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 7. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md`](00_OPERATOR_SYMBOLOGY_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: multiplication (`*`), matrix multiplication, tensor/Kronecker product, convolution, and `Product`
- **Typed Greek Operations**: `Pi_prod` (`prod_{j in mask} p_j`), `rho` (`(b*r) % m` and `(b*r) // m`), `nu_p` ($\nu_p(a b) = \nu_p(a) + \nu_p(b)$)
- **Latin & Companion Roles**: [`LAT-F`](../FIELDS/04_NUMERALS_AND_CODES/LAT_F_DOSSIER.md) & [`LAT-P`](../FIELDS/03_ARITHMETIC/LAT_P_DOSSIER.md) (port power product $e \cdot f$), [`LAT-M`](../FIELDS/05_NOTATION/LAT_M_DOSSIER.md) (coupled mass & matrix product), [`LAT-X`](../FIELDS/07_LINGCODE/LAT_X_DOSSIER.md) (Poynting cross product $E \times B$)
- **Verified Equation Domains**: `interaction_constitution:port_dual_transport`, `interaction_constitution:maxwell_flux_bound`, `magnetic:mutual_energy_cross_terms`
- **Primary Integer & Combinatorial Invariants**: Primorial products $p_n\# = \prod_{k=1}^n p_k$, factorials $n! = \prod_{k=1}^n k$, Cauchy binomial convolutions $\sum_j \binom{a}{j}\binom{b}{n-j} = \binom{a+b}{n}$, and slice product scalings
- **Complementary & Kernel Invariants**: Additive prime-subset sums $\Sigma_{\mathrm{sum}}$ (companion of $\Pi_{\mathrm{prod}}$) and $p$-adic valuations $\nu_p(a b) = \nu_p(a) + \nu_p(b)$ converting `*` into `+`

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `(-2, 0, 1)` in `interaction_constitution:port_dual_transport` ($|K| = 75$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 27$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:port_dual_transport`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`OP-STAR`)**: What observable $O(\text{role}; x)$ and variation law does `OP-STAR` evaluate on `interaction_constitution:port_dual_transport`, and how does its 7-bit mirror `0x7F ^ 0x2A` differ from carrier exclusion?
4. **Zero-Absorber Scale Gauge (`0 * f = 0`)**: On `port_dual_transport` ($\lvert K\rvert = 75$), why do `24` of the `27` zero-power states resolve to singletons under Observation 2 while `3` states retain $\lvert H(\Omega)\rvert = 3$?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 27 - 1 = 26$ and $E(x; a) = |K| - |H(p)| = 75 - 27 = 48$, with $26 + 48 = 74 = M(x)$ (`26/74 + 48/74 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 455$ marginal grid combinations, $|A(R)| = 65$ occur, leaving **$|N(R)| = 390$** impossible joint output pairs.
- **Answer 3**: `OP-STAR` evaluates `O(STAR; e, f, s) = e * f; divmod((b*x)*(b*y), p) & cyclotomic overlap P(u)*P(v) = P(u ^ v)*P(u & v)^2` with variation law `'*' (0x2A) ^ 'U' (0x55) == 0x7F; 0*f = 0 scale gauge |H(Omega)| = 3; uncentered affine product fails on 880/1023 pairs`. Its 7-bit ASCII mirror is `0x7F ^ 0x2A = 0x55` (`85` = `'U'`, `42 + 85 = 127`, bit weight `3 + 4 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 48`) depends strictly on the declared domain $K$.
- **Answer 4**: When only one of $(e, f)$ is `0` (`24` single-axis states), $(e/s, s f)$ has one nonzero coordinate that determines $s \in \{1, 2, 3\}$ uniquely (`|H(Omega)| = 1`). At $(e, f) = (0, 0)$, all `3` triples `(0, 0, 1), (0, 0, 2), (0, 0, 3)` yield `e * f = 0` and `(e/s, s*f) = (0, 0)`, forming an Archetype V scale gauge fiber `|H(Omega)| = 3`.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [OP-03 +](OP_03_PLUS_ADD_SUM_DOSSIER.md) · **[Operators & Punctuation](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [OP-05 /](OP_05_SLASH_DIV_QUOTIENT_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
