# `CONCEPT-X3D-SCENE` (`ISO/IEC 19775 (X3D)`) — 3D Scene Graphs, DEF/USE Instancing, Viewpoint Frustum & SpotLight Cones

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Concepts & Continuum](README.md)** · ← [ISO 80000-2](ISO80000_TYPOGRAPHIC_AND_UNIT_DISAMBIGUATION_DOSSIER.md) \| [ISO STEP B-Rep](STEP_BREP_TOPOLOGY_AND_DATUM_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: ISO/IEC 19775 (X3D) — 3D Scene Graphs, `DEF/USE` Occurrence Instancing (`occurrence != state`), `Viewpoint` Projection, `SpotLight` Umbra/Penumbra/Shadow & `ROUTE` Dynamics

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`CONCEPT-X3D-SCENE`)**: Realizes `occurrence != state` via `ISO/IEC 19775` `DEF/USE` scene-graph instancing and maps `<SpotLight>` (`beamWidth`, `cutOffAngle`) onto **Umbra (`H(Omega)`) / Penumbra (unresolved count `U`) / Shadow (excluded count `E`)** with luminous efficacy `K_cd = 683 lm/W` (`quantum_context_return`).
- **7-Bit Complement & Parity Geometry**: `0x58` ('X') $\oplus \mathtt{0x7F} = \mathtt{0x27}$ ('''; `88 + 39 = 127`, bit-weights `3 + 4 = 7`) — distinct from carrier exclusion ($E = 2$).
- **Concrete Picture (`CONCEPT-X3D-SCENE` on `quantum context return`)**: Projecting a 3D X3D scene onto a single 2D viewpoint collapses depth along camera rays and merges `DEF/USE` instances, just as `Z`-axis projection in `quantum_context_return` (`|K| = 7`) pools five `z = 0` states (`U = 4`) until transverse `(x/2, -y/2)` coordinates are read.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`CONCEPT-X3D-SCENE`** | Measures diagonal `z`-axis populations alone, omitting transverse `(x, y)` phase coherence. | Pairs diagonal `z`-populations with transverse `(x/2, -y/2)` coherence (`U -> 0`); maps 3D scene-graph `DEF/USE` instancing and frustum/spotlight visibility culling directly onto exact `\|H(Omega)\| + U + E = \|K\|` state partitions. |

- **Minimal Executable Witness (`interaction_constitution:quantum_context_return`, $|K| = 7$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `('quantum', 0, 0, 0)` retains $|H(p)| = 5$ compatible candidates (`1` reference state + **$U = 4$ unresolved aliases**) and leaves **$E = 2$ excluded states** ($U + E = 4 + 2 = 6 = M(x)$), with **$|N(R)| = 8$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 4$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "CONCEPT-X3D-SCENE"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('quantum', 0, 0, 0)` | `(1/2, 1/2)` | `(0, 0)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('quantum', 1, 0, 0)` | `(1/2, 1/2)` | `(1/2, 0)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('quantum', 0, 0, 1)` | `(1, 0)` | `(0, 0)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('quantum', 0, 0, -1)` | `(0, 1)` | `(0, 0)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`CONCEPT-X3D-SCENE`) |
|---|---|
| **Identifier & Notation** | `CONCEPT-X3D-SCENE` (`ISO/IEC 19775 (X3D)`) — **3D Scene Graphs, `DEF/USE` Occurrence Instancing (`occurrence != state`), `Viewpoint` Projection** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x58` (`88`, `0b1011000`, 4-bit codeword `1011`) $\leftrightarrow$ `0x27` (`39` = `'''`; `88 + 39 = 127`, bit weight `3 + 4 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:quantum_context_return` ($\lvert K \rvert = 7$, $\lvert H(p) \rvert \in [1, 5]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('quantum', 0, 0, 0)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `3D Bloch cross (x, y, z) in quantum_context_return (\|K\| = 7) & ISO/IEC 19775 X3D (DEF/USE, Viewpoint, SpotLight)` \| **Evaluation**: `O(X3D; node_path) = (viewport_projection, SpotLight_partition(\|H(Omega)\|, U, E)) with \|H(Omega)\| + U + E = \|K\|` \| **Difference**: `Single-axis projection collapses transverse coordinates (U = 4 at z = 0 on \|K\| = 7), resolved by orthogonal camera/coherence axes` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | **`Viewpoint` / Context Projection ($q_{\text{view}} : K \twoheadrightarrow I(p)$)**: Projects a 3D state or Bloch vector (`quantum_context_return` $\lvert K\rvert=7$, `maxwell_flux_bound` $\lvert K\rvert=81$) onto its 2D viewpoint / single measurement reading `primary_reading`. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | The unoccluded frontoparallel reference `<Viewpoint>` and matched-cone illumination section (`beamWidth == cutOffAngle`, $J = J_{\text{avail}}$), where the penumbral annulus vanishes ($U(x; J) = 0$) and every state lies in $H(\Omega; x)$ or $!H(x; J)$. |
| **Kernel Residual ($\ker(q; s)$)** | **For a Single `<Viewpoint>` (`quantum_context_return` $\lvert K\rvert=7$, `quantum_channel_admission` $\lvert K\rvert=21$)**: The occluded depth / complementary non-commuting coordinate (`further_reading`), holding $U(x; J) \in [0, 4]$ in `quantum_context_return` and $U(x; J) \in [0, 8]$ in `quantum_channel_admission`. |
| **Annihilator ($C \cdot E = 0$) & Closure** | **Frustum Projection ($P_{\text{view}}$)**: Annihilates line-of-sight depth ($z$-displacement) and back-face culled normals ($n \cdot v < 0$). \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (adjoin Obs 2 to set $U = 0$; aliases $U=4$, excluded $E=2$, $U+E=6$, forbidden joint pairs $\lvert N(R) \rvert = 8$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Binary cube vertex count $2^3 = 8$ ($\{0,1\}^3$), projective ray count $2^3 - 1 = 7$ of the punctured Fano frustum, centered octahedral / tetrahedral 3D lattice shell counts \| **Complementary**: Planar arrangement region counts $\binom{n}{2} + 1$ after projecting 3D arrangements onto 2D and losing depth $z$ \| `python3 methodologies/implicative_math_engine.py --lookup "CONCEPT-X3D-SCENE"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `X` (`U+0058` = 88 = `0x58`, 7-bit `0b1011000`, `[7,4,3]` codeword `0x78`, syndrome `6`, leader `0x20`, 7-bit complement `0x7F ^ 0x58 = 0x27` = `'''`); `3` (`U+0033` = 51 = `0x33`, 7-bit `0b0110011`, `[7,4,3]` codeword `0x33`, syndrome `0`, leader `0x00`, 7-bit complement `0x7F ^ 0x33 = 0x4C` = `'L'`); `D` (`U+0044` = 68 = `0x44`, 7-bit `0b1000100`, `[7,4,3]` codeword `0x4C`, syndrome `4`, leader `0x08`, 7-bit complement `0x7F ^ 0x44 = 0x3B` = `';'`); `S` (`U+0053` = 83 = `0x53`, 7-bit `0b1010011`, `[7,4,3]` codeword `0x52`, syndrome `1`, leader `0x01`, 7-bit complement `0x7F ^ 0x53 = 0x2C` = `','`)

### Domain & Projection Structure

- **Full Domain ($K$)**: Unites the **five realizations of ISO/IEC 19775 (X3D)** across the relational scenes: 
  1. **X3D Scene Graph (`<Scene>`, `<Transform>`, `<Group>`, `<Shape>`) as Non-Commutative DAG (`join_projection_order` $|K|=5$, `nonlinear_feedforward_composes` $|K|=30$)**: Each node's local coordinates map to world coordinates by ordered $4 \times 4$ `Transform` products $M_{\text{world}} = T_1 T_2 \cdots T_k$. Since 3D transforms do not commute with projection, changing traversal order changes rendered output; 
  2. **`DEF / USE` Node Instancing (`unique_occurrence_by_state`, `occurrence != state`)**: A node defined via `DEF="Node_A"` instantiated via `USE="Node_A"` under distinct `<Transform>` paths shares the same intrinsic state while occupying **distinct occurrence paths**; 
  3. **`<Viewpoint>` 3D-to-2D Frustum Projection (`quantum_context_return` $|K|=7$, `quantum_channel_admission` $|K|=21$)**: Projects 3D coordinates $(x, y, z)$ (or Bloch vectors $r = (r_x, r_y, r_z)$ with $|r|^2 \le 1$) onto a 2D image plane (`primary_reading`), leaving depth / transverse phase in `further_reading` ($|H(p)| \in [1, 5], U(x; J) \in [0, 4]$ in `quantum_context_return`; $|H(p)| \in [1, 9], U(x; J) \in [0, 8]$ in `quantum_channel_admission`); 
  4. **X3D `<SpotLight beamWidth cutOffAngle>` (`Umbra`, `Penumbra`, `Exterior Shadow`) & `K_cd = 683 lm W^-1`**: A `<SpotLight>` defines two concentric cones: inner `beamWidth` (full illumination, consistency core $H(\Omega; x)$), annular `beamWidth < angle < cutOffAngle` (penumbra, unresolved alias shell $H(x; J) \cap !H(x; \Omega)$ of size $U(x; J)$), and exterior `angle >= cutOffAngle` (shadow, excluded exterior $!H(x; J)$ of size $E(x; J)$), conserving $U(x; J) + E(x; J) = M(x)$ and $\Delta E(x; J) = -\Delta U(x; J)$ as aperture narrows (`J -> J union {j}`), anchored photometrically via `K_cd = 683 lm W^-1` and `15*sigma*h^3*c^2 = 2*pi^5*k^4`; 
  5. **`<ROUTE>`, `<Profile>`, and `<ProtoDeclare>` Schemas**: `<Transform>` inheritance mirrors scene-level domain inheritance, `<ROUTE>` mirrors typed derivation links, `<Profile>` (`Core`, `Interchange`, `Interactive`, `Full`) mirrors sub-family restrictions $J \subseteq \Omega$, and `<ProtoDeclare>` mirrors parameterized `mod`-family template instantiation.
- **Forward Projection ($q : K \twoheadrightarrow I_p$)**: 1. **`Viewpoint` / Context Projection ($q_{\text{view}} : K \twoheadrightarrow I(p)$)**: Projects a 3D state or Bloch vector (`quantum_context_return` $|K|=7$, `maxwell_flux_bound` $|K|=81$) onto its 2D viewpoint / single measurement reading `primary_reading`. 2. **Illumination Zone Partition**: Maps each state $y \in K$ relative to $x$ under aperture $J$ to `Core` ($H(\Omega; x)$), `Penumbra` (unresolved alias count $U(x; J)$), or `Shadow` (excluded count $E(x; J)$).
- **Right-Inverse Section ($s : I_p \hookrightarrow K$)**: The unoccluded frontoparallel reference `<Viewpoint>` and matched-cone illumination section (`beamWidth == cutOffAngle`, $J = J_{\text{avail}}$), where the penumbral annulus vanishes ($U(x; J) = 0$) and every state lies in $H(\Omega; x)$ or $!H(x; J)$.
- **Kernel Residual ($\ker(q; s)$)**:
  1. **For a Single `<Viewpoint>` (`quantum_context_return` $|K|=7$, `quantum_channel_admission` $|K|=21$)**: The occluded depth / complementary non-commuting coordinate (`further_reading`), holding $U(x; J) \in [0, 4]$ in `quantum_context_return` and $U(x; J) \in [0, 8]$ in `quantum_channel_admission`. 
  2. **For Longitudinal Scalar Intensity (`maxwell_flux_bound`, $|K|=81$)**: Knowing only $E \cdot J$ and $E^2 + B^2$ (`primary_reading`, $|H(p)| \in [1, 32], U(x; J) \in [0, 20]$) leaves the 3D Poynting vector $S = E \times B$ (`further_reading`) unresolved. 
  3. **For Flattened World Coordinates**: Dropping `DEF/USE` path loses which `<Transform>` instance generated coincident points (`occurrence != state`).

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

1. **Penumbral Precipitation Under Extended Aperture (`<SpotLight>`)**: An incomplete reading subset $J \subsetneq J_{\text{avail}}$ produces an angular gap between full consistency (`beamWidth` $= H(\Omega; x)$) and partial compatibility (`cutOffAngle` $= H(x; J)$). Adjoining a reading precipitates unstable penumbral states into the excluded exterior ($\Delta E(x; J) = -\Delta U(x; J)$) until $U(x; J) = 0$. 
  2. **3D Cube `{0,1}^3` (`8` Vertices) & Punctured `[7,4,3]` Fano Frustum (`7` Rays)**: Removing the origin `(0,0,0)` (viewpoint eye) from the binary 3-cube $\{0,1\}^3$ maps the `7` nonzero rays $(x_1, x_2, x_3) \in \mathbb{F}_2^3 \setminus \{0\}$ onto the 7 points of the Fano plane $\mathrm{PG}(2, 2)$.

### Co-Present Coordinates Across the Shared Scene

Links [`CONCEPT-SCENE`](SCENE_DOSSIER.md) and [`CONCEPT-EQUIPOISE`](EQUIPOISE_DOSSIER.md) to 3D radiative transfer (`maxwell_flux_bound` $E \times B$), quantum tomography (`quantum_context_return`, `quantum_state_relation`), `K_cd = 683 lm W^-1`, and [`CONCEPT-STEP-BREP`](STEP_BREP_TOPOLOGY_AND_DATUM_DOSSIER.md) (which provides the exact solid B-Rep boundary tessellated for X3D rendering).

### Involutions, Complements & Annihilators

In 7-bit ASCII, `'X' = 0x58 = 88`, `'3' = 0x33 = 51`, and `'D' = 0x44 = 68` flip under `0x7F ^ c` onto `0x27` (`"'"` tangent marker), **`'L'` (`76`, Light / Lattice / Length)**, and **`';'` (`59`, [`OP-SEMICOLON`](../OPERATORS/OP_19_SEMICOLON_SCENE_HEADER_AND_STRATUM_SEAM_DOSSIER.md) stratum seam)**. Across every scene $K$, $|H(\Omega)| + U(x; J) + E(x; J) = |K|$ and $U(x; J)/M(x) + E(x; J)/M(x) = 1$.

## 4. Concrete Domain Witnesses (`w3 = 2`, `w4 = 1`, `w5 = 10` & `w1..w6`) in X3D `Transform`, `Viewpoint` & `SpotLight`

In ISO/IEC 19775 (X3D), the PRCT witness vector `w1..w6 = (1, 0, 2, 1, 10, 3)` measures exact 3D-to-2D frustum kernels, nonlinear transform shading defects, and spotlight cone partitions:

| Witness | Value | X3D Scene-Graph / Rendering Mechanism | Exact Mathematical Identity |
|---|---:|---|---|
| **`w3` (Transport Defect)** | `2` | Non-commuting `<Transform>` + quadratic attenuation/intensity step at $L=1, N=1$ | $(L + N)^2 - L^2 - N^2 = 2 L N = 2$ (`4 != 2` when basepoint $L$ is dropped) |
| **`w4` (Hidden Depth Kernel)** | `1` | Planar `<Shape>` $a \mapsto (a_1, a_2, 0)$ is injective, yet adjoint `<Viewpoint>` $(x,y,z) \mapsto (x,y)$ collapses $z$ | $\dim \ker(P_{\mathrm{view}}) = \dim \mathrm{span}\{(0,0,1)\} = 1$ (occluded depth ray) |
| **`w5` (Mesh Metric Guard)** | `10` | IndexedFaceSet loop closes combinatorially yet violates Euclidean triangle inequality on `(1, 1, 12)` | Metric excess $12 - (1 + 1) = 10 > 0$ (degenerates 3D surface normals) |
| **`w1, w2, w6` (Scale, Sign, `DEF/USE`)** | `(1, 0, 3)` | Non-uniform `<Transform scale>` (`w1=1`), backface sign $n \cdot v$ (`w2=0`), and `DEF/USE` multi-path instancing (`w6=3`) | `<SpotLight>` conserves `Umbra + Penumbra + Shadow` = $\lvert H(\Omega)\rvert + U + E = \lvert K\rvert$ |

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:quantum_context_return`, $|K| = 7$)**: Evaluating Observation 1 at anchor `('quantum', 0, 0, 0)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 5 - 1 = 4$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 2$ states ($M(x) = 6$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = 3$ across $[-5, 3]$):

$$U(x; a) + E(x; a) = 4 + 2 = 6 = M(x), \qquad \frac{4}{6} + \frac{2}{6} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `('quantum', 0, 0, 0)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 4, 2, 0)` (summing to `|K| = 7`) exhibits `E_12(x) = 0` (total union cover `H(p) union H(f) = K` — every state matches at least one observation); `U_min = 0 < U_max = 4` (mixed regular/singular rank-drop seam across `K`). Across the 7-point Bloch cross, Pauli-Z and Pauli-X axes cover the origin so `E_12(x) = 0` at the center (`xor_gap = 1`), while off-axis states jump up to `U = 4` until complementary Pauli readings intersect at `|H(Omega)| = 1`. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: Neither observation alone determines the other; only their joint intersection $H(x; \{0\}) \cap H(x; \{1\})$ closes ambiguity. Out of `15` marginal output combinations, only `7` occur on valid states, leaving **`|N(R)| = 8` impossible joint pairs** (for instance `((1, 0), (1/2, 0)), ((1, 0), (-1/2, 0))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:quantum_context_return` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 8$ inadmissible `(Obs 1, Obs 2)` pairs (`15 - 7 = 8`). Minimal cross-boundary interaction requires `3` bit(s) from Observation 2 ($\lceil \log_2(5) \rceil = 3$ across $U \in [0, 4]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:quantum_context_return` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:quantum_context_return`, Observation 1 fiber size reaches `|H(p)| <= 5` (with `U(x; a) = 4` here and `U <= 4` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:quantum_context_return`).
- **Verified Equation Domains**:
  - **`interaction_constitution:quantum_context_return`** (`|K| = 7`, attained output pairs `|A(R)| = 7`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 3 x 5 = 15`, **impossible joint pairs `|N(R)| = 8`**): `|H(p)| in [1, 5]`, `|H(f)| in [1, 3]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 4]`, span `M in [6, 6]`, contrast `D in [-5, 3]`. Anchor `('quantum', 0, 0, 0)` -> `Obs 1 = (1/2, 1/2)`, `Obs 2 = (0, 0)` (`|H(p)|=5`, `E=2`, `|H(Omega)|=1`, `U=4`, `M=6`, `D=3`).
  - **`interaction_constitution:maxwell_flux_bound`** (`|K| = 81`, attained output pairs `|A(R)| = 10`, `unique_occurrence_by_state = False`, marginal grid `|U(R)| = 5 x 5 = 25`, **impossible joint pairs `|N(R)| = 15`**): `|H(p)| in [1, 32]`, `|H(f)| in [4, 33]`, `|H(Omega)| in [1, 16]`, aliases `U in [0, 20]`, span `M in [65, 80]`, contrast `D in [-79, -17]`. Anchor `((-1, 0), (0, -1))` -> `Obs 1 = 2`, `Obs 2 = 1` (`|H(p)|=24`, `E=57`, `|H(Omega)|=4`, `U=20`, `M=77`, `D=-33`).
  - **`interaction_constitution:join_projection_order`** (`|K| = 5`, attained output pairs `|A(R)| = 5`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 3 x 3 = 9`, **impossible joint pairs `|N(R)| = 4`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 2]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [4, 4]`, contrast `D in [-3, -1]`. Anchor `(0, 0, 0)` -> `Obs 1 = 0`, `Obs 2 = 0` (`|H(p)|=2`, `E=3`, `|H(Omega)|=1`, `U=1`, `M=4`, `D=-1`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`CONCEPT-X3D-SCENE`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 2` excluded (distinct from 7-bit complement `0x7F ^ 0x58 = 0x27` = `'''`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 4` unresolved (`U in [0, 4]`, `U + E = 6 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 8$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 7 \hookrightarrow K'$; 12-bit vector `0x45B` (`64/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A3_INTERIOR_SLOT`, `A6_HAS_FORBIDDEN_JOINT_PAIRS`, `A10_MULTI_SCENE_ROLE`; attribute `A2_EVEN_PARITY_INDEX` is `0` here and `1` at [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md)) |

## 6. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`CONCEPTS/00_SCENE_AND_INDEX_ATLAS.md`](00_SCENE_AND_INDEX_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: `ISO/IEC 19775` (`X3D Architecture`), `Viewpoint` quotient projection, `Transform` matrix multiplication & inverse, 3D rotation, `DEF/USE` occurrence vs. state distinction
- **Typed Greek Operations**: 8-vertex binary cube `{0,1}^3`, `theta` & `omega` (angular aperture & rotation frequency), `chi` (chirality), `Phi` & `Psi` (flux & spinodal potential)
- **Latin & Companion Roles**: [`CONCEPT-SCENE`](SCENE_DOSSIER.md), [`CONCEPT-EQUIPOISE`](EQUIPOISE_DOSSIER.md) (Umbra/Penumbra/Shadow conservation $\Delta E(x; J) = -\Delta U(x; J)$), [`LAT-X`](../FIELDS/07_LINGCODE/LAT_X_DOSSIER.md) (`X3D` / cross product $E \times B$), [`DIGIT-3`](../NUMERALS/NUM_03_THREE_FIRST_GAP_AND_FANO_TRIAD_DOSSIER.md) (`3` in `3D`), [`LAT-D`](../FIELDS/05_NOTATION/LAT_D_DOSSIER.md) (`3D` / `DEF`), [`LAT-V`](../FIELDS/05_NOTATION/LAT_V_DOSSIER.md) (`Viewpoint`)
- **Verified Equation Domains**: `interaction_constitution:quantum_context_return`, `interaction_constitution:maxwell_flux_bound`, `interaction_constitution:join_projection_order`
- **Primary Integer & Combinatorial Invariants**: Binary cube vertex count $2^3 = 8$ ($\{0,1\}^3$), projective ray count $2^3 - 1 = 7$ of the punctured Fano frustum, centered octahedral / tetrahedral 3D lattice shell counts
- **Complementary & Kernel Invariants**: Planar arrangement region counts $\binom{n}{2} + 1$ after projecting 3D arrangements onto 2D and losing depth $z$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('quantum', 0, 0, 0)` in `interaction_constitution:quantum_context_return` ($|K| = 7$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 5$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:quantum_context_return`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`CONCEPT-X3D-SCENE`)**: What observable $O(\text{role}; x)$ and variation law does `CONCEPT-X3D-SCENE` evaluate on `interaction_constitution:quantum_context_return`, and how does its 7-bit mirror `0x7F ^ 0x58` differ from carrier exclusion?
4. **X3D `<Viewpoint>` & `<Transform>` Witnesses `w4 = 1` and `w3 = 2`**: Why does `w4 = 1` arise in 3D-to-2D `<Viewpoint>` projection, and what does `w3 = 2` measure along a two-stage scene pipeline?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 5 - 1 = 4$ and $E(x; a) = |K| - |H(p)| = 7 - 5 = 2$, with $4 + 2 = 6 = M(x)$ (`4/6 + 2/6 = 1`).
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 15$ marginal grid combinations, $|A(R)| = 7$ occur, leaving **$|N(R)| = 8$** impossible joint output pairs.
- **Answer 3**: `CONCEPT-X3D-SCENE` evaluates `O(X3D; node_path) = (viewport_projection, SpotLight_partition(|H(Omega)|, U, E)) with |H(Omega)| + U + E = |K|` with variation law `Single-axis projection collapses transverse coordinates (U = 4 at z = 0 on |K| = 7), resolved by orthogonal camera/coherence axes`. Its 7-bit ASCII mirror is `0x7F ^ 0x58 = 0x27` (`39` = `'''`, `88 + 39 = 127`, bit weight `3 + 4 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 2`) depends strictly on the declared domain $K$.
- **Answer 4**: Although embedding a 2D polygon `(a_1, a_2) -> (a_1, a_2, 0)` into 3D is injective, the adjoint `<Viewpoint>` projection `(x, y, z) -> (x, y)` annihilates the `1`-dimensional line-of-sight depth subspace `span{(0, 0, 1)}` (`w4 = 1`). Along a quadratic stage `F(u) = u^2` at `L = 1, N = 1`, `(L + N)^2 - L^2 = 3` differs from `N^2 = 1` by the bilinear basepoint coupling `2 L N = 2` (`w3 = 2`).

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [ISO 80000-2](ISO80000_TYPOGRAPHIC_AND_UNIT_DISAMBIGUATION_DOSSIER.md) · **[Concepts & Continuum](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [ISO STEP B-Rep](STEP_BREP_TOPOLOGY_AND_DATUM_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
