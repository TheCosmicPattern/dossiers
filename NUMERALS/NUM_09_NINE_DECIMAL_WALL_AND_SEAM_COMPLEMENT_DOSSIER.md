# Numeral `DIGIT-9` (`9`) — Third (7,10) Gap Selector, Decimal Wall C9(x) = 9 - x, Reptend Seam 999999 & H_16 Col 8

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Numerals & Radix](README.md)** · ← [Digit 8](NUM_08_EIGHT_EXTENDED_PARITY_CUBE_AND_TOP_ATTAINED_DOSSIER.md) \| [Hex 0..F / G](NUM_10_HEX_AND_16_PLACE_DISPLAY_BRIDGE_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: Numeral `9` — Third `(7,10)` Gap Selector `9` (Cut `1`), Decimal Wall $C_9(x) = 9 - x$, Reptend Seam $999999 = 10^6 - 1$ & First Residual Column $H_{16}$ Col 8

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`DIGIT-9`)**: ASCII `'9'` (`0x39`) complements hex ceiling `'F'` (`70`) via `0x7F`, closing `{3,6,9}` at cut `1`, defining 9's-complement `C9(x) = 9 - x` and seam `999999 = 7*142857`, and entering as `9 = 3^2`, the **first composite** requiring a dedicated residual row in unimodular `H_{16}` (`regular_lift_counterexample`).
- **Misunderstanding Addressed**: People routinely assume binary bits plus prime valuations `p = 2, 3, 5, 7, 11, 13` suffice for unimodular (`|det| = 1`) integer inversion on `0..15`, or assume `x mod 9` preserves wrap carry `c_0` at `999999`.
- **Space Bridged**: Bridges `9 = 3^2` as the first residual row (`row 10`) in `H_{16}`, decimal nine's-complement `C_9(x) = 9 - x` (`'9' ^ 'F' = 0x7F`), and `regular_lift_counterexample` (`|K| = 9`, `U = 1 -> 0`).
- **7-Bit Complement & Parity Geometry**: `0x39` ('9') $\oplus \mathtt{0x7F} = \mathtt{0x46}$ ('F'; `57 + 70 = 127`, bit-weights `4 + 3 = 7`) — distinct from carrier exclusion ($E = 7$).
- **Concrete Picture (`DIGIT-9` on `regular lift counterexample`)**: Decimal ceiling `'9'` (`0x39`) pairs under 7-bit complement `0x7F` directly with hexadecimal ceiling `'F'` (`0x46`), while cyclic reptend `142857` splits into half-period complements `142 + 857 = 999` against the all-nines wall `10^3 - 1`.
  - **Reason:** Adjoining explicit indicator rows starting at `9 = 3^2` breaks the linear dependency across `{1, 2, 3, 6, 8, 9}` so `H_{16}` stays unimodular (`|det| = 1`), and retaining `c_0` distinguishes `999999` from `0`.
  - **Failing Twin:** Omitting row `9` from `H_{16}` makes `integer_h_prime_matrix()` non-unimodular, and reducing `999999 mod 999999` without wrap carry `c_0` collapses the 6-digit seam onto `0`.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Arithmetic · Logic · Description) |
|---|---|---|
| **`DIGIT-9`** | Treats numeral `9` as an unindexed base-10 scalar literal independent of its binary carry/parity seat; extrapolates from local smooth derivatives across a flat singular locus where rank drops. | Adjoins `sgn(t)` off-origin and flags the `t=0` `'all-real'` seam (`U -> 0`); exhibits at `9 = 3^2` why prime-power composites are linearly independent of single-prime indicators and require explicit rows for unimodular (`\|det\| = 1`) inversion. |

- **Minimal Executable Witness (`interaction_constitution:regular_lift_counterexample`, $|K| = 9$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `('lift', -4)` retains $|H(p)| = 2$ compatible candidates (`1` reference state + **$U = 1$ unresolved aliases**) and leaves **$E = 7$ excluded states** ($U + E = 1 + 7 = 8 = M(x)$), with **$|N(R)| = 6$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 1$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "DIGIT-9"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('lift', -4)` | `('exp', -1/16)` | `('unique', -1)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('lift', 4)` | `('exp', -1/16)` | `('unique', 1)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('lift', -3)` | `('exp', -1/9)` | `('unique', -1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('lift', -2)` | `('exp', -1/4)` | `('unique', -1)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`DIGIT-9`) |
|---|---|
| **Identifier & Notation** | `DIGIT-9` (`9`) — **Third `(7,10)` Gap Selector `9` (Cut `1`), Decimal Wall $C_9(x) = 9 - x$** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x39` (`57`, `0b0111001`, 4-bit codeword `1001`) $\leftrightarrow$ `0x46` (`70` = `'F'`; `57 + 70 = 127`, bit weight `4 + 3 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:regular_lift_counterexample` ($\lvert K \rvert = 9$, $\lvert H(p) \rvert \in [1, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('lift', -4)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `t in {-4..4} (\|K\| = 9) & decimal wall b - 1 = 9 in 999999 = 7 * 142857` \| **Evaluation**: `O(9) = 9-state singular lift carrier & decimal nine's-complement wall 9 - d` \| **Difference**: `'9' (0x39) ^ 'F' (0x46) == 0x7F (decimal ceiling '9' mirrors hexadecimal ceiling 'F')` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Casting out nines $x \bmod 9$, nine's-complement $C_9(x) = 9 - x$, and $i \cdot \lambda(i) = i^2 + i^4$. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Canonical digit $0 \le a < 9$ modulo `9`, retaining `9` and `999999` via wrap carry $c_0$. |
| **Kernel Residual ($\ker(q; s)$)** | Modulo-9 / modulo-999999 projection folds seam `999999` onto `0` unless wrap carry $c_0$ is retained. |
| **Annihilator ($C \cdot E = 0$) & Closure** | Digital-root reduction $x \bmod 9$ annihilates all place-value shifts $a_j(10^j - 1)$ since $9 \mid (10^j - 1)$. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (adjoin Obs 2 to set $U = 0$; aliases $U=1$, excluded $E=7$, $U+E=8$, forbidden joint pairs $\lvert N(R) \rvert = 6$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Modulo-9 digital root $1 + ((n - 1) \bmod 9)$, nonary powers $9^n$, base-10 Mersenne seams $10^n - 1$ \| **Complementary**: Unreduced base-10 digit sum $\sum_j d_j(n)$, integers not divisible by `9` ($n \bmod 9 \ne 0$) \| `python3 methodologies/implicative_math_engine.py --lookup "DIGIT-9"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

### Numeral Identity, Nine's-Complement & Constant Census

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `9` (`U+0039` = 57 = `0x39`, 7-bit `0b0111001`, `[7,4,3]` `cw=0x19, syn=6, lead=0x20`, 7-bit complement `0x7F ^ 0x39 = 0x46` = `'F'`)
- **Nine's-Complement ($C_9(d) = 9 - d$) & `(7, 10)` Status**: Under nine's-complement $C_9(x) = 9 - x$, `9` pairs with `0` (`9 + 0 = 9`), forming the second $-1$-eigenvector difference `(0 - 9)` in the $C_9$ eigenbasis, where `0` lies in $V$ (attained) and `9` lies in $!V = \{3, 6, 9\}$ (omitted).
- **Physical Constant Character Census (`numeral_character_rows()`, 165 total)**: Appears **11 times** across `numeral_character_rows()`, including two `'9'`s in `'Delta_nu_Cs = 9192631770'` (indices 0 and 2), **three `'9'`s in `'c = 299792458'`** (indices 1, 2, 4), leading digit `'9'` of `'m_e = 9.1093837139e-31'` (three `'9'`s), and `-9*zeta` in Coupled Constant Law 0.

### Five-Axis Scaling Profile (Scale, Phase, Gap Space, Carry Time & Unimodular Matrix)

- **Nine's-Complement & Reptend-Seam Scaling ($C_9(x) = 9 - x$ & $999999 = 10^6 - 1 = 7 \times 142857$)**: (1) Just as $2^w - 1$ forms the bitwise complement mask in base 2, **`9 = 10^1 - 1` forms the single-digit complement ceiling in base 10**, pairing `(0,9), (1,8), (2,7), (3,6), (4,5)` via $C_9(x) = 9 - x$; (2) across 6 decimal places, $Q = 10^6 - 1 = 999999 = 7 \times 142857$ (row $r = 3$: `u = (9,9,9,9,9,9), c = 000000, a = 999999`) is the **6-digit cyclic seam** where $\mathrm{val}_{10}(u) = \mathrm{val}_{10}(a) + c_0 \cdot 999999$ distinguishes a whole `999999` ($c_0 = 1$) from zero.
- **Gap-Selector & Partition-Cut Scaling (`9` Is the Terminal Selector in `{3, 6, 9}` at Cut `1`)**: In $V = \{0, 1, 2, 4, 5, 7, 8\}$ and $!V = \{3, 6, 9\}$ ([`EQUIPOISE_DOSSIER.md`](../CONCEPTS/EQUIPOISE_DOSSIER.md)), `9` is the **ceiling gap at normalized cut `1`** ($z_6 = q_7 - q_6 - 1 = 10 - 8 - 1 = 1 \implies q_6 + 1 = 9$), separating `[7, 8]` from `10 = Q`, satisfying $\Delta_3 + \Delta_6 = 3 + 6 = 9$, indexing the $3 \times 3 = 9$ contacts on `{6,9,15} x {6,9,15}` (`rank A + rank B = 3 + 6 = 9`), and serving as the initial value $N(T^0(2)) = 9 \in \{0, 6, 9, 15\}$ while breaking out of the 8-row `[8,4,4]` cube into `[10,6,4]`.
- **Matrix Scaling (Why `9` Is the First Residual Row of `integer_h_prime_matrix()`)**: In `integer_h_prime_matrix()`, rows `0..9` hold the 4 binary bits and 6 prime valuations (`p = 2, 3, 5, 7, 11, 13`). Rows `10..15` adjoin explicit indicators for `(9, 10, 12, 14, 15, 0)` **starting at `9`**, because `1, 2, 4, 8` fix the 4 bit rows, `3, 5, 7, 11, 13` fix the 5 odd prime-valuation rows, and `6 = 2 * 3` is fixed once `9` is pinned, whereas **`9 = 3^2 = 8 + 1` is the first prime square / odd composite in `1..15`**, creating a linear dependency across `{1, 2, 3, 6, 8, 9}` and $\nu_2, \nu_3$ unless `9` receives its own residual row.

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System
**Why `'9'` and `'F'` Are Exact 7-Bit Bitwise Complements Across Decimal and Hexadecimal Ceilings (`'9' ^ 'F' == 0x7F`)**: ASCII `'0'..'9'` (`0x30..0x39`) and `'F'..'O'` (`0x46..0x4F`) form inverted 7-bit mirror ranges, so **the top decimal digit `'9'` (`0x39 = 57 = 0b0111001`) flips directly to the top hexadecimal digit `'F'` (`0x46 = 70 = 0b1000110`, value `15`)** with `57 + 70 = 127 = 0x7F` and bit-weight sum `4 + 3 = 7`.

### Co-Present Coordinates Across the Shared Scene
In `(7, 10)`, `9` closes the omitted gap triad `{3, 6, 9}` at the upper edge of `0..9`, so the next step $q_7 = \lfloor 70/7 \rfloor = 10$ crosses into the two-digit base-10 carry `10 = 1 * 10 + 0`.

### Bitwise & Nine's-Complement Involutions
1. **7-Bit Hardware Complement**: `'9'` (`0x39 = 57`) $\oplus$ `'F'` (`0x46 = 70`) $= \mathtt{0x7F}$ (`57 + 70 = 127`); their nearest `[7,4,3]` codewords (`cw('9') = 0x19 = 25` and `cw('F') = 0x66 = 102`, both at `syn = 6, lead = 0x20`) belong to the shared `[7,3,3]` subcode core (`25 ^ 102 == 127`).
2. **Decimal Involution**: $C_9(C_9(x)) = 9 - (9 - x) = x$, with even symmetric pairs `(1+8), (4+5), (2+7)` ($+1$) and odd antisymmetric pairs `(3-6), (0-9)` ($-1$).

## 4. Ambiguity Resolution, Boundary Cases & Scope Limits

- **Distinguishability Partition (`interaction_constitution:regular_lift_counterexample`, $|K| = 9$)**: Evaluating Observation 1 at anchor `('lift', -4)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 7$ states ($M(x) = 8$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -5$ across $[-7, -5]$):

$$U(x; a) + E(x; a) = 1 + 7 = 8 = M(x), \qquad \frac{1}{8} + \frac{7}{8} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `('lift', -4)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 1, 3, 4)` (summing to `|K| = 9`) exhibits `U_min = 0 < U_max = 1` (mixed regular/singular rank-drop seam across `K`). Away from the origin (`t != 0`) the trajectory is injective (`U = 0`), whereas at the flat seam `t = 0` (`exp(-1/t^2)` vs `0`) value and all Taylor derivatives agree (`U = 1`) until global branch identity is adjoined. Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`).
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: Neither observation alone determines the other; only their joint intersection $H(x; \{0\}) \cap H(x; \{1\})$ closes ambiguity. Out of `15` marginal output combinations, only `9` occur on valid states, leaving **`|N(R)| = 6` impossible joint pairs** (for instance `(('exp', -1/16), ('all-real',)), (0, ('unique', -1))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:regular_lift_counterexample` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 6$ inadmissible `(Obs 1, Obs 2)` pairs (`15 - 9 = 6`). Minimal cross-boundary interaction requires `1` bit(s) from Observation 2 ($\lceil \log_2(2) \rceil = 1$ across $U \in [0, 1]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:regular_lift_counterexample` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:regular_lift_counterexample`, Observation 1 fiber size reaches `|H(p)| <= 2` (with `U(x; a) = 1` here and `U <= 1` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:regular_lift_counterexample`).
- **Additional Domain Note**: Digit `9` belongs to the omitted `(7, 10)` gap triad $!V = \{3, 6, 9\}$; matching any of the $3! = 6$ bijections between `{3, 6, 9}` and `{6, 9, 15}` by cardinality alone leaves `3!` indistinguishable pairings unless pinned explicitly.
- **Verified Equation Domains**:
  - **`interaction_constitution:regular_lift_counterexample`** (`|K| = 9`, attained joint outputs `|A(R)| = 9`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 5 x 3 = 15`, impossible joint pairs `|N(R)| = 6`): `|H(p)| in [1, 2]`, `|H(f)| in [1, 4]`, `|H(Omega)| in [1, 1]`, `U in [0, 1]`, `M in [8, 8]`, `D in [-7, -5]`. Anchor `('lift', -4)` -> `Obs 1 = ('exp', -1/16)`, `Obs 2 = ('unique', -1)` (`|H(p)| = 2`, `E = 7`, `|H(Omega)| = 1`, `U = 1`, `M = 8`, `D = -5`).
  - **`magnetic:nonlinear_energy_coenergy`** (`|K| = 9`, attained joint outputs `|A(R)| = 9`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 5 x 9 = 45`, impossible joint pairs `|N(R)| = 36`): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [0, 1]`, `M in [8, 8]`, `D in [-7, -5]`. Anchor `('nonlinear', -4)` -> `Obs 1 = 272`, `Obs 2 = (-68, 200, 72)` (`|H(p)| = 2`, `E = 7`, `|H(Omega)| = 1`, `U = 1`, `M = 8`, `D = -5`).
  - **`interaction_constitution:alphabet_encoding_return`** (`|K| = 117`, attained joint outputs `|A(R)| = 117`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 67 x 117 = 7839`, impossible joint pairs `|N(R)| = 7722`): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [0, 1]`, `M in [116, 116]`, `D in [-115, -113]`. Anchor `('9', 57)` -> `Obs 1 = ('numeral', 9)`, `Obs 2 = (('DIGIT-9', 'numeral value 9'), ('Numeral', 'digit', '9'), ('discrete-codepoint', 57))` (`|H(p)| = 1`, `E = 116`, `|H(Omega)| = 1`, `U = 0`, `M = 116`, `D = -115`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`DIGIT-9`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 7` excluded (distinct from 7-bit complement `0x7F ^ 0x39 = 0x46` = `'F'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 1` unresolved (`U in [0, 1]`, `U + E = 8 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 6$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 9 \hookrightarrow K'$; 12-bit vector `0x47B` (`128/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A10_MULTI_SCENE_ROLE`; attribute `A2_EVEN_PARITY_INDEX` is `0` here and `1` at [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](../CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md)) |

## 5. Related Dossiers, Closed-Form Sequences & Quick Verification

- **7-Bit Bitwise Complement Partner**: [`LAT-F`](../FIELDS/04_NUMERALS_AND_CODES/LAT_F_DOSSIER.md) (`0x7F ^ 0x39 = 0x46` = `'F'`)
- **Latin & Concept Counterparts**: [`LAT-F`](../FIELDS/04_NUMERALS_AND_CODES/LAT_F_DOSSIER.md) (exact 7-bit bitwise complement `'9' ^ 'F' == 0x7F` — hex ceiling `'F' = 15`), [`EQUIPOISE_DOSSIER.md`](../CONCEPTS/EQUIPOISE_DOSSIER.md) (3rd selector `9` in `{3,6,9}`), [`LAT-I`](../FIELDS/01_RELATIONS/LAT_I_DOSSIER.md) (9th letter), [`LAT-Z`](../FIELDS/08_PHYSICS/LAT_Z_DOSSIER.md) (nine's-complement ceiling)
- **Greek Operation Interlocks**: `sigma` (decimal nine's-complement $C_9(x) = 9 - x$ analogous to $(2^w-1) \oplus x$), `zeta` (`9*zeta` in Coupled Constant Law 0), `tau` ($\tau(9) = 3$ divisors `1,3,9`), `mu` ($\mu(9) = 0$)
- **Arithmetic & Logical Operators**: Third omitted `(7,10)` gap `9 in !V = {3, 6, 9}` at cut `1`, nilpotent value `9 in {0, 6, 9, 15}`, `3 + 6 = 9`, reptend seam $7 \times 142857 = 999999$, first residual row `9` of $H_{16}$
- **Numeral Atlas & Master Index**: [`00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md`](00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Primary Integer & Combinatorial Invariants**: Modulo-9 digital root $1 + ((n - 1) \bmod 9)$, nonary powers $9^n$, base-10 Mersenne seams $10^n - 1$
- **Complementary & Kernel Invariants**: Unreduced base-10 digit sum $\sum_j d_j(n)$, integers not divisible by `9` ($n \bmod 9 \ne 0$)

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('lift', -4)` in `interaction_constitution:regular_lift_counterexample` ($|K| = 9$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 2$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:regular_lift_counterexample`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`DIGIT-9`)**: What observable $O(\text{role}; x)$ and variation law does `DIGIT-9` evaluate on `interaction_constitution:regular_lift_counterexample`, and how does its 7-bit mirror `0x7F ^ 0x39` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ and $E(x; a) = |K| - |H(p)| = 9 - 2 = 7$, with $1 + 7 = 8 = M(x)$ (`1/8 + 7/8 = 1`).
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 15$ marginal grid combinations, $|A(R)| = 9$ occur, leaving **$|N(R)| = 6$** impossible joint output pairs.
- **Answer 3**: `DIGIT-9` evaluates `O(9) = 9-state singular lift carrier & decimal nine's-complement wall 9 - d` with variation law `'9' (0x39) ^ 'F' (0x46) == 0x7F (decimal ceiling '9' mirrors hexadecimal ceiling 'F')`. Its 7-bit ASCII mirror is `0x7F ^ 0x39 = 0x46` (`70` = `'F'`, `57 + 70 = 127`, bit weight `4 + 3 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 7`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Digit 8](NUM_08_EIGHT_EXTENDED_PARITY_CUBE_AND_TOP_ATTAINED_DOSSIER.md) · **[Numerals & Radix](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [Hex 0..F / G](NUM_10_HEX_AND_16_PLACE_DISPLAY_BRIDGE_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
