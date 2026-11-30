# `LAT-B` (`b / B`) — Radix Base, Buffer Capacity & Bridge Coupling

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 02 · Logic & Composition](README.md)** · ← [Field 02 Atlas](00_LOGIC_AND_COMPOSITION_ATLAS.md) \| [LAT-N (n/N)](LAT_N_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Misunderstanding Addressed, Intuition & Concrete Witness

- **Misunderstanding Addressed:** Assuming that the summed output `z1 + z2` of a two-branch bridge captures the internal state of both branches, or treating base-`b` digit representations as independent of whether `b` is prime or composite.
- **Space Bridged:** Between symmetric external port sum `z1 + z2` and internal counter-flow `(z, -z)`, and between prime-base vs. composite-base terminal digit distribution.
- **Concrete Picture (`Two-Pipe Manifold` & `Base-13 Democracy`):** A flowmeter reading only `z1 + z2` on a two-pipe manifold sees `0` across five distinct internal counter-flows `(-2,2), (-1,1), (0,0), (1,-1), (2,-2)` until individual branch telemetry is checked. Similarly, in positional arithmetic, primes $> b$ hit all $b - 1$ nonzero terminal digits **if and only if** $b$ is prime (`12/12` in Base `13`, vs. composite `10` where `2, 4, 5, 6, 8` are excluded).
- **Reason:** Symmetric projection `z1 + z2` kills `ker(1, 1) = span((1, -1))`, while composite bases $b$ trap primes $> b$ inside $(\mathbb{Z}/b\mathbb{Z})^\times$ (`varphi(b) < b - 1`).
- **Failing Twin:** Treating `z1 + z2 = 0` as zero internal flow erases `(2, -2)`, and checking only terminal digits in base `10` misses primes outside `{1, 3, 7, 9}`.
- **7-Bit Complement & Parity Geometry:** `0x62` (`'b'`) $\oplus \mathtt{0x7F} = \mathtt{0x1D}$ (`GS`; `98 + 29 = 127`, bit-weights `3 + 4 = 7`) — fixed-width bitwise duality, distinct from carrier exclusion ($E = 20$).

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`LAT-B`** | Treats `b / B` as an unanchored variable label independent of its ASCII parity seat; retains only the scalar sum `z1 + z2`, omitting internal counter-balancing differences `z1 - z2`. | Separates summed port telemetry in electrical microgrids and multi-channel residual streams from internal counter-circulating currents (`z1 - z2`). |

- **Minimal Executable Witness (`interaction_constitution:linear_elimination`, $|K| = 25$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `(-2, 2)` retains $|H(p)| = 5$ compatible candidates (`1` reference state + **$U = 4$ unresolved aliases**) and leaves **$E = 20$ excluded states** ($U + E = 4 + 20 = 24 = M(x)$), with **$|N(R)| = 200$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 4$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "LAT-B"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `(-2, 2)` | `0` | `(-2, 2)` | **Reference State** ($x \in H(\Omega; x)$) |
| `(-1, 1)` | `0` | `(-1, 1)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `(-2, -2)` | `-4` | `(-2, -2)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `(-2, -1)` | `-3` | `(-2, -1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`LAT-B`) |
|---|---|
| **Identifier & Notation** | `LAT-B` (b / B) — **Radix Base, Buffer Capacity & Bridge Coupling** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x62` (`98`, `0b1100010`, 4-bit codeword `0001`) $\leftrightarrow$ `0x1D` (`29` = `0x1D (GS)`; `98 + 29 = 127`, bit weight `3 + 4 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:linear_elimination` ($\lvert K \rvert = 25$, $\lvert H(p) \rvert \in [1, 5]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `(-2, 2)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(z1, z2) in {-2..2}^2` \| **Evaluation**: `O(B; z1, z2) = z1 + z2 (symmetric port-bridge sum)` \| **Difference**: `Delta(B; (z1, z2), (dz1, dz2)) = dz1 + dz2 (vanishing along counter-flow dz1 + dz2 = 0)` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:linear_elimination` into `9` primary classes ($\lvert H(p)\rvert \in [1, 5]$). Compose two relations by their actual shared port/state variables; retain transport and domain. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s('0') = (-2, 2)$ ($q \circ s = \mathrm{id}$ across `9` classes of `interaction_constitution:linear_elimination`). |
| **Kernel Residual ($\ker(q; s)$)** | The counter-circulating difference `z1 - z2` dropped by `z1 + z2` (`U in [0, 4]` aliases, peaking at `z1 + z2 = 0` where 5 states share sum `0`). |
| **Annihilator ($C \cdot E = 0$) & Closure** | On the state vector $z = \begin{pmatrix} z(1) \\ z(2) \end{pmatrix}$, `LAT-B` applies $C_{\mathrm{LAT\text{-}B}} = \begin{pmatrix} 1 & 1 \end{pmatrix}$, selectively annihilating the zero-sum counter-flow direction $B_{\mathrm{LAT\text{-}B}} = \begin{pmatrix} 1 \\ -1 \end{pmatrix}$ ($C B = 0$). \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=4$, excluded $E=20$, $U+E=24$, forbidden joint pairs $\lvert N(R) \rvert = 200$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Binomial multisection sums $B_k(n) = \sum_{j \equiv r \pmod k} \binom{n}{j}$, Pascal binomial coefficients $\binom{n}{k}$, cyclotomic factor walls $b^N - 1 = \prod_{d\mid N}\Phi_d(b)$ \| **Complementary**: Complementary row sum $2^{n-1}$, base-$b$ addition carry cocycle, composite-radix terminal-digit exclusions \| `python3 methodologies/implicative_math_engine.py --lookup "LAT-B"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 02 · Logic & Composition](00_LOGIC_AND_COMPOSITION_ATLAS.md)** ($\mathcal{E}_{\mathrm{log}}$ — Boolean Connectives, Overlap Pullbacks, Adjoint Modalities & Carrier-Relative Exclusion; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x2A` FRAME `'*'` (bits `{1:WHAT, 3:WHO, 5:HOW}`) $\leftrightarrow$ `0x55` LENS `'U'` (bits `{0:WHERE, 2:WHEN, 4:WHICH, 6:WHY}`), 7-bit complement shell `FRAME` (`'*' = 0x2A`, multiplicative/intersection frame) $\leftrightarrow$ `LENS` (`'U' = 0x55`, alternating parity mask `01010101`); co-hosted field peers: [`LAT-N`](LAT_N_DOSSIER.md), [`GR-gamma`](GR_03_GAMMA_DOSSIER.md), [`GR-delta`](GR_04_DELTA_DOSSIER.md), [`GR-eta`](GR_07_ETA_DOSSIER.md), [`GR-iota`](GR_09_IOTA_DOSSIER.md))
- **Family & Kind**: `B` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `b` (`U+0062` = 98, 7-bit `0x62`), `B` (`U+0042` = 66, 7-bit `0x42`)
- **Case & Bitwise Arithmetic**: `ord('b') - ord('B') = 98 - 66 = 32`, `ord('b') ^ ord('B') = 32` (`0x20`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 98 = 128*0 + (102 ^ 4)` (`low7 = 0x62 = 0b1100010`, `syndrome = 3`, `codeword = 0x66`, `coset_leader = 0x04`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x62 = 0x1D` (`29` = `0x1D (GS)`, `0b0011101`, `cw = 0x19`, `syn = 3`, `leader = 0x04`; `98 + 29 = 127`, bit weight `3 + 4 = 7`)
- **Systems Role**: Sums coupled port coordinates across linear elimination bridges while indexing positional radix bases, multisection polynomials, and hexadecimal digit 11 ('B' ^ '=' = 0x7F).
- **Constant & SI Bindings**: Coupled-constant slots: `none`; Physical constant serializations: `kB=1.380649e-23 J K^-1 (exact)`.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: In `linear_elimination` ($|K|=25$ pairs $(z(1), z(2)) \in \{-2..2\}^2$), the bridge sum $z(1) + z(2)$ (Observation 1) arises by quotienting out the antisymmetric internal difference $z(1) - z(2)$ that the external port sum does not depend on. Across positional bases (`demonstrators/prime_constants_lenses_and_ideal_splitting.py`), primes $> b$ occupy all $b - 1$ nonzero terminal digits if and only if $b$ is prime (`12/12` terminal-digit democracy in Base `13`, where $3/13 = 0.3_{13}, 10/13 = 0.\mathrm{A}_{13}, 39 = 30_{13}, 169 = 100_{13}, 137 = \mathrm{A7}_{13}$), Zsigmondy primitive prime divisors of $\Phi_n(b)$ fail only at $(2,6)$ and $(n=2, b+1=2^k)$ with sharp sixth-power floor $\omega(b^6-1) \ge 4$ ($b \ge 4$), and in the centered discrete Dirichlet Green's kernel (`dirichlet_greens_carry_and_schur_memory.py`) $C(s)^2 = \frac{s}{2}T(s)$ has universal active inverse trace $\operatorname{tr}(T_+(s)^{-1}) = 1$.
- **Co-Present Coordinates Across the Shared Scene**: The eliminated internal trace $(z(1), z(2))$ discarded by `LAT-B`'s port sum $z(1) + z(2)$ is the exact internal coupling fiber required by [`LAT-K`](../01_RELATIONS/LAT_K_DOSSIER.md) (algebraic kernel) to certify a regular joint lift, prime-base cross-evaluation across $(3, 13, 31, 137)$ yields CRT period $M_{\mathrm{CRT}} = 165{,}633 = \mathtt{5A510}_{13}$ and wheel modulus $904{,}356{,}180$ ($\varphi = 183{,}306{,}240$), and in $N=16$ dyadic Walsh channels (`methodologies/general_mathematics_continuum.py` Pillar 5) 2-adic valuation shells partition non-DC spectral modes into opposed sizes $8 + 4 + 2 + 1 = 15$ for exact integer orbit reconstruction.
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x62 = 0x1D` (`0x1D (GS)`) satisfies `98 + 29 = 127` with bit weight `3 + 4 = 7`.
  - **Bitwise Upper-Mirror & Case-Bit Duality (`LAT-B`)**: Complementing uppercase `'B'` (`0x42` = 66) across the 7-bit wall gives `0x7F ^ ord('B') = 0x3D` (`'='`, decimal 61; `66 + 61 = 127`) — relational equality `=` (`0x3D`), pairing bridge sum `'B'` with balanced two-port equivalence. Meanwhile, because bit 5 (`0x20` = 32) of `'B'` (`0b1000010`) is `0` (`66 & 32 = 0`), the exact carry decomposition $\mathrm{upper} + 32 = (\mathrm{upper} \oplus 32) + 2(\mathrm{upper} \mathbin{\&} 32)$ has vanishing carry, forcing integer subtraction and bitwise XOR to coincide: `ord('b') - ord('B') = ord('b') ^ ord('B') = 32` (`0x20`).
  - **Selective-Null Matrix ($C \cdot E = 0$)**: On the state vector $z = \begin{pmatrix} z(1) \\ z(2) \end{pmatrix}$, `LAT-B` applies $C_{\mathrm{LAT\text{-}B}} = \begin{pmatrix} 1 & 1 \end{pmatrix}$, selectively annihilating the zero-sum counter-flow direction $B_{\mathrm{LAT\text{-}B}} = \begin{pmatrix} 1 \\ -1 \end{pmatrix}$ ($C B = 0$).

### Scientific Natures, Case Considerations & Common `LingCode` (`b / B`)

- **Uppercase Scientific & Structural Nature**: Magnetic flux density $\mathbf{B}$, Binet Beta integral $\mathrm{B}(x,y)$, Boolean algebra carrier $B$, and positional base $B$ (prime-democratic terminal digits iff $B$ is prime; Base-`13` exact terminating $3/13 = 0.3_{13}, 10/13 = 0.\mathrm{A}_{13}$).
- **Lowercase Scientific & Local Nature**: Radix base $b$, affine ground bit $b$, impact parameter $b$, Zsigmondy cyclotomic wall $\Phi_n(b)$ (`exceptions (2,6) and n=2, b+1=2^k`), and `[8,4,4]` free null value $b = f(000)$.
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](../07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: `'B'=0x42 (s=5, c=0x52)` vs. `'b'=0x62 (s=3, c=0x66)`: case bit `0x20` shifts basin center `'R' <-> 'f'`; in `G_U`, `0x42 = 'B'` is the exact 7-bit twin of Greek word-final `ς` (`U+03C2`), while prime-base `(3, 13, 31, 137)` cross-evaluation locks `M_CRT = 165,633 = 5A510_13`.
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 02 · Logic & Composition](00_LOGIC_AND_COMPOSITION_ATLAS.md)**; equation scene(s): `interaction_constitution:linear_elimination` ([Field 01 · Relations](../01_RELATIONS/00_RELATIONS_ATLAS.md)).

## 4. Ambiguity Resolution, Boundary Cases & Scope Limits

- **Distinguishability Partition (`interaction_constitution:linear_elimination`, $|K| = 25$)**: Evaluating Observation 1 at anchor `(-2, 2)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 5 - 1 = 4$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 20$ states ($M(x) = 24$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -15$ across $[-23, -15]$):

$$U(x; a) + E(x; a) = 4 + 20 = 24 = M(x), \qquad \frac{4}{24} + \frac{20}{24} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `(-2, 2)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 4, 0, 20)` (summing to `|K| = 25`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor); `U_min = 0 < U_max = 4` (mixed regular/singular rank-drop seam across `K`). Boundary sums (`z1 + z2 = +-4`) already isolate corners (`U = 0`), whereas balanced interior sums like `z1 + z2 = 0` pool up to 5 counter-flowing pairs (`U = 4`, `(-z, +z)`) until a second independent coordinate closes `|H(Omega)| = 1`. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `225` marginal output combinations, only `25` occur on valid states, leaving **`|N(R)| = 200` impossible joint pairs** (for instance `(0, (-2, -2)), (0, (-2, -1))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:linear_elimination` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 200$ inadmissible `(Obs 1, Obs 2)` pairs (`225 - 25 = 200`). Minimal cross-boundary interaction requires `3` bit(s) from Observation 2 ($\lceil \log_2(5) \rceil = 3$ across $U \in [0, 4]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:linear_elimination` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:linear_elimination`, Observation 1 fiber size reaches `|H(p)| <= 5` (with `U(x; a) = 4` here and `U <= 4` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:linear_elimination`).
- **Additional Domain Note**: Case-scope guard for `LAT-B` (`'b'` vs. `'B'`): case-insensitive folding merges upper-level operator or matrix symbols (`'B'`) with lower-level scalar parameters (`'b'`), so `'b'` and `'B'` remain distinct tokens unless explicitly quotiented on `interaction_constitution:linear_elimination`.
- **Verified Equation Domains**:
  - **`interaction_constitution:linear_elimination`** (`|K| = 25`, distinct outputs `|I(p)| x |I(f)| = 9 x 25 = 225`, `|A(R)| = 25` attained pairs, impossible joint pairs `|N(R)| = 200`): `|H(p)| in [1, 5]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [0, 4]`, `M(x) in [24, 24]`, `D in [-23, -15]`. Anchor `(-2, 2)` -> Obs 1 = `0`, Obs 2 = `(-2, 2)` (`|H(p)| = 5`, `E = 20`, `|H(Omega)| = 1`, `U = 4`, `M(x) = 24`, `D = -15`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`LAT-B`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 20` excluded (distinct from 7-bit complement `0x7F ^ 0x62 = 0x1D` = `0x1D (GS)`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 4` unresolved (`U in [0, 4]`, `U + E = 24 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 200$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 25 \hookrightarrow K'$; 12-bit vector `0x179` (`64/4096` closures, key `A0_SINGLETON_JOINT`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`; attribute `A1_PRINTABLE_MIRROR` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 5. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 02 · Logic & Composition](00_LOGIC_AND_COMPOSITION_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`GR-beta`](../08_PHYSICS/GR_02_BETA_DOSSIER.md) ($\beta/\mathrm{B}$, inverse temperature, Kummer valuation reagent $\beta \in \mathbb{Z}_K \setminus p\mathbb{Z}_K$ & affine gap-slot offset)
- **Companion Operations**: Balanced Representative, Positional Radix $b$, Cyclotomic Wall $\Phi_n(b)$, Polynomial Evaluation $P(b)$ ([Operator Symbology Atlas](../../OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))
- **Primary Integer & Combinatorial Invariants**: Binomial multisection sums $B_k(n) = \sum_{j \equiv r \pmod k} \binom{n}{j}$, Pascal binomial coefficients $\binom{n}{k}$, cyclotomic factor walls $b^N - 1 = \prod_{d\mid N}\Phi_d(b)$
- **Complementary & Kernel Invariants**: Complementary row sum $2^{n-1}$, base-$b$ addition carry cocycle, composite-radix terminal-digit exclusions

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `(-2, 2)` in `interaction_constitution:linear_elimination` ($|K| = 25$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 5$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:linear_elimination`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`LAT-B`)**: What observable $O(\text{role}; x)$ and variation law does `LAT-B` evaluate on `interaction_constitution:linear_elimination`, and how does its 7-bit mirror `0x7F ^ 0x62` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 5 - 1 = 4$ and $E(x; a) = |K| - |H(p)| = 25 - 5 = 20$, with $4 + 20 = 24 = M(x)$ (`4/24 + 20/24 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 225$ marginal grid combinations, $|A(R)| = 25$ occur, leaving **$|N(R)| = 200$** impossible joint output pairs.
- **Answer 3**: `LAT-B` evaluates `O(B; z1, z2) = z1 + z2 (symmetric port-bridge sum)` with variation law `Delta(B; (z1, z2), (dz1, dz2)) = dz1 + dz2 (vanishing along counter-flow dz1 + dz2 = 0)`. Its 7-bit ASCII mirror is `0x7F ^ 0x62 = 0x1D` (`29` = `0x1D (GS)`, `98 + 29 = 127`, bit weight `3 + 4 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 20`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Field 02 Atlas](00_LOGIC_AND_COMPOSITION_ATLAS.md) · **[Field 02 · Logic & Composition](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [LAT-N (n/N)](LAT_N_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
