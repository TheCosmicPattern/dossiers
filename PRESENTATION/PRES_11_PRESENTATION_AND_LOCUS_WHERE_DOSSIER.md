# `PRES-11-PRESENTATION-AND-LOCUS-WHERE` (`PRESENTATION & LOCUS / WHERE`) — Dimension 4 (Where): Self-Return Law & Cross-Coupling

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[2D Presentation & Tenets](README.md)** · ← [PRES-10 When](PRES_10_PRESENCE_AND_ORDER_WHEN_DOSSIER.md) \| [PRES-12 Why](PRES_12_CAUSATION_AND_WARRANT_WHY_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: Diagnostic Dimension 4 (`00001000`) — `PRESENTATION & LOCUS` (`Where`): Self-Return Law & Cross-Coupling

## 1. Overview, Intuition & Concrete Witness for `Where`

- **Mathematical Insight (`PRES-11-PRESENTATION-AND-LOCUS-WHERE`)**: Interrogative axis `4` (`00001000`, `WHERE`): pins the reversible carrier chart `f = C_r ^ nabla_r f` and reference datum (`signal - reference - path` in `common_reference_return`), certifying the representation locus without inventing metric walls.
- **7-Bit Complement & Parity Geometry**: `0x50` ('P') $\oplus \mathtt{0x7F} = \mathtt{0x2F}$ ('/'; `80 + 47 = 127`, bit-weights `2 + 5 = 7`) — distinct from carrier exclusion ($E = 106$).
- **Concrete Picture (`PRES-11-PRESENTATION-AND-LOCUS-WHERE` on `common reference return`)**: A voltmeter reading `signal - reference - path = 0` (`WHERE` datum) looks identical across `19` different `(signal, reference, path)` ground elevations on `{-2..2}^3` until the local ground and return-path drop are specified.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`PRES-11-PRESENTATION-AND-LOCUS-WHERE`** | Evaluates a single diagnostic axis in isolation without its off-diagonal couplings and scope guard; treats a differential reading as an absolute potential without pinning ground reference and return-path drop. | Pins `(signal, reference)` datum alongside `signal - reference - path`; separates coordinate-free algebraic state from physical memory layout (`row-major`, `column-major`, `tiled`) in tensor compilers. |

- **Minimal Executable Witness (`magnetic:common_reference_return`, $|K| = 125$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `('reference', -2, -2, 0)` retains $|H(p)| = 19$ compatible candidates (`1` reference state + **$U = 18$ unresolved aliases**) and leaves **$E = 106$ excluded states** ($U + E = 18 + 106 = 124 = M(x)$), with **$|N(R)| = 200$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 18$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "PRES-11-PRESENTATION-AND-LOCUS-WHERE"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('reference', -2, -2, 0)` | `0` | `(-2, -2)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('reference', -2, -1, -1)` | `0` | `(-2, -1)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('reference', -2, -2, -2)` | `2` | `(-2, -2)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('reference', -2, -2, -1)` | `1` | `(-2, -2)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Algebraic Specification of `PRESENTATION & LOCUS` (Row 4 (`Where`))

| Mathematical Dimension | Exact Specification (`PRES-11-PRESENTATION-AND-LOCUS-WHERE`) |
|---|---|
| **Identifier & Notation** | `PRES-11-PRESENTATION-AND-LOCUS-WHERE` (`PRESENTATION & LOCUS / WHERE`) — **`PRESENTATION & LOCUS` (`Where`): Self-Return Law & Cross-Coupling** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x50` (`80`, `0b1010000`, 4-bit codeword `1001`) $\leftrightarrow$ `0x2F` (`47` = `'/'`; `80 + 47 = 127`, bit weight `2 + 5 = 7`) |
| **Verification Domain ($K$)** | `magnetic:common_reference_return` ($\lvert K \rvert = 125$, $\lvert H(p) \rvert \in [1, 19]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('reference', -2, -2, 0)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(signal, reference, path) in {-2..2}^3 (\|K\| = 125) & row 4 ('Where') of 10x10 Matrix` \| **Evaluation**: `O(WHERE; sig, ref, path) = sig - ref - path (chart/datum locus & address coordinate)` \| **Difference**: `Common-mode plane (ref, path) spans up to \|H(p)\| = 19 loci sharing equal differential reading until pinned` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Differential chart projection $q_{\mathrm{loc}}(s_{\mathrm{sig}}, s_{\mathrm{ref}}, s_{\mathrm{path}}) = s_{\mathrm{sig}} - s_{\mathrm{ref}} - s_{\mathrm{path}}$ and pinned `[8,4,4]` codeword projection $f \mapsto C_r(f)$. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Grounded datum section $s_{\mathrm{datum}}(V) = (V, 0, 0)$ pinning `reference = 0, path = 0` (mirroring ISO 10303 `[A \| B \| C]` datum frames) and canonical seat identity `(0,1,2,3,4,5,6,7)`. |
| **Kernel Residual ($\ker(q; s)$)** | The 2D common-mode ground/path plane $\{(\delta_r + \delta_p, \delta_r, \delta_p)\}$ (`U = 18` at zero differential) and the 4-bit puncture residual $\nabla_r(f) = (1 \oplus S)e_r \oplus e_{r \oplus s}$. |
| **Annihilator ($C \cdot E = 0$) & Closure** | Differential measurement $C_{\mathrm{diff}} = (1, -1, -1)$ annihilates the entire 2D common-mode shift subspace $(\delta_r + \delta_p, \delta_r, \delta_p)^T \in \ker(C_{\mathrm{diff}})$ across `common_reference_return`. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (adjoin Obs 2 to set $U = 0$; aliases $U=18$, excluded $E=106$, $U+E=124$, forbidden joint pairs $\lvert N(R) \rvert = 200$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Extended Hamming `[8,4,4]` even-parity codewords (`16` vectors in $\mathbb{F}_2^8$), factorial chart count $8! = 40320$ admissible seat permutations \| **Complementary**: Identically zero differential response $C_{\mathrm{diff}}(\delta_r + \delta_p, \delta_r, \delta_p)^T = 0$ on the common-mode ground/path subspace \| `python3 methodologies/implicative_math_engine.py --lookup "PRES-11-PRESENTATION-AND-LOCUS-WHERE"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `P` (`U+0050` = 80 = `0x50`, 7-bit `0b1010000`, `[7,4,3]` codeword `0x52`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x50 = 0x2F` = `'/'`); `W` (`U+0057` = 87 = `0x57`, 7-bit `0b1010111`, `[7,4,3]` codeword `0x55`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x57 = 0x28` = `'('`); `/` (`U+002F` = 47 = `0x2F`, 7-bit `0b0101111`, `[7,4,3]` codeword `0x2D`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x2F = 0x50` = `'P'`); `_` (`U+005F` = 95 = `0x5F`, 7-bit `0b1011111`, `[7,4,3]` codeword `0x7F`, syndrome `6`, leader `0x20`, 7-bit complement `0x7F ^ 0x5F = 0x20` = `' '`)

### Domain & Projection Structure

- **Full Domain ($K$)**: Codifies **`PRESENTATION & LOCUS` (`Dimension 4: Where`, code `00001000`)** on `magnetic:common_reference_return` ($|K| = 125 = 5^3$ over `(signal, reference, path)` in $\{-2..2\}^3$): `Where` specifies **the coordinate chart, datum reference frame, 8-seat `[8,4,4]` pin `(seat_labels, puncture)`, 2D spatial displacement slot (`PRES_01..05`), and the Closed Fano-Line Delimiter Law on ASCII `'['` (`0x5B`, syn `5`), `','` (`0x2C`, syn `1`), `']'` (`0x5D`, syn `4`) satisfying `5 ^ 1 ^ 4 == 0`** supporting an observation. On `common_reference_return`, a single differential reading `signal - reference - path = 0` matches `|H(p)| = 19` distinct `(signal, reference, path)` configurations (`U = 18`) until the reference ground and path drop are pinned.

  $$ V_{\mathrm{diff}} = s_{\mathrm{sig}} - s_{\mathrm{ref}} - s_{\mathrm{path}}, \qquad f = C_r(f) \oplus \nabla_r(f), \qquad D(J; P_{\mathrm{chart}}) = \varnothing. $$

- **Forward Projection ($q : K \twoheadrightarrow I_p$)**: Differential chart projection $q_{\mathrm{loc}}(s_{\mathrm{sig}}, s_{\mathrm{ref}}, s_{\mathrm{path}}) = s_{\mathrm{sig}} - s_{\mathrm{ref}} - s_{\mathrm{path}}$ and pinned `[8,4,4]` codeword projection $f \mapsto C_r(f)$.
- **Right-Inverse Section ($s : I_p \hookrightarrow K$)**: Grounded datum section $s_{\mathrm{datum}}(V) = (V, 0, 0)$ pinning `reference = 0, path = 0` (mirroring ISO 10303 `[A | B | C]` datum frames) and canonical seat identity `(0,1,2,3,4,5,6,7)`.
- **Kernel Residual ($\ker(q; s)$)**: The 2D common-mode ground/path plane $\{(\delta_r + \delta_p, \delta_r, \delta_p)\}$ (`U = 18` at zero differential) and the 4-bit puncture residual $\nabla_r(f) = (1 \oplus S)e_r \oplus e_{r \oplus s}$.

## 3. Scene Relations, Co-Present Coordinates & Involutions of `Where`

### How This Arises Within the Joint System

**Separating Intrinsic Support Geometry from Arbitrary Chart Wrappers & Prime Support Loci**: Under `readdress_pinned_code`, permuting the 8 bit seats by any $\pi \in S_8$ changes displayed byte numerals while keeping the underlying `[8,4,4]` codeword/residual decomposition lossless ($f = C_r(f) \oplus \nabla_r(f)$); non-distinguishing coordinate wrappers satisfy $D(J; P_{\mathrm{chart}}) = \varnothing$ and collapse to `0` discrepancy ([`OFFSET/OFFSET_DOSSIER.md`](../OFFSET/OFFSET_DOSSIER.md)). Across prime and modular support loci ([`prime_constants_lenses_and_ideal_splitting.py`](../demonstrators/prime_constants_lenses_and_ideal_splitting.py)): (1) the numerical semigroup $\langle 3, 13 \rangle$ ($F = 23$, genus $12$) excludes the **exact 6 primes `{2, 5, 7, 11, 17, 23}`** and represents all primes $p \ge 29$; (2) modulo $\Delta = -6084 = -(2 \cdot 3 \cdot 13)^2$ ($h(-39) = 4$), quadratic form $169x^2 + 9y^2$ splits the `9,592` primes $\le 10^5$ into `200` geodesic primes (smallest `313`) vs. `9,392` void primes; (3) at $p = 17$, all `8` primitive roots $b \in \{3,5,6,7,10,11,12,14\}$ satisfy $b^8 \equiv -1 \pmod{17}$, aligning modular negation, bitwise complementation, and cross-polytope antipodes on $S^7 \subset \mathbb{R}^8$ (`16` slots = `8` differences + `7` sums + `1` level, observable in `8` steps via irreducible $\Phi_{16}(X) = X^8 + 1$).

### Co-Present Coordinates Across the Shared Scene

Organizes the 5 Spatial Displacements (`PRES_01..05`), anchors ISO 10303 STEP `[A | B | C]` datum reference frames, and pairs with [`OFFSET/OFFSET_DOSSIER.md`](../OFFSET/OFFSET_DOSSIER.md) for translation-free relative coordinates.

### Involutions, Complements & Annihilators

Ordered ASCII comparison glyphs `'<'` (`60`), `'='` (`61`), `'>'` (`62`) invert under `0x7F ^ c` onto `'C'` (`67`), `'B'` (`66`), `'A'` (`65`)—mirroring primary-secondary-tertiary `[A | B | C]` datum pinning.

## 4. Ten-Way Interrogative Self-Return & Cross-Coupling Matrix (Row 4)

Loaded live from `norms_methods/TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv` (row `4: Where`), the 10-row cross-coupling table below pairs **`PRESENTATION & LOCUS` (`Where`)** against all 10 interrogative columns (`Who` through `Whether / Or`), highlighting the diagonal **Self-Return `(D_4, D_4)`** cell in bold:

| Partner Column $D_j$ | Live Relational Role (`Row 4: Where` $\times$ `Col j`) | Distinct Mathematical Formula for $(D_{4}, D_j)$ |
|---|---|---|
| `1:` [`Who`](PRES_08_INSTANTIATION_WHO_DOSSIER.md) `(D_4, D_1)` | Apparatus or source at location | $K_\lambda = \{x \in K : \mathrm{loc}(x) = \lambda\}$ identifying the source or sensor at locus $\lambda$ |
| `2:` [`What`](PRES_09_DISTINCTION_WHAT_DOSSIER.md) `(D_4, D_2)` | What is present at the declared support | $\mathcal{F}(\lambda) = \{O_j(x) : x \in K_\lambda\}$ evaluating local observables supported on $K_\lambda$ |
| `3:` [`When`](PRES_10_PRESENCE_AND_ORDER_WHEN_DOSSIER.md) `(D_4, D_3)` | Moving support epoch and lag | $\lambda(e + 1) - \lambda(e)$ measuring support transport and propagation lag across epochs |
| **`4: Where` — Self-Return `(D_4, D_4)`** | **Location chart re situation and self-consistency** | **$f = C_r(f) \oplus \nabla_r(f)$ preserving whole-word identity across all $8!$ seat charts** |
| `5:` [`Why`](PRES_12_CAUSATION_AND_WARRANT_WHY_DOSSIER.md) `(D_4, D_5)` | Why location is source native or merely reader supplied | $D(J; P_{\mathrm{chart}}) = \varnothing$ separating intrinsic support geometry from reader wrappers |
| `6:` [`How`](PRES_13_MEDIATION_AND_OPERATION_HOW_DOSSIER.md) `(D_4, D_6)` | Transport of every dependent coordinate | $(g_{\beta\alpha})_* : T_\alpha K \to T_\beta K$ transporting dependent coordinates across chart transitions |
| `7:` [`Which way`](PRES_14_OPTION_AND_ORIENTATION_WHICH_WAY_DOSSIER.md) `(D_4, D_7)` | All compatible pins frames and supports | $\{(\pi, r) \in S_8 \times \{0..7\}\}$ indexing all compatible 8-seat pins and datum frames `[A \| B \| C]` |
| `8:` [`With / And`](PRES_15_RELATION_AND_COINCIDENCE_WITH_AND_DOSSIER.md) `(D_4, D_8)` | Forward converse holonomy and re situation path | $\oint_\gamma \nabla\phi \cdot \mathrm{d}\ell = 0$ vs. $\oint_\gamma A \cdot \mathrm{d}\ell = \Phi_B$ measuring closed-path holonomy |
| `9:` [`Not / Unresolved`](PRES_16_EXCLUSION_AND_ALIASING_NOT_NT_DOSSIER.md) `(D_4, D_9)` | Locations not reached or false adjacencies | $\mathcal{L} \setminus \mathrm{supp}(K)$ and $(u, v) \notin E_{\mathrm{top}}$ excluding unreachable loci and false adjacencies |
| `10:` [`Whether / Or`](PRES_17_ALTERNATIVE_AND_CLOSURE_WHETHER_OR_DOSSIER.md) `(D_4, D_10)` | Coaliased positions and unresolved stabilizer | $\mathrm{Stab}_G(\lambda) = \{g \in G : g \cdot \lambda = \lambda\}$ (common-mode reference shift stabilizer) |

### What Breaks When This Dimension Is Left Null

If **`Where` (`Presentation & Locus`)** is left null, measurements float without a declared reference ground or spatial chart. On `magnetic:common_reference_return` ($|K| = 125$), treating differential voltage `signal - reference - path = 0` as absolute `signal = 0` misclassifies `18` nonzero ground-shifted states, just as flattening 2D superscript/subscript/vinculum loci into 1D strings destroys operator grouping.

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`magnetic:common_reference_return`, $|K| = 125$)**: Evaluating Observation 1 at anchor `('reference', -2, -2, 0)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 19 - 1 = 18$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 106$ states ($M(x) = 124$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -87$ across $[-123, -87]$):

$$U(x; a) + E(x; a) = 18 + 106 = 124 = M(x), \qquad \frac{18}{124} + \frac{106}{124} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `('reference', -2, -2, 0)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 18, 4, 102)` (summing to `|K| = 125`) exhibits `U_min = 0 < U_max = 18` (mixed regular/singular rank-drop seam across `K`). Single-terminal voltage differences leave floating reference offsets ambiguous (`U <= 18` across `|K| = 125`), closing to `|H(Omega)| = 1` once a common ground datum is adjoined. Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`).
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: Neither observation alone determines the other; only their joint intersection $H(x; \{0\}) \cap H(x; \{1\})$ closes ambiguity. Out of `325` marginal output combinations, only `125` occur on valid states, leaving **`|N(R)| = 200` impossible joint pairs** (for instance `(0, (-2, 1)), (0, (-2, 2))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `magnetic:common_reference_return` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 200$ inadmissible `(Obs 1, Obs 2)` pairs (`325 - 125 = 200`). Minimal cross-boundary interaction requires `5` bit(s) from Observation 2 ($\lceil \log_2(19) \rceil = 5$ across $U \in [0, 18]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `magnetic:common_reference_return` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `magnetic:common_reference_return`, Observation 1 fiber size reaches `|H(p)| <= 19` (with `U(x; a) = 18` here and `U <= 18` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `magnetic:common_reference_return`).
- **Additional Domain Note**: Row `4` (`Where`, code `00001000`) of `TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv` couples its self-return diagonal `(D_4, D_4)` with all 9 off-diagonal interrogative partners; lifting any finite check on $K$ to $K' \supsetneq K$ requires re-verifying rank constancy and in-bounds section hypotheses.
- **Verified Equation Domains**:
  - **`magnetic:common_reference_return`** (`|K| = 125`, attained output pairs `|A(R)| = 125`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 13 x 25 = 325`, **impossible joint pairs `|N(R)| = 200`**): `|H(p)| in [1, 19]`, `|H(f)| in [5, 5]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 18]`, span `M in [124, 124]`, contrast `D in [-123, -87]`. Anchor `('reference', -2, -2, 0)` -> `Obs 1 = 0`, `Obs 2 = (-2, -2)` (`|H(p)|=19`, `E=106`, `|H(Omega)|=1`, `U=18`, `M=124`, `D=-87`).
  - **`interaction_constitution:alphabet_encoding_return`** (`|K| = 117`, attained output pairs `|A(R)| = 117`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 67 x 117 = 7839`, **impossible joint pairs `|N(R)| = 7722`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [116, 116]`, contrast `D in [-115, -113]`. Anchor `('P', 80)` -> `Obs 1 = ('case-family', 'Latin', 'P')`, `Obs 2 = (('LAT-P', 'Primary Projection, Momentum & Prime Modulus'), ('Latin', 'upper', 'P'), ('discrete-codepoint', 80))` (`|H(p)|=2`, `E=115`, `|H(Omega)|=1`, `U=1`, `M=116`, `D=-113`).
  - **`magnetic:section_independent_calibration`** (`|K| = 32`, attained output pairs `|A(R)| = 32`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 16 x 32 = 512`, **impossible joint pairs `|N(R)| = 480`**): `|H(p)| in [2, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [1, 1]`, span `M in [31, 31]`, contrast `D in [-28, -28]`. Anchor `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` -> `Obs 1 = (2, -10/3, -4/3, -2, -4, 0, 21)`, `Obs 2 = ((1, -5/2, -1, -1, -2, 0, 21/2), (1, -5/6, -1/3, -1, -2, 0, 21/2))` (`|H(p)|=2`, `E=30`, `|H(Omega)|=1`, `U=1`, `M=31`, `D=-28`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`PRES-11-PRESENTATION-AND-LOCUS-WHERE`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 106` excluded (distinct from 7-bit complement `0x7F ^ 0x50 = 0x2F` = `'/'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 18` unresolved (`U in [0, 18]`, `U + E = 124 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 200$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 125 \hookrightarrow K'$; 12-bit vector `0x47B` (`128/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A10_MULTI_SCENE_ROLE`; attribute `A2_EVEN_PARITY_INDEX` is `0` here and `1` at [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](../CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md)) |

## 6. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md`](00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: `Dimension 4` (`00001000: PRESENTATION & LOCUS / Where` in `TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv`), PRCT (Datum locus, 8-seat chart pin & common-mode stabilizer), [`FOUNDATIONAL-PRESENTATION`](PRESENTATION_DOSSIER.md), [`PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md`](00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md)
- **Typed Greek Operations**: `kappa` ($\kappa_m(v, h) - \kappa_m(v,\sigma_m(u, h))$), `Delta` ($R = D - S$ & $\delta(i, j)$ cocycle), `Xi` ($\Xi(u, v, w)$ 4-point mixed defect), `Gamma_overlap`
- **Latin & Companion Roles**: [`FOUNDATIONAL-PRESENTATION`](PRESENTATION_DOSSIER.md), [`FOUNDATIONAL-OFFSET`](../OFFSET/OFFSET_DOSSIER.md), [`FOUNDATIONAL-ORDER`](../ORDER/ORDER_DOSSIER.md), [`PRES-07-SIXTEEN-SEATS-AND-ARBITRARY-SUBSET-LATTICE`](PRES_07_SIXTEEN_SEATS_P_PROSE_AND_ARBITRARY_SUBSET_PROJECTION_DOSSIER.md), [`CONCEPT-PRCT`](../CONCEPTS/PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md)
- **Verified Equation Domains**: `magnetic:common_reference_return`, `interaction_constitution:alphabet_encoding_return`, `magnetic:section_independent_calibration`
- **Primary Integer & Combinatorial Invariants**: Extended Hamming `[8,4,4]` even-parity codewords (`16` vectors in $\mathbb{F}_2^8$), factorial chart count $8! = 40320$ admissible seat permutations
- **Complementary & Kernel Invariants**: Identically zero differential response $C_{\mathrm{diff}}(\delta_r + \delta_p, \delta_r, \delta_p)^T = 0$ on the common-mode ground/path subspace

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('reference', -2, -2, 0)` in `magnetic:common_reference_return` ($|K| = 125$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 19$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `magnetic:common_reference_return`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`PRES-11-PRESENTATION-AND-LOCUS-WHERE`)**: What observable $O(\text{role}; x)$ and variation law does `PRES-11-PRESENTATION-AND-LOCUS-WHERE` evaluate on `magnetic:common_reference_return`, and how does its 7-bit mirror `0x7F ^ 0x50` differ from carrier exclusion?
4. **Self-Return Diagonal `(D_4, D_4)` & Null-Dimension Failure**: What does the diagonal cell `(Where, Where)` of `TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv` require, and what breaks when `Where` is left null?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 19 - 1 = 18$ and $E(x; a) = |K| - |H(p)| = 125 - 19 = 106$, with $18 + 106 = 124 = M(x)$ (`18/124 + 106/124 = 1`).
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 325$ marginal grid combinations, $|A(R)| = 125$ occur, leaving **$|N(R)| = 200$** impossible joint output pairs.
- **Answer 3**: `PRES-11-PRESENTATION-AND-LOCUS-WHERE` evaluates `O(WHERE; sig, ref, path) = sig - ref - path (chart/datum locus & address coordinate)` with variation law `Common-mode plane (ref, path) spans up to |H(p)| = 19 loci sharing equal differential reading until pinned`. Its 7-bit ASCII mirror is `0x7F ^ 0x50 = 0x2F` (`47` = `'/'`, `80 + 47 = 127`, bit weight `2 + 5 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 106`) depends strictly on the declared domain $K$.
- **Answer 4**: The diagonal self-return `(Where, Where)` satisfies `Location chart re situation and self-consistency` via $f = C_r(f) \oplus \nabla_r(f)$ preserving whole-word identity across all $8!$ seat charts. If **`Where` (`Presentation & Locus`)** is left null, measurements float without a declared reference ground or spatial chart. On `magnetic:common_reference_return` ($|K| = 125$), treating differential voltage `signal - reference - path = 0` as absolute `signal = 0` misclassifies `18` nonzero ground-shifted states, just as flattening 2D superscript/subscript/vinculum loci into 1D strings destroys operator grouping.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [PRES-10 When](PRES_10_PRESENCE_AND_ORDER_WHEN_DOSSIER.md) · **[2D Presentation & Tenets](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [PRES-12 Why](PRES_12_CAUSATION_AND_WARRANT_WHY_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
