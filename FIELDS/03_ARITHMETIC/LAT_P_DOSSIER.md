# `LAT-P` (`p / P`) — Primary Projection, Momentum & Prime Modulus

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 03 · Arithmetic](README.md)** · ← [Field 03 Atlas](00_ARITHMETIC_ATLAS.md) \| [LAT-Q (q/Q)](LAT_Q_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Misunderstanding Addressed, Intuition & Concrete Witness

- **Misunderstanding Addressed:** Treating scalar port power `e * f` as fixing effort `e` and flow `f`, assuming `P B A P = (P B P)(P A P)` for projectors `P`, or assuming prime ideal factorization in number rings always works via single-element polynomials mod `p`.
- **Space Bridged:** Between scalar power `e * f` and scaled port coordinates `(e/s, s*f)`; between compressed operator products and their orthogonal excursion `P B Q A P` (`Q = I - P`); and between rational primes `p` and prime-ideal splitting `p O_K = prod p_i^{e_i}`.
- **Concrete Picture (`Port Scaling`, `Homodyne Port Sum`, & `Dedekind's 1878 Cubic`):**
  1. Measuring scalar power `e * f = 2` leaves `U > 0` reciprocal pairs `(e/s, s*f)` until potential `e/s` pins the operating point; in balanced homodyne detection, retaining the discarded port sum `S_meas = I_+ + I_-` cancels unknown photodiode gain drift `eps = (S_0 - S_90)/(D_0 - D_90)` in situ with `0` error.
  2. In `Q(theta)` defined by Dedekind's 1878 cubic `x^3 + x^2 - 2x + 8 = 0`, `p = 2` divides the index `[O_K : Z[theta]] = 2`, so `Z[theta]/2Z[theta]` cannot split into `F_2^3` (`|F_2| = 2 < 3` linear factors); adjoining `omega = (theta^2 + theta)/2` restores `2 O_K = p_1 p_2 p_3` cleanly.
- **Reason:** Projecting onto `P` discards `Q = I - P` (`P B A P - (P B P)(P A P) = P B Q A P`), while power `e * f` is invariant under `(e, f) -> (e/s, s*f)` (`|H((1,1,1); p)| = 6`).
- **Failing Twin:** Dropping `P B Q A P` assumes Markovian factorization; factoring `x^3 + x^2 - 2x + 8` mod `2` in `Z[theta]` misses the 3-way ideal split.
- **7-Bit Complement & Parity Geometry:** `0x70` (`'p'`) $\oplus \mathtt{0x7F} = \mathtt{0x0F}$ (`SI`; `112 + 15 = 127`, bit-weights `3 + 4 = 7`) — fixed-width bitwise duality, distinct from carrier exclusion ($E = 48$).

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`LAT-P`** | Treats `p / P` as an unanchored variable label independent of its ASCII parity seat; records scalar port power `e * f` alone without separating reciprocal impedance scaling `(e/s, s*f)`. | Quantifies constraint propagation (`Delta E = -Delta U`), two-port scaling `(e/s, s*f)`, and regularized causal-fermion projector support splitting (`84,000 > 80,000 > 40,000 > 20,000`). |

- **Minimal Executable Witness (`interaction_constitution:port_dual_transport`, $|K| = 75$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `(-2, 0, 1)` retains $|H(p)| = 27$ compatible candidates (`1` reference state + **$U = 26$ unresolved aliases**) and leaves **$E = 48$ excluded states** ($U + E = 26 + 48 = 74 = M(x)$), with **$|N(R)| = 390$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 26$ down to `0` (with an explicit datum anchor pinning surviving internal gauge fibers $|H(\Omega)| \in [1, 3]$) (`python3 methodologies/implicative_math_engine.py --lookup "LAT-P"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `(-2, 0, 1)` | `0` | `(-2, 0)` | **Reference State** ($x \in H(\Omega; x)$) |
| `(-2, 0, 2)` | `0` | `(-1, 0)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `(-2, -2, 1)` | `4` | `(-2, -2)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `(-2, -1, 1)` | `2` | `(-2, -1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`LAT-P`) |
|---|---|
| **Identifier & Notation** | `LAT-P` (p / P) — **Primary Projection, Momentum & Prime Modulus** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x70` (`112`, `0b1110000`, 4-bit codeword `1111`) $\leftrightarrow$ `0x0F` (`15` = `0x0F (SI)`; `112 + 15 = 127`, bit weight `3 + 4 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:port_dual_transport` ($\lvert K \rvert = 75$, $\lvert H(p) \rvert \in [6, 27]$, $\lvert H(\Omega) \rvert \in [1, 3]$; anchor `(-2, 0, 1)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(e, f, s) in {-2..2}^2 x {1, 2, 3}, projector P^2 = P, & balanced homodyne port sum S_meas = I_+ + I_-` \| **Evaluation**: `O(P; e, f, s) = (e * f, e / s); excursion P*B*A*P - (P*B*P)*(P*A*P) = P*B*Q*A*P; D_theta = (D_meas - eps*S_meas)/(1 - eps^2)` \| **Difference**: `Resolves reciprocal port scale e * f = (e/s)*(s*f) for e*f != 0 and self-calibrates photodiode gain drift eps = (S_0 - S_90)/(D_0 - D_90)` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:port_dual_transport` into `7` primary classes ($\lvert H(p)\rvert \in [6, 27]$). A specified probe operation and its conjugate physical response or potential difference. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s('0') = (-2, 0, 1)$ ($q \circ s = \mathrm{id}$ across `7` classes of `interaction_constitution:port_dual_transport`). |
| **Kernel Residual ($\ker(q; s)$)** | The hyperbolic scaling ratio `s` dropped by scalar port power `e * f` (`U in [5, 26]` aliases, with a 3-state turns-ratio gauge $\lvert H(\Omega)\rvert = 3$ at `(0, 0, s)`), and the orthogonal excursion `Q = I - P` in `P B Q A P`. |
| **Annihilator ($C \cdot E = 0$) & Closure** | A projector $P$ annihilates the entire complementary subspace $B_Q = \mathrm{im}(Q) = \ker(P)$ ($P Q = 0$); in `port_dual_transport`, the scalar power reading $e f$ annihilates all hyperbolic scaling $(e, f) \mapsto (e/s, s f)$ ($\lvert H((1,1,1); p)\rvert = 6$, refined by Observation 2 $(e/s, s f)$ to $\lvert H(\Omega)\rvert = 3$). \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$ + gauge anchor ($\lvert H(\Omega) \rvert \in [1, 3]$); aliases $U=26$, excluded $E=48$, $U+E=74$, forbidden joint pairs $\lvert N(R) \rvert = 390$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Prime constants ($2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 59, 137, 313, 1093, 8543957, \dots$), prime-delta rows $D(p,k) = (p-k) - \varphi(k)[k\mid p-1]$, integer partition counts $p(n)$, Pascal binomial array $\binom{n}{k}$ \| **Complementary**: Composite integers (the exact non-prime complement in $\mathbb{Z}_{\ge 2}$, first detected by floor step $\gamma_m(v,1) = \lfloor v/m\rfloor - \lfloor(v-1)/m\rfloor \ne 0$ at $m = \mathrm{lpf}(v)$), essential discriminant index divisors $p \mid [\mathbb{Z}_K : \mathbb{Z}[\theta]]$ \| `python3 methodologies/implicative_math_engine.py --lookup "LAT-P"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 03 · Arithmetic](00_ARITHMETIC_ATLAS.md)** ($\mathcal{E}_{\mathrm{arith}}$ — Euclidean Staircases, Multiplicative Sieves (`Φ/φ, ζ/μ, λ, τ, ω, ν_p`), Prime Laws & Torsion; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x34` EMBEDDED `'4'` / `δ` (bits `{2:WHEN, 4:WHICH, 5:HOW}`) $\leftrightarrow$ `0x4B` PATTERN `'K'` (bits `{0:WHERE, 1:WHAT, 3:WHO, 6:WHY}`), 7-bit complement shell `OBJECT` (`'4' = δ = 0x34`, `142857 ^ 999` shared `[7,3,3]` core) $\leftrightarrow$ `ACTION` (`'K' = 0x4B`, floor-step kernel $\kappa_m$ shared `[7,3,3]` core); co-hosted field peers: [`LAT-Q`](LAT_Q_DOSSIER.md), [`GR-zeta`](GR_06_ZETA_DOSSIER.md), [`GR-mu`](GR_12_MU_DOSSIER.md), [`GR-nu`](GR_13_NU_DOSSIER.md), [`GR-pi`](GR_16_PI_DOSSIER.md), [`GR-rho`](GR_17_RHO_DOSSIER.md), [`GR-tau`](GR_19_TAU_DOSSIER.md))
- **Family & Kind**: `P` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `p` (`U+0070` = 112, 7-bit `0x70`), `P` (`U+0050` = 80, 7-bit `0x50`)
- **Case & Bitwise Arithmetic**: `ord('p') - ord('P') = 112 - 80 = 32`, `ord('p') ^ ord('P') = 32` (`0x20`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 112 = 128*0 + (120 ^ 8)` (`low7 = 0x70 = 0b1110000`, `syndrome = 4`, `codeword = 0x78`, `coset_leader = 0x08`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x70 = 0x0F` (`15` = `0x0F (SI)`, `0b0001111`, `cw = 0x07`, `syn = 4`, `leader = 0x08`; `112 + 15 = 127`, bit weight `3 + 4 = 7`)
- **Systems Role**: Applies idempotent subspace projection P^2 = P and dual port effort scaling e/s while indexing prime moduli, conjugate momentum p, and division-bar mirror pairing ('P' ^ '/' = 0x7F).
- **Constant & SI Bindings**: Coupled-constant slots: `none`; Physical constant serializations: `m_p_over_m_e=1836.152673426 1 (est)`.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: In `port_dual_transport` ($|K|=75$), `LAT-P` serves as the dual effort coordinate $e$ paired with flow $f$ in power $P = e f$, and in operator algebra a projector $P^2 = P$ arises by discarding its complementary subspace $Q = I - P$. In algebraic number theory (`demonstrators/prime_constants_lenses_and_ideal_splitting.py`), rational primes $p$ decompose in $K = \mathbb{Q}(\theta)$ into prime ideals $p\mathbb{Z}_K = \prod_{i=1}^g \mathfrak{p}_i^{e_i}$ ($\sum e_i f_i = [K:\mathbb{Q}]$) via Dedekind-Kummer factorization mod $p$ when $p \nmid [\mathbb{Z}_K : \mathbb{Z}[\theta]]$ (with Kummer's 1847 valuation reagent $\beta_i \in \mathbb{Z}_K \setminus p\mathbb{Z}_K$ certifying $v_{\mathfrak{p}_i}(p) = e_i$, e.g. $p = 7$ totally ramified $e=6$ in $\mathbb{Q}(\zeta_7)$ and $p \in \{5, 31\}$ totally split vs. $\{2,3,7,59,137\}$ inert in the $\mathrm{Disc}=169$ cubic subfield of $\mathbb{Q}(\zeta_{13})$), whereas at Dedekind's 1878 essential index divisor $p = 2$ on $x^3 + x^2 - 2x + 8$ ($d_T = -2012 = 2^2(-503)$), $\lvert\mathbb{F}_2\rvert = 2 < 3$ blocks every monogenic $\mathbb{Z}[\alpha]$ until Frobenius idempotents $(u_1, u_2, u_3) = (\theta, \theta+\eta, 1+\eta)$ on $\mathbb{Z}_K = \mathbb{Z}\oplus\mathbb{Z}\theta\oplus\mathbb{Z}\frac{\theta^2+\theta}{2}$ split $2\mathbb{Z}_K = \mathfrak{p}_1\mathfrak{p}_2\mathfrak{p}_3$.
- **Co-Present Coordinates Across the Shared Scene**: What projector $P$ discards ($Q = I - P$) generates the exact non-Markovian excursion $P B Q A P$ ([`LAT-Q`](LAT_Q_DOSSIER.md)); in finite prime sets, Euler's reciprocal mass $M(S) = \prod_{p \in S}\frac{p}{p-1} = \frac{N}{D}$ isolates $p_{\max}(S) = p_{\max}(N)$ so iterative multiplication by $(p_{\max}-1)/p_{\max}$ reconstructs $S$ losslessly even after internal cancellations (`M({3,7}) = 7/4 -> (3,7)`, `M({3,7,11,13,37}) = 37037/17280`); on $T^2(13,3)$, Cornacchia's $O(\log^2 p)$ Euclidean descent splits the `9,592` primes $\le 10^5$ into `200` geodesic primes $p = 169x^2 + 9y^2$ (smallest `313`) and `9,392` void primes (with explicit scope guard: constant wheel enrichment, zero asymptotic factoring speedup); and in `port_dual_transport` $(e/s, s f)$ links `LAT-P` directly to [`LAT-F`](../04_NUMERALS_AND_CODES/LAT_F_DOSSIER.md), [`LAT-V`](../05_NOTATION/LAT_V_DOSSIER.md), [`GR-iota`](../02_LOGIC_AND_COMPOSITION/GR_09_IOTA_DOSSIER.md), and [`GR-tau`](GR_19_TAU_DOSSIER.md).
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x70 = 0x0F` (`0x0F (SI)`) satisfies `112 + 15 = 127` with bit weight `3 + 4 = 7`.
  - **Bitwise Upper-Mirror & Case-Bit Duality (`LAT-P`)**: Complementing uppercase `'P'` (`0x50` = 80) across the 7-bit wall gives `0x7F ^ ord('P') = 0x2F` (`'/'`, decimal 47; `80 + 47 = 127`) — division slash `/` (`0x2F`), pairing primary projector `'P'` directly with quotient bar `'/'`. Meanwhile, because bit 5 (`0x20` = 32) of `'P'` (`0b1010000`) is `0` (`80 & 32 = 0`), the exact carry decomposition $\mathrm{upper} + 32 = (\mathrm{upper} \oplus 32) + 2(\mathrm{upper} \mathbin{\&} 32)$ has vanishing carry, forcing integer subtraction and bitwise XOR to coincide: `ord('p') - ord('P') = ord('p') ^ ord('P') = 32` (`0x20`).
  - **Selective-Null Matrix ($C \cdot E = 0$)**: A projector $P$ annihilates the entire complementary subspace $B_Q = \mathrm{im}(Q) = \ker(P)$ ($P Q = 0$); in `port_dual_transport`, the scalar power reading $e f$ annihilates all hyperbolic scaling $(e, f) \mapsto (e/s, s f)$ ($|H((1,1,1); p)| = 6$, refined by Observation 2 $(e/s, s f)$ to $|H(\Omega)| = 3$).

### Scientific Natures, Case Considerations & Common `LingCode` (`p / P`)

- **Uppercase Scientific & Structural Nature**: Idempotent projector $P^2 = P$, active power $P = ef$, pressure $P$, polarization $\mathbf{P}$, SI prefix peta $\mathrm{P}$ (`10^{15}`), probability $\mathbb{P}$, and Dedekind-Kummer number-field `PrimeIdeal` $\mathfrak{p}_i \mid p\mathbb{Z}_K$.
- **Lowercase Scientific & Local Nature**: Canonical momentum $p$, prime constant $p \in \{2,3,5,7,11,13,17,19,23,29,31,37,59,137,313,1093,8543957,\dots\}$, SI prefix pico $\mathrm{p}$ (`10^{-12}`, $\Delta\exp = 27$ vs. `P`), and overall `[8,4,4]` parity bit $p_8$.
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](../07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: `'P' ^ '/' = 0x7F` pairs projector `P` with quotient bar `/`; in UTF-8 homograph sanitization, `'P'` (`0x50`) separates from Greek `Ρ` (`U+03A1`), Cyrillic `Р` (`U+0420`), and low-7 aliases `Ő, ϐ, ≐`, while top-prime peeling of $M(S) = \prod_{p\in S}\frac{p}{p-1}$ recovers $S$ uniquely.
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 03 · Arithmetic](00_ARITHMETIC_ATLAS.md)**; equation scene(s): `interaction_constitution:port_dual_transport` ([Field 08 · Physics](../08_PHYSICS/00_PHYSICS_ATLAS.md)).

## 4. Ambiguity Resolution, Boundary Cases & Scope Limits

- **Distinguishability Partition (`interaction_constitution:port_dual_transport`, $|K| = 75$)**: Evaluating Observation 1 at anchor `(-2, 0, 1)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 27 - 1 = 26$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 48$ states ($M(x) = 74$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -21$ across $[-63, -21]$):

$$U(x; a) + E(x; a) = 26 + 48 = 74 = M(x), \qquad \frac{26}{74} + \frac{48}{74} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype V (`max |H(Omega)| > 1`) — Intrinsic Gauge / Symmetry Nullspace Surviving Joint Observation**: At anchor `(-2, 0, 1)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 26, 0, 48)` (summing to `|K| = 75`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor); `|H(Omega)| in [1, 3]` (surviving internal gauge/symmetry nullspace). Bilinear port power `e * f` hides reciprocal transformer scaling `(e/s)*(s*f)` (`U in [5, 26]`), and at the zero-effort/zero-flow origin `(0, 0, s)` a 3-state turns-ratio gauge (`|H(Omega)| = 3`) survives joint observation. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `455` marginal output combinations, only `65` occur on valid states, leaving **`|N(R)| = 390` impossible joint pairs** (for instance `(0, (-2, -2)), (0, (-1, -4))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:port_dual_transport` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 390$ inadmissible `(Obs 1, Obs 2)` pairs (`455 - 65 = 390`). Minimal cross-boundary interaction requires `5` observation bit(s) ($U \in [5, 26]$) **first**, followed **next** by `2` external reference-pin bit(s) ($\lceil \log_2(3) \rceil = 2$) to select a unique representative inside the surviving symmetry fiber $\lvert H(\Omega)\rvert \in [1, 3]$.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:port_dual_transport` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:port_dual_transport`, Observation 1 fiber size reaches `|H(p)| <= 27` (with `U(x; a) = 26` here and `U <= 26` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates observation aliasing (`U = 0`), leaving an intrinsic symmetry/scale fiber `|H(Omega)|` in `[1, 3]` that requires a separate reference/gauge pin to select a single point.
- **Additional Domain Note**: Case-scope guard for `LAT-P` (`'p'` vs. `'P'`): case-insensitive folding merges upper-level operator or matrix symbols (`'P'`) with lower-level scalar parameters (`'p'`), so `'p'` and `'P'` remain distinct tokens unless explicitly quotiented on `interaction_constitution:port_dual_transport`.
- **Verified Equation Domains**:
  - **`interaction_constitution:port_dual_transport`** (`|K| = 75`, distinct outputs `|I(p)| x |I(f)| = 7 x 65 = 455`, `|A(R)| = 65` attained pairs, impossible joint pairs `|N(R)| = 390`): `|H(p)| in [6, 27]`, `|H(f)| in [1, 3]`, `|H(Omega)| in [1, 3]`, `U in [5, 26]`, `M(x) in [72, 74]`, `D in [-63, -21]`. Anchor `(-2, 0, 1)` -> Obs 1 = `0`, Obs 2 = `(-2, 0)` (`|H(p)| = 27`, `E = 48`, `|H(Omega)| = 1`, `U = 26`, `M(x) = 74`, `D = -21`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`LAT-P`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 48` excluded (distinct from 7-bit complement `0x7F ^ 0x70 = 0x0F` = `0x0F (SI)`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 26` unresolved (`U in [5, 26]`, `U + E = 74 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 390$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Obs 2 resolves `U -> 0`, leaving **Internal Gauge Nullspace** $\lvert H(\Omega)\rvert \in [1, 3]$ requiring an external datum pin |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 75 \hookrightarrow K'$; 12-bit vector `0x970` (`32/4096` closures, key `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`, `A11_STAIRCASE_OR_SLICE_INVARIANT`; attribute `A0_SINGLETON_JOINT` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 5. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 03 · Arithmetic](00_ARITHMETIC_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`GR-pi`](GR_16_PI_DOSSIER.md) ($\pi/\Pi$, prime-subset product & geometric circle ratio) & [`GR-rho`](GR_17_RHO_DOSSIER.md) ($\rho/\mathrm{P}$, uppercase homograph pair)
- **Companion Operations**: Prime Constants & Dedekind-Kummer `PrimeIdeal` Splitting, Idempotent Projection ($P^2=P$), Product ($\prod$), Polynomial Evaluation ($P(b)$) ([Operator Symbology Atlas](../../OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))
- **Primary Integer & Combinatorial Invariants**: Prime constants ($2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 59, 137, 313, 1093, 8543957, \dots$), prime-delta rows $D(p,k) = (p-k) - \varphi(k)[k\mid p-1]$, integer partition counts $p(n)$, Pascal binomial array $\binom{n}{k}$
- **Complementary & Kernel Invariants**: Composite integers (the exact non-prime complement in $\mathbb{Z}_{\ge 2}$, first detected by floor step $\gamma_m(v,1) = \lfloor v/m\rfloor - \lfloor(v-1)/m\rfloor \ne 0$ at $m = \mathrm{lpf}(v)$), essential discriminant index divisors $p \mid [\mathbb{Z}_K : \mathbb{Z}[\theta]]$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `(-2, 0, 1)` in `interaction_constitution:port_dual_transport` ($|K| = 75$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 27$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:port_dual_transport`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`LAT-P`)**: What observable $O(\text{role}; x)$ and variation law does `LAT-P` evaluate on `interaction_constitution:port_dual_transport`, and how does its 7-bit mirror `0x7F ^ 0x70` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 27 - 1 = 26$ and $E(x; a) = |K| - |H(p)| = 75 - 27 = 48$, with $26 + 48 = 74 = M(x)$ (`26/74 + 48/74 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 455$ marginal grid combinations, $|A(R)| = 65$ occur, leaving **$|N(R)| = 390$** impossible joint output pairs.
- **Answer 3**: `LAT-P` evaluates `O(P; e, f, s) = (e * f, e / s); excursion P*B*A*P - (P*B*P)*(P*A*P) = P*B*Q*A*P; D_theta = (D_meas - eps*S_meas)/(1 - eps^2)` with variation law `Resolves reciprocal port scale e * f = (e/s)*(s*f) for e*f != 0 and self-calibrates photodiode gain drift eps = (S_0 - S_90)/(D_0 - D_90)`. Its 7-bit ASCII mirror is `0x7F ^ 0x70 = 0x0F` (`15` = `0x0F (SI)`, `112 + 15 = 127`, bit weight `3 + 4 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 48`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Field 03 Atlas](00_ARITHMETIC_ATLAS.md) · **[Field 03 · Arithmetic](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [LAT-Q (q/Q)](LAT_Q_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
