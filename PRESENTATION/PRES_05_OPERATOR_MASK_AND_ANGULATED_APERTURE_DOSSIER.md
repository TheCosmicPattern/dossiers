# `PRES-05-OPERATOR-MASK-APERTURE` (`DISPLACEMENT 5: OPERATOR MASK & APERTURE`) — Enclosing Operator Mask (0000 <-> 1111) & Kernel Aperture

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[2D Presentation & Tenets](README.md)** · ← [PRES-04 Subscript](PRES_04_SUBSCRIPT_DOWNWARD_ONE_DOSSIER.md) \| [PRES-06 Bias Split](PRES_06_FIVE_MASKED_BIASES_DECONVOLUTION_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: Spatial Displacement 5 — Enclosing Operator Mask (`0000 <-> 1111`) & Kernel-Folding Aperture

## 1. Overview, Intuition & Concrete Witness (`M[x]` Enclosing Aperture & `ker(M)`)

- **Mathematical Insight (`PRES-05-OPERATOR-MASK-APERTURE`)**: Boundary-mask framing (Spatial Displacement `5`) maps `[8,4,4]` floor `0000` and 4-bit ceiling `1111` (which extends into a wider 5-bit boundary mask) across the angular aperture `Angle A x Angle B` and full-reptend orbit `142857 -> 9999999` so masks bound domains cleanly without metric assumptions (`ancilla_counterexample`).
- **7-Bit Complement & Parity Geometry**: `0x50` ('P') $\oplus \mathtt{0x7F} = \mathtt{0x2F}$ ('/'; `80 + 47 = 127`, bit-weights `2 + 5 = 7`) — distinct from carrier exclusion ($E = 1$).
- **Concrete Picture (`PRES-05-OPERATOR-MASK-APERTURE` on `ancilla counterexample`)**: Enclosing `x` inside bars `|x|`, floor brackets `floor(x)`, or partial trace `Tr_B(rho)` acts as a deliberate aperture mask: it extracts an invariant magnitude or marginal while folding sign, fractional part, or Bell entanglement into `ker(M)`.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`PRES-05-OPERATOR-MASK-APERTURE`** | Flattens 2D mathematical layout into linear 1D text without recording the spatial displacement channel; evaluates a subsystem from its reduced marginal density alone, omitting bipartite entanglement. | Tests partial transpose `rho^(T_B)` to separate Bell entanglement from `Tr_B(rho)` (`U -> 0`); specifies exact bitmask apertures and structured sparsity supports without heuristic cutoff thresholds. |

- **Minimal Executable Witness (`interaction_constitution:ancilla_counterexample`, $|K| = 3$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `('bell', ((1/2, 0, 0, 1/2), ... , (1/2, 0, 0, 1/2)))` retains $|H(p)| = 2$ compatible candidates (`1` reference state + **$U = 1$ unresolved aliases**) and leaves **$E = 1$ excluded states** ($U + E = 1 + 1 = 2 = M(x)$), with **$|N(R)| = 3$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 1$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "PRES-05-OPERATOR-MASK-APERTURE"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('bell', ((1/2, 0, 0, 1/2),  ...  0, 0, 1/2)))` | `((1/2, 0), (0, 1/2))` | `(((1/2, 0, 0, 0), (0 ...  0, 0, 1/2)), -1)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('classical', ((1/2, 0, 0, 0), (0 ...  0, 0, 1/2)))` | `((1/2, 0), (0, 1/2))` | `(((1/2, 0, 0, 0), (0 ...  0, 0, 1/2)), 0)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('product', ((1, 0, 0, 0), (0,  ... 0, 0, 0, 0)))` | `((1, 0), (0, 0))` | `(((1, 0, 0, 0), (0,  ... 0, 0, 0, 0)), 0)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`PRES-05-OPERATOR-MASK-APERTURE`) |
|---|---|
| **Identifier & Notation** | `PRES-05-OPERATOR-MASK-APERTURE` (`DISPLACEMENT 5: OPERATOR MASK & APERTURE`) — **Enclosing Operator Mask (`0000 <-> 1111`) & Kernel-Folding Aperture** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x50` (`80`, `0b1010000`, 4-bit codeword `0010`) $\leftrightarrow$ `0x2F` (`47` = `'/'`; `80 + 47 = 127`, bit weight `2 + 5 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:ancilla_counterexample` ($\lvert K \rvert = 3$, $\lvert H(p) \rvert \in [1, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('bell', ((1/2, 0, 0, 1/2), (0, 0, 0, 0), (0, 0, 0, 0), (1/2, 0, 0, 1/2)))`) |
| **Evaluated Coordinate $O(x)$** | **State**: `Enclosing operator mask M[expr] (sqrt, \|x\|, floor, Tr_B on ancilla_counterexample \|K\| = 3)` \| **Evaluation**: `O(PRES-05; M, x) = M(x) (norm \|x\|, floor [x], radical sqrt(x), partial trace Tr_B(rho))` \| **Difference**: `Non-injective aperture M folds signs/phases/ancillas into ker(M) (\|-x\| = \|x\|, Tr_B('bell') = Tr_B('classical'))` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | **Enclosing Aperture Projection (`x -> M[x]`)**: Evaluates $\mathrm{Tr}_B(\rho_{AB})$ on `ancilla_counterexample` (`'bell'` and `'classical'` both map to $\frac{1}{2}I_2$, `U = 1`; `'product'` maps to $\lvert 0\rangle\langle 0\rvert$, `U = 0`), $\lvert x\rvert$, or $\lfloor x \rfloor$. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | **Non-Negative / Separable Canonical Section**: Lifts $\lvert x\rvert = r \ge 0 \mapsto +r$, $\lfloor x \rfloor = n \mapsto n$, and $\frac{1}{2}I_2 \mapsto \rho_{\text{classical}}$ (separable diagonal state). |
| **Kernel Residual ($\ker(q; s)$)** | The folded aperture fiber $\ker(M)$: sign $\mathrm{sgn}(x) \in \{\pm 1\}$ folded by $\lvert x\rvert$, fractional part $\{x\} \in [0, 1)$ folded by $\lfloor x \rfloor$, and non-local Bell coherence ($\lambda_{\min}(\rho_{\text{bell}}^{T_B}) = -1/2 < 0$) folded into `0` by marginal trace $\mathrm{Tr}_B$. |
| **Annihilator ($C \cdot E = 0$) & Closure** | **Partial-Trace Entanglement Null (`Tr_B(rho_bell - rho_classical) == 0`)**: Subsystem trace $\mathrm{Tr}_B$ identically nulls off-diagonal Bell correlations $\lvert 00\rangle\langle 11\rvert + \lvert 11\rangle\langle 00\rvert$. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=1$, excluded $E=1$, $U+E=2$, forbidden joint pairs $\lvert N(R) \rvert = 3$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Extended Hamming `[8,4,4]` codewords `0x00..0xFF`, floor-quotient aperture $\lfloor n/k \rfloor$, dyadic register widths $2^w$ \| **Complementary**: Identically zero origin mask `0x00` and marginal Bell difference $\mathrm{Tr}_B(\rho_{\text{bell}} - \rho_{\text{classical}}) = 0$, paired with unit ceiling `0xFF` \| `python3 methodologies/implicative_math_engine.py --lookup "PRES-05-OPERATOR-MASK-APERTURE"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `P` (`U+0050` = 80 = `0x50`, 7-bit `0b1010000`, `[7,4,3]` codeword `0x52`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x50 = 0x2F` = `'/'`); `/` (`U+002F` = 47 = `0x2F`, 7-bit `0b0101111`, `[7,4,3]` codeword `0x2D`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x2F = 0x50` = `'P'`); `^` (`U+005E` = 94 = `0x5E`, 7-bit `0b1011110`, `[7,4,3]` codeword `0x1E`, syndrome `7`, leader `0x40`, 7-bit complement `0x7F ^ 0x5E = 0x21` = `'!'`); `_` (`U+005F` = 95 = `0x5F`, 7-bit `0b1011111`, `[7,4,3]` codeword `0x7F`, syndrome `6`, leader `0x20`, 7-bit complement `0x7F ^ 0x5F = 0x20` = `' '`); `!` (`U+0021` = 33 = `0x21`, 7-bit `0b0100001`, `[7,4,3]` codeword `0x61`, syndrome `7`, leader `0x40`, 7-bit complement `0x7F ^ 0x21 = 0x5E` = `'^'`)

### Domain & Projection Structure

- **Full Domain ($K$)**: Codifies **Spatial Displacement 5 (`Enclosing Operator Mask: 0000 <-> 1111` — `|x|`, `floor(x)`, `sqrt(x)`, `Tr_B(rho)`)** on `interaction_constitution:ancilla_counterexample` ($|K| = 3$ bipartite states `{'bell', 'classical', 'product'}`): 1. **Antipodal `[8,4,4]` Poles `0000` (`0x00`, wt `0`) and `1111` (`0xFF`, wt `8`)**: `0000` (`1.2` — *Do not initiate independent meaning*) and `1111` (`4.4` — *Do not annihilate information arbitrarily*) form the outer conservation shell (`1 + 3 + 4 + 4 + 3 + 1 = 16`) framing Displacements 1–4. 2. **Deliberate Kernel-Folding Apertures $M[\cdot]$**: Enclosing an expression inside norm bars $|x|$, floor brackets $\lfloor x \rfloor$, a radical roof $\sqrt{x}$, or partial trace $\mathrm{Tr}_B(\rho_{AB})$ extracts a coarse invariant while folding sign, fractional part, or bipartite entanglement into $\ker(M)$—where conservation (`1111`) demands a complementary witness (`sgn(x)`, `{x}`, or PPT $\rho^{T_B}$) rather than treating $\ker(M)$ as destroyed.
- **Forward Projection ($q : K \twoheadrightarrow I_p$)**: 1. **Enclosing Aperture Projection (`x -> M[x]`)**: Evaluates $\mathrm{Tr}_B(\rho_{AB})$ on `ancilla_counterexample` (`'bell'` and `'classical'` both map to $\frac{1}{2}I_2$, `U = 1`; `'product'` maps to $|0\rangle\langle 0|$, `U = 0`), $|x|$, or $\lfloor x \rfloor$. 2. **Reed–Muller Octave Lift (`[8,4,4] -> A(4)`)**: Packages the closed 16-codeword cube as the generator seed $(w, w), (w, \mathbf{1} \oplus w)$.
- **Right-Inverse Section ($s : I_p \hookrightarrow K$)**: 1. **Non-Negative / Separable Canonical Section**: Lifts $|x| = r \ge 0 \mapsto +r$, $\lfloor x \rfloor = n \mapsto n$, and $\frac{1}{2}I_2 \mapsto \rho_{\text{classical}}$ (separable diagonal state). 2. **Antipodal Constant Section (`span(1_8) = {0x00, 0xFF}`)**: Spans the 1D all-constant subspace of `[8,4,4]`.
- **Kernel Residual ($\ker(q; s)$)**: The folded aperture fiber $\ker(M)$: sign $\mathrm{sgn}(x) \in \{\pm 1\}$ folded by $|x|$, fractional part $\{x\} \in [0, 1)$ folded by $\lfloor x \rfloor$, and non-local Bell coherence ($\lambda_{\min}(\rho_{\text{bell}}^{T_B}) = -1/2 < 0$) folded into `0` by marginal trace $\mathrm{Tr}_B$.

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

**How `0000` (`0x00`) and `1111` (`0xFF`) Maintain Information Conservation Across Apertures**: An enclosing mask $M[x]$ projects onto an invariant quotient without inventing spurious structure (`0000`), while `1111` guarantees the folded residual $x - s(M[x])$ survives in the joint state space: $U(x; J) + E(x; J) = M(x)$ and $\mathrm{wt}(w) + \mathrm{wt}(\mathtt{0xFF} \oplus w) = 8$.

### Co-Present Coordinates Across the Shared Scene

Encloses Displacements 1–4 (`PRES_01..04`), links [`LAT-U`](../FIELDS/06_DESCRIPTION/LAT_U_DOSSIER.md) (`ancilla_counterexample`), and stands co-present on the `1111` cube with [`PRES_07`](PRES_07_SIXTEEN_SEATS_P_PROSE_AND_ARBITRARY_SUBSET_PROJECTION_DOSSIER.md) and [`PRES_18`](PRES_18_CONTINUATION_AND_SCOPE_PLUS4_PRCT_INTERWORKING_DOSSIER.md).

### Involutions, Complements & Annihilators

$$\mathtt{0000\;(0x00,\;wt\;0)} \;\oplus\; \mathtt{1111\;(0xFF,\;wt\;8)} = \mathtt{1111\;(0xFF,\;wt\;8)}.$$

Origin mask (`0000`) and horizon closure (`1111`) form the unique antipodal constant pair of `[8,4,4]`.

## 4. Coset Capability & Colliding-Expression Disambiguation Table

### `[8,4,4]` Coset Capabilities Corresponding to This Displacement

Open inline tokens cannot delimit where a non-injective norm, rounding step, radical, or subsystem trace begins and ends, nor mark that internal phase/sign was folded; antipodal poles `0000` (`0x00`) and `1111` (`0xFF`) define 2D enclosing operator apertures $M[\text{expr}]$:

| Seat `#` | `[8,4,4]` Codeword & Weight | 1D Operator Null-Capability | Structural Guard & Corresponding 2D Displacement |
|---:|---|---|---|
| `0` (`0000`) | 0000 (`0x00`, wt `0`) | **1.2 Create Independent Meaning** | Ground Zero: do not initiate independent information $\longrightarrow$ 5. Operator Mask (`0000` Ground Zero) |
| `15` (`1111`) | 1111 (`0xFF`, wt `8`) | **4.4 Annihilate Information Arbitrarily** | Do not destroy information at the ceiling (folds to next continuation stratum) $\longrightarrow$ 5. Operator Mask (`1111` Continuation Boundary) |

- **Coset Parity & Affine-Flat Identity**: `0000 ^ 1111 = 1111` (`0x00 ^ 0xFF = 0xFF`, spanning `span(1_8)` of weights `0` and `8` around the 14 weight-4 interior seats) (live XOR across listed codewords `= 0xFF`).
- **Scene Null-Place Anchor**: On `interaction_constitution:ancilla_counterexample` (`|K| = 3`), anchor `'bell'` exhibits `U = 1` under `Tr_B` (colliding with `'classical'` at `0.5 * I_2`, resolved by PPT eigenvalue `-1/2 < 0`), while `'product'` stands at `U = 0`.

### Colliding-Expression Disambiguation Under Naive 1D Flattening

| Naive 1D / Overloaded Form | Distinct Mathematical Expressions Sharing Visual Form | Hidden Type / Null Assumption | Lossless Disambiguated Representation (`ISO/IEC 40314` / `ISO 80000-2`) |
|---|---|---|---|
| `\|x\|` vs. `\|S\|` vs. `\|A\|` | $\lvert -3 \rvert = \lvert +3 \rvert = 3$ (magnitude) vs. $\lvert S \rvert$ (set cardinality) vs. $\det(A)$ (matrix determinant) — plus nested `\|a\|b\|c\|` | Symmetric vertical bars `\|...\|` lack left/right delimiter polarity (`\|` = open AND close) and fold $\mathrm{sgn}(x) \in \{\pm 1\}$ into $\ker(\lvert\cdot\rvert)$ | Use paired `<mrow><mo>lvert</mo>...<mo>rvert</mo></mrow>`, $\det(A)$, $\#S$, and retain `(abs(x), sgn(x))` |
| `floor(x)` / `[x]` | $\lfloor 3.1 \rfloor = \lfloor 3.9 \rfloor = 3$ vs. Gauss `[x]` colliding with closed interval $[x]$ or Iverson $[P]$ | Enclosing floor aperture folds fractional remainder $\{x\} = x - \lfloor x \rfloor \in [0, 1)$ into $\ker(\lfloor\cdot\rfloor)$ | Write ISO 80000-2 $\lfloor x \rfloor$ (`<lfloor>...<rfloor>`) paired with Euclidean residual $r = x - \lfloor x \rfloor$ |
| `Tr_B(rho)` (`ancilla_counterexample`) | $\mathrm{Tr}_B(\rho_{\text{bell}}) = \mathrm{Tr}_B(\rho_{\text{classical}}) = \tfrac{1}{2}I_2$ ($U = 1$) vs. $\mathrm{Tr}_B(\lvert 00\rangle\langle 00\rvert) = \lvert 0\rangle\langle 0\rvert$ ($U = 0$) | Marginal trace aperture folds nonlocal quantum entanglement into $\ker(\mathrm{Tr}_B)$, making Bell and classical states look identical locally | Pair marginal $\mathrm{Tr}_B(\rho_{AB})$ with Peres–Horodecki partial transpose $\lambda_{\min}(\rho^{T_B}) = -1/2 < 0$ (`Obs 2`) |
| `sqrt x + y` vs. $\sqrt{x + y}$ | $\sqrt{x} + y$ (1D radical without roof) vs. $\sqrt{x + y}$ (2D radical + vinculum roof) and $\sqrt{x^2} = \lvert x \rvert \ne x$ for $x < 0$ | Flattening the radical's top vinculum bar loses span grouping, while squaring inside $\sqrt{x^2}$ folds negative sign | `<msqrt><mrow>x + y</mrow></msqrt>` (`sqrt(x + y)`) and explicit sign guard $\sqrt{x^2} = \lvert x \rvert$ |
| `[x]_m` (`x mod m`) | $[2]_7 = [9]_7 = [16]_7 = 2 \in \mathbb{Z}/7\mathbb{Z}$ (modular residue class enclosure) | Residue aperture folds integer winding multiple $m \cdot \lfloor x/m \rfloor \in m\mathbb{Z}$ into $\ker(\bmod\, m)$ | Retain split-exact division pair $(q_m(x), r_m(x)) = (\lfloor x/m \rfloor, x \bmod m)$ ($x = m q + r$) |
| `[a, b]` ASCII Delimiter Triad (`0x5B, 0x2C, 0x5D`) | ASCII `'['` (`0x5B = 91`, $\mathrm{syn}_7 = 5$, $\mathrm{cw} = 75$), `','` (`0x2C = 44`, $\mathrm{syn}_7 = 1$, $\mathrm{cw} = 45$), `']'` (`0x5D = 93`, $\mathrm{syn}_7 = 4$, $\mathrm{cw} = 85$) | Dropping a bracket or comma breaks `[7,4,3]` Fano-line syndrome closure $5 \oplus 1 \oplus 4 = 0$, leaving a nonzero delimiter syndrome in $\{1, 4, 5\}$ | `evaluation order`: verify closed Fano-line triad $5 \oplus 1 \oplus 4 = 0$ FIRST before binding list slots (`minimal interface`: 3-bit syndrome pin) |
| `"52"` 5-Way Formatting Envelope | Surface tokens `"52"`, `" 52"`, `"\n52"`, `"(52)"`, and `"52."` all evaluate to integer `52` yet carry 5 distinct whitespace/punctuation wrappers | Eager integer parsing folds the 5 surface envelopes into $\ker(\mathrm{int})$ ($U = 4$), losing layout boundary metadata | Factor $\text{token} \mapsto (\text{semantic core } 52,\; \text{formatting envelope})$ FIRST before arithmetic evaluation (`minimal interface`: 2-tuple pin) |

## 5. 8-Angulation, Torus Rim Lens $169x^2 + 9y^2$ (`169/160 - 9/160 = 1`) & Parity Rank Ladder (`Rank 2 -> 3 -> 4`)

Uniting 2-angle aperture triangulation with 3-cube vertex geometry, torus bitangency, and binary parity-check rank ([`prime_constants_lenses_and_ideal_splitting.py`](../demonstrators/prime_constants_lenses_and_ideal_splitting.py), [`general_mathematics_continuum.py`](../methodologies/general_mathematics_continuum.py) Pillar 12) resolves three complementary lens structures at rest:

1. **8-Angulation & Villarceau Torus Rim Lens ($\frac{169}{160} - \frac{9}{160} = 1$)**:
   - On the 3-cube (`8` vertices, `6` faces, `12` edges), pairing the `7` outward nonzero directions ($5/6$ angular sector) with the `8`-th inward origin direction ($1/6$ angular sector, $(6/1)^2 = 36\times$ Dirichlet gradient stiffness) defines **8-angulation**.
   - On the $(R, r) = (13, 3)$ torus $T^2(13, 3)$, Villarceau bitangent circles tilt at $\arcsin(3/13)$ and satisfy exact rational hyperbolic unitarity:

$$\frac{R^2}{R^2 - r^2} \;-\; \frac{r^2}{R^2 - r^2} \;=\; \frac{169}{160} \;-\; \frac{9}{160} \;=\; 1.$$

2. **Cornacchia $O(\log^2 p)$ Reverse-Lens Decomposition & Explicit Complexity Scope Guard**:
   - Evaluating norm form $Q(x, y) = 169x^2 + 9y^2$ ($\Delta = -6084$, ring class field conductor $39$ in $\mathbb{Z}[i]$, $h(-39) = 4$) via $\sqrt{-1} \bmod p$ and Euclidean descent to $\sqrt{p}$ partitions the `9,592` primes $\le 10^5$ in $O(\log^2 p)$ integer steps into **`200` geodesic primes** (smallest `313 = 169(1)^2 + 9(4)^2`; note `Q(2, 1) = 685 = 5 x 137`) and **`9,392` void primes** (`97.92%`).
   - **Scope Guard**: Quadratic-form and mod-$39$/mod-$78$ wheel filters provide only a constant factor ($\varphi(78)/78 = 4/13$ vs. $\varphi(6)/6 = 1/3$, or $\le 1.17\times$ void enrichment) and **zero asymptotic factoring or primality speedup** over wheel factorization + Miller–Rabin / GNFS.

3. **Parity-Check Rank Stratification (`Rank 2 -> Rank 3 -> Rank 4`) & Column Intertwiner $\Phi_{\mathrm{syn}}$**:

| Parity-Check Stage | Check Rows & Rank | Kernel Size $\lvert\ker H\rvert$ | Attained vs. Unreachable Syndromes | Algebraic Resolution |
|---|---|---|---|---|
| **Rank-2 Degenerate Check** | `(15, 54, 57)` ($15 \oplus 54 \oplus 57 = 0$, col `6` zero; rank `2`) | **`32`** (`16` low words + `16` unmonitored bit-6 coset partners `w ^ 64`) | `4` even syndromes `{0, 3, 5, 6}` (`128` words); **`4` odd syndromes `{1, 2, 4, 7}` unreachable** | Replacing dependent row `57` with `108` activates bit `6` and restores rank `3` |
| **Rank-3 `[7,4,3]` Check** | `(15, 54, 108)` or $H_{\mathrm{lex}} = (\mathtt{0x55},\mathtt{0x66},\mathtt{0x78})$ (rank `3`) | **`16`** (`1 + 7 + 7 + 1`) | All **`8`** syndromes `0..7` attained (`8 x 16 = 128`); `896` 2-bit alias pairs | Unique column permutation $\Phi_{\mathrm{syn}}$ intertwines $H_{\mathrm{sys}}$ and $H_{\mathrm{lex}}$ while fixing `WHAT` ($s = 2$) |
| **Rank-4 Self-Dual `[8,4,4]`** | Extended parity $C_8 = C_8^\perp$ (`RM(1,3)`, rank `4`) | **`16`** (`1 + 14 + 1` in `256` bytes) | `8` odd 1-bit + `8` even (`1` code + `7` weight-2) cosets (`16 x 16 = 256`) | Separates `100%` of 1-bit from 2-bit displacements; unique shift-equivariant linear section $q_{\mathrm{sec}}$ |

## 6. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:ancilla_counterexample`, $|K| = 3$)**: Evaluating Observation 1 at anchor `('bell', ((1/2, 0, 0, 1/2), (0, 0, 0, 0), (0, 0, 0, 0), (1/2, 0, 0, 1/2)))` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 1$ states ($M(x) = 2$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = 1$ across $[-1, 1]$):

$$U(x; a) + E(x; a) = 1 + 1 = 2 = M(x), \qquad \frac{1}{2} + \frac{1}{2} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `('bell', ((1/2, 0, 0, 1/2), (0, 0, 0, 0), (0, 0, 0, 0), (1/2, 0, 0, 1/2)))`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 1, 0, 1)` (summing to `|K| = 3`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor); `U_min = 0 < U_max = 1` (mixed regular/singular rank-drop seam across `K`). Product states already have null primary aliasing (`U = 0`), whereas Bell/ancilla-entangled states share identical single-party reduced density matrices (`U = 1`) until joint two-subsystem correlation is read. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `6` marginal output combinations, only `3` occur on valid states, leaving **`|N(R)| = 3` impossible joint pairs** (for instance `(((1/2, 0), (0, 1/2)), (((1, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0)), 0)), (((1, 0), (0, 0)), (((1/2, 0, 0, 0), (0, 0, 1/2, 0), (0, 1/2, 0, 0), (0, 0, 0, 1/2)), -1))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:ancilla_counterexample` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 3$ inadmissible `(Obs 1, Obs 2)` pairs (`6 - 3 = 3`). Minimal cross-boundary interaction requires `1` bit(s) from Observation 2 ($\lceil \log_2(2) \rceil = 1$ across $U \in [0, 1]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:ancilla_counterexample` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:ancilla_counterexample`, Observation 1 fiber size reaches `|H(p)| <= 2` (with `U(x; a) = 1` here and `U <= 1` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:ancilla_counterexample`).
- **Verified Equation Domains**:
  - **`interaction_constitution:ancilla_counterexample`** (`|K| = 3`, attained output pairs `|A(R)| = 3`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 2 x 3 = 6`, **impossible joint pairs `|N(R)| = 3`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [2, 2]`, contrast `D in [-1, 1]`. Anchor `('bell', ((1/2, 0, 0, 1/2), (0, 0, 0, 0), (0, 0, 0, 0), (1/2, 0, 0, 1/2)))` -> `Obs 1 = ((1/2, 0), (0, 1/2))`, `Obs 2 = (((1/2, 0, 0, 0), (0, 0, 1/2, 0), (0, 1/2, 0, 0), (0, 0, 0, 1/2)), -1)` (`|H(p)|=2`, `E=1`, `|H(Omega)|=1`, `U=1`, `M=2`, `D=1`).
  - **`interaction_constitution:alphabet_encoding_return`** (`|K| = 117`, attained output pairs `|A(R)| = 117`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 67 x 117 = 7839`, **impossible joint pairs `|N(R)| = 7722`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [116, 116]`, contrast `D in [-115, -113]`. Anchor `('P', 80)` -> `Obs 1 = ('case-family', 'Latin', 'P')`, `Obs 2 = (('LAT-P', 'Primary Projection, Momentum & Prime Modulus'), ('Latin', 'upper', 'P'), ('discrete-codepoint', 80))` (`|H(p)|=2`, `E=115`, `|H(Omega)|=1`, `U=1`, `M=116`, `D=-113`).
  - **`interaction_constitution:maxwell_flux_bound`** (`|K| = 81`, attained output pairs `|A(R)| = 10`, `unique_occurrence_by_state = False`, marginal grid `|U(R)| = 5 x 5 = 25`, **impossible joint pairs `|N(R)| = 15`**): `|H(p)| in [1, 32]`, `|H(f)| in [4, 33]`, `|H(Omega)| in [1, 16]`, aliases `U in [0, 20]`, span `M in [65, 80]`, contrast `D in [-79, -17]`. Anchor `((-1, 0), (0, -1))` -> `Obs 1 = 2`, `Obs 2 = 1` (`|H(p)|=24`, `E=57`, `|H(Omega)|=4`, `U=20`, `M=77`, `D=-33`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`PRES-05-OPERATOR-MASK-APERTURE`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 1` excluded (distinct from 7-bit complement `0x7F ^ 0x50 = 0x2F` = `'/'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 1` unresolved (`U in [0, 1]`, `U + E = 2 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 3$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 3 \hookrightarrow K'$; 12-bit vector `0xD5F` (`512/4096` closures, key `A1_PRINTABLE_MIRROR`, `A2_EVEN_PARITY_INDEX`, `A3_INTERIOR_SLOT`, `A8_OBS2_DETERMINES_OBS1`, `A11_STAIRCASE_OR_SLICE_INVARIANT`; attribute `A5_MAJORITY_EXCLUDED` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 7. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md`](00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: `Displacement 5` (Enclosing Operator Mask `0000` & `1111`: `|x|`, `floor(x)`, `sqrt(x)`, `Tr_B(rho)`), `Angulated Aperture` (`Angle A x Angle B`), `[8,4,4]` Bounds `0000` (`0x00`, wt `0`, `1.2 Create Independent Meaning`) & `1111` (`0xFF`, wt `8`, `4.4 Annihilate Information Arbitrarily`)
- **Typed Greek Operations**: `epsilon` & `kappa` (`[8,4,4]` $\leftrightarrow$ `[7,4,3]` puncture and syndrome return), `Xi` (mixed quotient defect), `sigma` (`(2^w-1) ^ x` wall complement)
- **Latin & Companion Roles**: [`LAT-U`](../FIELDS/06_DESCRIPTION/LAT_U_DOSSIER.md) (`ancilla_counterexample`), [`FOUNDATIONAL-PRESENTATION`](PRESENTATION_DOSSIER.md), [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](../CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md)
- **Verified Equation Domains**: `interaction_constitution:ancilla_counterexample`, `interaction_constitution:alphabet_encoding_return`, `interaction_constitution:maxwell_flux_bound`
- **Primary Integer & Combinatorial Invariants**: Extended Hamming `[8,4,4]` codewords `0x00..0xFF`, floor-quotient aperture $\lfloor n/k \rfloor$, dyadic register widths $2^w$
- **Complementary & Kernel Invariants**: Identically zero origin mask `0x00` and marginal Bell difference $\mathrm{Tr}_B(\rho_{\text{bell}} - \rho_{\text{classical}}) = 0$, paired with unit ceiling `0xFF`

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('bell', ((1/2, 0, 0, ... , 0, 0, 1/2)))` in `interaction_constitution:ancilla_counterexample` ($|K| = 3$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 2$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:ancilla_counterexample`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`PRES-05-OPERATOR-MASK-APERTURE`)**: What observable $O(\text{role}; x)$ and variation law does `PRES-05-OPERATOR-MASK-APERTURE` evaluate on `interaction_constitution:ancilla_counterexample`, and how does its 7-bit mirror `0x7F ^ 0x50` differ from carrier exclusion?
4. **Closed Fano-Line Delimiter Law (`[` `0x5B`, `,` `0x2C`, `]` `0x5D`) & 5-Way `"52"` Envelope Factorization**: How do ASCII list delimiters close in `[7,4,3]` syndrome space, and why must `"52"`, `" 52"`, `"\n52"`, `"(52)"`, `"52."` factor into `core x envelope` FIRST?
5. **Rank-2 `{15, 54, 57}` vs. Rank-3 `[7,4,3]` Parity Stratification & Torus Rim Unitarity Check**: Why does check triple `{15, 54, 57}` have kernel size `32` and `4` unreachable syndromes, and how does $(R, r) = (13, 3)$ satisfy rational hyperbolic unitarity?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ and $E(x; a) = |K| - |H(p)| = 3 - 2 = 1$, with $1 + 1 = 2 = M(x)$ (`1/2 + 1/2 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 6$ marginal grid combinations, $|A(R)| = 3$ occur, leaving **$|N(R)| = 3$** impossible joint output pairs.
- **Answer 3**: `PRES-05-OPERATOR-MASK-APERTURE` evaluates `O(PRES-05; M, x) = M(x) (norm |x|, floor [x], radical sqrt(x), partial trace Tr_B(rho))` with variation law `Non-injective aperture M folds signs/phases/ancillas into ker(M) (|-x| = |x|, Tr_B('bell') = Tr_B('classical'))`. Its 7-bit ASCII mirror is `0x7F ^ 0x50 = 0x2F` (`47` = `'/'`, `80 + 47 = 127`, bit weight `2 + 5 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 1`) depends strictly on the declared domain $K$.
- **Answer 4**: In standard 7-bit `[7,4,3]` Hamming return, `'['` (`0x5B`) has syndrome `5`, `','` (`0x2C`) has syndrome `1`, and `']'` (`0x5D`) has syndrome `4`, spanning the exact Fano line `{1, 4, 5}` with closed parity $5 \oplus 1 \oplus 4 = 0$; simultaneously, factoring surface tokens into `(semantic_core = 52, formatting_envelope)` FIRST preserves all 5 whitespace/parenthesis/period wrappers losslessly instead of collapsing $U = 4$ formatting variants.
- **Answer 5**: Because $15 \oplus 54 \oplus 57 = 0$ and bit `6` (`64`) is zero in all three rows, `{15, 54, 57}` has $\mathbb{F}_2$-rank `2`, doubling $\lvert\ker H\rvert$ from `16` to `32` (`w` and `w ^ 64` share identical syndromes) and restricting syndromes to the `4` even-parity sums `{0, 3, 5, 6}` while `{1, 2, 4, 7}` remain unreachable until row `108` restores rank `3`; on $T^2(13,3)$, $\frac{13^2}{13^2 - 3^2} - \frac{3^2}{13^2 - 3^2} = \frac{169}{160} - \frac{9}{160} = 1$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [PRES-04 Subscript](PRES_04_SUBSCRIPT_DOWNWARD_ONE_DOSSIER.md) · **[2D Presentation & Tenets](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [PRES-06 Bias Split](PRES_06_FIVE_MASKED_BIASES_DECONVOLUTION_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
