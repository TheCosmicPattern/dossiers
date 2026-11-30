# `GR-lambda` (`λ / Λ`) — Carmichael Unit Exponent, Nonlinear Flux Linkage & Coenergy Split

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 08 · Physics](README.md)** · ← [GR-02 (β/Β)](GR_02_BETA_DOSSIER.md) \| [GR-21 (φ/Φ)](GR_21_PHI_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Misunderstanding Addressed, Intuition & Concrete Witness

- **Misunderstanding Addressed:** Equating Carmichael's universal unit exponent $\lambda(m)$ with Euler's totient $\varphi(m)$, assuming nonlinear stored energy $W(i)$ equals coenergy $W^*(i)$, or treating a local flux sensor $\lambda = a i + i^3$ as if it determined the absolute energy zero $c_0$.
- **Space Bridged:** Between cyclic unit-group size $\varphi(m)$ and maximum element order $\lambda(m)$; between magnetic energy $\int i\,\mathrm{d}\lambda$ and coenergy $\int \lambda\,\mathrm{d}i$; and between sensor derivative $\partial W/\partial i$ and full potential $W + c_0$.
- **Concrete Picture (`Mod-8 Torsion` & `Quartic 3/4 vs. 1/4 Split`):**
  1. Modulo `8`, the four coprime residues $\{1, 3, 5, 7\}$ all satisfy $a^2 \equiv 1 \pmod 8$, so $\lambda(8) = 2 < \varphi(8) = 4$ (non-cyclic Klein-four torsion).
  2. In a saturating inductor $\lambda(i) = l i + b i^3$, integrating $i\,\mathrm{d}\lambda$ splits the quartic term `3/4` into stored energy $W(i) = \frac{1}{2}l i^2 + \frac{3}{4}b i^4$ while integrating $\lambda\,\mathrm{d}i$ puts `1/4` into coenergy $W^*(i) = \frac{1}{2}l i^2 + \frac{1}{4}b i^4$, obeying $W + W^* = i\lambda$ with nonlinear gap $W - W^* = \frac{1}{2}b i^4$.
- **Reason:** $(\mathbb{Z}/8\mathbb{Z})^\times \cong C_2 \times C_2$ has exponent `2` below order `4`; nonlinear $\lambda(i)$ curves bend the Legendre rectangle $i\lambda$ asymmetrically; and differentiating $W(i) + c_0$ kills the ground constant $c_0$.
- **Failing Twin:** Assuming $a^{\varphi(m)/2} = a^2$ is primitive mod `8` fails (`x^2 === 1 mod 8` for all odds); setting $W = W^*$ drops $\frac{1}{2}b i^4$.
- **7-Bit Complement & Parity Geometry:** `0x3B` (`';'`) $\oplus \mathtt{0x7F} = \mathtt{0x44}$ (`'D'`; `59 + 68 = 127`, bit-weights `5 + 2 = 7`) — fixed-width bitwise duality, distinct from carrier exclusion ($E = 43$).

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`GR-lambda`** | Assigns Greek `lambda` across domains without tracking its Unicode case-bit seam; fixes one composite density ratio while treating individual unit scales `(H, hbar, c, G)` as uniquely determined. | Separates cosmological `(H, hbar, c)` unit scales and tracks exact integer wrap counts `K(r) = floor(U_r/W) = floor(V_r/M)` across distributive parity-swap lattices. |

- **Minimal Executable Witness (`interaction_constitution:cosmological_units`, $|K| = 48$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `(1, 1, 2, 1, 1)` retains $|H(p)| = 5$ compatible candidates (`1` reference state + **$U = 4$ unresolved aliases**) and leaves **$E = 43$ excluded states** ($U + E = 4 + 43 = 47 = M(x)$), with **$|N(R)| = 176$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 4$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "GR-lambda"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `(1, 1, 2, 1, 1)` | `12` | `(1, 1, 2, 1)` | **Reference State** ($x \in H(\Omega; x)$) |
| `(1, 1, 2, 2, 2)` | `12` | `(1, 1, 2, 2)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `(1, 1, 1, 1, 1)` | `3/8` | `(1, 1, 1, 1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `(1, 1, 1, 1, 2)` | `3/4` | `(1, 1, 1, 2)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`GR-lambda`) |
|---|---|
| **Identifier & Notation** | `GR-lambda` (λ / Λ) — **Carmichael Unit Exponent, Nonlinear Flux Linkage & Coenergy Split** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x3B` (`59`, `0b0111011`, 4-bit codeword `0111`) $\leftrightarrow$ `0x44` (`68` = `'D'`; `59 + 68 = 127`, bit weight `5 + 2 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:cosmological_units` ($\lvert K \rvert = 48$, $\lvert H(p) \rvert \in [1, 5]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `(1, 1, 2, 1, 1)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `m in {2..24} in op lambda; cubic flux lambda(i) = l*i + b*i^3 (3/4 energy vs 1/4 coenergy); cosmological_units` \| **Evaluation**: `O(lambda; m) = lcm_{gcd(a,m)=1} ord_m(a); W(i) = l*i^2/2 + 3*b*i^4/4 vs W*(i) = l*i^2/2 + b*i^4/4` \| **Difference**: `Non-cyclic torsion lambda(m) < phi(m) at m in {8,12,15,16,20,21,24}; W + W* = i*lambda with W - W* = b*i^4/2` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:cosmological_units` into `14` primary classes ($\lvert H(p)\rvert \in [1, 5]$); typed Greek op(s): `lambda` ($\lvert K_{\mathrm{op}}\rvert=15$). In the stated magnetic law lambda=Lambda(i), the attained inverse and integral of i d lambda return current and stored energy. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s('12') = (1, 1, 2, 1, 1)$ ($q \circ s = \mathrm{id}$ across `14` classes of `interaction_constitution:cosmological_units`); typed op anchor lift(s): `lambda` (`'2'` -> `('lambda', 8)`). |
| **Kernel Residual ($\ker(q; s)$)** | On `cosmological_units`, the individual scale factors cancelled by a composite ratio (`U in [0, 4]` aliases); on `lambda(m)`, isomorphic unit-group torsion ($\lvert H(\Omega)\rvert \in [1, 3]$); on `sensor_law_not_storage_law`, the ground energy constant $c_0$ killed by $\partial/\partial i$. |
| **Annihilator ($C \cdot E = 0$) & Closure** | In `sensor_law_not_storage_law` ($\lvert K\rvert=20$), the constitutive sensor reading $\lambda(i, a, c_0) = a i + i^3$ applies the derivative annihilator $\partial / \partial i$ to the storage potential $\frac{1}{2}a i^2 + \frac{3}{4}i^4 + c_0$, nulling out the reference constant $c_0 \in \{0, 5\}$ ($\lvert H(p)\rvert \in \{2, 4\}, U \in \{1, 2\}$, with $\lvert H(p)\rvert = 4$ at $i = 0$); adjoining Observation 2 restores $c_0$. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (adjoin Obs 2 to set $U = 0$; aliases $U=4$, excluded $E=43$, $U+E=47$, forbidden joint pairs $\lvert N(R) \rvert = 176$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Carmichael universal unit exponent $\lambda(m)$, Euler totient $\varphi(m)$, gcd-lcm lattice pairings \| **Complementary**: Moduli $m$ with non-cyclic multiplicative unit groups $(\mathbb{Z}/m\mathbb{Z})^\times$ where $\lambda(m) < \varphi(m)$ ($m = 8, 12, 15, 16, \dots$) \| `python3 methodologies/implicative_math_engine.py --lookup "GR-lambda"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 08 · Physics](00_PHYSICS_ATLAS.md)** ($\mathcal{E}_{\mathrm{phys}}$ — Constitutive Port-Hamiltonian, Gauge/EM, Relativistic, Thermal, Quantum & 7-Axis SI Physics + Non-Von-Neumann Substrate; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x00` ORIGIN `NUL` (`0000000`, wt-0 vacuum / passive equilibrium datum) $\leftrightarrow$ `0x7F` WHOLE `DEL` (`1111111`, wt-7 all-axes conservation closure + `[8,4,4]` $C_8 = C_8^\perp$), 7-bit complement shell `VACUUM / ORIGIN` (`0x00 = 0000000`, zero-holonomy & passive equilibrium) $\leftrightarrow$ `EMBEDDED / WHOLE` (`0x7F = 1111111`, 7-axis SI & `[8,4,4]` conservation closure); co-hosted field peers: [`LAT-C`](LAT_C_DOSSIER.md), [`LAT-E`](LAT_E_DOSSIER.md), [`LAT-L`](LAT_L_DOSSIER.md), [`LAT-S`](LAT_S_DOSSIER.md), [`LAT-Z`](LAT_Z_DOSSIER.md), [`GR-beta`](GR_02_BETA_DOSSIER.md), [`GR-phi`](GR_21_PHI_DOSSIER.md), [`GR-omega`](GR_24_OMEGA_DOSSIER.md))
- **Family & Kind**: `lambda` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `λ` (`U+03BB` = 955, 7-bit `0x3B`), `Λ` (`U+039B` = 923, 7-bit `0x1B`)
- **Case & Bitwise Arithmetic**: `ord('λ') - ord('Λ') = 955 - 923 = 32`, `ord('λ') ^ ord('Λ') = 32` (`0x20`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 955 = 128*7 + (51 ^ 8)` (`low7 = 0x3B = 0b0111011`, `syndrome = 4`, `codeword = 0x33`, `coset_leader = 0x08`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x3B = 0x44` (`68` = `'D'`, `0b1000100`, `cw = 0x4C`, `syn = 4`, `leader = 0x08`; `59 + 68 = 127`, bit weight `5 + 2 = 7`)
- **Systems Role**: Detects non-cyclic multiplicative unit-group torsion lambda(m) < phi(m) and separates nonlinear magnetic energy from coenergy via Legendre duality i lambda(i) = W + W*.
- **Constant & SI Bindings**: None directly bound in the coupled-constant or SI serialization tables.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: `GR-lambda` is verified in both number theory (`lambda` in `GREEK_OPERATOR_NAMES`, $|K|=15$ moduli $m \in \{2..16\}$) and 3 physical or magnetic scenes. In `nonlinear_energy_coenergy` ($|K|=9$ currents $i \in \{-4..4\}$ with flux linkage $\lambda(i) = i + i^3$), the Legendre product $i \lambda(i) = i^2 + i^4$ (Observation 1) splits into stored energy $W(i) = \frac{1}{2}i^2 + \frac{3}{4}i^4$ and coenergy $W^*(i) = \frac{1}{2}i^2 + \frac{1}{4}i^4$ (Observation 2), where the non-quadratic excess $W(i) - W^*(i) = \frac{1}{2}i^4$ is the exact nonlinear constitutive residual.
- **Co-Present Coordinates Across the Shared Scene**: In `greek_operation_rows('lambda')`, the gap between $\varphi(m)$ ([`GR-phi`](GR_21_PHI_DOSSIER.md), size of the unit group) and $\lambda(m) = \mathrm{lcm}_{a \in (\mathbb{Z}/m\mathbb{Z})^\times} \mathrm{ord}_m(a)$ (Observation 1) exposes non-cyclic torsion at $m \in \{8, 12, 15, 16\}$, while in `sensor_law_not_storage_law` ($|K|=20$), the flux sensor reading $\lambda = a i + i^3$ is blind to the energy reference constant $c_0 \in \{0, 5\}$ (Observation 2).
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x3B = 0x44` (`'D'`) satisfies `59 + 68 = 127` with bit weight `5 + 2 = 7`.
  - **Greek Unicode `Ο/Π` Block-Seam Duality (`GR-lambda`)**: For `'λ' / 'Λ'` (`U+03BB / U+039B`, decimal 955 and 923) on the pre-seam half `α..ο` (`U+0391..U+03BF`), bit 5 (`0x20`) of uppercase `'Λ'` (`0b1110011011`) is `0` (`923 & 32 = 0`), so `ord('λ') - ord('Λ') = ord('λ') ^ ord('Λ') = 32` (`0x20`) with zero carry (`2 * (923 & 32) = 0`) — whereas starting at `π / Π` (`U+03C0 / U+03A0`, shifted across the block where `U+03A2` was reserved for final `ς`), `lower - upper = 32` still holds while **`lower ^ upper = 96` (`0x60`)** because adding `32` carries from bit 5 into bit 6. Paired typed Greek operation(s): `lambda` (Regime G4 (`max |H(Omega)| > 1`), $\lvert K_{\mathrm{op}}\rvert=15$, $\lvert N(R)\rvert=40$).
  - **Selective-Null Matrix ($C \cdot E = 0$)**: In `sensor_law_not_storage_law` ($|K|=20$), the constitutive sensor reading $\lambda(i, a, c_0) = a i + i^3$ applies the derivative annihilator $\partial / \partial i$ to the storage potential $\frac{1}{2}a i^2 + \frac{3}{4}i^4 + c_0$, nulling out the reference constant $c_0 \in \{0, 5\}$ ($|H(p)| \in \{2, 4\}, U \in \{1, 2\}$, with $|H(p)| = 4$ at $i = 0$); adjoining Observation 2 restores $c_0$ ($|H(\Omega)| = 1$ for $i \ne 0$ and $|H(\Omega)| = 2$ at $i = 0$).

### Scientific Natures, Case Considerations & Common `LingCode` (`λ / Λ`)

- **Uppercase Scientific & Structural Nature**: Uppercase Lambda `Λ` (`U+039B`, `G_U = 0x1B`): cosmological constant $\Lambda$, spectral eigenvalue matrix $\Lambda$, von Mangoldt function $\Lambda(n)$, and exterior algebra $\Lambda^k V$.
- **Lowercase Scientific & Local Nature**: Lowercase lambda `λ` (`U+03BB`, `G_U = 0x3B = ';'`): wavelength $\lambda = c/\nu$, Carmichael exponent $\lambda_C(n)$ & Liouville $\lambda_L(n)$ (`λ_C(n) - λ_L(n) = n <=> n prime`), magnetic flux linkage $\lambda(i)$, and Church $\lambda$-abstraction.
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](../07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: Pre-seam `XOR = 0x20`; `G_U(λ) = 0x3B = ';'` matches `LingCode` primary countercorrelational `COMPARE` (`;`), while SymPy spells `lamda` to evade Python's reserved keyword `lambda`.
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 08 · Physics](00_PHYSICS_ATLAS.md)**; equation scene(s): `interaction_constitution:cosmological_units` ([Field 08 · Physics](00_PHYSICS_ATLAS.md)), `magnetic:nonlinear_energy_coenergy` ([Field 08 · Physics](00_PHYSICS_ATLAS.md)), `magnetic:sensor_law_not_storage_law` ([Field 08 · Physics](00_PHYSICS_ATLAS.md)); typed operation(s): `lambda` ([Field 03 · Arithmetic](../03_ARITHMETIC/00_ARITHMETIC_ATLAS.md)).

## 4. Typed Greek Operation Witness & Null-Place Regime (`lambda`)

- **Null-Place Regime (`lambda`)**: **Regime G4 (`max |H(Omega)| > 1`) — Non-Singleton Symmetry / Torsion Fiber (`phi`, `lambda`, `nu_p`, `rho`, `Iota_incidence`, `Gamma_overlap`, `Eta_unit`)**. Joint `(Obs 1, Obs 2)` invariants intentionally quotient out a finite symmetry or non-divisibility fiber (`S_4` bit-position permutations in `Iota_incidence` / `Gamma_overlap`, `k nmid L` zero-gated pairs in `phi`, `nu_p(n) = 0` prime independence in `nu_p`, or `r = 0` zero-absorber in `rho`).
- **Exact Mathematical Action (`|K(op)| = 15`)**: On Tagged moduli $(\text{'lambda'}, m)$ for $m \in \{2..16\}$ ($\lvert K_{\mathrm{op}}\rvert = 15$), Observation 1 evaluates Carmichael universal unit exponent $\lambda(m) = \mathrm{lcm}_{\gcd(a,m)=1}\mathrm{ord}_m(a)$ ($\lvert H(p)\rvert \in [1, 5]$, $U \in [0, 3]$) and Observation 2 evaluates Sorted unit-order spectrum $\mathrm{sort}(\mathrm{ord}_m(a))_{\gcd(a,m)=1}$ ($\lvert H(f)\rvert \in [1, 3]$, joint horizon $\lvert H(\Omega)\rvert \in [1, 3]$, $\lvert N(R)\rvert = 40$ impossible joint pairs ($6 \times 8 = 48$ grid vs. $8$ attained)). Exposes non-cyclic unit-group torsion $\lambda(m) < \varphi(m)$ at $m \in \{8, 12, 15, 16\}$ (such as $\lambda(8) = 2 < \varphi(8) = 4$); isomorphic unit groups like $(\mathbb{Z}/3\mathbb{Z})^\times \cong (\mathbb{Z}/4\mathbb{Z})^\times \cong (\mathbb{Z}/6\mathbb{Z})^\times$ share both $\lambda = 2$ and order spectrum $(1, 2)$, leaving an isomorphism gauge fiber $\lvert H(\Omega)\rvert \in [1, 3]$.

| Operation Input ($x \in K_{\mathrm{op}}$) | Primary Reading (Obs 1) | Complementary Reading (Obs 2) | Classification |
|---|---|---|---|
| `('lambda', 8)` | `2` | `(1, 2, 2, 2)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('lambda', 12)` | `2` | `(1, 2, 2, 2)` | **Gauge-Symmetry Twin** ($y \in H(\Omega; x) \setminus \{x\}$: matches both Obs 1 and Obs 2 — internal symmetry fiber) |
| `('lambda', 3)` | `2` | `(1, 2)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, distinct Obs 2) |
| `('lambda', 2)` | `1` | `(1,)` | **Excluded State** ($y \in K_{\mathrm{op}} \setminus H(x; p)$: ruled out by Obs 1) |
| `('lambda', 5)` | `4` | `(1, 2, 4, 4)` | **Excluded State** ($y \in K_{\mathrm{op}} \setminus H(x; p)$: ruled out by Obs 1) |

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:cosmological_units`, $|K| = 48$)**: Evaluating Observation 1 at anchor `(1, 1, 2, 1, 1)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 5 - 1 = 4$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 43$ states ($M(x) = 47$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -38$ across $[-46, -38]$):

$$U(x; a) + E(x; a) = 4 + 43 = 47 = M(x), \qquad \frac{4}{47} + \frac{43}{47} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `(1, 1, 2, 1, 1)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 4, 2, 41)` (summing to `|K| = 48`) exhibits `U_min = 0 < U_max = 4` (mixed regular/singular rank-drop seam across `K`). Non-degenerate Hubble/Planck unit combinations isolate singletons, while scale-cancelling combinations jump to `U <= 4` aliases resolved cleanly (`|H(Omega)| = 1`) once individual dimensional exponents are adjoined. Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`).
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: Neither observation alone determines the other; only their joint intersection $H(x; \{0\}) \cap H(x; \{1\})$ closes ambiguity. Out of `224` marginal output combinations, only `48` occur on valid states, leaving **`|N(R)| = 176` impossible joint pairs** (for instance `(12, (1, 1, 1, 1)), (12, (1, 1, 1, 2))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:cosmological_units` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 176$ inadmissible `(Obs 1, Obs 2)` pairs (`224 - 48 = 176`). Minimal cross-boundary interaction requires `3` bit(s) from Observation 2 ($\lceil \log_2(5) \rceil = 3$ across $U \in [0, 4]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:cosmological_units` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:cosmological_units`, Observation 1 fiber size reaches `|H(p)| <= 5` (with `U(x; a) = 4` here and `U <= 4` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:cosmological_units`).
- **Additional Domain Note**: Script-and-case scope guard for `GR-lambda` (`'λ'` `U+03BB` vs. `'Λ'` `U+039B`): uppercase and lowercase Greek symbols carry distinct mathematical arities across `interaction_constitution:cosmological_units` and must not be folded without an explicit `case_return` quotient.
- **Verified Equation Domains**:
  - **`interaction_constitution:cosmological_units`** (`|K| = 48`, distinct outputs `|I(p)| x |I(f)| = 14 x 16 = 224`, `|A(R)| = 48` attained pairs, impossible joint pairs `|N(R)| = 176`): `|H(p)| in [1, 5]`, `|H(f)| in [3, 3]`, `|H(Omega)| in [1, 1]`, `U in [0, 4]`, `M(x) in [47, 47]`, `D in [-46, -38]`. Anchor `(1, 1, 2, 1, 1)` -> Obs 1 = `12`, Obs 2 = `(1, 1, 2, 1)` (`|H(p)| = 5`, `E = 43`, `|H(Omega)| = 1`, `U = 4`, `M(x) = 47`, `D = -38`).
  - **`magnetic:nonlinear_energy_coenergy`** (`|K| = 9`, distinct outputs `|I(p)| x |I(f)| = 5 x 9 = 45`, `|A(R)| = 9` attained pairs, impossible joint pairs `|N(R)| = 36`): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [0, 1]`, `M(x) in [8, 8]`, `D in [-7, -5]`. Anchor `('nonlinear', -4)` -> Obs 1 = `272`, Obs 2 = `(-68, 200, 72)` (`|H(p)| = 2`, `E = 7`, `|H(Omega)| = 1`, `U = 1`, `M(x) = 8`, `D = -5`).
  - **`magnetic:sensor_law_not_storage_law`** (`|K| = 20`, distinct outputs `|I(p)| x |I(f)| = 9 x 10 = 90`, `|A(R)| = 18` attained pairs, impossible joint pairs `|N(R)| = 72`): `|H(p)| in [2, 4]`, `|H(f)| in [2, 2]`, `|H(Omega)| in [1, 2]`, `U in [1, 2]`, `M(x) in [18, 19]`, `D in [-16, -12]`. Anchor `('sensor', 0, 1, 0)` -> Obs 1 = `0`, Obs 2 = `0` (`|H(p)| = 4`, `E = 16`, `|H(Omega)| = 2`, `U = 2`, `M(x) = 18`, `D = -12`).
  - **Typed Greek Operation `greek_operation_rows('lambda')`** (`|K(op)| = 15`, distinct outputs `|I(p)| x |I(f)| = 6 x 8 = 48`, `|A(R)| = 8` attained pairs, impossible joint pairs `|N(R)| = 40`): `|H(p)| in [1, 5]`, `|H(f)| in [1, 3]`, `|H(Omega)| in [1, 3]`, `U in [0, 3]`, `M(x) in [12, 14]`, `D in [-13, -5]`. Sample `('lambda', 8)` -> Obs 1 = `2`, Obs 2 = `(1, 2, 2, 2)`.

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`GR-lambda`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 43` excluded (distinct from 7-bit complement `0x7F ^ 0x3B = 0x44` = `'D'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 4` unresolved (`U in [0, 4]`, `U + E = 47 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 176$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 48 \hookrightarrow K'$; 12-bit vector `0x47B` (`128/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A10_MULTI_SCENE_ROLE`; attribute `A2_EVEN_PARITY_INDEX` is `0` here and `1` at [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](../../CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md)) |

## 6. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 08 · Physics](00_PHYSICS_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`LAT-L`](LAT_L_DOSSIER.md) (`l/L`, inductive linkage, logarithm & lcm)
- **Companion Operations**: Least Common Multiple ($\mathrm{lcm}$), Eigenvalue ($\lambda$), Multiplicative Order ($\mathrm{ord}$) ([Operator Symbology Atlas](../../OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md)); typed Greek operations: `lambda`
- **Primary Integer & Combinatorial Invariants**: Carmichael universal unit exponent $\lambda(m)$, Euler totient $\varphi(m)$, gcd-lcm lattice pairings
- **Complementary & Kernel Invariants**: Moduli $m$ with non-cyclic multiplicative unit groups $(\mathbb{Z}/m\mathbb{Z})^\times$ where $\lambda(m) < \varphi(m)$ ($m = 8, 12, 15, 16, \dots$)

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `(1, 1, 2, 1, 1)` in `interaction_constitution:cosmological_units` ($|K| = 48$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 5$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:cosmological_units`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`GR-lambda`)**: What observable $O(\text{role}; x)$ and variation law does `GR-lambda` evaluate on `interaction_constitution:cosmological_units`, and how does its 7-bit mirror `0x7F ^ 0x3B` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 5 - 1 = 4$ and $E(x; a) = |K| - |H(p)| = 48 - 5 = 43$, with $4 + 43 = 47 = M(x)$ (`4/47 + 43/47 = 1`).
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 224$ marginal grid combinations, $|A(R)| = 48$ occur, leaving **$|N(R)| = 176$** impossible joint output pairs.
- **Answer 3**: `GR-lambda` evaluates `O(lambda; m) = lcm_{gcd(a,m)=1} ord_m(a); W(i) = l*i^2/2 + 3*b*i^4/4 vs W*(i) = l*i^2/2 + b*i^4/4` with variation law `Non-cyclic torsion lambda(m) < phi(m) at m in {8,12,15,16,20,21,24}; W + W* = i*lambda with W - W* = b*i^4/2`. Its 7-bit ASCII mirror is `0x7F ^ 0x3B = 0x44` (`68` = `'D'`, `59 + 68 = 127`, bit weight `5 + 2 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 43`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [GR-02 (β/Β)](GR_02_BETA_DOSSIER.md) · **[Field 08 · Physics](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [GR-21 (φ/Φ)](GR_21_PHI_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
