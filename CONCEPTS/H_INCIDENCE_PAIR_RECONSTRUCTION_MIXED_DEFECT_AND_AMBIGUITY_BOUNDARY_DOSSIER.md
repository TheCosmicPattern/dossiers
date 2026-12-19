# `CONCEPT-H-RECONSTRUCTION-MIXED-DEFECT-AND-BOUNDARY` (`H-INCIDENCE RECONSTRUCTION & MIXED DEFECT`) — Two-Column H-Incidence Reconstruction, Mixed Defect Xi(u,v,w) & Composed Ambiguity Boundary

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Concepts & Continuum](README.md)** · ← [Slice Lifecycle](SLICE_LIFECYCLE_OPENER_DEVOLVER_AND_MUTUAL_NOT_COVERS_DOSSIER.md) \| [16 Operator Limits](DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: Two-Column $H$-Incidence Pair Reconstruction ($H^T = Q K = S D K$), Three-Point Mixed Defect Remainder Recovery $\Xi(u,v,w)$, Composed Ambiguity Boundary $B(R \circ p, E)$, Retained-Row Nullity $\mathrm{rank}(B) - \mathrm{rank}(B|_J)$ & Detector Covariance $m p - c e = \kappa$

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`CONCEPT-H-RECONSTRUCTION-MIXED-DEFECT-AND-BOUNDARY`)**: Dissolves bitwise `&` and `^` into section differences `H^T = Q K = S D K` (unimodularly intertwining floor quotients `Q` with divisibility incidence `D`), recovers remainders division-free via 4-point stencil `Xi(u, v, w)`, and tracks two-stage join ambiguity via `B(R o p, E)` (`linear_elimination`).
- **7-Bit Complement & Parity Geometry**: `0x48` ('H') $\oplus \mathtt{0x7F} = \mathtt{0x37}$ ('7'; `72 + 55 = 127`, bit-weights `2 + 5 = 7`) — distinct from carrier exclusion ($E = 20$).
- **Concrete Picture (`CONCEPT-H-RECONSTRUCTION-MIXED-DEFECT-AND-BOUNDARY` on `linear elimination`)**: Just as `z1 + z2` in `linear_elimination` (`|K| = 25`) merges internal pairs until the second coordinate is adjoined, dyadic section differences `H^T = Q*K = S*D*K` reconstruct `(u, v)`, `u & v`, and `u ^ v` without bitwise operators, and summing the 4-point floor stencil `Xi(u, v, v+j)` recovers `-(r_u - r_v)` without `mod`.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Logic · Arithmetic · Description) |
|---|---|---|
| **`CONCEPT-H-RECONSTRUCTION-MIXED-DEFECT-AND-BOUNDARY`** | Retains only the scalar sum `z1 + z2`, omitting internal counter-balancing differences `z1 - z2`. | Couples sum `z1+z2` with antisymmetric difference `z1-z2` (`U -> 0`); unifies two-stage relational join-ambiguity analysis `B(R o p, E)` with division-free remainder reconstruction via 4-point floor stencils. |

- **Minimal Executable Witness (`interaction_constitution:linear_elimination`, $|K| = 25$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `(-2, 2)` retains $|H(p)| = 5$ compatible candidates (`1` reference state + **$U = 4$ unresolved aliases**) and leaves **$E = 20$ excluded states** ($U + E = 4 + 20 = 24 = M(x)$), with **$|N(R)| = 200$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 4$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "CONCEPT-H-RECONSTRUCTION-MIXED-DEFECT-AND-BOUNDARY"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `(-2, 2)` | `0` | `(-2, 2)` | **Reference State** ($x \in H(\Omega; x)$) |
| `(-1, 1)` | `0` | `(-1, 1)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `(-2, -2)` | `-4` | `(-2, -2)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `(-2, -1)` | `-3` | `(-2, -1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`CONCEPT-H-RECONSTRUCTION-MIXED-DEFECT-AND-BOUNDARY`) |
|---|---|
| **Identifier & Notation** | `CONCEPT-H-RECONSTRUCTION-MIXED-DEFECT-AND-BOUNDARY` (`H-INCIDENCE RECONSTRUCTION & MIXED DEFECT`) — **Two-Column $H$-Incidence Pair Reconstruction ($H^T = Q K = S D K$)** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x48` (`72`, `0b1001000`, 4-bit codeword `1001`) $\leftrightarrow$ `0x37` (`55` = `'7'`; `72 + 55 = 127`, bit weight `2 + 5 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:linear_elimination` ($\lvert K \rvert = 25$, $\lvert H(p) \rvert \in [1, 5]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `(-2, 2)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(z1, z2) in linear_elimination (\|K\| = 25), H^T = Q*K = S*D*K, & Xi(u,v,w) = (q(u)-q(v)) - (q(u-v+w)-q(w))` \| **Evaluation**: `O(H_RECON; u, v) = (two_column_sum H_j(u) + H_j(v) in {0, 1, 2}, -sum_{j!=0} Xi(u, v, v+j) == r_u - r_v)` \| **Difference**: `Resolves sum-aliased pairs (z1 + z2 in linear_elimination, U <= 4) and recovers r_u - r_v purely from floor steps q(-) without mod` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | **Two-Column $H$-Incidence Sum**: $H(w, j) = H(j, u) + H(j, v) \in \{0, 1, 2\}$ along $M(j) = 2^j\mathbb{Z}$. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | **Width-Two Unit-Span Section ($\Phi(2)$)**: $\Phi(2; 0) = (0, 0)$ (jointly zero), $\Phi(2; 1) \in \{(0, 1), (1, 0)\}$ (asymmetric assignment on symmetric difference $k$), and $\Phi(2; 2) = (1, 1)$ (shared intersection $h$). |
| **Kernel Residual ($\ker(q; s)$)** | **New Collisions Created by Coarse Stage $R$**: The second term $\exists_R(\forall_p(E)) \cap \exists_R(\forall_p(!E))$ in $B(R \circ p, E)$, where pure $p$-fibers collide under $R$. |
| **Annihilator ($C \cdot E = 0$) & Closure** | **Linear Slope Cancellation in $\Xi(u, v, w)$**: $F(u) - F(v) + F(w) - F(u - v + w)$ cancels $x / M$ (`u - v + w - (u - v + w) = 0`), leaving only the remainder coboundary. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (joint agreement has $U = 0$; aliases $U=4$, excluded $E=20$, $U+E=24$, forbidden joint pairs $\lvert N(R) \rvert = 200$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Signed suffix-prefix balance sequence $a(n) = D(\nu; h)$, Euclidean quotient table $Q(n,k) = C(k; n, 0) = \lfloor n/k \rfloor$ in $H^T = Q K$, divisibility incidence $D(n,k) = [k \mid n]$ in $Q = S D$, dyadic slice sum $B(s) = s\cdot 2^{s-1}$ and slice length $L(s) = (s+2)2^{s-1}$ \| **Complementary**: Remainder $\rho(u,h)=-\sum_{j=1}^{M-1}\Xi(u,-h,j-h)$ since $\rho(-h,h)=0$. With $v=0$ the same recovery is relative to $\rho(0,h)$. Next-level carry $\kappa(j+1) = C(2; H(w,j), 0)$ \| `python3 methodologies/implicative_math_engine.py --lookup "CONCEPT-H-RECONSTRUCTION-MIXED-DEFECT-AND-BOUNDARY"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `H` (`U+0048` = 72 = `0x48`, 7-bit `0b1001000`, `[7,4,3]` codeword `0x4C`, syndrome `3`, leader `0x04`, 7-bit complement `0x7F ^ 0x48 = 0x37` = `'7'`); `Ξ` (`U+039E` = 926 = `0x39E`, 7-bit `0b0011110`, `[7,4,3]` codeword `0x1E`, syndrome `0`, leader `0x00`, 7-bit complement `0x7F ^ 0x1E = 0x61` = `'a'`); `B` (`U+0042` = 66 = `0x42`, 7-bit `0b1000010`, `[7,4,3]` codeword `0x52`, syndrome `5`, leader `0x10`, 7-bit complement `0x7F ^ 0x42 = 0x3D` = `'='`); `κ` (`U+03BA` = 954 = `0x3BA`, 7-bit `0b0111010`, `[7,4,3]` codeword `0x2A`, syndrome `5`, leader `0x10`, 7-bit complement `0x7F ^ 0x3A = 0x45` = `'E'`)

### Domain & Projection Structure

- **Full Domain ($K$)**: Unites the **five algebraic reconstruction, remainder-recovery, ambiguity-boundary, and covariance laws**: 
  1. **Two-Column $H$-Incidence Pair Reconstruction & $H^T = Q K = S D K$ (Replacing Bitwise `&` and `^`)**: Along the dyadic tower $M(j) = 2^j\mathbb{Z}$ ($M(\mathrm{succ}(j)) = M(j) + M(j)$), every coordinate bit is a section difference:

     $$H(j, u) = C\bigl(M(\mathrm{succ}(j));\, u,\, M(j)\bigr) - C\bigl(M(\mathrm{succ}(j));\, u,\, 0\bigr) = C\bigl(M(j);\, u,\, 0\bigr) - 2\,C\bigl(M(\mathrm{succ}(j));\, u,\, 0\bigr), \qquad H^T = Q K = S D K,$$

     where $Q(n, k) = C(k; n, 0) = \lfloor n/k \rfloor$, $S$ is prefix summation, and $D(n, k) = C(k; n, 0) - C(k; \mathrm{pred}(n), 0) = [k \mid n]$. For any pair $(u, v)$ at level $j$, the two-column sum $H(w, j) := H(j, u) + H(j, v) \in \{0, 1, 2\}$ classifies every coordinate by pure integer incidence: `0` is jointly absent, `1` is the symmetric-difference support $k$ (where $\Phi(2; w, j) \in \{(0, 1), (1, 0)\}$ assigns the coordinate to $u$ or $v$), and `2` is the shared intersection $h$ (where $\Phi(2; 2) = (1, 1)$ and $C(2; H(w, j), 0) = 1 = \kappa(j+1)$ is the next-level carry);
  2. **Three-Point Mixed Defect $\Xi(u, v, w)$ & Division-Free Remainder-Difference Recovery**: For any step counter $F(x) = C(M; x, h)$:

     $$\Xi(u, v, w) := F(u) - F(v) + F(w) - F(u - v + w) \in \{-1, 0, +1\}$$

     cancels all linear numerators identically ($u - v + w - (u - v + w) = 0$) and depends only on relative remainders $\rho(x, h) = x + h - M\,F(x)$. Summing over nonzero coset shifts recovers the remainder difference without division or `mod`:

     $$\sum_{j \in (\mathbb{Z}/M)\setminus\{0\}} \Xi(u, v, v + j) = -\bigl(\rho(u, h) - \rho(v, h)\bigr);$$

  3. **Parameter-Explicit / Zero-Numeral-Subscript Formulation**: Expresses all structural identities using explicit functional slots and self-products ($x + x$, $g \cdot g$, $I(G) \cdot I(G)$): $u + h = m c + \rho$, $m c - u = h - \rho \in \ker H = \mathrm{im}\,R$; unimodular suffix basis $W(M; j, h) = [h \ge m - j]$ and $\sum_{j \in \text{slice } s} D(j) = B(s) = s\cdot 2^{s-1}$; action-groupoid cocycle $C(M; u+v, h) = C(M; u, h) + C(M; v, \sigma(u, h))$ and $C(M N; u, h + m t) = C(N; C(M; u, h), t)$; and group-ring weight inverse $(m+d)e(0) - J_G$ in $\mathbb{Z}[G]$ with $I(G)/(I(G)\cdot I(G)) \cong G$; 
  4. **Composed Ambiguity Boundary $B(R \circ p, E)$, Retained-Row Nullity $\mathrm{rank}(B) - \mathrm{rank}(B|_J)$ & Conditional Product Omissions $B^\pm(J; p, d)$**: Under $K \xrightarrow{p} p(K) \xrightarrow{R} Z$, the ambiguity boundary $B(p, E) = \exists_p(E) \cap \exists_p(!E)$ decomposes as:

     $$B(R \circ p, E) = \exists_R\bigl(B(p, E)\bigr) \;\cup\; \Bigl(\exists_R\bigl(\forall_p(E)\bigr) \cap \exists_R\bigl(\forall_p(!E)\bigr)\Bigr).$$

     For any generator $B$ with annihilator $C B = 0$ ($\ker C = \mathrm{im}\,B$), retaining anchor rows $J$ leaves nullity $\dim \ker(y \mapsto (C y, y|_J)) = \mathrm{rank}(B) - \mathrm{rank}(B|_J)$; for product $Y(p) = \prod_{j \in I} p(j)$, opposite-endpoint omissions $B^+(J; p, d) = Y(p+d) - Y(p+d|_J)$ and $B^-(J; p, d) = Y(p) - Y(p+d|_{!J})$ satisfy $\Delta Y = B^+(J; p, d) - B^-(!J; p, d)$;
  5. **Summation-by-Parts Pairing, Detector Covariance $m p - c e = \kappa$, $3\times 3$ Positivity Counterexamples & Affine Semigroup Commutator**: $E(\nu) + E(\nu) = (e(\mathrm{first}) + e(\mathrm{last}))D(\nu, K) + \sum_h (e(m-h) - e(\mathrm{prev}(m-h)))D(\nu, h)$; weighted covariance is $m p - c e = \kappa = \sum_{i < j} w(i)w(j)(C(i)-C(j))(E(i)-E(j))$; positive $1\times 1$ and $2\times 2$ principal minors ($9/25 > 0, 16/25 > 0$) need not yield $3\times 3$ positivity ($\det = -7/25 < 0, -3/5 < 0$); and affine layer maps $(t, (1-t)S)$ have input-independent commutator $I_{2 \leftarrow 1} - I_{1 \leftarrow 2} = (1-t)(1-t')(S' - S)$.
- **Forward Projection ($q : K \twoheadrightarrow I_p$)**: 1. **Two-Column $H$-Incidence Sum**: $H(w, j) = H(j, u) + H(j, v) \in \{0, 1, 2\}$ along $M(j) = 2^j\mathbb{Z}$. 2. **Mixed-Defect Remainder Quotient**: Maps $(u, v)$ to $-\sum_{j \ne 0} \Xi(u, v, v+j) = \rho(u, h) - \rho(v, h)$.
- **Right-Inverse Section ($s : I_p \hookrightarrow K$)**: 1. **Width-Two Unit-Span Section ($\Phi(2)$)**: $\Phi(2; 0) = (0, 0)$ (jointly zero), $\Phi(2; 1) \in \{(0, 1), (1, 0)\}$ (asymmetric assignment on symmetric difference $k$), and $\Phi(2; 2) = (1, 1)$ (shared intersection $h$). 2. **Full-Rank Anchor Section ($\mathrm{rank}(B|_J) = \mathrm{rank}(B)$)**: Forces compatibility nullity $\mathrm{rank}(B) - \mathrm{rank}(B|_J) = 0$.
- **Kernel Residual ($\ker(q; s)$)**: 1. **New Collisions Created by Coarse Stage $R$**: The second term $\exists_R(\forall_p(E)) \cap \exists_R(\forall_p(!E))$ in $B(R \circ p, E)$, where pure $p$-fibers collide under $R$. 2. **Unpinned Generator Modes ($\mathrm{rank}(B) - \mathrm{rank}(B|_J)$)**: Kernel directions of $B$ vanishing on anchor rows $J$.

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

1. **Dissolving Bitwise Operations Into $H^T = Q K = S D K$**: Because quotient table $Q(n, k) = \lfloor n/k \rfloor = C(k; n, 0)$ equals prefix sum $S D$ of divisibility $D(n, k) = [k \mid n]$, dyadic tower contrast $K$ extracts every binary digit $H(j, u)$ as an integer section difference—turning bitwise `AND`, `XOR`, and carry $\kappa(j+1)$ into width-two $\Phi(2)$ coordinates (`0`, `1`, `2`) of $H(j, u) + H(j, v)$. 
  2. **Division-Free Remainder Recovery via $\Xi(u, v, w)$**: Canceling linear slope across parallelogram $(u, v, w, u-v+w)$ isolates the step discontinuity whose nonzero coset sum equals $-(\rho(u,h) - \rho(v,h))$.

### Co-Present Coordinates Across the Shared Scene

Propagates $H^T = Q K = S D K$ pair reconstruction, $\Xi(u,v,w)$ remainder-difference recovery, $B(R \circ p, E)$ ambiguity composition, and $\mathrm{rank}(B) - \mathrm{rank}(B|_J)$ compatibility nullity across all dossiers and atlases.

### Involutions, Complements & Annihilators

1. **Opposite-Endpoint Product Omission Involution**: $\Delta Y = Y(p+d) - Y(p) = B^+(J; p, d) - B^-(!J; p, d)$, where $B^+(J; p, d)$ and $B^-(J; p, d)$ isolate identical cross-boundary strata from opposite endpoints. 2. **Mixed-Defect Antisymmetry**: Swapping $u \leftrightarrow v$ negates $\sum_{j \ne 0} \Xi(u, v, v+j) = -(\rho(u,h) - \rho(v,h))$.

## 4. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:linear_elimination`, $|K| = 25$)**: Evaluating Observation 1 at anchor `(-2, 2)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 5 - 1 = 4$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 20$ states ($M(x) = 24$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -15$ across $[-23, -15]$):

$$U(x; a) + E(x; a) = 4 + 20 = 24 = M(x), \qquad \frac{4}{24} + \frac{20}{24} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`)**. At `(-2, 2)` the counts agreeing on both, 1 alone, 2 alone and neither are `(1, 4, 0, 20)` out of `|K| = 25`, with `U_2(x) = 0` (agreement on 2 implies agreement on 1 here), `U_min = 0 < U_max = 4` (the implication from 1 to 2 holds elsewhere). Boundary sums (`z1 + z2 = +-4`) already isolate corners (`U = 0`), whereas balanced interior sums like `z1 + z2 = 0` pool up to 5 counter-flowing pairs (`U = 4`, `(-z, +z)`) until a second independent coordinate closes `|H(Omega)| = 1`. One XOR of present disagreement patterns is missing (`xor_gap = 1`).
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Agreement on 2 implies agreement on 1 throughout. Agreement on 1 permits different values of 2 somewhere in this table. Out of `225` marginal output combinations, only `25` occur on valid states, leaving **`|N(R)| = 200` impossible joint pairs** (for instance `(0, (-2, -2)), (0, (-2, -1))`).
- **Shared record**: At most 5 distinct joint records agree on Observation 1 and at most 1 on Observation 2. With either column available at decoding, one code for the records needs exactly 5 labels (3 fixed-width bits). See SCENE §1.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:linear_elimination` (explicit operator annihilator in Section 2).
- **Occurrences**: Each of the 25 records occurs once in this table.
- **Verified Equation Domains**:
  - **`interaction_constitution:linear_elimination`** (`|K| = 25`, attained output pairs `|A(R)| = 25`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 9 x 25 = 225`, **impossible joint pairs `|N(R)| = 200`**): `|H(p)| in [1, 5]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 4]`, span `M in [24, 24]`, contrast `D in [-23, -15]`. Anchor `(-2, 2)` -> `Obs 1 = 0`, `Obs 2 = (-2, 2)` (`|H(p)|=5`, `E=20`, `|H(Omega)|=1`, `U=4`, `M=24`, `D=-15`).
  - **`magnetic:section_independent_calibration`** (`|K| = 32`, attained output pairs `|A(R)| = 32`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 16 x 32 = 512`, **impossible joint pairs `|N(R)| = 480`**): `|H(p)| in [2, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [1, 1]`, span `M in [31, 31]`, contrast `D in [-28, -28]`. Anchor `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` -> `Obs 1 = (2, -10/3, -4/3, -2, -4, 0, 21)`, `Obs 2 = ((1, -5/2, -1, -1, -2, 0, 21/2), (1, -5/6, -1/3, -1, -2, 0, 21/2))` (`|H(p)|=2`, `E=30`, `|H(Omega)|=1`, `U=1`, `M=31`, `D=-28`).
  - **`interaction_constitution:join_projection_order`** (`|K| = 5`, attained output pairs `|A(R)| = 5`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 3 x 3 = 9`, **impossible joint pairs `|N(R)| = 4`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 2]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [4, 4]`, contrast `D in [-3, -1]`. Anchor `(0, 0, 0)` -> `Obs 1 = 0`, `Obs 2 = 0` (`|H(p)|=2`, `E=3`, `|H(Omega)|=1`, `U=1`, `M=4`, `D=-1`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`CONCEPT-H-RECONSTRUCTION-MIXED-DEFECT-AND-BOUNDARY`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 20` excluded (distinct from 7-bit complement `0x7F ^ 0x48 = 0x37` = `'7'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 4` unresolved (`U in [0, 4]`, `U + E = 24 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 200$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Joint agreement** | All occurrences with the same recorded values $H(x; \Omega)$ | Every joint record occurs once. |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 25 \hookrightarrow K'$; 12-bit vector `0xD7B` (`512/4096` closures, key `A1_PRINTABLE_MIRROR`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`, `A10_MULTI_SCENE_ROLE`, `A11_STAIRCASE_OR_SLICE_INVARIANT`; attribute `A2_EVEN_PARITY_INDEX` is `0` here and `1` at [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md)) |

### An actual ordered-pair return, not just the two-column tally

For $0\le u,v<M$ and $2^w\ge M$, let $t_j=H(j,u)+H(j,v)$. The integer sum $S=\sum_j2^jt_j$ leaves the positions with tally one unassigned. At offset zero the signed difference is $D=-\sum_{j=1}^{M-1}\Xi(u,v,v+j)$. Hence $u=(S+D)/2$ and $v=(S-D)/2$. Check parity, range and every original tally. For example, at width two the tallies $(2,0)$ and $(0,1)$ both weigh two. With $D=0$ only the first admits $(1,1)$. For signed inputs in $[-2,2]$ shift both by two and take $M\ge5$, then undo the shift. A shorter tally or an unknown wrap requires separate evidence.

On the ten-digit circle $(0,0)$ and $(5,5)$ both have sum zero modulo ten and signed difference zero. On a connected network of $n$ unrestricted residues, compatible edge differences and a compatible modular sum with unit weights leave $\gcd(M,n)$ assignments. The [anchored-difference theorem](https://github.com/TheCosmicPattern/axioms/blob/main/axioms/residual_closure.md#retaining-differences-and-anchors-the-common-shift-residual) handles arbitrary weights and disconnected components.

### Where does the difference occur?

Keep the actual shifts, including their zeros. Write $a=\rho(u,h)$ and $b=\rho(v,h)$. Subtracting the two floor increments yields

$$\Xi(u,v,v+j)=[b\ge M-j]-[a\ge M-j].$$

At ten with offset zero, $(2,5)$ and $(3,6)$ both have sum of defects three. The first has ones at shifts 5,6,7 and the second at 4,5,6. **Their common nonzero readings at 5 and 6 leave both possibilities. The zero at 4 excludes the second.**

The second pattern also occurs for $(2,5)$ at offset one. All shifts together still allow a common translation of the inputs compensated by an opposite change in offset. Which input has remainder zero? At offset one, comparison of 2 with 0 measures $3-1=2$. Comparison with $-1$ measures $3-0=3$. In general $v=-h$ places the reference at remainder zero.

Each observed shift partitions the residue interval at $M-j$. Draw all those boundaries together. A zero requires both residues on the same side there. A positive value places $b$ above the boundary and $a$ below it, with equality on the upper side. A negative value reverses their roles. Therefore in boundary order the nonzeros must occupy one consecutive run of a single sign. Conversely the cells immediately below and above this run admit every combination in the indicated order. A gap of measured zeros inside the run or conflicting signs excludes every assignment. Unmeasured shifts impose no boundary.

If the two selected cells have lengths $r,s$, exactly $rs$ assignments remain. For all zeros the residues may share any cell, leaving the sum of squared cell lengths. No measurements leave $M^2$. Every shift measured leaves $M$ at zero and exactly one assignment otherwise. In a connected network with complete shift records a single unequal edge thus fixes its two residues, and equality edges propagate the same value. Check every other incidence for agreement. A component of equal edges alone still permits every common residue. These conclusions concern residues at the stated offset.

[Recover from tallies or from any measured shifts](../methodologies/implicative_math_engine.py) with `h_from_tallies` and `mixed_defect_cells`. The original `h_incidence_pair_reconstruction` keeps both individual columns. The new inverses receive only the stated reports.

## 5. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`CONCEPTS/00_SCENE_AND_INDEX_ATLAS.md`](00_SCENE_AND_INDEX_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: `H^T = Q K = S D K` factorization, `Xi(u,v,w)` 3-point mixed defect, `B(R o p, E)` composed ambiguity boundary, `rank(B) - rank(B|_J)` retained-row nullity, `m p - c e = kappa` detector covariance
- **Typed Greek Operations**: `Xi` (3-point mixed defect $\Xi(u, v, w) = F(u) - F(v) + F(w) - F(u - v + w) \in \{-1, 0, +1\}$), `kappa` (detector covariance $m p - c e = \kappa$ & carry $\kappa(j+1)$), `rho` ($-(\rho(u,h) - \rho(v,h))$ division-free remainder difference)
- **Latin & Companion Roles**: [`CONCEPT-AT-REST-WARDING`](AT_REST_NON_CURVATURE_AND_SIGNIFICAND_WARDING_DOSSIER.md), [`CONCEPT-DTT-TOPOS-GROUP-MODULE`](DTT_TOPOS_AUGMENTATION_AND_OPERATOR_DISSOLUTION_DOSSIER.md), [`CONCEPT-LIFECYCLE-AND-MUTUAL-NOT`](SLICE_LIFECYCLE_OPENER_DEVOLVER_AND_MUTUAL_NOT_COVERS_DOSSIER.md), [`CONCEPT-PRCT`](PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md), [`LAT-H`](../FIELDS/06_DESCRIPTION/LAT_H_DOSSIER.md) ($H^T = Q K = S D K$), [`LAT-B`](../FIELDS/02_LOGIC_AND_COMPOSITION/LAT_B_DOSSIER.md) ($B(R \circ p, E)$ & $B^\pm(J; p, d)$), [`MOD`](../MOD/MOD_DOSSIER.md), [`FOUNDATIONAL-Q`](../Q/Q_DOSSIER.md), [`FOUNDATIONAL-R`](../R/R_DOSSIER.md), [`RESIDUAL`](../RESIDUAL/RESIDUAL_DOSSIER.md)
- **Verified Equation Domains**: `interaction_constitution:linear_elimination`, `magnetic:section_independent_calibration`, `interaction_constitution:join_projection_order`
- **Primary Integer & Combinatorial Invariants**: Signed suffix-prefix balance sequence $a(n) = D(\nu; h)$, Euclidean quotient table $Q(n,k) = C(k; n, 0) = \lfloor n/k \rfloor$ in $H^T = Q K$, divisibility incidence $D(n,k) = [k \mid n]$ in $Q = S D$, dyadic slice sum $B(s) = s\cdot 2^{s-1}$ and slice length $L(s) = (s+2)2^{s-1}$
- **Complementary & Kernel Invariants**: Remainder $\rho(u,h)=-\sum_{j=1}^{M-1}\Xi(u,-h,j-h)$ since $\rho(-h,h)=0$. With $v=0$ the same recovery is relative to $\rho(0,h)$. Next-level carry $\kappa(j+1) = C(2; H(w,j), 0)$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `(-2, 2)` in `interaction_constitution:linear_elimination` ($|K| = 25$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 5$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Joint constraints**: Which agreements force others across `interaction_constitution:linear_elimination`? How many combinations of the separate values never occur together?
3. **Coordinate Law & 7-Bit Mirror Guard (`CONCEPT-H-RECONSTRUCTION-MIXED-DEFECT-AND-BOUNDARY`)**: What observable $O(\text{role}; x)$ and variation law does `CONCEPT-H-RECONSTRUCTION-MIXED-DEFECT-AND-BOUNDARY` evaluate on `interaction_constitution:linear_elimination`, and how does its 7-bit mirror `0x7F ^ 0x48` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 5 - 1 = 4$ and $E(x; a) = |K| - |H(p)| = 25 - 5 = 20$, with $4 + 20 = 24 = M(x)$ (`4/24 + 20/24 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 225$ marginal grid combinations, $|A(R)| = 25$ occur, leaving **$|N(R)| = 200$** impossible joint output pairs.
- **Answer 3**: `CONCEPT-H-RECONSTRUCTION-MIXED-DEFECT-AND-BOUNDARY` evaluates `O(H_RECON; u, v) = (two_column_sum H_j(u) + H_j(v) in {0, 1, 2}, -sum_{j!=0} Xi(u, v, v+j) == r_u - r_v)` with variation law `Resolves sum-aliased pairs (z1 + z2 in linear_elimination, U <= 4) and recovers r_u - r_v purely from floor steps q(-) without mod`. Its 7-bit ASCII mirror is `0x7F ^ 0x48 = 0x37` (`55` = `'7'`, `72 + 55 = 127`, bit weight `2 + 5 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 20`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Slice Lifecycle](SLICE_LIFECYCLE_OPENER_DEVOLVER_AND_MUTUAL_NOT_COVERS_DOSSIER.md) · **[Concepts & Continuum](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [16 Operator Limits](DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
