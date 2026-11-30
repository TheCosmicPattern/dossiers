# `CONCEPT-STEP-BREP` (`ISO 10303 (STEP)`) — Boundary Representation (B-Rep), Topological Incidence & A | B | C Datums

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Concepts & Continuum](README.md)** · ← [ISO X3D](X3D_SCENE_GRAPH_LIGHTING_AND_VIEWPOINT_DOSSIER.md) \| [Concepts Atlas](00_SCENE_AND_INDEX_ATLAS.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: ISO 10303 (STEP) — Boundary Representation (`B-Rep`), Topological Incidence (`oriented_edge`, `edge_loop`, `closed_shell`) vs. Metric Geometry, $\partial_1 \circ \partial_2 = 0$ & `A | B | C` Datum Closure

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`CONCEPT-STEP-BREP`)**: Explains why `ISO 10303` STEP separates `Geometry` (pointwise shape) from `Topology` (incidence connectivity), cancels interior co-edges via `d_1 o d_2 = 0` (`cycle_flux_return`), and locks 6 DOF via ordered `[A | B | C]` datum frames (`< = > ^ 0x7F = C B A`).
- **7-Bit Complement & Parity Geometry**: `0x53` ('S') $\oplus \mathtt{0x7F} = \mathtt{0x2C}$ (','; `83 + 44 = 127`, bit-weights `4 + 3 = 7`) — distinct from carrier exclusion ($E = 20$).
- **Concrete Picture (`CONCEPT-STEP-BREP` on `cycle flux return`)**: In `cycle_flux_return` (`|K| = 27`), a closed 3-edge boundary loop with net circulation `e1 + e2 + e3 = 0` hides `7` distinct oriented edge assignments (`U = 6`): ISO 10303 STEP B-Rep retains explicit oriented co-edges (`d_1 o d_2 = 0`) and non-commutative `[A | B | C]` datums lost by unindexed triangle soups.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`CONCEPT-STEP-BREP`** | Retains closed-loop magnetic flux alone, omitting local edge-potential gauge coordinates. | Verifies watertight B-Rep co-edge cancellation (`d_1 o d_2 = 0`), metric triangle feasibility (`w5 = 10`), and 6-DOF `[A \| B \| C]` datum closure in CAD kernels. |

- **Minimal Executable Witness (`magnetic:cycle_flux_return`, $|K| = 27$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `('cycle', -1, 0, 1)` retains $|H(p)| = 7$ compatible candidates (`1` reference state + **$U = 6$ unresolved aliases**) and leaves **$E = 20$ excluded states** ($U + E = 6 + 20 = 26 = M(x)$), with **$|N(R)| = 162$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 6$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "CONCEPT-STEP-BREP"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('cycle', -1, 0, 1)` | `0` | `(-1, 0, 1)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('cycle', -1, 1, 0)` | `0` | `(-1, 1, 0)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('cycle', -1, -1, -1)` | `-3` | `(-1, -1, -1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('cycle', -1, -1, 0)` | `-2` | `(-1, -1, 0)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`CONCEPT-STEP-BREP`) |
|---|---|
| **Identifier & Notation** | `CONCEPT-STEP-BREP` (`ISO 10303 (STEP)`) — **Boundary Representation (`B-Rep`)** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x53` (`83`, `0b1010011`, 4-bit codeword `0100`) $\leftrightarrow$ `0x2C` (`44` = `','`; `83 + 44 = 127`, bit weight `4 + 3 = 7`) |
| **Verification Domain ($K$)** | `magnetic:cycle_flux_return` ($\lvert K \rvert = 27$, $\lvert H(p) \rvert \in [1, 7]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('cycle', -1, 0, 1)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `edges (e1, e2, e3) in {-1, 0, 1}^3 in cycle_flux_return (\|K\| = 27) & ISO 10303-42 B-Rep / datum [A \| B \| C]` \| **Evaluation**: `O(STEP_BREP; solid) = (loop_sum e1 + e2 + e3, oriented_edges (e1, e2, e3), Euler V - E + F, datum [A \| B \| C])` \| **Difference**: `Zero net loop sum e1 + e2 + e3 = 0 pools 7 oriented edge triples (U = 6) in cycle_flux_return until individual co-edges are retained` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | **Homological / Loop-Flux Quotient (`cycle_flux_return` $\lvert K\rvert=27$, `electromagnetic_gauge_transport` $\lvert K\rvert=6$)**: `primary_reading` is the closed `edge_loop` sum $\Phi = f_{12} + f_{23} + f_{31}$ (or boundary status $(\sum \text{edges} == (0,0), \oint E \cdot dl == 0)$ in `holonomy_not_emission`). |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | **Datum Reference Frame Section (`A \| B \| C` / `s(0)` in `section_independent_calibration`)**: Fixes the 6 Euclidean gauge degrees of freedom (`y\|_J` anchor rows). |
| **Kernel Residual ($\ker(q; s)$)** | **For Closed-Loop Circulation $\Phi = \oint_{\text{loop}} f$ (`cycle_flux_return` $\lvert K\rvert=27$, `electromagnetic_gauge_transport` $\lvert K\rvert=6$)**: The 2-dimensional vertex-potential coboundary gauge $d_0 \phi$ (`further_reading` $(f_{12}, f_{23})$ in `cycle_flux_return`, where $\lvert H(p)\rvert \in [1, 7], U(x; J) \in [0, 6]$; and $\lvert H(p)\rvert = 3, U(x; J) = 2, \lvert H(\Omega)\rvert = 1$ in `electromagnetic_gauge_transport`). |
| **Annihilator ($C \cdot E = 0$) & Closure** | **Boundary-of-Boundary Annihilator ($\partial_1 \circ \partial_2 = 0$, $d_1 \circ d_0 = 0$)**: $C E = \partial_1 \partial_2 = 0$ ($\mathrm{im}\,\partial_2 \subseteq \ker \partial_1$), while $\ker \partial_1 / \mathrm{im}\,\partial_2 = H_1(X)$ captures topological holes/flux ($b_1 = 1$, loop flux $\Phi$). \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=6$, excluded $E=20$, $U+E=26$, forbidden joint pairs $\lvert N(R) \rvert = 162$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Simplicial cell counts $(V, E, F, C) = \binom{n}{k}$ satisfying Euler alternation $\sum_{k=0}^n (-1)^k \binom{n}{k} = 0$ ($n \ge 1$), 3-connected planar polyhedral B-Rep topologies (Steinitz's theorem) \| **Complementary**: Factorial and half-factorial edge-gluing permutations ($n!,\, n!/2$) across orientable vs. non-orientable surfaces where co-edge cancellation requires signed orientation \| `python3 methodologies/implicative_math_engine.py --lookup "CONCEPT-STEP-BREP"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `S` (`U+0053` = 83 = `0x53`, 7-bit `0b1010011`, `[7,4,3]` codeword `0x52`, syndrome `1`, leader `0x01`, 7-bit complement `0x7F ^ 0x53 = 0x2C` = `','`); `T` (`U+0054` = 84 = `0x54`, 7-bit `0b1010100`, `[7,4,3]` codeword `0x55`, syndrome `1`, leader `0x01`, 7-bit complement `0x7F ^ 0x54 = 0x2B` = `'+'`); `E` (`U+0045` = 69 = `0x45`, 7-bit `0b1000101`, `[7,4,3]` codeword `0x55`, syndrome `5`, leader `0x10`, 7-bit complement `0x7F ^ 0x45 = 0x3A` = `':'`); `P` (`U+0050` = 80 = `0x50`, 7-bit `0b1010000`, `[7,4,3]` codeword `0x52`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x50 = 0x2F` = `'/'`)

### Domain & Projection Structure

- **Full Domain ($K$)**: Unites the **five realizations of ISO 10303 (STEP)** across the relational scenes: 
  1. **ISO 10303-42 Separation of Topological Incidence (`topological_representation_item`) from Metric Geometry (`geometric_representation_item`)**: 
     - **Topological Entities**: `vertex_point` (0-cells $C_0$), `edge_curve` & `oriented_edge` (1-cells $C_1$ with orientation `SAME = +1` vs. `OPPOSITE = -1`), `edge_loop` / `path` (1-cycles $Z_1 = \ker \partial_1$), `face_bound` / `face_outer_bound` / `advanced_face` (2-cells $C_2$, including inner through-holes), and `open_shell` / `closed_shell` / `manifold_solid_brep` (3-cells $C_3$); 
     - **Metric Geometric Carriers**: `cartesian_point` $(x, y, z)$, `direction`, `axis2_placement_3d`, `line`, `circle`, `b_spline_curve_with_knots`, `plane`, `cylindrical_surface`, `toroidal_surface`; 
  2. **Boundary-of-Boundary Law $\partial_1 \circ \partial_2 = 0$ & `oriented_edge` Co-Edge Cancellation (`holonomy_not_emission` $|K|=4$, `cycle_flux_return` $|K|=27$, `electromagnetic_gauge_transport` $|K|=6$)**: In a watertight `closed_shell`, each interior edge $e$ belongs to two faces with opposite `oriented_edge` senses (`+1` and `-1`), giving $\partial_1(\partial_2 S) = 0$. In `holonomy_not_emission`, triangle edges satisfy $e_{12} + e_{23} + e_{31} = (0, 0)$ while the interior face may carry nonzero radiative flux $E \times B \ne 0$. In `cycle_flux_return` and `electromagnetic_gauge_transport`, vertex coboundaries $d_0 \phi$ cancel around closed loops ($d_1 \circ d_0 = 0$), preserving gauge-invariant loop holonomy $\Phi = f_{12} + f_{23} + f_{31}$; 
  3. **Euler–Poincaré Characteristic $\chi = V - E + F = 2 - 2g$ & Through-Hole Genus (`circle_curve_hole_pi_boundary`)**: Distinguishes a circle as 1D curve ($2\pi r$), 2D face boundary ($\pi r^2$), and inner `face_bound` hole ($b_1 = 1, \oint d\theta = 2\pi$); 
  4. **ISO 10303-47 Datum Reference Frames (`[ A | B | C ]`) as Three-Gate Closure (`Gate 1 -> Gate 2 -> Gate 3`)**: A rigid 3D body has 6 degrees of freedom (`3 translation + 3 rotation`) fixed sequentially by `[ A | B | C ]`: 
     - **Primary Datum `A` (Gate 1: Non-Empty Fiber, arresting 3 DOF)**: Fixes primary plane / carrier $K$ ($F(J; c) \ne \varnothing$); 
     - **Secondary Datum `B` (Gate 2: Full Consistency, arresting 2 DOF)**: Fixes alignment line / zero aliasing $U(x; J) = 0$ ($F(J; c) = H(\Omega; x)$); 
     - **Tertiary Datum `C` (Gate 3: Gauge Anchor Pin, arresting 1 DOF)**: Pins remaining translation/gauge coset $y|_J$ in $(C y, y|_J)$ (`section_independent_calibration` reference $s(0)$) so $|H| = 1$. In 7-bit ASCII, **`A, B, C` (`65, 66, 67`)** are the exact `0x7F ^ c` complements of **`>, =, <` (`62, 61, 60`)**; 
  5. **STEP Architecture Mapped to Domain-Guarded Equations**: `geometric_representation_item` encodes the core equation significand, `topological_representation_item` encodes common-source incidence, typed links encode derivations, Integrated Resources (`Part 41–50`) vs. Application Protocols (`AP203/214/242`) encode canonical schema vs. reader views, and EXPRESS `WHERE`-rules encode explicit domain guards.
- **Forward Projection ($q : K \twoheadrightarrow I_p$)**: 1. **Homological / Loop-Flux Quotient (`cycle_flux_return` $|K|=27$, `electromagnetic_gauge_transport` $|K|=6$)**: `primary_reading` is the closed `edge_loop` sum $\Phi = f_{12} + f_{23} + f_{31}$ (or boundary status $(\sum \text{edges} == (0,0), \oint E \cdot dl == 0)$ in `holonomy_not_emission`). 2. **Combinatorial Topology Quotient**: Projects a metric B-Rep solid onto its cellular incidence graph `(V, E, F, S)` and $\chi = V - E + F$.
- **Right-Inverse Section ($s : I_p \hookrightarrow K$)**: 1. **Datum Reference Frame Section (`A | B | C` / `s(0)` in `section_independent_calibration`)**: Fixes the 6 Euclidean gauge degrees of freedom (`y|_J` anchor rows). 2. **Spanning-Tree Gauge Section (`cycle_flux_return`)**: Sets spanning-tree edges to zero (`f_{12} = 0, f_{23} = 0`) so loop flux concentrates on the chord edge $f_{31} = \Phi$.
- **Kernel Residual ($\ker(q; s)$)**:
  1. **For Closed-Loop Circulation $\Phi = \oint_{\text{loop}} f$ (`cycle_flux_return` $|K|=27$, `electromagnetic_gauge_transport` $|K|=6$)**: The 2-dimensional vertex-potential coboundary gauge $d_0 \phi$ (`further_reading` $(f_{12}, f_{23})$ in `cycle_flux_return`, where $|H(p)| \in [1, 7], U(x; J) \in [0, 6]$; and $|H(p)| = 3, U(x; J) = 2, |H(\Omega)| = 1$ in `electromagnetic_gauge_transport`). 
  2. **For Pure 1-Boundary Sum $\partial_1(\text{triangle}) = (0, 0)$ (`holonomy_not_emission` $|K|=4$)**: Vanishing boundary ($|H(p)| = 4, U(x; J) = 3, |H(\Omega)| = 1$) leaves unresolved whether the 2-face is static or radiating until `further_reading` separates radiative flux ($E \times B \ne 0$). 
  3. **For Combinatorial Topology Alone**: Continuous metric curvature, spline control points, and tolerance zone width ($M_0 + \ker E$).

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

1. **Co-Edge Cancellation (`+1` vs. `-1`) in Watertight Solids and Stokes/Hermite Telescoping**: Every interior shared edge in a STEP `closed_shell` is traversed once with `orientation = TRUE (+1)` and once with `orientation = FALSE (-1)`, canceling interior seams identically and leaving only the outer boundary—mirroring decimal carry telescoping and closed-loop coboundary cancellation. 
  2. **Cellular Decomposition with `{3, 6, 9}` Delimiter Seams**: The three normalized wall cuts `1/3, 2/3, 1` (`!V = {3, 6, 9}`) partition the 10-slot decimal block `[0..9]` into three open face cells `[0,1,2]`, `[4,5]`, `[7,8]` ($7$ interior slots $V = \{0,1,2,4,5,7,8\}$).

### Co-Present Coordinates Across the Shared Scene

Defines the chain-complex ($\partial^2 = 0$) and datum-closure (`A | B | C`) structure shared with [`CONCEPT-EQUIPOISE`](EQUIPOISE_DOSSIER.md) (`Gate 1 -> Gate 2 -> Gate 3`), [`CONCEPT-X3D-SCENE`](X3D_SCENE_GRAPH_LIGHTING_AND_VIEWPOINT_DOSSIER.md) (surface tessellation of B-Rep solids), [`CONCEPT-LINEAR-ARITHMETIC`](LINEAR_AND_ARITHMETIC_CONSTRUCTS_DOSSIER.md) (graph Laplacian $L = \partial_1 \partial_1^T + \partial_2^T \partial_2$), and [`OP-SEMICOLON`](../OPERATORS/OP_19_SEMICOLON_SCENE_HEADER_AND_STRATUM_SEAM_DOSSIER.md) (STEP `;` syntax).

### Involutions, Complements & Annihilators

1. **Co-Edge Inversion**: Every `oriented_edge` $(e, +1)$ pairs with $(e, -1)$ so $(e, +1) + (e, -1) = 0$ on interior seams. 2. **Datum Triad `A | B | C` (`65, 66, 67`) $\leftrightarrow$ `< = >` (`62, 61, 60`) and `'S','T','E','P'` Complements**: Under `0x7F ^ c`, `A, B, C` complement `>, =, <`, while `'S','T','E','P'` flip onto **`'S' (83) ^ ',' (44) = 0x7F`**, **`'T' (84) ^ '+' (43) = 0x7F`**, **`'E' (69) ^ ':' (58) = 0x7F`**, and **`'P' (80) ^ '/' (47) = 0x7F`** (tuple join `,`, chain sum `+`, incidence binder `:`, and quotient `/`).

## 4. Concrete Domain Witnesses (`w5 = 10`, `[A | B | C]` Datum Closure & `w1..w6`) in STEP B-Rep Solids

ISO 10303 (STEP) separates `topological_representation_item` incidence from `geometric_representation_item` metric realizability and pins rigid-body gauge via `[A | B | C]`, directly instantiating `w5 = 10` inside `w1..w6 = (1, 0, 2, 1, 10, 3)`:

| Witness | Value | Topological Incidence (`B-Rep`) | Metric / Datum Constraint (`ISO 10303-42 / -47`) |
|---|---:|---|---|
| **`w5` (Cycle vs. Metric)** | `10` | 3-edge `edge_loop` satisfies $\delta_{12} + \delta_{23} + \delta_{31} = 0$ ($\partial_1(\text{loop}) = 0$) | Candidate lengths `(1, 1, 12)` violate triangle inequality $c \le a + b$ by `12 - (1 + 1) = 10` (or `11 - 1 = 10` on `(1, 1, 11)`) |
| **`w4` (Tertiary Datum Pin)** | `1` | Primary plane `A` (`3` DOF) + secondary line `B` (`2` DOF) fix `5` of `6` $\mathrm{SE}(3)$ DOF | Tertiary point datum `C` arrests the final `1` translation gauge DOF (`3 + 2 + 1 = 6`) |
| **`w2` (Co-Edge Orientation)** | `0` | Watertight `closed_shell` pairs `oriented_edge` `(e, +1)` with `(e, -1)` | $(e, +1) + (e, -1) = 0$ (`w2 = 0` interior seam cancellation $\partial_1 \circ \partial_2 = 0$) |
| **`w1, w3, w6` (Units, Splines, AP Views)** | `(1, 2, 3)` | `length_measure_with_unit` (`w1=1`), curved B-spline transport (`w3=2`), and `3` sequential `[A \| B \| C]` gates (`w6=3`) | `'A' ^ '>' = 'B' ^ '=' = 'C' ^ '<' = 0x7F` binds ordered datum precedence |

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`magnetic:cycle_flux_return`, $|K| = 27$)**: Evaluating Observation 1 at anchor `('cycle', -1, 0, 1)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 7 - 1 = 6$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 20$ states ($M(x) = 26$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -13$ across $[-25, -13]$):

$$U(x; a) + E(x; a) = 6 + 20 = 26 = M(x), \qquad \frac{6}{26} + \frac{20}{26} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `('cycle', -1, 0, 1)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 6, 0, 20)` (summing to `|K| = 27`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor); `U_min = 0 < U_max = 6` (mixed regular/singular rank-drop seam across `K`). Tree-branch potentials telescope around closed mesh cycles (`U <= 6`), requiring explicit cycle-flux holonomy readings in Observation 2 to pin `|H(Omega)| = 1` across `|K| = 27` states. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `189` marginal output combinations, only `27` occur on valid states, leaving **`|N(R)| = 162` impossible joint pairs** (for instance `(0, (-1, -1, -1)), (0, (-1, -1, 0))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `magnetic:cycle_flux_return` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 162$ inadmissible `(Obs 1, Obs 2)` pairs (`189 - 27 = 162`). Minimal cross-boundary interaction requires `3` bit(s) from Observation 2 ($\lceil \log_2(7) \rceil = 3$ across $U \in [0, 6]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `magnetic:cycle_flux_return` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `magnetic:cycle_flux_return`, Observation 1 fiber size reaches `|H(p)| <= 7` (with `U(x; a) = 6` here and `U <= 6` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `magnetic:cycle_flux_return`).
- **Verified Equation Domains**:
  - **`magnetic:cycle_flux_return`** (`|K| = 27`, attained output pairs `|A(R)| = 27`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 7 x 27 = 189`, **impossible joint pairs `|N(R)| = 162`**): `|H(p)| in [1, 7]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 6]`, span `M in [26, 26]`, contrast `D in [-25, -13]`. Anchor `('cycle', -1, 0, 1)` -> `Obs 1 = 0`, `Obs 2 = (-1, 0, 1)` (`|H(p)|=7`, `E=20`, `|H(Omega)|=1`, `U=6`, `M=26`, `D=-13`).
  - **`interaction_constitution:holonomy_not_emission`** (`|K| = 4`, attained output pairs `|A(R)| = 4`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 1 x 4 = 4`, **impossible joint pairs `|N(R)| = 0`**): `|H(p)| in [4, 4]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [3, 3]`, span `M in [3, 3]`, contrast `D in [4, 4]`. Anchor `('constant-field', (1, 0), (0, 0), ((2, 0), (-1, 1), (-1, -1)))` -> `Obs 1 = (0, 0)`, `Obs 2 = (0, 1/2)` (`|H(p)|=4`, `E=0`, `|H(Omega)|=1`, `U=3`, `M=3`, `D=4`).
  - **`magnetic:electromagnetic_gauge_transport`** (`|K| = 6`, attained output pairs `|A(R)| = 6`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 2 x 6 = 12`, **impossible joint pairs `|N(R)| = 6`**): `|H(p)| in [3, 3]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [2, 2]`, span `M in [5, 5]`, contrast `D in [0, 0]`. Anchor `('gauge', (0, 1, 2), (2, -1, 3), (0, 0, 0))` -> `Obs 1 = (3, 0, 1)`, `Obs 2 = (0, 1, 2)` (`|H(p)|=3`, `E=3`, `|H(Omega)|=1`, `U=2`, `M=5`, `D=0`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`CONCEPT-STEP-BREP`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 20` excluded (distinct from 7-bit complement `0x7F ^ 0x53 = 0x2C` = `','`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 6` unresolved (`U in [0, 6]`, `U + E = 26 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 162$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 27 \hookrightarrow K'$; 12-bit vector `0x57F` (`512/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A2_EVEN_PARITY_INDEX`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`, `A10_MULTI_SCENE_ROLE`; all 12 specimen attributes active) |

## 6. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`CONCEPTS/00_SCENE_AND_INDEX_ATLAS.md`](00_SCENE_AND_INDEX_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: `ISO 10303-42` (`Geometric and topological representation`), `ISO 10303-47` (`Datums A|B|C`), `ISO 10303-21` (`STEP file encoding`), graph Laplacian, boundary/coboundary/cycle/homology, `circle_curve_hole_pi_boundary`
- **Typed Greek Operations**: `Delta` (boundary $\partial$ and coboundary $d = \partial^T$), `chi` (Euler–Poincaré characteristic $\chi = V - E + F - C$), `pi` (four-way disambiguation: 1D curve $2\pi r$, 2D disk $\pi r^2$, topological hole $b_1 = 1$), `Phi` (magnetic loop flux $\oint A \cdot dl$)
- **Latin & Companion Roles**: [`CONCEPT-EQUIPOISE`](EQUIPOISE_DOSSIER.md) (`3, 6, 9` cuts & Gate 1 -> Gate 2 -> Gate 3 closure), [`CONCEPT-X3D-SCENE`](X3D_SCENE_GRAPH_LIGHTING_AND_VIEWPOINT_DOSSIER.md) (rendering counterpart), [`OP-LT`](../OPERATORS/OP_14_LT_ORDER_BRA_DOSSIER.md), [`OP-EQUAL`](../OPERATORS/OP_17_EQUAL_EQUIPOISE_KERNEL_DOSSIER.md), [`OP-GT`](../OPERATORS/OP_15_GT_ORDER_KET_DOSSIER.md) (`< = >` $\leftrightarrow$ `C B A` Datum Reference Frame), [`LAT-V`](../FIELDS/05_NOTATION/LAT_V_DOSSIER.md), [`LAT-E`](../FIELDS/08_PHYSICS/LAT_E_DOSSIER.md), [`LAT-F`](../FIELDS/04_NUMERALS_AND_CODES/LAT_F_DOSSIER.md), [`LAT-B`](../FIELDS/02_LOGIC_AND_COMPOSITION/LAT_B_DOSSIER.md), [`LAT-C`](../FIELDS/08_PHYSICS/LAT_C_DOSSIER.md), [`LAT-A`](../FIELDS/07_LINGCODE/LAT_A_DOSSIER.md)
- **Verified Equation Domains**: `magnetic:cycle_flux_return`, `interaction_constitution:holonomy_not_emission`, `magnetic:electromagnetic_gauge_transport`
- **Primary Integer & Combinatorial Invariants**: Simplicial cell counts $(V, E, F, C) = \binom{n}{k}$ satisfying Euler alternation $\sum_{k=0}^n (-1)^k \binom{n}{k} = 0$ ($n \ge 1$), 3-connected planar polyhedral B-Rep topologies (Steinitz's theorem)
- **Complementary & Kernel Invariants**: Factorial and half-factorial edge-gluing permutations ($n!,\, n!/2$) across orientable vs. non-orientable surfaces where co-edge cancellation requires signed orientation

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('cycle', -1, 0, 1)` in `magnetic:cycle_flux_return` ($|K| = 27$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 7$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `magnetic:cycle_flux_return`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`CONCEPT-STEP-BREP`)**: What observable $O(\text{role}; x)$ and variation law does `CONCEPT-STEP-BREP` evaluate on `magnetic:cycle_flux_return`, and how does its 7-bit mirror `0x7F ^ 0x53` differ from carrier exclusion?
4. **STEP Topological Closure vs. Metric Witness `w5 = 10`**: Why can a 3-edge STEP `edge_loop` satisfy exact coboundary closure $\delta_{12} + \delta_{23} + \delta_{31} = 0$ and still fail solid realizability with defect `w5 = 10`?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 7 - 1 = 6$ and $E(x; a) = |K| - |H(p)| = 27 - 7 = 20$, with $6 + 20 = 26 = M(x)$ (`6/26 + 20/26 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 189$ marginal grid combinations, $|A(R)| = 27$ occur, leaving **$|N(R)| = 162$** impossible joint output pairs.
- **Answer 3**: `CONCEPT-STEP-BREP` evaluates `O(STEP_BREP; solid) = (loop_sum e1 + e2 + e3, oriented_edges (e1, e2, e3), Euler V - E + F, datum [A | B | C])` with variation law `Zero net loop sum e1 + e2 + e3 = 0 pools 7 oriented edge triples (U = 6) in cycle_flux_return until individual co-edges are retained`. Its 7-bit ASCII mirror is `0x7F ^ 0x53 = 0x2C` (`44` = `','`, `83 + 44 = 127`, bit weight `4 + 3 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 20`) depends strictly on the declared domain $K$.
- **Answer 4**: Coboundary closure $\delta_{12} + \delta_{23} + \delta_{31} = (z_2 - z_1) + (z_3 - z_2) + (z_1 - z_3) = 0$ checks only combinatorial 1-cycle connectivity (`topological_representation_item`), whereas assigning metric edge lengths `(1, 1, 12)` violates the Euclidean triangle inequality $c \le a + b$ by $12 - (1 + 1) = 10$ (`w5 = 10`), proving why STEP separates topology from `geometric_representation_item` and EXPRESS `WHERE`-rules.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [ISO X3D](X3D_SCENE_GRAPH_LIGHTING_AND_VIEWPOINT_DOSSIER.md) · **[Concepts & Continuum](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [Concepts Atlas](00_SCENE_AND_INDEX_ATLAS.md) →
<!-- COSMIC-NAV-BOTTOM -->
