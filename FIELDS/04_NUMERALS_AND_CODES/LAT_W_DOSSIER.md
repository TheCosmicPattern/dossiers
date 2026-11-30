# `LAT-W` (`w / W`) — Binary Run Scale, Walsh Weight & Thermodynamic Work

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 04 · Numerals & Codes](README.md)** · ← [LAT-G (g/G)](LAT_G_DOSSIER.md) \| [GR-05 (ε/Ε)](GR_05_EPSILON_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`LAT-W`)**: `'W'` (`87`) complements `'('` (`40`) via `0x7F` as a double-`V` enclosure, hosting both electrochemical affinity balance `thermochemical_sign` (`|K| = 244`) and the 6-digit decimal reptend witness `W = 142857` (`7W = 999999`).
- **7-Bit Complement & Parity Geometry**: `0x77` ('w') $\oplus \mathtt{0x7F} = \mathtt{0x08}$ (BS; `119 + 8 = 127`, bit-weights `6 + 1 = 7`) — distinct from carrier exclusion ($E = 220$).
- **Concrete Picture (`LAT-W` on `thermochemical sign`)**: Entropy production `(T_h - T_c)^2 / (T_h*T_c) >= 0` measures irreversible work loss yet is blind to which reservoir is hot (`T_h <-> T_c`), and at zero conductivity `k = 0` or equal rates `fwd = bwd` collapses whole equilibrium families into a shared zero-dissipation nullspace.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`LAT-W`** | Treats `w / W` as an unanchored variable label independent of its ASCII parity seat; records unsigned dissipation magnitude without retaining the sign of heat flow or reaction affinity. | Certifies exact periodic closure in linear-feedback shift registers and detailed-balance equilibrium conditions in chemical reaction networks. |

- **Minimal Executable Witness (`interaction_constitution:thermochemical_sign`, $|K| = 244$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `('thermal', 1, 2, 0)` retains $|H(p)| = 24$ compatible candidates (`6` gauge-indistinguishable peers (`|H(Omega)| = 6`) + **$U = 18$ unresolved aliases**) and leaves **$E = 220$ excluded states** ($U + E = 18 + 220 = 238 = M(x)$), with **$|N(R)| = 5586$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 18$ down to `0` (with an explicit datum anchor pinning surviving internal gauge fibers $|H(\Omega)| \in [1, 14]$) (`python3 methodologies/implicative_math_engine.py --lookup "LAT-W"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('thermal', 1, 2, 0)` | `0` | `-1` | **Reference State** ($x \in H(\Omega; x)$) |
| `('thermal', 1, 3, 0)` | `0` | `-1` | **Gauge-Symmetry Twin** ($y \in H(\Omega; x) \setminus \{x\}$: matches both Obs 1 and Obs 2 — internal gauge nullspace) |
| `('thermal', 1, 1, 0)` | `0` | `0` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('thermal', 1, 2, 1)` | `1/2` | `-1` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('thermal', 1, 2, 2)` | `1` | `-1` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`LAT-W`) |
|---|---|
| **Identifier & Notation** | `LAT-W` (w / W) — **Binary Run Scale, Walsh Weight & Thermodynamic Work** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x77` (`119`, `0b1110111`, 4-bit codeword `0110`) $\leftrightarrow$ `0x08` (`8` = `0x08 (BS)`; `119 + 8 = 127`, bit weight `6 + 1 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:thermochemical_sign` ($\lvert K \rvert = 244$, $\lvert H(p) \rvert \in [1, 24]$, $\lvert H(\Omega) \rvert \in [1, 14]$; anchor `('thermal', 1, 2, 0)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `('thermal', T_h, T_c, k) U ('chemical', fwd, bwd) (\|K\| = 244)` \| **Evaluation**: `O(W) = k*(T_h - T_c)^2 / (T_h*T_c) or (fwd - bwd)*(ln fwd - ln bwd) >= 0 (entropy dissipation)` \| **Difference**: `Symmetric under (T_h, T_c) <-> (T_c, T_h) and zero on equilibrium T_h = T_c or k = 0 (\|H(Omega)\| <= 14)` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Partitions `interaction_constitution:thermochemical_sign` into `193` primary classes ($\lvert H(p)\rvert \in [1, 24]$). Supplied input/control and participating source fields; encode the actual excitation mechanism. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Role-anchored section $s('0') = ('thermal', 1, 2, 0)$ ($q \circ s = \mathrm{id}$ across `193` classes of `interaction_constitution:thermochemical_sign`). |
| **Kernel Residual ($\ker(q; s)$)** | Kernel fiber $x - s(q(x)) \in \ker(q; s)$ ($U \in [0, 18]$ aliases, complementary reading `'-1'`); Electrochemical excitation is one source realization, not a law for all W occurrences. |
| **Annihilator ($C \cdot E = 0$) & Closure** | On the thermal branch of `thermochemical_sign`, the quadratic entropy production $k(T_h - T_c)^2/(T_h T_c)$ selectively annihilates both the exchange $(T_h, T_c) \mapsto (T_c, T_h)$ and all temperature differences at zero coupling $k = 0$ ($\lvert H((\text{'thermal'},1,2,0); p)\rvert = 24$); adjoining Observation 2 resolves directional thermal gradients. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (adjoin Obs 2 to set $U = 0$ + gauge anchor ($\lvert H(\Omega) \rvert \in [1, 14]$); aliases $U=18$, excluded $E=220$, $U+E=238$, forbidden joint pairs $\lvert N(R) \rvert = 5586$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Binary Hamming weight $\mathrm{wt}(n)$, surjective cover multiplicity $W(r,n,k)$, Pascal binomial weights $\binom{r}{w}$ \| **Complementary**: Zero-bit complement count in binary expansion of $n$, excluded cover deficit $W_{\mathrm{not}}(3,n,2)$ \| `python3 methodologies/implicative_math_engine.py --lookup "LAT-W"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Functionality Field & Hamming Right-Scoping**: **[Field 04 · Numerals & Codes](00_NUMERALS_AND_CODES_ATLAS.md)** ($\mathcal{E}_{\mathrm{code}}$ — Positional Carry Towers, `(7,10)` Reptends, `[7,4,3]`/`[8,4,4]` Parity Codes & $GF(q)$; `[7,4,3]`/`[8,4,4]` right-scoping pair `0x19` SIGNAL `Ι` (bits `{0:WHERE, 3:WHO, 4:WHICH}`) $\leftrightarrow$ `0x66` SOURCE `'f'` / `Φ` (bits `{1:WHAT, 2:WHEN, 5:HOW, 6:WHY}`), 7-bit complement shell `PHENOMENON / SIGNAL` (`0x19 = Ι`, shared `[7,3,3]` core) $\leftrightarrow$ `INTENTION / SOURCE` (`'f' = 0x66`, shared `[7,3,3]` core); co-hosted field peers: [`LAT-F`](LAT_F_DOSSIER.md), [`LAT-G`](LAT_G_DOSSIER.md), [`GR-epsilon`](GR_05_EPSILON_DOSSIER.md), [`GR-kappa`](GR_10_KAPPA_DOSSIER.md), [`GR-psi`](GR_23_PSI_DOSSIER.md))
- **Family & Kind**: `W` (`ordinary_case_family`)
- **Glyphs & Codepoints**: `w` (`U+0077` = 119, 7-bit `0x77`), `W` (`U+0057` = 87, 7-bit `0x57`)
- **Case & Bitwise Arithmetic**: `ord('w') - ord('W') = 119 - 87 = 32`, `ord('w') ^ ord('W') = 32` (`0x20`)
- **`[7,4,3]` Parity-Check Decomposition**: `codepoint = 119 = 128*0 + (127 ^ 8)` (`low7 = 0x77 = 0b1110111`, `syndrome = 4`, `codeword = 0x7F`, `coset_leader = 0x08`)
- **7-Bit Mirror Partner (`0x7F ^ low7`)**: `0x7F ^ 0x77 = 0x08` (`8` = `0x08 (BS)`, `0b0001000`, `cw = 0x00`, `syn = 4`, `leader = 0x08`; `119 + 8 = 127`, bit weight `6 + 1 = 7`)
- **Systems Role**: Quantifies Hamming bit weight wt(n), no-zero-column cover multiplicity W(r, n, k), and nonnegative thermochemical entropy production while mirroring opening parenthesis ('W' ^ '(' = 0x7F).
- **Constant & SI Bindings**: None directly bound in the coupled-constant or SI serialization tables.

## 3. Scene Relations, Co-Present Coordinates & Involutions

- **How This Arises Within the Joint System**: In `thermochemical_sign` ($|K|=244$ states: 48 thermal states `(hot, cold, k)` and 196 chemical reaction pairs `(forward, backward)` $\in \{1..14\}^2$), `LAT-W` (Walsh weight & thermodynamic work) captures the irreversible entropy-production byproduct $k(T_h - T_c)^2 / (T_h T_c) \ge 0$ and the reaction affinity $(\mathrm{forward} - \mathrm{backward}, \ln(\mathrm{forward}/\mathrm{backward}))$.
- **Co-Present Coordinates Across the Shared Scene**: Because the thermal dissipation magnitude $k(T_h - T_c)^2 / (T_h T_c)$ is symmetric under $(T_h, T_c) \leftrightarrow (T_c, T_h)$ and vanishes at $k = 0$, its omitted sign `(hot > cold) - (hot < cold)` (Observation 2) stands co-present with [`GR-beta`](../08_PHYSICS/GR_02_BETA_DOSSIER.md) ($\beta = 1/T$), [`GR-kappa`](GR_10_KAPPA_DOSSIER.md) (thermal conductivity $k$), and [`GR-mu`](../03_ARITHMETIC/GR_12_MU_DOSSIER.md) (chemical potential $\mu$). In scale-symmetric run-length Equipoise (`CONCEPTS/EQUIPOISE_DOSSIER.md`), the affine lever $W x_L = M x_0 + C$ satisfies $\Delta = \lfloor \mu x_0 / W \rfloor - \lfloor C / W \rfloor = \lfloor \mu x_L / M \rfloor - \lfloor C / M \rfloor$ across all coprime positive pairs $(W, M)$.
- **Involutions, Complements & Annihilators**:
  - **Indicator & Bit-Flip Complement**: On domain $K$, the indicator functions of compatible horizon $H(x; a)$ and excluded complement $K \setminus H(x; a)$ satisfy $\mathbf{1}(K \setminus H) = \mathbf{1}(K) \oplus \mathbf{1}(H)$, while on $\mathbb{F}_2^7$ the bitwise involution `0x7F ^ 0x77 = 0x08` (`0x08 (BS)`) satisfies `119 + 8 = 127` with bit weight `6 + 1 = 7`.
  - **Bitwise Upper-Mirror & Case-Bit Duality (`LAT-W`)**: Complementing uppercase `'W'` (`0x57` = 87) across the 7-bit wall gives `0x7F ^ ord('W') = 0x28` (`'('`, decimal 40; `87 + 40 = 127`) — opening parenthesis `(` (`0x28`), pairing binary weight `'W'` with left-hand scope opening `'('` opposite `'V' <-> ')'`. Meanwhile, because bit 5 (`0x20` = 32) of `'W'` (`0b1010111`) is `0` (`87 & 32 = 0`), the exact carry decomposition $\mathrm{upper} + 32 = (\mathrm{upper} \oplus 32) + 2(\mathrm{upper} \mathbin{\&} 32)$ has vanishing carry, forcing integer subtraction and bitwise XOR to coincide: `ord('w') - ord('W') = ord('w') ^ ord('W') = 32` (`0x20`).
  - **Selective-Null Matrix ($C \cdot E = 0$)**: On the thermal branch of `thermochemical_sign`, the quadratic entropy production $k(T_h - T_c)^2/(T_h T_c)$ selectively annihilates both the exchange $(T_h, T_c) \mapsto (T_c, T_h)$ and all temperature differences at zero coupling $k = 0$ ($|H((\text{'thermal'},1,2,0); p)| = 24$); adjoining Observation 2 resolves directional thermal gradients.

### Scientific Natures, Case Considerations & Common `LingCode` (`w / W`)

- **Uppercase Scientific & Structural Nature**: Mechanical/thermodynamic work $W$, upright watt $\mathrm{W}$, Lambert $W$ function, Walsh-Hadamard transform $W$, repunit wall $W = b^n - 1$, and `[8,4,4]` overall-parity lift `'W'`.
- **Lowercase Scientific & Local Nature**: Binary Hamming weight $\mathrm{wt}(w)$, word/width parameter $w$, and angular frequency variable $w$.
- **Case-Seam, Typeface & Common `LingCode` Convergence ([Field 07 Atlas](../07_LINGCODE/00_COMMON_LINGCODE_ATLAS.md) · [LingCode Spec](../07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md))**: `'W' ^ '(' = 0x7F` and `'W' ^ 'H' = 0x1F` (`US` unit separator); `'W'` (`111`) represents the 3-axis sum `e + r + s` lifting `[7,4,3]` to `[8,4,4]`.
- **Cross-Field Pullback Placement**: Home macro-field: **[Field 04 · Numerals & Codes](00_NUMERALS_AND_CODES_ATLAS.md)**; equation scene(s): `interaction_constitution:thermochemical_sign` ([Field 08 · Physics](../08_PHYSICS/00_PHYSICS_ATLAS.md)).

## 4. Ambiguity Resolution, Boundary Cases & Scope Limits

- **Distinguishability Partition (`interaction_constitution:thermochemical_sign`, $|K| = 244$)**: Evaluating Observation 1 at anchor `('thermal', 1, 2, 0)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 24 - 6 = 18$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 220$ states ($M(x) = 238$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -196$ across $[-242, -196]$):

$$U(x; a) + E(x; a) = 18 + 220 = 238 = M(x), \qquad \frac{18}{238} + \frac{220}{238} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype V (`max |H(Omega)| > 1`) — Intrinsic Gauge / Symmetry Nullspace Surviving Joint Observation**: At anchor `('thermal', 1, 2, 0)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(6, 18, 12, 208)` (summing to `|K| = 244`) exhibits `U_min = 0 < U_max = 18` (mixed regular/singular rank-drop seam across `K`); `|H(Omega)| in [1, 14]` (surviving internal gauge/symmetry nullspace). Equilibrium loci `fwd = bwd` collapse net reaction rate to zero across `14` temperature/concentration scales (`|H(Omega)| in [1, 14]`), whereas off-equilibrium states satisfy strict dissipation `(fwd - bwd)*ln(fwd/bwd) > 0`. Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`).
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: Neither observation alone determines the other; only their joint intersection $H(x; \{0\}) \cap H(x; \{1\})$ closes ambiguity. Out of `5790` marginal output combinations, only `204` occur on valid states, leaving **`|N(R)| = 5586` impossible joint pairs** (for instance `(0, (0, 0)), (0, (-1, 1))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:thermochemical_sign` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 5586$ inadmissible `(Obs 1, Obs 2)` pairs (`5790 - 204 = 5586`). Minimal cross-boundary interaction requires `5` observation bit(s) ($U \in [0, 18]$) **first**, followed **next** by `4` external reference-pin bit(s) ($\lceil \log_2(14) \rceil = 4$) to select a unique representative inside the surviving symmetry fiber $\lvert H(\Omega)\rvert \in [1, 14]$.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:thermochemical_sign` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:thermochemical_sign`, Observation 1 fiber size reaches `|H(p)| <= 24` (with `U(x; a) = 18` here and `U <= 18` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates observation aliasing (`U = 0`), leaving an intrinsic symmetry/scale fiber `|H(Omega)|` in `[1, 14]` that requires a separate reference/gauge pin to select a single point.
- **Additional Domain Note**: Case-scope guard for `LAT-W` (`'w'` vs. `'W'`): case-insensitive folding merges upper-level operator or matrix symbols (`'W'`) with lower-level scalar parameters (`'w'`), so `'w'` and `'W'` remain distinct tokens unless explicitly quotiented on `interaction_constitution:thermochemical_sign`.
- **Verified Equation Domains**:
  - **`interaction_constitution:thermochemical_sign`** (`|K| = 244`, distinct outputs `|I(p)| x |I(f)| = 193 x 30 = 5790`, `|A(R)| = 204` attained pairs, impossible joint pairs `|N(R)| = 5586`): `|H(p)| in [1, 24]`, `|H(f)| in [1, 18]`, `|H(Omega)| in [1, 14]`, `U in [0, 18]`, `M(x) in [230, 243]`, `D in [-242, -196]`. Anchor `('thermal', 1, 2, 0)` -> Obs 1 = `0`, Obs 2 = `-1` (`|H(p)| = 24`, `E = 220`, `|H(Omega)| = 6`, `U = 18`, `M(x) = 238`, `D = -196`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`LAT-W`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 220` excluded (distinct from 7-bit complement `0x7F ^ 0x77 = 0x08` = `0x08 (BS)`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 18` unresolved (`U in [0, 18]`, `U + E = 238 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 5586$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Obs 2 resolves `U -> 0`, leaving **Internal Gauge Nullspace** $\lvert H(\Omega)\rvert \in [1, 14]$ requiring an external datum pin |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 244 \hookrightarrow K'$; 12-bit vector `0x07C` (`32/4096` closures, key `A2_EVEN_PARITY_INDEX`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`; attribute `A0_SINGLETON_JOINT` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 5. Related Dossiers, Sequence Invariants & Quick Verification

- **Home Functionality Field**: [Field 04 · Numerals & Codes](00_NUMERALS_AND_CODES_ATLAS.md) · [Field of Fields Hub](../README.md)
- **Co-Present Roles in Shared Scenes**: [`GR-omega`](../08_PHYSICS/GR_24_OMEGA_DOSSIER.md) ($\omega/\Omega$, distinct-prime support & terminal precession scale)
- **Companion Operations**: Walsh Transform, Hamming Weight ($\mathrm{wt}$), Modular Wrap ([Operator Symbology Atlas](../../OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md))
- **Primary Integer & Combinatorial Invariants**: Binary Hamming weight $\mathrm{wt}(n)$, surjective cover multiplicity $W(r,n,k)$, Pascal binomial weights $\binom{r}{w}$
- **Complementary & Kernel Invariants**: Zero-bit complement count in binary expansion of $n$, excluded cover deficit $W_{\mathrm{not}}(3,n,2)$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('thermal', 1, 2, 0)` in `interaction_constitution:thermochemical_sign` ($|K| = 244$, $|H(\Omega)| = 6$), Observation 1 matches $|H(p)| = 24$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:thermochemical_sign`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`LAT-W`)**: What observable $O(\text{role}; x)$ and variation law does `LAT-W` evaluate on `interaction_constitution:thermochemical_sign`, and how does its 7-bit mirror `0x7F ^ 0x77` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 24 - 6 = 18$ and $E(x; a) = |K| - |H(p)| = 244 - 24 = 220$, with $18 + 220 = 238 = M(x)$ (`18/238 + 220/238 = 1`). An internal gauge fiber $|H(\Omega)| = 6 > 1$ survives joint observation.
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 5790$ marginal grid combinations, $|A(R)| = 204$ occur, leaving **$|N(R)| = 5586$** impossible joint output pairs.
- **Answer 3**: `LAT-W` evaluates `O(W) = k*(T_h - T_c)^2 / (T_h*T_c) or (fwd - bwd)*(ln fwd - ln bwd) >= 0 (entropy dissipation)` with variation law `Symmetric under (T_h, T_c) <-> (T_c, T_h) and zero on equilibrium T_h = T_c or k = 0 (|H(Omega)| <= 14)`. Its 7-bit ASCII mirror is `0x7F ^ 0x77 = 0x08` (`8` = `0x08 (BS)`, `119 + 8 = 127`, bit weight `6 + 1 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 220`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [LAT-G (g/G)](LAT_G_DOSSIER.md) · **[Field 04 · Numerals & Codes](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [GR-05 (ε/Ε)](GR_05_EPSILON_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
