# `OP-STAR` (`*`) — Multiplication, Bilinear Leverage, Scale Dilation, Subset Product & Convolution

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Operators & Punctuation](README.md)** · ← [OP-03 +](OP_03_PLUS_ADD_SUM_DOSSIER.md) \| [OP-05 /](OP_05_SLASH_DIV_QUOTIENT_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`OP-STAR`)**: `'*'` (`42 = 0b0101010`) and `'U'` (`85 = 0b1010101`) satisfy `'*' ^ 'U' = 0x7F`: `divmod((b*x)*(b*y), p)` transports `*` across `1,023` prime-base pairs while uncentered affine products fail on `880 / 1,023` nonzero pairs, and cyclotomic masks satisfy `P(u)*P(v) = P(u ^ v)*P(u & v)^2` across `7,680` pairs (`port_dual_transport`).
- **7-Bit Complement & Parity Geometry**: `0x2A` ('*') $\oplus \mathtt{0x7F} = \mathtt{0x55}$ ('U'; `42 + 85 = 127`, bit-weights `3 + 4 = 7`) — distinct from carrier exclusion ($E = 48$).
- **Concrete Picture (`OP-STAR` on `port dual transport`)**: Bilinear product `e * f` hides reciprocal scale `(e/s)*(s*f)` and leaves a 3-state scale gauge at `(0, 0, s)`; across `1,023` reptend-block pairs, multiplying affine records before centering fails on `880 / 1,023` nonzero pairs, while subset products obey `P(u)*P(v) = P(u ^ v)*P(u & v)^2` across all `7,680` cyclotomic pairs (`b = 2..31`).

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Arithmetic · Logic · Description) |
|---|---|---|
| **`OP-STAR`** | Multiplies affine/scaled records before centering (`880 / 1,023` failures) and collapses `0 * f = 0` and `(e/s)*(s*f)` fibers; records scalar port power `e * f` alone without separating reciprocal impedance scaling `(e/s, s*f)`. | Separates two-port `(e/s, s*f)` scaling, maintains centering-first affine record multiplication (`880 / 1,023` nonzero pairs), and factors subset products via `(u ^ v, u & v)`. |

- **Minimal Executable Witness (`interaction_constitution:port_dual_transport`, $|K| = 75$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `(-2, 0, 1)` retains $|H(p)| = 27$ compatible candidates (`1` reference state + **$U = 26$ unresolved aliases**) and leaves **$E = 48$ excluded states** ($U + E = 26 + 48 = 74 = M(x)$), with **$|N(R)| = 390$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 26$ down to `0`. Across the table up to 3 occurrences still share both values (`python3 methodologies/implicative_math_engine.py --lookup "OP-STAR"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `(-2, 0, 1)` | `0` | `(-2, 0)` | **Reference State** ($x \in H(\Omega; x)$) |
| `(-2, 0, 2)` | `0` | `(-1, 0)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `(-2, -2, 1)` | `4` | `(-2, -2)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `(-2, -1, 1)` | `2` | `(-2, -1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

At zero power 27 inputs remain. Recording both scaled coordinates leaves one, two or three, depending on the reference. Even nonzero power can leave the scale ambiguous.

Compare the affine and mask examples. Subtract the affine offset and rescale by `alpha^-1` to recover the stated `divmod` transport in all 1,023 cases. Multiplying the encoded values directly fails in the 880 nonzero cases. The masks `u ^ v` and `u & v` recover the product by the displayed identity, while a bit present in just one mask input can still belong to either input.
## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`OP-STAR`) |
|---|---|
| **Identifier & Notation** | `OP-STAR` (`*`) — **Multiplication, Bilinear Leverage, Scale Dilation, Subset Product & Convolution** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x2A` (`42`, `0b0101010`, 4-bit codeword `0100`) $\leftrightarrow$ `0x55` (`85` = `'U'`; `42 + 85 = 127`, bit weight `3 + 4 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:port_dual_transport` ($\lvert K \rvert = 75$, $\lvert H(p) \rvert \in [6, 27]$, $\lvert H(\Omega) \rvert \in [1, 3]$; anchor `(-2, 0, 1)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(e, f, s) in port_dual_transport (\|K\| = 75), 1023-pair affine transport, & 7680-pair cyclotomic P(u)*P(v)` \| **Evaluation**: `O(STAR; e, f, s) = e * f; divmod((b*x)*(b*y), p) & cyclotomic overlap P(u)*P(v) = P(u ^ v)*P(u & v)^2` \| **Difference**: `'*' (0x2A) ^ 'U' (0x55) == 0x7F; 0*f = 0 scale gauge \|H(Omega)\| = 3; uncentered affine product fails on 880/1023 pairs` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Product value $q_*(e, f, s) = e \cdot f$ (or subset product $\prod_{j \in \mathrm{mask}} p_j$). |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Choose $(P,1,1)$ for $-2\le P\le2$ and $(P/2,2,1)$ for $P=\pm4$. These exhaust the attained powers. The former choice alone exceeds the effort bound at both extremes. A squarefree subset product of distinct primes has its own section by factorization. |
| **Kernel Residual ($\ker(q; s)$)** | The hyperbolic transformer gauge $(e/s, s f)$ (Observation 2 in `port_dual_transport`), the zero-absorber fiber whenever $e=0$ or $f=0$, and the squared overlap factor $P(x \mathbin{\&} y)^2$ in $P(x) P(y) = P(x \oplus y) P(x \mathbin{\&} y)^2$. |
| **Annihilator ($C \cdot E = 0$) & Closure** | In the real extension the differential of the product vanishes along $(e,-f,s)$ since $fe-ef=0$, and at $e = 0$ it annihilates $\delta f$ and $\delta s$ completely. In `port_dual_transport` ($\lvert K\rvert=75$), $\lvert H(p)\rvert \in [6, 27], \lvert H(\Omega)\rvert \in [1, 3], U \in [5, 26], M \in [72, 74]$. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (joint agreement has $U = 0$, with 1 to 3 occurrences per joint record; aliases $U=26$, excluded $E=48$, $U+E=74$, forbidden joint pairs $\lvert N(R) \rvert = 390$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Primorial products $p_n\# = \prod_{k=1}^n p_k$, factorials $n! = \prod_{k=1}^n k$, Cauchy binomial convolutions $\sum_j \binom{a}{j}\binom{b}{n-j} = \binom{a+b}{n}$, and slice product scalings \| **Complementary**: Additive prime-subset sums $\Sigma_{\mathrm{sum}}$ (companion of $\Pi_{\mathrm{prod}}$) and $p$-adic valuations $\nu_p(a b) = \nu_p(a) + \nu_p(b)$ converting `*` into `+` \| `python3 methodologies/implicative_math_engine.py --lookup "OP-STAR"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `*` (`U+002A` = 42 = `0x2A`, 7-bit `0b0101010`, `[7,4,3]` codeword `0x2A`, syndrome `0`, leader `0x00`, 7-bit complement `0x7F ^ 0x2A = 0x55` = `'U'`)

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

In the finite joint difference law, when both an operator $R$ and a state $z$ vary simultaneously across a transition,

$$\Delta(R z) = R\,\Delta z + (\Delta R)\,z + (\Delta R) * (\Delta z).$$

1. **Bilinear Cross-Term & Affine Record Transport (`880 / 1,023` Uncentered Failures)**: Multiplication `*` in $(\Delta R) * (\Delta z)$ gives the exact finite bilinear term where linear approximations break down. Across the `1,023` pairs of the first `7` prime-base reptend blocks `(3,2)..(19,21)`, `divmod((b x)(b y), p) = (p q_x q_y + q_x r_y + q_y r_x + (r_x r_y)//p, (r_x r_y)%p)` transports `*` exactly, whereas multiplying affine/scaled records $R(x) = \alpha x + \beta$ **before** centering/rescaling (`evaluation order`) fails on all **`880 / 1,023`** nonzero pairs.
2. **Mask overlap.** On $A(b) = (b-1, b+1, b^2+b+1, b^2-b+1)$ the product $P(u) P(v) = P(u \oplus v)\,P(u \mathbin{\&} v)^2$ separates the additive collision $A_0+A_1+A_3=A_2$ at ten (`9009 != 111`). The number of distinguishable products changes at two and three.

### Co-Present Coordinates Across the Shared Scene

In `port_dual_transport` power is invariant under reciprocal scaling $(e/s)(s f) = e f$. Division and multiplication share the scale. At zero power 27 triples agree. Including both scaled coordinates leaves one, two or three triples, so $U$ is 26, 25 or 24 respectively.

### Involutions, Complements & Annihilators

ASCII `*` (`0x2A` = `42` = `0b0101010`, an exact alternating standard `[7,4,3]` codeword with syndrome `0`) has 7-bit bitwise complement `0x7F ^ 0x2A = 0x55` (`85` = `'U'` = `0b1010101`, the opposite alternating standard `[7,4,3]` codeword). Thus `42` (`*`) and `85` (`U`) are the two pure alternating `[7,4,3]` codewords: `0b0101010 ^ 0b1010101 = 0b1111111 = 127`.

## 4. Which scales fit the same report?

Can the scale be read from power and both scaled coordinates? Write $(P,a,b)=(ef,e/s,sf)$ for integer effort and flow between −2 and 2 and scale 1, 2 or 3. At $(2,1,2)$ the inputs $(1,2,1)$ and $(2,1,2)$ both fit. At $(0,0,2)$ the alternatives are $(0,2,1)$ and $(0,1,2)$.

For each allowed scale $k$, the only candidate is $(ka,b/k,k)$. Keep it exactly when $P=ab$ and both factors are admitted integers. Substitution proves sufficiency. At $(1/2,1/2,1)$ the product agrees but no common scale exists. Integral effort requires 2 while integral flow requires 1.

| Factors | Inputs | Records with one input | Two | Three |
|---|---:|---:|---:|---:|
| Both nonzero | 48 | 40 | 4 | 0 |
| Exactly one zero | 24 | 16 | 4 | 0 |
| Both zero | 3 | 0 | 0 | 1 |

At scales 1 and 2 the factors must be $(u,2v)$ and $(2u,v)$ with $u,v$ in $\{-1,0,1\}$. Four choices have both nonzero, four have one zero. A common record with scale 3 requires a multiple of three in each bounded factor family, hence both zero. Thus 75 inputs occupy 65 records.

Given a nonzero effort, $s=e/a$. Given a nonzero flow, $s=b/f$. Either extra measurement fails along its own zero axis. Scale parity separates every doublet, so one extra bit is necessary and sufficient for the original factors. At zero effort and flow the factors already agree but the complete input requires three scale labels.

If several reports share one scale, intersect their allowed scales. Reports $(1,1,1)$ and $(1,1/3,3)$ each fix a different odd scale. Identifying odd scales here would invent a common setting. Conversely $(2,1,2)$ and $(2,1/2,4)$ together admit only scale 2. See [normalization at power zero](https://github.com/TheCosmicPattern/dossiers/blob/main/OPERATORS/OP_13_DOUBLE_SLASH_SCENE_NORM_DOSSIER.md), [the inverse](../methodologies/internal_relations_and_registry.py) and [the cost of sharing only parity](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/RESEARCH.md#which-reports-can-share-a-scale).

## 5. Affine Record Transport (`880 / 1,023` Uncentered Failures) & `7,680`-Pair Cyclotomic Overlap

Across the first `7` prime-base blocks $(p, b) \in \{(3,2), (5,3), (7,10), (11,6), (13,15), (17,91), (19,21)\}$ of the least-base reptend ladder ($\sum p^2 = 9 + 25 + 49 + 121 + 169 + 289 + 361 = 1{,}023$ state pairs), Euclidean records $(q_x, r_x) = \mathrm{divmod}(b x, p)$ transport all `5` binary operations (`+`, `*`, `-`, `gcd`, `min`) losslessly when centered, while exposing why naive affine/scaled multiplication fails:

$$\mathrm{divmod}\bigl((b x)(b y),\, p\bigr) \;=\; \Bigl(p q_x q_y + q_x r_y + q_y r_x + \lfloor r_x r_y / p \rfloor,\; (r_x r_y) \bmod p\Bigr), \qquad P(u)\,P(v) \;=\; P(u \oplus v)\,P(u \mathbin{\&} v)^2.$$

- **Uncentered / Unscaled Product Defect (`880 / 1023` Nonzero Pairs)**: Under any affine coding $R(x) = \alpha x + \beta$ ($\alpha \ne 1$ or $\beta \ne 0$, such as $R(x) = b x$ with $b \ge 2$), multiplying encoded records directly gives $R(x)R(y) - R(xy) = \alpha(\alpha - 1)xy + \alpha\beta(x + y) + \beta(\beta - 1)$, failing on all $\sum (p - 1)^2 = \mathbf{880 / 1023}$ nonzero pairs (`0` failures only on the `143` zero-absorber pairs where $x = 0$ or $y = 0$ at $\beta = 0$).
- **`7,680`-Pair Cyclotomic Bitmask Overlap (`b = 2..31`)**: Over the 4-atom cyclotomic tuple $A(b) = (b - 1,\, b + 1,\, b^2 + b + 1,\, b^2 - b + 1)$, additive subset sums collide in **every** base ($A_0 + A_1 + A_3 = A_2$, corresponding to mask `11 = 0b1011` colliding with `4 = 0b0100`, while $A_1 A_3 - A_0 A_2 = 2$), whereas subset products satisfy $P(u)P(v) = P(u \oplus v)P(u \mathbin{\&} v)^2$ across all `30 x 256 = 7,680` pairs—separating `P(11) = 9009 != 111 = P(4)` at $b = 10$ while collapsing to `6` distinct values at $b = 2$ where $A_0(2) = 1$ is a multiplicative unit.
- **Which products need separate names?** The encoded product is $\alpha^{-1}(R(x)-\beta)(R(y)-\beta)+\beta$ for invertible $\alpha$. The quotient calculation instead retains $q_x r_y + q_y r_x + \lfloor r_x r_y / p \rfloor$. For masks the minimum depends on the radix and the information requested.

Allow any $n\ge1$ labelled masks with all four positions independently available. Write $k_i$ for the number containing position $i$. The product is $\prod_i A_i^{k_i}$. All count vectors in $0,\ldots,n$ per position occur. For two masks, XOR marks count one and intersection marks count two. Across all masks, the number of distinct products, hence the smallest alphabet for the product alone, is

| Radix | Independent exponents | Products | At two masks |
|---|---|---:|---:|
| 2 | $k_1+k_3,k_2$ | $(2n+1)(n+1)$ | 15 |
| 3 | $k_0+2k_1,k_2,k_3$ | $(3n+1)(n+1)^2$ | 63 |
| Every integer $b\ge4$ | All four counts | $(n+1)^4$ | 81 |

At two the factors are 1,3,7,3. At three they are 2,4,13,7. The combined exponents fill their indicated ranges without gaps. For $b\ge4$ the quadratic factors are odd and coprime since their difference is $2b$ and each is prime to $b$. Substitution at $b=1,-1$ shows that each shares with either linear factor at most a divisor of 3. When divisible by 3 it equals 3 modulo 9 by expansion at the corresponding sign. Each exceeds 3, so it has a prime absent from all other factors. Its exponent is forced. The remaining factors differ by two. Equality of positive powers would require identical prime supports contained in $\{2\}$, and the only powers of two differing by two are 2 and 4. Thus all four counts are necessary.

Even when the counts are unique, $\prod_i\binom{n}{k_i}$ assignments of positions to labelled masks remain. At two masks, moving a singly present bit to the other mask preserves every product in every radix. Requiring those same masks again in another operation can distinguish the assignments.

## 6. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:port_dual_transport`, $|K| = 75$)**: Evaluating Observation 1 at anchor `(-2, 0, 1)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 27 - 1 = 26$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 48$ states ($M(x) = 74$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -21$ across $[-63, -21]$):

$$U(x; a) + E(x; a) = 26 + 48 = 74 = M(x), \qquad \frac{26}{74} + \frac{48}{74} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype V (`max |H(Omega)| > 1`)**. At `(-2, 0, 1)` the counts agreeing on both, 1 alone, 2 alone and neither are `(1, 26, 0, 48)` out of `|K| = 75`, with `U_2(x) = 0` (agreement on 2 implies agreement on 1 here), `|H(Omega)| in [1, 3]` (some records repeat). The product of e/s and sf is already the power ef. All three scales remain possible at zero effort and zero flow. One XOR of present disagreement patterns is missing (`xor_gap = 1`).
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Agreement on 2 implies agreement on 1 throughout. Agreement on 1 permits different values of 2 somewhere in this table. Out of `455` marginal output combinations, only `65` occur on valid states, leaving **`|N(R)| = 390` impossible joint pairs** (for instance `(0, (-2, -2)), (0, (-1, -4))`).
- **Shared record**: At most 21 distinct joint records agree on Observation 1 and at most 1 on Observation 2. With either column available at decoding, one code for the records needs exactly 21 labels (5 fixed-width bits). See SCENE §1.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:port_dual_transport` (explicit operator annihilator in Section 2).
- **Occurrences**: 75 occurrences share 65 records. Up to 3 agree throughout. Only an encoder with access to the occurrences can distinguish repeats. With either column at decoding, the minimum for occurrences is 27 labels.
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
| **Joint agreement** | All occurrences with the same recorded values $H(x; \Omega)$ | Joint multiplicities range from 1 to 3. Selecting a representative can conceal a repeat. |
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
2. **Joint constraints**: Which agreements force others across `interaction_constitution:port_dual_transport`? How many combinations of the separate values never occur together?
3. **Coordinate Law & 7-Bit Mirror Guard (`OP-STAR`)**: What observable $O(\text{role}; x)$ and variation law does `OP-STAR` evaluate on `interaction_constitution:port_dual_transport`, and how does its 7-bit mirror `0x7F ^ 0x2A` differ from carrier exclusion?
4. **Power zero.** Which scales fit scaled coordinates $(0,2)$? How many zero-power inputs become individually identifiable?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 27 - 1 = 26$ and $E(x; a) = |K| - |H(p)| = 75 - 27 = 48$, with $26 + 48 = 74 = M(x)$ (`26/74 + 48/74 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 455$ marginal grid combinations, $|A(R)| = 65$ occur, leaving **$|N(R)| = 390$** impossible joint output pairs.
- **Answer 3**: `OP-STAR` evaluates `O(STAR; e, f, s) = e * f; divmod((b*x)*(b*y), p) & cyclotomic overlap P(u)*P(v) = P(u ^ v)*P(u & v)^2` with variation law `'*' (0x2A) ^ 'U' (0x55) == 0x7F; 0*f = 0 scale gauge |H(Omega)| = 3; uncentered affine product fails on 880/1023 pairs`. Its 7-bit ASCII mirror is `0x7F ^ 0x2A = 0x55` (`85` = `'U'`, `42 + 85 = 127`, bit weight `3 + 4 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 48`) depends strictly on the declared domain $K$.
- **Answer 4**: Scales 1 and 2 admit flows 2 and 1. Scale 3 would require flow 2/3. Of 27 inputs, 16 stand alone, eight share four records and three have both factors zero.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [OP-03 +](OP_03_PLUS_ADD_SUM_DOSSIER.md) · **[Operators & Punctuation](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [OP-05 /](OP_05_SLASH_DIV_QUOTIENT_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
