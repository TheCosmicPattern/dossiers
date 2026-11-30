# `GR-epsilon` (`ε / Ε`) — Syndrome Coset Leader, Vacuum Permittivity & Section Error

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 04 · Numerals & Codes](README.md)** · ← [LAT-W (w/W)](LAT_W_DOSSIER.md) \| [GR-10 (κ/Κ)](GR_10_KAPPA_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`GR-epsilon`)**: Extracts the minimum-weight `[7,4,3]` syndrome error leader `epsilon(w) = w ^ kappa(w)` across all 128 bytes (`dependent_constants`), separating local single-bit perturbation from valid codewords.
- **7-Bit Complement & Parity Geometry**: `0x35` ('5') $\oplus \mathtt{0x7F} = \mathtt{0x4A}$ ('J'; `53 + 74 = 127`, bit-weights `4 + 3 = 7`) — distinct from carrier exclusion ($E = 8$).
- **Concrete Picture (`GR-epsilon` on `dependent constants`)**: Every 7-bit word `w in {0..127}` splits into a nearest `[7,4,3]` codeword `kappa(w)` (`16` choices) XORed with a single-bit error leader `epsilon(w)` (`8` choices: `0` or bit `0..6`), forming an exact `8 x 16 = 128` grid with zero forbidden pairs (`|N(R)| = 0`).

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`GR-epsilon`** | Assigns Greek `epsilon` across domains without tracking its Unicode case-bit seam; fixes wave speed `c` alone without resolving how `(alpha, h, e)` partition vacuum impedance. | Resolves `1/c^2 = mu0*eps0` impedance fibers via `(alpha, mu0, eps0)` (`U -> 0`); implements single-cycle syndrome decoding (`w = kappa(w) ^ epsilon(w)`) for single-error-correcting, double-error-detecting (SECDED) memory controllers. |

- **Minimal Executable Witness (`interaction_constitution:dependent_constants`, $|K| = 16$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `(1/137, 1, 1, 1)` retains $|H(p)| = 8$ compatible candidates (`1` reference state + **$U = 7$ unresolved aliases**) and leaves **$E = 8$ excluded states** ($U + E = 7 + 8 = 15 = M(x)$), with **$|N(R)| = 16$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 7$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "GR-epsilon"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `(1/137, 1, 1, 1)` | `1` | `(1/137, 2/137, 137/2)` | **Reference State** ($x \in H(\Omega; x)$) |
| `(1/137, 1, 2, 1)` | `1` | `(1/137, 1/274, 274)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `(1/137, 1, 1, 2)` | `1/4` | `(1/137, 1/137, 137/4)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`GR-epsilon`) |
|---|---|
| **Identifier & Notation** | `GR-epsilon` (ε / Ε) — **Syndrome Coset Leader, Vacuum Permittivity & Section Error** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x35` (`53`, `0b0110101`, 4-bit codeword `1111`) $\leftrightarrow$ `0x4A` (`74` = `'J'`; `53 + 74 = 127`, bit weight `4 + 3 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:dependent_constants` ($\lvert K \rvert = 16$, $\lvert H(p) \rvert \in [8, 8]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `(1/137, 1, 1, 1)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `w in F_2^7 (\|K(op)\| = 128) & (alpha, h, e, c) in dependent_constants (\|K\| = 16)` \| **Evaluation**: `O(epsilon; w) = 0 if H*w == 0 else 2^(syn(w)-1) ([7,4,3] minimum-weight coset leader)` \| **Difference**: `epsilon(w ^ c) = epsilon(w) for all 16 codewords c in ker(H); \|N(R)\| = 0 on 8 x 16 = 128` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:dependent_constants` into `2` primary classes ($\lvert H(p)\rvert \in [8, 8]$); typed Greek op(s): `epsilon` ($\lvert K_{\mathrm{op}}\rvert=128$). A residual ε is source-relative; ε0 is the vacuum calibration and ε_material(ω) is a constitutive response. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s('1') = (1/137, 1, 1, 1)$ ($q \circ s = \mathrm{id}$ across `2` classes of `interaction_constitution:dependent_constants`); typed op anchor lift(s): `epsilon` (`'0'` -> `('epsilon', 0)`). |
| **Kernel Residual ($\ker(q; s)$)** | Kernel fiber $x - s(q(x)) \in \ker(q; s)$ ($U \in [7, 7]$ aliases, complementary reading `(1/137, 2/137, 137/2)`); Retain the actual role occurrence, units, source domain, script/case and any context branch; conventional uses are alternatives, not interchangeable laws. |
| **Annihilator ($C \cdot E = 0$) & Closure** | On $\mathbb{F}_2^7$, the syndrome-leader map $\epsilon(w)$ annihilates shifts in the entire 16-element `[7,4,3]` codeword subgroup $B_{\ker H} = \ker(H)$ ($\epsilon(w \oplus c) = \epsilon(w)$ for all $c \in \ker H$, so $\lvert H(w; p)\rvert = 16, E = 112, U = 15, M(x) = 127$); adjoining the complementary anchor $\kappa(w) \in \ker H$ (Observation 2) closes all 128 words to singletons ($\lvert H(\Omega)\rvert = 1, U = 0$). \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=7$, excluded $E=8$, $U+E=15$, forbidden joint pairs $\lvert N(R) \rvert = 16$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: `[7,4,3]` Hamming coset-leader weight distribution, dyadic powers $2^s$, vacuum permittivity $\varepsilon_0$ \| **Complementary**: Codeword centers $\kappa(w) = w \oplus \epsilon(w) \in \ker H$ where $\epsilon(w) = 0$ \| `python3 methodologies/implicative_math_engine.py --lookup "GR-epsilon"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 04 · Numerals & Codes](00_NUMERALS_AND_CODES_ATLAS.md)** ($\mathcal{E}_{\mathrm{code}}$ — Positional Carry Towers, `(7,10)` Reptends, `[7,4,3]`/`[8,4,4]` Parity Codes & $GF(q)$; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x19` SIGNAL `Ι` (bits `{0:WHERE, 3:WHO, 4:WHICH}`) $\leftrightarrow$ `0x66` SOURCE `'f'` / `Φ` (bits `{1:WHAT, 2:WHEN, 5:HOW, 6:WHY}`), 7-bit complement shell `PHENOMENON / SIGNAL` (`0x19 = Ι`, shared `[7,3,3]` core) $\leftrightarrow$ `INTENTION / SOURCE` (`'f' = 0x66`, shared `[7,3,3]` core); co-hosted field peers: [`LAT-F`](LAT_F_DOSSIER.md), [`LAT-G`](LAT_G_DOSSIER.md), [`LAT-W`](LAT_W_DOSSIER.md), [`GR-kappa`](GR_10_KAPPA_DOSSIER.md), [`GR-psi`](GR_23_PSI_DOSSIER.md))
- **Family & Kind**: `epsilon` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `ε` (`U+03B5` = 949, 7-bit `0x35`), `Ε` (`U+0395` = 917, 7-bit `0x15`), technical variant branch [`VAR-epsilon`](../05_NOTATION/VAR_TECHNICAL_BRANCHES_DOSSIER.md) `ϵ` (`U+03F5` = 1013)
- **Case & Bitwise Arithmetic**: `ord('ε') - ord('Ε') = 949 - 917 = 32`, `ord('ε') ^ ord('Ε') = 32` (`0x20`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 949 = 128*7 + (52 ^ 1)` (`low7 = 0x35 = 0b0110101`, `syndrome = 1`, `codeword = 0x34`, `coset_leader = 0x01`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x35 = 0x4A` (`74` = `'J'`, `0b1001010`, `cw = 0x4B`, `syn = 1`, `leader = 0x01`; `53 + 74 = 127`, bit weight `4 + 3 = 7`)
- **Systems Role**: Extracts the minimum-weight [7,4,3] error coset leader epsilon(w) transverse to the 16 codeword centers while binding vacuum permittivity eps_0 in coupled wave impedance.
- **Constant & SI Bindings**: Coupled-constant slots: `epsilon`; Physical constant serializations: `eps0=8.8541878188e-12 F m^-1 (est)`.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: In `greek_operation_rows('epsilon')` ($|K|=128$ 7-bit words $w \in \{0..127\}$), the minimum-weight coset leader $\epsilon(w) = 0$ (if $s(w)=0$) or $2^{s(w)-1}$ (if $s(w) > 0$) (Observation 1) is determined by the exact parity-check failure $s(w) = H w^T \in \{0..7\}$ of the `[7,4,3]` codeword lattice. What the codeword kernel $\ker(H)$ rejects as a single-bit displacement becomes the exact output of $\epsilon$.
- **Co-Present Coordinates Across the Shared Scene**: Every 7-bit word decomposes uniquely as $w = \epsilon(w) \oplus \kappa(w)$: what $\epsilon(w)$ discards (Observation 2) is the nearest codeword center $\kappa(w)$ ([`GR-kappa`](GR_10_KAPPA_DOSSIER.md)), and $\kappa$'s Observation 1 is $\epsilon$'s Observation 2. In infinite-Fock thermal quantum error correction (`boson_fermion_stabilizer_and_symplectic_pauli.py`), geometric bosonic odd-occupancy marginals equal Bernoulli fermionic marginals $\Pr_B(n_i \equiv 1 \pmod 2) = q_i/(1 + q_i) = \Pr_F(\varepsilon_i = 1)$, making infinite-cutoff bosonic stabilizer syndromes identical to finite fermionic syndromes in $O(2^r n)$.
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x35 = 0x4A` (`'J'`) satisfies `53 + 74 = 127` with bit weight `4 + 3 = 7`.
  - **Greek Unicode `Ο/Π` Block-Seam Duality (`GR-epsilon`)**: For `'ε' / 'Ε'` (`U+03B5 / U+0395`, decimal 949 and 917) on the pre-seam half `α..ο` (`U+0391..U+03BF`), bit 5 (`0x20`) of uppercase `'Ε'` (`0b1110010101`) is `0` (`917 & 32 = 0`), so `ord('ε') - ord('Ε') = ord('ε') ^ ord('Ε') = 32` (`0x20`) with zero carry (`2 * (917 & 32) = 0`) — whereas starting at `π / Π` (`U+03C0 / U+03A0`, shifted across the block where `U+03A2` was reserved for final `ς`), `lower - upper = 32` still holds while **`lower ^ upper = 96` (`0x60`)** because adding `32` carries from bit 5 into bit 6. Paired typed Greek operation(s): `epsilon` (Regime G2 (`|N(R)| = 0, U > 0, |H(Omega)| = 1`), $\lvert K_{\mathrm{op}}\rvert=128$, $\lvert N(R)\rvert=0$).
  - **Selective-Null Matrix ($C \cdot E = 0$)**: On $\mathbb{F}_2^7$, the syndrome-leader map $\epsilon(w)$ annihilates shifts in the entire 16-element `[7,4,3]` codeword subgroup $B_{\ker H} = \ker(H)$ ($\epsilon(w \oplus c) = \epsilon(w)$ for all $c \in \ker H$, so $|H(w; p)| = 16, E = 112, U = 15, M(x) = 127$); adjoining the complementary anchor $\kappa(w) \in \ker H$ (Observation 2) closes all 128 words to singletons ($|H(\Omega)| = 1, U = 0$).

### Scientific Natures, Case Considerations & Common `LingCode` (`ε / Ε`)

- **Uppercase Scientific & Structural Nature**: Uppercase Epsilon `Ε` (`U+0395`, `G_U = 0x15`): classical energy/expectation header and Latin `'E'` homograph counterpart.
- **Lowercase Scientific & Local Nature**: Lowercase epsilon `ε` (`U+03B5`, `G_U = 0x35 = '5'`, co-hosted with lunate [`VAR-epsilon`](../05_NOTATION/VAR_TECHNICAL_BRANCHES_DOSSIER.md) `ϵ` `U+03F5`): vacuum permittivity $\varepsilon_0$, analytic bound $\varepsilon > 0$, strain tensor $\varepsilon_{ij}$, and `[7,4,3]` syndrome coset leader $\epsilon(w)$.
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](../07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: Pre-seam `XOR = 0x20`; parent of [`VAR-epsilon`](../05_NOTATION/VAR_TECHNICAL_BRANCHES_DOSSIER.md) (`ϵ` `U+03F5`, TeX `\epsilon` vs. `\varepsilon`), where naive `NFKC` + `casefold()` collapses `{Ε, ε, ϵ}` (`|H|: 1 -> 3`), erasing discrete coset-leader vs. continuous permittivity separation.
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 04 · Numerals & Codes](00_NUMERALS_AND_CODES_ATLAS.md)**; equation scene(s): `interaction_constitution:dependent_constants` ([Field 08 · Physics](../08_PHYSICS/00_PHYSICS_ATLAS.md)); typed operation(s): `epsilon` ([Field 04 · Numerals & Codes](00_NUMERALS_AND_CODES_ATLAS.md)).

## 4. Typed Greek Operation Witness & Null-Place Regime (`epsilon`)

- **Null-Place Regime (`epsilon`)**: **Regime G2 (`|N(R)| = 0, U > 0, |H(Omega)| = 1`) — Exact Orthogonal Direct-Product Split (`epsilon`, `kappa` on `F_2^7`)**. Zero joint pairs are forbidden (`|N(R)| = 0` on `8 x 16 = 128` words): `[7,4,3]` syndrome leader `epsilon(w)` (`|H| = 16`) and codeword center `kappa(w)` (`|H| = 8`) factor `F_2^7` into an exact Cartesian product `w = epsilon(w) ^ kappa(w)`.
- **Exact Mathematical Action (`|K(op)| = 128`)**: On Tagged $7$-bit words $(\text{'epsilon'}, w)$ for $w \in \mathbb{F}_2^7 = \{0..127\}$ ($\lvert K_{\mathrm{op}}\rvert = 128$), Observation 1 evaluates Minimum-weight `[7,4,3]` syndrome coset leader $\epsilon(w) \in \{0, 1, 2, 4, 8, 16, 32, 64\}$ ($\lvert H(p)\rvert \in [16, 16]$, $U \in [15, 15]$) and Observation 2 evaluates Nearest `[7,4,3]` codeword center $\kappa(w) = w \oplus \epsilon(w) \in \ker H$ ($\lvert H(f)\rvert \in [8, 8]$, joint horizon $\lvert H(\Omega)\rvert \in [1, 1]$, zero forbidden joint pairs ($\lvert N(R)\rvert = 0$, exact direct product $8 \times 16 = 128$)). Partitions $\mathbb{F}_2^7$ into $8$ syndrome cosets of size $16$ ($\lvert H(p)\rvert = 16, U = 15$) transverse to the $16$ codeword balls of size $8$, factoring $\mathbb{F}_2^7$ into an exact $8 \times 16 = 128$ Cartesian product with **zero forbidden joint pairs** ($\lvert N(R)\rvert = 0, \lvert H(\Omega)\rvert = 1$).

| Operation Input ($x \in K_{\mathrm{op}}$) | Primary Reading (Obs 1) | Complementary Reading (Obs 2) | Classification |
|---|---|---|---|
| `('epsilon', 0)` | `0` | `0` | **Reference State** ($x \in H(\Omega; x)$) |
| `('epsilon', 7)` | `0` | `7` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, distinct Obs 2) |
| `('epsilon', 1)` | `1` | `0` | **Excluded State** ($y \in K_{\mathrm{op}} \setminus H(x; p)$: ruled out by Obs 1) |
| `('epsilon', 2)` | `2` | `0` | **Excluded State** ($y \in K_{\mathrm{op}} \setminus H(x; p)$: ruled out by Obs 1) |

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:dependent_constants`, $|K| = 16$)**: Evaluating Observation 1 at anchor `(1/137, 1, 1, 1)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 8 - 1 = 7$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 8$ states ($M(x) = 15$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = 0$ across $[0, 0]$):

$$U(x; a) + E(x; a) = 7 + 8 = 15 = M(x), \qquad \frac{7}{15} + \frac{8}{15} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype III (`U_min > 0, |H(Omega)| = 1`) — Uniform Positive-Alias Fiber Bundle (No Singular Rank Seam)**: At anchor `(1/137, 1, 1, 1)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 7, 0, 8)` (summing to `|K| = 16`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor). Wave-speed product `mu0 * eps0 = 1/c^2` cancels the coupling factor `2*alpha*h/e^2` uniformly across every state (`U = 7` everywhere, regular 8-element fiber bundle), closing to singletons (`|H(Omega)| = 1`) when `(alpha, mu0, eps0)` are read. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `32` marginal output combinations, only `16` occur on valid states, leaving **`|N(R)| = 16` impossible joint pairs** (for instance `(1, (1/137, 1/137, 137/4)), (1, (1/137, 1/548, 137))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:dependent_constants` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 16$ inadmissible `(Obs 1, Obs 2)` pairs (`32 - 16 = 16`). Minimal cross-boundary interaction requires `3` bit(s) from Observation 2 ($\lceil \log_2(8) \rceil = 3$ across $U \in [7, 7]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:dependent_constants` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:dependent_constants`, Observation 1 fiber size reaches `|H(p)| <= 8` (with `U(x; a) = 7` here and `U <= 7` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:dependent_constants`).
- **Additional Domain Note**: Script-and-case scope guard for `GR-epsilon` (`'ε'` `U+03B5` vs. `'Ε'` `U+0395`): uppercase and lowercase Greek symbols carry distinct mathematical arities across `interaction_constitution:dependent_constants` and must not be folded without an explicit `case_return` quotient. Parent `GR-epsilon` also links to [`VAR-epsilon`](../05_NOTATION/VAR_TECHNICAL_BRANCHES_DOSSIER.md) (`'ϵ'`, `U+03F5`), where naive Unicode `NFKC` folding (`U+03F5 -> U+03B5`) inflates the case-folded family fiber from `1` to `3` (`{'Ε', 'ε', 'ϵ'}`).
- **Verified Equation Domains**:
  - **`interaction_constitution:dependent_constants`** (`|K| = 16`, distinct outputs `|I(p)| x |I(f)| = 2 x 16 = 32`, `|A(R)| = 16` attained pairs, impossible joint pairs `|N(R)| = 16`): `|H(p)| in [8, 8]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [7, 7]`, `M(x) in [15, 15]`, `D in [0, 0]`. Anchor `(1/137, 1, 1, 1)` -> Obs 1 = `1`, Obs 2 = `(1/137, 2/137, 137/2)` (`|H(p)| = 8`, `E = 8`, `|H(Omega)| = 1`, `U = 7`, `M(x) = 15`, `D = 0`).
  - **Typed Greek Operation `greek_operation_rows('epsilon')`** (`|K(op)| = 128`, distinct outputs `|I(p)| x |I(f)| = 8 x 16 = 128`, `|A(R)| = 128` attained pairs, impossible joint pairs `|N(R)| = 0`): `|H(p)| in [16, 16]`, `|H(f)| in [8, 8]`, `|H(Omega)| in [1, 1]`, `U in [15, 15]`, `M(x) in [127, 127]`, `D in [-96, -96]`. Sample `('epsilon', 0)` -> Obs 1 = `0`, Obs 2 = `0`.

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`GR-epsilon`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 8` excluded (distinct from 7-bit complement `0x7F ^ 0x35 = 0x4A` = `'J'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 7` unresolved (`U in [7, 7]`, `U + E = 15 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 16$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 16 \hookrightarrow K'$; 12-bit vector `0x153` (`32/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A6_HAS_FORBIDDEN_JOINT_PAIRS`, `A8_OBS2_DETERMINES_OBS1`; attribute `A2_EVEN_PARITY_INDEX` is `0` here and `1` at [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](../../CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md)) |

## 6. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 04 · Numerals & Codes](00_NUMERALS_AND_CODES_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`LAT-E`](../08_PHYSICS/LAT_E_DOSSIER.md) (`e/E`, excluded horizon & elementary charge)
- **Companion Operations**: Syndrome Leader, Section Error & Residual ([Operator Symbology Atlas](../../OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md)); typed Greek operations: `epsilon`
- **Primary Integer & Combinatorial Invariants**: `[7,4,3]` Hamming coset-leader weight distribution, dyadic powers $2^s$, vacuum permittivity $\varepsilon_0$
- **Complementary & Kernel Invariants**: Codeword centers $\kappa(w) = w \oplus \epsilon(w) \in \ker H$ where $\epsilon(w) = 0$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `(1/137, 1, 1, 1)` in `interaction_constitution:dependent_constants` ($|K| = 16$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 8$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:dependent_constants`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`GR-epsilon`)**: What observable $O(\text{role}; x)$ and variation law does `GR-epsilon` evaluate on `interaction_constitution:dependent_constants`, and how does its 7-bit mirror `0x7F ^ 0x35` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 8 - 1 = 7$ and $E(x; a) = |K| - |H(p)| = 16 - 8 = 8$, with $7 + 8 = 15 = M(x)$ (`7/15 + 8/15 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 32$ marginal grid combinations, $|A(R)| = 16$ occur, leaving **$|N(R)| = 16$** impossible joint output pairs.
- **Answer 3**: `GR-epsilon` evaluates `O(epsilon; w) = 0 if H*w == 0 else 2^(syn(w)-1) ([7,4,3] minimum-weight coset leader)` with variation law `epsilon(w ^ c) = epsilon(w) for all 16 codewords c in ker(H); |N(R)| = 0 on 8 x 16 = 128`. Its 7-bit ASCII mirror is `0x7F ^ 0x35 = 0x4A` (`74` = `'J'`, `53 + 74 = 127`, bit weight `4 + 3 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 8`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [LAT-W (w/W)](LAT_W_DOSSIER.md) · **[Field 04 · Numerals & Codes](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [GR-10 (κ/Κ)](GR_10_KAPPA_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
