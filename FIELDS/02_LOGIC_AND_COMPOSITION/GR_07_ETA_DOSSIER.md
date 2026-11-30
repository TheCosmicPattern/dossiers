# `GR-eta` (`η / Η`) — Two's-Complement Unit Negation, Sign Extension & Damping Efficiency

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 02 · Logic & Composition](README.md)** · ← [GR-04 (δ/Δ)](GR_04_DELTA_DOSSIER.md) \| [GR-09 (ι/Ι)](GR_09_IOTA_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`GR-eta`)**: Two's-complement negation `eta(x) = (((2^w - 1) ^ x) + 1) mod 2^w` differs from bitwise `sigma(x) = (2^w - 1) ^ x` by the exact least-bit seam carry `+1` (`passive_storage_balance`).
- **7-Bit Complement & Parity Geometry**: `0x37` ('7') $\oplus \mathtt{0x7F} = \mathtt{0x48}$ ('H'; `55 + 72 = 127`, bit-weights `5 + 2 = 7`) — distinct from carrier exclusion ($E = 17$).
- **Concrete Picture (`GR-eta` on `passive storage balance`)**: In binary hardware, two's-complement negation `(-x) mod 2^w` flips all `w` bits (`(2^w - 1) ^ x`) and adds unit carry `+1`; for `x = 0`, that `+1` overflows every width `w in {1..5}` back to `0`, hiding the register width `w` until the ones'-complement mask `2^w - 1` is inspected.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`GR-eta`** | Assigns Greek `eta` across domains without tracking its Unicode case-bit seam; groups states by equal energy shells `q^2 + p^2`, omitting phase-space angle and damping rate. | Pairs energy shells `(q^2+p^2)/2` with damped velocity `(p, -q-p)` (`U -> 0`); accounts for the least-significant `+1` carry and `-2^{w-1}` fixed-point asymmetry in fixed-width two's-complement integer accumulators. |

- **Minimal Executable Witness (`interaction_constitution:passive_storage_balance`, $|K| = 25$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `(-2, -1)` retains $|H(p)| = 8$ compatible candidates (`1` reference state + **$U = 7$ unresolved aliases**) and leaves **$E = 17$ excluded states** ($U + E = 7 + 17 = 24 = M(x)$), with **$|N(R)| = 125$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 7$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "GR-eta"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `(-2, -1)` | `5/2` | `((-1, 3), -1, -1)` | **Reference State** ($x \in H(\Omega; x)$) |
| `(-2, 1)` | `5/2` | `((1, 1), -1, 1)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `(-2, -2)` | `4` | `((-2, 4), -4, -2)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `(-2, 0)` | `2` | `((0, 2), 0, 0)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`GR-eta`) |
|---|---|
| **Identifier & Notation** | `GR-eta` (η / Η) — **Two's-Complement Unit Negation, Sign Extension & Damping Efficiency** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x37` (`55`, `0b0110111`, 4-bit codeword `0111`) $\leftrightarrow$ `0x48` (`72` = `'H'`; `55 + 72 = 127`, bit weight `5 + 2 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:passive_storage_balance` ($\lvert K \rvert = 25$, $\lvert H(p) \rvert \in [1, 8]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `(-2, -1)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(w, x) for 1 <= w <= 5, 0 <= x < 2^w (\|K(op)\| = 62) & (q, p) in passive_storage_balance` \| **Evaluation**: `O(Eta_unit; w, x) = (-x) mod 2^w = (((2^w - 1) ^ x) + 1) mod 2^w (two's-complement negation)` \| **Difference**: `At x = 0, (-0) mod 2^w = 0 merges all 5 register widths w in {1..5} (U = 4) until wall (2^w - 1) ^ x is read` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:passive_storage_balance` into `6` primary classes ($\lvert H(p)\rvert \in [1, 8]$); typed Greek op(s): `Eta_unit` ($\lvert K_{\mathrm{op}}\rvert=62$). Efficiencies require declared input/output energy flows; viscosity requires a measured constitutive law and regime. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s('5/2') = (-2, -1)$ ($q \circ s = \mathrm{id}$ across `6` classes of `interaction_constitution:passive_storage_balance`); typed op anchor lift(s): `Eta_unit` (`'0'` -> `(1, 0)`). |
| **Kernel Residual ($\ker(q; s)$)** | Kernel fiber $x - s(q(x)) \in \ker(q; s)$ ($U \in [0, 7]$ aliases, complementary reading `((-1, 3), -1, -1)`); Retain the actual role occurrence, units, source domain, script/case and any context branch; conventional uses are alternatives, not interchangeable laws. |
| **Annihilator ($C \cdot E = 0$) & Closure** | In `Eta_unit` ($\lvert K\rvert=62$), modular negation $(-x) \bmod 2^w$ selectively annihilates the width $w$ whenever $(-x) \bmod 2^w$ takes the same numerical value across different bit widths (e.g. $x=0$ gives $0$ at all 5 widths, $\lvert H\rvert=5, U=4, M(x)=61$); adjoining `((2^w - 1) ^ x, 1)` resolves $x = 0$ to singletons and exposes the exact sign-extension fibers $\lvert H(\Omega)\rvert \in [1, 5]$ across widths $w \in \{1..5\}$. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=7$, excluded $E=17$, $U+E=24$, forbidden joint pairs $\lvert N(R) \rvert = 125$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: 2-adic carry-propagation length $v_2(x)$ of $\sim x + 1$, modular negation $(-x) \bmod 2^w$, floor-quotient wraps \| **Complementary**: Ones'-complement wall reflection $\sim x = (2^w - 1) \oplus x$ prior to adding the $+1$ unit carry \| `python3 methodologies/implicative_math_engine.py --lookup "GR-eta"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 02 · Logic & Composition](00_LOGIC_AND_COMPOSITION_ATLAS.md)** ($\mathcal{E}_{\mathrm{log}}$ — Boolean Connectives, Overlap Pullbacks, Adjoint Modalities & Carrier-Relative Exclusion; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x2A` FRAME `'*'` (bits `{1:WHAT, 3:WHO, 5:HOW}`) $\leftrightarrow$ `0x55` LENS `'U'` (bits `{0:WHERE, 2:WHEN, 4:WHICH, 6:WHY}`), 7-bit complement shell `FRAME` (`'*' = 0x2A`, multiplicative/intersection frame) $\leftrightarrow$ `LENS` (`'U' = 0x55`, alternating parity mask `01010101`); co-hosted field peers: [`LAT-B`](LAT_B_DOSSIER.md), [`LAT-N`](LAT_N_DOSSIER.md), [`GR-gamma`](GR_03_GAMMA_DOSSIER.md), [`GR-delta`](GR_04_DELTA_DOSSIER.md), [`GR-iota`](GR_09_IOTA_DOSSIER.md))
- **Family & Kind**: `eta` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `η` (`U+03B7` = 951, 7-bit `0x37`), `Η` (`U+0397` = 919, 7-bit `0x17`)
- **Case & Bitwise Arithmetic**: `ord('η') - ord('Η') = 951 - 919 = 32`, `ord('η') ^ ord('Η') = 32` (`0x20`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 951 = 128*7 + (51 ^ 4)` (`low7 = 0x37 = 0b0110111`, `syndrome = 3`, `codeword = 0x33`, `coset_leader = 0x04`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x37 = 0x48` (`72` = `'H'`, `0b1001000`, `cw = 0x4C`, `syn = 3`, `leader = 0x04`; `55 + 72 = 127`, bit weight `5 + 2 = 7`)
- **Systems Role**: Combines bitwise ones'-complement with the unit carry +1 to form modular negation (-x) mod 2^w while exposing multi-width sign-extension fibers and passive dissipation.
- **Constant & SI Bindings**: None directly bound in the coupled-constant or SI serialization tables.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: In `greek_operation_rows('Eta_unit')` ($|K|=62$ pairs $(w, x)$ for $1 \le w \le 5, 0 \le x < 2^w$), the modular additive inverse $(-x) \bmod 2^w$ (Observation 1) arises by adding the **exact unit carry $+1$** to the bitwise ones'-complement `((2^w - 1) ^ x)` (Observation 2, held by [`GR-sigma`](../06_DESCRIPTION/GR_18_SIGMA_DOSSIER.md)): $(-x) \bmod 2^w = (((2^w - 1) \oplus x) + 1) \bmod 2^w$.
- **Co-Present Coordinates Across the Shared Scene**: At $x = 0$, $(-0) \bmod 2^w = 0$ across all 5 widths $w \in \{1..5\}$ ($|H((w,0); p)| = 5$), because the $+1$ unit carry overflows the all-ones wall $2^w - 1$; retaining Observation 2 `((2^w - 1) ^ x, 1)` recovers the exact width wall $2^w - 1$ at $x = 0$ ($|H(\Omega)| = 1$), while for nonzero negative residues $x = 2^w - k$ both $(-x) \bmod 2^w = k$ and $(2^w - 1) \oplus x = k - 1$ remain invariant under two's-complement sign extension ($|H(\Omega)| \in [1, 5]$).
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x37 = 0x48` (`'H'`) satisfies `55 + 72 = 127` with bit weight `5 + 2 = 7`.
  - **Greek Unicode `Ο/Π` Block-Seam Duality (`GR-eta`)**: For `'η' / 'Η'` (`U+03B7 / U+0397`, decimal 951 and 919) on the pre-seam half `α..ο` (`U+0391..U+03BF`), bit 5 (`0x20`) of uppercase `'Η'` (`0b1110010111`) is `0` (`919 & 32 = 0`), so `ord('η') - ord('Η') = ord('η') ^ ord('Η') = 32` (`0x20`) with zero carry (`2 * (919 & 32) = 0`) — whereas starting at `π / Π` (`U+03C0 / U+03A0`, shifted across the block where `U+03A2` was reserved for final `ς`), `lower - upper = 32` still holds while **`lower ^ upper = 96` (`0x60`)** because adding `32` carries from bit 5 into bit 6. Paired typed Greek operation(s): `Eta_unit` (Regime G4 (`max |H(Omega)| > 1`), $\lvert K_{\mathrm{op}}\rvert=62$, $\lvert N(R)\rvert=988$).
  - **Selective-Null Matrix ($C \cdot E = 0$)**: In `Eta_unit` ($|K|=62$), modular negation $(-x) \bmod 2^w$ selectively annihilates the width $w$ whenever $(-x) \bmod 2^w$ takes the same numerical value across different bit widths (e.g. $x=0$ gives $0$ at all 5 widths, $|H|=5, U=4, M(x)=61$); adjoining `((2^w - 1) ^ x, 1)` resolves $x = 0$ to singletons and exposes the exact sign-extension fibers $|H(\Omega)| \in [1, 5]$ across widths $w \in \{1..5\}$.

### Scientific Natures, Case Considerations & Common `LingCode` (`η / Η`)

- **Uppercase Scientific & Structural Nature**: Uppercase Eta `Η` (`U+0397`, `G_U = 0x17`): Boltzmann $H$-theorem capital Eta, shifted 7-bit `0x17` (`PROCESS`) codeword, and `Eta_unit` width-complement operator.
- **Lowercase Scientific & Local Nature**: Lowercase eta `η` (`U+03B7`, `G_U = 0x37 = '7'`): thermodynamic/quantum efficiency $\eta$, Hurwitz/Dirichlet $\eta(s,a)$, dynamic viscosity $\eta$, Minkowski metric $\eta_{\mu\nu}$, and Dedekind $\eta(\tau)$.
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](../07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: Pre-seam `XOR = 0x20`; SymPy `latex.py` drops the second argument `a` of Hurwitz `η(s,a)`, co-aliasing disjoint values (`ETA_ARGUMENT_BOUND_RETURN`), while `G_pos(η) = 0x07` is the unique ordinal Greek `[7,4,3]` codeword.
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 02 · Logic & Composition](00_LOGIC_AND_COMPOSITION_ATLAS.md)**; equation scene(s): `interaction_constitution:passive_storage_balance` ([Field 08 · Physics](../08_PHYSICS/00_PHYSICS_ATLAS.md)); typed operation(s): `Eta_unit` ([Field 02 · Logic & Composition](00_LOGIC_AND_COMPOSITION_ATLAS.md)).

## 4. Typed Greek Operation Witness & Null-Place Regime (`Eta_unit`)

- **Null-Place Regime (`Eta_unit`)**: **Regime G4 (`max |H(Omega)| > 1`) — Non-Singleton Symmetry / Torsion Fiber (`phi`, `lambda`, `nu_p`, `rho`, `Iota_incidence`, `Gamma_overlap`, `Eta_unit`)**. Joint `(Obs 1, Obs 2)` invariants intentionally quotient out a finite symmetry or non-divisibility fiber (`S_4` bit-position permutations in `Iota_incidence` / `Gamma_overlap`, `k nmid L` zero-gated pairs in `phi`, `nu_p(n) = 0` prime independence in `nu_p`, or `r = 0` zero-absorber in `rho`).
- **Exact Mathematical Action (`|K(op)| = 62`)**: On Width-word pairs $(w, x)$ for $1 \le w \le 5$ and $0 \le x < 2^w$ ($\lvert K_{\mathrm{op}}\rvert = 62$), Observation 1 evaluates Modular two's-complement negative $(-x) \bmod 2^w$ ($\lvert H(p)\rvert \in [1, 5]$, $U \in [0, 4]$) and Observation 2 evaluates Ones'-complement wall & unit increment $((2^w - 1) \oplus x, 1)$ ($\lvert H(f)\rvert \in [1, 5]$, joint horizon $\lvert H(\Omega)\rvert \in [1, 5]$, $\lvert N(R)\rvert = 988$ impossible joint pairs ($32 \times 32 = 1024$ grid vs. $36$ attained)). At $x = 0$, $(-0) \bmod 2^w = 0$ merges all $5$ widths $w \in \{1..5\}$ ($U = 4$), which Observation 2 resolves via wall $2^w - 1$ ($\lvert H(\Omega)\rvert = 1$ at $x = 0$); by contrast, sign-extended negative words $x = 2^w - k$ ($1 \le k < 2^w$) share both $(-x)\bmod 2^w = k$ and $((2^w-1)\oplus x, 1) = (k-1, 1)$, forming width-extension gauge fibers $\lvert H(\Omega)\rvert \in [1, 5]$.

| Operation Input ($x \in K_{\mathrm{op}}$) | Primary Reading (Obs 1) | Complementary Reading (Obs 2) | Classification |
|---|---|---|---|
| `(1, 0)` | `0` | `(1, 1)` | **Reference State** ($x \in H(\Omega; x)$) |
| `(2, 0)` | `0` | `(3, 1)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, distinct Obs 2) |
| `(1, 1)` | `1` | `(0, 1)` | **Excluded State** ($y \in K_{\mathrm{op}} \setminus H(x; p)$: ruled out by Obs 1) |
| `(2, 1)` | `3` | `(2, 1)` | **Excluded State** ($y \in K_{\mathrm{op}} \setminus H(x; p)$: ruled out by Obs 1) |

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:passive_storage_balance`, $|K| = 25$)**: Evaluating Observation 1 at anchor `(-2, -1)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 8 - 1 = 7$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 17$ states ($M(x) = 24$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -9$ across $[-23, -9]$):

$$U(x; a) + E(x; a) = 7 + 17 = 24 = M(x), \qquad \frac{7}{24} + \frac{17}{24} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `(-2, -1)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 7, 0, 17)` (summing to `|K| = 25`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor); `U_min = 0 < U_max = 7` (mixed regular/singular rank-drop seam across `K`). Extreme storage states have `U = 0`, while zero-net-sum balanced states (`y0 + y1 + y2 = 0`) pool up to 8 internal distributions (`U = 7`) until individual port balances resolve `|H(Omega)| = 1`. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `150` marginal output combinations, only `25` occur on valid states, leaving **`|N(R)| = 125` impossible joint pairs** (for instance `(5/2, ((-2, 4), -4, -2)), (5/2, ((0, 2), 0, 0))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:passive_storage_balance` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 125$ inadmissible `(Obs 1, Obs 2)` pairs (`150 - 25 = 125`). Minimal cross-boundary interaction requires `3` bit(s) from Observation 2 ($\lceil \log_2(8) \rceil = 3$ across $U \in [0, 7]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:passive_storage_balance` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:passive_storage_balance`, Observation 1 fiber size reaches `|H(p)| <= 8` (with `U(x; a) = 7` here and `U <= 7` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:passive_storage_balance`).
- **Additional Domain Note**: Script-and-case scope guard for `GR-eta` (`'η'` `U+03B7` vs. `'Η'` `U+0397`): uppercase and lowercase Greek symbols carry distinct mathematical arities across `interaction_constitution:passive_storage_balance` and must not be folded without an explicit `case_return` quotient.
- **Verified Equation Domains**:
  - **`interaction_constitution:passive_storage_balance`** (`|K| = 25`, distinct outputs `|I(p)| x |I(f)| = 6 x 25 = 150`, `|A(R)| = 25` attained pairs, impossible joint pairs `|N(R)| = 125`): `|H(p)| in [1, 8]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [0, 7]`, `M(x) in [24, 24]`, `D in [-23, -9]`. Anchor `(-2, -1)` -> Obs 1 = `5/2`, Obs 2 = `((-1, 3), -1, -1)` (`|H(p)| = 8`, `E = 17`, `|H(Omega)| = 1`, `U = 7`, `M(x) = 24`, `D = -9`).
  - **Typed Greek Operation `greek_operation_rows('Eta_unit')`** (`|K(op)| = 62`, distinct outputs `|I(p)| x |I(f)| = 32 x 32 = 1024`, `|A(R)| = 36` attained pairs, impossible joint pairs `|N(R)| = 988`): `|H(p)| in [1, 5]`, `|H(f)| in [1, 5]`, `|H(Omega)| in [1, 5]`, `U in [0, 4]`, `M(x) in [57, 61]`, `D in [-60, -52]`. Sample `(1, 0)` -> Obs 1 = `0`, Obs 2 = `(1, 1)`.

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`GR-eta`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 17` excluded (distinct from 7-bit complement `0x7F ^ 0x37 = 0x48` = `'H'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 7` unresolved (`U in [0, 7]`, `U + E = 24 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 125$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 25 \hookrightarrow K'$; 12-bit vector `0x97B` (`256/4096` closures, key `A1_PRINTABLE_MIRROR`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`, `A11_STAIRCASE_OR_SLICE_INVARIANT`; attribute `A2_EVEN_PARITY_INDEX` is `0` here and `1` at [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](../../CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md)) |

## 6. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 02 · Logic & Composition](00_LOGIC_AND_COMPOSITION_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`LAT-H`](../06_DESCRIPTION/LAT_H_DOSSIER.md) (`h/H`, parity horizon & step) and [`LAT-E`](../08_PHYSICS/LAT_E_DOSSIER.md) (Ionic long-vowel cognate)
- **Companion Operations**: Bitwise Complement + Unit Increment (`(-x) mod 2^w = (~x + 1) mod 2^w`) ([`!`](../../OPERATORS/OP_09_BANG_NOT_COMPLEMENT_DOSSIER.md), [Operator Symbology Atlas](../../OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md)); typed Greek operations: `Eta_unit`
- **Primary Integer & Combinatorial Invariants**: 2-adic carry-propagation length $v_2(x)$ of $\sim x + 1$, modular negation $(-x) \bmod 2^w$, floor-quotient wraps
- **Complementary & Kernel Invariants**: Ones'-complement wall reflection $\sim x = (2^w - 1) \oplus x$ prior to adding the $+1$ unit carry

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `(-2, -1)` in `interaction_constitution:passive_storage_balance` ($|K| = 25$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 8$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:passive_storage_balance`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`GR-eta`)**: What observable $O(\text{role}; x)$ and variation law does `GR-eta` evaluate on `interaction_constitution:passive_storage_balance`, and how does its 7-bit mirror `0x7F ^ 0x37` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 8 - 1 = 7$ and $E(x; a) = |K| - |H(p)| = 25 - 8 = 17$, with $7 + 17 = 24 = M(x)$ (`7/24 + 17/24 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 150$ marginal grid combinations, $|A(R)| = 25$ occur, leaving **$|N(R)| = 125$** impossible joint output pairs.
- **Answer 3**: `GR-eta` evaluates `O(Eta_unit; w, x) = (-x) mod 2^w = (((2^w - 1) ^ x) + 1) mod 2^w (two's-complement negation)` with variation law `At x = 0, (-0) mod 2^w = 0 merges all 5 register widths w in {1..5} (U = 4) until wall (2^w - 1) ^ x is read`. Its 7-bit ASCII mirror is `0x7F ^ 0x37 = 0x48` (`72` = `'H'`, `55 + 72 = 127`, bit weight `5 + 2 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 17`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [GR-04 (δ/Δ)](GR_04_DELTA_DOSSIER.md) · **[Field 02 · Logic & Composition](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [GR-09 (ι/Ι)](GR_09_IOTA_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
