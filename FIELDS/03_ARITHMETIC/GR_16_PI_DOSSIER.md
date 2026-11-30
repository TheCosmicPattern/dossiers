# `GR-pi` (`π / Π`) — Prime-Subset Product, Circle Ratio & Post-Seam XOR Carry Jump

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 03 · Arithmetic](README.md)** · ← [GR-13 (ν/Ν)](GR_13_NU_DOSSIER.md) \| [GR-17 (ρ/Ρ)](GR_17_RHO_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`GR-pi`)**: Simultaneously marks the exact Unicode XOR boundary jump at index `15` (`U+03A0 ^ U+03C0 = 96 = 32 ^ 64` while `lower - upper = 32`) and maintains 4-way disambiguation across projection `O(S; -)`, `Pi_prod`, `PrimeCount(x)`, and `pi` (`cosmological_units`).
- **7-Bit Complement & Parity Geometry**: `0x40` ('@') $\oplus \mathtt{0x7F} = \mathtt{0x3F}$ ('?'; `64 + 63 = 127`, bit-weights `1 + 6 = 7`) — distinct from carrier exclusion ($E = 43$).
- **Concrete Picture (`GR-pi` on `cosmological units`)**: By unique prime factorization on subsets of `(2, 3, 5, 7)`, product `Pi_prod` has zero collisions (`U = 0` everywhere) and breaks the subset-sum tie `{2, 5}` vs `{7}` (`2+5 = 7`, whereas `2*5 = 10 != 7`), while in `cosmological_units` fixing `(H, hbar, c, omega)` pins `G`.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`GR-pi`** | Assigns Greek `pi` across domains without tracking its Unicode case-bit seam; fixes one composite density ratio while treating individual unit scales `(H, hbar, c, G)` as uniquely determined. | Pins `(H, hbar, c, omega)` alongside vacuum density ratio to determine `G`; prevents bit-masking errors in SIMD Unicode case-folding routines where `lower - upper == 32` diverges from `lower ^ upper == 96`. |

- **Minimal Executable Witness (`interaction_constitution:cosmological_units`, $|K| = 48$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `(1, 1, 2, 1, 1)` retains $|H(p)| = 5$ compatible candidates (`1` reference state + **$U = 4$ unresolved aliases**) and leaves **$E = 43$ excluded states** ($U + E = 4 + 43 = 47 = M(x)$), with **$|N(R)| = 176$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 4$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "GR-pi"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `(1, 1, 2, 1, 1)` | `12` | `(1, 1, 2, 1)` | **Reference State** ($x \in H(\Omega; x)$) |
| `(1, 1, 2, 2, 2)` | `12` | `(1, 1, 2, 2)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `(1, 1, 1, 1, 1)` | `3/8` | `(1, 1, 1, 1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `(1, 1, 1, 1, 2)` | `3/4` | `(1, 1, 1, 2)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`GR-pi`) |
|---|---|
| **Identifier & Notation** | `GR-pi` (π / Π) — **Prime-Subset Product, Circle Ratio & Post-Seam XOR Carry Jump** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x40` (`64`, `0b1000000`, 4-bit codeword `1111`) $\leftrightarrow$ `0x3F` (`63` = `'?'`; `64 + 63 = 127`, bit weight `1 + 6 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:cosmological_units` ($\lvert K \rvert = 48$, $\lvert H(p) \rvert \in [1, 5]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `(1, 1, 2, 1, 1)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `mask in {0..15} on (2,3,5,7) in op Pi_prod & (H, hbar, c, G, omega) in cosmological_units` \| **Evaluation**: `O(Pi_prod; mask) = prod_{j in mask} p_j (injective U = 0); vacuum ratio 3*omega*H^2*hbar^3*c^5/(8*G)` \| **Difference**: `P(x)*P(y) = P(x ^ y) * P(x & y)^2; resolves Sigma_sum collision 2 + 5 = 7 via 2 * 5 = 10 != 7` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:cosmological_units` into `14` primary classes ($\lvert H(p)\rvert \in [1, 5]$); typed Greek op(s): `Pi_prod` ($\lvert K_{\mathrm{op}}\rvert=16$). Mathematical π enters declared angular/phase geometry; Π as product acts on the stated factors. Neither is inferred from a case change. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s('12') = (1, 1, 2, 1, 1)$ ($q \circ s = \mathrm{id}$ across `14` classes of `interaction_constitution:cosmological_units`); typed op anchor lift(s): `Pi_prod` (`'1'` -> `('product', ( ... 5, 7), 0)`). |
| **Kernel Residual ($\ker(q; s)$)** | Kernel fiber $x - s(q(x)) \in \ker(q; s)$ ($U \in [0, 4]$ aliases, complementary reading `(1, 1, 2, 1)`); Retain the actual role occurrence, units, source domain, script/case and any context branch; conventional uses are alternatives, not interchangeable laws. |
| **Annihilator ($C \cdot E = 0$) & Closure** | In `cosmological_units` ($\lvert K\rvert=48$), the primary ratio $3\omega H^2 \hbar^3 c^5 / (8 G)$ selectively annihilates any simultaneous scaling $(H, \hbar, c, G, \omega)$ that preserves $\omega H^2 \hbar^3 c^5 / G$ ($\lvert H(p)\rvert \in [1, 5], U \in [0, 4], M(x) = 47$); adjoining Observation 2 $(H, \hbar, c, \omega)$ fixes the numerator and hence fixes $G$ uniquely ($\lvert H(\Omega)\rvert = 1, U = 0$). \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (adjoin Obs 2 to set $U = 0$; aliases $U=4$, excluded $E=43$, $U+E=47$, forbidden joint pairs $\lvert N(R) \rvert = 176$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Primorial products $\prod_{j=1}^n p_j$, Archimedes circle ratio $\pi$, factorial products $n!$ \| **Complementary**: Additive prime-subset sums $\Sigma_{\mathrm{sum}}$ (the additive companion of `Pi_prod`) \| `python3 methodologies/implicative_math_engine.py --lookup "GR-pi"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 03 · Arithmetic](00_ARITHMETIC_ATLAS.md)** ($\mathcal{E}_{\mathrm{arith}}$ — Euclidean Staircases, Multiplicative Sieves (`Φ/φ, ζ/μ, λ, τ, ω, ν_p`), Prime Laws & Torsion; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x34` EMBEDDED `'4'` / `δ` (bits `{2:WHEN, 4:WHICH, 5:HOW}`) $\leftrightarrow$ `0x4B` PATTERN `'K'` (bits `{0:WHERE, 1:WHAT, 3:WHO, 6:WHY}`), 7-bit complement shell `OBJECT` (`'4' = δ = 0x34`, `142857 ^ 999` shared `[7,3,3]` core) $\leftrightarrow$ `ACTION` (`'K' = 0x4B`, floor-step kernel $\kappa_m$ shared `[7,3,3]` core); co-hosted field peers: [`LAT-P`](LAT_P_DOSSIER.md), [`LAT-Q`](LAT_Q_DOSSIER.md), [`GR-zeta`](GR_06_ZETA_DOSSIER.md), [`GR-mu`](GR_12_MU_DOSSIER.md), [`GR-nu`](GR_13_NU_DOSSIER.md), [`GR-rho`](GR_17_RHO_DOSSIER.md), [`GR-tau`](GR_19_TAU_DOSSIER.md))
- **Family & Kind**: `pi` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `π` (`U+03C0` = 960, 7-bit `0x40`), `Π` (`U+03A0` = 928, 7-bit `0x20`), technical variant branch [`VAR-pi`](../05_NOTATION/VAR_TECHNICAL_BRANCHES_DOSSIER.md) `ϖ` (`U+03D6` = 982)
- **Case & Bitwise Arithmetic**: `ord('π') - ord('Π') = 960 - 928 = 32`, `ord('π') ^ ord('Π') = 96` (`0x60`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 960 = 128*7 + (0 ^ 64)` (`low7 = 0x40 = 0b1000000`, `syndrome = 7`, `codeword = 0x00`, `coset_leader = 0x40`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x40 = 0x3F` (`63` = `'?'`, `0b0111111`, `cw = 0x7F`, `syn = 7`, `leader = 0x40`; `64 + 63 = 127`, bit weight `1 + 6 = 7`)
- **Systems Role**: Resolves additive subset-sum collisions via unique prime factorization prod p_j while binding geometric constant pi and initiating the U+03A0 Greek case-XOR jump from 32 to 96.
- **Constant & SI Bindings**: Coupled-constant slots: `pi`; Physical constant serializations: `none`.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: In `greek_operation_rows('Pi_prod')` ($|K|=16$ subsets `mask` $\in \{0..15\}$ of primes `(2, 3, 5, 7)`), the subset product $\Pi_{\mathrm{prod}}(\mathrm{mask}) = \prod_{j \in \mathrm{mask}} p_j$ (Observation 1) interlocks with bitwise XOR and overlap via $P(\mathrm{left}) P(\mathrm{right}) = P(\mathrm{left} \oplus \mathrm{right}) P(\mathrm{left} \mathbin{\&} \mathrm{right})^2$: the squared overlap factor $P(\mathrm{left} \mathbin{\&} \mathrm{right})^2$ is the exact multiplicative discrepancy separating integer multiplication from XOR. On the 5-prime decimal cyclotomic monoid $M_{\{3,7,11,13,37\}}$ (`demonstrators/prime_constants_lenses_and_ideal_splitting.py`), ordered smooth products place `142,857` at position `278` and `999,999` at position `477`, while the 16 subset products of $(\Phi_1(10),\Phi_2(10),\Phi_3(10),\Phi_6(10)) = (9,11,111,91)$ form the $(0,0)$ subgroup inside a Klein-$V_4$ `16 x 4 = 64` coset partition of $D_{999999}$.
- **Co-Present Coordinates Across the Shared Scene**: In `Pi_prod`, Observation 2 is the subset sum $\Sigma_{\mathrm{sum}}$ ([`GR-sigma`](../06_DESCRIPTION/GR_18_SIGMA_DOSSIER.md), which has a collision at $2+5 = 7$ on `(2,3,5,7)` that `Pi_prod` resolves via $2 \times 5 = 10 \ne 7$). In `cosmological_units` ($|K|=48$ states $(H, \hbar, c, G, \omega)$), the vacuum energy density $\frac{3\omega H^2 \hbar^3 c^5}{8 G}$ (Observation 1) omits $G$ when $(H, \hbar, c, \omega)$ vary inversely with $G$, and Observation 2 $(H, \hbar, c, \omega)$ locks all 48 states to singletons.
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x40 = 0x3F` (`'?'`) satisfies `64 + 63 = 127` with bit weight `1 + 6 = 7`.
  - **Greek Unicode `Ο/Π` Block-Seam Carry Jump (`GR-pi`)**: Whereas pre-seam `α..ο` (`U+0391..U+03BF`) satisfy `lower - upper == lower ^ upper == 32`, starting at `π / Π` (`U+03C0 / U+03A0`, aligned past reserved `U+03A2` for final `ς`) — the **exact first letter across the seam** (`U+03A0` = 928) — uppercase `'Π'` (`U+03A0` = 928 = `0b1110100000`) already has bit 5 = `1` and bit 6 = `0` (`928 & 32 = 32`). Adding `32` (`928 + 32 = (928 ^ 32) + 64 = 960`) therefore preserves `ord('π') - ord('Π') = 32` while propagating a **binary carry from bit 5 into bit 6**, flipping both bits so **`ord('π') ^ ord('Π') = 960 ^ 928 = 96` (`0x60 = 32 ^ 64`)**. Paired typed Greek operation(s): `Pi_prod` (Regime G1 (`U = 0` everywhere, `|H(Omega)| = 1`), $\lvert K_{\mathrm{op}}\rvert=16$, $\lvert N(R)\rvert=176$).
  - **Selective-Null Matrix ($C \cdot E = 0$)**: In `cosmological_units` ($|K|=48$), the primary ratio $3\omega H^2 \hbar^3 c^5 / (8 G)$ selectively annihilates any simultaneous scaling $(H, \hbar, c, G, \omega)$ that preserves $\omega H^2 \hbar^3 c^5 / G$ ($|H(p)| \in [1, 5], U \in [0, 4], M(x) = 47$); adjoining Observation 2 $(H, \hbar, c, \omega)$ fixes the numerator and hence fixes $G$ uniquely ($|H(\Omega)| = 1, U = 0$).

### Scientific Natures, Case Considerations & Common `LingCode` (`π / Π`)

- **Uppercase Scientific & Structural Nature**: Uppercase Pi `Π` (`U+03A0`, `G_U = 0x20 = ' '`, distinct from `U+220F ∏` N-ARY PRODUCT): multiplicative product aggregator $\Pi_{i=1}^n$, `Pi_prod` prime-subset product, osmotic pressure $\Pi$, and Legendre's 3rd elliptic integral $\Pi$.
- **Lowercase Scientific & Local Nature**: Lowercase pi `π` (`U+03C0`, `G_U = 0x40 = '@'`, co-hosted with [`VAR-pi`](../05_NOTATION/VAR_TECHNICAL_BRANCHES_DOSSIER.md) `ϖ` `U+03D6`): Archimedes circle ratio $\pi$, prime-counting function $\pi(x)$, canonical momentum density $\pi$, and `[7,4,3]` `0x00` coset partner.
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](../07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: **First Post-Seam Carry Pair**: `ord('π') - ord('Π') = 32`, yet **`0x40 ^ 0x20 = 0x60` (`96`)** because `Π` already has bit 5 = `1` (`0x20 = SP`) and carries into bit 6 (`@`), while both `Π` (`s=6`) and `π` (`s=7`) share case-invariant `[7,4,3]` center `0x00`.
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 03 · Arithmetic](00_ARITHMETIC_ATLAS.md)**; equation scene(s): `interaction_constitution:cosmological_units` ([Field 08 · Physics](../08_PHYSICS/00_PHYSICS_ATLAS.md)); typed operation(s): `Pi_prod` ([Field 03 · Arithmetic](00_ARITHMETIC_ATLAS.md)).

## 4. Typed Greek Operation Witness & Null-Place Regime (`Pi_prod`)

- **Null-Place Regime (`Pi_prod`)**: **Regime G1 (`U = 0` everywhere, `|H(Omega)| = 1`) — Injective Null-Alias Graph Embedding (`zeta`, `sigma`, `psi`, `Pi_prod`)**. Observation 1 is already injective on `K` (`|H(p)| = 1, U = 0` at every state), so Observation 2 extracts a coarser structural invariant (divisor-totient decomposition, Hamming weight, LSB parity, or prime-subset sum) rather than resolving primary collisions.
- **Exact Mathematical Action (`|K(op)| = 16`)**: On Prime-subset masks $(\text{'product'}, (2,3,5,7), \mathrm{mask})$ for $\mathrm{mask} \in \{0..15\}$ ($\lvert K_{\mathrm{op}}\rvert = 16$), Observation 1 evaluates Subset factor product $\prod_{j \in \mathrm{mask}} p_j$ ($\lvert H(p)\rvert \in [1, 1]$, $U \in [0, 0]$) and Observation 2 evaluates Companion subset sum $\sum_{j \in \mathrm{mask}} p_j$ ($\lvert H(f)\rvert \in [1, 2]$, joint horizon $\lvert H(\Omega)\rvert \in [1, 1]$, $\lvert N(R)\rvert = 176$ impossible joint pairs ($16 \times 12 = 192$ grid vs. $16$ attained)). By unique prime factorization over $(2, 3, 5, 7)$, Observation 1 takes $16$ distinct values across all $16$ subset masks ($U = 0$ globally), breaking the additive subset-sum collisions $2 + 3 = 5$ and $2 + 5 = 7$ via $6 \ne 5$ and $10 \ne 7$ ($\lvert N(R)\rvert = 176$).

| Operation Input ($x \in K_{\mathrm{op}}$) | Primary Reading (Obs 1) | Complementary Reading (Obs 2) | Classification |
|---|---|---|---|
| `('product', (2, 3, 5, 7), 0)` | `1` | `0` | **Reference State** ($x \in H(\Omega; x)$) |
| `('product', (2, 3, 5, 7), 1)` | `2` | `2` | **Excluded State** ($y \in K_{\mathrm{op}} \setminus H(x; p)$: ruled out by Obs 1) |
| `('product', (2, 3, 5, 7), 2)` | `3` | `3` | **Excluded State** ($y \in K_{\mathrm{op}} \setminus H(x; p)$: ruled out by Obs 1) |
| `('product', (2, 3, 5, 7), 3)` | `6` | `5` | **Excluded State** ($y \in K_{\mathrm{op}} \setminus H(x; p)$: ruled out by Obs 1) |

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:cosmological_units`, $|K| = 48$)**: Evaluating Observation 1 at anchor `(1, 1, 2, 1, 1)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 5 - 1 = 4$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 43$ states ($M(x) = 47$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -38$ across $[-46, -38]$):

$$U(x; a) + E(x; a) = 4 + 43 = 47 = M(x), \qquad \frac{4}{47} + \frac{43}{47} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `(1, 1, 2, 1, 1)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 4, 2, 41)` (summing to `|K| = 48`) exhibits `U_min = 0 < U_max = 4` (mixed regular/singular rank-drop seam across `K`). Non-degenerate Hubble/Planck unit combinations isolate singletons, while scale-cancelling combinations jump to `U <= 4` aliases resolved cleanly (`|H(Omega)| = 1`) once individual dimensional exponents are adjoined. Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`).
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: Neither observation alone determines the other; only their joint intersection $H(x; \{0\}) \cap H(x; \{1\})$ closes ambiguity. Out of `224` marginal output combinations, only `48` occur on valid states, leaving **`|N(R)| = 176` impossible joint pairs** (for instance `(12, (1, 1, 1, 1)), (12, (1, 1, 1, 2))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:cosmological_units` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 176$ inadmissible `(Obs 1, Obs 2)` pairs (`224 - 48 = 176`). Minimal cross-boundary interaction requires `3` bit(s) from Observation 2 ($\lceil \log_2(5) \rceil = 3$ across $U \in [0, 4]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:cosmological_units` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:cosmological_units`, Observation 1 fiber size reaches `|H(p)| <= 5` (with `U(x; a) = 4` here and `U <= 4` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:cosmological_units`).
- **Additional Domain Note**: Script-and-case scope guard for `GR-pi` (`'π'` `U+03C0` vs. `'Π'` `U+03A0`): uppercase and lowercase Greek symbols carry distinct mathematical arities across `interaction_constitution:cosmological_units` and must not be folded without an explicit `case_return` quotient. Parent `GR-pi` also links to [`VAR-pi`](../05_NOTATION/VAR_TECHNICAL_BRANCHES_DOSSIER.md) (`'ϖ'`, `U+03D6`), where naive Unicode `NFKC` folding (`U+03D6 -> U+03C0`) inflates the case-folded family fiber from `1` to `3` (`{'Π', 'π', 'ϖ'}`).
- **Verified Equation Domains**:
  - **`interaction_constitution:cosmological_units`** (`|K| = 48`, distinct outputs `|I(p)| x |I(f)| = 14 x 16 = 224`, `|A(R)| = 48` attained pairs, impossible joint pairs `|N(R)| = 176`): `|H(p)| in [1, 5]`, `|H(f)| in [3, 3]`, `|H(Omega)| in [1, 1]`, `U in [0, 4]`, `M(x) in [47, 47]`, `D in [-46, -38]`. Anchor `(1, 1, 2, 1, 1)` -> Obs 1 = `12`, Obs 2 = `(1, 1, 2, 1)` (`|H(p)| = 5`, `E = 43`, `|H(Omega)| = 1`, `U = 4`, `M(x) = 47`, `D = -38`).
  - **Typed Greek Operation `greek_operation_rows('Pi_prod')`** (`|K(op)| = 16`, distinct outputs `|I(p)| x |I(f)| = 16 x 12 = 192`, `|A(R)| = 16` attained pairs, impossible joint pairs `|N(R)| = 176`): `|H(p)| in [1, 1]`, `|H(f)| in [1, 2]`, `|H(Omega)| in [1, 1]`, `U in [0, 0]`, `M(x) in [15, 15]`, `D in [-14, -14]`. Sample `('product', (2, 3, 5, 7), 0)` -> Obs 1 = `1`, Obs 2 = `0`.

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`GR-pi`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 43` excluded (distinct from 7-bit complement `0x7F ^ 0x40 = 0x3F` = `'?'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 4` unresolved (`U in [0, 4]`, `U + E = 47 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 176$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 48 \hookrightarrow K'$; 12-bit vector `0x073` (`32/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A5_MAJORITY_EXCLUDED`; attribute `A2_EVEN_PARITY_INDEX` is `0` here and `1` at [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](../../CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md)) |

## 6. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 03 · Arithmetic](00_ARITHMETIC_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`LAT-P`](LAT_P_DOSSIER.md) (`p/P`, primary projection & prime modulus)
- **Companion Operations**: Factor Product ($\prod$), Projection ($P^2=P$), Radix Polynomial Evaluation ($\sum u_j b^{p-1-j}$) ([Operator Symbology Atlas](../../OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md)); typed Greek operations: `Pi_prod`
- **Primary Integer & Combinatorial Invariants**: Primorial products $\prod_{j=1}^n p_j$, Archimedes circle ratio $\pi$, factorial products $n!$
- **Complementary & Kernel Invariants**: Additive prime-subset sums $\Sigma_{\mathrm{sum}}$ (the additive companion of `Pi_prod`)

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `(1, 1, 2, 1, 1)` in `interaction_constitution:cosmological_units` ($|K| = 48$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 5$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:cosmological_units`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`GR-pi`)**: What observable $O(\text{role}; x)$ and variation law does `GR-pi` evaluate on `interaction_constitution:cosmological_units`, and how does its 7-bit mirror `0x7F ^ 0x40` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 5 - 1 = 4$ and $E(x; a) = |K| - |H(p)| = 48 - 5 = 43$, with $4 + 43 = 47 = M(x)$ (`4/47 + 43/47 = 1`).
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 224$ marginal grid combinations, $|A(R)| = 48$ occur, leaving **$|N(R)| = 176$** impossible joint output pairs.
- **Answer 3**: `GR-pi` evaluates `O(Pi_prod; mask) = prod_{j in mask} p_j (injective U = 0); vacuum ratio 3*omega*H^2*hbar^3*c^5/(8*G)` with variation law `P(x)*P(y) = P(x ^ y) * P(x & y)^2; resolves Sigma_sum collision 2 + 5 = 7 via 2 * 5 = 10 != 7`. Its 7-bit ASCII mirror is `0x7F ^ 0x40 = 0x3F` (`63` = `'?'`, `64 + 63 = 127`, bit weight `1 + 6 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 43`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [GR-13 (ν/Ν)](GR_13_NU_DOSSIER.md) · **[Field 03 · Arithmetic](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [GR-17 (ρ/Ρ)](GR_17_RHO_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
