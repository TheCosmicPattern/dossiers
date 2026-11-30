# `GR-tau` (`τ / Τ`) — Divisor Multiplicity Count, Floor-Table Row Sum & Transit Scale

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 03 · Arithmetic](README.md)** · ← [GR-17 (ρ/Ρ)](GR_17_RHO_DOSSIER.md) \| [Field 03 Atlas](00_ARITHMETIC_ATLAS.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`GR-tau`)**: Counts positive divisors `tau(n)`, defines forward/reverse offset reversal `tau(x, d) = (x+d, -d)` (`port_dual_transport`), and characterizes amplitude relaxation time `tau_amp` canceling curvature.
- **7-Bit Complement & Parity Geometry**: `0x44` ('D') $\oplus \mathtt{0x7F} = \mathtt{0x3B}$ (';'; `68 + 59 = 127`, bit-weights `2 + 5 = 7`) — distinct from carrier exclusion ($E = 48$).
- **Concrete Picture (`GR-tau` on `port dual transport`)**: Counting divisors `tau(n)` pools all 9 primes in `{1..24}` into `tau = 2` (`U = 8`) and pools `{6, 8, 10, 14, 15, 21, 22}` into `tau = 4` (`U = 6`), even confusing prime cube `8` with semiprime `6` until the divisor tuple `divisors(n)` is retained.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`GR-tau`** | Assigns Greek `tau` across domains without tracking its Unicode case-bit seam; records scalar port power `e * f` alone without separating reciprocal impedance scaling `(e/s, s*f)`. | Splits port power `e * f` into dual `(e/s, s*f)` (`U -> 0`); maintains step-reversal antisymmetry `Delta(x, d) + Delta(x+d, -d) = 0` in bidirectional transport and symmetric finite-difference stencils. |

- **Minimal Executable Witness (`interaction_constitution:port_dual_transport`, $|K| = 75$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `(-2, 0, 1)` retains $|H(p)| = 27$ compatible candidates (`1` reference state + **$U = 26$ unresolved aliases**) and leaves **$E = 48$ excluded states** ($U + E = 26 + 48 = 74 = M(x)$), with **$|N(R)| = 390$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 26$ down to `0` (with an explicit datum anchor pinning surviving internal gauge fibers $|H(\Omega)| \in [1, 3]$) (`python3 methodologies/implicative_math_engine.py --lookup "GR-tau"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `(-2, 0, 1)` | `0` | `(-2, 0)` | **Reference State** ($x \in H(\Omega; x)$) |
| `(-2, 0, 2)` | `0` | `(-1, 0)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `(-2, -2, 1)` | `4` | `(-2, -2)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `(-2, -1, 1)` | `2` | `(-2, -1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`GR-tau`) |
|---|---|
| **Identifier & Notation** | `GR-tau` (τ / Τ) — **Divisor Multiplicity Count, Floor-Table Row Sum & Transit Scale** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x44` (`68`, `0b1000100`, 4-bit codeword `1001`) $\leftrightarrow$ `0x3B` (`59` = `';'`; `68 + 59 = 127`, bit weight `2 + 5 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:port_dual_transport` ($\lvert K \rvert = 75$, $\lvert H(p) \rvert \in [6, 27]$, $\lvert H(\Omega) \rvert \in [1, 3]$; anchor `(-2, 0, 1)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `n in {1..24} in op tau (\|K\| = 24) & (e, f, s) in port_dual_transport (\|K\| = 75)` \| **Evaluation**: `O(tau; n) = #{d : d \| n} paired with ordered divisor tuple divisors(n)` \| **Difference**: `sum_{m=1}^n tau(m) = sum_{k=1}^n floor(n/k); tau(n) = 2 merges all 9 primes in {1..24} (U = 8) until divisors(n)` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:port_dual_transport` into `7` primary classes ($\lvert H(p)\rvert \in [6, 27]$); typed Greek op(s): `tau` ($\lvert K_{\mathrm{op}}\rvert=24$). A relaxation time depends on a constitutive response; torque pairs with angular velocity. The letter does not identify their units. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s('0') = (-2, 0, 1)$ ($q \circ s = \mathrm{id}$ across `7` classes of `interaction_constitution:port_dual_transport`); typed op anchor lift(s): `tau` (`'2'` -> `('tau', 2)`). |
| **Kernel Residual ($\ker(q; s)$)** | Kernel fiber $x - s(q(x)) \in \ker(q; s)$ ($U \in [5, 26]$ aliases, complementary reading `(-2, 0)`); Retain the actual role occurrence, units, source domain, script/case and any context branch; conventional uses are alternatives, not interchangeable laws. |
| **Annihilator ($C \cdot E = 0$) & Closure** | In `tau` ($\lvert K\rvert=24$), Observation 1 $\tau(n) = \lvert D(n)\rvert$ selectively annihilates all prime-identity replacements and exponent permutations with equal $\prod (e_i + 1)$ ($\lvert H\rvert = 9$ on the primes, $\lvert H\rvert = 7$ at $\tau = 4$, $U \le 8, M(x) = 23$); adjoining Observation 2 `divisors(n)` closes all 24 integers to singletons ($\lvert H(\Omega)\rvert = 1, U = 0$). \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$ + gauge anchor ($\lvert H(\Omega) \rvert \in [1, 3]$); aliases $U=26$, excluded $E=48$, $U+E=74$, forbidden joint pairs $\lvert N(R) \rvert = 390$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Divisor multiplicity $\tau(n) = \#\{d \ge 1 : d \mid n\}$, Dirichlet hyperbola sum $\sum_{k=1}^n \tau(k) = \sum_{k=1}^n \lfloor n/k \rfloor$ \| **Complementary**: Non-divisor complement $n - \tau(n) = \#\{1 \le k \le n : n \bmod k \ne 0\}$, ordered divisor tuple $(d : d \mid n)$ \| `python3 methodologies/implicative_math_engine.py --lookup "GR-tau"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 03 · Arithmetic](00_ARITHMETIC_ATLAS.md)** ($\mathcal{E}_{\mathrm{arith}}$ — Euclidean Staircases, Multiplicative Sieves (`Φ/φ, ζ/μ, λ, τ, ω, ν_p`), Prime Laws & Torsion; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x34` EMBEDDED `'4'` / `δ` (bits `{2:WHEN, 4:WHICH, 5:HOW}`) $\leftrightarrow$ `0x4B` PATTERN `'K'` (bits `{0:WHERE, 1:WHAT, 3:WHO, 6:WHY}`), 7-bit complement shell `OBJECT` (`'4' = δ = 0x34`, `142857 ^ 999` shared `[7,3,3]` core) $\leftrightarrow$ `ACTION` (`'K' = 0x4B`, floor-step kernel $\kappa_m$ shared `[7,3,3]` core); co-hosted field peers: [`LAT-P`](LAT_P_DOSSIER.md), [`LAT-Q`](LAT_Q_DOSSIER.md), [`GR-zeta`](GR_06_ZETA_DOSSIER.md), [`GR-mu`](GR_12_MU_DOSSIER.md), [`GR-nu`](GR_13_NU_DOSSIER.md), [`GR-pi`](GR_16_PI_DOSSIER.md), [`GR-rho`](GR_17_RHO_DOSSIER.md))
- **Family & Kind**: `tau` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `τ` (`U+03C4` = 964, 7-bit `0x44`), `Τ` (`U+03A4` = 932, 7-bit `0x24`)
- **Case & Bitwise Arithmetic**: `ord('τ') - ord('Τ') = 964 - 932 = 32`, `ord('τ') ^ ord('Τ') = 96` (`0x60`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 964 = 128*7 + (76 ^ 8)` (`low7 = 0x44 = 0b1000100`, `syndrome = 4`, `codeword = 0x4C`, `coset_leader = 0x08`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x44 = 0x3B` (`59` = `';'`, `0b0111011`, `cw = 0x33`, `syn = 4`, `leader = 0x08`; `68 + 59 = 127`, bit weight `2 + 5 = 7`)
- **Systems Role**: Counts positive divisors tau(n) = #{d : d | n} whose prefix sums equal floor-quotient row sums sum_{k=1}^n floor(n/k) while tracking port time-scale ratios.
- **Constant & SI Bindings**: None directly bound in the coupled-constant or SI serialization tables.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: In `greek_operation_rows('tau')` ($|K|=24$ integers $n \in \{1..24\}$), the divisor count $\tau(n) = \sum_{k=1}^n [k \mid n]$ (Observation 1) counts the complement of non-divisors: $\tau(n) = n - \#\{1 \le k \le n : n \bmod k \ne 0\}$, and its cumulative sum $\sum_{m=1}^n \tau(m) = \sum_{k=1}^n \lfloor n/k \rfloor$ equals the exact row sum of the floor quotient table.
- **Co-Present Coordinates Across the Shared Scene**: Because the scalar count $\tau(n)$ forgets *which* primes and exponents divide $n$ (for instance $\tau(p) = 2$ for all 9 primes in $\{1..24\}$, and $\tau(6) = \tau(8) = \tau(10) = \tau(14) = \tau(15) = \tau(21) = \tau(22) = 4$), Observation 2 retains the complete ordered divisor tuple `divisors(n)`, which feeds [`GR-zeta`](GR_06_ZETA_DOSSIER.md), [`GR-mu`](GR_12_MU_DOSSIER.md), and [`GR-omega`](../08_PHYSICS/GR_24_OMEGA_DOSSIER.md).
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x44 = 0x3B` (`';'`) satisfies `68 + 59 = 127` with bit weight `2 + 5 = 7`.
  - **Greek Unicode `Ο/Π` Block-Seam Carry Jump (`GR-tau`)**: Whereas pre-seam `α..ο` (`U+0391..U+03BF`) satisfy `lower - upper == lower ^ upper == 32`, starting at `π / Π` (`U+03C0 / U+03A0`, aligned past reserved `U+03A2` for final `ς`) uppercase `'Τ'` (`U+03A4` = 932 = `0b1110100100`) already has bit 5 = `1` and bit 6 = `0` (`932 & 32 = 32`). Adding `32` (`932 + 32 = (932 ^ 32) + 64 = 964`) therefore preserves `ord('τ') - ord('Τ') = 32` while propagating a **binary carry from bit 5 into bit 6**, flipping both bits so **`ord('τ') ^ ord('Τ') = 964 ^ 932 = 96` (`0x60 = 32 ^ 64`)**. Paired typed Greek operation(s): `tau` (Regime G3 (`|N(R)| > 0, U_max > 0, |H(Omega)| = 1`), $\lvert K_{\mathrm{op}}\rvert=24$, $\lvert N(R)\rvert=144$).
  - **Selective-Null Matrix ($C \cdot E = 0$)**: In `tau` ($|K|=24$), Observation 1 $\tau(n) = |D(n)|$ selectively annihilates all prime-identity replacements and exponent permutations with equal $\prod (e_i + 1)$ ($|H| = 9$ on the primes, $|H| = 7$ at $\tau = 4$, $U \le 8, M(x) = 23$); adjoining Observation 2 `divisors(n)` closes all 24 integers to singletons ($|H(\Omega)| = 1, U = 0$).

### Scientific Natures, Case Considerations & Common `LingCode` (`τ / Τ`)

- **Uppercase Scientific & Structural Nature**: Uppercase Tau `Τ` (`U+03A4`, `G_U = 0x24 = '$'`): mechanical tension/traction header and `StateField` `$`-view (`0x24`) twin.
- **Lowercase Scientific & Local Nature**: Lowercase tau `τ` (`U+03C4`, `G_U = 0x44 = 'D'`): divisor count $\tau(n) = \sum_{d\mid n} 1$, proper time / relaxation lifetime $\tau$, mechanical torque $\tau$, Ramanujan $\tau(n)$, and step-reversal involution $\tau(x,d) = (x+d, -d)$.
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](../07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: Post-seam `XOR = 0x60` (`Τ=0x24='$', s=2, c=0x26` $\leftrightarrow$ `τ=0x44='D', s=3, c=0x40`); `LingCode` strictly separates arithmetic divisor count $\tau(6)=4$ from kinetic lifetime $\tau = 1/k$.
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 03 · Arithmetic](00_ARITHMETIC_ATLAS.md)**; equation scene(s): `interaction_constitution:port_dual_transport` ([Field 08 · Physics](../08_PHYSICS/00_PHYSICS_ATLAS.md)); typed operation(s): `tau` ([Field 03 · Arithmetic](00_ARITHMETIC_ATLAS.md)).

## 4. Typed Greek Operation Witness & Null-Place Regime (`tau`)

- **Null-Place Regime (`tau`)**: **Regime G3 (`|N(R)| > 0, U_max > 0, |H(Omega)| = 1`) — Singleton-Joint Fiber Quotient (`Phi`, `mu`, `tau`, `omega`, `chi`, `Delta`, `Sigma_sum`, `Theta_total`)**. Observation 1 collapses arithmetic or coboundary equivalence classes (`U > 0`, e.g. `2 + 5 = 7` in `Sigma_sum`, constant shifts `(1,1,1)` in `Delta`, equal totients in `mu`), and Observation 2 eliminates all aliases down to `|H(Omega)| = 1` across a constrained joint locus (`|N(R)| > 0`).
- **Exact Mathematical Action (`|K(op)| = 24`)**: On Tagged positive integers $(\text{'tau'}, n)$ for $n \in \{1..24\}$ ($\lvert K_{\mathrm{op}}\rvert = 24$), Observation 1 evaluates Divisor count $\tau(n) = \#\{d \ge 1 : d \mid n\}$ ($\lvert H(p)\rvert \in [1, 9]$, $U \in [0, 8]$) and Observation 2 evaluates Ordered divisor tuple $(d : d \mid n)$ ($\lvert H(f)\rvert \in [1, 1]$, joint horizon $\lvert H(\Omega)\rvert \in [1, 1]$, $\lvert N(R)\rvert = 144$ impossible joint pairs ($7 \times 24 = 168$ grid vs. $24$ attained)). Counting divisors merges all $9$ primes in $\{1..24\}$ into $\tau(p) = 2$ ($U = 8$) and merges prime cube $8$ with semiprimes $6, 10, 14, 15, 21, 22$ at $\tau = 4$ ($U = 6$); adjoining the explicit divisor tuple closes every fiber to $\lvert H(\Omega)\rvert = 1$.

| Operation Input ($x \in K_{\mathrm{op}}$) | Primary Reading (Obs 1) | Complementary Reading (Obs 2) | Classification |
|---|---|---|---|
| `('tau', 2)` | `2` | `(1, 2)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('tau', 3)` | `2` | `(1, 3)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, distinct Obs 2) |
| `('tau', 1)` | `1` | `(1,)` | **Excluded State** ($y \in K_{\mathrm{op}} \setminus H(x; p)$: ruled out by Obs 1) |
| `('tau', 4)` | `3` | `(1, 2, 4)` | **Excluded State** ($y \in K_{\mathrm{op}} \setminus H(x; p)$: ruled out by Obs 1) |

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:port_dual_transport`, $|K| = 75$)**: Evaluating Observation 1 at anchor `(-2, 0, 1)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 27 - 1 = 26$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 48$ states ($M(x) = 74$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -21$ across $[-63, -21]$):

$$U(x; a) + E(x; a) = 26 + 48 = 74 = M(x), \qquad \frac{26}{74} + \frac{48}{74} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype V (`max |H(Omega)| > 1`) — Intrinsic Gauge / Symmetry Nullspace Surviving Joint Observation**: At anchor `(-2, 0, 1)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 26, 0, 48)` (summing to `|K| = 75`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor); `|H(Omega)| in [1, 3]` (surviving internal gauge/symmetry nullspace). Bilinear port power `e * f` hides reciprocal transformer scaling `(e/s)*(s*f)` (`U in [5, 26]`), and at the zero-effort/zero-flow origin `(0, 0, s)` a 3-state turns-ratio gauge (`|H(Omega)| = 3`) survives joint observation. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `455` marginal output combinations, only `65` occur on valid states, leaving **`|N(R)| = 390` impossible joint pairs** (for instance `(0, (-2, -2)), (0, (-1, -4))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:port_dual_transport` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 390$ inadmissible `(Obs 1, Obs 2)` pairs (`455 - 65 = 390`). Minimal cross-boundary interaction requires `5` observation bit(s) ($U \in [5, 26]$) **first**, followed **next** by `2` external reference-pin bit(s) ($\lceil \log_2(3) \rceil = 2$) to select a unique representative inside the surviving symmetry fiber $\lvert H(\Omega)\rvert \in [1, 3]$.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:port_dual_transport` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:port_dual_transport`, Observation 1 fiber size reaches `|H(p)| <= 27` (with `U(x; a) = 26` here and `U <= 26` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates observation aliasing (`U = 0`), leaving an intrinsic symmetry/scale fiber `|H(Omega)|` in `[1, 3]` that requires a separate reference/gauge pin to select a single point.
- **Additional Domain Note**: Script-and-case scope guard for `GR-tau` (`'τ'` `U+03C4` vs. `'Τ'` `U+03A4`): uppercase and lowercase Greek symbols carry distinct mathematical arities across `interaction_constitution:port_dual_transport` and must not be folded without an explicit `case_return` quotient.
- **Verified Equation Domains**:
  - **`interaction_constitution:port_dual_transport`** (`|K| = 75`, distinct outputs `|I(p)| x |I(f)| = 7 x 65 = 455`, `|A(R)| = 65` attained pairs, impossible joint pairs `|N(R)| = 390`): `|H(p)| in [6, 27]`, `|H(f)| in [1, 3]`, `|H(Omega)| in [1, 3]`, `U in [5, 26]`, `M(x) in [72, 74]`, `D in [-63, -21]`. Anchor `(-2, 0, 1)` -> Obs 1 = `0`, Obs 2 = `(-2, 0)` (`|H(p)| = 27`, `E = 48`, `|H(Omega)| = 1`, `U = 26`, `M(x) = 74`, `D = -21`).
  - **Typed Greek Operation `greek_operation_rows('tau')`** (`|K(op)| = 24`, distinct outputs `|I(p)| x |I(f)| = 7 x 24 = 168`, `|A(R)| = 24` attained pairs, impossible joint pairs `|N(R)| = 144`): `|H(p)| in [1, 9]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [0, 8]`, `M(x) in [23, 23]`, `D in [-22, -6]`. Sample `('tau', 2)` -> Obs 1 = `2`, Obs 2 = `(1, 2)`.

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`GR-tau`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 48` excluded (distinct from 7-bit complement `0x7F ^ 0x44 = 0x3B` = `';'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 26` unresolved (`U in [5, 26]`, `U + E = 74 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 390$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Obs 2 resolves `U -> 0`, leaving **Internal Gauge Nullspace** $\lvert H(\Omega)\rvert \in [1, 3]$ requiring an external datum pin |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 75 \hookrightarrow K'$; 12-bit vector `0x17A` (`64/4096` closures, key `A1_PRINTABLE_MIRROR`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`; attribute `A0_SINGLETON_JOINT` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 6. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 03 · Arithmetic](00_ARITHMETIC_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`LAT-T`](../06_DESCRIPTION/LAT_T_DOSSIER.md) (`t/T`, signed transition & time reversal)
- **Companion Operations**: Divisor Count ($\tau(n)$), Translation, Time Evolution ([Operator Symbology Atlas](../../OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md)); typed Greek operations: `tau`
- **Primary Integer & Combinatorial Invariants**: Divisor multiplicity $\tau(n) = \#\{d \ge 1 : d \mid n\}$, Dirichlet hyperbola sum $\sum_{k=1}^n \tau(k) = \sum_{k=1}^n \lfloor n/k \rfloor$
- **Complementary & Kernel Invariants**: Non-divisor complement $n - \tau(n) = \#\{1 \le k \le n : n \bmod k \ne 0\}$, ordered divisor tuple $(d : d \mid n)$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `(-2, 0, 1)` in `interaction_constitution:port_dual_transport` ($|K| = 75$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 27$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:port_dual_transport`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`GR-tau`)**: What observable $O(\text{role}; x)$ and variation law does `GR-tau` evaluate on `interaction_constitution:port_dual_transport`, and how does its 7-bit mirror `0x7F ^ 0x44` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 27 - 1 = 26$ and $E(x; a) = |K| - |H(p)| = 75 - 27 = 48$, with $26 + 48 = 74 = M(x)$ (`26/74 + 48/74 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 455$ marginal grid combinations, $|A(R)| = 65$ occur, leaving **$|N(R)| = 390$** impossible joint output pairs.
- **Answer 3**: `GR-tau` evaluates `O(tau; n) = #{d : d | n} paired with ordered divisor tuple divisors(n)` with variation law `sum_{m=1}^n tau(m) = sum_{k=1}^n floor(n/k); tau(n) = 2 merges all 9 primes in {1..24} (U = 8) until divisors(n)`. Its 7-bit ASCII mirror is `0x7F ^ 0x44 = 0x3B` (`59` = `';'`, `68 + 59 = 127`, bit weight `2 + 5 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 48`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [GR-17 (ρ/Ρ)](GR_17_RHO_DOSSIER.md) · **[Field 03 · Arithmetic](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [Field 03 Atlas](00_ARITHMETIC_ATLAS.md) →
<!-- COSMIC-NAV-BOTTOM -->
