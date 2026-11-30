# `PRES-02-SPATIAL-LINE` (`DISPLACEMENT 2: FRACTION BAR (Top/Bottom & kappa*R = 1)`) — Horizontal Vinculum Line (Top/Bottom & kappa * R = 1)

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[2D Presentation & Tenets](README.md)** · ← [PRES-01 Adjacency](PRES_01_ADJACENCY_3X_PROXIMITY_DOSSIER.md) \| [PRES-03 Superscript](PRES_03_SUPERSCRIPT_UPWARD_ONE_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: Spatial Displacement 2 — Horizontal Vinculum Line (`Top/Bottom`) & Reciprocity (`kappa * R = 1`)

## 1. Overview, Intuition & Concrete Witness (`Top/Bottom` Vinculum Grouping)

- **Mathematical Insight (`PRES-02-SPATIAL-LINE`)**: Horizontal fraction division (Spatial Displacement `2`) splits numerator curvature `kappa` (`Top`) from denominator radius `R` (`Bottom`) across `'/'` (`'P' ^ '/' = 0x7F`) with `kappa * R = 1`, splitting `b = 0` into `0/0 -> all-real` vs `a/0 -> empty` (`action_coefficient_return`).
- **7-Bit Complement & Parity Geometry**: `0x2F` ('/') $\oplus \mathtt{0x7F} = \mathtt{0x50}$ ('P'; `47 + 80 = 127`, bit-weights `5 + 2 = 7`) — distinct from carrier exclusion ($E = 40$).
- **Concrete Picture (`PRES-02-SPATIAL-LINE` on `action coefficient return`)**: Stacking `a + b` vertically above a horizontal fraction bar over `c + d` groups both sums automatically without writing a single parenthesis — a 2D grouping guarantee that breaks the instant you flatten it to `a + b / c + d`.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`PRES-02-SPATIAL-LINE`** | Flattens 2D mathematical layout into linear 1D text without recording the spatial displacement channel; divides by coefficient `m` without separating the singular rank-drop locus `m = 0`. | Guards zero-denominator regimes (`0/0` vs `a/0`) and preserves numerator/denominator reciprocity `kappa * R = 1` in rational solvers. |

- **Minimal Executable Witness (`interaction_constitution:action_coefficient_return`, $|K| = 54$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `(0, 1, -1, 0)` retains $|H(p)| = 14$ compatible candidates (`2` gauge-indistinguishable peers (`|H(Omega)| = 2`) + **$U = 12$ unresolved aliases**) and leaves **$E = 40$ excluded states** ($U + E = 12 + 40 = 52 = M(x)$), with **$|N(R)| = 188$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 12$ down to `0` (with an explicit datum anchor pinning surviving internal gauge fibers $|H(\Omega)| \in [1, 3]$) (`python3 methodologies/implicative_math_engine.py --lookup "PRES-02-SPATIAL-LINE"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `(0, 1, -1, 0)` | `('empty',)` | `(0, 1, -1)` | **Reference State** ($x \in H(\Omega; x)$) |
| `(0, 1, -1, 1)` | `('empty',)` | `(0, 1, -1)` | **Gauge-Symmetry Twin** ($y \in H(\Omega; x) \setminus \{x\}$: matches both Obs 1 and Obs 2 — internal gauge nullspace) |
| `(0, 1, 0, -1)` | `('empty',)` | `(0, 1, 0)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `(0, 1, -1, -1)` | `('all-real',)` | `(0, 1, -1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `(1, 1, -1, -1)` | `0` | `(1, 1, -1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`PRES-02-SPATIAL-LINE`) |
|---|---|
| **Identifier & Notation** | `PRES-02-SPATIAL-LINE` (`DISPLACEMENT 2: FRACTION BAR (Top/Bottom & kappa*R = 1)`) — **Horizontal Vinculum Line (`Top/Bottom`) & Reciprocity (`kappa * R = 1`)** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x2F` (`47`, `0b0101111`, 4-bit codeword `1110`) $\leftrightarrow$ `0x50` (`80` = `'P'`; `47 + 80 = 127`, bit weight `5 + 2 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:action_coefficient_return` ($\lvert K \rvert = 54$, $\lvert H(p) \rvert \in [1, 14]$, $\lvert H(\Omega) \rvert \in [1, 3]$; anchor `(0, 1, -1, 0)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(Top, Bottom) across horizontal bar (m*x + k*q = u, \|K\| = 54) & [8,4,4] weight-4 coset` \| **Evaluation**: `O(PRES-02; Top, Bottom) = (Top) / (Bottom) with implicit parenthesization of both strata` \| **Difference**: `1D flattening Top/Bottom without parens loses vinculum grouping: (a + b)/c != a + b/c; Bottom = 0 singular` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | **Guarded Ratio & Solver Quotient (`(m, k, q, u) -> (u - kq)/m` \| `'all-real'` \| `'empty'`)**: Evaluates $\frac{\text{Top}}{\text{Bottom}}$ on $m \ne 0$ while preserving exact singular bifurcation at $m = 0$ (`action_coefficient_return`). |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | **Unit-Denominator Section (`R = 1 => Top / 1 = Top`)**: Embeds baseline quantities across unit bar `1` ($\kappa = R = 1$). |
| **Kernel Residual ($\ker(q; s)$)** | **Cancelled Common Scale Factor $d = \gcd(a, b)$**: Folded into $\ker((a, b) \mapsto a/b)$ on reduced fractions (`cosmological_units`). |
| **Annihilator ($C \cdot E = 0$) & Closure** | **Four-Codeword Vinculum Flat Null (`0x4D ^ 0x5A ^ 0x66 ^ 0x71 == 0x00`)**: Vanishes identically in $\mathbb{F}_2^8$. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (adjoin Obs 2 to set $U = 0$ + gauge anchor ($\lvert H(\Omega) \rvert \in [1, 3]$); aliases $U=12$, excluded $E=40$, $U+E=52$, forbidden joint pairs $\lvert N(R) \rvert = 188$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Floor-quotient array $\lfloor n/k \rfloor$, coprime reduced fraction pairs $(n/\gcd(n,k),\; k/\gcd(n,k))$, cyclic `(7, 10)` reptend `142857` \| **Complementary**: Euclidean remainder array $n \bmod k$, cancelled common divisor $\gcd(n, k)$ folded into $\ker((n,k) \mapsto n/k)$ \| `python3 methodologies/implicative_math_engine.py --lookup "PRES-02-SPATIAL-LINE"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `/` (`U+002F` = 47 = `0x2F`, 7-bit `0b0101111`, `[7,4,3]` codeword `0x2D`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x2F = 0x50` = `'P'`); `P` (`U+0050` = 80 = `0x50`, 7-bit `0b1010000`, `[7,4,3]` codeword `0x52`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x50 = 0x2F` = `'/'`); `κ` (`U+03BA` = 954 = `0x3BA`, 7-bit `0b0111010`, `[7,4,3]` codeword `0x2A`, syndrome `5`, leader `0x10`, 7-bit complement `0x7F ^ 0x3A = 0x45` = `'E'`); `R` (`U+0052` = 82 = `0x52`, 7-bit `0b1010010`, `[7,4,3]` codeword `0x52`, syndrome `0`, leader `0x00`, 7-bit complement `0x7F ^ 0x52 = 0x2D` = `'-'`)

### Domain & Projection Structure

- **Full Domain ($K$)**: Codifies **Spatial Displacement 2 (`Horizontal Vinculum Line: Top / Bottom`)** and **Curvature-Radius Reciprocity ($\kappa \cdot R = 1$)** on `interaction_constitution:action_coefficient_return` ($|K| = 54$): 1. **Weight-4 `[8,4,4]` Coset `0100..0111` (`0x4D, 0x5A, 0x66, 0x71`)**: Defined where bit 2 (`0100`) is `1`: `0100` (`0x4D`, `1.1` — *Do not cross the horizontal bar*), `0101` (`0x5A`, `1.4` — *Do not erase the $x/0$ boundary singularity*), `0110` (`0x66`, `4.1` — *No externally fixed structural scale*, $\kappa = 1/R$), and `0111` (`0x71`, `4.2` — *Do not store path history inside a static fraction*). 2. **Implicit Dual-Stratum Grouping & $\kappa \cdot R - 1 = 0$**: Unlike inline `'/'`, the 2D horizontal vinculum simultaneously divides *and* parenthesizes both `Top` and `Bottom` strata without extra delimiters, while splitting unit invariant `1` into reciprocal numerator curvature $\kappa = 1/R$ and denominator radius $R$.
- **Forward Projection ($q : K \twoheadrightarrow I_p$)**: 1. **Guarded Ratio & Solver Quotient (`(m, k, q, u) -> (u - kq)/m` | `'all-real'` | `'empty'`)**: Evaluates $\frac{\text{Top}}{\text{Bottom}}$ on $m \ne 0$ while preserving exact singular bifurcation at $m = 0$ (`action_coefficient_return`). 2. **Euclidean Floor Bar (`floor(Top / Bottom)`)**: Projects $(b x, m)$ onto $\lfloor b x / m \rfloor$ ([`Q/Q_DOSSIER.md`](../Q/Q_DOSSIER.md)).
- **Right-Inverse Section ($s : I_p \hookrightarrow K$)**: 1. **Unit-Denominator Section (`R = 1 => Top / 1 = Top`)**: Embeds baseline quantities across unit bar `1` ($\kappa = R = 1$). 2. **Euclidean Division Section (`Top = Bottom * q + r`)**: Reconstructs dividend `Top` losslessly when paired with remainder $r \in [0, \text{Bottom})$.
- **Kernel Residual ($\ker(q; s)$)**: 1. **Cancelled Common Scale Factor $d = \gcd(a, b)$**: Folded into $\ker((a, b) \mapsto a/b)$ on reduced fractions (`cosmological_units`). 2. **Zero-Denominator Singularity (`0101`, $m = 0$)**: Bifurcates into `'all-real'` ($0/0$) vs. `'empty'` ($a/0, a \ne 0$) across the 18 singular states of `action_coefficient_return`.

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

**7-Bit Complement `'P' ^ '/' == 0x7F` & Closed Affine Flat `0x4D ^ 0x5A ^ 0x66 ^ 0x71 == 0x00`**: ASCII `'P'` (`0x50 = 80`) and `'/'` (`0x2F = 47`) share zero 1-bits (`80 + 47 = 127`), while the four weight-4 codewords of coset `01xx` sum to `0x00` in $\mathbb{F}_2^8$, sealing the horizontal bar as a self-contained 2D grouping boundary ([`VINCULUM/VINCULUM_DOSSIER.md`](../VINCULUM/VINCULUM_DOSSIER.md)).

### Co-Present Coordinates Across the Shared Scene

Connects [`VINCULUM/VINCULUM_DOSSIER.md`](../VINCULUM/VINCULUM_DOSSIER.md), [`Q/Q_DOSSIER.md`](../Q/Q_DOSSIER.md), [`MOD/MOD_DOSSIER.md`](../MOD/MOD_DOSSIER.md), and [`PRES_03`](PRES_03_SUPERSCRIPT_UPWARD_ONE_DOSSIER.md) ($1/x = x^{-1}$ via `01xx ^ 1111 = 10xx`).

### Involutions, Complements & Annihilators

**Vinculum Coset (`0100..0111`) $\leftrightarrow$ Superscript Coset (`1011..1000`) Under `1111` (`0xFF`) Complement**: `0x4D ^ 0xB2 = 0xFF`, `0x5A ^ 0xA5 = 0xFF`, `0x66 ^ 0x99 = 0xFF`, and `0x71 ^ 0x8E = 0xFF`—pairing denominator division directly with negative upward exponents ($a / b = a \cdot b^{-1}$).

## 4. Coset Capability & Colliding-Expression Disambiguation Table

### `[8,4,4]` Coset Capabilities Corresponding to This Displacement

Inline slash `'/'` lacks span-grouping memory, cannot resolve `x/0` on its own, and conflates scale with curvature; the four weight-4 `[8,4,4]` codewords `0100..0111` define the 2D horizontal vinculum bar:

| Seat `#` | `[8,4,4]` Codeword & Weight | 1D Operator Null-Capability | Structural Guard & Corresponding 2D Displacement |
|---:|---|---|---|
| `4` (`0100`) | 0100 (`0x4D`, wt `4`) | **1.1 Define the Domain** | Do not cross the horizontal bar (numerator above, denominator below) $\longrightarrow$ 2. Horizontal Vinculum ($\frac{\text{Num}}{\text{Den}}$) |
| `5` (`0101`) | 0101 (`0x5A`, wt `4`) | **1.4 Resolve Division by Zero** | Do not erase the $x/0$ boundary singularity $\longrightarrow$ 2. Horizontal Vinculum ($\frac{\text{Num}}{\text{Den}}$) |
| `6` (`0110`) | 0110 (`0x66`, wt `4`) | **4.1 Bridge Continuous & Discrete Gaps** | Do not fix absolute scale (radius $R$ vs. curvature $\kappa = 1/R$) $\longrightarrow$ 2. Horizontal Bar ($\kappa = 1/R$ Curvature/Radius Dual) |
| `7` (`0111`) | 0111 (`0x71`, wt `4`) | **4.2 Produce Uniform Continuity Automatically** | Do not store path history inside a static fraction $\longrightarrow$ 2. Horizontal Vinculum ($\frac{\text{Num}}{\text{Den}}$) |

- **Coset Parity & Affine-Flat Identity**: `0100 ^ 0101 ^ 0110 ^ 0111 = 0000` (`0x4D ^ 0x5A ^ 0x66 ^ 0x71 = 0x00`, closed 4-element weight-4 affine flat) (live XOR across listed codewords `= 0x00`).
- **Scene Null-Place Anchor**: On `interaction_constitution:action_coefficient_return` (`|K| = 54`), singular anchor `(0, 1, -1, 0)` (`0*x - 1 = 0`, `'empty'`) has `|H(p)| = 14, U = 12` until `(m, k, u - kq)` pins the exact singular pencil.

### Colliding-Expression Disambiguation Under Naive 1D Flattening

| Naive 1D / Overloaded Form | Distinct Mathematical Expressions Sharing Visual Form | Hidden Type / Null Assumption | Lossless Disambiguated Representation (`ISO/IEC 40314` / `ISO 80000-2`) |
|---|---|---|---|
| `a + b / c` | $\dfrac{a + b}{c} = (a + b)/c$ (vinculum-grouped numerator) vs. $a + \dfrac{b}{c} = a + (b/c)$ (inline PEMDAS) | Flattening a 2D stacked fraction into 1D ASCII without inserting parentheses drops the vinculum's implicit `<mrow>` brackets | `<mfrac><mrow>a+b</mrow><mi>c</mi></mfrac>` (`(a + b) / c`) vs. `a + (b / c)` |
| `a / b + c` | $\dfrac{a}{b + c} = a/(b + c)$ (vinculum-grouped denominator) vs. $\dfrac{a}{b} + c = (a/b) + c$ | 1D `'/'` binds tighter than `'+'`, detaching $+ c$ from the denominator stratum | `<mfrac><mi>a</mi><mrow>b+c</mrow></mfrac>` (`a / (b + c)`) vs. `(a / b) + c` |
| `a / b / c` | $\dfrac{a / b}{c} = \dfrac{a}{b c}$ vs. $\dfrac{a}{b / c} = \dfrac{a c}{b}$ (non-associative division tower) | 2D notation uses main-bar length and baseline alignment to select the primary cut; flat `a/b/c` erases bar hierarchy | Explicit parenthesization `(a / b) / c` vs. `a / (b / c)` on the baseline axis |
| `a / 2b` | $\dfrac{a}{2 b} = a / (2b)$ (juxtaposed denominator product) vs. $(a / 2) \cdot b = \dfrac{a b}{2}$ | Collision between Displacement 1 (`2b` tight adjacency) and Displacement 2 (left-to-right inline `'/'` and `'*'`) | Write $\frac{a}{2b}$ in 2D or explicit `a / (2 * b)` vs. `(a / 2) * b` (`ISO 80000-2` Clause 7.1.3) |
| `(u - kq) / m` at `m = 0` | `('unique', (u-kq)/m)` ($m \ne 0$) vs. `('all-real',)` ($m=0, u=kq$) vs. `('empty',)` ($m=0, u \ne kq$) | Unguarded algebraic cancellation divides by $m$ before testing whether denominator $m = 0$ | Three-branch solver guard (`action_coefficient_return`, $\lvert K\rvert = 54$) preserving seat `0101` (`1.4`) |

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:action_coefficient_return`, $|K| = 54$)**: Evaluating Observation 1 at anchor `(0, 1, -1, 0)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 14 - 2 = 12$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 40$ states ($M(x) = 52$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -26$ across $[-52, -26]$):

$$U(x; a) + E(x; a) = 12 + 40 = 52 = M(x), \qquad \frac{12}{52} + \frac{40}{52} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype V (`max |H(Omega)| > 1`) — Intrinsic Gauge / Symmetry Nullspace Surviving Joint Observation**: At anchor `(0, 1, -1, 0)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(2, 12, 1, 39)` (summing to `|K| = 54`) exhibits `U_min = 0 < U_max = 12` (mixed regular/singular rank-drop seam across `K`); `|H(Omega)| in [1, 3]` (surviving internal gauge/symmetry nullspace). For `m != 0`, linear solve `(u - k*q)/m` isolates a unique branch, whereas at the singular locus `m = 0` (`|H(Omega)| in [1, 3]`) division drops rank into either `'empty'` (`u != k*q`) or an unpinned 1D gauge line `'all-real'` (`u == k*q`). Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`).
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: Neither observation alone determines the other; only their joint intersection $H(x; \{0\}) \cap H(x; \{1\})$ closes ambiguity. Out of `234` marginal output combinations, only `46` occur on valid states, leaving **`|N(R)| = 188` impossible joint pairs** (for instance `(('empty',), (1, 1, -1)), (('empty',), (1, 1, 0))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:action_coefficient_return` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 188$ inadmissible `(Obs 1, Obs 2)` pairs (`234 - 46 = 188`). Minimal cross-boundary interaction requires `4` observation bit(s) ($U \in [0, 12]$) **first**, followed **next** by `2` external reference-pin bit(s) ($\lceil \log_2(3) \rceil = 2$) to select a unique representative inside the surviving symmetry fiber $\lvert H(\Omega)\rvert \in [1, 3]$.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:action_coefficient_return` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:action_coefficient_return`, Observation 1 fiber size reaches `|H(p)| <= 14` (with `U(x; a) = 12` here and `U <= 12` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates observation aliasing (`U = 0`), leaving an intrinsic symmetry/scale fiber `|H(Omega)|` in `[1, 3]` that requires a separate reference/gauge pin to select a single point.
- **Verified Equation Domains**:
  - **`interaction_constitution:action_coefficient_return`** (`|K| = 54`, attained output pairs `|A(R)| = 46`, `unique_occurrence_by_state = False`, marginal grid `|U(R)| = 13 x 18 = 234`, **impossible joint pairs `|N(R)| = 188`**): `|H(p)| in [1, 14]`, `|H(f)| in [3, 3]`, `|H(Omega)| in [1, 3]`, aliases `U in [0, 12]`, span `M in [51, 53]`, contrast `D in [-52, -26]`. Anchor `(0, 1, -1, 0)` -> `Obs 1 = ('empty',)`, `Obs 2 = (0, 1, -1)` (`|H(p)|=14`, `E=40`, `|H(Omega)|=2`, `U=12`, `M=52`, `D=-26`).
  - **`magnetic:section_independent_calibration`** (`|K| = 32`, attained output pairs `|A(R)| = 32`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 16 x 32 = 512`, **impossible joint pairs `|N(R)| = 480`**): `|H(p)| in [2, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [1, 1]`, span `M in [31, 31]`, contrast `D in [-28, -28]`. Anchor `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` -> `Obs 1 = (2, -10/3, -4/3, -2, -4, 0, 21)`, `Obs 2 = ((1, -5/2, -1, -1, -2, 0, 21/2), (1, -5/6, -1/3, -1, -2, 0, 21/2))` (`|H(p)|=2`, `E=30`, `|H(Omega)|=1`, `U=1`, `M=31`, `D=-28`).
  - **`interaction_constitution:cosmological_units`** (`|K| = 48`, attained output pairs `|A(R)| = 48`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 14 x 16 = 224`, **impossible joint pairs `|N(R)| = 176`**): `|H(p)| in [1, 5]`, `|H(f)| in [3, 3]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 4]`, span `M in [47, 47]`, contrast `D in [-46, -38]`. Anchor `(1, 1, 2, 1, 1)` -> `Obs 1 = 12`, `Obs 2 = (1, 1, 2, 1)` (`|H(p)|=5`, `E=43`, `|H(Omega)|=1`, `U=4`, `M=47`, `D=-38`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`PRES-02-SPATIAL-LINE`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 40` excluded (distinct from 7-bit complement `0x7F ^ 0x2F = 0x50` = `'P'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 12` unresolved (`U in [0, 12]`, `U + E = 52 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 188$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Obs 2 resolves `U -> 0`, leaving **Internal Gauge Nullspace** $\lvert H(\Omega)\rvert \in [1, 3]$ requiring an external datum pin |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 54 \hookrightarrow K'$; 12-bit vector `0xC7E` (`256/4096` closures, key `A1_PRINTABLE_MIRROR`, `A2_EVEN_PARITY_INDEX`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A10_MULTI_SCENE_ROLE`, `A11_STAIRCASE_OR_SLICE_INVARIANT`; attribute `A0_SINGLETON_JOINT` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 6. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md`](00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: `Displacement 2` (Horizontal Vinculum $\frac{\text{Top}}{\text{Bottom}}$), `'P' ^ '/' == 0x7F`, `[8,4,4]` Bounds `0100` (`0x4D`, `1.1 Define the Domain`), `0101` (`0x5A`, `1.4 Resolve Division by Zero`), `0110` (`0x66`, `4.1 Bridge Continuous & Discrete Gaps`), `0111` (`0x71`, `4.2 Produce Uniform Continuity Automatically`)
- **Typed Greek Operations**: `kappa` (Curvature $\kappa = 1/R$ & $\kappa_m(v, h) - \kappa_m(v,\sigma_m(u, h))$ delta-cancellation) and `rho` / `R` (Radius $R = 1/\kappa$ in the denominator)
- **Latin & Companion Roles**: [`FOUNDATIONAL-PRESENTATION`](PRESENTATION_DOSSIER.md), [`FOUNDATIONAL-VINCULUM`](../VINCULUM/VINCULUM_DOSSIER.md), [`FOUNDATIONAL-Q`](../Q/Q_DOSSIER.md), [`MOD`](../MOD/MOD_DOSSIER.md), [`FOUNDATIONAL-R`](../R/R_DOSSIER.md)
- **Verified Equation Domains**: `interaction_constitution:action_coefficient_return`, `magnetic:section_independent_calibration`, `interaction_constitution:cosmological_units`
- **Primary Integer & Combinatorial Invariants**: Floor-quotient array $\lfloor n/k \rfloor$, coprime reduced fraction pairs $(n/\gcd(n,k),\; k/\gcd(n,k))$, cyclic `(7, 10)` reptend `142857`
- **Complementary & Kernel Invariants**: Euclidean remainder array $n \bmod k$, cancelled common divisor $\gcd(n, k)$ folded into $\ker((n,k) \mapsto n/k)$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `(0, 1, -1, 0)` in `interaction_constitution:action_coefficient_return` ($|K| = 54$, $|H(\Omega)| = 2$), Observation 1 matches $|H(p)| = 14$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:action_coefficient_return`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`PRES-02-SPATIAL-LINE`)**: What observable $O(\text{role}; x)$ and variation law does `PRES-02-SPATIAL-LINE` evaluate on `interaction_constitution:action_coefficient_return`, and how does its 7-bit mirror `0x7F ^ 0x2F` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 14 - 2 = 12$ and $E(x; a) = |K| - |H(p)| = 54 - 14 = 40$, with $12 + 40 = 52 = M(x)$ (`12/52 + 40/52 = 1`). An internal gauge fiber $|H(\Omega)| = 2 > 1$ survives joint observation.
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 234$ marginal grid combinations, $|A(R)| = 46$ occur, leaving **$|N(R)| = 188$** impossible joint output pairs.
- **Answer 3**: `PRES-02-SPATIAL-LINE` evaluates `O(PRES-02; Top, Bottom) = (Top) / (Bottom) with implicit parenthesization of both strata` with variation law `1D flattening Top/Bottom without parens loses vinculum grouping: (a + b)/c != a + b/c; Bottom = 0 singular`. Its 7-bit ASCII mirror is `0x7F ^ 0x2F = 0x50` (`80` = `'P'`, `47 + 80 = 127`, bit weight `5 + 2 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 40`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [PRES-01 Adjacency](PRES_01_ADJACENCY_3X_PROXIMITY_DOSSIER.md) · **[2D Presentation & Tenets](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [PRES-03 Superscript](PRES_03_SUPERSCRIPT_UPWARD_ONE_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
