# `LAT-F` (`f / F`) — Port Flow, Floor Fiber & Fourier Transform

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 04 · Numerals & Codes](README.md)** · ← [Field 04 Atlas](00_NUMERALS_AND_CODES_ATLAS.md) \| [LAT-G (g/G)](LAT_G_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`LAT-F`)**: Hexadecimal ceiling `'F'` (ASCII `0x46`, hex value `15`) maps under 7-bit complement `0x7F` directly onto decimal ceiling `'9'` (`0x39`), while nonlinear transport stage `F` in `port_dual_transport` shows that output port readings leave interior `F`-branch choice unresolved.
- **7-Bit Complement & Parity Geometry**: `0x66` ('f') $\oplus \mathtt{0x7F} = \mathtt{0x19}$ (EM; `102 + 25 = 127`, bit-weights `4 + 3 = 7`) — distinct from carrier exclusion ($E = 48$).
- **Concrete Picture (`LAT-F` on `port dual transport`)**: Across an ideal gearbox or transformer of ratio `s in {1, 2, 3}`, shaft power `P = e * f = (e/s)*(s*f)` stays invariant while flow `s*f` and effort `e/s` trade reciprocally — and at `(e, f) = (0, 0)`, all 3 ratios `s` form an intrinsic gauge fiber `|H(Omega)| = 3`.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`LAT-F`** | Treats `f / F` as an unanchored variable label independent of its ASCII parity seat; records scalar port power `e * f` alone without separating reciprocal impedance scaling `(e/s, s*f)`. | Propagates intermediate stage differentials `Delta(G o F)` across composed nonlinear maps and physical two-port networks where terminal outputs underdetermine interior branches. |

- **Minimal Executable Witness (`interaction_constitution:port_dual_transport`, $|K| = 75$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `(-2, 0, 1)` retains $|H(p)| = 27$ compatible candidates (`1` reference state + **$U = 26$ unresolved aliases**) and leaves **$E = 48$ excluded states** ($U + E = 26 + 48 = 74 = M(x)$), with **$|N(R)| = 390$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 26$ down to `0` (with an explicit datum anchor pinning surviving internal gauge fibers $|H(\Omega)| \in [1, 3]$) (`python3 methodologies/implicative_math_engine.py --lookup "LAT-F"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `(-2, 0, 1)` | `0` | `(-2, 0)` | **Reference State** ($x \in H(\Omega; x)$) |
| `(-2, 0, 2)` | `0` | `(-1, 0)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `(-2, -2, 1)` | `4` | `(-2, -2)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `(-2, -1, 1)` | `2` | `(-2, -1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`LAT-F`) |
|---|---|
| **Identifier & Notation** | `LAT-F` (f / F) — **Port Flow, Floor Fiber & Fourier Transform** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x66` (`102`, `0b1100110`, 4-bit codeword `0101`) $\leftrightarrow$ `0x19` (`25` = `0x19 (EM)`; `102 + 25 = 127`, bit weight `4 + 3 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:port_dual_transport` ($\lvert K \rvert = 75$, $\lvert H(p) \rvert \in [6, 27]$, $\lvert H(\Omega) \rvert \in [1, 3]$; anchor `(-2, 0, 1)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(e, f, s) in {-2..2}^2 x {1, 2, 3} (\|K\| = 75)` \| **Evaluation**: `O(F; e, f, s) = e * f (scale-invariant port power product, paired with flow s*f)` \| **Difference**: `Delta(e*f) = e*df + f*de + de*df (vanishing under ideal transformer scaling e -> e/s, f -> s*f)` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:port_dual_transport` into `7` primary classes ($\lvert H(p)\rvert \in [6, 27]$). A port flow paired with its dual effort; their pairing is supplied power. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s('0') = (-2, 0, 1)$ ($q \circ s = \mathrm{id}$ across `7` classes of `interaction_constitution:port_dual_transport`). |
| **Kernel Residual ($\ker(q; s)$)** | Kernel fiber $x - s(q(x)) \in \ker(q; s)$ ($U \in [5, 26]$ aliases, complementary reading `(-2, 0)`); Heat, charge, mass and volume flows have different units and constitutive laws. |
| **Annihilator ($C \cdot E = 0$) & Closure** | In logarithmic linearized port coordinates $(\delta \ln\lvert e\rvert, \delta \ln\lvert f\rvert, \delta \ln s)^T$, the power product $\delta \ln\lvert e f\rvert$ applies $C_{\mathrm{LAT\text{-}F}} = \begin{pmatrix} 1 & 1 & 0 \end{pmatrix}$, annihilating both the scale gauge $e_s = (0,0,1)^T$ and the reciprocal impedance trade $(1, -1, 0)^T$ ($C B = 0$). \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$ + gauge anchor ($\lvert H(\Omega) \rvert \in [1, 3]$); aliases $U=26$, excluded $E=48$, $U+E=74$, forbidden joint pairs $\lvert N(R) \rvert = 390$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Fibonacci recurrence $F_{n} = F_{n-1} + F_{n-2}$, ambient binary matrix count $F(r,n,1) = 2^{rn}$, floor quotient $\lfloor n/k \rfloor$ \| **Complementary**: No-zero-column binary cover count $W(r,n,1) = (2^r-1)^n$ carved by empty-column inclusion-exclusion \| `python3 methodologies/implicative_math_engine.py --lookup "LAT-F"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 04 · Numerals & Codes](00_NUMERALS_AND_CODES_ATLAS.md)** ($\mathcal{E}_{\mathrm{code}}$ — Positional Carry Towers, `(7,10)` Reptends, `[7,4,3]`/`[8,4,4]` Parity Codes & $GF(q)$; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x19` SIGNAL `Ι` (bits `{0:WHERE, 3:WHO, 4:WHICH}`) $\leftrightarrow$ `0x66` SOURCE `'f'` / `Φ` (bits `{1:WHAT, 2:WHEN, 5:HOW, 6:WHY}`), 7-bit complement shell `PHENOMENON / SIGNAL` (`0x19 = Ι`, shared `[7,3,3]` core) $\leftrightarrow$ `INTENTION / SOURCE` (`'f' = 0x66`, shared `[7,3,3]` core); co-hosted field peers: [`LAT-G`](LAT_G_DOSSIER.md), [`LAT-W`](LAT_W_DOSSIER.md), [`GR-epsilon`](GR_05_EPSILON_DOSSIER.md), [`GR-kappa`](GR_10_KAPPA_DOSSIER.md), [`GR-psi`](GR_23_PSI_DOSSIER.md))
- **Family & Kind**: `F` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `f` (`U+0066` = 102, 7-bit `0x66`), `F` (`U+0046` = 70, 7-bit `0x46`)
- **Case & Bitwise Arithmetic**: `ord('f') - ord('F') = 102 - 70 = 32`, `ord('f') ^ ord('F') = 32` (`0x20`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 102 = 128*0 + (102 ^ 0)` (`low7 = 0x66 = 0b1100110`, `syndrome = 0`, `codeword = 0x66`, `coset_leader = 0x00`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x66 = 0x19` (`25` = `0x19 (EM)`, `0b0011001`, `cw = 0x19`, `syn = 0`, `leader = 0x00`; `102 + 25 = 127`, bit weight `4 + 3 = 7`)
- **Systems Role**: Pairs generalized flow f with effort e in scale-invariant port power P = e f while indexing floor-quotient fibers, ambient binary matrix covers, and terminal hexadecimal digit 15 ('F' ^ '9' = 0x7F).
- **Constant & SI Bindings**: Coupled-constant slots: `none`; Physical constant serializations: `G_F=1.1663787e-5 GeV^-2 (est)`.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: In `port_dual_transport` ($|K|=75$ triples $(e, f, s) \in \{-2..2\}^2 \times \{1,2,3\}$), the invariant power pairing $P = e \cdot f$ (Observation 1) arises from the exact cancellation of the transformer scaling factor $s^{-1} \cdot s = 1$ between scaled effort $e/s$ and scaled flow $s f$.
- **Co-Present Coordinates Across the Shared Scene**: The discarded transformer ratio $(e/s, s f)$ (Observation 2) enables [`LAT-P`](../03_ARITHMETIC/LAT_P_DOSSIER.md) (scaled effort $e/s$), [`LAT-V`](../05_NOTATION/LAT_V_DOSSIER.md) (differential potential), [`GR-iota`](../02_LOGIC_AND_COMPOSITION/GR_09_IOTA_DOSSIER.md) (fiber inclusion), and [`GR-tau`](../03_ARITHMETIC/GR_19_TAU_DOSSIER.md) (transit scale).
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x66 = 0x19` (`0x19 (EM)`) satisfies `102 + 25 = 127` with bit weight `4 + 3 = 7`.
  - **Bitwise Upper-Mirror & Case-Bit Duality (`LAT-F`)**: Complementing uppercase `'F'` (`0x46` = 70) across the 7-bit wall gives `0x7F ^ ord('F') = 0x39` (`'9'`, decimal 57; `70 + 57 = 127`) — highest decimal digit `9` (`0x39`), pairing terminal hexadecimal digit `'F' = 15` with `'9'` at the start of the `F..O <-> 9..0` reverse-digit run. Meanwhile, because bit 5 (`0x20` = 32) of `'F'` (`0b1000110`) is `0` (`70 & 32 = 0`), the exact carry decomposition $\mathrm{upper} + 32 = (\mathrm{upper} \oplus 32) + 2(\mathrm{upper} \mathbin{\&} 32)$ has vanishing carry, forcing integer subtraction and bitwise XOR to coincide: `ord('f') - ord('F') = ord('f') ^ ord('F') = 32` (`0x20`).
  - **Selective-Null Matrix ($C \cdot E = 0$)**: In logarithmic linearized port coordinates $(\delta \ln|e|, \delta \ln|f|, \delta \ln s)^T$, the power product $\delta \ln|e f|$ applies $C_{\mathrm{LAT\text{-}F}} = \begin{pmatrix} 1 & 1 & 0 \end{pmatrix}$, annihilating both the scale gauge $e_s = (0,0,1)^T$ and the reciprocal impedance trade $(1, -1, 0)^T$ ($C B = 0$).

### Scientific Natures, Case Considerations & Common `LingCode` (`f / F`)

- **Uppercase Scientific & Structural Nature**: Mechanical/Lorentz force $\mathbf{F}$, Helmholtz free energy $F = U - TS$, upright farad $\mathrm{F}$, Faraday constant $F = N_A e$, and cumulative antiderivative $F(t)$.
- **Lowercase Scientific & Local Nature**: Port flow $f$ (dual to effort $e$ in $P = ef$), frequency $f$, Boolean function $f : \mathbb{F}_2^r \to W$, and `[7,4,3]` codeword `'f' = 0x66`.
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](../07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: Case-invariant `[7,4,3]` center `0x66` (`'F'=0x46, s=6` $\leftrightarrow$ `'f'=0x66, s=0`), shared across scripts with Greek `Φ/φ` (`G_U(φ) = 0x46 = 'F'`) and hexadecimal nibble ceiling `0xF = 15`.
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 04 · Numerals & Codes](00_NUMERALS_AND_CODES_ATLAS.md)**; equation scene(s): `interaction_constitution:port_dual_transport` ([Field 08 · Physics](../08_PHYSICS/00_PHYSICS_ATLAS.md)).

## 4. Ambiguity Resolution, Boundary Cases & Scope Limits

- **Distinguishability Partition (`interaction_constitution:port_dual_transport`, $|K| = 75$)**: Evaluating Observation 1 at anchor `(-2, 0, 1)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 27 - 1 = 26$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 48$ states ($M(x) = 74$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -21$ across $[-63, -21]$):

$$U(x; a) + E(x; a) = 26 + 48 = 74 = M(x), \qquad \frac{26}{74} + \frac{48}{74} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype V (`max |H(Omega)| > 1`) — Intrinsic Gauge / Symmetry Nullspace Surviving Joint Observation**: At anchor `(-2, 0, 1)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 26, 0, 48)` (summing to `|K| = 75`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor); `|H(Omega)| in [1, 3]` (surviving internal gauge/symmetry nullspace). Bilinear port power `e * f` hides reciprocal transformer scaling `(e/s)*(s*f)` (`U in [5, 26]`), and at the zero-effort/zero-flow origin `(0, 0, s)` a 3-state turns-ratio gauge (`|H(Omega)| = 3`) survives joint observation. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `455` marginal output combinations, only `65` occur on valid states, leaving **`|N(R)| = 390` impossible joint pairs** (for instance `(0, (-2, -2)), (0, (-1, -4))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:port_dual_transport` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 390$ inadmissible `(Obs 1, Obs 2)` pairs (`455 - 65 = 390`). Minimal cross-boundary interaction requires `5` observation bit(s) ($U \in [5, 26]$) **first**, followed **next** by `2` external reference-pin bit(s) ($\lceil \log_2(3) \rceil = 2$) to select a unique representative inside the surviving symmetry fiber $\lvert H(\Omega)\rvert \in [1, 3]$.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:port_dual_transport` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:port_dual_transport`, Observation 1 fiber size reaches `|H(p)| <= 27` (with `U(x; a) = 26` here and `U <= 26` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates observation aliasing (`U = 0`), leaving an intrinsic symmetry/scale fiber `|H(Omega)|` in `[1, 3]` that requires a separate reference/gauge pin to select a single point.
- **Additional Domain Note**: Case-scope guard for `LAT-F` (`'f'` vs. `'F'`): case-insensitive folding merges upper-level operator or matrix symbols (`'F'`) with lower-level scalar parameters (`'f'`), so `'f'` and `'F'` remain distinct tokens unless explicitly quotiented on `interaction_constitution:port_dual_transport`.
- **Verified Equation Domains**:
  - **`interaction_constitution:port_dual_transport`** (`|K| = 75`, distinct outputs `|I(p)| x |I(f)| = 7 x 65 = 455`, `|A(R)| = 65` attained pairs, impossible joint pairs `|N(R)| = 390`): `|H(p)| in [6, 27]`, `|H(f)| in [1, 3]`, `|H(Omega)| in [1, 3]`, `U in [5, 26]`, `M(x) in [72, 74]`, `D in [-63, -21]`. Anchor `(-2, 0, 1)` -> Obs 1 = `0`, Obs 2 = `(-2, 0)` (`|H(p)| = 27`, `E = 48`, `|H(Omega)| = 1`, `U = 26`, `M(x) = 74`, `D = -21`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`LAT-F`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 48` excluded (distinct from 7-bit complement `0x7F ^ 0x66 = 0x19` = `0x19 (EM)`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 26` unresolved (`U in [5, 26]`, `U + E = 74 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 390$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Obs 2 resolves `U -> 0`, leaving **Internal Gauge Nullspace** $\lvert H(\Omega)\rvert \in [1, 3]$ requiring an external datum pin |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 75 \hookrightarrow K'$; 12-bit vector `0xB78` (`128/4096` closures, key `A3_INTERIOR_SLOT`, `A8_OBS2_DETERMINES_OBS1`, `A9_CODEWORD_743_UNION`, `A11_STAIRCASE_OR_SLICE_INVARIANT`; attribute `A0_SINGLETON_JOINT` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 5. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 04 · Numerals & Codes](00_NUMERALS_AND_CODES_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`GR-phi`](../08_PHYSICS/GR_21_PHI_DOSSIER.md) ($\phi/\Phi$, potential & magnetic flux) and archaic digamma ancestry
- **Companion Operations**: Floor Quotient, Fiber Projection, Fourier Transform ([`/`](../../OPERATORS/OP_05_SLASH_DIV_QUOTIENT_DOSSIER.md), [Operator Symbology Atlas](../../OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))
- **Primary Integer & Combinatorial Invariants**: Fibonacci recurrence $F_{n} = F_{n-1} + F_{n-2}$, ambient binary matrix count $F(r,n,1) = 2^{rn}$, floor quotient $\lfloor n/k \rfloor$
- **Complementary & Kernel Invariants**: No-zero-column binary cover count $W(r,n,1) = (2^r-1)^n$ carved by empty-column inclusion-exclusion

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `(-2, 0, 1)` in `interaction_constitution:port_dual_transport` ($|K| = 75$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 27$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:port_dual_transport`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`LAT-F`)**: What observable $O(\text{role}; x)$ and variation law does `LAT-F` evaluate on `interaction_constitution:port_dual_transport`, and how does its 7-bit mirror `0x7F ^ 0x66` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 27 - 1 = 26$ and $E(x; a) = |K| - |H(p)| = 75 - 27 = 48$, with $26 + 48 = 74 = M(x)$ (`26/74 + 48/74 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 455$ marginal grid combinations, $|A(R)| = 65$ occur, leaving **$|N(R)| = 390$** impossible joint output pairs.
- **Answer 3**: `LAT-F` evaluates `O(F; e, f, s) = e * f (scale-invariant port power product, paired with flow s*f)` with variation law `Delta(e*f) = e*df + f*de + de*df (vanishing under ideal transformer scaling e -> e/s, f -> s*f)`. Its 7-bit ASCII mirror is `0x7F ^ 0x66 = 0x19` (`25` = `0x19 (EM)`, `102 + 25 = 127`, bit weight `4 + 3 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 48`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Field 04 Atlas](00_NUMERALS_AND_CODES_ATLAS.md) · **[Field 04 · Numerals & Codes](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [LAT-G (g/G)](LAT_G_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
