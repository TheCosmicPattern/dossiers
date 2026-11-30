# Functionality Field 03 (`FIELD-03-ARITHMETIC`) — Euclidean Staircases, Multiplicative Sieves (`Φ/φ, ζ/μ, λ, τ, ω, ν_p`), Prime Laws & Torsion

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 03 · Arithmetic](README.md)** · ← [GR-19 (τ/Τ)](GR_19_TAU_DOSSIER.md) \| [LAT-P (p/P)](LAT_P_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Location**: `FIELDS/03_ARITHMETIC/` · **Field Carrier**: $\mathcal{E}_{\mathrm{arith}}$ · **[Field of Fields Hub](../README.md)** · **[Common `LingCode` Crosswalk](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md)**  
> **`[7,4,3]` / `[8,4,4]` Right-Scoping Pair**: `0x34` EMBEDDED `'4'` / `δ` (bits `{2:WHEN, 4:WHICH, 5:HOW}`) $\leftrightarrow$ `0x4B` PATTERN `'K'` (bits `{0:WHERE, 1:WHAT, 3:WHO, 6:WHY}`) (`0x34 ^ 0x4B = 0x7F`) · **7-Bit Complement Shell**: `OBJECT` (`'4' = δ = 0x34`, `142857 ^ 999` shared `[7,3,3]` core) $\leftrightarrow$ `ACTION` (`'K' = 0x4B`, floor-step kernel $\kappa_m$ shared `[7,3,3]` core)

<details>
<summary><strong>Mathematical Specification Summary for <code>ATLAS-FIELD-03-ARITHMETIC</code> (Click to Expand)</strong></summary>

| Mathematical Dimension | Exact Specification (`ATLAS-FIELD-03-ARITHMETIC`) |
|---|---|
| **Identifier & Notation** | `ATLAS-FIELD-03-ARITHMETIC` (`FIELD-03-ARITHMETIC` ($\mathcal{E}_{\mathrm{arith}}$)) — **Euclidean Staircases, Multiplicative Sieves (`Φ/φ, ζ/μ, λ, τ, ω, ν_p`), Prime Laws & Torsion** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x34` (`52`, `0b0110100`, 4-bit codeword `0011`) $\leftrightarrow$ `0x4B` (`75` = `'K'`; `52 + 75 = 127`, bit weight `3 + 4 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:passive_storage_balance` ($\lvert K \rvert = 25$, $\lvert H(p) \rvert \in [1, 8]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `(-2, -1)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `8 co-hosted Latin/Greek/Variant dossiers, 0 hosted scene(s), and 11 hosted typed operation(s)` \| **Evaluation**: `j_arith: derives quotient g(n) = lfloor b n / m rfloor and remainder r(n) = b n - m g(n) from a single multiple-counting` \| **Difference**: `Complementary axis pair WHEN (100) <-> HOW (011) (Additive Step Count vs. Multiplicative Sieve Factorization)` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | $j_{\mathrm{arith}}$: derives quotient $g(n) = \lfloor b n / m \rfloor$ and remainder $r(n) = b n - m g(n)$ from a single multiple-counting bound without primitive `mod`/`floor`, inverts divisor cumulation $\zeta$ by Möbius $\mu$, and separates additive co-aliases ($\Sigma(B)=\Sigma(4)=111$) by unique prime factorization ($\Pi(B)=9009 \ne 111$). |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Right-scoped `[7,4,3]`/`[8,4,4]` complement pair `0x34` (EMBEDDED `'4'` / `δ` (bits `{2:WHEN, 4:WHICH, 5:HOW}`)) $\leftrightarrow$ `0x4B` (PATTERN `'K'` (bits `{0:WHERE, 1:WHAT, 3:WHO, 6:WHY}`)) with `0x34 ^ 0x4B = 0x7F` ($H c^\top = 0$) |
| **Kernel Residual ($\ker(q; s)$)** | Complementary axis pair `WHEN (100) <-> HOW (011)` (Additive Step Count vs. Multiplicative Sieve Factorization); silent axes held in `ACTION` (`'K' = 0x4B`, floor-step kernel $\kappa_m$ shared `[7,3,3]` core) and cross-field pullback intertwiners |
| **Annihilator ($C \cdot E = 0$) & Closure** | $H c^\top = 0$ on active support; overclaiming silent axis $j$ yields nonzero syndrome $H(c \oplus e_j)^\top = H_{\mathrm{col}}(j) \ne 0$ \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=7$, excluded $E=17$, $U+E=24$, forbidden joint pairs $\lvert N(R) \rvert = 125$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Floor quotient $\lfloor n/k \rfloor$, modular remainder $n \bmod k$, divisibility incidence $[d \mid n]$, `[7,4,3]` weight enumerator $1 + 7z^3 + 7z^4 + z^7$ \| **Complementary**: Zero overclaim syndrome $H c^\top = 0$ on right-scoped active axes; zero closed-loop coboundary $\oint \Delta = 0$ \| `python3 methodologies/implicative_math_engine.py --lookup "ATLAS-FIELD-03-ARITHMETIC"` |

</details>

## 1. Corpus Warrants, Field Scope Condition & Hamming Right-Scoping

- **Field Scope & Compatibility Condition ($\mathcal{E}_{\mathrm{arith}}$)**: $j_{\mathrm{arith}}$: derives quotient $g(n) = \lfloor b n / m \rfloor$ and remainder $r(n) = b n - m g(n)$ from a single multiple-counting bound without primitive `mod`/`floor`, inverts divisor cumulation $\zeta$ by Möbius $\mu$, and separates additive co-aliases ($\Sigma(B)=\Sigma(4)=111$) by unique prime factorization ($\Pi(B)=9009 \ne 111$).
- **Primary Corpus Warrants**: `OneObjectWindow (g(n) = floor(bn/m), r(n) = bn - m*g(n), 2.5D (T,D) window & P1/P2/P3 bijections); Carmichael vs Liouville primality witness (lambda_C(n) - lambda_L(n) = n <=> n prime; S(B)=S(4)=111 vs P(B)=9009 != 111); Exact Singer-Vieta Galois trace Tr(OMNI) = 32 = 2^5, Bockstein p-torsion, and Collatz seam-carry determination`.
- **Hamming `[7,4,3]` / `[8,4,4]` Right-Scoping**: Field 03 pairs `0x34` (EMBEDDED `'4'` / `δ` (bits `{2:WHEN, 4:WHICH, 5:HOW}`); `OBJECT` (`'4' = δ = 0x34`, `142857 ^ 999` shared `[7,3,3]` core)) with its exact 7-bit complement `0x4B` (PATTERN `'K'` (bits `{0:WHERE, 1:WHAT, 3:WHO, 6:WHY}`); `ACTION` (`'K' = 0x4B`, floor-step kernel $\kappa_m$ shared `[7,3,3]` core), `0x34 ^ 0x4B = 0x7F`). Overclaiming an unclaimed axis $j$ yields nonzero syndrome $s = H(c \oplus e_j)^\top = H_{\mathrm{col}}(j) \ne 0$, while lifting to self-dual `[8,4,4]` ($C_8 = C_8^\perp$) separates 1-bit displacements from 2-bit boundary aliases.
- **Complementary Axis Pair**: `WHEN (100) <-> HOW (011)` (Additive Step Count vs. Multiplicative Sieve Factorization).

### Co-Inhabiting Foundational, Operator, Numeral, Presentation, Concept & Demonstrator Modules
- **Foundational Dossiers**: [`Q/Q_DOSSIER.md`](../../Q/Q_DOSSIER.md) (`P1/P2/P3` one-object projections & `H^T = QK = SDK`), [`MOD/MOD_DOSSIER.md`](../../MOD/MOD_DOSSIER.md)
- **Symbolic Operators**: [`-` (`OP-MINUS`)](../../OPERATORS/OP_02_MINUS_SUB_DIFF_DOSSIER.md), [`+` (`OP-PLUS`)](../../OPERATORS/OP_03_PLUS_ADD_SUM_DOSSIER.md), [`*` (`OP-STAR`)](../../OPERATORS/OP_04_STAR_MULT_CONVOLVE_DOSSIER.md), [`/` (`OP-SLASH`)](../../OPERATORS/OP_05_SLASH_DIV_QUOTIENT_DOSSIER.md), [`%` (`OP-PERCENT`)](../../OPERATORS/OP_08_PERCENT_MOD_RESIDUE_DOSSIER.md)
- **Concept Dossiers**: [`GENERAL_CONTINUATION`](../../CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md), [`LINEAR_AND_ARITHMETIC_CONSTRUCTS`](../../CONCEPTS/LINEAR_AND_ARITHMETIC_CONSTRUCTS_DOSSIER.md), [`EXP_ZETA_MOBIUS_DOSSIER.md`](../../CONCEPTS/EXP_ZETA_MOBIUS_DOSSIER.md), [`LOG_DOSSIER.md`](../../CONCEPTS/LOG_DOSSIER.md), [`PI_DOSSIER.md`](../../CONCEPTS/PI_DOSSIER.md)
- **Standalone Demonstrators**: [`prime_constants_lenses_and_ideal_splitting.py`](../../demonstrators/prime_constants_lenses_and_ideal_splitting.py), [`collatz_seam_carry_and_horizon_bit.py`](../../demonstrators/collatz_seam_carry_and_horizon_bit.py), [`integer_lattice_torsion_solver.py`](../../demonstrators/integer_lattice_torsion_solver.py), [`coalescing_nodes_divided_differences.py`](../../demonstrators/coalescing_nodes_divided_differences.py)

### Cross-Field Pullback Intertwiners ($\epsilon_2(Tx, c') = \epsilon_1(x, T^\sharp c')$)
- To **Field 04 (`04_NUMERALS_AND_CODES`)**: At $X = b = 10, n = 6$, cyclotomic factors $(\Phi_1,\Phi_2,\Phi_3,\Phi_6) = (9,11,111,91)$ multiply to the decimal reptend wall $999{,}999 = 7 \times 142{,}857$.
- To **Field 05 (`05_NOTATION`)**: [`GR-mu`](GR_12_MU_DOSSIER.md) (`μ` `U+03BC`) bridges number-theoretic Möbius $\mu(n)$ to SI micro (`U+00B5 µ` / `1us`) via explicit field-tagged `LingCode` occurrences.
- To **Field 08 (`08_PHYSICS`)**: [`LAT-P`](LAT_P_DOSSIER.md) ($P = ef$), [`LAT-Q`](LAT_Q_DOSSIER.md) ($\frac{1}{2}(q^2+p^2)$), [`GR-zeta`](GR_06_ZETA_DOSSIER.md) (RLC damping), [`GR-mu`](GR_12_MU_DOSSIER.md) ($\mu_0$ & chemical potential), [`GR-nu`](GR_13_NU_DOSSIER.md) (`atomic_dependencies` $E=h\nu$), [`GR-pi`](GR_16_PI_DOSSIER.md) (`cosmological_units`), [`GR-rho`](GR_17_RHO_DOSSIER.md) (`quantum_gram_bound`), and [`GR-tau`](GR_19_TAU_DOSSIER.md) (`port_dual_transport`) retain their full constitutive physics scenes.

## 2. Multi-Role Scene Relations Across Latin, Greek & Symbolic Coordinates

| Co-Present Roles in the Scene | Standardized Relation, Scene or Law | Simultaneous Scene Equation & Retained Distinctions |
|---|---|---|
| [`LAT-Q`](LAT_Q_DOSSIER.md) (`q/Q` floor quotient $\lfloor br/m \rfloor$) $\leftrightarrow$ [`GR-rho`](GR_17_RHO_DOSSIER.md) (`ρ/Ρ` `rho` residue $(br)\bmod m$) | `OneObjectWindow` `(m, b)` + `rho` (`\|K\|=105`) | Jointly $(\lfloor br/m\rfloor, (br)\bmod m)$ reconstruct $br = m\lfloor br/m\rfloor + ((br)\bmod m)$ without primitive `mod`, while absorber $r=0$ pools all $21$ pairs $(b,m)$. |
| [`GR-zeta`](GR_06_ZETA_DOSSIER.md) (`ζ/Ζ` divisor cumulation $\zeta$) $\leftrightarrow$ [`GR-mu`](GR_12_MU_DOSSIER.md) (`μ/Μ` Möbius exactification $\mu$) | `zeta` (`\|K\|=24`) $\leftrightarrow$ `mu` (`\|K\|=24`) | $C(n) = \sum_{d\mid n} E(d) \iff E(n) = \sum_{d\mid n} \mu(n/d) C(d)$: $\mu \in \{-1,0,+1\}$ annihilates square-divisible quotients and closes equal-totient fibers $\varphi \in \{4\}$ to singletons. |
| [`LAT-P`](LAT_P_DOSSIER.md) (`p/P` primes, `PrimeIdeal` splitting & Euler mass $M(S)$) $\leftrightarrow$ [`GR-pi`](GR_16_PI_DOSSIER.md) (`π/Π` `Pi_prod` $\prod p_j$) $\leftrightarrow$ `GR-Sigma_sum` ($\sum p_j$) | `Pi_prod` (`\|K\|=16`), `Sigma_sum` (`\|K\|=16`), Euler Mass $M(S) = \prod \frac{p}{p-1}$ & Dedekind-Kummer Splitting | Additive subset sum collides at $2+3=5$, $2+5=7$, and $\Sigma(B)=\Sigma(4)=X^2+X+1$, whereas factor product separates $6\ne 5$, $10\ne 7$, $\Pi(B)=9009\ne 111$; top-prime peeling on $M(S)=N/D$ recovers $S$ uniquely ($M(\{3,7,11,13,37\})=37037/17280$), and Frobenius idempotents on $\mathbb{Z}_K$ split essential index divisors ($p=2$ in $x^3+x^2-2x+8$). |
| [`GR-nu`](GR_13_NU_DOSSIER.md) (`ν/Ν` $p$-adic valuation $\nu_p(\Phi_n(b))$) $\leftrightarrow$ [`GR-tau`](GR_19_TAU_DOSSIER.md) (`τ/Τ` divisor count $\tau(n)$) + `lambda` (`T(n,k)` census) / `omega` | `nu_p` (`\|K\|=72`), `tau` (`\|K\|=24`), Unit-Group Census $T(n,k)$ & Prime-Delta $D(p,k)$ | Cyclotomic valuations $\nu_p(\Phi_n(b))$ satisfy weighted wall incidence with sharp floor $\omega(b^6-1)\ge 4$ ($b\ge 4$), $\tau(q^r-q)=\frac{q^r-1}{q-1}-r$ isolates $(q,r)\in\{(2,3),(13,2),(25,2)\}$, unit-order census $T(n,k)$ forbids $(0,1)$ transitions ($k\ge 2$), and $D(p,k)=(p-k)-\varphi(k)[k\mid p-1]$ sums to $(p-1)(p-2)/2$. |

## 3. Typed Operations Hosted in Field 03 (`11` of `21`)

| # | Operation | Null Regime | $\lvert K(\mathrm{op})\rvert$ | $\lvert H(p)\rvert$ | $\lvert H(f)\rvert$ | $\lvert H(\Omega)\rvert$ | `U(Obs 1)` | Impossible Pairs $\lvert N(R)\rvert$ | Sample Anchor -> `(Obs 1, Obs 2)` |
|---:|---|---|---:|---|---|---|---|---:|---|
| 1 | `Phi` | `G3` | `34` | `(1, 11)` | `(1, 1)` | `(1, 1)` | `(0, 10)` | `374` | `(2, 1) -> ((-1, 1), (2, 1, 1))` |
| 2 | `phi` | `G4` | `72` | `(2, 43)` | `(2, 12)` | `(2, 12)` | `(0, 37)` | `33` | `(1, 2) -> (0, (2, False))` |
| 3 | `zeta` | `G1` | `16` | `(1, 1)` | `(1, 1)` | `(1, 1)` | `(0, 0)` | `240` | `('zeta', 1) -> (1, ((1, 1),))` |
| 4 | `mu` | `G3` | `16` | `(1, 4)` | `(1, 1)` | `(1, 1)` | `(0, 3)` | `96` | `('mu', 5) -> (4, ((1, -1), (5, 1)))` |
| 5 | `lambda` | `G4` | `15` | `(1, 5)` | `(1, 3)` | `(1, 3)` | `(0, 3)` | `40` | `('lambda', 8) -> (2, (1, 2, 2, 2))` |
| 6 | `tau` | `G3` | `24` | `(1, 9)` | `(1, 1)` | `(1, 1)` | `(0, 8)` | `144` | `('tau', 2) -> (2, (1, 2))` |
| 7 | `omega` | `G3` | `24` | `(1, 13)` | `(1, 1)` | `(1, 1)` | `(0, 12)` | `48` | `('omega', 2) -> (1, ((2, 1),))` |
| 8 | `nu_p` | `G4` | `72` | `(1, 48)` | `(1, 10)` | `(1, 3)` | `(0, 47)` | `80` | `(6, 5) -> (0, 6)` |
| 9 | `rho` | `G4` | `112` | `(6, 26)` | `(1, 62)` | `(1, 21)` | `(2, 24)` | `16` | `(3, 6, 4) -> (0, 2)` |
| 10 | `Pi_prod` | `G1` | `16` | `(1, 1)` | `(1, 2)` | `(1, 1)` | `(0, 0)` | `176` | `('product', (2, 3, 5, 7), 0) -> (1, 0)` |
| 11 | `Sigma_sum` | `G3` | `16` | `(1, 2)` | `(1, 1)` | `(1, 1)` | `(0, 1)` | `176` | `('sum', (2, 3, 5, 7), 3) -> (5, 6)` |

### 3.1 The Four Null-Place Regimes of the 21 Typed Greek Operations (`4 + 2 + 8 + 7 = 21`)

Classifying each `gop` in `GREEK_OPERATOR_NAMES` by its active null places (`U_max == 0`, `|N(R)| == 0`, or `max |H(Omega)| > 1`) partitions all 21 typed Greek operations into four exact regimes (`4 + 2 + 8 + 7 = 21`):

| Null-Place Regime | Count | Hosted Typed Operations | Defining Null-Place & Fiber Law |
|---|---:|---|---|
| **Regime G1 (`U = 0` everywhere, `\|H(Omega)\| = 1`)** — Injective Null-Alias Graph Embedding (`zeta`, `sigma`, `psi`, `Pi_prod`) | `4` | `zeta`, `sigma`, `psi`, `Pi_prod` | Observation 1 is already injective on `K` (`\|H(p)\| = 1, U = 0` at every state), so Observation 2 extracts a coarser structural invariant (divisor-totient decomposition, Hamming weight, LSB parity, or prime-subset sum) rather than resolving primary collisions. |
| **Regime G2 (`\|N(R)\| = 0, U > 0, \|H(Omega)\| = 1`)** — Exact Orthogonal Direct-Product Split (`epsilon`, `kappa` on `F_2^7`) | `2` | `epsilon`, `kappa` | Zero joint pairs are forbidden (`\|N(R)\| = 0` on `8 x 16 = 128` words): `[7,4,3]` syndrome leader `epsilon(w)` (`\|H\| = 16`) and codeword center `kappa(w)` (`\|H\| = 8`) factor `F_2^7` into an exact Cartesian product `w = epsilon(w) ^ kappa(w)`. |
| **Regime G3 (`\|N(R)\| > 0, U_max > 0, \|H(Omega)\| = 1`)** — Singleton-Joint Fiber Quotient (`Phi`, `mu`, `tau`, `omega`, `chi`, `Delta`, `Sigma_sum`, `Theta_total`) | `8` | `Phi`, `mu`, `tau`, `omega`, `chi`, `Delta`, `Sigma_sum`, `Theta_total` | Observation 1 collapses arithmetic or coboundary equivalence classes (`U > 0`, e.g. `2 + 5 = 7` in `Sigma_sum`, constant shifts `(1,1,1)` in `Delta`, equal totients in `mu`), and Observation 2 eliminates all aliases down to `\|H(Omega)\| = 1` across a constrained joint locus (`\|N(R)\| > 0`). |
| **Regime G4 (`max \|H(Omega)\| > 1`)** — Non-Singleton Symmetry / Torsion Fiber (`phi`, `lambda`, `nu_p`, `rho`, `Iota_incidence`, `Gamma_overlap`, `Eta_unit`) | `7` | `phi`, `lambda`, `nu_p`, `rho`, `Iota_incidence`, `Gamma_overlap`, `Eta_unit` | Joint `(Obs 1, Obs 2)` invariants intentionally quotient out a finite symmetry or non-divisibility fiber (`S_4` bit-position permutations in `Iota_incidence` / `Gamma_overlap`, `k nmid L` zero-gated pairs in `phi`, `nu_p(n) = 0` prime independence in `nu_p`, or `r = 0` zero-absorber in `rho`). |

## 4. Co-Hosted Latin, Greek & Variant Role Dossiers in Field 03 (`8` Files)

| # | Role ID & Dossier Link | Glyphs | Functional & Mathematical Title | Checked Scene(s) | `[7,4,3]` Case-Center & Typed Ops | Domain & Impossible-Pair Metrics |
|---:|---|---|---|---|---|---|
| 1 | [`LAT-P`](LAT_P_DOSSIER.md) | `p / P` | Primary Projection, Momentum & Prime Modulus | `interaction_constitution:port_dual_transport` | `0x78` (`s=4`) / `0x52` (`s=2`) | $\lvert K\rvert=75$, $\lvert H(p)\rvert=(6, 27)$, $\lvert N(R)\rvert=390$ |
| 2 | [`LAT-Q`](LAT_Q_DOSSIER.md) | `q / Q` | Floor Quotient, Query Channel & Complementary Projector | `interaction_constitution:passive_storage_balance` | `0x61` (`s=5`) / `0x55` (`s=3`) | $\lvert K\rvert=25$, $\lvert H(p)\rvert=(1, 8)$, $\lvert N(R)\rvert=125$ |
| 3 | [`GR-zeta`](GR_06_ZETA_DOSSIER.md) | `ζ / Ζ` | Divisor-Poset Cumulation, Gauss Totient Identity & Damping Ratio | `interaction_constitution:rlc_mechanical_return` | `0x34` (`s=2`) / `0x1E` (`s=4`); ops: `zeta` | $\lvert K\rvert=144$, $\lvert H(p)\rvert=(8, 16)$, $\lvert N(R)\rvert=757$ |
| 4 | [`GR-mu`](GR_12_MU_DOSSIER.md) | `μ / Μ` | Mobius Divisor Inversion, Squarefree Sieve & Reduced Mass | `interaction_constitution:thermochemical_sign` | `0x34` (`s=4`) / `0x1E` (`s=2`); ops: `mu` | $\lvert K\rvert=244$, $\lvert H(p)\rvert=(1, 24)$, $\lvert N(R)\rvert=5586$ |
| 5 | [`GR-nu`](GR_13_NU_DOSSIER.md) | `ν / Ν` | Prime-Adic Valuation, Kummer Carry Valuation & Atomic Frequency | `interaction_constitution:atomic_dependencies` | `0x2D` (`s=5`) / `0x19` (`s=3`); ops: `nu_p` | $\lvert K\rvert=24$, $\lvert H(p)\rvert=(6, 12)$, $\lvert N(R)\rvert=30$ |
| 6 | [`GR-pi`](GR_16_PI_DOSSIER.md) | `π / Π` | Prime-Subset Product, Circle Ratio & Post-Seam XOR Carry Jump | `interaction_constitution:cosmological_units` | Case-invariant `0x00` (`syn 7<->6`); ops: `Pi_prod` | $\lvert K\rvert=48$, $\lvert H(p)\rvert=(1, 5)$, $\lvert N(R)\rvert=176$ |
| 7 | [`GR-rho`](GR_17_RHO_DOSSIER.md) | `ρ / Ρ` | Modular Multiplication Residue, Euclidean Quotient Pair & Gram Norm | `interaction_constitution:quantum_gram_bound` | Case-invariant `0x61` (`syn 6<->7`); ops: `rho` | $\lvert K\rvert=36$, $\lvert H(p)\rvert=(1, 9)$, $\lvert N(R)\rvert=48$ |
| 8 | [`GR-tau`](GR_19_TAU_DOSSIER.md) | `τ / Τ` | Divisor Multiplicity Count, Floor-Table Row Sum & Transit Scale | `interaction_constitution:port_dual_transport` | `0x4C` (`s=4`) / `0x34` (`s=5`); ops: `tau` | $\lvert K\rvert=75$, $\lvert H(p)\rvert=(6, 27)$, $\lvert N(R)\rvert=390$ |

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [GR-19 (τ/Τ)](GR_19_TAU_DOSSIER.md) · **[Field 03 · Arithmetic](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [LAT-P (p/P)](LAT_P_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
