# `LAT-K` (`k / K`) — Algebraic Kernel, Floor Incidence & Boltzmann Coupling

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 01 · Relations](README.md)** · ← [LAT-J (j/J)](LAT_J_DOSSIER.md) \| [LAT-O (o/O)](LAT_O_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Misunderstanding Addressed, Intuition & Concrete Witness

- **Misunderstanding Addressed:** Reading only the net port sum `z1 + z2` and concluding that a reading of `0` means the internal branches are idle or uniquely fixed at `(0, 0)`.
- **Space Bridged:** Between the 1-dimensional exterior sum `z1 + z2` and the 2-dimensional internal state `(z1, z2) in {-2..2}^2`, linked by the antisymmetric kernel coordinate `z1 - z2`.
- **Concrete Picture (`5` Hidden Counter-Flowing States at Sum `0`):** When an external bridge reads `z1 + z2 = 0`, five distinct internal counter-coupled states `(-2, 2), (-1, 1), (0, 0), (1, -1), (2, -2)` all produce the exact same `0` sum (`U = 4` aliases). Measuring the difference `z1 - z2` (`-4, -2, 0, +2, +4`) separates all five states cleanly.
- **Reason:** The sum operator `C = (1, 1)` annihilates the antisymmetric vector `B = (1, -1)^T` (`C * B = 0`), leaving `ker(z1 + z2)` 1-dimensional (`5` states on `{-2..2}^2`).
- **Failing Twin:** Reporting `z1 = z2 = 0` whenever `z1 + z2 = 0` collapses `(-2, 2)` and `(2, -2)` onto `(0, 0)` and hides the entire internal stress/flow.
- **7-Bit Complement & Parity Geometry:** `0x6B` (`'k'`) $\oplus \mathtt{0x7F} = \mathtt{0x14}$ (`DC4`; `107 + 20 = 127`, bit-weights `5 + 2 = 7`) — fixed-width bitwise duality, distinct from carrier exclusion ($E = 20$).

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`LAT-K`** | Treats `k / K` as an unanchored variable label independent of its ASCII parity seat; retains only the scalar sum `z1 + z2`, omitting internal counter-balancing differences `z1 - z2`. | Couples sum `z1+z2` with antisymmetric difference `z1-z2` (`U -> 0`); normalizes hypothesis capacity by `M(x)` in experimental design and parameter estimation so intrinsic gauge symmetry (`\|H(Omega)\| > 1`) is separated from observation error. |

- **Minimal Executable Witness (`interaction_constitution:linear_elimination`, $|K| = 25$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `(-2, 2)` retains $|H(p)| = 5$ compatible candidates (`1` reference state + **$U = 4$ unresolved aliases**) and leaves **$E = 20$ excluded states** ($U + E = 4 + 20 = 24 = M(x)$), with **$|N(R)| = 200$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 4$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "LAT-K"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `(-2, 2)` | `0` | `(-2, 2)` | **Reference State** ($x \in H(\Omega; x)$) |
| `(-1, 1)` | `0` | `(-1, 1)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `(-2, -2)` | `-4` | `(-2, -2)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `(-2, -1)` | `-3` | `(-2, -1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`LAT-K`) |
|---|---|
| **Identifier & Notation** | `LAT-K` (k / K) — **Algebraic Kernel, Floor Incidence & Boltzmann Coupling** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x6B` (`107`, `0b1101011`, 4-bit codeword `1010`) $\leftrightarrow$ `0x14` (`20` = `0x14 (DC4)`; `107 + 20 = 127`, bit weight `5 + 2 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:linear_elimination` ($\lvert K \rvert = 25$, $\lvert H(p) \rvert \in [1, 5]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `(-2, 2)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(z1, z2) in {-2..2}^2 (\|K\| = 25)` \| **Evaluation**: `O(K; z1, z2) = z1 - z2 (internal antisymmetric coupling fiber ker(z1 + z2))` \| **Difference**: `Delta(K; (z1, z2), (d, -d)) = 2*d along the 5-state zero-sum kernel z1 + z2 = 0` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:linear_elimination` into `9` primary classes ($\lvert H(p)\rvert \in [1, 5]$). A supplied coupling or constraint with rank, domain and calibration stated. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s('0') = (-2, 2)$ ($q \circ s = \mathrm{id}$ across `9` classes of `interaction_constitution:linear_elimination`). |
| **Kernel Residual ($\ker(q; s)$)** | The antisymmetric difference `z1 - z2` annihilated by `z1 + z2` (`U in [0, 4]` aliases, peaking at `U = 4` on `z1 + z2 = 0` where `(-2,2), (-1,1), (0,0), (1,-1), (2,-2)` all collide). |
| **Annihilator ($C \cdot E = 0$) & Closure** | On $(z(1), z(2))^T$, the coupling observation $C_{\mathrm{LAT\text{-}K}} = \begin{pmatrix} 1 & 1 \end{pmatrix}$ annihilates $B_{\mathrm{LAT\text{-}K}} = \begin{pmatrix} 1 \\ -1 \end{pmatrix}$ ($C B = 0$), requiring the complementary coordinate $z(1)$ (or $(z(1), z(2))$ in Observation 2) to shrink the fiber from size $5$ (at sum $0$) to $1$. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=4$, excluded $E=20$, $U+E=24$, forbidden joint pairs $\lvert N(R) \rvert = 200$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Floor-step incidence $\kappa(m; u, h) = \lfloor(u+h-1)/m\rfloor$, Kummer base-$p$ binomial carry count, Pascal binomial array $\binom{n}{k}$ \| **Complementary**: Attained intra-block remainder $a_m(u,h) - 1$, inverse floor-quotient array \| `python3 methodologies/implicative_math_engine.py --lookup "LAT-K"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 01 · Relations](00_RELATIONS_ATLAS.md)** ($\mathcal{E}_{\mathrm{rel}}$ — Relations, Incidence Cores, Joins, Elimination & Trajectory Return; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x52` STATE `'R'` (bits `{1:WHAT, 3:WHO, 6:WHY}`) $\leftrightarrow$ `0x2D` CAUSE `'-'` (bits `{0:WHERE, 2:WHEN, 4:WHICH, 5:HOW}`), 7-bit complement shell `STATE` (`'R' = 0x52`, shared `[7,3,3]` core) $\leftrightarrow$ `CAUSE` (`'-' = 0x2D`, shared `[7,3,3]` core); co-hosted field peers: [`LAT-I`](LAT_I_DOSSIER.md), [`LAT-J`](LAT_J_DOSSIER.md), [`LAT-O`](LAT_O_DOSSIER.md), [`LAT-R`](LAT_R_DOSSIER.md), [`LAT-Y`](LAT_Y_DOSSIER.md), [`GR-xi`](GR_14_XI_DOSSIER.md), [`GR-chi`](GR_22_CHI_DOSSIER.md))
- **Family & Kind**: `K` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `k` (`U+006B` = 107, 7-bit `0x6B`), `K` (`U+004B` = 75, 7-bit `0x4B`)
- **Case & Bitwise Arithmetic**: `ord('k') - ord('K') = 107 - 75 = 32`, `ord('k') ^ ord('K') = 32` (`0x20`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 107 = 128*0 + (75 ^ 32)` (`low7 = 0x6B = 0b1101011`, `syndrome = 6`, `codeword = 0x4B`, `coset_leader = 0x20`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x6B = 0x14` (`20` = `0x14 (DC4)`, `0b0010100`, `cw = 0x34`, `syn = 6`, `leader = 0x20`; `107 + 20 = 127`, bit weight `5 + 2 = 7`)
- **Systems Role**: Isolates internal coupling fibers annihilated by linear port sums while indexing floor-step incidence kappa_m, Kummer carry counts, and Boltzmann thermal constant k_B ('K' ^ '4' = 0x7F).
- **Constant & SI Bindings**: Coupled-constant slots: `k`; Physical constant serializations: `kB=1.380649e-23 J K^-1 (exact), K_cd=683 lm W^-1 (exact)`.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: In `linear_elimination` ($|K|=25$ states $(z(1), z(2))$), the coupling sum $z(1) + z(2)$ has a 1-dimensional kernel $\ker(z(1) + z(2)) = \{(z, -z)\}$ of size 5 in $\{-2..2\}^2$. `LAT-K` (algebraic kernel & coupling) arises from that exact rank-deficiency fiber: what the scalar port sum fails to lock (`z(1) - z(2)`) defines the internal coupling degree of freedom.
- **Co-Present Coordinates Across the Shared Scene**: In the 5 coupled constant equations (`CONSTANT_SLOT_BINDINGS`), `LAT-K` ($k$, Boltzmann's slot) couples Equation 1 ($15\sigma h^3 c^2 = 2\pi^5 k^4$, radiation [`GR-sigma`](../06_DESCRIPTION/GR_18_SIGMA_DOSSIER.md)) to Equation 4 ($R_{\text{gas}} = N_A k$, [`LAT-R`](LAT_R_DOSSIER.md) and [`LAT-N`](../02_LOGIC_AND_COMPOSITION/LAT_N_DOSSIER.md) with [`LAT-A`](../07_LINGCODE/LAT_A_DOSSIER.md)), and on the 7-axis SI exponent lattice (`methodologies/general_mathematics_continuum.py` Pillar 10) unimodular $\hbar$-elimination ($\det U = +1$ over $\mathbb{Z}$) across $(\sigma_{\mathrm{SB}}, R_\infty, \alpha)$ yields the Planck-free closure $15\sigma_{\mathrm{SB}} e^4 m_e c = 16\pi^5 k_B^4 \varepsilon_0^2 R_\infty$.
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x6B = 0x14` (`0x14 (DC4)`) satisfies `107 + 20 = 127` with bit weight `5 + 2 = 7`.
  - **Bitwise Upper-Mirror & Case-Bit Duality (`LAT-K`)**: Complementing uppercase `'K'` (`0x4B` = 75) across the 7-bit wall gives `0x7F ^ ord('K') = 0x34` (`'4'`, decimal 52; `75 + 52 = 127`) — message-rank digit `4` (`0x34`), pairing algebraic kernel `'K'` directly with `[7,4,3]` message dimension `'4'`. Meanwhile, because bit 5 (`0x20` = 32) of `'K'` (`0b1001011`) is `0` (`75 & 32 = 0`), the exact carry decomposition $\mathrm{upper} + 32 = (\mathrm{upper} \oplus 32) + 2(\mathrm{upper} \mathbin{\&} 32)$ has vanishing carry, forcing integer subtraction and bitwise XOR to coincide: `ord('k') - ord('K') = ord('k') ^ ord('K') = 32` (`0x20`).
  - **Selective-Null Matrix ($C \cdot E = 0$)**: On $(z(1), z(2))^T$, the coupling observation $C_{\mathrm{LAT\text{-}K}} = \begin{pmatrix} 1 & 1 \end{pmatrix}$ annihilates $B_{\mathrm{LAT\text{-}K}} = \begin{pmatrix} 1 \\ -1 \end{pmatrix}$ ($C B = 0$), requiring the complementary coordinate $z(1)$ (or $(z(1), z(2))$ in Observation 2) to shrink the fiber from size $5$ (at sum $0$) to $1$.

### Scientific Natures, Case Considerations & Common `LingCode` (`k / K`)

- **Uppercase Scientific & Structural Nature**: State carrier $K$, upright kelvin $\mathrm{K}$, kinetic energy $K$, bulk modulus $K$, complete graph $K_n$, and `[7,4,3]` codeword `'K' = 0x4B`.
- **Lowercase Scientific & Local Nature**: Boltzmann constant $k_B$, wavevector magnitude $k = 2\pi/\lambda$, spring/thermal stiffness $k$, coverage factor $k$ in $U = k u$, and message dimension $k = 4$.
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](../07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: Case-invariant `[7,4,3]` center `0x4B` (`'K'=0x4B, s=0` in shared `[7,3,3]` core $\leftrightarrow$ `'k'=0x6B, s=6`), paired with `'4'`/`δ` (`0x34`) via `'K' ^ '4' = 0x7F` and hex nibble differential `'E' ^ 0x0E = 0x4B`.
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 01 · Relations](00_RELATIONS_ATLAS.md)**; equation scene(s): `interaction_constitution:linear_elimination` ([Field 01 · Relations](00_RELATIONS_ATLAS.md)).

## 4. Ambiguity Resolution, Boundary Cases & Scope Limits

- **Distinguishability Partition (`interaction_constitution:linear_elimination`, $|K| = 25$)**: Evaluating Observation 1 at anchor `(-2, 2)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 5 - 1 = 4$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 20$ states ($M(x) = 24$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -15$ across $[-23, -15]$):

$$U(x; a) + E(x; a) = 4 + 20 = 24 = M(x), \qquad \frac{4}{24} + \frac{20}{24} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `(-2, 2)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 4, 0, 20)` (summing to `|K| = 25`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor); `U_min = 0 < U_max = 4` (mixed regular/singular rank-drop seam across `K`). Boundary sums (`z1 + z2 = +-4`) already isolate corners (`U = 0`), whereas balanced interior sums like `z1 + z2 = 0` pool up to 5 counter-flowing pairs (`U = 4`, `(-z, +z)`) until a second independent coordinate closes `|H(Omega)| = 1`. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `225` marginal output combinations, only `25` occur on valid states, leaving **`|N(R)| = 200` impossible joint pairs** (for instance `(0, (-2, -2)), (0, (-2, -1))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:linear_elimination` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 200$ inadmissible `(Obs 1, Obs 2)` pairs (`225 - 25 = 200`). Minimal cross-boundary interaction requires `3` bit(s) from Observation 2 ($\lceil \log_2(5) \rceil = 3$ across $U \in [0, 4]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:linear_elimination` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:linear_elimination`, Observation 1 fiber size reaches `|H(p)| <= 5` (with `U(x; a) = 4` here and `U <= 4` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:linear_elimination`).
- **Additional Domain Note**: Case-scope guard for `LAT-K` (`'k'` vs. `'K'`): case-insensitive folding merges upper-level operator or matrix symbols (`'K'`) with lower-level scalar parameters (`'k'`), so `'k'` and `'K'` remain distinct tokens unless explicitly quotiented on `interaction_constitution:linear_elimination`.
- **Verified Equation Domains**:
  - **`interaction_constitution:linear_elimination`** (`|K| = 25`, distinct outputs `|I(p)| x |I(f)| = 9 x 25 = 225`, `|A(R)| = 25` attained pairs, impossible joint pairs `|N(R)| = 200`): `|H(p)| in [1, 5]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [0, 4]`, `M(x) in [24, 24]`, `D in [-23, -15]`. Anchor `(-2, 2)` -> Obs 1 = `0`, Obs 2 = `(-2, 2)` (`|H(p)| = 5`, `E = 20`, `|H(Omega)| = 1`, `U = 4`, `M(x) = 24`, `D = -15`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`LAT-K`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 20` excluded (distinct from 7-bit complement `0x7F ^ 0x6B = 0x14` = `0x14 (DC4)`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 4` unresolved (`U in [0, 4]`, `U + E = 24 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 200$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 25 \hookrightarrow K'$; 12-bit vector `0x97D` (`256/4096` closures, key `A2_EVEN_PARITY_INDEX`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`, `A11_STAIRCASE_OR_SLICE_INVARIANT`; attribute `A1_PRINTABLE_MIRROR` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 5. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 01 · Relations](00_RELATIONS_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`GR-kappa`](../04_NUMERALS_AND_CODES/GR_10_KAPPA_DOSSIER.md) ($\kappa/\mathrm{K}$, Hamming codeword center, floor incidence $\kappa_m$ & conductivity)
- **Companion Operations**: Equivalence Kernel Pair ($\mathrm{Eq}$), Algebraic Kernel ($\ker$), Kronecker Product ([Operator Symbology Atlas](../../OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))
- **Primary Integer & Combinatorial Invariants**: Floor-step incidence $\kappa(m; u, h) = \lfloor(u+h-1)/m\rfloor$, Kummer base-$p$ binomial carry count, Pascal binomial array $\binom{n}{k}$
- **Complementary & Kernel Invariants**: Attained intra-block remainder $a_m(u,h) - 1$, inverse floor-quotient array

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `(-2, 2)` in `interaction_constitution:linear_elimination` ($|K| = 25$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 5$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:linear_elimination`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`LAT-K`)**: What observable $O(\text{role}; x)$ and variation law does `LAT-K` evaluate on `interaction_constitution:linear_elimination`, and how does its 7-bit mirror `0x7F ^ 0x6B` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 5 - 1 = 4$ and $E(x; a) = |K| - |H(p)| = 25 - 5 = 20$, with $4 + 20 = 24 = M(x)$ (`4/24 + 20/24 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 225$ marginal grid combinations, $|A(R)| = 25$ occur, leaving **$|N(R)| = 200$** impossible joint output pairs.
- **Answer 3**: `LAT-K` evaluates `O(K; z1, z2) = z1 - z2 (internal antisymmetric coupling fiber ker(z1 + z2))` with variation law `Delta(K; (z1, z2), (d, -d)) = 2*d along the 5-state zero-sum kernel z1 + z2 = 0`. Its 7-bit ASCII mirror is `0x7F ^ 0x6B = 0x14` (`20` = `0x14 (DC4)`, `107 + 20 = 127`, bit weight `5 + 2 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 20`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [LAT-J (j/J)](LAT_J_DOSSIER.md) · **[Field 01 · Relations](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [LAT-O (o/O)](LAT_O_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
