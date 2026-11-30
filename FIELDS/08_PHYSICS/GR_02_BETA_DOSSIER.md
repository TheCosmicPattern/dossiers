# `GR-beta` (`β / Β`) — Inverse Temperature, Gap-Slot Offset & Affine Ground Bit

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 08 · Physics](README.md)** · ← [LAT-Z (z/Z)](LAT_Z_DOSSIER.md) \| [GR-11 (λ/Λ)](GR_11_LAMBDA_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`GR-beta`)**: The positional-byproduct shift `beta(m, B; x) = floor((B-m)x/m)` counts how many excluded gap positions sit below element `x` (`V(m,B;x) = x + beta`), turning inverse temperature/ratio scaling into an exact integer gap counter.
- **7-Bit Complement & Parity Geometry**: `0x32` ('2') $\oplus \mathtt{0x7F} = \mathtt{0x4D}$ ('M'; `50 + 77 = 127`, bit-weights `3 + 4 = 7`) — distinct from carrier exclusion ($E = 220$).
- **Concrete Picture (`GR-beta` on `thermochemical sign`)**: Heat flowing between reservoirs `T_h` and `T_c` produces entropy proportional to `(T_h - T_c)*(beta_c - beta_h) >= 0`: that scalar rate cannot tell whether reservoir 1 is hotter than reservoir 2 or vice versa until the directional sign `sgn(T_h - T_c)` is recorded.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`GR-beta`** | Assigns Greek `beta` across domains without tracking its Unicode case-bit seam; records unsigned dissipation magnitude without retaining the sign of heat flow or reaction affinity. | Adjoins directional `sgn(T_h - T_c)` and `fwd - bwd` to scalar entropy rate; computes exact memory-stride offsets in compressed sparse tensor layouts and mixed-radix FFT address generators without conditional branching. |

- **Minimal Executable Witness (`interaction_constitution:thermochemical_sign`, $|K| = 244$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `('thermal', 1, 2, 0)` retains $|H(p)| = 24$ compatible candidates (`6` gauge-indistinguishable peers (`|H(Omega)| = 6`) + **$U = 18$ unresolved aliases**) and leaves **$E = 220$ excluded states** ($U + E = 18 + 220 = 238 = M(x)$), with **$|N(R)| = 5586$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 18$ down to `0` (with an explicit datum anchor pinning surviving internal gauge fibers $|H(\Omega)| \in [1, 14]$) (`python3 methodologies/implicative_math_engine.py --lookup "GR-beta"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('thermal', 1, 2, 0)` | `0` | `-1` | **Reference State** ($x \in H(\Omega; x)$) |
| `('thermal', 1, 3, 0)` | `0` | `-1` | **Gauge-Symmetry Twin** ($y \in H(\Omega; x) \setminus \{x\}$: matches both Obs 1 and Obs 2 — internal gauge nullspace) |
| `('thermal', 1, 1, 0)` | `0` | `0` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('thermal', 1, 2, 1)` | `1/2` | `-1` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('thermal', 1, 2, 2)` | `1` | `-1` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`GR-beta`) |
|---|---|
| **Identifier & Notation** | `GR-beta` (β / Β) — **Inverse Temperature, Gap-Slot Offset & Affine Ground Bit** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x32` (`50`, `0b0110010`, 4-bit codeword `0100`) $\leftrightarrow$ `0x4D` (`77` = `'M'`; `50 + 77 = 127`, bit weight `3 + 4 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:thermochemical_sign` ($\lvert K \rvert = 244$, $\lvert H(p) \rvert \in [1, 24]$, $\lvert H(\Omega) \rvert \in [1, 14]$; anchor `('thermal', 1, 2, 0)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `('thermal', T_h, T_c, k) with beta_h = 1/T_h, beta_c = 1/T_c (\|K\| = 244)` \| **Evaluation**: `O(beta) = (k*(T_h - T_c)*(1/T_c - 1/T_h), sgn(T_h - T_c))` \| **Difference**: `Entropy production q*(beta_c - beta_h) >= 0 is even under T_h <-> T_c; sgn(T_h - T_c) restores heat-flow arrow` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:thermochemical_sign` into `193` primary classes ($\lvert H(p)\rvert \in [1, 24]$). β_T=1/(k_B T) requires T>0 and a thermal model; β_v=v/c instead belongs to relativistic kinematics. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s('0') = ('thermal', 1, 2, 0)$ ($q \circ s = \mathrm{id}$ across `193` classes of `interaction_constitution:thermochemical_sign`). |
| **Kernel Residual ($\ker(q; s)$)** | Kernel fiber $x - s(q(x)) \in \ker(q; s)$ ($U \in [0, 18]$ aliases, complementary reading `'-1'`); Retain the actual role occurrence, units, source domain, script/case and any context branch; conventional uses are alternatives, not interchangeable laws. |
| **Annihilator ($C \cdot E = 0$) & Closure** | In `thermochemical_sign`, the unsigned thermal dissipation $k(T_h - T_c)^2/(T_h T_c)$ selectively annihilates the temperature-gradient orientation $T_h \leftrightarrow T_c$ until Observation 2 `(hot > cold) - (hot < cold)` is retained. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (adjoin Obs 2 to set $U = 0$ + gauge anchor ($\lvert H(\Omega) \rvert \in [1, 14]$); aliases $U=18$, excluded $E=220$, $U+E=238$, forbidden joint pairs $\lvert N(R) \rvert = 5586$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Positional gap-slot offset $\beta(m, B; x) = \lfloor(B-m)x/m\rfloor$, Boltzmann thermal partition weights $e^{-\beta E}$ \| **Complementary**: Modular remainder deficit $m x - ((B-m)x \bmod m)$ \| `python3 methodologies/implicative_math_engine.py --lookup "GR-beta"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 08 · Physics](00_PHYSICS_ATLAS.md)** ($\mathcal{E}_{\mathrm{phys}}$ — Constitutive Port-Hamiltonian, Gauge/EM, Relativistic, Thermal, Quantum & 7-Axis SI Physics + Non-Von-Neumann Substrate; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x00` ORIGIN `NUL` (`0000000`, wt-0 vacuum / passive equilibrium datum) $\leftrightarrow$ `0x7F` WHOLE `DEL` (`1111111`, wt-7 all-axes conservation closure + `[8,4,4]` $C_8 = C_8^\perp$), 7-bit complement shell `VACUUM / ORIGIN` (`0x00 = 0000000`, zero-holonomy & passive equilibrium) $\leftrightarrow$ `EMBEDDED / WHOLE` (`0x7F = 1111111`, 7-axis SI & `[8,4,4]` conservation closure); co-hosted field peers: [`LAT-C`](LAT_C_DOSSIER.md), [`LAT-E`](LAT_E_DOSSIER.md), [`LAT-L`](LAT_L_DOSSIER.md), [`LAT-S`](LAT_S_DOSSIER.md), [`LAT-Z`](LAT_Z_DOSSIER.md), [`GR-lambda`](GR_11_LAMBDA_DOSSIER.md), [`GR-phi`](GR_21_PHI_DOSSIER.md), [`GR-omega`](GR_24_OMEGA_DOSSIER.md))
- **Family & Kind**: `beta` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `β` (`U+03B2` = 946, 7-bit `0x32`), `Β` (`U+0392` = 914, 7-bit `0x12`)
- **Case & Bitwise Arithmetic**: `ord('β') - ord('Β') = 946 - 914 = 32`, `ord('β') ^ ord('Β') = 32` (`0x20`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 946 = 128*7 + (51 ^ 1)` (`low7 = 0x32 = 0b0110010`, `syndrome = 1`, `codeword = 0x33`, `coset_leader = 0x01`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x32 = 0x4D` (`77` = `'M'`, `0b1001101`, `cw = 0x4C`, `syn = 1`, `leader = 0x01`; `50 + 77 = 127`, bit weight `3 + 4 = 7`)
- **Systems Role**: Counts omitted complement-section gap slots beta(m, B; x) = floor((B - m)x / m) and weights irreversible thermal entropy production via inverse temperature beta = 1/T.
- **Constant & SI Bindings**: None directly bound in the coupled-constant or SI serialization tables.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: In `complement_section(m, B)`, $\beta(m, B; x) = \#\{h \in H(m, B) : h < V(m, B; x)\} = \lfloor(B-m)x/m\rfloor$ is the **canonical positional offset**: it counts how many omitted gap slots lie below the $x$-th attained slot, so that $V(m, B; x) = x + \beta(m, B; x)$. In `thermochemical_sign` ($|K|=244$), inverse temperature $\beta = 1/T$ converts heat flow across $(T_h, T_c)$ into nonnegative entropy production $k(\beta_c - \beta_h)(T_h - T_c) = k(T_h - T_c)^2/(T_h T_c) \ge 0$.
- **Co-Present Coordinates Across the Shared Scene**: In `truth_affine_word`, $\beta = f_{00}$ is the affine ground bit whose XOR differences $(f_{00} \oplus f_{11}, f_{00} \oplus f_{01}, f_{10} \oplus f_{11}) = (\delta, \tau_0, \tau_1)$ feed [`GR-delta`](../02_LOGIC_AND_COMPOSITION/GR_04_DELTA_DOSSIER.md) and [`GR-tau`](../03_ARITHMETIC/GR_19_TAU_DOSSIER.md).
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x32 = 0x4D` (`'M'`) satisfies `50 + 77 = 127` with bit weight `3 + 4 = 7`.
  - **Greek Unicode `Ο/Π` Block-Seam Duality (`GR-beta`)**: For `'β' / 'Β'` (`U+03B2 / U+0392`, decimal 946 and 914) on the pre-seam half `α..ο` (`U+0391..U+03BF`), bit 5 (`0x20`) of uppercase `'Β'` (`0b1110010010`) is `0` (`914 & 32 = 0`), so `ord('β') - ord('Β') = ord('β') ^ ord('Β') = 32` (`0x20`) with zero carry (`2 * (914 & 32) = 0`) — whereas starting at `π / Π` (`U+03C0 / U+03A0`, shifted across the block where `U+03A2` was reserved for final `ς`), `lower - upper = 32` still holds while **`lower ^ upper = 96` (`0x60`)** because adding `32` carries from bit 5 into bit 6.
  - **Selective-Null Matrix ($C \cdot E = 0$)**: In `thermochemical_sign`, the unsigned thermal dissipation $k(T_h - T_c)^2/(T_h T_c)$ selectively annihilates the temperature-gradient orientation $T_h \leftrightarrow T_c$ until Observation 2 `(hot > cold) - (hot < cold)` is retained.

### Scientific Natures, Case Considerations & Common `LingCode` (`β / Β`)

- **Uppercase Scientific & Structural Nature**: Uppercase Beta `Β` (`U+0392`, `G_U = 0x12`): Binet-Legendre Eulerian Beta integral $\mathrm{B}(x,y) = \Gamma(x)\Gamma(y)/\Gamma(x+y)$.
- **Lowercase Scientific & Local Nature**: Lowercase beta `β` (`U+03B2`, `G_U = 0x32 = '2'`): inverse temperature $\beta = (k_B T)^{-1}$, relativistic velocity ratio $\beta = v/c$, affine ground bit $\beta = f_{00}$, and positional gap counter $\beta(m,B;x) = \lfloor(B-m)x/m\rfloor$.
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](../07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: Pre-seam pair #2 (`XOR = 0x20`); SymPy `abc.beta` overwrites top-level `beta(x,y)`, while `U+03D0 ϐ` (`GREEK BETA SYMBOL`) masks to `0x50 = 'P'` under naive `cp & 0x7F` and `{β, ε}` forms a `0x07` codeword dyad.
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 08 · Physics](00_PHYSICS_ATLAS.md)**; equation scene(s): `interaction_constitution:thermochemical_sign` ([Field 08 · Physics](00_PHYSICS_ATLAS.md)).

## 4. Ambiguity Resolution, Boundary Cases & Scope Limits

- **Distinguishability Partition (`interaction_constitution:thermochemical_sign`, $|K| = 244$)**: Evaluating Observation 1 at anchor `('thermal', 1, 2, 0)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 24 - 6 = 18$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 220$ states ($M(x) = 238$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -196$ across $[-242, -196]$):

$$U(x; a) + E(x; a) = 18 + 220 = 238 = M(x), \qquad \frac{18}{238} + \frac{220}{238} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype V (`max |H(Omega)| > 1`) — Intrinsic Gauge / Symmetry Nullspace Surviving Joint Observation**: At anchor `('thermal', 1, 2, 0)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(6, 18, 12, 208)` (summing to `|K| = 244`) exhibits `U_min = 0 < U_max = 18` (mixed regular/singular rank-drop seam across `K`); `|H(Omega)| in [1, 14]` (surviving internal gauge/symmetry nullspace). Equilibrium loci `fwd = bwd` collapse net reaction rate to zero across `14` temperature/concentration scales (`|H(Omega)| in [1, 14]`), whereas off-equilibrium states satisfy strict dissipation `(fwd - bwd)*ln(fwd/bwd) > 0`. Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`).
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: Neither observation alone determines the other; only their joint intersection $H(x; \{0\}) \cap H(x; \{1\})$ closes ambiguity. Out of `5790` marginal output combinations, only `204` occur on valid states, leaving **`|N(R)| = 5586` impossible joint pairs** (for instance `(0, (0, 0)), (0, (-1, 1))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:thermochemical_sign` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 5586$ inadmissible `(Obs 1, Obs 2)` pairs (`5790 - 204 = 5586`). Minimal cross-boundary interaction requires `5` observation bit(s) ($U \in [0, 18]$) **first**, followed **next** by `4` external reference-pin bit(s) ($\lceil \log_2(14) \rceil = 4$) to select a unique representative inside the surviving symmetry fiber $\lvert H(\Omega)\rvert \in [1, 14]$.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:thermochemical_sign` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:thermochemical_sign`, Observation 1 fiber size reaches `|H(p)| <= 24` (with `U(x; a) = 18` here and `U <= 18` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates observation aliasing (`U = 0`), leaving an intrinsic symmetry/scale fiber `|H(Omega)|` in `[1, 14]` that requires a separate reference/gauge pin to select a single point.
- **Additional Domain Note**: Script-and-case scope guard for `GR-beta` (`'β'` `U+03B2` vs. `'Β'` `U+0392`): uppercase and lowercase Greek symbols carry distinct mathematical arities across `interaction_constitution:thermochemical_sign` and must not be folded without an explicit `case_return` quotient.
- **Verified Equation Domains**:
  - **`interaction_constitution:thermochemical_sign`** (`|K| = 244`, distinct outputs `|I(p)| x |I(f)| = 193 x 30 = 5790`, `|A(R)| = 204` attained pairs, impossible joint pairs `|N(R)| = 5586`): `|H(p)| in [1, 24]`, `|H(f)| in [1, 18]`, `|H(Omega)| in [1, 14]`, `U in [0, 18]`, `M(x) in [230, 243]`, `D in [-242, -196]`. Anchor `('thermal', 1, 2, 0)` -> Obs 1 = `0`, Obs 2 = `-1` (`|H(p)| = 24`, `E = 220`, `|H(Omega)| = 6`, `U = 18`, `M(x) = 238`, `D = -196`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`GR-beta`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 220` excluded (distinct from 7-bit complement `0x7F ^ 0x32 = 0x4D` = `'M'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 18` unresolved (`U in [0, 18]`, `U + E = 238 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 5586$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Obs 2 resolves `U -> 0`, leaving **Internal Gauge Nullspace** $\lvert H(\Omega)\rvert \in [1, 14]$ requiring an external datum pin |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 244 \hookrightarrow K'$; 12-bit vector `0x87E` (`128/4096` closures, key `A1_PRINTABLE_MIRROR`, `A2_EVEN_PARITY_INDEX`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A11_STAIRCASE_OR_SLICE_INVARIANT`; attribute `A0_SINGLETON_JOINT` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 5. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 08 · Physics](00_PHYSICS_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`LAT-B`](../02_LOGIC_AND_COMPOSITION/LAT_B_DOSSIER.md) (`b/B`, radix base & bridge coupling)
- **Companion Operations**: Entropy & Thermal Weight, Complement-Section ($\beta(m, B; x) = \lfloor(B-m)x/m\rfloor$) ([Operator Symbology Atlas](../../OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))
- **Primary Integer & Combinatorial Invariants**: Positional gap-slot offset $\beta(m, B; x) = \lfloor(B-m)x/m\rfloor$, Boltzmann thermal partition weights $e^{-\beta E}$
- **Complementary & Kernel Invariants**: Modular remainder deficit $m x - ((B-m)x \bmod m)$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('thermal', 1, 2, 0)` in `interaction_constitution:thermochemical_sign` ($|K| = 244$, $|H(\Omega)| = 6$), Observation 1 matches $|H(p)| = 24$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:thermochemical_sign`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`GR-beta`)**: What observable $O(\text{role}; x)$ and variation law does `GR-beta` evaluate on `interaction_constitution:thermochemical_sign`, and how does its 7-bit mirror `0x7F ^ 0x32` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 24 - 6 = 18$ and $E(x; a) = |K| - |H(p)| = 244 - 24 = 220$, with $18 + 220 = 238 = M(x)$ (`18/238 + 220/238 = 1`). An internal gauge fiber $|H(\Omega)| = 6 > 1$ survives joint observation.
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 5790$ marginal grid combinations, $|A(R)| = 204$ occur, leaving **$|N(R)| = 5586$** impossible joint output pairs.
- **Answer 3**: `GR-beta` evaluates `O(beta) = (k*(T_h - T_c)*(1/T_c - 1/T_h), sgn(T_h - T_c))` with variation law `Entropy production q*(beta_c - beta_h) >= 0 is even under T_h <-> T_c; sgn(T_h - T_c) restores heat-flow arrow`. Its 7-bit ASCII mirror is `0x7F ^ 0x32 = 0x4D` (`77` = `'M'`, `50 + 77 = 127`, bit weight `3 + 4 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 220`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [LAT-Z (z/Z)](LAT_Z_DOSSIER.md) · **[Field 08 · Physics](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [GR-11 (λ/Λ)](GR_11_LAMBDA_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
