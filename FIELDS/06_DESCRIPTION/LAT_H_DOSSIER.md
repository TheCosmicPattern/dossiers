# `LAT-H` (`h / H`) — Parity-Check Syndrome, Compatible Horizon & Planck Action

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 06 · Description](README.md)** · ← [Field 06 Atlas](00_DESCRIPTION_ATLAS.md) \| [LAT-T (t/T)](LAT_T_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`LAT-H`)**: `'H'` (`72`, complementing `'7'` `55` via `0x7F`) unites Cauchy's flat horizon (`t = 0` in `regular_lift_counterexample`), calibrated parity-run balance `bits(u)_k ^ r_k ^ delta_k = 0` (`H(bits(u)) ^ H(r) ^ H(delta) = 0`, where `m = 21` arrival parity has collective algebraic degree `> 3`), and the unimodular `16x16` `H + Prime` valuation matrix (`|det H_16| = 1`) after adjoining composite/zero rows `(9, 10, 12, 14, 15, 0)`.
- **7-Bit Complement & Parity Geometry**: `0x68` ('h') $\oplus \mathtt{0x7F} = \mathtt{0x17}$ (ETB; `104 + 23 = 127`, bit-weights `3 + 4 = 7`) — distinct from carrier exclusion ($E = 7$).
- **Concrete Picture (`LAT-H` on `regular lift counterexample`)**: For Cauchy's flat curve `exp(-1/t^2)`, every derivative at `t = 0` vanishes while `t != 0` merges `+-t` until `sgn(t)` is read. Across `7! = 5,040` column permutations of `H_3`, binary parity yields `30` distinct `F_2` kernels (`172` intersections, splitting into two 15-system `A_7`-halves with `PG(3,2)` cross-incidence) vs `840` rational `Q_sigma` calibration projectors, while accumulating raw multi-hop syndromes **first** zips nonlinear coset leaders via the projective-line Schreier 2-cocycle `kappa_H(s, t) = e_s ^ e_t ^ e_(s ^ t)`.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`LAT-H`** | Treats `h / H` as an unanchored variable label independent of its ASCII parity seat; extrapolates from local smooth derivatives across a flat singular locus where rank drops. | Detects singular loci in continuation solvers, inverts 16-address bit-plus-prime valuation channels unimodularly over `Z`, and calibrates `[8,4,4]` parity checks. |

- **Minimal Executable Witness (`interaction_constitution:regular_lift_counterexample`, $|K| = 9$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `('lift', -4)` retains $|H(p)| = 2$ compatible candidates (`1` reference state + **$U = 1$ unresolved aliases**) and leaves **$E = 7$ excluded states** ($U + E = 1 + 7 = 8 = M(x)$), with **$|N(R)| = 6$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 1$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "LAT-H"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('lift', -4)` | `('exp', -1/16)` | `('unique', -1)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('lift', 4)` | `('exp', -1/16)` | `('unique', 1)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('lift', -3)` | `('exp', -1/9)` | `('unique', -1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('lift', -2)` | `('exp', -1/4)` | `('unique', -1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`LAT-H`) |
|---|---|
| **Identifier & Notation** | `LAT-H` (h / H) — **Parity-Check Syndrome, Compatible Horizon & Planck Action** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x68` (`104`, `0b1101000`, 4-bit codeword `0111`) $\leftrightarrow$ `0x17` (`23` = `0x17 (ETB)`; `104 + 23 = 127`, bit weight `3 + 4 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:regular_lift_counterexample` ($\lvert K \rvert = 9$, $\lvert H(p) \rvert \in [1, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('lift', -4)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `t in {-4..4} under exp(-1/t^2), parity calibration bits(u)_k ^ r_k ^ delta_k = 0, & S_7 30-kernel PG(3,2) / Schreier zipper kappa_H` \| **Evaluation**: `O(H; t) = 0 if t == 0 else ('exp', -1/t^2); H(bits(u)) ^ H(r) ^ H(delta) = 0 & kappa_H(s, t) = e_s ^ e_t ^ e_(s ^ t)` \| **Difference**: `f(t) = f(-t) with d^n f/dt^n(0) = 0; 5040/168 = 30 F_2 kernels (15 + 15 PG(3,2)) vs 840 Q_sigma charts; 37,376 Schreier triples` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:regular_lift_counterexample` into `5` primary classes ($\lvert H(p)\rvert \in [1, 2]$). Restrict a trajectory to the admitted boundary; retain traces needed for a global extension. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s(('exp', -1/16)) = ('lift', -4)$ ($q \circ s = \mathrm{id}$ across `5` classes of `interaction_constitution:regular_lift_counterexample`). |
| **Kernel Residual ($\ker(q; s)$)** | Kernel fiber $x - s(q(x)) \in \ker(q; s)$ ($U \in [0, 1]$ aliases, complementary reading `('unique', -1)`); A geometry or code horizon does not automatically have relativistic causal semantics. |
| **Annihilator ($C \cdot E = 0$) & Closure** | On $\mathbb{F}_2^7$, the parity-check matrix $H_{3 \times 7}$ annihilates the 4-dimensional codeword subspace $B_{\mathrm{code}} = \mathrm{im}(G^T)$ ($H B_{\mathrm{code}} = 0$); in `regular_lift_counterexample`, $t \mapsto t^2$ applies the parity null $t \leftrightarrow -t$. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (adjoin Obs 2 to set $U = 0$; aliases $U=1$, excluded $E=7$, $U+E=8$, forbidden joint pairs $\lvert N(R) \rvert = 6$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: `[7,4,3]` Hamming weight enumerator $1 + 7 z^3 + 7 z^4 + z^7$, phase offset $h$, dyadic powers $2^n$ \| **Complementary**: Binary Gaussian binomial $[r, 2]_2$ Fano line counts, non-codeword nonzero-syndrome cosets \| `python3 methodologies/implicative_math_engine.py --lookup "LAT-H"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 06 · Description](00_DESCRIPTION_ATLAS.md)** ($\mathcal{E}_{\mathrm{desc}}$ — Self-Referential Description (`[7,4,3] -> [8,4,4]` Parity Lift), `10+1` Tomography & Contact Receipts; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x4C` CHANNEL `'L'` (bits `{2:WHEN, 3:WHO, 6:WHY}`) $\leftrightarrow$ `0x33` FIELD `'3'` / `γ` (bits `{0:WHERE, 1:WHAT, 4:WHICH, 5:HOW}`), 7-bit complement shell `CHANNEL` (`'L' = 0x4C`, logarithmic/channel aperture) $\leftrightarrow$ `FIELD` (`'3' = γ = 0x33`, 3-check syndrome surface); co-hosted field peers: [`LAT-T`](LAT_T_DOSSIER.md), [`LAT-U`](LAT_U_DOSSIER.md), [`GR-theta`](GR_08_THETA_DOSSIER.md), [`GR-sigma`](GR_18_SIGMA_DOSSIER.md))
- **Family & Kind**: `H` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `h` (`U+0068` = 104, 7-bit `0x68`), `H` (`U+0048` = 72, 7-bit `0x48`)
- **Case & Bitwise Arithmetic**: `ord('h') - ord('H') = 104 - 72 = 32`, `ord('h') ^ ord('H') = 32` (`0x20`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 104 = 128*0 + (120 ^ 16)` (`low7 = 0x68 = 0b1101000`, `syndrome = 5`, `codeword = 0x78`, `coset_leader = 0x10`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x68 = 0x17` (`23` = `0x17 (ETB)`, `0b0010111`, `cw = 0x07`, `syn = 5`, `leader = 0x10`; `104 + 23 = 127`, bit weight `3 + 4 = 7`)
- **Systems Role**: Defines the [7,4,3] parity-check matrix H and compatible state horizon H(x; J) while diagnosing flat-singularity lift failures exp(-1/t^2) and binding Planck's constant h ('H' ^ '7' = 0x7F).
- **Constant & SI Bindings**: Coupled-constant slots: `h`; Physical constant serializations: `h=6.62607015e-34 J s (exact)`.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: In `regular_lift_counterexample` ($|K|=9$ states $t \in \{-4..-1, 0, 1..4\}$ for $\exp(-1/t^2)$), the boundary horizon reading at $t \ne 0$ (`('exp', -1/t^2)`) is two-to-one because squaring $t^2$ discards the orientation sign $\mathrm{sgn}(t) \in \{-1, +1\}$, while at the rank-changing singularity $t = 0$ all derivatives vanish (Observation 1 `= 0`) and the compatible lift fiber expands to `('all-real')`. On the 16-address valuation chart (`integer_lattice_torsion_solver.py`), adjoining composite/zero rows `(9, 10, 12, 14, 15, 0)` to the 4 dyadic bit rows and 6 prime rows makes the $16 \times 16$ `H + Prime` matrix unimodular ($|\det H_{16}| = 1$) over $\mathbb{Z}$.
- **Co-Present Coordinates Across the Shared Scene**: In the Hamming `[7,4,3]` parity-check horizon $H$, the 16-word kernel $\ker(H)$ (`syndrome == 0`) is indexed by the 7 non-zero syndrome tracks (`bits(u)_k ^ r_k ^ delta_k = 0`), while across all $m = 21$ unordered syndrome pairs the nonlinear single-bit section forces collective $\mathbb{F}_2$ polynomial degree $> 3$; in `regular_lift_counterexample`, `LAT-H`'s discarded orientation sign $\mathrm{sgn}(t)$ is shared with [`LAT-T`](LAT_T_DOSSIER.md), and in infinite-Fock stabilizer decoding (`boson_fermion_stabilizer_and_symplectic_pauli.py`) thermal bosonic occupation vectors and Bernoulli fermionic Pauli masks share identical binary parity-check syndrome distributions $\Pr_B(Hn \equiv s) = \Pr_F(H\varepsilon \equiv s)$.
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x68 = 0x17` (`0x17 (ETB)`) satisfies `104 + 23 = 127` with bit weight `3 + 4 = 7`.
  - **Bitwise Upper-Mirror & Case-Bit Duality (`LAT-H`)**: Complementing uppercase `'H'` (`0x48` = 72) across the 7-bit wall gives `0x7F ^ ord('H') = 0x37` (`'7'`, decimal 55; `72 + 55 = 127`) — Fano block-length digit `7` (`0x37`), pairing parity-check matrix `'H'` directly with its `[7,4,3]` Hamming block length `'7'`. Meanwhile, because bit 5 (`0x20` = 32) of `'H'` (`0b1001000`) is `0` (`72 & 32 = 0`), the exact carry decomposition $\mathrm{upper} + 32 = (\mathrm{upper} \oplus 32) + 2(\mathrm{upper} \mathbin{\&} 32)$ has vanishing carry, forcing integer subtraction and bitwise XOR to coincide: `ord('h') - ord('H') = ord('h') ^ ord('H') = 32` (`0x20`).
  - **Selective-Null Matrix ($C \cdot E = 0$)**: On $\mathbb{F}_2^7$, the parity-check matrix $H_{3 \times 7}$ annihilates the 4-dimensional codeword subspace $B_{\mathrm{code}} = \mathrm{im}(G^T)$ ($H B_{\mathrm{code}} = 0$); in `regular_lift_counterexample`, $t \mapsto t^2$ applies the parity null $t \leftrightarrow -t$.

### Scientific Natures, Case Considerations & Common `LingCode` (`h / H`)

- **Uppercase Scientific & Structural Nature**: Parity-check matrix $H$, Hamiltonian $H(q,p)$, magnetic field strength $\mathbf{H}$, radiant exposure $H_{[a,b]} = \int_a^b E(t)\,\mathrm{d}t$, enthalpy $H$, and upright henry $\mathrm{H}$.
- **Lowercase Scientific & Local Nature**: Planck constant $h$ (`U+210E` $h$ vs. `U+210F` $\hbar$), step/window phase $h \in \{1..m\}$, and pinned linear contact $h_p(f)$.
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](../07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: `'H' ^ '7' = 0x7F` bridges `[7,4,3]` (`'7'` low nibble `0111`) to `[8,4,4]` (`'H'` low nibble `1000`); C++ `chrono` satisfies `F('%R') ^ F('%H:%M') = 0x48 = 'H'`, 8-letter parity words pivot on `'H'` (`0x48`), and `G_U(ψ) = 0x48 = 'H'`.
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 06 · Description](00_DESCRIPTION_ATLAS.md)**; equation scene(s): `interaction_constitution:regular_lift_counterexample` ([Field 06 · Description](00_DESCRIPTION_ATLAS.md)).

## 4. Ambiguity Resolution, Boundary Cases & Scope Limits

- **Distinguishability Partition (`interaction_constitution:regular_lift_counterexample`, $|K| = 9$)**: Evaluating Observation 1 at anchor `('lift', -4)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 7$ states ($M(x) = 8$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -5$ across $[-7, -5]$):

$$U(x; a) + E(x; a) = 1 + 7 = 8 = M(x), \qquad \frac{1}{8} + \frac{7}{8} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `('lift', -4)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 1, 3, 4)` (summing to `|K| = 9`) exhibits `U_min = 0 < U_max = 1` (mixed regular/singular rank-drop seam across `K`). Away from the origin (`t != 0`) the trajectory is injective (`U = 0`), whereas at the flat seam `t = 0` (`exp(-1/t^2)` vs `0`) value and all Taylor derivatives agree (`U = 1`) until global branch identity is adjoined. Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`).
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: Neither observation alone determines the other; only their joint intersection $H(x; \{0\}) \cap H(x; \{1\})$ closes ambiguity. Out of `15` marginal output combinations, only `9` occur on valid states, leaving **`|N(R)| = 6` impossible joint pairs** (for instance `(('exp', -1/16), ('all-real',)), (0, ('unique', -1))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:regular_lift_counterexample` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 6$ inadmissible `(Obs 1, Obs 2)` pairs (`15 - 9 = 6`). Minimal cross-boundary interaction requires `1` bit(s) from Observation 2 ($\lceil \log_2(2) \rceil = 1$ across $U \in [0, 1]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:regular_lift_counterexample` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:regular_lift_counterexample`, Observation 1 fiber size reaches `|H(p)| <= 2` (with `U(x; a) = 1` here and `U <= 1` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:regular_lift_counterexample`).
- **Additional Domain Note**: Case-scope guard for `LAT-H` (`'h'` vs. `'H'`): case-insensitive folding merges upper-level operator or matrix symbols (`'H'`) with lower-level scalar parameters (`'h'`), so `'h'` and `'H'` remain distinct tokens unless explicitly quotiented on `interaction_constitution:regular_lift_counterexample`.
- **Verified Equation Domains**:
  - **`interaction_constitution:regular_lift_counterexample`** (`|K| = 9`, distinct outputs `|I(p)| x |I(f)| = 5 x 3 = 15`, `|A(R)| = 9` attained pairs, impossible joint pairs `|N(R)| = 6`): `|H(p)| in [1, 2]`, `|H(f)| in [1, 4]`, `|H(Omega)| in [1, 1]`, `U in [0, 1]`, `M(x) in [8, 8]`, `D in [-7, -5]`. Anchor `('lift', -4)` -> Obs 1 = `('exp', -1/16)`, Obs 2 = `('unique', -1)` (`|H(p)| = 2`, `E = 7`, `|H(Omega)| = 1`, `U = 1`, `M(x) = 8`, `D = -5`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`LAT-H`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 7` excluded (distinct from 7-bit complement `0x7F ^ 0x68 = 0x17` = `0x17 (ETB)`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 1` unresolved (`U in [0, 1]`, `U + E = 8 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 6$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 9 \hookrightarrow K'$; 12-bit vector `0x279` (`64/4096` closures, key `A0_SINGLETON_JOINT`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A9_CODEWORD_743_UNION`; attribute `A1_PRINTABLE_MIRROR` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 5. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 06 · Description](00_DESCRIPTION_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`GR-eta`](../02_LOGIC_AND_COMPOSITION/GR_07_ETA_DOSSIER.md) ($\eta/\mathrm{H}$, two's-complement unit step & damping efficiency)
- **Companion Operations**: Parity-Check Syndrome ($H$), `[7,4,3]` Hamming Chart, Homology ([Operator Symbology Atlas](../../OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))
- **Primary Integer & Combinatorial Invariants**: `[7,4,3]` Hamming weight enumerator $1 + 7 z^3 + 7 z^4 + z^7$, phase offset $h$, dyadic powers $2^n$
- **Complementary & Kernel Invariants**: Binary Gaussian binomial $[r, 2]_2$ Fano line counts, non-codeword nonzero-syndrome cosets

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('lift', -4)` in `interaction_constitution:regular_lift_counterexample` ($|K| = 9$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 2$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:regular_lift_counterexample`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`LAT-H`)**: What observable $O(\text{role}; x)$ and variation law does `LAT-H` evaluate on `interaction_constitution:regular_lift_counterexample`, and how does its 7-bit mirror `0x7F ^ 0x68` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ and $E(x; a) = |K| - |H(p)| = 9 - 2 = 7$, with $1 + 7 = 8 = M(x)$ (`1/8 + 7/8 = 1`).
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 15$ marginal grid combinations, $|A(R)| = 9$ occur, leaving **$|N(R)| = 6$** impossible joint output pairs.
- **Answer 3**: `LAT-H` evaluates `O(H; t) = 0 if t == 0 else ('exp', -1/t^2); H(bits(u)) ^ H(r) ^ H(delta) = 0 & kappa_H(s, t) = e_s ^ e_t ^ e_(s ^ t)` with variation law `f(t) = f(-t) with d^n f/dt^n(0) = 0; 5040/168 = 30 F_2 kernels (15 + 15 PG(3,2)) vs 840 Q_sigma charts; 37,376 Schreier triples`. Its 7-bit ASCII mirror is `0x7F ^ 0x68 = 0x17` (`23` = `0x17 (ETB)`, `104 + 23 = 127`, bit weight `3 + 4 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 7`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Field 06 Atlas](00_DESCRIPTION_ATLAS.md) · **[Field 06 · Description](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [LAT-T (t/T)](LAT_T_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
