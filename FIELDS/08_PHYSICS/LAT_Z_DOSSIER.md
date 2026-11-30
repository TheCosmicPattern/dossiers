# `LAT-Z` (`z / Z`) — Integer Ring, Zero-Holonomy Loop & Modulo Mirror

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 08 · Physics](README.md)** · ← [LAT-S (s/S)](LAT_S_DOSSIER.md) \| [GR-02 (β/Β)](GR_02_BETA_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Misunderstanding Addressed, Intuition & Concrete Witness

- **Misunderstanding Addressed:** Inferring that the interior electric/magnetic field or radiative Poynting flux $E \times B$ is zero merely because the closed-loop boundary circulation $(\oint E \cdot \mathrm{d}l, \oint B \cdot \mathrm{d}l)$ vanishes.
- **Space Bridged:** Between a closed-loop boundary integral (`0` on every constant field) and interior field energy / Poynting flux `(E x B, (|E|^2 + |B|^2)/2)`.
- **Concrete Picture (`Zero Loop Integral, Nonzero Poynting Flux`):** Sum any constant field $(E, B)$ around the closed triangle with edge vectors `(2, 0), (-1, 1), (-1, -1)`: because the edge vectors sum to `(0, 0)`, the loop circulation is `(0, 0)` on **all 4 states** (`E = 0` excluded, `U = 3` unresolved aliases). Yet the interior Poynting flux and energy density `(E x B, (|E|^2 + |B|^2)/2)` take four distinct values `(0, 1/2), (1, 1), (2, 5/2), (0, 0)`, separating all four states completely.
- **Reason:** A closed polygon boundary operator annihilates every constant field identically ($\sum e_i = 0 \implies \sum E \cdot e_i = 0$), so vanishing holonomy puts all constant fields in $\ker(C_{\mathrm{loop}})$.
- **Failing Twin:** Concluding `E = B = 0` from `oint E . dl = 0` collapses `((2, 0), (0, 1))` (flux `2`, energy `5/2`) onto the vacuum `((0, 0), (0, 0))`.
- **7-Bit Complement & Parity Geometry:** `0x7A` (`'z'`) $\oplus \mathtt{0x7F} = \mathtt{0x05}$ (`ENQ`; `122 + 5 = 127`, bit-weights `5 + 2 = 7`) — fixed-width bitwise duality, distinct from carrier exclusion ($E = 0$).

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`LAT-Z`** | Treats `z / Z` as an unanchored variable label independent of its ASCII parity seat; infers zero interior field and zero radiative flux from a vanishing closed-loop boundary integral. | Separates vanishing closed-loop boundary circulation from interior radiative flux in finite-element electromagnetics and lattice gauge discretizations. |

- **Minimal Executable Witness (`interaction_constitution:holonomy_not_emission`, $|K| = 4$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `('constant-field', (1, 0),  ...  (-1, 1), (-1, -1)))` retains $|H(p)| = 4$ compatible candidates (`1` reference state + **$U = 3$ unresolved aliases**) and leaves **$E = 0$ excluded states** (active null boundary exclusion — all states satisfy Observation 1), with **$|N(R)| = 0$** forbidden joint pairs (free Cartesian product $A(R) = I_1 \times I_2$); adjoining Observation 2 drops unresolved aliases from $U = 3$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "LAT-Z"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('constant-field', (1, 0), (0, 0), ((2, 0), (-1, 1), (-1, -1)))` | `(0, 0)` | `(0, 1/2)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('constant-field', (1, 0), (0, 1), ((2, 0), (-1, 1), (-1, -1)))` | `(0, 0)` | `(1, 1)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same zero-boundary Obs 1, distinct interior Obs 2) |
| `('constant-field', (2, 0), (0, 1), ((2, 0), (-1, 1), (-1, -1)))` | `(0, 0)` | `(2, 5/2)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same zero-boundary Obs 1, distinct interior Obs 2) |
| `('constant-field', (0, 0), (0, 0), ((2, 0), (-1, 1), (-1, -1)))` | `(0, 0)` | `(0, 0)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same zero-boundary Obs 1, distinct interior Obs 2) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`LAT-Z`) |
|---|---|
| **Identifier & Notation** | `LAT-Z` (z / Z) — **Integer Ring, Zero-Holonomy Loop & Modulo Mirror** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x7A` (`122`, `0b1111010`, 4-bit codeword `1001`) $\leftrightarrow$ `0x05` (`5` = `0x05 (ENQ)`; `122 + 5 = 127`, bit weight `5 + 2 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:holonomy_not_emission` ($\lvert K \rvert = 4$, $\lvert H(p) \rvert \in [4, 4]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('constant-field', (1, 0), (0, 0), ((2, 0), (-1, 1), (-1, -1)))`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(E, B) over closed triangle edges ((2,0), (-1,1), (-1,-1)) (\|K\| = 4)` \| **Evaluation**: `O(Z; E, B) = (sum E . dl, sum B . dl) = (0, 0) (closed-loop zero circulation)` \| **Difference**: `Total boundary annihilator E = 0, \|H(p)\| = 4, U = 3; interior (E x B, (\|E\|^2+\|B\|^2)/2) separates all 4 states` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:holonomy_not_emission` into `1` primary classes ($\lvert H(p)\rvert \in [4, 4]$). Decide compatibility of the attained source and close only distinctions inert under continuations. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s((0, 0)) = ('constant-field', (1 ... 1), (-1, -1)))$ ($q \circ s = \mathrm{id}$ across `1` classes of `interaction_constitution:holonomy_not_emission`). |
| **Kernel Residual ($\ker(q; s)$)** | The constant interior field $(E, B)$ annihilated by closed-triangle circulation (`U = 3` aliases, `E = 0` excluded): all 4 states yield `(0, 0)` around the boundary while differing in interior Poynting flux $E \times B$ and energy $(\lVert E\rVert^2 + \lVert B\rVert^2)/2$. |
| **Annihilator ($C \cdot E = 0$) & Closure** | In `holonomy_not_emission` ($\lvert K\rvert=4$), the closed-polygon integral $C_{\mathrm{loop}}(E, B) = (\sum E \cdot e, \sum B \cdot e)$ applies a **total annihilator** ($C_{\mathrm{loop}} = 0$ on all constant fields) so $\lvert H(x; p)\rvert = 4$ and $U = 3, E = 0$; adjoining Observation 2 $(E \times B, \frac{1}{2}(\lvert E\rvert^2+\lvert B\rvert^2))$ resolves all 4 states to singletons ($\lvert H(\Omega)\rvert = 1, U = 0$). \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=3$, excluded $E=0$ (null boundary exclusion), $U+E=3$, forbidden joint pairs $\lvert N(R) \rvert = 0$ (free direct product)) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Third tetrahedral phase coordinate $Z$, identically zero holonomy sequence $0$, modular quadratic residue roots \| **Complementary**: Constant unit sequence $1$, Möbius poset inverse $\mu(n/d)[d \mid n]$ \| `python3 methodologies/implicative_math_engine.py --lookup "LAT-Z"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 08 · Physics](00_PHYSICS_ATLAS.md)** ($\mathcal{E}_{\mathrm{phys}}$ — Constitutive Port-Hamiltonian, Gauge/EM, Relativistic, Thermal, Quantum & 7-Axis SI Physics + Non-Von-Neumann Substrate; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x00` ORIGIN `NUL` (`0000000`, wt-0 vacuum / passive equilibrium datum) $\leftrightarrow$ `0x7F` WHOLE `DEL` (`1111111`, wt-7 all-axes conservation closure + `[8,4,4]` $C_8 = C_8^\perp$), 7-bit complement shell `VACUUM / ORIGIN` (`0x00 = 0000000`, zero-holonomy & passive equilibrium) $\leftrightarrow$ `EMBEDDED / WHOLE` (`0x7F = 1111111`, 7-axis SI & `[8,4,4]` conservation closure); co-hosted field peers: [`LAT-C`](LAT_C_DOSSIER.md), [`LAT-E`](LAT_E_DOSSIER.md), [`LAT-L`](LAT_L_DOSSIER.md), [`LAT-S`](LAT_S_DOSSIER.md), [`GR-beta`](GR_02_BETA_DOSSIER.md), [`GR-lambda`](GR_11_LAMBDA_DOSSIER.md), [`GR-phi`](GR_21_PHI_DOSSIER.md), [`GR-omega`](GR_24_OMEGA_DOSSIER.md))
- **Family & Kind**: `Z` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `z` (`U+007A` = 122, 7-bit `0x7A`), `Z` (`U+005A` = 90, 7-bit `0x5A`)
- **Case & Bitwise Arithmetic**: `ord('z') - ord('Z') = 122 - 90 = 32`, `ord('z') ^ ord('Z') = 32` (`0x20`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 122 = 128*0 + (120 ^ 2)` (`low7 = 0x7A = 0b1111010`, `syndrome = 2`, `codeword = 0x78`, `coset_leader = 0x02`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x7A = 0x05` (`5` = `0x05 (ENQ)`, `0b0000101`, `cw = 0x07`, `syn = 2`, `leader = 0x02`; `122 + 5 = 127`, bit weight `5 + 2 = 7`)
- **Systems Role**: Demonstrates that vanishing closed-loop circulation oint E . dl = 0 never implies zero interior Poynting flux while indexing poset zeta cumulation and mirroring modulo ('Z' ^ '%' = 0x7F).
- **Constant & SI Bindings**: None directly bound in the coupled-constant or SI serialization tables.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: In `holonomy_not_emission` ($|K|=4$ static uniform field states $(E, B) \in \{((1,0),(0,0)), ((1,0),(0,1)), ((2,0),(0,1)), ((0,0),(0,0))\}$ over the closed triangle `edges = ((2,0), (-1,1), (-1,-1))`), **every** state has vanishing closed-loop holonomy $(\oint E \cdot dl, \oint B \cdot dl) = (0, 0)$ (Observation 1) because $\sum e = (0,0)$. Thus `LAT-Z` (zero-holonomy loop & integer ring) proves on disk that **vanishing closed-loop circulation (zero holonomy) does not imply zero interior field or zero Poynting emission**.
- **Co-Present Coordinates Across the Shared Scene**: The non-zero Poynting cross-flux and energy density $(E \times B, \frac{1}{2}(|E|^2 + |B|^2))$ omitted by the zero loop integral (Observation 2: `(0, 1/2), (1, 1), (2, 5/2), (0, 0)`) stand co-present on the same four states with [`GR-phi`](GR_21_PHI_DOSSIER.md) (flux linkage).
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x7A = 0x05` (`0x05 (ENQ)`) satisfies `122 + 5 = 127` with bit weight `5 + 2 = 7`.
  - **Bitwise Upper-Mirror & Case-Bit Duality (`LAT-Z`)**: Complementing uppercase `'Z'` (`0x5A` = 90) across the 7-bit wall gives `0x7F ^ ord('Z') = 0x25` (`'%'`, decimal 37; `90 + 37 = 127`) — modular-remainder percent `%` (`0x25`), pairing integer ring `'Z'` directly with reduction modulo $m$ `'%'`. Meanwhile, because bit 5 (`0x20` = 32) of `'Z'` (`0b1011010`) is `0` (`90 & 32 = 0`), the exact carry decomposition $\mathrm{upper} + 32 = (\mathrm{upper} \oplus 32) + 2(\mathrm{upper} \mathbin{\&} 32)$ has vanishing carry, forcing integer subtraction and bitwise XOR to coincide: `ord('z') - ord('Z') = ord('z') ^ ord('Z') = 32` (`0x20`).
  - **Selective-Null Matrix ($C \cdot E = 0$)**: In `holonomy_not_emission` ($|K|=4$), the closed-polygon integral $C_{\mathrm{loop}}(E, B) = (\sum E \cdot e, \sum B \cdot e)$ applies a **total annihilator** ($C_{\mathrm{loop}} = 0$ on all constant fields) so $|H(x; p)| = 4$ and $U = 3, E = 0$; adjoining Observation 2 $(E \times B, \frac{1}{2}(|E|^2+|B|^2))$ resolves all 4 states to singletons ($|H(\Omega)| = 1, U = 0$).

### Scientific Natures, Case Considerations & Common `LingCode` (`z / Z`)

- **Uppercase Scientific & Structural Nature**: Partition function $Z = \sum \mathrm{e}^{-\beta E}$, electrical/wave impedance $Z$, atomic number $Z$, integer ring $\mathbb{Z}$, and SI prefix zetta $\mathrm{Z}$ (`10^{21}`).
- **Lowercase Scientific & Local Nature**: Complex variable $z = x + \mathrm{i}y$, cosmological redshift $z$, longitudinal Bloch coordinate $z$, and SI prefix zepto $\mathrm{z}$ (`10^{-21}`, $\Delta\exp = 42$ vs. `Z`).
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](../07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: `'Z' ^ '%' = 0x7F` pairs cyclic closure `Z` with modular `%` (`0x25`); `'Z'` (`0x5A`, ordinal 26) bounds the 26-letter ASCII block before the 6 post-`Z` structural slots `0x5B..0x60` (`[`, backslash, `]`, `^`, `_`, grave accent).
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 08 · Physics](00_PHYSICS_ATLAS.md)**; equation scene(s): `interaction_constitution:holonomy_not_emission` ([Field 08 · Physics](00_PHYSICS_ATLAS.md)).

## 4. Ambiguity Resolution, Boundary Cases & Scope Limits

- **Distinguishability Partition (`interaction_constitution:holonomy_not_emission`, $|K| = 4$)**: Evaluating Observation 1 at anchor `('constant-field', (1, 0), (0, 0), ((2, 0), (-1, 1), (-1, -1)))` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 4 - 1 = 3$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 0$ states ($M(x) = 3$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = 4$ across $[4, 4]$):

$$U(x; a) + E(x; a) = 3 + 0 = 3 = M(x), \qquad \frac{3}{3} + \frac{0}{3} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype I (`E = 0, |N(R)| = 0`) — Null Boundary Exclusion & Null Forbidden Pairs**: At anchor `('constant-field', (1, 0), (0, 0), ((2, 0), (-1, 1), (-1, -1)))`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 3, 0, 0)` (summing to `|K| = 4`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor); `E(x) = 0` (total boundary annihilation — zero states excluded by Obs 1); `|N(R)| = 0` (null forbidden joint pairs — free direct-product independence `A(R) = I_1 x I_2`). Closed-loop boundary circulation vanishes identically across all 4 states (`E = 0`, `|H(p)| = |K| = 4`, `|N(R)| = 0`), emptying both excluded shells while interior Poynting flux `E x B` and energy density separate the states in Observation 2. Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`).
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. All `4` marginal combinations occur (`|N(R)| = 0` — independent Cartesian product on `interaction_constitution:holonomy_not_emission`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 on `interaction_constitution:holonomy_not_emission` **first** to partition the carrier into fibers of size $\lvert H(p)\rvert \in [4, 4]$, **next** intersect with Observation 2 across the free product $\lvert N(R)\rvert = 0$ (`4` joint pairs, `0` cross-channel coupling overhead). Minimal cross-boundary interaction requires `2` bit(s) from Observation 2 ($\lceil \log_2(4) \rceil = 2$ across $U \in [3, 3]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:holonomy_not_emission` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:holonomy_not_emission`, Observation 1 fiber size reaches `|H(p)| <= 4` (with `U(x; a) = 3` here and `U <= 3` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:holonomy_not_emission`).
- **Additional Domain Note**: Case-scope guard for `LAT-Z` (`'z'` vs. `'Z'`): case-insensitive folding merges upper-level operator or matrix symbols (`'Z'`) with lower-level scalar parameters (`'z'`), so `'z'` and `'Z'` remain distinct tokens unless explicitly quotiented on `interaction_constitution:holonomy_not_emission`.
- **Verified Equation Domains**:
  - **`interaction_constitution:holonomy_not_emission`** (`|K| = 4`, distinct outputs `|I(p)| x |I(f)| = 1 x 4 = 4`, `|A(R)| = 4` attained pairs, impossible joint pairs `|N(R)| = 0`): `|H(p)| in [4, 4]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [3, 3]`, `M(x) in [3, 3]`, `D in [4, 4]`. Anchor `('constant-field', (1, 0), (0, 0), ((2, 0), (-1, 1), (-1, -1)))` -> Obs 1 = `(0, 0)`, Obs 2 = `(0, 1/2)` (`|H(p)| = 4`, `E = 0`, `|H(Omega)| = 1`, `U = 3`, `M(x) = 3`, `D = 4`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`LAT-Z`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 0` (**Active Null Exclusion**: boundary law holds on all `4` states; distinct from `0x7F ^ 0x7A = 0x05` = `0x05 (ENQ)`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 3` unresolved (`U in [3, 3]`, `U + E = 3 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 0$ (**Active Null Forbidden Set**: free Cartesian product $A(R) = I_1 \times I_2$) |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 4 \hookrightarrow K'$; 12-bit vector `0x119` (`16/4096` closures, key `A0_SINGLETON_JOINT`, `A3_INTERIOR_SLOT`, `A8_OBS2_DETERMINES_OBS1`; attribute `A1_PRINTABLE_MIRROR` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 5. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 08 · Physics](00_PHYSICS_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`GR-zeta`](../03_ARITHMETIC/GR_06_ZETA_DOSSIER.md) ($\zeta/\mathrm{Z}$, divisor-poset cumulation & damping) & [`GR-omega`](GR_24_OMEGA_DOSSIER.md) (Latin terminal Z paired with Greek terminal $\Omega$)
- **Companion Operations**: Poset Zeta Transform, Zero Set, Boundary Closure, Closed Cycle ([Operator Symbology Atlas](../../OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))
- **Primary Integer & Combinatorial Invariants**: Third tetrahedral phase coordinate $Z$, identically zero holonomy sequence $0$, modular quadratic residue roots
- **Complementary & Kernel Invariants**: Constant unit sequence $1$, Möbius poset inverse $\mu(n/d)[d \mid n]$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('constant-field', (1 ... 1), (-1, -1)))` in `interaction_constitution:holonomy_not_emission` ($|K| = 4$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 4$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:holonomy_not_emission`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`LAT-Z`)**: What observable $O(\text{role}; x)$ and variation law does `LAT-Z` evaluate on `interaction_constitution:holonomy_not_emission`, and how does its 7-bit mirror `0x7F ^ 0x7A` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 4 - 1 = 3$ and $E(x; a) = |K| - |H(p)| = 4 - 4 = 0$, with $3 + 0 = 3 = M(x)$ (`3/3 + 0/3 = 1`). Active null boundary exclusion ($E = 0$) means every state satisfies Observation 1.
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 4$ marginal grid combinations, $|A(R)| = 4$ occur, leaving **$|N(R)| = 0$** (free Cartesian product — zero forbidden pairs).
- **Answer 3**: `LAT-Z` evaluates `O(Z; E, B) = (sum E . dl, sum B . dl) = (0, 0) (closed-loop zero circulation)` with variation law `Total boundary annihilator E = 0, |H(p)| = 4, U = 3; interior (E x B, (|E|^2+|B|^2)/2) separates all 4 states`. Its 7-bit ASCII mirror is `0x7F ^ 0x7A = 0x05` (`5` = `0x05 (ENQ)`, `122 + 5 = 127`, bit weight `5 + 2 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 0`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [LAT-S (s/S)](LAT_S_DOSSIER.md) · **[Field 08 · Physics](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [GR-02 (β/Β)](GR_02_BETA_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
