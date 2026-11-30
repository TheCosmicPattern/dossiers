# Numeral `DIGIT-0` (`0`) — Zero Phase Origin, Left Boundary D(0) = -D(m), Punctured Seat 0 & 0/G Display Fork

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Numerals & Radix](README.md)** · ← [Numerals Atlas](00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md) \| [Digit 1](NUM_01_ONE_UNIT_ATOM_AND_CARRY_SEAM_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: Numeral `0` — Zero Phase Origin, Left Boundary $D(0) = -D(m)$, Punctured `[8,4,4]` Seat `0`, Balanced Cancellation $D(h)=0$ & `0/G` Display Fork

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`DIGIT-0`)**: ASCII `'0'` (`0x30`) complements `'O'` (`0x4F`) via `0x7F`, anchoring the `s=0` slice origin `D(0) = -D(m)` and proving that out-of-domain values (`undefined` at `position=15`) and carry-bearing zero digits (`d'_j = 0, U'_j = 18`) are fundamentally distinct from empty solution sets `()` (`empty_source_not_zero`).
- **Misunderstanding Addressed**: People routinely coerce `0`, `()`, `undefined`, and `outside-domain` into a single untyped `False`, or omit a dedicated zero-indicator row in prime-valuation matrices (`integer_h_prime_matrix`).
- **Space Bridged**: Bridges typed balanced zero `('solutions', (0,))` (`empty_source_not_zero`) with `H_16` column 15 (`int(n == 0)` keeping `|det| = 1`), coprime seam witness `gcd(m, b) - 1 = 0`, and 12-bit closure apex `0xFFF`.
- **7-Bit Complement & Parity Geometry**: `0x30` ('0') $\oplus \mathtt{0x7F} = \mathtt{0x4F}$ ('O'; `48 + 79 = 127`, bit-weights `2 + 5 = 7`) — distinct from carrier exclusion ($E = 2$).
- **Concrete Picture (`DIGIT-0` on `empty source not zero`)**: Solving `x^2 = 0` returns a genuine number `0` (`('solutions', (0,))`), whereas `x^2 = -1` over `R` returns an empty set `()` and `1/0` is `undefined`: numeral `0` is a precise balance point on the number line, never a synonym for missing or invalid data.
  - **Reason:** Keeping `('solutions', (0,))`, `()`, `undefined`, and `outside-domain` strictly typed separates inhabited zero roots from empty/undefined states (`U = 2 -> 0`), and row 15 (`int(n == 0)`) keeps `0` out of the `H_16` nullspace.
  - **Failing Twin:** Collapsing `False` across `x^2 = -1` and `1/0` pools `('real-square', -1)` with `('reciprocal', 0)` (`|H(p)| = 3`), and dropping row 15 makes `integer_h_prime_matrix()` singular at `n = 0`.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Arithmetic · Logic · Description) |
|---|---|---|
| **`DIGIT-0`** | Treats numeral `0` as an unindexed base-10 scalar literal independent of its binary carry/parity seat; collapses empty solution sets `()`, undefined inputs, and numeric `0` into a single untyped `False` or null state. | Distinguishes balanced numeric `0`, carry-bearing zero digits, and masked out-of-domain sentinels in typed tensor formats and self-timed ALUs. |

- **Minimal Executable Witness (`interaction_constitution:empty_source_not_zero`, $|K| = 5$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `('real-square', -1)` retains $|H(p)| = 3$ compatible candidates (`1` reference state + **$U = 2$ unresolved aliases**) and leaves **$E = 2$ excluded states** ($U + E = 2 + 2 = 4 = M(x)$), with **$|N(R)| = 5$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 2$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "DIGIT-0"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('real-square', -1)` | `False` | `('solutions', ())` | **Reference State** ($x \in H(\Omega; x)$) |
| `('reciprocal', 0)` | `False` | `('undefined', 'nonzero-domain')` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('real-square', 0)` | `True` | `('solutions', (0,))` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`DIGIT-0`) |
|---|---|
| **Identifier & Notation** | `DIGIT-0` (`0`) — **Zero Phase Origin, Left Boundary $D(0) = -D(m)$, Punctured `[8,4,4]` Seat `0`** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x30` (`48`, `0b0110000`, 4-bit codeword `0000`) $\leftrightarrow$ `0x4F` (`79` = `'O'`; `48 + 79 = 127`, bit weight `2 + 5 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:empty_source_not_zero` ($\lvert K \rvert = 5$, $\lvert H(p) \rvert \in [2, 3]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('real-square', -1)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(kind, x) in empty_source_not_zero (\|K\| = 5) & 12-bit closure lattice apex 0xFFF` \| **Evaluation**: `O(0) = ('solutions', (0,)) on x^2 = 0 (valid balanced zero != empty () != undefined)` \| **Difference**: `'0' (0x30) ^ 'O' (0x4F) == 0x7F; gcd(m, b) - 1 = 0 seam witness when m and b are coprime` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Availability tag `(0, unavailable)` vs. numeric `(1, 0)`, and discrete codepoint `'0'` (`0x30 = 48`). |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Origin embedding $s(0) = 0$, empty composition $\nu = (0)$ at $s = 0$, and zero codeword $0 \in \mathbb{F}_2^7$. |
| **Kernel Residual ($\ker(q; s)$)** | Separates inhabited root `('solutions', (0,))` from `()`, `undefined`, and `outside-domain` (`U = 0` on `'0'`). |
| **Annihilator ($C \cdot E = 0$) & Closure** | Linear annihilator $C b = 0$ certifies $\mathrm{im}(E) = \ker(C)$ while $\ker(E)$ spans indistinguishable shifts. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (adjoin Obs 2 to set $U = 0$; aliases $U=2$, excluded $E=2$, $U+E=4$, forbidden joint pairs $\lvert N(R) \rvert = 5$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Constant zero sequence $a(n) = 0$, Pascal left-edge boundary $\binom{s}{0} = 1$, composite zero indicator $[n \notin \mathbb{P}] = 0$ \| **Complementary**: Constant unit sequence $a(n) = 1$, non-negative integer staircase $a(n) = n$ ($n \ge 0$) \| `python3 methodologies/implicative_math_engine.py --lookup "DIGIT-0"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

### Numeral Identity, Nine's-Complement & Constant Census

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `0` (`U+0030` = 48 = `0x30`, 7-bit `0b0110000`, `[7,4,3]` `cw=0x34, syn=3, lead=0x04`, 7-bit complement `0x7F ^ 0x30 = 0x4F` = `'O'`)
- **Nine's-Complement ($C_9(d) = 9 - d$) & `(7, 10)` Status**: Under nine's-complement $C_9(x) = 9 - x$, `0` pairs with `9` (`0 + 9 = 9`, antisymmetric eigenvector `(0 - 9)` with $C_9$-eigenvalue $-1$). In the `(7, 10)` quotient staircase $V = \{\lfloor 10x/7 \rfloor : 0 \le x < 7\} = \{0, 1, 2, 4, 5, 7, 8\}$, **`0` is attained at $x = 0$** (`floor(0/7) = 0`), splitting the mod-3 subset $\{0, 3, 6, 9\}$ into attained `{0}` ($\in V$) and the 3-element omitted gap triad $!V = \{3, 6, 9\}$.
- **Physical Constant Character Census (`numeral_character_rows()`, 165 total)**: Appears **9 times** across `numeral_character_rows()` (out of 165 character occurrences): `('Delta_nu_Cs', 9)`, `('h', 5)`, `('h', 7)`, `('e_charge', 3)`, `('kB', 4)`, `('N_A', 2)`, `('N_A', 7)`, `('m_e', 3)`, and `('mu0', 8)`, with typed numeral reading `('defined', 0)`.

### Five-Axis Scaling Profile (Scale, Phase, Gap Space, Carry Time & Unimodular Matrix)

- **Scale / Slice Scaling ($s = 0$)**: At slice index $s = N + m - 1 = 0$, the unique weak composition is $\nu = (0)$ ($m=1, N=0$), yielding slice length $L_0 = 1$, start index $B_0 = 0$, and sequence term $a(0) = 0$.
- **Phase Scaling ($h = 0$ Virtual Left Boundary)**: In the signed balance law ($D(h) = 2A(h) - N$, $\nu(m-h) = (D(h) - D(h-1))/2$), $D(0) = -D(m) = -N$ stands at the left boundary whose difference with $D(1)$ equals the top bin $2\nu_{m-1} = D(1) - D(0)$.
- **Time / Lag Scaling ($\tau = 0$ vs. $t \to 0^+$)**: In the Laplace-Stieltjes resolvent $R(t)$, the slope $S = R'(0^+)$ at lag $t = 0^+$ captures the skew circulation $2J = S - S^T$ missed by static covariance $R(0) = C$; in `regular_lift_counterexample`, $\exp(-1/t^2)$ at $t = 0$ has value `0` and all derivatives `0` while remaining non-zero for $t \ne 0$.
- **Space / Seat & Matrix Scaling (puncture seat `0`, $H_{16}$ col 15, `0/G` slot 15)**: (1) In `[8,4,4]`, seat `0` ($v = (0,0,0) \in \mathbb{F}_2^3$) is the overall parity seat whose puncturing produces `[7,4,3]`; (2) in `integer_h_prime_matrix()`, `0` occupies **Column 15** (`labels = (1,..,15,0)`) with dedicated indicator row 15 (weight `0`), preserving `31` symmetric entries (`136 - 105 = 31`) and keeping the $16 \times 16$ integer matrix unimodular (`|det| = 1`); (3) in `symbol_pointer_rows('0')` vs. `symbol_pointer_rows('G')`, `'0'` at index `15` (`123456789ABCDEF0`) reads `('defined', 0)` while `'G'` (`123456789ABCDEFG`) reads `('undefined', 'not-a-hexadecimal-digit')`.

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System
1. **Why Omitting Terminal $D(m)$ Confounds Zero with Two-Endpoint States**: For any width $m > 1$, the all-zero vector $\nu = (0, \dots, 0)$ and the two-endpoint vector $\nu = (1, 0, \dots, 0, 1)$ share **identical proper-cut readings $D(1) = \dots = D(m-1) = 0$**, because $+1$ at $r = m - 1$ and $-1$ at $r = 0$ cancel to `0` at every interior cut; only the terminal reading $D(m) = N$ (`0` vs. `2`) separates them.
2. **Why `0` Requires Its Own Row in `integer_h_prime_matrix()`**: At column 15 (`n = 0`), all 4 binary bit rows and all 6 prime-valuation rows (`p = 2, 3, 5, 7, 11, 13`) vanish, so without row 15 (`int(n == 0)`), `0` collapses into the nullspace; adjoining row 15 makes the $16 \times 16$ integer matrix unimodular (`|det| = 1`).

### Co-Present Coordinates Across the Shared Scene
In positional base $B$, appending `0` maps $x \mapsto B x$ (`x << 1` in base 2, `10 * x` in base 10), asserting zero remainder $x \bmod B = 0$ while promoting $x$ one power of $B$ higher, and distinguishes balanced zero `('solutions', (0,))` from empty `()`, `undefined`, and `outside-domain`.

### Bitwise & Nine's-Complement Involutions
ASCII `'0'` (`0x30 = 48 = 0b0110000`, Hamming weight 2) has 7-bit bitwise complement `0x7F ^ 0x30 = 0x4F` (`79 = 'O'`, [`LAT-O`](../FIELDS/01_RELATIONS/LAT_O_DOSSIER.md)): `48 + 79 = 127` and bit-weight sum `2 + 5 = 7`. Decimal nine's-complement maps `C9(0) = 9` (`0 + 9 = 9`).

## 4. Balanced Zero, Coprime Seam Witness $\gcd(m, b) - 1 = 0$ & Closure Apex `0xFFF`

Across the parameter-free continuum ([`general_mathematics_continuum.py`](../methodologies/general_mathematics_continuum.py), Pillars 2 & 8) and the 12-attribute concept lattice, `0` separates valid algebraic balance from structural absence at three distinct scales:

1. **Balanced Solution `('solutions', (0,))` vs. Empty / Undefined / Outside-Domain**: On `empty_source_not_zero` ($|K| = 5$), solving $x^2 = 0$ yields the inhabited singleton fiber `('solutions', (0,))` (admissible `True`, `U = 1` paired only with $x^2 = 1$), whereas $x^2 = -1$ over $\mathbb{R}$ gives the empty tuple `('solutions', ())`, $1/0$ gives `('undefined', 'nonzero-domain')`, and $\ln(0)$ on $\mathbb{R}_{>0}$ gives `('outside-domain', 'positive-real')`. Treating `0` as boolean `False` conflates an inhabited solution with three distinct non-solutions.
2. **Coprime Interior-Seam Witness ($\gcd(m, b) - 1 = 0$)**: On $\{1, \dots, m - 1\}$, the count of interior zero-remainder seams where $m \mid b n$ equals $\gcd(m, b) - 1$. That count equals **`0`** if and only if $\gcd(m, b) = 1$, which is the exact condition under which the floor-quotient sum and strict gap-fill sum coincide at Sylvester's semigroup genus:

$$\sum_{n=1}^{m-1} \left\lfloor \frac{b n}{m} \right\rfloor - \sum_{n=1}^{m-1} \left(\left\lceil \frac{b n}{m} \right\rceil - 1\right) \;=\; \gcd(m, b) - 1 \;=\; 0 \quad\Longleftrightarrow\quad \gcd(m, b) = 1.$$

3. **Zero-Mass Lever Couple ($\sum \mu = 0$) & 12-Bit Lattice Apex `0xFFF`**: Over $\{0, 1\}^L$, the $2^L$ affine run classes have signed masses $\mu(v) = 2^L - 3^{\mathrm{wt}(v)}$ summing identically to **`0`** ($\sum_{v \in \{0,1\}^L} \mu(v) = 4^L - (1+3)^L = 0$) while carrying positive net torque $L \cdot 4^{L-1}$. Dually, in the $2^{12} = 4096$ formal-concept lattice, the all-ones closure apex `0xFFF` (`12` active attributes, `0` missing bits) is the unique point admitting all `4096` attribute subsets, whereas every zero bit in a role's 12-bit vector halves its admitted closure family.

## 5. Ambiguity Resolution, Boundary Cases & Scope Limits

- **Distinguishability Partition (`interaction_constitution:empty_source_not_zero`, $|K| = 5$)**: Evaluating Observation 1 at anchor `('real-square', -1)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 3 - 1 = 2$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 2$ states ($M(x) = 4$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = 1$ across $[-1, 1]$):

$$U(x; a) + E(x; a) = 2 + 2 = 4 = M(x), \qquad \frac{2}{4} + \frac{2}{4} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype III (`U_min > 0, |H(Omega)| = 1`) — Uniform Positive-Alias Fiber Bundle (No Singular Rank Seam)**: At anchor `('real-square', -1)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 2, 0, 2)` (summing to `|K| = 5`) exhibits `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor). Boolean solvability (`True` vs `False`) pools inhabited `x^2 = 0` with `x^2 = 1` (`U = 1`) and pools empty `()`, `undefined`, and `outside-domain` (`U = 2`), which Observation 2 separates into 5 distinct typed outcomes (`|H(Omega)| = 1`). Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `10` marginal output combinations, only `5` occur on valid states, leaving **`|N(R)| = 5` impossible joint pairs** (for instance `(False, ('solutions', (0,))), (False, ('solutions', (-1, 1)))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:empty_source_not_zero` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 5$ inadmissible `(Obs 1, Obs 2)` pairs (`10 - 5 = 5`). Minimal cross-boundary interaction requires `2` bit(s) from Observation 2 ($\lceil \log_2(3) \rceil = 2$ across $U \in [1, 2]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:empty_source_not_zero` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:empty_source_not_zero`, Observation 1 fiber size reaches `|H(p)| <= 3` (with `U(x; a) = 2` here and `U <= 2` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:empty_source_not_zero`).
- **Additional Domain Note**: In `integer_h_prime_matrix()`, `0` occupies Column 15 where all 4 binary bits and 6 prime valuations vanish, so dedicated row 15 (`int(n == 0)`) is required to prevent `0` from falling into the nullspace; similarly, position 15 of the 16-slot hex display shares index `15` between `'0'` (`('defined', 0)`) and `'G'` (`('undefined', 'not-a-hexadecimal-digit')`).
- **Verified Equation Domains**:
  - **`interaction_constitution:empty_source_not_zero`** (`|K| = 5`, attained joint outputs `|A(R)| = 5`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 2 x 5 = 10`, impossible joint pairs `|N(R)| = 5`): `|H(p)| in [2, 3]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [1, 2]`, `M in [4, 4]`, `D in [-1, 1]`. Anchor `('real-square', -1)` -> `Obs 1 = False`, `Obs 2 = ('solutions', ())` (`|H(p)| = 3`, `E = 2`, `|H(Omega)| = 1`, `U = 2`, `M = 4`, `D = 1`).
  - **`interaction_constitution:alphabet_encoding_return`** (`|K| = 117`, attained joint outputs `|A(R)| = 117`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 67 x 117 = 7839`, impossible joint pairs `|N(R)| = 7722`): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [0, 1]`, `M in [116, 116]`, `D in [-115, -113]`. Anchor `('0', 48)` -> `Obs 1 = ('numeral', 0)`, `Obs 2 = (('DIGIT-0', 'numeral value 0'), ('Numeral', 'digit', '0'), ('discrete-codepoint', 48))` (`|H(p)| = 1`, `E = 116`, `|H(Omega)| = 1`, `U = 0`, `M = 116`, `D = -115`).
  - **`interaction_constitution:holonomy_not_emission`** (`|K| = 4`, attained joint outputs `|A(R)| = 4`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 1 x 4 = 4`, impossible joint pairs `|N(R)| = 0`): `|H(p)| in [4, 4]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [3, 3]`, `M in [3, 3]`, `D in [4, 4]`. Anchor `('constant-field', (1, 0), (0, 0), ((2, 0), (-1, 1), (-1, -1)))` -> `Obs 1 = (0, 0)`, `Obs 2 = (0, 1/2)` (`|H(p)| = 4`, `E = 0`, `|H(Omega)| = 1`, `U = 3`, `M = 3`, `D = 4`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`DIGIT-0`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 2` excluded (distinct from 7-bit complement `0x7F ^ 0x30 = 0x4F` = `'O'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 2` unresolved (`U in [1, 2]`, `U + E = 4 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 5$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 5 \hookrightarrow K'$; 12-bit vector `0x557` (`128/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A2_EVEN_PARITY_INDEX`, `A6_HAS_FORBIDDEN_JOINT_PAIRS`, `A8_OBS2_DETERMINES_OBS1`, `A10_MULTI_SCENE_ROLE`; attribute `A3_INTERIOR_SLOT` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 6. Related Dossiers, Closed-Form Sequences & Quick Verification

- **7-Bit Bitwise Complement Partner**: [`LAT-O`](../FIELDS/01_RELATIONS/LAT_O_DOSSIER.md) (`0x7F ^ 0x30 = 0x4F` = `'O'`)
- **Latin & Concept Counterparts**: [`LAT-O`](../FIELDS/01_RELATIONS/LAT_O_DOSSIER.md) (exact 7-bit bitwise complement `'0' ^ 'O' == 0x7F`), [`LAT-G`](../FIELDS/04_NUMERALS_AND_CODES/LAT_G_DOSSIER.md) (`123456789ABCDEF0` vs. `123456789ABCDEFG` at ordinal index 15), [`LAT-N`](../FIELDS/02_LOGIC_AND_COMPOSITION/LAT_N_DOSSIER.md) (`empty_source_not_zero`), [`LAT-Z`](../FIELDS/08_PHYSICS/LAT_Z_DOSSIER.md) (zero closed-loop holonomy)
- **Greek Operation Interlocks**: `epsilon` (`syndrome == 0` -> `leader = 0`), `Delta` (`(b-a)+(c-b)+(a-c) == 0`), `zeta` & `mu` ($\sum_{d \mid n} \mu(d) = [n==1]$, `0` for $n > 1$)
- **Arithmetic & Logical Operators**: Zero-equality check (`= 0`), exact divisibility (`r = 0`), empty solution set vs. numeric zero, explicit availability pairs `(0, unavailable)` vs. `(1, 0)`
- **Numeral Atlas & Master Index**: [`00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md`](00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Primary Integer & Combinatorial Invariants**: Constant zero sequence $a(n) = 0$, Pascal left-edge boundary $\binom{s}{0} = 1$, composite zero indicator $[n \notin \mathbb{P}] = 0$
- **Complementary & Kernel Invariants**: Constant unit sequence $a(n) = 1$, non-negative integer staircase $a(n) = n$ ($n \ge 0$)

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('real-square', -1)` in `interaction_constitution:empty_source_not_zero` ($|K| = 5$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 3$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:empty_source_not_zero`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`DIGIT-0`)**: What observable $O(\text{role}; x)$ and variation law does `DIGIT-0` evaluate on `interaction_constitution:empty_source_not_zero`, and how does its 7-bit mirror `0x7F ^ 0x30` differ from carrier exclusion?
4. **Four Zeros & Coprime Seam Check**: On `empty_source_not_zero`, how does `('solutions', (0,))` differ from `()`, `undefined`, and `outside-domain`, and when does the interior seam count $\gcd(m, b) - 1$ equal `0`?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 3 - 1 = 2$ and $E(x; a) = |K| - |H(p)| = 5 - 3 = 2$, with $2 + 2 = 4 = M(x)$ (`2/4 + 2/4 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 10$ marginal grid combinations, $|A(R)| = 5$ occur, leaving **$|N(R)| = 5$** impossible joint output pairs.
- **Answer 3**: `DIGIT-0` evaluates `O(0) = ('solutions', (0,)) on x^2 = 0 (valid balanced zero != empty () != undefined)` with variation law `'0' (0x30) ^ 'O' (0x4F) == 0x7F; gcd(m, b) - 1 = 0 seam witness when m and b are coprime`. Its 7-bit ASCII mirror is `0x7F ^ 0x30 = 0x4F` (`79` = `'O'`, `48 + 79 = 127`, bit weight `2 + 5 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 2`) depends strictly on the declared domain $K$.
- **Answer 4**: `('solutions', (0,))` is an inhabited valid solution ($x^2 = 0$), whereas `('solutions', ())` has zero roots ($x^2 = -1$ in $\mathbb{R}$), `('undefined', 'nonzero-domain')` marks $1/0$, and `('outside-domain', 'positive-real')` marks boundary exclusion; $\gcd(m, b) - 1 = 0$ holds iff $\gcd(m, b) = 1$, equating floor-sum and strict gap-fill at $(m-1)(b-1)/2$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Numerals Atlas](00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md) · **[Numerals & Radix](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [Digit 1](NUM_01_ONE_UNIT_ATOM_AND_CARRY_SEAM_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
