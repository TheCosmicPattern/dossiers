# `OP-LT` (`<` (`<=`, `<<`, $\langle$)) — Strict Inward Order Comparator <, Prefix Threshold, Left-Shift << & Bra <u|

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Operators & Punctuation](README.md)** · ← [OP-13 //s](OP_13_DOUBLE_SLASH_SCENE_NORM_DOSSIER.md) \| [OP-15 >](OP_15_GT_ORDER_KET_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: Strict Inward Order Comparator `<`, Prefix Threshold $r < m - h$, Bitwise Left-Shift `<<`, Subgroup $\langle g \rangle$ & Bra $\langle u|$

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`OP-LT`)**: `'<'` (`60`) complements `'C'` (`67`) via `0x7F`, establishing strict inward prefix ordering `r < m - h` on `Z/mZ` only after an explicit representative section `s` is chosen (`thermochemical_sign`).
- **7-Bit Complement & Parity Geometry**: `0x3C` ('<') $\oplus \mathtt{0x7F} = \mathtt{0x43}$ ('C'; `60 + 67 = 127`, bit-weights `4 + 3 = 7`) — distinct from carrier exclusion ($E = 220$).
- **Concrete Picture (`OP-LT` on `thermochemical sign`)**: In `thermochemical_sign` (`|K| = 244`), unsigned entropy production `(T_h - T_c)^2 / (T_h*T_c)` merges `T_h < T_c` with `T_h > T_c`; strict `<` isolates the reverse thermal cone `T_h < T_c` and modular prefix `r < m - h` without touching the equilibrium diagonal `x == y`.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Logic · Arithmetic · Description) |
|---|---|---|
| **`OP-LT`** | Collapses ordered pairs `(a, b)` to boolean `[a < b]`, discarding gap `b - a` and merging `a = b` with `a > b`; records unsigned dissipation magnitude without retaining the sign of heat flow or reaction affinity. | Adjoins directional `sgn(T_h - T_c)` and `fwd - bwd` to scalar entropy rate; requires an explicit section lift `s : Z/mZ -> Z` before comparing cyclic modular sequence numbers or wraparound window indices. |

- **Minimal Executable Witness (`interaction_constitution:thermochemical_sign`, $|K| = 244$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `('thermal', 1, 2, 0)` retains $|H(p)| = 24$ compatible candidates (`6` gauge-indistinguishable peers (`|H(Omega)| = 6`) + **$U = 18$ unresolved aliases**) and leaves **$E = 220$ excluded states** ($U + E = 18 + 220 = 238 = M(x)$), with **$|N(R)| = 5586$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 18$ down to `0` (with an explicit datum anchor pinning surviving internal gauge fibers $|H(\Omega)| \in [1, 14]$) (`python3 methodologies/implicative_math_engine.py --lookup "OP-LT"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('thermal', 1, 2, 0)` | `0` | `-1` | **Reference State** ($x \in H(\Omega; x)$) |
| `('thermal', 1, 3, 0)` | `0` | `-1` | **Gauge-Symmetry Twin** ($y \in H(\Omega; x) \setminus \{x\}$: matches both Obs 1 and Obs 2 — internal gauge nullspace) |
| `('thermal', 1, 1, 0)` | `0` | `0` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('thermal', 1, 2, 1)` | `1/2` | `-1` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('thermal', 1, 2, 2)` | `1` | `-1` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`OP-LT`) |
|---|---|
| **Identifier & Notation** | `OP-LT` (`<` (`<=`, `<<`, $\langle$)) — **Strict Inward Order Comparator `<`, Prefix Threshold $r < m - h$, Bitwise Left-Shift `<<`** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x3C` (`60`, `0b0111100`, 4-bit codeword `0110`) $\leftrightarrow$ `0x43` (`67` = `'C'`; `60 + 67 = 127`, bit weight `4 + 3 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:thermochemical_sign` ($\lvert K \rvert = 244$, $\lvert H(p) \rvert \in [1, 24]$, $\lvert H(\Omega) \rvert \in [1, 14]$; anchor `('thermal', 1, 2, 0)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `('thermal', T_h, T_c, k) U ('chemical', fwd, bwd) in thermochemical_sign (\|K\| = 244) & prefix cone {x < y}` \| **Evaluation**: `O(LT; x, y) = [x < y] in {0, 1} (strict inward order T_h < T_c, reverse flux fwd < bwd, & bra <u\|)` \| **Difference**: `'<' (0x3C) ^ 'C' (0x43) == 0x7F; trichotomy [x < y] + [x == y] + [x > y] = 1 separates reverse branch T_h < T_c from equilibrium` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Strict lower-half indicator $q_<(a, b) = [a < b] \in \{\mathrm{False}, \mathrm{True}\}$, prefix slice selector $\{r \in \{0..m-1\} : r < m - h\}$, or dyadic left-shift $x \ll k = 2^k x$. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Unit-gap predecessor section $s(\mathrm{True}) = (0, 1)$ and $s(\mathrm{False}) = (0, 0)$ (or dyadic right-shift section $y \mapsto y \gg k$). |
| **Kernel Residual ($\ker(q; s)$)** | **For order comparison `[a < b]`**: The quantitative gap $b - a > 0$ when $a < b$, and the **two-branch trichotomy complement** $[a = b] \lor [a > b]$ (`=` and `>`) when $a \not< b$. Strict domain guard: order is defined on an integer representative after choosing a section $s : \mathbb{Z}/m\mathbb{Z} \hookrightarrow \mathbb{Z}$, rather than intrinsically on the cyclic ring $\mathbb{Z}/m\mathbb{Z}$. |
| **Annihilator ($C \cdot E = 0$) & Closure** | On any ordered pair $(a, b)$, the boolean comparator $q_<(a, b) = [a < b]$ annihilates magnitude differences $\Delta = b - a \in (0, \infty)$ on the `True` branch, and merges the diagonal $a = b$ (`=`) with the opposite half-space $a > b$ (`>`) on the `False` branch. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (adjoin Obs 2 to set $U = 0$ + gauge anchor ($\lvert H(\Omega) \rvert \in [1, 14]$); aliases $U=18$, excluded $E=220$, $U+E=238$, forbidden joint pairs $\lvert N(R) \rvert = 5586$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Strict-pair triangular counts $\binom{n}{2} = \frac{n(n-1)}{2}$ ($0 \le i < j < n$), dyadic left-shift powers $1 \ll n = 2^n$, strict lower-bound step indicators $[a < b]$ \| **Complementary**: Weak-pair counts $\binom{n}{2} + 1$ adjoining diagonal $i = j$, cyclic residue table $n \bmod k$ (where `<` requires an explicit section lift $s : \mathbb{Z}/k\mathbb{Z} \hookrightarrow \mathbb{Z}$) \| `python3 methodologies/implicative_math_engine.py --lookup "OP-LT"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `<` (`U+003C` = 60 = `0x3C`, 7-bit `0b0111100`, `[7,4,3]` codeword `0x34`, syndrome `4`, leader `0x08`, 7-bit complement `0x7F ^ 0x3C = 0x43` = `'C'`)

### Domain & Projection Structure

- **Full Domain ($K$)**: Ordered pairs $(a, b)$ on a declared totally or partially ordered carrier $K$ (`thermochemical_sign`, $|K|=244$, where `(hot > cold) - (hot < cold)` drives heat-flow sign; the paired reading relation where $r < m - h$ selects the excluded prefix $\sum_{r < m-h} \nu(r)$; and `complement_section(m, B)` where $h < V(m, B; x)$ counts omitted slots below $V(m, B; x)$).
- **Forward Projection ($q : K \twoheadrightarrow I_p$)**: Strict lower-half indicator $q_<(a, b) = [a < b] \in \{\mathrm{False}, \mathrm{True}\}$, prefix slice selector $\{r \in \{0..m-1\} : r < m - h\}$, or dyadic left-shift $x \ll k = 2^k x$.
- **Right-Inverse Section ($s : I_p \hookrightarrow K$)**: Unit-gap predecessor section $s(\mathrm{True}) = (0, 1)$ and $s(\mathrm{False}) = (0, 0)$ (or dyadic right-shift section $y \mapsto y \gg k$).
- **Kernel Residual ($\ker(q; s)$)**: 1. **For order comparison `[a < b]`**: The quantitative gap $b - a > 0$ when $a < b$, and the **two-branch trichotomy complement** $[a = b] \lor [a > b]$ (`=` and `>`) when $a \not< b$. Strict domain guard: order is defined on an integer representative after choosing a section $s : \mathbb{Z}/m\mathbb{Z} \hookrightarrow \mathbb{Z}$, rather than intrinsically on the cyclic ring $\mathbb{Z}/m\mathbb{Z}$. 2. **For left-shift `x << k`**: The $k$ low-order zero bits injected at the right and any high-order bits truncated by a fixed word width $w$.

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

`<` acts as an exact prefix and byproduct boundary selector: 
  1. **Selecting the Excluded Prefix in Signed Profiles**: In $D(h) = \sum_{r \ge m-h} \nu(r) - \sum_{r < m-h} \nu(r)$, the strict inequality $r < m - h$ carves out the prefix `nu[:m-h]` whose subtraction from `nu[m-h:]` defines the signed balance $D(h)$. 
  2. **Counting Omitted Slots Below an Attained Floor Value (`complement_section`)**: In $V(m, B; x) = x + \beta(m, B; x)$, the positional shift $\beta(m, B; x)$ is defined by the strict `<` filter:

     $$\beta(m, B; x) = \sum_{h \in H(m, B)} [h < V(m, B; x)] = \left\lfloor \frac{(B - m)x}{m} \right\rfloor.$$

     Every omitted slot $h$ satisfying $h < V(m, B; x)$ shifts the $x$-th attained slot upward by $+1$.
  3. **Dyadic Wall Generation (`1 << width`)**: In `sigma` and `Eta_unit`, left-shifting `1 << width` generates $2^w$, whose predecessor `(1 << width) - 1` is the all-ones bitmask complement boundary.

### Co-Present Coordinates Across the Shared Scene

Because `[a < b]` is asymmetric and irreflexive ($a \not< a$), its negation $\neg(a < b) \iff (a \ge b)$ splits into the exact union of its two sibling comparators in the trichotomy triad: `=` ([`OP-EQUAL`](OP_17_EQUAL_EQUIPOISE_KERNEL_DOSSIER.md), $[a = b]$) and `>` ([`OP-GT`](OP_15_GT_ORDER_KET_DOSSIER.md), $[a > b]$). In `thermochemical_sign` ($|K|=244$), combining `(hot > cold)` and `(hot < cold)` as `(hot > cold) - (hot < cold)` (`further_reading`) resolves the heat-flow direction that the symmetric quadratic entropy production $k(T_h - T_c)^2/(T_h T_c)$ (`primary_reading`) collapses.

### Involutions, Complements & Annihilators

**The Consecutive Trichotomy 7-Bit Complement Triad (`< = >` $\leftrightarrow$ `C B A`)**: In 7-bit ASCII, `'<'` (`0x3C` = `60` = `0b0111100`), `'='` (`0x3D` = `61` = `0b0111101`), and `'>'` (`0x3E` = `62` = `0b0111110`) occupy three consecutive codes immediately below `'?'` (`0x3F = 63`). Under the 7-bit bitwise complement `0x7F ^ c`, they map in exact reverse order onto **`'C'` (`0x43 = 67`), `'B'` (`0x42 = 66`), and `'A'` (`0x41 = 65`)**:

$$\mathtt{'<'} \oplus \mathtt{'C'} = \mathtt{0x3C} \oplus \mathtt{0x43} = \mathtt{0x7F} \;(60 + 67 = 127),$$

$$\mathtt{'='} \oplus \mathtt{'B'} = \mathtt{0x3D} \oplus \mathtt{0x42} = \mathtt{0x7F} \;(61 + 66 = 127),$$

$$\mathtt{'>'} \oplus \mathtt{'A'} = \mathtt{0x3E} \oplus \mathtt{0x41} = \mathtt{0x7F} \;(62 + 65 = 127).$$

Furthermore, `'<'` (`0x3C`) and `'>'` (`0x3E`) differ by the single bit-1 flip `0x3C ^ 0x3E = 0x02`, and on every distinct pair $a \ne b$, $[a < b] \oplus [a > b] = 1$.

## 4. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:thermochemical_sign`, $|K| = 244$)**: Evaluating Observation 1 at anchor `('thermal', 1, 2, 0)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 24 - 6 = 18$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 220$ states ($M(x) = 238$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -196$ across $[-242, -196]$):

$$U(x; a) + E(x; a) = 18 + 220 = 238 = M(x), \qquad \frac{18}{238} + \frac{220}{238} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype V (`max |H(Omega)| > 1`) — Intrinsic Gauge / Symmetry Nullspace Surviving Joint Observation**: At anchor `('thermal', 1, 2, 0)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(6, 18, 12, 208)` (summing to `|K| = 244`) exhibits `U_min = 0 < U_max = 18` (mixed regular/singular rank-drop seam across `K`); `|H(Omega)| in [1, 14]` (surviving internal gauge/symmetry nullspace). Equilibrium loci `fwd = bwd` collapse net reaction rate to zero across `14` temperature/concentration scales (`|H(Omega)| in [1, 14]`), whereas off-equilibrium states satisfy strict dissipation `(fwd - bwd)*ln(fwd/bwd) > 0`. Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`).
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: Neither observation alone determines the other; only their joint intersection $H(x; \{0\}) \cap H(x; \{1\})$ closes ambiguity. Out of `5790` marginal output combinations, only `204` occur on valid states, leaving **`|N(R)| = 5586` impossible joint pairs** (for instance `(0, (0, 0)), (0, (-1, 1))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:thermochemical_sign` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 5586$ inadmissible `(Obs 1, Obs 2)` pairs (`5790 - 204 = 5586`). Minimal cross-boundary interaction requires `5` observation bit(s) ($U \in [0, 18]$) **first**, followed **next** by `4` external reference-pin bit(s) ($\lceil \log_2(14) \rceil = 4$) to select a unique representative inside the surviving symmetry fiber $\lvert H(\Omega)\rvert \in [1, 14]$.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:thermochemical_sign` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:thermochemical_sign`, Observation 1 fiber size reaches `|H(p)| <= 24` (with `U(x; a) = 18` here and `U <= 18` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates observation aliasing (`U = 0`), leaving an intrinsic symmetry/scale fiber `|H(Omega)|` in `[1, 14]` that requires a separate reference/gauge pin to select a single point.
- **Verified Equation Domains**:
  - **`interaction_constitution:thermochemical_sign`** (`|K| = 244`, attained output pairs `|A(R)| = 204`, `unique_occurrence_by_state = False`, marginal grid `|U(R)| = 193 x 30 = 5790`, **impossible joint pairs `|N(R)| = 5586`**): `|H(p)| in [1, 24]`, `|H(f)| in [1, 18]`, `|H(Omega)| in [1, 14]`, aliases `U in [0, 18]`, span `M in [230, 243]`, contrast `D in [-242, -196]`. Anchor `('thermal', 1, 2, 0)` -> `Obs 1 = 0`, `Obs 2 = -1` (`|H(p)|=24`, `E=220`, `|H(Omega)|=6`, `U=18`, `M=238`, `D=-196`).
  - **`interaction_constitution:alphabet_encoding_return`** (`|K| = 117`, attained output pairs `|A(R)| = 117`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 67 x 117 = 7839`, **impossible joint pairs `|N(R)| = 7722`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [116, 116]`, contrast `D in [-115, -113]`. Anchor `('C', 67)` -> `Obs 1 = ('case-family', 'Latin', 'C')`, `Obs 2 = (('LAT-C', 'Light Speed, Capacitance, Carry & Container Closure'), ('Latin', 'upper', 'C'), ('discrete-codepoint', 67))` (`|H(p)|=2`, `E=115`, `|H(Omega)|=1`, `U=1`, `M=116`, `D=-113`).
  - **`magnetic:section_independent_calibration`** (`|K| = 32`, attained output pairs `|A(R)| = 32`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 16 x 32 = 512`, **impossible joint pairs `|N(R)| = 480`**): `|H(p)| in [2, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [1, 1]`, span `M in [31, 31]`, contrast `D in [-28, -28]`. Anchor `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` -> `Obs 1 = (2, -10/3, -4/3, -2, -4, 0, 21)`, `Obs 2 = ((1, -5/2, -1, -1, -2, 0, 21/2), (1, -5/6, -1/3, -1, -2, 0, 21/2))` (`|H(p)|=2`, `E=30`, `|H(Omega)|=1`, `U=1`, `M=31`, `D=-28`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`OP-LT`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 220` excluded (distinct from 7-bit complement `0x7F ^ 0x3C = 0x43` = `'C'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 18` unresolved (`U in [0, 18]`, `U + E = 238 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 5586$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Obs 2 resolves `U -> 0`, leaving **Internal Gauge Nullspace** $\lvert H(\Omega)\rvert \in [1, 14]$ requiring an external datum pin |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 244 \hookrightarrow K'$; 12-bit vector `0x47E` (`128/4096` closures, key `A1_PRINTABLE_MIRROR`, `A2_EVEN_PARITY_INDEX`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A10_MULTI_SCENE_ROLE`; attribute `A0_SINGLETON_JOINT` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 5. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md`](00_OPERATOR_SYMBOLOGY_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: order comparison (`<, <=, >, >=`), balanced modular representative, ordered section lift, bitwise left shift (`<<`)
- **Typed Greek Operations**: `beta` (`beta_{m,B}(x) = #{h in H(m, B) : h < V(m, B; x)}`), `sigma` (`(1 << w) - 1`), `psi` (`(x << 1) | b`), `omega` (`p * p <= remaining` in `prime_support(n)`)
- **Latin & Companion Roles**: [`LAT-C`](../FIELDS/08_PHYSICS/LAT_C_DOSSIER.md) (Exact 7-bit complement `'<' ^ 'C' = 0x7F`), [`LAT-B`](../FIELDS/02_LOGIC_AND_COMPOSITION/LAT_B_DOSSIER.md) ($\beta(m, B)$ strict lower-bound count), [`LAT-W`](../FIELDS/04_NUMERALS_AND_CODES/LAT_W_DOSSIER.md) (`hot < cold` thermal sign)
- **Verified Equation Domains**: `interaction_constitution:thermochemical_sign`, `interaction_constitution:alphabet_encoding_return`, `magnetic:section_independent_calibration`
- **Primary Integer & Combinatorial Invariants**: Strict-pair triangular counts $\binom{n}{2} = \frac{n(n-1)}{2}$ ($0 \le i < j < n$), dyadic left-shift powers $1 \ll n = 2^n$, strict lower-bound step indicators $[a < b]$
- **Complementary & Kernel Invariants**: Weak-pair counts $\binom{n}{2} + 1$ adjoining diagonal $i = j$, cyclic residue table $n \bmod k$ (where `<` requires an explicit section lift $s : \mathbb{Z}/k\mathbb{Z} \hookrightarrow \mathbb{Z}$)

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('thermal', 1, 2, 0)` in `interaction_constitution:thermochemical_sign` ($|K| = 244$, $|H(\Omega)| = 6$), Observation 1 matches $|H(p)| = 24$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:thermochemical_sign`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`OP-LT`)**: What observable $O(\text{role}; x)$ and variation law does `OP-LT` evaluate on `interaction_constitution:thermochemical_sign`, and how does its 7-bit mirror `0x7F ^ 0x3C` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 24 - 6 = 18$ and $E(x; a) = |K| - |H(p)| = 244 - 24 = 220$, with $18 + 220 = 238 = M(x)$ (`18/238 + 220/238 = 1`). An internal gauge fiber $|H(\Omega)| = 6 > 1$ survives joint observation.
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 5790$ marginal grid combinations, $|A(R)| = 204$ occur, leaving **$|N(R)| = 5586$** impossible joint output pairs.
- **Answer 3**: `OP-LT` evaluates `O(LT; x, y) = [x < y] in {0, 1} (strict inward order T_h < T_c, reverse flux fwd < bwd, & bra <u|)` with variation law `'<' (0x3C) ^ 'C' (0x43) == 0x7F; trichotomy [x < y] + [x == y] + [x > y] = 1 separates reverse branch T_h < T_c from equilibrium`. Its 7-bit ASCII mirror is `0x7F ^ 0x3C = 0x43` (`67` = `'C'`, `60 + 67 = 127`, bit weight `4 + 3 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 220`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [OP-13 //s](OP_13_DOUBLE_SLASH_SCENE_NORM_DOSSIER.md) · **[Operators & Punctuation](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [OP-15 >](OP_15_GT_ORDER_KET_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
