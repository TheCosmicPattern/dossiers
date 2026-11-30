# `GR-kappa` (`κ / Κ`) — Hamming Codeword Center, Floor-Step Incidence & Thermal Conductivity

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 04 · Numerals & Codes](README.md)** · ← [GR-05 (ε/Ε)](GR_05_EPSILON_DOSSIER.md) \| [GR-23 (ψ/Ψ)](GR_23_PSI_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`GR-kappa`)**: Projects any 7-bit word to its nearest Hamming codeword `kappa(w) = w ^ epsilon(w)` (`thermochemical_sign`), measures threshold carry `kappa_m(u, h) = floor((u+h-1)/m)`, and pairs with radius across fraction bars via `kappa * R = 1`.
- **7-Bit Complement & Parity Geometry**: `0x3A` (':') $\oplus \mathtt{0x7F} = \mathtt{0x45}$ ('E'; `58 + 69 = 127`, bit-weights `4 + 3 = 7`) — distinct from carrier exclusion ($E = 220$).
- **Concrete Picture (`GR-kappa` on `thermochemical sign`)**: Each of the 16 `[7,4,3]` codewords sits at the center of a Hamming ball of `1 + 7 = 8` 7-bit words: projection `kappa(w)` maps all 8 words in the ball onto its codeword center (`U = 7`), paired on the same word `w` with coset leader `epsilon(w)` (`w = kappa(w) ^ epsilon(w)` in [`GR-epsilon`](GR_05_EPSILON_DOSSIER.md)).

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`GR-kappa`** | Assigns Greek `kappa` across domains without tracking its Unicode case-bit seam; records unsigned dissipation magnitude without retaining the sign of heat flow or reaction affinity. | Adjoins directional `sgn(T_h - T_c)` and `fwd - bwd` to scalar entropy rate; unifies nearest-codeword syndrome projection, integer carry step-counters, and curvature-radius reciprocity `kappa * R = 1`. |

- **Minimal Executable Witness (`interaction_constitution:thermochemical_sign`, $|K| = 244$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `('thermal', 1, 2, 0)` retains $|H(p)| = 24$ compatible candidates (`6` gauge-indistinguishable peers (`|H(Omega)| = 6`) + **$U = 18$ unresolved aliases**) and leaves **$E = 220$ excluded states** ($U + E = 18 + 220 = 238 = M(x)$), with **$|N(R)| = 5586$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 18$ down to `0` (with an explicit datum anchor pinning surviving internal gauge fibers $|H(\Omega)| \in [1, 14]$) (`python3 methodologies/implicative_math_engine.py --lookup "GR-kappa"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('thermal', 1, 2, 0)` | `0` | `-1` | **Reference State** ($x \in H(\Omega; x)$) |
| `('thermal', 1, 3, 0)` | `0` | `-1` | **Gauge-Symmetry Twin** ($y \in H(\Omega; x) \setminus \{x\}$: matches both Obs 1 and Obs 2 — internal gauge nullspace) |
| `('thermal', 1, 1, 0)` | `0` | `0` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('thermal', 1, 2, 1)` | `1/2` | `-1` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('thermal', 1, 2, 2)` | `1` | `-1` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`GR-kappa`) |
|---|---|
| **Identifier & Notation** | `GR-kappa` (κ / Κ) — **Hamming Codeword Center, Floor-Step Incidence & Thermal Conductivity** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x3A` (`58`, `0b0111010`, 4-bit codeword `0101`) $\leftrightarrow$ `0x45` (`69` = `'E'`; `58 + 69 = 127`, bit weight `4 + 3 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:thermochemical_sign` ($\lvert K \rvert = 244$, $\lvert H(p) \rvert \in [1, 24]$, $\lvert H(\Omega) \rvert \in [1, 14]$; anchor `('thermal', 1, 2, 0)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `w in F_2^7 in op kappa (\|K\| = 128) & floor incidence kappa_m(u, h) = floor((u+h-1)/m)` \| **Evaluation**: `O(kappa; w) = w ^ epsilon(w) in ker(H) (nearest [7,4,3] Hamming codeword center)` \| **Difference**: `Annihilates all 7 single-bit errors e_1..e_7 around each codeword (\|H(p)\| = 8, U = 7, \|N(R)\| = 0)` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:thermochemical_sign` into `193` primary classes ($\lvert H(p)\rvert \in [1, 24]$); typed Greek op(s): `kappa` ($\lvert K_{\mathrm{op}}\rvert=128$). Conductance κ>=0 gives the two-reservoir entropy sign; a dielectric κ instead specifies a constitutive tensor/frequency response. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s('0') = ('thermal', 1, 2, 0)$ ($q \circ s = \mathrm{id}$ across `193` classes of `interaction_constitution:thermochemical_sign`); typed op anchor lift(s): `kappa` (`'0'` -> `('kappa', 0)`). |
| **Kernel Residual ($\ker(q; s)$)** | Kernel fiber $x - s(q(x)) \in \ker(q; s)$ ($U \in [0, 18]$ aliases, complementary reading `'-1'`); Retain the actual role occurrence, units, source domain, script/case and any context branch; conventional uses are alternatives, not interchangeable laws. |
| **Annihilator ($C \cdot E = 0$) & Closure** | On $\mathbb{F}_2^7$, the decoding map $\kappa(w)$ selectively annihilates all 7 single-bit error perturbations $e_1, \dots, e_7$ around each codeword center $c \in \ker(H)$ ($\lvert H(w; p)\rvert = 8, E = 120, U = 7, M(x) = 127, U/M = 7/127$); adjoining Observation 2 $\epsilon(w)$ closes all 128 words to singletons ($\lvert H(\Omega)\rvert = 1, U = 0$). \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (adjoin Obs 2 to set $U = 0$ + gauge anchor ($\lvert H(\Omega) \rvert \in [1, 14]$); aliases $U=18$, excluded $E=220$, $U+E=238$, forbidden joint pairs $\lvert N(R) \rvert = 5586$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Floor-step incidence $\kappa(m; u, h) = \lfloor(u+h-1)/m\rfloor$, `[7,4,3]` codeword weight spectrum, Kummer carry counts \| **Complementary**: Intra-block remainder $a_m(u,h) - 1$, single-bit error coset leader $\epsilon(w) = w \oplus \kappa(w)$ \| `python3 methodologies/implicative_math_engine.py --lookup "GR-kappa"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 04 · Numerals & Codes](00_NUMERALS_AND_CODES_ATLAS.md)** ($\mathcal{E}_{\mathrm{code}}$ — Positional Carry Towers, `(7,10)` Reptends, `[7,4,3]`/`[8,4,4]` Parity Codes & $GF(q)$; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x19` SIGNAL `Ι` (bits `{0:WHERE, 3:WHO, 4:WHICH}`) $\leftrightarrow$ `0x66` SOURCE `'f'` / `Φ` (bits `{1:WHAT, 2:WHEN, 5:HOW, 6:WHY}`), 7-bit complement shell `PHENOMENON / SIGNAL` (`0x19 = Ι`, shared `[7,3,3]` core) $\leftrightarrow$ `INTENTION / SOURCE` (`'f' = 0x66`, shared `[7,3,3]` core); co-hosted field peers: [`LAT-F`](LAT_F_DOSSIER.md), [`LAT-G`](LAT_G_DOSSIER.md), [`LAT-W`](LAT_W_DOSSIER.md), [`GR-epsilon`](GR_05_EPSILON_DOSSIER.md), [`GR-psi`](GR_23_PSI_DOSSIER.md))
- **Family & Kind**: `kappa` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `κ` (`U+03BA` = 954, 7-bit `0x3A`), `Κ` (`U+039A` = 922, 7-bit `0x1A`), technical variant branch [`VAR-kappa`](../05_NOTATION/VAR_TECHNICAL_BRANCHES_DOSSIER.md) `ϰ` (`U+03F0` = 1008)
- **Case & Bitwise Arithmetic**: `ord('κ') - ord('Κ') = 954 - 922 = 32`, `ord('κ') ^ ord('Κ') = 32` (`0x20`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 954 = 128*7 + (42 ^ 16)` (`low7 = 0x3A = 0b0111010`, `syndrome = 5`, `codeword = 0x2A`, `coset_leader = 0x10`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x3A = 0x45` (`69` = `'E'`, `0b1000101`, `cw = 0x55`, `syn = 5`, `leader = 0x10`; `58 + 69 = 127`, bit weight `4 + 3 = 7`)
- **Systems Role**: Projects 7-bit words onto their nearest [7,4,3] codeword center kappa(w) = w ^ epsilon(w) while counting modular floor wraps kappa_m(u, h) and thermal transport.
- **Constant & SI Bindings**: None directly bound in the coupled-constant or SI serialization tables.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: In `greek_operation_rows('kappa')` ($|K|=128$ 7-bit words $w \in \{0..127\}$), the nearest `[7,4,3]` codeword center $\kappa(w) = w \oplus \epsilon(w) \in \ker(H)$ (Observation 1) arises by XOR-cancelling the single-bit syndrome leader $\epsilon(w)$ (Observation 2, held by [`GR-epsilon`](GR_05_EPSILON_DOSSIER.md)). And in arithmetic incidence, $\kappa(m; u, h) = \lfloor(u+h-1)/m\rfloor$ is produced by stripping the attained address $a_m(u,h)$.
- **Co-Present Coordinates Across the Shared Scene**: Because $\kappa(w)$ maps each of the 16 Hamming spheres of radius 1 onto its center codeword ($|H(w; p)| = 8$), the discarded displacement $\epsilon(w) = w \oplus \kappa(w)$ (Observation 2) is the exact 8-state coset leader coordinate of [`GR-epsilon`](GR_05_EPSILON_DOSSIER.md).
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x3A = 0x45` (`'E'`) satisfies `58 + 69 = 127` with bit weight `4 + 3 = 7`.
  - **Greek Unicode `Ο/Π` Block-Seam Duality (`GR-kappa`)**: For `'κ' / 'Κ'` (`U+03BA / U+039A`, decimal 954 and 922) on the pre-seam half `α..ο` (`U+0391..U+03BF`), bit 5 (`0x20`) of uppercase `'Κ'` (`0b1110011010`) is `0` (`922 & 32 = 0`), so `ord('κ') - ord('Κ') = ord('κ') ^ ord('Κ') = 32` (`0x20`) with zero carry (`2 * (922 & 32) = 0`) — whereas starting at `π / Π` (`U+03C0 / U+03A0`, shifted across the block where `U+03A2` was reserved for final `ς`), `lower - upper = 32` still holds while **`lower ^ upper = 96` (`0x60`)** because adding `32` carries from bit 5 into bit 6. Paired typed Greek operation(s): `kappa` (Regime G2 (`|N(R)| = 0, U > 0, |H(Omega)| = 1`), $\lvert K_{\mathrm{op}}\rvert=128$, $\lvert N(R)\rvert=0$).
  - **Selective-Null Matrix ($C \cdot E = 0$)**: On $\mathbb{F}_2^7$, the decoding map $\kappa(w)$ selectively annihilates all 7 single-bit error perturbations $e_1, \dots, e_7$ around each codeword center $c \in \ker(H)$ ($|H(w; p)| = 8, E = 120, U = 7, M(x) = 127, U/M = 7/127$); adjoining Observation 2 $\epsilon(w)$ closes all 128 words to singletons ($|H(\Omega)| = 1, U = 0$).

### Scientific Natures, Case Considerations & Common `LingCode` (`κ / Κ`)

- **Uppercase Scientific & Structural Nature**: Uppercase Kappa `Κ` (`U+039A`, `G_U = 0x1A`): Latin `'K'` homograph counterpart.
- **Lowercase Scientific & Local Nature**: Lowercase kappa `κ` (`U+03BA`, `G_U = 0x3A = ':'`, co-hosted with [`VAR-kappa`](../05_NOTATION/VAR_TECHNICAL_BRANCHES_DOSSIER.md) `ϰ` `U+03F0`): `[7,4,3]` nearest-codeword projector $\kappa(w) = w \oplus \epsilon(w)$, section carry cocycle $\kappa(a,b)$, curvature $\kappa = 1/R$, thermal conductivity $\kappa$, and Marcus transmission $\kappa_{\mathrm{ET}}$.
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](../07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: Pre-seam `XOR = 0x20`; in the shifted 7-bit character chart, `G_U(κ) = 0x3A = ':'` is an exact `d=0` codeword (`CONTEXT`), pairing scene-type colon `:` directly with codeword projection $\kappa$, while [`VAR-kappa`](../05_NOTATION/VAR_TECHNICAL_BRANCHES_DOSSIER.md) (`ϰ`) separates susceptibility.
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 04 · Numerals & Codes](00_NUMERALS_AND_CODES_ATLAS.md)**; equation scene(s): `interaction_constitution:thermochemical_sign` ([Field 08 · Physics](../08_PHYSICS/00_PHYSICS_ATLAS.md)); typed operation(s): `kappa` ([Field 04 · Numerals & Codes](00_NUMERALS_AND_CODES_ATLAS.md)).

## 4. Typed Greek Operation Witness & Null-Place Regime (`kappa`)

- **Null-Place Regime (`kappa`)**: **Regime G2 (`|N(R)| = 0, U > 0, |H(Omega)| = 1`) — Exact Orthogonal Direct-Product Split (`epsilon`, `kappa` on `F_2^7`)**. Zero joint pairs are forbidden (`|N(R)| = 0` on `8 x 16 = 128` words): `[7,4,3]` syndrome leader `epsilon(w)` (`|H| = 16`) and codeword center `kappa(w)` (`|H| = 8`) factor `F_2^7` into an exact Cartesian product `w = epsilon(w) ^ kappa(w)`.
- **Exact Mathematical Action (`|K(op)| = 128`)**: On Tagged $7$-bit words $(\text{'kappa'}, w)$ for $w \in \mathbb{F}_2^7 = \{0..127\}$ ($\lvert K_{\mathrm{op}}\rvert = 128$), Observation 1 evaluates Nearest `[7,4,3]` Hamming codeword center $\kappa(w) = w \oplus \epsilon(w) \in \ker H$ ($\lvert H(p)\rvert \in [8, 8]$, $U \in [7, 7]$) and Observation 2 evaluates Single-bit syndrome coset leader $\epsilon(w) \in \{0, 1, 2, 4, 8, 16, 32, 64\}$ ($\lvert H(f)\rvert \in [16, 16]$, joint horizon $\lvert H(\Omega)\rvert \in [1, 1]$, zero forbidden joint pairs ($\lvert N(R)\rvert = 0$, exact direct product $16 \times 8 = 128$)). Projects each radius-$1$ Hamming sphere of $1 + 7 = 8$ words onto its codeword center ($\lvert H(p)\rvert = 8, U = 7$) while Observation 2 retains the error leader $\epsilon(w)$, yielding an orthogonal $16 \times 8 = 128$ direct-product decomposition with **$\lvert N(R)\rvert = 0$** forbidden pairs ($\lvert H(\Omega)\rvert = 1$).

| Operation Input ($x \in K_{\mathrm{op}}$) | Primary Reading (Obs 1) | Complementary Reading (Obs 2) | Classification |
|---|---|---|---|
| `('kappa', 0)` | `0` | `0` | **Reference State** ($x \in H(\Omega; x)$) |
| `('kappa', 1)` | `0` | `1` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, distinct Obs 2) |
| `('kappa', 3)` | `7` | `4` | **Excluded State** ($y \in K_{\mathrm{op}} \setminus H(x; p)$: ruled out by Obs 1) |
| `('kappa', 9)` | `25` | `16` | **Excluded State** ($y \in K_{\mathrm{op}} \setminus H(x; p)$: ruled out by Obs 1) |

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:thermochemical_sign`, $|K| = 244$)**: Evaluating Observation 1 at anchor `('thermal', 1, 2, 0)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 24 - 6 = 18$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 220$ states ($M(x) = 238$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -196$ across $[-242, -196]$):

$$U(x; a) + E(x; a) = 18 + 220 = 238 = M(x), \qquad \frac{18}{238} + \frac{220}{238} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype V (`max |H(Omega)| > 1`) — Intrinsic Gauge / Symmetry Nullspace Surviving Joint Observation**: At anchor `('thermal', 1, 2, 0)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(6, 18, 12, 208)` (summing to `|K| = 244`) exhibits `U_min = 0 < U_max = 18` (mixed regular/singular rank-drop seam across `K`); `|H(Omega)| in [1, 14]` (surviving internal gauge/symmetry nullspace). Equilibrium loci `fwd = bwd` collapse net reaction rate to zero across `14` temperature/concentration scales (`|H(Omega)| in [1, 14]`), whereas off-equilibrium states satisfy strict dissipation `(fwd - bwd)*ln(fwd/bwd) > 0`. Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`).
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: Neither observation alone determines the other; only their joint intersection $H(x; \{0\}) \cap H(x; \{1\})$ closes ambiguity. Out of `5790` marginal output combinations, only `204` occur on valid states, leaving **`|N(R)| = 5586` impossible joint pairs** (for instance `(0, (0, 0)), (0, (-1, 1))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:thermochemical_sign` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 5586$ inadmissible `(Obs 1, Obs 2)` pairs (`5790 - 204 = 5586`). Minimal cross-boundary interaction requires `5` observation bit(s) ($U \in [0, 18]$) **first**, followed **next** by `4` external reference-pin bit(s) ($\lceil \log_2(14) \rceil = 4$) to select a unique representative inside the surviving symmetry fiber $\lvert H(\Omega)\rvert \in [1, 14]$.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:thermochemical_sign` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:thermochemical_sign`, Observation 1 fiber size reaches `|H(p)| <= 24` (with `U(x; a) = 18` here and `U <= 18` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates observation aliasing (`U = 0`), leaving an intrinsic symmetry/scale fiber `|H(Omega)|` in `[1, 14]` that requires a separate reference/gauge pin to select a single point.
- **Additional Domain Note**: Script-and-case scope guard for `GR-kappa` (`'κ'` `U+03BA` vs. `'Κ'` `U+039A`): uppercase and lowercase Greek symbols carry distinct mathematical arities across `interaction_constitution:thermochemical_sign` and must not be folded without an explicit `case_return` quotient. Parent `GR-kappa` also links to [`VAR-kappa`](../05_NOTATION/VAR_TECHNICAL_BRANCHES_DOSSIER.md) (`'ϰ'`, `U+03F0`), where naive Unicode `NFKC` folding (`U+03F0 -> U+03BA`) inflates the case-folded family fiber from `1` to `3` (`{'Κ', 'κ', 'ϰ'}`).
- **Verified Equation Domains**:
  - **`interaction_constitution:thermochemical_sign`** (`|K| = 244`, distinct outputs `|I(p)| x |I(f)| = 193 x 30 = 5790`, `|A(R)| = 204` attained pairs, impossible joint pairs `|N(R)| = 5586`): `|H(p)| in [1, 24]`, `|H(f)| in [1, 18]`, `|H(Omega)| in [1, 14]`, `U in [0, 18]`, `M(x) in [230, 243]`, `D in [-242, -196]`. Anchor `('thermal', 1, 2, 0)` -> Obs 1 = `0`, Obs 2 = `-1` (`|H(p)| = 24`, `E = 220`, `|H(Omega)| = 6`, `U = 18`, `M(x) = 238`, `D = -196`).
  - **Typed Greek Operation `greek_operation_rows('kappa')`** (`|K(op)| = 128`, distinct outputs `|I(p)| x |I(f)| = 16 x 8 = 128`, `|A(R)| = 128` attained pairs, impossible joint pairs `|N(R)| = 0`): `|H(p)| in [8, 8]`, `|H(f)| in [16, 16]`, `|H(Omega)| in [1, 1]`, `U in [7, 7]`, `M(x) in [127, 127]`, `D in [-112, -112]`. Sample `('kappa', 0)` -> Obs 1 = `0`, Obs 2 = `0`.

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`GR-kappa`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 220` excluded (distinct from 7-bit complement `0x7F ^ 0x3A = 0x45` = `'E'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 18` unresolved (`U in [0, 18]`, `U + E = 238 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 5586$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Obs 2 resolves `U -> 0`, leaving **Internal Gauge Nullspace** $\lvert H(\Omega)\rvert \in [1, 14]$ requiring an external datum pin |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 244 \hookrightarrow K'$; 12-bit vector `0xA7A` (`128/4096` closures, key `A1_PRINTABLE_MIRROR`, `A5_MAJORITY_EXCLUDED`, `A9_CODEWORD_743_UNION`, `A11_STAIRCASE_OR_SLICE_INVARIANT`; attribute `A0_SINGLETON_JOINT` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 6. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 04 · Numerals & Codes](00_NUMERALS_AND_CODES_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`LAT-K`](../01_RELATIONS/LAT_K_DOSSIER.md) (`k/K`, algebraic kernel & Boltzmann coupling)
- **Companion Operations**: Hamming Code Projection, Floor Incidence, Algebraic Kernel ([Operator Symbology Atlas](../../OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md)); typed Greek operations: `kappa`
- **Primary Integer & Combinatorial Invariants**: Floor-step incidence $\kappa(m; u, h) = \lfloor(u+h-1)/m\rfloor$, `[7,4,3]` codeword weight spectrum, Kummer carry counts
- **Complementary & Kernel Invariants**: Intra-block remainder $a_m(u,h) - 1$, single-bit error coset leader $\epsilon(w) = w \oplus \kappa(w)$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('thermal', 1, 2, 0)` in `interaction_constitution:thermochemical_sign` ($|K| = 244$, $|H(\Omega)| = 6$), Observation 1 matches $|H(p)| = 24$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:thermochemical_sign`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`GR-kappa`)**: What observable $O(\text{role}; x)$ and variation law does `GR-kappa` evaluate on `interaction_constitution:thermochemical_sign`, and how does its 7-bit mirror `0x7F ^ 0x3A` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 24 - 6 = 18$ and $E(x; a) = |K| - |H(p)| = 244 - 24 = 220$, with $18 + 220 = 238 = M(x)$ (`18/238 + 220/238 = 1`). An internal gauge fiber $|H(\Omega)| = 6 > 1$ survives joint observation.
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 5790$ marginal grid combinations, $|A(R)| = 204$ occur, leaving **$|N(R)| = 5586$** impossible joint output pairs.
- **Answer 3**: `GR-kappa` evaluates `O(kappa; w) = w ^ epsilon(w) in ker(H) (nearest [7,4,3] Hamming codeword center)` with variation law `Annihilates all 7 single-bit errors e_1..e_7 around each codeword (|H(p)| = 8, U = 7, |N(R)| = 0)`. Its 7-bit ASCII mirror is `0x7F ^ 0x3A = 0x45` (`69` = `'E'`, `58 + 69 = 127`, bit weight `4 + 3 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 220`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [GR-05 (ε/Ε)](GR_05_EPSILON_DOSSIER.md) · **[Field 04 · Numerals & Codes](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [GR-23 (ψ/Ψ)](GR_23_PSI_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
