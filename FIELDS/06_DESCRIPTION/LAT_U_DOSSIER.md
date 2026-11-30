# `LAT-U` (`u / U`) — Congruence Representative, Step Coordinate & Ancilla Lift

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 06 · Description](README.md)** · ← [LAT-T (t/T)](LAT_T_DOSSIER.md) \| [GR-08 (θ/Θ)](GR_08_THETA_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Misunderstanding Addressed, Intuition & Concrete Witness

- **Misunderstanding Addressed:** Treating a single-subsystem marginal density $\rho_A = \mathrm{Tr}_B(\rho_{AB})$ as if it determined whether the joint two-party state is entangled or merely a classical mixture.
- **Space Bridged:** Between the 1-qubit marginal $\rho_A$ and the full 2-qubit density matrix $\rho_{AB}$ (via partial transposition $\rho^{T_B}$), and across 4-qubit operators (`256` unsigned Paulis) between bosonic symmetric (`136`) and fermionic skew-symmetric (`120`) sectors.
- **Concrete Picture (`Bell Pair` vs. `50/50 Coin Flip`):** Measure qubit $A$ alone (`Tr_B`): a maximally entangled Bell state $\frac{1}{\sqrt{2}}(|00\rangle + |11\rangle)$ and an unentangled 50/50 classical coin-flip mixture $\frac{1}{2}|00\rangle\langle 00| + \frac{1}{2}|11\rangle\langle 11|$ both give the exact same marginal $\rho_A = \frac{1}{2}I_2$ (`U = 1`). Applying partial transposition $\rho^{T_B}$ (transposing $B$'s indices) flips the off-diagonal coherence terms into a negative eigenvalue $-1/2 < 0$ on the Bell state while leaving the classical mixture nonnegative (`0`).
- **Reason:** $\mathrm{Tr}_B$ sums only over diagonal $B$-blocks and annihilates all off-diagonal $A\text{–}B$ coherence; $\rho^{T_B}$ exposes that hidden off-diagonal fiber without needing full state tomography first.
- **Failing Twin:** Classifying `'bell'` as separable because $\mathrm{Tr}_B(\rho_{\mathrm{bell}}) = \frac{1}{2}I_2$ equals $\mathrm{Tr}_B(\rho_{\mathrm{classical}})$.
- **7-Bit Complement & Parity Geometry:** `0x75` (`'u'`) $\oplus \mathtt{0x7F} = \mathtt{0x0A}$ (`LF`; `117 + 10 = 127`, bit-weights `5 + 2 = 7`) — fixed-width bitwise duality, distinct from carrier exclusion ($E = 1$).

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`LAT-U`** | Treats `u / U` as an unanchored variable label independent of its ASCII parity seat; evaluates a subsystem from its reduced marginal density alone, omitting bipartite entanglement. | Detects bipartite ancilla entanglement via partial transposition and separates `256 = 136 + 120` 4-qubit Pauli operators into bosonic symmetric vs. fermionic skew sectors. |

- **Minimal Executable Witness (`interaction_constitution:ancilla_counterexample`, $|K| = 3$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `('bell', ((1/2, 0, 0, 1/2), ... , (1/2, 0, 0, 1/2)))` retains $|H(p)| = 2$ compatible candidates (`1` reference state + **$U = 1$ unresolved aliases**) and leaves **$E = 1$ excluded states** ($U + E = 1 + 1 = 2 = M(x)$), with **$|N(R)| = 3$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 1$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "LAT-U"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('bell', ((1/2, 0, 0, 1/2),  ...  0, 0, 1/2)))` | `((1/2, 0), (0, 1/2))` | `(((1/2, 0, 0, 0), (0 ...  0, 0, 1/2)), -1)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('classical', ((1/2, 0, 0, 0), (0 ...  0, 0, 1/2)))` | `((1/2, 0), (0, 1/2))` | `(((1/2, 0, 0, 0), (0 ...  0, 0, 1/2)), 0)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('product', ((1, 0, 0, 0), (0,  ... 0, 0, 0, 0)))` | `((1, 0), (0, 0))` | `(((1, 0, 0, 0), (0,  ... 0, 0, 0, 0)), 0)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`LAT-U`) |
|---|---|
| **Identifier & Notation** | `LAT-U` (u / U) — **Congruence Representative, Step Coordinate & Ancilla Lift** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x75` (`117`, `0b1110101`, 4-bit codeword `0100`) $\leftrightarrow$ `0x0A` (`10` = `0x0A (LF)`; `117 + 10 = 127`, bit weight `5 + 2 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:ancilla_counterexample` ($\lvert K \rvert = 3$, $\lvert H(p) \rvert \in [1, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('bell', ((1/2, 0, 0, 1/2), (0, 0, 0, 0), (0, 0, 0, 0), (1/2, 0, 0, 1/2)))`) |
| **Evaluated Coordinate $O(x)$** | **State**: `state in {'bell', 'classical', 'product'} (\|K\| = 3) & 4-qubit Pauli split 256 = 136 symmetric + 120 skew` \| **Evaluation**: `O(U; state) = Tr_B(rho_AB) vs partial transpose rho^(T_B); Pauli transpose parity (-1)^wt(x & z) on F_2^8` \| **Difference**: `Tr_B('bell') == Tr_B('classical') == I_2/2 (U = 1); symplectic inner product splits 256 Paulis into 136 bosonic + 120 fermionic` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:ancilla_counterexample` into `2` primary classes ($\lvert H(p)\rvert \in [1, 2]$). Environmental, latent or subthreshold variables included when future contexts can expose them. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s(((1/2, 0), (0, 1/2))) = ('bell', ((1/2, 0, 0, ... , 0, 0, 1/2)))$ ($q \circ s = \mathrm{id}$ across `2` classes of `interaction_constitution:ancilla_counterexample`). |
| **Kernel Residual ($\ker(q; s)$)** | The off-diagonal $A\text{–}B$ coherence block annihilated by partial trace $\mathrm{Tr}_B$ (`U in [0, 1]` aliases): `'bell'` and `'classical'` both project onto $\frac{1}{2}I_2$ until partial transposition $\rho^{T_B}$ exposes the negative `-1/2` eigenvalue. |
| **Annihilator ($C \cdot E = 0$) & Closure** | On the $4 \times 4$ density matrix $\rho_{AB}$, the partial trace $\mathrm{Tr}_B$ annihilates all 12 trace-zero and off-diagonal ancilla correlations ($\ker(\mathrm{Tr}_B)$), collapsing `'bell'` and `'classical'` into a 2-state fiber ($\lvert H\rvert = 2, U = 1, M(x) = 2$) until Observation 2 ($\rho^{T_B}$) closes the fiber to 1. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=1$, excluded $E=1$, $U+E=2$, forbidden joint pairs $\lvert N(R) \rvert = 3$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Canonical signed integer enumeration $u \in \mathbb{Z}$, ternary cover counts $W(3,n,2)$, tetrahedral numbers $\binom{n+2}{3}$ \| **Complementary**: Excluded nonzero-syndrome walks, base-$p$ addition carry counts \| `python3 methodologies/implicative_math_engine.py --lookup "LAT-U"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 06 · Description](00_DESCRIPTION_ATLAS.md)** ($\mathcal{E}_{\mathrm{desc}}$ — Self-Referential Description (`[7,4,3] -> [8,4,4]` Parity Lift), `10+1` Tomography & Contact Receipts; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x4C` CHANNEL `'L'` (bits `{2:WHEN, 3:WHO, 6:WHY}`) $\leftrightarrow$ `0x33` FIELD `'3'` / `γ` (bits `{0:WHERE, 1:WHAT, 4:WHICH, 5:HOW}`), 7-bit complement shell `CHANNEL` (`'L' = 0x4C`, logarithmic/channel aperture) $\leftrightarrow$ `FIELD` (`'3' = γ = 0x33`, 3-check syndrome surface); co-hosted field peers: [`LAT-H`](LAT_H_DOSSIER.md), [`LAT-T`](LAT_T_DOSSIER.md), [`GR-theta`](GR_08_THETA_DOSSIER.md), [`GR-sigma`](GR_18_SIGMA_DOSSIER.md))
- **Family & Kind**: `U` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `u` (`U+0075` = 117, 7-bit `0x75`), `U` (`U+0055` = 85, 7-bit `0x55`)
- **Case & Bitwise Arithmetic**: `ord('u') - ord('U') = 117 - 85 = 32`, `ord('u') ^ ord('U') = 32` (`0x20`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 117 = 128*0 + (85 ^ 32)` (`low7 = 0x75 = 0b1110101`, `syndrome = 6`, `codeword = 0x55`, `coset_leader = 0x20`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x75 = 0x0A` (`10` = `0x0A (LF)`, `0b0001010`, `cw = 0x2A`, `syn = 6`, `leader = 0x20`; `117 + 10 = 127`, bit weight `5 + 2 = 7`)
- **Systems Role**: Tracks unresolved alias counts U(x; J) and signed integer inputs u while exposing bipartite entanglement hidden under partial trace Tr_B and mirroring multiplication ('U' ^ '*' = 0x7F).
- **Constant & SI Bindings**: None directly bound in the coupled-constant or SI serialization tables.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: In `ancilla_counterexample` ($|K|=3$ bipartite two-qubit states: `'bell'`, `'classical'`, and `'product'`), `LAT-U` (congruence representative & ancilla lift) demonstrates how the reduced marginal density matrix $\rho_A = \mathrm{Tr}_B(\rho_{AB})$ (Observation 1) of both the maximally entangled `'bell'` state and the separable `'classical'` mixture equals $\frac{1}{2} I_2$ specifically because the partial trace $\mathrm{Tr}_B$ discards the off-diagonal two-qubit entanglement block.
- **Co-Present Coordinates Across the Shared Scene**: That discarded entanglement block is exposed by the partial transpose $\rho^{T_B}$ and its negative quadratic witness $v^T \rho^{T_B} v = -1 < 0$ (Observation 2), which separates `'bell'` ($-1$) from `'classical'` ($0$) and `'product'` ($0$). In relativistic deep-space radio-science tomography (`relativistic_ephemeris_and_lensing_tomography.py`), endpoint-support shift $A\setminus B = \{\mathrm{Earth}_{\mathrm{emit}}\}, B\setminus A = \{\mathrm{Earth}_{\mathrm{recv}}\}$ produces Voyager 1's `16.022 h` one-light-day boundary gap, $(\partial_\omega - \omega^{-1})\varphi = (p-1)T_\phi$ separates weak-field GR delay from cold-plasma column, and DE440's 70-body `115.5 km` SSB offset drops `88.2%` to `13.6 km` upon adjoining 10 archived KBO systems.
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x75 = 0x0A` (`0x0A (LF)`) satisfies `117 + 10 = 127` with bit weight `5 + 2 = 7`.
  - **Bitwise Upper-Mirror & Case-Bit Duality (`LAT-U`)**: Complementing uppercase `'U'` (`0x55` = 85) across the 7-bit wall gives `0x7F ^ ord('U') = 0x2A` (`'*'`, decimal 42; `85 + 42 = 127`) — multiplication star `*` (`0x2A`), pairing step coordinate `'U'` with multiplicative scaling `'*'`. Meanwhile, because bit 5 (`0x20` = 32) of `'U'` (`0b1010101`) is `0` (`85 & 32 = 0`), the exact carry decomposition $\mathrm{upper} + 32 = (\mathrm{upper} \oplus 32) + 2(\mathrm{upper} \mathbin{\&} 32)$ has vanishing carry, forcing integer subtraction and bitwise XOR to coincide: `ord('u') - ord('U') = ord('u') ^ ord('U') = 32` (`0x20`).
  - **Selective-Null Matrix ($C \cdot E = 0$)**: On the $4 \times 4$ density matrix $\rho_{AB}$, the partial trace $\mathrm{Tr}_B$ annihilates all 12 trace-zero and off-diagonal ancilla correlations ($\ker(\mathrm{Tr}_B)$), collapsing `'bell'` and `'classical'` into a 2-state fiber ($|H| = 2, U = 1, M(x) = 2$) until Observation 2 ($\rho^{T_B}$) closes the fiber to 1.

### Scientific Natures, Case Considerations & Common `LingCode` (`u / U`)

- **Uppercase Scientific & Structural Nature**: Internal/potential energy $U$, expanded measurement uncertainty $U(x) = k\,u(x)$ (SI §5.4.5), unitary operator $U^* U = I$, and `[7,4,3]` LENS codeword `'U' = 0x55`.
- **Lowercase Scientific & Local Nature**: Standard measurement uncertainty $u(x)$ (SI §5.4.5), canonical integer coordinate $u \in \mathbb{Z}$, atomic mass unit $\mathrm{u}$ (`Da`), and C++ ASCII micro fallback `us` ($10^{-6}\,\mathrm{s}$).
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](../07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: Case-invariant `[7,4,3]` center `0x55` (`'U'=0x55, s=0` $\leftrightarrow$ `'u'=0x75, s=6`), paired with `'*'` (`0x2A`) via `'U' ^ '*' = 0x7F`; C++ `1us` forms a 3-carrier micro triangle with `U+00B5 µs` and `U+03BC μs`.
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 06 · Description](00_DESCRIPTION_ATLAS.md)**; equation scene(s): `interaction_constitution:ancilla_counterexample` ([Field 06 · Description](00_DESCRIPTION_ATLAS.md)).

## 4. Ambiguity Resolution, Boundary Cases & Scope Limits

- **Distinguishability Partition (`interaction_constitution:ancilla_counterexample`, $|K| = 3$)**: Evaluating Observation 1 at anchor `('bell', ((1/2, 0, 0, 1/2), (0, 0, 0, 0), (0, 0, 0, 0), (1/2, 0, 0, 1/2)))` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 1$ states ($M(x) = 2$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = 1$ across $[-1, 1]$):

$$U(x; a) + E(x; a) = 1 + 1 = 2 = M(x), \qquad \frac{1}{2} + \frac{1}{2} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `('bell', ((1/2, 0, 0, 1/2), (0, 0, 0, 0), (0, 0, 0, 0), (1/2, 0, 0, 1/2)))`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 1, 0, 1)` (summing to `|K| = 3`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor); `U_min = 0 < U_max = 1` (mixed regular/singular rank-drop seam across `K`). Product states already have null primary aliasing (`U = 0`), whereas Bell/ancilla-entangled states share identical single-party reduced density matrices (`U = 1`) until joint two-subsystem correlation is read. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `6` marginal output combinations, only `3` occur on valid states, leaving **`|N(R)| = 3` impossible joint pairs** (for instance `(((1/2, 0), (0, 1/2)), (((1, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0)), 0)), (((1, 0), (0, 0)), (((1/2, 0, 0, 0), (0, 0, 1/2, 0), (0, 1/2, 0, 0), (0, 0, 0, 1/2)), -1))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:ancilla_counterexample` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 3$ inadmissible `(Obs 1, Obs 2)` pairs (`6 - 3 = 3`). Minimal cross-boundary interaction requires `1` bit(s) from Observation 2 ($\lceil \log_2(2) \rceil = 1$ across $U \in [0, 1]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:ancilla_counterexample` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:ancilla_counterexample`, Observation 1 fiber size reaches `|H(p)| <= 2` (with `U(x; a) = 1` here and `U <= 1` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:ancilla_counterexample`).
- **Additional Domain Note**: Case-scope guard for `LAT-U` (`'u'` vs. `'U'`): case-insensitive folding merges upper-level operator or matrix symbols (`'U'`) with lower-level scalar parameters (`'u'`), so `'u'` and `'U'` remain distinct tokens unless explicitly quotiented on `interaction_constitution:ancilla_counterexample`.
- **Verified Equation Domains**:
  - **`interaction_constitution:ancilla_counterexample`** (`|K| = 3`, distinct outputs `|I(p)| x |I(f)| = 2 x 3 = 6`, `|A(R)| = 3` attained pairs, impossible joint pairs `|N(R)| = 3`): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [0, 1]`, `M(x) in [2, 2]`, `D in [-1, 1]`. Anchor `('bell', ((1/2, 0, 0, 1/2), (0, 0, 0, 0), (0, 0, 0, 0), (1/2, 0, 0, 1/2)))` -> Obs 1 = `((1/2, 0), (0, 1/2))`, Obs 2 = `(((1/2, 0, 0, 0), (0, 0, 1/2, 0), (0, 1/2, 0, 0), (0, 0, 0, 1/2)), -1)` (`|H(p)| = 2`, `E = 1`, `|H(Omega)| = 1`, `U = 1`, `M(x) = 2`, `D = 1`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`LAT-U`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 1` excluded (distinct from 7-bit complement `0x7F ^ 0x75 = 0x0A` = `0x0A (LF)`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 1` unresolved (`U in [0, 1]`, `U + E = 2 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 3$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 3 \hookrightarrow K'$; 12-bit vector `0x15D` (`64/4096` closures, key `A0_SINGLETON_JOINT`, `A2_EVEN_PARITY_INDEX`, `A3_INTERIOR_SLOT`, `A6_HAS_FORBIDDEN_JOINT_PAIRS`, `A8_OBS2_DETERMINES_OBS1`; attribute `A1_PRINTABLE_MIRROR` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 5. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 06 · Description](00_DESCRIPTION_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`GR-upsilon`](../07_LINGCODE/GR_20_UPSILON_DOSSIER.md) ($\upsilon/\Upsilon$, four-way Latin vowel-consonant ancestor)
- **Companion Operations**: Set Union, Unattained Output Set, Unit Action ([Operator Symbology Atlas](../../OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))
- **Primary Integer & Combinatorial Invariants**: Canonical signed integer enumeration $u \in \mathbb{Z}$, ternary cover counts $W(3,n,2)$, tetrahedral numbers $\binom{n+2}{3}$
- **Complementary & Kernel Invariants**: Excluded nonzero-syndrome walks, base-$p$ addition carry counts

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('bell', ((1/2, 0, 0, ... , 0, 0, 1/2)))` in `interaction_constitution:ancilla_counterexample` ($|K| = 3$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 2$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:ancilla_counterexample`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`LAT-U`)**: What observable $O(\text{role}; x)$ and variation law does `LAT-U` evaluate on `interaction_constitution:ancilla_counterexample`, and how does its 7-bit mirror `0x7F ^ 0x75` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ and $E(x; a) = |K| - |H(p)| = 3 - 2 = 1$, with $1 + 1 = 2 = M(x)$ (`1/2 + 1/2 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 6$ marginal grid combinations, $|A(R)| = 3$ occur, leaving **$|N(R)| = 3$** impossible joint output pairs.
- **Answer 3**: `LAT-U` evaluates `O(U; state) = Tr_B(rho_AB) vs partial transpose rho^(T_B); Pauli transpose parity (-1)^wt(x & z) on F_2^8` with variation law `Tr_B('bell') == Tr_B('classical') == I_2/2 (U = 1); symplectic inner product splits 256 Paulis into 136 bosonic + 120 fermionic`. Its 7-bit ASCII mirror is `0x7F ^ 0x75 = 0x0A` (`10` = `0x0A (LF)`, `117 + 10 = 127`, bit weight `5 + 2 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 1`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [LAT-T (t/T)](LAT_T_DOSSIER.md) · **[Field 06 · Description](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [GR-08 (θ/Θ)](GR_08_THETA_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
