# `GR-mu` (`μ / Μ`) — Mobius Divisor Inversion, Squarefree Sieve & Reduced Mass

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 03 · Arithmetic](README.md)** · ← [GR-06 (ζ/Ζ)](GR_06_ZETA_DOSSIER.md) \| [GR-13 (ν/Ν)](GR_13_NU_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`GR-mu`)**: The Möbius function `mu(n)` provides the exact inclusion-exclusion inverse of divisor summation while annihilating every integer divisible by a prime square (`thermochemical_sign`, chemical potential `mu = grad Psi`), and in run-length Equipoise `mu = 2^m - 3^k` satisfies the unconditional Four-Way Pinch (`mu >= k+1, mu >= 2^d, 6*mu^2 > W, (W-2)*mu > 6*S_k`) for all `k >= 2`.
- **7-Bit Complement & Parity Geometry**: `0x3C` ('<') $\oplus \mathtt{0x7F} = \mathtt{0x43}$ ('C'; `60 + 67 = 127`, bit-weights `4 + 3 = 7`) — distinct from carrier exclusion ($E = 220$).
- **Concrete Picture (`GR-mu` on `thermochemical sign`)**: Möbius inversion `sum_{d|n} mu(n/d)*d = phi(n)` sieves out non-coprime multiples by assigning `mu = 0` to every square-divisible factor `p^2 | k`; where `phi(n) = 2` merges `n in {3, 4, 6}` (`U = 2`), the divisor-Möbius tuple `((d, mu(n/d)))` recovers `n` uniquely.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`GR-mu`** | Assigns Greek `mu` across domains without tracking its Unicode case-bit seam; records unsigned dissipation magnitude without retaining the sign of heat flow or reaction affinity. | Adjoins directional `sgn(T_h - T_c)` and `fwd - bwd` to scalar entropy rate; computes exact inclusion-exclusion Möbius inversions (`Q^-1 = D^-1 * S^-1`) over divisor lattices and satisfies the Four-Way Pinch scale bounds across `2^m - 3^k`. |

- **Minimal Executable Witness (`interaction_constitution:thermochemical_sign`, $|K| = 244$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `('thermal', 1, 2, 0)` retains $|H(p)| = 24$ compatible candidates (`6` gauge-indistinguishable peers (`|H(Omega)| = 6`) + **$U = 18$ unresolved aliases**) and leaves **$E = 220$ excluded states** ($U + E = 18 + 220 = 238 = M(x)$), with **$|N(R)| = 5586$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 18$ down to `0` (with an explicit datum anchor pinning surviving internal gauge fibers $|H(\Omega)| \in [1, 14]$) (`python3 methodologies/implicative_math_engine.py --lookup "GR-mu"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('thermal', 1, 2, 0)` | `0` | `-1` | **Reference State** ($x \in H(\Omega; x)$) |
| `('thermal', 1, 3, 0)` | `0` | `-1` | **Gauge-Symmetry Twin** ($y \in H(\Omega; x) \setminus \{x\}$: matches both Obs 1 and Obs 2 — internal gauge nullspace) |
| `('thermal', 1, 1, 0)` | `0` | `0` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('thermal', 1, 2, 1)` | `1/2` | `-1` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('thermal', 1, 2, 2)` | `1` | `-1` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`GR-mu`) |
|---|---|
| **Identifier & Notation** | `GR-mu` (μ / Μ) — **Mobius Divisor Inversion, Squarefree Sieve & Reduced Mass** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x3C` (`60`, `0b0111100`, 4-bit codeword `1011`) $\leftrightarrow$ `0x43` (`67` = `'C'`; `60 + 67 = 127`, bit weight `4 + 3 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:thermochemical_sign` ($\lvert K \rvert = 244$, $\lvert H(p) \rvert \in [1, 24]$, $\lvert H(\Omega) \rvert \in [1, 14]$; anchor `('thermal', 1, 2, 0)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `n in {1..16} in op mu & chemical potential mu in thermochemical_sign (\|K\| = 244)` \| **Evaluation**: `O(mu; n) = sum_{d \| n} mu(n/d) * d = phi(n) paired with divisor-Mobius profile ((d, mu(n/d)))` \| **Difference**: `mu(k) = 0 annihilates all square-divisible quotients p^2 \| k; resolves equal-totient fibers phi(3)=phi(4)=phi(6)=2` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:thermochemical_sign` into `193` primary classes ($\lvert H(p)\rvert \in [1, 24]$); typed Greek op(s): `mu` ($\lvert K_{\mathrm{op}}\rvert=16$). Chemical μ=∂G/∂n drives stoichiometric affinities. μ0 and the proton/electron mass ratio are distinct calibrated occurrences. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s('0') = ('thermal', 1, 2, 0)$ ($q \circ s = \mathrm{id}$ across `193` classes of `interaction_constitution:thermochemical_sign`); typed op anchor lift(s): `mu` (`'4'` -> `('mu', 5)`). |
| **Kernel Residual ($\ker(q; s)$)** | Kernel fiber $x - s(q(x)) \in \ker(q; s)$ ($U \in [0, 18]$ aliases, complementary reading `'-1'`); Retain the actual role occurrence, units, source domain, script/case and any context branch; conventional uses are alternatives, not interchangeable laws. |
| **Annihilator ($C \cdot E = 0$) & Closure** | In `mu` ($\lvert K\rvert=16$), Observation 1 $\varphi(n)$ merges numbers with equal totient (such as $\varphi(1)=\varphi(2)=1, \varphi(3)=\varphi(4)=\varphi(6)=2, \varphi(5)=\varphi(8)=\varphi(10)=\varphi(12)=4$, giving $\lvert H\rvert \in \{1, 2, 3, 4\}, U \le 3$), and $\mu(k)$ itself annihilates every square-divisible integer $p^2 \mid k$; adjoining Observation 2 `tuple((d, mobius(n // d)) for d in divisors(n))` recovers $n$ uniquely. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (adjoin Obs 2 to set $U = 0$ + gauge anchor ($\lvert H(\Omega) \rvert \in [1, 14]$); aliases $U=18$, excluded $E=220$, $U+E=238$, forbidden joint pairs $\lvert N(R) \rvert = 5586$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Möbius function $\mu(n) \in \{-1, 0, +1\}$, Möbius divisor matrix $\mu(n/d)[d \mid n]$, inverted totient sum $\varphi(n) = \sum_{d \mid n} \mu(n/d) d$ \| **Complementary**: Non-squarefree integers $n$ divisible by a prime square $p^2 \mid n$ (the exact $\mu(n) = 0$ kernel) \| `python3 methodologies/implicative_math_engine.py --lookup "GR-mu"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 03 · Arithmetic](00_ARITHMETIC_ATLAS.md)** ($\mathcal{E}_{\mathrm{arith}}$ — Euclidean Staircases, Multiplicative Sieves (`Φ/φ, ζ/μ, λ, τ, ω, ν_p`), Prime Laws & Torsion; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x34` EMBEDDED `'4'` / `δ` (bits `{2:WHEN, 4:WHICH, 5:HOW}`) $\leftrightarrow$ `0x4B` PATTERN `'K'` (bits `{0:WHERE, 1:WHAT, 3:WHO, 6:WHY}`), 7-bit complement shell `OBJECT` (`'4' = δ = 0x34`, `142857 ^ 999` shared `[7,3,3]` core) $\leftrightarrow$ `ACTION` (`'K' = 0x4B`, floor-step kernel $\kappa_m$ shared `[7,3,3]` core); co-hosted field peers: [`LAT-P`](LAT_P_DOSSIER.md), [`LAT-Q`](LAT_Q_DOSSIER.md), [`GR-zeta`](GR_06_ZETA_DOSSIER.md), [`GR-nu`](GR_13_NU_DOSSIER.md), [`GR-pi`](GR_16_PI_DOSSIER.md), [`GR-rho`](GR_17_RHO_DOSSIER.md), [`GR-tau`](GR_19_TAU_DOSSIER.md))
- **Family & Kind**: `mu` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `μ` (`U+03BC` = 956, 7-bit `0x3C`), `Μ` (`U+039C` = 924, 7-bit `0x1C`)
- **Case & Bitwise Arithmetic**: `ord('μ') - ord('Μ') = 956 - 924 = 32`, `ord('μ') ^ ord('Μ') = 32` (`0x20`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 956 = 128*7 + (52 ^ 8)` (`low7 = 0x3C = 0b0111100`, `syndrome = 4`, `codeword = 0x34`, `coset_leader = 0x08`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x3C = 0x43` (`67` = `'C'`, `0b1000011`, `cw = 0x4B`, `syn = 4`, `leader = 0x08`; `60 + 67 = 127`, bit weight `4 + 3 = 7`)
- **Systems Role**: Inverts divisor-poset cumulation via alternating prime-face signs mu(n/d) in {-1, 0, +1} that annihilate square-divisible quotients while binding vacuum permeability mu_0.
- **Constant & SI Bindings**: Coupled-constant slots: `none`; Physical constant serializations: `mu0=1.25663706127e-6 N A^-2 (est)`.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: In `greek_operation_rows('mu')` ($|K|=16$ integers $n \in \{1..16\}$), the Möbius inversion formula $\sum_{d \mid n} \mu(n/d) d = \varphi(n)$ (Observation 1) works because $\mu(n/d) \in \{-1, 0, +1\}$ (Observation 2) applies alternating inclusion-exclusion signs to the prime-factor faces of $n$ while **selectively annihilating ($\mu = 0$) every non-squarefree quotient $n/d$**.
- **Co-Present Coordinates Across the Shared Scene**: Thus `GR-mu` converts the identity sequence $n = \sum_{d \mid n} \varphi(d)$ ([`GR-zeta`](GR_06_ZETA_DOSSIER.md)) directly back into Euler's totient $\varphi(n)$ ([`GR-phi`](../08_PHYSICS/GR_21_PHI_DOSSIER.md)), and in primitive cover multiplicity, $E(r,n,d) = \sum_{j \ge 1} \mu(j) W(r, n, d j)$ strips all higher-harmonic overtones $\gcd = d j$ ($j \ge 2$) to isolate the primitive degree-$d$ harmonic.
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x3C = 0x43` (`'C'`) satisfies `60 + 67 = 127` with bit weight `4 + 3 = 7`.
  - **Greek Unicode `Ο/Π` Block-Seam Duality (`GR-mu`)**: For `'μ' / 'Μ'` (`U+03BC / U+039C`, decimal 956 and 924) on the pre-seam half `α..ο` (`U+0391..U+03BF`), bit 5 (`0x20`) of uppercase `'Μ'` (`0b1110011100`) is `0` (`924 & 32 = 0`), so `ord('μ') - ord('Μ') = ord('μ') ^ ord('Μ') = 32` (`0x20`) with zero carry (`2 * (924 & 32) = 0`) — whereas starting at `π / Π` (`U+03C0 / U+03A0`, shifted across the block where `U+03A2` was reserved for final `ς`), `lower - upper = 32` still holds while **`lower ^ upper = 96` (`0x60`)** because adding `32` carries from bit 5 into bit 6. Paired typed Greek operation(s): `mu` (Regime G3 (`|N(R)| > 0, U_max > 0, |H(Omega)| = 1`), $\lvert K_{\mathrm{op}}\rvert=16$, $\lvert N(R)\rvert=96$).
  - **Selective-Null Matrix ($C \cdot E = 0$)**: In `mu` ($|K|=16$), Observation 1 $\varphi(n)$ merges numbers with equal totient (such as $\varphi(1)=\varphi(2)=1, \varphi(3)=\varphi(4)=\varphi(6)=2, \varphi(5)=\varphi(8)=\varphi(10)=\varphi(12)=4$, giving $|H| \in \{1, 2, 3, 4\}, U \le 3$), and $\mu(k)$ itself annihilates every square-divisible integer $p^2 \mid k$; adjoining Observation 2 `tuple((d, mobius(n // d)) for d in divisors(n))` recovers $n$ uniquely ($|H(\Omega)| = 1, U = 0$).

### Scientific Natures, Case Considerations & Common `LingCode` (`μ / Μ`)

- **Uppercase Scientific & Structural Nature**: Uppercase Mu `Μ` (`U+039C`, `G_U = 0x1C` = `FS` file separator): common `upper()` target of both Greek `μ` (`U+03BC`) and SI micro sign `µ` (`U+00B5`).
- **Lowercase Scientific & Local Nature**: Lowercase mu `μ` (`U+03BC`, `G_U = 0x3C = '<'`): Moebius inversion $\mu(n)$ (inverse to $\zeta$), vacuum permeability $\mu_0$, chemical potential $\mu = \partial G/\partial N$, reduced mass $\mu = mM/(m+M)$, and SI prefix micro `μ` (`10^{-6}`).
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](../07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: Pre-seam `XOR = 0x20`; forms the non-invertible 3-carrier micro triangle (`U+00B5 µ`, `U+03BC μ`, C++ `U+0075 u` in `1us`), where `NFKC('µ') -> 'μ'` shifts `MathClass` from `N` to `A`.
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 03 · Arithmetic](00_ARITHMETIC_ATLAS.md)**; equation scene(s): `interaction_constitution:thermochemical_sign` ([Field 08 · Physics](../08_PHYSICS/00_PHYSICS_ATLAS.md)); typed operation(s): `mu` ([Field 03 · Arithmetic](00_ARITHMETIC_ATLAS.md)).

## 4. Typed Greek Operation Witness & Null-Place Regime (`mu`)

- **Null-Place Regime (`mu`)**: **Regime G3 (`|N(R)| > 0, U_max > 0, |H(Omega)| = 1`) — Singleton-Joint Fiber Quotient (`Phi`, `mu`, `tau`, `omega`, `chi`, `Delta`, `Sigma_sum`, `Theta_total`)**. Observation 1 collapses arithmetic or coboundary equivalence classes (`U > 0`, e.g. `2 + 5 = 7` in `Sigma_sum`, constant shifts `(1,1,1)` in `Delta`, equal totients in `mu`), and Observation 2 eliminates all aliases down to `|H(Omega)| = 1` across a constrained joint locus (`|N(R)| > 0`).
- **Exact Mathematical Action (`|K(op)| = 16`)**: On Tagged positive integers $(\text{'mu'}, n)$ for $n \in \{1..16\}$ ($\lvert K_{\mathrm{op}}\rvert = 16$), Observation 1 evaluates Möbius-inverted sum $\sum_{d \mid n} \mu(n/d)\,d = \varphi(n)$ ($\lvert H(p)\rvert \in [1, 4]$, $U \in [0, 3]$) and Observation 2 evaluates Divisor-Möbius profile $((d, \mu(n/d)))_{d \mid n}$ ($\lvert H(f)\rvert \in [1, 1]$, joint horizon $\lvert H(\Omega)\rvert \in [1, 1]$, $\lvert N(R)\rvert = 96$ impossible joint pairs ($7 \times 16 = 112$ grid vs. $16$ attained)). Möbius weights $\mu(n/d) \in \{-1, 0, +1\}$ annihilate square-divisible quotients $p^2 \mid (n/d)$ to recover $\varphi(n)$; equal-totient fibers such as $\varphi(5) = \varphi(8) = \varphi(10) = \varphi(12) = 4$ ($U = 3$) collapse to singletons ($\lvert H(\Omega)\rvert = 1$) once $((d, \mu(n/d)))_{d \mid n}$ is adjoined.

| Operation Input ($x \in K_{\mathrm{op}}$) | Primary Reading (Obs 1) | Complementary Reading (Obs 2) | Classification |
|---|---|---|---|
| `('mu', 5)` | `4` | `((1, -1), (5, 1))` | **Reference State** ($x \in H(\Omega; x)$) |
| `('mu', 8)` | `4` | `((1, 0), (2, 0), (4, -1), (8, 1))` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, distinct Obs 2) |
| `('mu', 1)` | `1` | `((1, 1),)` | **Excluded State** ($y \in K_{\mathrm{op}} \setminus H(x; p)$: ruled out by Obs 1) |
| `('mu', 3)` | `2` | `((1, -1), (3, 1))` | **Excluded State** ($y \in K_{\mathrm{op}} \setminus H(x; p)$: ruled out by Obs 1) |

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:thermochemical_sign`, $|K| = 244$)**: Evaluating Observation 1 at anchor `('thermal', 1, 2, 0)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 24 - 6 = 18$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 220$ states ($M(x) = 238$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -196$ across $[-242, -196]$):

$$U(x; a) + E(x; a) = 18 + 220 = 238 = M(x), \qquad \frac{18}{238} + \frac{220}{238} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype V (`max |H(Omega)| > 1`) — Intrinsic Gauge / Symmetry Nullspace Surviving Joint Observation**: At anchor `('thermal', 1, 2, 0)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(6, 18, 12, 208)` (summing to `|K| = 244`) exhibits `U_min = 0 < U_max = 18` (mixed regular/singular rank-drop seam across `K`); `|H(Omega)| in [1, 14]` (surviving internal gauge/symmetry nullspace). Equilibrium loci `fwd = bwd` collapse net reaction rate to zero across `14` temperature/concentration scales (`|H(Omega)| in [1, 14]`), whereas off-equilibrium states satisfy strict dissipation `(fwd - bwd)*ln(fwd/bwd) > 0`. Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`).
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: Neither observation alone determines the other; only their joint intersection $H(x; \{0\}) \cap H(x; \{1\})$ closes ambiguity. Out of `5790` marginal output combinations, only `204` occur on valid states, leaving **`|N(R)| = 5586` impossible joint pairs** (for instance `(0, (0, 0)), (0, (-1, 1))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:thermochemical_sign` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 5586$ inadmissible `(Obs 1, Obs 2)` pairs (`5790 - 204 = 5586`). Minimal cross-boundary interaction requires `5` observation bit(s) ($U \in [0, 18]$) **first**, followed **next** by `4` external reference-pin bit(s) ($\lceil \log_2(14) \rceil = 4$) to select a unique representative inside the surviving symmetry fiber $\lvert H(\Omega)\rvert \in [1, 14]$.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:thermochemical_sign` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:thermochemical_sign`, Observation 1 fiber size reaches `|H(p)| <= 24` (with `U(x; a) = 18` here and `U <= 18` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates observation aliasing (`U = 0`), leaving an intrinsic symmetry/scale fiber `|H(Omega)|` in `[1, 14]` that requires a separate reference/gauge pin to select a single point.
- **Additional Domain Note**: Script-and-case scope guard for `GR-mu` (`'μ'` `U+03BC` vs. `'Μ'` `U+039C`): uppercase and lowercase Greek symbols carry distinct mathematical arities across `interaction_constitution:thermochemical_sign` and must not be folded without an explicit `case_return` quotient.
- **Verified Equation Domains**:
  - **`interaction_constitution:thermochemical_sign`** (`|K| = 244`, distinct outputs `|I(p)| x |I(f)| = 193 x 30 = 5790`, `|A(R)| = 204` attained pairs, impossible joint pairs `|N(R)| = 5586`): `|H(p)| in [1, 24]`, `|H(f)| in [1, 18]`, `|H(Omega)| in [1, 14]`, `U in [0, 18]`, `M(x) in [230, 243]`, `D in [-242, -196]`. Anchor `('thermal', 1, 2, 0)` -> Obs 1 = `0`, Obs 2 = `-1` (`|H(p)| = 24`, `E = 220`, `|H(Omega)| = 6`, `U = 18`, `M(x) = 238`, `D = -196`).
  - **Typed Greek Operation `greek_operation_rows('mu')`** (`|K(op)| = 16`, distinct outputs `|I(p)| x |I(f)| = 7 x 16 = 112`, `|A(R)| = 16` attained pairs, impossible joint pairs `|N(R)| = 96`): `|H(p)| in [1, 4]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [0, 3]`, `M(x) in [15, 15]`, `D in [-14, -8]`. Sample `('mu', 5)` -> Obs 1 = `4`, Obs 2 = `((1, -1), (5, 1))`.

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`GR-mu`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 220` excluded (distinct from 7-bit complement `0x7F ^ 0x3C = 0x43` = `'C'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 18` unresolved (`U in [0, 18]`, `U + E = 238 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 5586$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Obs 2 resolves `U -> 0`, leaving **Internal Gauge Nullspace** $\lvert H(\Omega)\rvert \in [1, 14]$ requiring an external datum pin |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 244 \hookrightarrow K'$; 12-bit vector `0x07A` (`32/4096` closures, key `A1_PRINTABLE_MIRROR`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`; attribute `A0_SINGLETON_JOINT` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 6. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 03 · Arithmetic](00_ARITHMETIC_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`LAT-M`](../05_NOTATION/LAT_M_DOSSIER.md) (`m/M`, modulus & coupled mass)
- **Companion Operations**: Möbius Inversion, Arithmetic $\mu(n)$, Inverse to Zeta Transform ([Operator Symbology Atlas](../../OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md)); typed Greek operations: `mu`
- **Primary Integer & Combinatorial Invariants**: Möbius function $\mu(n) \in \{-1, 0, +1\}$, Möbius divisor matrix $\mu(n/d)[d \mid n]$, inverted totient sum $\varphi(n) = \sum_{d \mid n} \mu(n/d) d$
- **Complementary & Kernel Invariants**: Non-squarefree integers $n$ divisible by a prime square $p^2 \mid n$ (the exact $\mu(n) = 0$ kernel)

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('thermal', 1, 2, 0)` in `interaction_constitution:thermochemical_sign` ($|K| = 244$, $|H(\Omega)| = 6$), Observation 1 matches $|H(p)| = 24$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:thermochemical_sign`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`GR-mu`)**: What observable $O(\text{role}; x)$ and variation law does `GR-mu` evaluate on `interaction_constitution:thermochemical_sign`, and how does its 7-bit mirror `0x7F ^ 0x3C` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 24 - 6 = 18$ and $E(x; a) = |K| - |H(p)| = 244 - 24 = 220$, with $18 + 220 = 238 = M(x)$ (`18/238 + 220/238 = 1`). An internal gauge fiber $|H(\Omega)| = 6 > 1$ survives joint observation.
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 5790$ marginal grid combinations, $|A(R)| = 204$ occur, leaving **$|N(R)| = 5586$** impossible joint output pairs.
- **Answer 3**: `GR-mu` evaluates `O(mu; n) = sum_{d | n} mu(n/d) * d = phi(n) paired with divisor-Mobius profile ((d, mu(n/d)))` with variation law `mu(k) = 0 annihilates all square-divisible quotients p^2 | k; resolves equal-totient fibers phi(3)=phi(4)=phi(6)=2`. Its 7-bit ASCII mirror is `0x7F ^ 0x3C = 0x43` (`67` = `'C'`, `60 + 67 = 127`, bit weight `4 + 3 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 220`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [GR-06 (ζ/Ζ)](GR_06_ZETA_DOSSIER.md) · **[Field 03 · Arithmetic](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [GR-13 (ν/Ν)](GR_13_NU_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
