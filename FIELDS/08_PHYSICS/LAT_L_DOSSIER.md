# `LAT-L` (`l / L`) — Inductive Linkage, Logarithm & Least Common Multiple

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 08 · Physics](README.md)** · ← [LAT-E (e/E)](LAT_E_DOSSIER.md) \| [LAT-S (s/S)](LAT_S_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`LAT-L`)**: The line/locality constant `L` (graph Laplacian `L = B W B^T` and `ln 2` in coupled constant laws) maps under `0x7F` directly onto `'3'` (`51`), the 1st omitted decimal cut in `{3,6,9}` partitioning local states (`[0,1,2]`) from global projection (`[4,5]`).
- **7-Bit Complement & Parity Geometry**: `0x6C` ('l') $\oplus \mathtt{0x7F} = \mathtt{0x13}$ (DC3; `108 + 19 = 127`, bit-weights `4 + 3 = 7`) — distinct from carrier exclusion ($E = 2$).
- **Concrete Picture (`LAT-L` on `quantum context return`)**: Along the equator `z = 0` of the 7-point Bloch cross, longitudinal measurement sees one 5-fold blur `{0, +X, -X, +Y, -Y}`; transverse coherence `L` (`(x/2, -y/2)`) separates all four phase directions from the maximally mixed center `(0, 0)`.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`LAT-L`** | Treats `l / L` as an unanchored variable label independent of its ASCII parity seat; measures diagonal `z`-axis populations alone, omitting transverse `(x, y)` phase coherence. | Pairs diagonal `z`-populations with transverse `(x/2, -y/2)` coherence (`U -> 0`); characterizes discrete diffusion and spectral graph Laplacians where the constant nullmode `L * 1 = 0` maintains global conservation across local edge differences. |

- **Minimal Executable Witness (`interaction_constitution:quantum_context_return`, $|K| = 7$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `('quantum', 0, 0, 0)` retains $|H(p)| = 5$ compatible candidates (`1` reference state + **$U = 4$ unresolved aliases**) and leaves **$E = 2$ excluded states** ($U + E = 4 + 2 = 6 = M(x)$), with **$|N(R)| = 8$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 4$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "LAT-L"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('quantum', 0, 0, 0)` | `(1/2, 1/2)` | `(0, 0)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('quantum', 1, 0, 0)` | `(1/2, 1/2)` | `(1/2, 0)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('quantum', 0, 0, 1)` | `(1, 0)` | `(0, 0)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('quantum', 0, 0, -1)` | `(0, 1)` | `(0, 0)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`LAT-L`) |
|---|---|
| **Identifier & Notation** | `LAT-L` (l / L) — **Inductive Linkage, Logarithm & Least Common Multiple** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x6C` (`108`, `0b1101100`, 4-bit codeword `1011`) $\leftrightarrow$ `0x13` (`19` = `0x13 (DC3)`; `108 + 19 = 127`, bit weight `4 + 3 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:quantum_context_return` ($\lvert K \rvert = 7$, $\lvert H(p) \rvert \in [1, 5]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('quantum', 0, 0, 0)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(x, y, z) in K_Bloch (\|K\| = 7) & coupled constant l = ln(2)` \| **Evaluation**: `O(L; x, y, z) = (x/2, -y/2) (transverse line coherence paired with longitudinal z)` \| **Difference**: `Delta(L; (x, y, 0), (dx, dy, 0)) = (dx/2, -dy/2) resolving the 5-state z = 0 equatorial fiber` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:quantum_context_return` into `3` primary classes ($\lvert H(p)\rvert \in [1, 5]$). Retain the state/history required to determine future outputs through delay or memory. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s((1/2, 1/2)) = ('quantum', 0, 0, 0)$ ($q \circ s = \mathrm{id}$ across `3` classes of `interaction_constitution:quantum_context_return`). |
| **Kernel Residual ($\ker(q; s)$)** | Kernel fiber $x - s(q(x)) \in \ker(q; s)$ ($U \in [0, 4]$ aliases, complementary reading `(0, 0)`); A constitutive memory kernel or internal state is not reconstructed from present intensity alone. |
| **Annihilator ($C \cdot E = 0$) & Closure** | In `quantum_context_return`, the $z$-axis projection applies $C_{\mathrm{LAT\text{-}L}} = \begin{pmatrix} 0 & 0 & 1 \end{pmatrix}$ to $(x, y, z)^T$, annihilating the 2D transverse plane $B_{\mathrm{LAT\text{-}L}} = \mathrm{span}(e_x, e_y)$ ($C B = 0$). \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (adjoin Obs 2 to set $U = 0$; aliases $U=4$, excluded $E=2$, $U+E=6$, forbidden joint pairs $\lvert N(R) \rvert = 8$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Natural logarithm $\ell = \ln 2$ in Coupled Constant Law 0, prefix least common multiple $\mathrm{lcm}(1, \dots, n)$, tetrahedral slice index \| **Complementary**: Greatest common divisor $\gcd(a,b)$ dual to $\mathrm{lcm}(a,b)$ via $a b = \gcd(a,b)\,\mathrm{lcm}(a,b)$ \| `python3 methodologies/implicative_math_engine.py --lookup "LAT-L"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 08 · Physics](00_PHYSICS_ATLAS.md)** ($\mathcal{E}_{\mathrm{phys}}$ — Constitutive Port-Hamiltonian, Gauge/EM, Relativistic, Thermal, Quantum & 7-Axis SI Physics + Non-Von-Neumann Substrate; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x00` ORIGIN `NUL` (`0000000`, wt-0 vacuum / passive equilibrium datum) $\leftrightarrow$ `0x7F` WHOLE `DEL` (`1111111`, wt-7 all-axes conservation closure + `[8,4,4]` $C_8 = C_8^\perp$), 7-bit complement shell `VACUUM / ORIGIN` (`0x00 = 0000000`, zero-holonomy & passive equilibrium) $\leftrightarrow$ `EMBEDDED / WHOLE` (`0x7F = 1111111`, 7-axis SI & `[8,4,4]` conservation closure); co-hosted field peers: [`LAT-C`](LAT_C_DOSSIER.md), [`LAT-E`](LAT_E_DOSSIER.md), [`LAT-S`](LAT_S_DOSSIER.md), [`LAT-Z`](LAT_Z_DOSSIER.md), [`GR-beta`](GR_02_BETA_DOSSIER.md), [`GR-lambda`](GR_11_LAMBDA_DOSSIER.md), [`GR-phi`](GR_21_PHI_DOSSIER.md), [`GR-omega`](GR_24_OMEGA_DOSSIER.md))
- **Family & Kind**: `L` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `l` (`U+006C` = 108, 7-bit `0x6C`), `L` (`U+004C` = 76, 7-bit `0x4C`)
- **Case & Bitwise Arithmetic**: `ord('l') - ord('L') = 108 - 76 = 32`, `ord('l') ^ ord('L') = 32` (`0x20`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 108 = 128*0 + (76 ^ 32)` (`low7 = 0x6C = 0b1101100`, `syndrome = 6`, `codeword = 0x4C`, `coset_leader = 0x20`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x6C = 0x13` (`19` = `0x13 (DC3)`, `0b0010011`, `cw = 0x33`, `syn = 6`, `leader = 0x20`; `108 + 19 = 127`, bit weight `4 + 3 = 7`)
- **Systems Role**: Characterizes magnetic inductive storage L i^2 / 2 and longitudinal Bloch persistence alongside the natural logarithm ln 2 in coupled zeta identities and lcm period lattices ('L' ^ '3' = 0x7F).
- **Constant & SI Bindings**: Coupled-constant slots: `ell`; Physical constant serializations: `none`.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: In `quantum_context_return` ($|K|=7$) and `rlc_mechanical_return` ($L i^2 / 2$), inductive linkage (`LAT-L`) arises from conservative phase and magnetic inertia resisting instantaneous port collapse. On the active $(s-1)\times(s-1)$ path Laplacian $L_{s-1}$ (`dirichlet_greens_carry_and_schur_memory.py`), the centered discrete Dirichlet Green's kernel $T_+(s) = 2K_+(s)(I_{s-1} - J_{s-1}/s)$ has exact bounded-integer inverse $2s\,T_+(s)^{-1} = (I_{s-1} + J_{s-1})L_{s-1}$ with universal unit trace $\operatorname{tr}(T_+(s)^{-1}) = 1$ for every $s \ge 2$. In Constant Equation 0 ($96 S - 9\zeta + 4\pi^2 \ell - 4\ell^3 - 24\pi G = 0$), `LAT-L` ($\ell$) carries the cubic logarithmic defect $4\pi^2 \ell - 4\ell^3$.
- **Co-Present Coordinates Across the Shared Scene**: In `quantum_context_return`, `LAT-L` shares the 7-state Bloch carrier with [`LAT-E`](LAT_E_DOSSIER.md), [`GR-theta`](../06_DESCRIPTION/GR_08_THETA_DOSSIER.md), [`GR-psi`](../04_NUMERALS_AND_CODES/GR_23_PSI_DOSSIER.md), and [`GR-omega`](GR_24_OMEGA_DOSSIER.md): the longitudinal projection $(\frac{1+z}{2}, \frac{1-z}{2})$ leaves the equatorial coherence fiber $(x/2, -y/2)$ of size 5 at $z=0$, which Observation 2 resolves into singletons.
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x6C = 0x13` (`0x13 (DC3)`) satisfies `108 + 19 = 127` with bit weight `4 + 3 = 7`.
  - **Bitwise Upper-Mirror & Case-Bit Duality (`LAT-L`)**: Complementing uppercase `'L'` (`0x4C` = 76) across the 7-bit wall gives `0x7F ^ ord('L') = 0x33` (`'3'`, decimal 51; `76 + 51 = 127`) — syndrome-rank digit `3` (`0x33`), pairing linkage `'L'` with `[7,4,3]` check co-dimension and minimum distance `'3'`. Meanwhile, because bit 5 (`0x20` = 32) of `'L'` (`0b1001100`) is `0` (`76 & 32 = 0`), the exact carry decomposition $\mathrm{upper} + 32 = (\mathrm{upper} \oplus 32) + 2(\mathrm{upper} \mathbin{\&} 32)$ has vanishing carry, forcing integer subtraction and bitwise XOR to coincide: `ord('l') - ord('L') = ord('l') ^ ord('L') = 32` (`0x20`).
  - **Selective-Null Matrix ($C \cdot E = 0$)**: In `quantum_context_return`, the $z$-axis projection applies $C_{\mathrm{LAT\text{-}L}} = \begin{pmatrix} 0 & 0 & 1 \end{pmatrix}$ to $(x, y, z)^T$, annihilating the 2D transverse plane $B_{\mathrm{LAT\text{-}L}} = \mathrm{span}(e_x, e_y)$ ($C B = 0$).

### Scientific Natures, Case Considerations & Common `LingCode` (`l / L`)

- **Uppercase Scientific & Structural Nature**: Lagrangian $L = T - V$, inductance $L$ (`Li^2/2`), length dimension $\mathrm{L}$, graph Laplacian $L$, litre $\mathrm{L}$, principal/multivalued $\mathrm{Ln}\,z$, and codeword `'L' = 0x4C`.
- **Lowercase Scientific & Local Nature**: Logarithmic constant $\ell = \ln 2$, orbital angular momentum $l$, litre $\mathrm{l}$ (`l ^ L = 0x20` with zero SI scale change), and dynamic `rx` lane $L$.
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](../07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: Case-invariant `[7,4,3]` center `0x4C` (`'L'=0x4C, s=0` $\leftrightarrow$ `'l'=0x6C, s=6`), paired across `0x7F` with `'3'`/`γ` (`0x33`); SI permits both `l` and `L` for $10^{-3}\,\mathrm{m}^3$, refuting naive case-to-scale descent.
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 08 · Physics](00_PHYSICS_ATLAS.md)**; equation scene(s): `interaction_constitution:quantum_context_return` ([Field 08 · Physics](00_PHYSICS_ATLAS.md)).

## 4. Ambiguity Resolution, Boundary Cases & Scope Limits

- **Distinguishability Partition (`interaction_constitution:quantum_context_return`, $|K| = 7$)**: Evaluating Observation 1 at anchor `('quantum', 0, 0, 0)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 5 - 1 = 4$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 2$ states ($M(x) = 6$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = 3$ across $[-5, 3]$):

$$U(x; a) + E(x; a) = 4 + 2 = 6 = M(x), \qquad \frac{4}{6} + \frac{2}{6} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `('quantum', 0, 0, 0)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 4, 2, 0)` (summing to `|K| = 7`) exhibits `E_12(x) = 0` (total union cover `H(p) union H(f) = K` — every state matches at least one observation); `U_min = 0 < U_max = 4` (mixed regular/singular rank-drop seam across `K`). Across the 7-point Bloch cross, Pauli-Z and Pauli-X axes cover the origin so `E_12(x) = 0` at the center (`xor_gap = 1`), while off-axis states jump up to `U = 4` until complementary Pauli readings intersect at `|H(Omega)| = 1`. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: Neither observation alone determines the other; only their joint intersection $H(x; \{0\}) \cap H(x; \{1\})$ closes ambiguity. Out of `15` marginal output combinations, only `7` occur on valid states, leaving **`|N(R)| = 8` impossible joint pairs** (for instance `((1, 0), (1/2, 0)), ((1, 0), (-1/2, 0))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:quantum_context_return` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 8$ inadmissible `(Obs 1, Obs 2)` pairs (`15 - 7 = 8`). Minimal cross-boundary interaction requires `3` bit(s) from Observation 2 ($\lceil \log_2(5) \rceil = 3$ across $U \in [0, 4]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:quantum_context_return` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:quantum_context_return`, Observation 1 fiber size reaches `|H(p)| <= 5` (with `U(x; a) = 4` here and `U <= 4` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:quantum_context_return`).
- **Additional Domain Note**: Case-scope guard for `LAT-L` (`'l'` vs. `'L'`): case-insensitive folding merges upper-level operator or matrix symbols (`'L'`) with lower-level scalar parameters (`'l'`), so `'l'` and `'L'` remain distinct tokens unless explicitly quotiented on `interaction_constitution:quantum_context_return`.
- **Verified Equation Domains**:
  - **`interaction_constitution:quantum_context_return`** (`|K| = 7`, distinct outputs `|I(p)| x |I(f)| = 3 x 5 = 15`, `|A(R)| = 7` attained pairs, impossible joint pairs `|N(R)| = 8`): `|H(p)| in [1, 5]`, `|H(f)| in [1, 3]`, `|H(Omega)| in [1, 1]`, `U in [0, 4]`, `M(x) in [6, 6]`, `D in [-5, 3]`. Anchor `('quantum', 0, 0, 0)` -> Obs 1 = `(1/2, 1/2)`, Obs 2 = `(0, 0)` (`|H(p)| = 5`, `E = 2`, `|H(Omega)| = 1`, `U = 4`, `M(x) = 6`, `D = 3`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`LAT-L`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 2` excluded (distinct from 7-bit complement `0x7F ^ 0x6C = 0x13` = `0x13 (DC3)`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 4` unresolved (`U in [0, 4]`, `U + E = 6 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 8$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 7 \hookrightarrow K'$; 12-bit vector `0x059` (`16/4096` closures, key `A0_SINGLETON_JOINT`, `A3_INTERIOR_SLOT`, `A6_HAS_FORBIDDEN_JOINT_PAIRS`; attribute `A1_PRINTABLE_MIRROR` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 5. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 08 · Physics](00_PHYSICS_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`GR-lambda`](GR_11_LAMBDA_DOSSIER.md) ($\lambda/\Lambda$, magnetic flux linkage & Carmichael unit exponent)
- **Companion Operations**: Graph Laplacian, Logarithm ($\ln$), Least Common Multiple ($\mathrm{lcm}$), Linear Map ([Operator Symbology Atlas](../../OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))
- **Primary Integer & Combinatorial Invariants**: Natural logarithm $\ell = \ln 2$ in Coupled Constant Law 0, prefix least common multiple $\mathrm{lcm}(1, \dots, n)$, tetrahedral slice index
- **Complementary & Kernel Invariants**: Greatest common divisor $\gcd(a,b)$ dual to $\mathrm{lcm}(a,b)$ via $a b = \gcd(a,b)\,\mathrm{lcm}(a,b)$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('quantum', 0, 0, 0)` in `interaction_constitution:quantum_context_return` ($|K| = 7$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 5$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:quantum_context_return`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`LAT-L`)**: What observable $O(\text{role}; x)$ and variation law does `LAT-L` evaluate on `interaction_constitution:quantum_context_return`, and how does its 7-bit mirror `0x7F ^ 0x6C` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 5 - 1 = 4$ and $E(x; a) = |K| - |H(p)| = 7 - 5 = 2$, with $4 + 2 = 6 = M(x)$ (`4/6 + 2/6 = 1`).
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 15$ marginal grid combinations, $|A(R)| = 7$ occur, leaving **$|N(R)| = 8$** impossible joint output pairs.
- **Answer 3**: `LAT-L` evaluates `O(L; x, y, z) = (x/2, -y/2) (transverse line coherence paired with longitudinal z)` with variation law `Delta(L; (x, y, 0), (dx, dy, 0)) = (dx/2, -dy/2) resolving the 5-state z = 0 equatorial fiber`. Its 7-bit ASCII mirror is `0x7F ^ 0x6C = 0x13` (`19` = `0x13 (DC3)`, `108 + 19 = 127`, bit weight `4 + 3 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 2`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [LAT-E (e/E)](LAT_E_DOSSIER.md) · **[Field 08 · Physics](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [LAT-S (s/S)](LAT_S_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
