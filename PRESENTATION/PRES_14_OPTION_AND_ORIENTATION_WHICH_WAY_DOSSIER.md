# `PRES-14-OPTION-AND-ORIENTATION-WHICH-WAY` (`OPTION & ORIENTATION / WHICH WAY`) — Dimension 7 (Which way): Self-Return Law & Cross-Coupling

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[2D Presentation & Tenets](README.md)** · ← [PRES-13 How](PRES_13_MEDIATION_AND_OPERATION_HOW_DOSSIER.md) \| [PRES-15 With / And](PRES_15_RELATION_AND_COINCIDENCE_WITH_AND_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: Diagnostic Dimension 7 (`01000000`) — `OPTION & ORIENTATION` (`Which way`): Self-Return Law & Cross-Coupling

## 1. Overview, Intuition & Concrete Witness for `Which way`

- **Mathematical Insight (`PRES-14-OPTION-AND-ORIENTATION-WHICH-WAY`)**: Interrogative axis `7` (`01000000`, `WHICH WAY`): counts remaining unresolved options (`|D(A; q)|`, minimal completing probes), minimal completing suppliers, and oriented branch signs `sgn(t)` across flat seams (`regular_lift_counterexample`).
- **7-Bit Complement & Parity Geometry**: `0x50` ('P') $\oplus \mathtt{0x7F} = \mathtt{0x2F}$ ('/'; `80 + 47 = 127`, bit-weights `2 + 5 = 7`) — distinct from carrier exclusion ($E = 7$).
- **Concrete Picture (`PRES-14-OPTION-AND-ORIENTATION-WHICH-WAY` on `regular lift counterexample`)**: Whenever an observable squares away direction (`t^2` in `exp(-1/t^2)` or `(T_h - T_c)^2` in heat flow), `WHICH WAY` records the oriented branch sign `sgn(t)` or section convention (floor vs ceiling) chosen to lift back to `K`.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`PRES-14-OPTION-AND-ORIENTATION-WHICH-WAY`** | Evaluates a single diagnostic axis in isolation without its off-diagonal couplings and scope guard; extrapolates from local smooth derivatives across a flat singular locus where rank drops. | Adjoins `sgn(t)` off-origin and flags the `t=0` `'all-real'` seam (`U -> 0`); identifies minimal completing observation subsets that reduce unresolved branch multiplicity (`U -> 0`) in diagnostic search. |

- **Minimal Executable Witness (`interaction_constitution:regular_lift_counterexample`, $|K| = 9$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `('lift', -4)` retains $|H(p)| = 2$ compatible candidates (`1` reference state + **$U = 1$ unresolved aliases**) and leaves **$E = 7$ excluded states** ($U + E = 1 + 7 = 8 = M(x)$), with **$|N(R)| = 6$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 1$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "PRES-14-OPTION-AND-ORIENTATION-WHICH-WAY"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('lift', -4)` | `('exp', -1/16)` | `('unique', -1)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('lift', 4)` | `('exp', -1/16)` | `('unique', 1)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('lift', -3)` | `('exp', -1/9)` | `('unique', -1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('lift', -2)` | `('exp', -1/4)` | `('unique', -1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Algebraic Specification of `OPTION & ORIENTATION` (Row 7 (`Which way`))

| Mathematical Dimension | Exact Specification (`PRES-14-OPTION-AND-ORIENTATION-WHICH-WAY`) |
|---|---|
| **Identifier & Notation** | `PRES-14-OPTION-AND-ORIENTATION-WHICH-WAY` (`OPTION & ORIENTATION / WHICH WAY`) — **`OPTION & ORIENTATION` (`Which way`): Self-Return Law & Cross-Coupling** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x50` (`80`, `0b1010000`, 4-bit codeword `1100`) $\leftrightarrow$ `0x2F` (`47` = `'/'`; `80 + 47 = 127`, bit weight `2 + 5 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:regular_lift_counterexample` ($\lvert K \rvert = 9$, $\lvert H(p) \rvert \in [1, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('lift', -4)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `t in {-4..4} under exp(-1/t^2) (\|K\| = 9) & row 7 ('Which way') of 10x10 Matrix` \| **Evaluation**: `O(WHICH_WAY; t) = sgn(t) in {-1, 0, +1} (branch orientation & section choice s : I_p -> K)` \| **Difference**: `Breaks Z/2 orientation symmetry (-t <-> +t, T_h <-> T_c, floor vs ceiling) annihilated by even observables` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Candidate branch decomposition $F(J; c) = \bigsqcup_{z \in g(F)} (F(J; c) \cap g^{-1}(z))$ paired with orientation sign $\mathrm{sgn}(t) \in \{-1, 0, +1\}$. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Positive-branch right-inverse $s_+(y) = +1/\sqrt{-\ln y}$ for $y > 0$ (contrasted with negative branch $s_-(y) = -s_+(y)$) and canonical floor section vs. ceiling section. |
| **Kernel Residual ($\ker(q; s)$)** | The $\mathbb{Z}/2\mathbb{Z}$ reflection twin $-t \leftrightarrow +t$ annihilated by even observables ($t^2, q^2, (T_h - T_c)^2$) and the $C^\infty$ flat-function kernel $\exp(-1/t^2)$ invisible to Taylor series at $t = 0$. |
| **Annihilator ($C \cdot E = 0$) & Closure** | Even map $t \mapsto \exp(-1/t^2)$ satisfies $f(t) - f(-t) = 0$ for all $t$ and $\mathrm{d}^n f / \mathrm{d}t^n(0) = 0$ for all $n \ge 0$, nulling both sign orientation and power-series jets at the origin. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (adjoin Obs 2 to set $U = 0$; aliases $U=1$, excluded $E=7$, $U+E=8$, forbidden joint pairs $\lvert N(R) \rvert = 6$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Dyadic branch-split cardinalities $2^k$, trichotomy orientation character $\mathrm{sgn}(n) \in \{-1, 0, +1\}$ \| **Complementary**: Identically zero Taylor derivatives $(\mathrm{d}^n/\mathrm{d}t^n)\exp(-1/t^2)\big\rvert_{t=0} = 0$ for all $n \ge 0$ \| `python3 methodologies/implicative_math_engine.py --lookup "PRES-14-OPTION-AND-ORIENTATION-WHICH-WAY"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `P` (`U+0050` = 80 = `0x50`, 7-bit `0b1010000`, `[7,4,3]` codeword `0x52`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x50 = 0x2F` = `'/'`); `W` (`U+0057` = 87 = `0x57`, 7-bit `0b1010111`, `[7,4,3]` codeword `0x55`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x57 = 0x28` = `'('`); `/` (`U+002F` = 47 = `0x2F`, 7-bit `0b0101111`, `[7,4,3]` codeword `0x2D`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x2F = 0x50` = `'P'`); `_` (`U+005F` = 95 = `0x5F`, 7-bit `0b1011111`, `[7,4,3]` codeword `0x7F`, syndrome `6`, leader `0x20`, 7-bit complement `0x7F ^ 0x5F = 0x20` = `' '`)

### Domain & Projection Structure

- **Full Domain ($K$)**: Codifies **`OPTION & ORIENTATION` (`Dimension 7: Which way`, code `01000000`)** on `interaction_constitution:regular_lift_counterexample` ($|K| = 9$, $t \in \{-4..-1, 0, 1..4\}$ under $f(t) = \exp(-1/t^2)$): `Which way` characterizes **candidate probe partitioning (`Options(g; F)`), minimal separating observation families (`minimal_suppliers`), and branch/sign orientation (`sgn(t)`, floor vs. ceiling, Klein-Four `(V, C, R, N)`)**. Because $\exp(-1/t^2)$ depends only on $t^2$, every nonzero height lifts to two opposite branches $\{-t, +t\}$ (`|H(p)| = 2, U = 1`), while at $t = 0$ all derivatives vanish (`U = 0` on the discrete grid, yet smooth germ lifts open to `'all-real'`).

  $$ \mathrm{Options}(g; F(J; c)) = \{F(J; c) \cap g^{-1}(z) : z \in g(F(J; c))\}, \qquad \mathcal{H}_{\min}(\{\Delta(x, x') : (x, x') \in D(J; q)\}). $$

- **Forward Projection ($q : K \twoheadrightarrow I_p$)**: Candidate branch decomposition $F(J; c) = \bigsqcup_{z \in g(F)} (F(J; c) \cap g^{-1}(z))$ paired with orientation sign $\mathrm{sgn}(t) \in \{-1, 0, +1\}$.
- **Right-Inverse Section ($s : I_p \hookrightarrow K$)**: Positive-branch right-inverse $s_+(y) = +1/\sqrt{-\ln y}$ for $y > 0$ (contrasted with negative branch $s_-(y) = -s_+(y)$) and canonical floor section vs. ceiling section.
- **Kernel Residual ($\ker(q; s)$)**: The $\mathbb{Z}/2\mathbb{Z}$ reflection twin $-t \leftrightarrow +t$ annihilated by even observables ($t^2, q^2, (T_h - T_c)^2$) and the $C^\infty$ flat-function kernel $\exp(-1/t^2)$ invisible to Taylor series at $t = 0$.

## 3. Scene Relations, Co-Present Coordinates & Involutions of `Which way`

### How This Arises Within the Joint System

**Residual-Directed Probe Selection Without Guesswork**: Whenever $U(x; J) > 0$, computing disagreement sets $\Delta(x, x') = \{g \in \Omega \setminus J : g(x) \ne g(x')\}$ across surviving pairs $(x, x') \in D(J; q)$ identifies the exact minimal hitting sets (`minimal_suppliers`) guaranteed to split every remaining ambiguity.

### Co-Present Coordinates Across the Shared Scene

Connects [`LAT-H`](../FIELDS/06_DESCRIPTION/LAT_H_DOSSIER.md) & [`LAT-T`](../FIELDS/06_DESCRIPTION/LAT_T_DOSSIER.md) (`regular_lift_counterexample`), [`PRES_05`](PRES_05_OPERATOR_MASK_AND_ANGULATED_APERTURE_DOSSIER.md) (Angulated Aperture), and [`PRES_17`](PRES_17_ALTERNATIVE_AND_CLOSURE_WHETHER_OR_DOSSIER.md).

### Involutions, Complements & Annihilators

Klein-Four byte orientation group `(id, ^0x80, ^0x7F, ^0xFF)` satisfies $V^2 = C^2 = R^2 = \mathrm{id}$ and $V \circ R = C$, pairing sign-bit flip, low-7 complement, and full byte inversion.

## 4. Ten-Way Interrogative Self-Return & Cross-Coupling Matrix (Row 7)

Loaded live from `norms_methods/TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv` (row `7: Which way`), the 10-row cross-coupling table below pairs **`OPTION & ORIENTATION` (`Which way`)** against all 10 interrogative columns (`Who` through `Whether / Or`), highlighting the diagonal **Self-Return `(D_7, D_7)`** cell in bold:

| Partner Column $D_j$ | Live Relational Role (`Row 7: Which way` $\times$ `Col j`) | Distinct Mathematical Formula for $(D_{7}, D_j)$ |
|---|---|---|
| `1:` [`Who`](PRES_08_INSTANTIATION_WHO_DOSSIER.md) `(D_7, D_1)` | Which sources remain after declared predicate | $F(J; c) = \{x \in K : O(J; x) = c\}$ isolating surviving sources after predicate $O(J; -) = c$ |
| `2:` [`What`](PRES_09_DISTINCTION_WHAT_DOSSIER.md) `(D_7, D_2)` | Which values branches or completions remain | $g(F(J; c)) = \{g(x) : x \in F(J; c)\} \subseteq Y_g$ enumerating remaining value branches |
| `3:` [`When`](PRES_10_PRESENCE_AND_ORDER_WHEN_DOSSIER.md) `(D_7, D_3)` | Which epoch order or return is attained | $\{\sigma \in \Sigma_{\mathrm{adm}} : \sigma \text{ attains } c\}$ selecting admissible phase schedules and returns |
| `4:` [`Where`](PRES_11_PRESENTATION_AND_LOCUS_WHERE_DOSSIER.md) `(D_7, D_4)` | Which domains supports pins or charts are admissible | $\{(\mathcal{C}_\alpha, s_\alpha) : D(\mathcal{C}_\alpha; q) = \varnothing\}$ listing admissible supports, pins, and charts |
| `5:` [`Why`](PRES_12_CAUSATION_AND_WARRANT_WHY_DOSSIER.md) `(D_7, D_5)` | Which warrant separates branches without fit | $\Delta(x, x') = \{g \in \Omega : g(x) \ne g(x')\} \ne \varnothing$ separating branches without ad-hoc fit |
| `6:` [`How`](PRES_13_MEDIATION_AND_OPERATION_HOW_DOSSIER.md) `(D_7, D_6)` | Which probe or construction splits survivors | $\mathrm{Options}(g; F(J; c)) = \{F(J; c) \cap g^{-1}(z) : z \in g(F(J; c))\}$ splitting survivors |
| **`7: Which way` — Self-Return `(D_7, D_7)`** | **Complete option family and tie self-return** | **$\bigsqcup_{z \in g(F)} (F \cap g^{-1}(z)) = F$ retaining exact tie/orientation fibers ($\mathrm{sgn}(t) \in \{-1, 0, +1\}$)** |
| `8:` [`With / And`](PRES_15_RELATION_AND_COINCIDENCE_WITH_AND_DOSSIER.md) `(D_7, D_8)` | Which paths reach each option and return | $\pi_{\mathrm{fwd}} : x_0 \to z \to x_0$ tracking forward and converse passages reaching each branch |
| `9:` [`Not / Unresolved`](PRES_16_EXCLUSION_AND_ALIASING_NOT_NT_DOSSIER.md) `(D_7, D_9)` | Which options are excluded with witness | $\{z \in Y_g : F(J; c) \cap g^{-1}(z) = \varnothing\}$ recording excluded options with incompatibility witness |
| `10:` [`Whether / Or`](PRES_17_ALTERNATIVE_AND_CLOSURE_WHETHER_OR_DOSSIER.md) `(D_7, D_10)` | Indistinguishable options and missing selector | $H(x; \Omega)$ when $\lvert H(x; \Omega)\rvert > 1$ (indistinguishable gauge options needing an external datum selector) |

### What Breaks When This Dimension Is Left Null

If **`Which way` (`Option & Orientation`)** is left null, square-norm or scalar-dissipation laws silently pick the wrong sign branch or assume Taylor series determine smooth functions uniquely. On `regular_lift_counterexample` ($|K| = 9$), omitting `sgn(t)` merges $-t$ and $+t$ (`U = 1`), and at $t = 0$ mistakes vanishing derivatives ($0, 0, 0, \dots$) for proof that $f$ is identically zero.

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:regular_lift_counterexample`, $|K| = 9$)**: Evaluating Observation 1 at anchor `('lift', -4)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 7$ states ($M(x) = 8$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -5$ across $[-7, -5]$):

$$U(x; a) + E(x; a) = 1 + 7 = 8 = M(x), \qquad \frac{1}{8} + \frac{7}{8} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `('lift', -4)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 1, 3, 4)` (summing to `|K| = 9`) exhibits `U_min = 0 < U_max = 1` (mixed regular/singular rank-drop seam across `K`). Away from the origin (`t != 0`) the trajectory is injective (`U = 0`), whereas at the flat seam `t = 0` (`exp(-1/t^2)` vs `0`) value and all Taylor derivatives agree (`U = 1`) until global branch identity is adjoined. Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`).
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: Neither observation alone determines the other; only their joint intersection $H(x; \{0\}) \cap H(x; \{1\})$ closes ambiguity. Out of `15` marginal output combinations, only `9` occur on valid states, leaving **`|N(R)| = 6` impossible joint pairs** (for instance `(('exp', -1/16), ('all-real',)), (0, ('unique', -1))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:regular_lift_counterexample` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 6$ inadmissible `(Obs 1, Obs 2)` pairs (`15 - 9 = 6`). Minimal cross-boundary interaction requires `1` bit(s) from Observation 2 ($\lceil \log_2(2) \rceil = 1$ across $U \in [0, 1]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:regular_lift_counterexample` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:regular_lift_counterexample`, Observation 1 fiber size reaches `|H(p)| <= 2` (with `U(x; a) = 1` here and `U <= 1` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:regular_lift_counterexample`).
- **Additional Domain Note**: Row `7` (`Which way`, code `01000000`) of `TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv` couples its self-return diagonal `(D_7, D_7)` with all 9 off-diagonal interrogative partners; lifting any finite check on $K$ to $K' \supsetneq K$ requires re-verifying rank constancy and in-bounds section hypotheses.
- **Verified Equation Domains**:
  - **`interaction_constitution:regular_lift_counterexample`** (`|K| = 9`, attained output pairs `|A(R)| = 9`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 5 x 3 = 15`, **impossible joint pairs `|N(R)| = 6`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 4]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [8, 8]`, contrast `D in [-7, -5]`. Anchor `('lift', -4)` -> `Obs 1 = ('exp', -1/16)`, `Obs 2 = ('unique', -1)` (`|H(p)|=2`, `E=7`, `|H(Omega)|=1`, `U=1`, `M=8`, `D=-5`).
  - **`interaction_constitution:port_dual_transport`** (`|K| = 75`, attained output pairs `|A(R)| = 65`, `unique_occurrence_by_state = False`, marginal grid `|U(R)| = 7 x 65 = 455`, **impossible joint pairs `|N(R)| = 390`**): `|H(p)| in [6, 27]`, `|H(f)| in [1, 3]`, `|H(Omega)| in [1, 3]`, aliases `U in [5, 26]`, span `M in [72, 74]`, contrast `D in [-63, -21]`. Anchor `(-2, 0, 1)` -> `Obs 1 = 0`, `Obs 2 = (-2, 0)` (`|H(p)|=27`, `E=48`, `|H(Omega)|=1`, `U=26`, `M=74`, `D=-21`).
  - **`interaction_constitution:thermochemical_sign`** (`|K| = 244`, attained output pairs `|A(R)| = 204`, `unique_occurrence_by_state = False`, marginal grid `|U(R)| = 193 x 30 = 5790`, **impossible joint pairs `|N(R)| = 5586`**): `|H(p)| in [1, 24]`, `|H(f)| in [1, 18]`, `|H(Omega)| in [1, 14]`, aliases `U in [0, 18]`, span `M in [230, 243]`, contrast `D in [-242, -196]`. Anchor `('thermal', 1, 2, 0)` -> `Obs 1 = 0`, `Obs 2 = -1` (`|H(p)|=24`, `E=220`, `|H(Omega)|=6`, `U=18`, `M=238`, `D=-196`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`PRES-14-OPTION-AND-ORIENTATION-WHICH-WAY`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 7` excluded (distinct from 7-bit complement `0x7F ^ 0x50 = 0x2F` = `'/'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 1` unresolved (`U in [0, 1]`, `U + E = 8 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 6$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 9 \hookrightarrow K'$; 12-bit vector `0x47F` (`256/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A2_EVEN_PARITY_INDEX`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A10_MULTI_SCENE_ROLE`; all 12 specimen attributes active) |

## 6. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md`](00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: `Dimension 7` (`01000000: OPTION & ORIENTATION / Which way` in `TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv`), PRCT (Branch partition `Options(g; F)`, orientation $\mathrm{sgn}(t)$ & minimal suppliers), [`FOUNDATIONAL-PRESENTATION`](PRESENTATION_DOSSIER.md), [`PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md`](00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md)
- **Typed Greek Operations**: `kappa` ($\kappa_m(v, h) - \kappa_m(v,\sigma_m(u, h))$), `Delta` ($R = D - S$ & $\delta(i, j)$ cocycle), `Xi` ($\Xi(u, v, w)$ 4-point mixed defect), `Gamma_overlap`
- **Latin & Companion Roles**: [`FOUNDATIONAL-PRESENTATION`](PRESENTATION_DOSSIER.md), [`FOUNDATIONAL-OFFSET`](../OFFSET/OFFSET_DOSSIER.md), [`FOUNDATIONAL-ORDER`](../ORDER/ORDER_DOSSIER.md), [`PRES-07-SIXTEEN-SEATS-AND-ARBITRARY-SUBSET-LATTICE`](PRES_07_SIXTEEN_SEATS_P_PROSE_AND_ARBITRARY_SUBSET_PROJECTION_DOSSIER.md), [`CONCEPT-PRCT`](../CONCEPTS/PRCT_TOMOGRAPHY_AND_COCYCLE_DOSSIER.md)
- **Verified Equation Domains**: `interaction_constitution:regular_lift_counterexample`, `interaction_constitution:port_dual_transport`, `interaction_constitution:thermochemical_sign`
- **Primary Integer & Combinatorial Invariants**: Dyadic branch-split cardinalities $2^k$, trichotomy orientation character $\mathrm{sgn}(n) \in \{-1, 0, +1\}$
- **Complementary & Kernel Invariants**: Identically zero Taylor derivatives $(\mathrm{d}^n/\mathrm{d}t^n)\exp(-1/t^2)\big|_{t=0} = 0$ for all $n \ge 0$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('lift', -4)` in `interaction_constitution:regular_lift_counterexample` ($|K| = 9$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 2$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:regular_lift_counterexample`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`PRES-14-OPTION-AND-ORIENTATION-WHICH-WAY`)**: What observable $O(\text{role}; x)$ and variation law does `PRES-14-OPTION-AND-ORIENTATION-WHICH-WAY` evaluate on `interaction_constitution:regular_lift_counterexample`, and how does its 7-bit mirror `0x7F ^ 0x50` differ from carrier exclusion?
4. **Self-Return Diagonal `(D_7, D_7)` & Null-Dimension Failure**: What does the diagonal cell `(Which way, Which way)` of `TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv` require, and what breaks when `Which way` is left null?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ and $E(x; a) = |K| - |H(p)| = 9 - 2 = 7$, with $1 + 7 = 8 = M(x)$ (`1/8 + 7/8 = 1`).
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 15$ marginal grid combinations, $|A(R)| = 9$ occur, leaving **$|N(R)| = 6$** impossible joint output pairs.
- **Answer 3**: `PRES-14-OPTION-AND-ORIENTATION-WHICH-WAY` evaluates `O(WHICH_WAY; t) = sgn(t) in {-1, 0, +1} (branch orientation & section choice s : I_p -> K)` with variation law `Breaks Z/2 orientation symmetry (-t <-> +t, T_h <-> T_c, floor vs ceiling) annihilated by even observables`. Its 7-bit ASCII mirror is `0x7F ^ 0x50 = 0x2F` (`47` = `'/'`, `80 + 47 = 127`, bit weight `2 + 5 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 7`) depends strictly on the declared domain $K$.
- **Answer 4**: The diagonal self-return `(Which way, Which way)` satisfies `Complete option family and tie self-return` via $\bigsqcup_{z \in g(F)} (F \cap g^{-1}(z)) = F$ retaining exact tie/orientation fibers ($\mathrm{sgn}(t) \in \{-1, 0, +1\}$). If **`Which way` (`Option & Orientation`)** is left null, square-norm or scalar-dissipation laws silently pick the wrong sign branch or assume Taylor series determine smooth functions uniquely. On `regular_lift_counterexample` ($|K| = 9$), omitting `sgn(t)` merges $-t$ and $+t$ (`U = 1`), and at $t = 0$ mistakes vanishing derivatives ($0, 0, 0, \dots$) for proof that $f$ is identically zero.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [PRES-13 How](PRES_13_MEDIATION_AND_OPERATION_HOW_DOSSIER.md) · **[2D Presentation & Tenets](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [PRES-15 With / And](PRES_15_RELATION_AND_COINCIDENCE_WITH_AND_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
