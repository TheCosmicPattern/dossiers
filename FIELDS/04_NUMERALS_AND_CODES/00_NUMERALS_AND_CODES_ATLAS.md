# Functionality Field 04 (`FIELD-04-NUMERALS-AND-CODES`) — Positional Carry Towers, `(7,10)` Reptends, `[7,4,3]`/`[8,4,4]` Parity Codes & $GF(q)$

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 04 · Numerals & Codes](README.md)** · ← [GR-23 (ψ/Ψ)](GR_23_PSI_DOSSIER.md) \| [LAT-F (f/F)](LAT_F_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Location**: `FIELDS/04_NUMERALS_AND_CODES/` · **Field Carrier**: $\mathcal{E}_{\mathrm{code}}$ · **[Field of Fields Hub](../README.md)** · **[Common `LingCode` Crosswalk](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md)**  
> **`[7,4,3]` / `[8,4,4]` Right-Scoping Pair**: `0x19` SIGNAL `Ι` (bits `{0:WHERE, 3:WHO, 4:WHICH}`) $\leftrightarrow$ `0x66` SOURCE `'f'` / `Φ` (bits `{1:WHAT, 2:WHEN, 5:HOW, 6:WHY}`) (`0x19 ^ 0x66 = 0x7F`) · **7-Bit Complement Shell**: `PHENOMENON / SIGNAL` (`0x19 = Ι`, shared `[7,3,3]` core) $\leftrightarrow$ `INTENTION / SOURCE` (`'f' = 0x66`, shared `[7,3,3]` core)

<details>
<summary><strong>Mathematical Specification Summary for <code>ATLAS-FIELD-04-NUMERALS-AND-CODES</code> (Click to Expand)</strong></summary>

| Mathematical Dimension | Exact Specification (`ATLAS-FIELD-04-NUMERALS-AND-CODES`) |
|---|---|
| **Identifier & Notation** | `ATLAS-FIELD-04-NUMERALS-AND-CODES` (`FIELD-04-NUMERALS-AND-CODES`) — **Positional Carry Towers, `(7,10)` Reptends, `[7,4,3]`/`[8,4,4]` Parity Codes & $GF(q)$** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x66` (`102`, `0b1100110`, 4-bit codeword `0100`) $\leftrightarrow$ `0x19` (`25` = `0x19 (EM)`; `102 + 25 = 127`, bit weight `4 + 3 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:port_dual_transport` ($\lvert K \rvert = 75$, $\lvert H(p) \rvert \in [6, 27]$, $\lvert H(\Omega) \rvert \in [1, 3]$; anchor `(-2, 0, 1)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `6 co-hosted Latin/Greek/Variant dossiers, 0 hosted scene(s), and 3 hosted typed operation(s)` \| **Evaluation**: `j_code: factors mathbbF_2^7 orthogonally into 16 x 8 = 128 via nearest codeword kappa(w) in ker H and coset leader` \| **Difference**: `Complementary axis pair WHERE (001) <-> WHY (110) (Codeword Locus kappa(w) vs. Syndrome Coset Leader epsilon(w))` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | $j_{\mathrm{code}}$: factors $\mathbb{F}_2^7$ orthogonally into $16 \times 8 = 128$ via nearest codeword $\kappa(w) \in \ker H$ and coset leader $\epsilon(w)$ (`\|N(R)\| = 0`), tracks nonlinear section carry $\kappa(a,b) = e(a)\oplus e(b)\oplus e(a\oplus b)$ vs. unique shift-equivariant linear section $q_{\mathrm{sec}}$, and separates projective from vector parity codes for $q > 2$. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Right-scoped `[7,4,3]`/`[8,4,4]` complement pair `0x19` (SIGNAL `Ι` (bits `{0:WHERE, 3:WHO, 4:WHICH}`)) $\leftrightarrow$ `0x66` (SOURCE `'f'` / `Φ` (bits `{1:WHAT, 2:WHEN, 5:HOW, 6:WHY}`)) with `0x19 ^ 0x66 = 0x7F` ($H c^\top = 0$) |
| **Kernel Residual ($\ker(q; s)$)** | Complementary axis pair `WHERE (001) <-> WHY (110)` (Codeword Locus $\kappa(w)$ vs. Syndrome Coset Leader $\epsilon(w)$); silent axes held in `INTENTION / SOURCE` (`'f' = 0x66`, shared `[7,3,3]` core) and cross-field pullback intertwiners |
| **Annihilator ($C \cdot E = 0$) & Closure** | $H c^\top = 0$ on active support; overclaiming silent axis $j$ yields nonzero syndrome $H(c \oplus e_j)^\top = H_{\mathrm{col}}(j) \ne 0$ \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$ + gauge anchor ($\lvert H(\Omega) \rvert \in [1, 3]$); aliases $U=26$, excluded $E=48$, $U+E=74$, forbidden joint pairs $\lvert N(R) \rvert = 390$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Floor quotient $\lfloor n/k \rfloor$, modular remainder $n \bmod k$, divisibility incidence $[d \mid n]$, `[7,4,3]` weight enumerator $1 + 7z^3 + 7z^4 + z^7$ \| **Complementary**: Zero overclaim syndrome $H c^\top = 0$ on right-scoped active axes; zero closed-loop coboundary $\oint \Delta = 0$ \| `python3 methodologies/implicative_math_engine.py --lookup "ATLAS-FIELD-04-NUMERALS-AND-CODES"` |

</details>

## 1. Corpus Warrants, Field Scope Condition & Hamming Right-Scoping

- **Field Scope & Compatibility Condition ($\mathcal{E}_{\mathrm{code}}$)**: $j_{\mathrm{code}}$: factors $\mathbb{F}_2^7$ orthogonally into $16 \times 8 = 128$ via nearest codeword $\kappa(w) \in \ker H$ and coset leader $\epsilon(w)$ (`|N(R)| = 0`), tracks nonlinear section carry $\kappa(a,b) = e(a)\oplus e(b)\oplus e(a\oplus b)$ vs. unique shift-equivariant linear section $q_{\mathrm{sec}}$, and separates projective from vector parity codes for $q > 2$.
- **Primary Corpus Warrants**: `Six-face [7,4,3] uniqueness (2^r = r + 5 => r = 3; 4/7 column-weight equals code rate); Exact sequence 0 -> ker B -> ker H_vec -> ker H_proj -> 0 over F_q^r (coinciding iff q = 2) and spatial hex H=3E6D2A, V=7159FB; Shifted 7-bit BF16/F16 Protocol (c(b) = 8b + p(b), Cov(b,p)=0, R^2 = 5440/5461) & [8,4,4]->[1] parity-extension tower`.
- **Hamming `[7,4,3]` / `[8,4,4]` Right-Scoping**: Field 04 pairs `0x19` (SIGNAL `Ι` (bits `{0:WHERE, 3:WHO, 4:WHICH}`); `PHENOMENON / SIGNAL` (`0x19 = Ι`, shared `[7,3,3]` core)) with its exact 7-bit complement `0x66` (SOURCE `'f'` / `Φ` (bits `{1:WHAT, 2:WHEN, 5:HOW, 6:WHY}`); `INTENTION / SOURCE` (`'f' = 0x66`, shared `[7,3,3]` core), `0x19 ^ 0x66 = 0x7F`). Overclaiming an unclaimed axis $j$ yields nonzero syndrome $s = H(c \oplus e_j)^\top = H_{\mathrm{col}}(j) \ne 0$, while lifting to self-dual `[8,4,4]` ($C_8 = C_8^\perp$) separates 1-bit displacements from 2-bit boundary aliases.
- **Complementary Axis Pair**: `WHERE (001) <-> WHY (110)` (Codeword Locus $\kappa(w)$ vs. Syndrome Coset Leader $\epsilon(w)$).

### Co-Inhabiting Foundational, Operator, Numeral, Presentation, Concept & Demonstrator Modules
- **Numerals Suite (`13` Files)**: [`NUMERALS/00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md`](../../NUMERALS/00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md), [`DIGIT-0`..`DIGIT-9`](../../NUMERALS/README.md), [`NUM_10` (`Hex 0..F / G`)](../../NUMERALS/NUM_10_HEX_AND_16_PLACE_DISPLAY_BRIDGE_DOSSIER.md), [`NUM_11` (`Reptend 142857`)](../../NUMERALS/NUM_11_REPTEND_CARRY_AND_RADIX_DILATION_DOSSIER.md)
- **Concepts & Operators**: [`GF_DOSSIER.md`](../../CONCEPTS/GF_DOSSIER.md), [`FOURIER_WALSH_TRIG_DOSSIER.md`](../../CONCEPTS/FOURIER_WALSH_TRIG_DOSSIER.md), [`.` (`OP-DOT`)](../../OPERATORS/OP_18_DOT_RADIX_POINT_AND_INNER_PRODUCT_DOSSIER.md)
- **Standalone Demonstrators**: [`spectral_deconvolution_and_secded_stream.py`](../../demonstrators/spectral_deconvolution_and_secded_stream.py), [`lossless_bf16_weight_compression.py`](../../demonstrators/lossless_bf16_weight_compression.py), [`multiply_free_quantized_matmul.py`](../../demonstrators/multiply_free_quantized_matmul.py)

### Cross-Field Pullback Intertwiners ($\epsilon_2(Tx, c') = \epsilon_1(x, T^\sharp c')$)
- To **Field 06 (`06_DESCRIPTION`)**: Appending [`LAT-W`](LAT_W_DOSSIER.md) parity bit $p_8 = \mathrm{wt}(v)\bmod 2$ lifts `[7,4,3]` to self-dual `[8,4,4]`.
- To **Field 07 (`07_LINGCODE`)**: In Base16 ASCII, only nibbles `A` (`0x0A <-> 'A'`) and `E` (`0x0E <-> 'E'`) have $H_{\mathrm{std}}$-null embedding difference `0x4B` (`'K'`).
- To **Field 08 (`08_PHYSICS`)**: [`LAT-F`](LAT_F_DOSSIER.md) (`port_dual_transport`), [`LAT-G`](LAT_G_DOSSIER.md) (gauge transport & passive storage), [`LAT-W`](LAT_W_DOSSIER.md) (`thermochemical_sign`), [`GR-epsilon`](GR_05_EPSILON_DOSSIER.md) ($\varepsilon_0$), [`GR-kappa`](GR_10_KAPPA_DOSSIER.md) (thermal conductivity), and [`GR-psi`](GR_23_PSI_DOSSIER.md) (`quantum_context_return`) retain all physical laws.

## 2. Multi-Role Scene Relations Across Latin, Greek & Symbolic Coordinates

| Co-Present Roles in the Scene | Standardized Relation, Scene or Law | Simultaneous Scene Equation & Retained Distinctions |
|---|---|---|
| [`GR-kappa`](GR_10_KAPPA_DOSSIER.md) (`κ/Κ` codeword center $\kappa(w)$) $\leftrightarrow$ [`GR-epsilon`](GR_05_EPSILON_DOSSIER.md) (`ε/Ε` coset leader $\epsilon(w)$) | `kappa` (`\|K\|=128`) $\leftrightarrow$ `epsilon` (`\|K\|=128`) | Every $w \in \mathbb{F}_2^7$ decomposes uniquely as $w = \kappa(w) \oplus \epsilon(w)$ ($16$ balls of size $8$ transverse to $8$ syndrome cosets of size $16$, $\lvert N(R)\rvert = 0$). |
| [`LAT-F`](LAT_F_DOSSIER.md) (`f/F` hex ceiling `15` & $\mathbb{F}_q$) $\leftrightarrow$ [`LAT-G`](LAT_G_DOSSIER.md) (`g/G` generator matrix $G$ & 16th-slot `'G'`) | `123456789ABCDEF{0\|G}` + Spatial Hex `v16` | `'A'..'F'` carry defined hex values `10..15` (generated as negative mod-16 flows between `142857` digits), whereas `'G'` vs. `'0'` at index `15` separates ordinal seat from numeral value. |
| [`LAT-W`](LAT_W_DOSSIER.md) (`w/W` Hamming weight $\mathrm{wt}$ & `[8,4,4]` parity lift) $\leftrightarrow$ [`GR-psi`](GR_23_PSI_DOSSIER.md) (`ψ/Ψ` `psi` dyadic append $2x+b$) | `psi` (`\|K\|=16`) + `[8,4,4]` `RM(1,3)` Walsh Spectrum | Dyadic shift $2x+b$ builds binary words bit-by-bit (`U=0`), while Walsh transform $(-1)^{u\cdot w}$ maps `[7,4,3]` `(1,7,7,1)` onto `[7,3,4]` `(1,0,7,0)` (`MacWilliams`). |

## 3. Typed Operations Hosted in Field 04 (`3` of `21`)

| # | Operation | Null Regime | $\lvert K(\mathrm{op})\rvert$ | $\lvert H(p)\rvert$ | $\lvert H(f)\rvert$ | $\lvert H(\Omega)\rvert$ | `U(Obs 1)` | Impossible Pairs $\lvert N(R)\rvert$ | Sample Anchor -> `(Obs 1, Obs 2)` |
|---:|---|---|---:|---|---|---|---|---:|---|
| 1 | `epsilon` | `G2` | `128` | `(16, 16)` | `(8, 8)` | `(1, 1)` | `(15, 15)` | `0` | `('epsilon', 0) -> (0, 0)` |
| 2 | `kappa` | `G2` | `128` | `(8, 8)` | `(16, 16)` | `(1, 1)` | `(7, 7)` | `0` | `('kappa', 0) -> (0, 0)` |
| 3 | `psi` | `G1` | `16` | `(1, 1)` | `(8, 8)` | `(1, 1)` | `(0, 0)` | `16` | `(0, 0) -> (0, 0)` |

## 4. Co-Hosted Latin, Greek & Variant Role Dossiers in Field 04 (`6` Files)

| # | Role ID & Dossier Link | Glyphs | Functional & Mathematical Title | Checked Scene(s) | `[7,4,3]` Case-Center & Typed Ops | Domain & Impossible-Pair Metrics |
|---:|---|---|---|---|---|---|
| 1 | [`LAT-F`](LAT_F_DOSSIER.md) | `f / F` | Port Flow, Floor Fiber & Fourier Transform | `interaction_constitution:port_dual_transport` | Case-invariant `0x66` (`syn 0<->6`) | $\lvert K\rvert=75$, $\lvert H(p)\rvert=(6, 27)$, $\lvert N(R)\rvert=390$ |
| 2 | [`LAT-G`](LAT_G_DOSSIER.md) | `g / G` | Gauge Connection, Greatest Common Divisor & Ground Offset | `interaction_constitution:passive_storage_balance, magnetic:electromagnetic_gauge_transport, magnetic:grounded_harmonic_offset` | `0x66` (`s=1`) / `0x07` (`s=7`) | $\lvert K\rvert=25$, $\lvert H(p)\rvert=(1, 8)$, $\lvert N(R)\rvert=125$ |
| 3 | [`LAT-W`](LAT_W_DOSSIER.md) | `w / W` | Binary Run Scale, Walsh Weight & Thermodynamic Work | `interaction_constitution:thermochemical_sign` | `0x7F` (`s=4`) / `0x55` (`s=2`) | $\lvert K\rvert=244$, $\lvert H(p)\rvert=(1, 24)$, $\lvert N(R)\rvert=5586$ |
| 4 | [`GR-epsilon`](GR_05_EPSILON_DOSSIER.md) | `ε / Ε` | Syndrome Coset Leader, Vacuum Permittivity & Section Error | `interaction_constitution:dependent_constants` | `0x34` (`s=1`) / `0x55` (`s=7`); ops: `epsilon` | $\lvert K\rvert=16$, $\lvert H(p)\rvert=(8, 8)$, $\lvert N(R)\rvert=16$ |
| 5 | [`GR-kappa`](GR_10_KAPPA_DOSSIER.md) | `κ / Κ` | Hamming Codeword Center, Floor-Step Incidence & Thermal Conductivity | `interaction_constitution:thermochemical_sign` | `0x2A` (`s=5`) / `0x1E` (`s=3`); ops: `kappa` | $\lvert K\rvert=244$, $\lvert H(p)\rvert=(1, 24)$, $\lvert N(R)\rvert=5586$ |
| 6 | [`GR-psi`](GR_23_PSI_DOSSIER.md) | `ψ / Ψ` | Dyadic Shift-and-Append Bijection & Quantum State Amplitude | `interaction_constitution:quantum_context_return` | `0x4C` (`s=3`) / `0x2A` (`s=2`); ops: `psi` | $\lvert K\rvert=7$, $\lvert H(p)\rvert=(1, 5)$, $\lvert N(R)\rvert=8$ |

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [GR-23 (ψ/Ψ)](GR_23_PSI_DOSSIER.md) · **[Field 04 · Numerals & Codes](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [LAT-F (f/F)](LAT_F_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
