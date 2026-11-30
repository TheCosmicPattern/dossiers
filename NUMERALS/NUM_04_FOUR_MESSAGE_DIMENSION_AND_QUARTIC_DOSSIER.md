# Numeral `DIGIT-4` (`4`) — 4-Bit Kernel Rank of [7,4,3] & [8,4,4], Post-Gap Address q_3 = 4 & C9(4) = 5

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Numerals & Radix](README.md)** · ← [Digit 3](NUM_03_THREE_FIRST_GAP_AND_FANO_TRIAD_DOSSIER.md) \| [Digit 5](NUM_05_FIVE_SECONDARY_OFFSET_AND_COUPLED_LAWS_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: Numeral `4` — 4-Bit Kernel Rank of `[7,4,3]` & `[8,4,4]`, Post-Gap Address $q_3 = 4$, Character Scale $4(w_v - w_{-v})$ & `C9(4) = 5`

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`DIGIT-4`)**: ASCII `'4'` (`0x34`) complements `'K'` (`75`) inside the shared `[7,3,3]` subcode `(0, 25, 45, 52, 75, 82, 102, 127)`, setting the 4 information message bits of both `[7,4,3]` and `[8,4,4]`, the 4 Klein-Four complement symmetries `(V, C, R, N)`, and four-way joint compatibility (`admission_joint_parameters`).
- **Misunderstanding Addressed**: People routinely treat `4` as an ordinary composite integer, missing that `4^L = (1 + 3)^L` is the exact zero-net-mass couple scale (`sum (2^L - 3^wt(v)) = 0`) and `4 = 7 - 3` is the exact message dimension of `[7,4,3]` and `[8,4,4]`.
- **Space Bridged**: Bridges `2 x 2 = 4` free Cartesian independence (`|N(R)| = 0` on `admission_joint_parameters`), `[7,4,3]` message seats `(3, 5, 6, 7)`, and pure couple base `4^L = (1 + 3)^L` (`torque L * 4^{L-1}`).
- **7-Bit Complement & Parity Geometry**: `0x34` ('4') $\oplus \mathtt{0x7F} = \mathtt{0x4B}$ ('K'; `52 + 75 = 127`, bit-weights `3 + 4 = 7`) — distinct from carrier exclusion ($E = 2$).
- **Concrete Picture (`DIGIT-4` on `admission joint parameters`)**: `4 = 2 x 2` is the smallest composite square (`admission_joint_parameters`, `|K| = 4, |N(R)| = 0`), the 4-bit message dimension generating `2^4 = 16` Hamming codewords, and the exact base `4^L = (1 + 3)^L` balancing binary `2^(2L)` against ternary sums `sum 3^wt(v)`.
  - **Reason:** Pairing `4` free message seats `(3, 5, 6, 7)` with `3` parity seats `(1, 2, 4)` encodes `16` words cleanly, and summing `2^L - 3^wt(v)` over `{0, 1}^L` cancels net mass `4^L - (1+3)^L = 0` while leaving positive torque `L * 4^{L-1}`.
  - **Failing Twin:** Confusing `4` with `H_16` column `4` (which is `5`) or projecting only one channel of `admission_joint_parameters` (`|H(p)| = 2, U = 1`) loses the companion coordinate in the `2 x 2 = 4` square.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Arithmetic · Logic · Description) |
|---|---|---|
| **`DIGIT-4`** | Treats numeral `4` as an unindexed base-10 scalar literal independent of its binary carry/parity seat; evaluates a single channel in isolation without tracking companion-channel constraints on joint outcomes. | Intersects channel fibers `H_a(x) cap H_b(x)` across independent `(a, b)` (`U -> 0`); defines the 4-bit message nibble shared by `INT4` block quantization and `[8,4,4]` minimum-distance-4 SECDED memory words. |

- **Minimal Executable Witness (`interaction_constitution:admission_joint_parameters`, $|K| = 4$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `(0, 0, 0)` retains $|H(p)| = 2$ compatible candidates (`1` reference state + **$U = 1$ unresolved aliases**) and leaves **$E = 2$ excluded states** ($U + E = 1 + 2 = 3 = M(x)$), with **$|N(R)| = 0$** forbidden joint pairs (free Cartesian product $A(R) = I_1 \times I_2$); adjoining Observation 2 drops unresolved aliases from $U = 1$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "DIGIT-4"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `(0, 0, 0)` | `0` | `0` | **Reference State** ($x \in H(\Omega; x)$) |
| `(1, 0, 1)` | `0` | `1` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `(2, 1, 1)` | `1` | `1` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`DIGIT-4`) |
|---|---|
| **Identifier & Notation** | `DIGIT-4` (`4`) — **4-Bit Kernel Rank of `[7,4,3]` & `[8,4,4]`, Post-Gap Address $q_3 = 4$, Character Scale $4(w_v - w_{-v})$** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x34` (`52`, `0b0110100`, 4-bit codeword `0100`) $\leftrightarrow$ `0x4B` (`75` = `'K'`; `52 + 75 = 127`, bit weight `3 + 4 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:admission_joint_parameters` ($\lvert K \rvert = 4$, $\lvert H(p) \rvert \in [2, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `(0, 0, 0)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(k, a, b) in {0..3} x {0, 1}^2 (\|K\| = 4 = 2^2) & couple torque sum_{v in {0,1}^L} C(v) = L * 4^(L-1)` \| **Evaluation**: `O(4; k, a, b) = (a, b) across 4 = 2 x 2 independent states; [7,4,3] message dimension k = 4` \| **Difference**: `'4' (0x34) ^ 'K' (0x4B) == 0x7F; sum_{v in {0,1}^L} (2^L - 3^wt(v)) = 4^L - (1+3)^L = 0` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | 4-bit nibble $x \bmod 16$, phase $\bmod 4$, and odd characters $(M_1, M_2, M_3, M_{123})$ on $\{-1, 1\}^3$. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | `hamming7_kernel_chart(digits)` embedding 4-bit `0..15` onto data seats `(3, 5, 6, 7)`. |
| **Kernel Residual ($\ker(q; s)$)** | Zero forbidden pairs (`\|N(R)\| = 0`) on `admission_joint_parameters`; odd characters annihilate $w_v + w_{-v}$. |
| **Annihilator ($C \cdot E = 0$) & Closure** | Odd-character matrix $C_{\text{odd}}$ ($4 \times 8$) annihilates the 4D even cube subspace $w_v = w_{-v}$. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (adjoin Obs 2 to set $U = 0$; aliases $U=1$, excluded $E=2$, $U+E=3$, forbidden joint pairs $\lvert N(R) \rvert = 0$ (free direct product)) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Quaternary powers $4^n$, multiples of four $4n$, quotient step $\lfloor 10x/7 \rfloor = 4$ at $x=3$, couple torque $n \cdot 4^{n-1}$ \| **Complementary**: Integers not divisible by `4` ($n \bmod 4 \ne 0$), dyadic half-scale $2^n = \sqrt{4^n}$ \| `python3 methodologies/implicative_math_engine.py --lookup "DIGIT-4"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

### Numeral Identity, Nine's-Complement & Constant Census

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `4` (`U+0034` = 52 = `0x34`, 7-bit `0b0110100`, `[7,4,3]` `cw=0x34, syn=0, lead=0x00`, 7-bit complement `0x7F ^ 0x34 = 0x4B` = `'K'`)
- **Nine's-Complement ($C_9(d) = 9 - d$) & `(7, 10)` Status**: Under nine's-complement $C_9(x) = 9 - x$, `4` pairs with `5` (`4 + 5 = 9`, symmetric eigenpair `(4 + 5)` with $C_9$-eigenvalue $+1$), straddling the midpoint `4.5` of `0..9`. Both `4` ($x=3$) and `5` ($x=4$) are **attained in $V = \{0,1,2,4,5,7,8\}$**, forming the adjacent interior pair `(4, 5)` between gaps `3` and `6`.
- **Physical Constant Character Census (`numeral_character_rows()`, 165 total)**: Appears **8 times** across `numeral_character_rows()`: `('c', 6)`, `('h', 13)`, `('e_charge', 10)`, `('kB', 6)`, `('N_A', 6)`, `('alpha', 10)`, `('m_p_over_m_e', 11)`, and `('eps0', 4)`.

### Five-Axis Scaling Profile (Scale, Phase, Gap Space, Carry Time & Unimodular Matrix)

- **Gap-Shift Address Scaling ($q_3 = \lfloor 30/7 \rfloor = 4$)**: In `(7, 10)`, index $x = 3$ shifts across omitted gap `3` to **`4`** ($y_3 = 3 + \beta_{7,10}(3) = 3 + 1 = 4$), making `4` the first post-gap attained value and the 2nd digit of `W = 142857` (`10^2 mod 7 = 2 -> digit 4`).
- **Code & Dimension Scaling (Rank `4` in `[8,4,4]` & `[7,4,3]`, Weight-4 Codewords, 4-Bit Nibbles)**: (1) `[8,4,4]` has message dimension `4`, distance `4`, and all 14 internal non-trivial codewords of weight `4`; (2) `[7,4,3]` places parity at `(1, 2, 4)` (`4 = 1 << 2`) and leaves **`4` free message seats `(3, 5, 6, 7)`** ($2^4 = 16$ codewords), matching the 4 affine and 4 nonlinear ANF coefficients of 3-variable Boolean functions; (3) in `word_reader_operator`, phase exponents cycle **modulo `4`** ($i^{b + 2(v \mathbin{\&} r)} \in \{\pm 1, \pm i\}$), and on 4-bit words ($n = 2^4 = 16$), the operator basis splits as $136 + 120 = 256 = 4^4$ with orbit differences `(1, 4, 2, 8)`.
- **Character & Quartic Energy Scaling**: (1) On $\{-1, +1\}^3$, $4(w_v - w_{-v}) = v_1 M_1 + v_2 M_2 + v_3 M_3 + v_1 v_2 v_3 M_{123}$; (2) in Coupled Constant Law 1 (`15*sigma*h^3*c^2 = 2*pi^5*k^4`), Boltzmann scaling enters at the **4th power $k^4$**; (3) in `nonlinear_energy_coenergy` ($\lambda = i + i^3$), energy $E = \frac{1}{2}i^2 + \frac{3}{4}i^4$ and coenergy $E^* = \frac{1}{2}i^2 + \frac{1}{4}i^4$ share denominator **`4`**, summing to $i^4$.
- **Matrix Scaling ($H_{16}$ Col 3)**: In `integer_h_prime_matrix()`, `4` is Column 3 (`bits = (0, 0, 1, 0)`, $\nu_2(4) = 2$, the first squareful column where $\Omega(4) = 2 > \omega(4) = 1$ and $\mu(4) = 0$).

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System
1. **Free `2 x 2 = 4` Cartesian Independence (`|N(R)| = 0` on `admission_joint_parameters`)**: `admission_joint_parameters` is the unique checked scene realizing **Archetype II ($\lvert N(R)\rvert = 0, \lvert H(\Omega)\rvert = 1$)**, where all $2 \times 2 = 4$ marginal combinations occur and the 4 agreement/disagreement contingency cells carry uniform unit weight `(1, 1, 1, 1)`.
2. **How `4` Emerges as the Residual Message Dimension (`7 - 3 = 4`)**: In `[7,4,3]`, the 3 independent parity checks on `(1, 2, 4)` constrain 7 bits, leaving $7 - 3 = 4$ free message coordinates `(3, 5, 6, 7)` ($2^4 = 16$ codewords), and adding overall parity at seat `0` yields `[8,4,4]` where $8 - 4 = 4$.

### Co-Present Coordinates Across the Shared Scene
In the signed balance law, width $m = 4$ with $\nu = (0, 1, 2, 1)$ ($N = 4$) gives $D = (-2, 2, 4, 4)$ and $D(0) = -4$, whose half-increments `(1, 2, 1, 0)` recover $\nu$ in reverse order.

### Bitwise & Nine's-Complement Involutions
ASCII `'4'` (`0x34 = 52 = 0b0110100`, weight 3) has 7-bit bitwise complement `0x7F ^ 0x34 = 0x4B` (`75 = 'K'`, [`LAT-K`](../FIELDS/01_RELATIONS/LAT_K_DOSSIER.md), matching Boltzmann $k^4$): `52 + 75 = 127` and bit-weight sum `3 + 4 = 7`. Both `'4'` (`0x34`) and `'K'` (`0x4B`) lie in the shared `[7,3,3]` subcode core (`syndrome = 0`).

## 4. The Pure Couple Base $4^L = (1 + 3)^L$: Zero Net Mass & Torque $L \cdot 4^{L-1}$

Across all $2^L$ binary parity vectors $v \in \{0, 1\}^L$, each $L$-step affine run satisfies $W x_L = M(v)\, x_0 + C(v)$ with dyadic modulus $W = 2^L$, ternary multiplier $M(v) = 3^{\mathrm{wt}(v)}$, and signed lever mass $\mu(v) = W - M(v) = 2^L - 3^{\mathrm{wt}(v)}$. Because $2^L \cdot 2^L = 4^L$ and $\sum_{k=0}^L \binom{L}{k} 3^k = (1 + 3)^L = 4^L$ share the **exact same base `4`**, the ensemble forms a **pure mechanical couple** ([`general_mathematics_continuum.py`](../methodologies/general_mathematics_continuum.py), Pillar 8):

$$\sum_{v \in \{0,1\}^L} \mu(v) \;=\; \sum_{v \in \{0,1\}^L} \bigl(2^L - 3^{\mathrm{wt}(v)}\bigr) \;=\; 4^L - (1 + 3)^L \;=\; 0, \qquad \sum_{v \in \{0,1\}^L} C(v) \;=\; L \cdot 4^{L-1}.$$

| Run Length $L$ | Vector Count $2^L$ | Shared Couple Scale $4^L = (1 + 3)^L$ | Net Lever Mass $\sum_{v} \mu(v)$ | Net Couple Torque $\sum_{v} C(v) = L \cdot 4^{L-1}$ | Mean Offset $C(v)$ per Class |
|---:|---:|---:|---:|---:|---:|
| `1` | `2` | `4` | `0` (`+1 - 1`) | **`1`** | `1/2` |
| `2` | `4` | `16` | `0` (`+3 + 1 + 1 - 5`) | **`8`** | `2` |
| `3` | `8` | `64` | `0` | **`48`** | `6` |
| `4` | `16` | `256` | `0` | **`256`** | `16` |

At $L = 4$, the net torque $4 \cdot 4^3 = 256$ equals the couple scale $4^4 = 256$ itself (`mean C(v) = 256 / 16 = 16`), while every individual run acts at rest as a dilation of ratio $M(v)/W$ about its barycenter $c(v) = C(v)/\mu(v)$.

## 5. Ambiguity Resolution, Boundary Cases & Scope Limits

- **Distinguishability Partition (`interaction_constitution:admission_joint_parameters`, $|K| = 4$)**: Evaluating Observation 1 at anchor `(0, 0, 0)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 2$ states ($M(x) = 3$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = 0$ across $[0, 0]$):

$$U(x; a) + E(x; a) = 1 + 2 = 3 = M(x), \qquad \frac{1}{3} + \frac{2}{3} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype II (`|N(R)| = 0, |H(Omega)| = 1`) — Null Forbidden Joint Pairs (Free Cartesian Product)**: At anchor `(0, 0, 0)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 1, 1, 1)` (summing to `|K| = 4`) exhibits `|N(R)| = 0` (null forbidden joint pairs — free direct-product independence `A(R) = I_1 x I_2`). Zero joint output pairs are forbidden (`|N(R)| = 0`, `A(R) = I_1 x I_2 = 2 x 2 = 4`), so all four contingency cells carry unit weight `(1, 1, 1, 1)` and independent marginal channels `(a, b)` intersect uniquely without cross-channel coupling defects. Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`).
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: Neither observation alone determines the other; only their joint intersection $H(x; \{0\}) \cap H(x; \{1\})$ closes ambiguity. All `4` marginal combinations occur (`|N(R)| = 0` — independent Cartesian product on `interaction_constitution:admission_joint_parameters`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 on `interaction_constitution:admission_joint_parameters` **first** to partition the carrier into fibers of size $\lvert H(p)\rvert \in [2, 2]$, **next** intersect with Observation 2 across the free product $\lvert N(R)\rvert = 0$ (`4` joint pairs, `0` cross-channel coupling overhead). Minimal cross-boundary interaction requires `1` bit(s) from Observation 2 ($\lceil \log_2(2) \rceil = 1$ across $U \in [1, 1]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:admission_joint_parameters` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:admission_joint_parameters`, Observation 1 fiber size reaches `|H(p)| <= 2` (with `U(x; a) = 1` here and `U <= 1` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:admission_joint_parameters`).
- **Additional Domain Note**: At `(7, 10)` index $x$, digit `4` is attained inside $V = \{0,1,2,4,5,7,8\}$ via shift $\beta_{7,10}(x)$, while in `integer_h_prime_matrix()` single column values still require the full 16-row unimodular system to invert.
- **Verified Equation Domains**:
  - **`interaction_constitution:admission_joint_parameters`** (`|K| = 4`, attained joint outputs `|A(R)| = 4`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 2 x 2 = 4`, impossible joint pairs `|N(R)| = 0`): `|H(p)| in [2, 2]`, `|H(f)| in [2, 2]`, `|H(Omega)| in [1, 1]`, `U in [1, 1]`, `M in [3, 3]`, `D in [0, 0]`. Anchor `(0, 0, 0)` -> `Obs 1 = 0`, `Obs 2 = 0` (`|H(p)| = 2`, `E = 2`, `|H(Omega)| = 1`, `U = 1`, `M = 3`, `D = 0`).
  - **`interaction_constitution:holonomy_not_emission`** (`|K| = 4`, attained joint outputs `|A(R)| = 4`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 1 x 4 = 4`, impossible joint pairs `|N(R)| = 0`): `|H(p)| in [4, 4]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [3, 3]`, `M in [3, 3]`, `D in [4, 4]`. Anchor `('constant-field', (1, 0), (0, 0), ((2, 0), (-1, 1), (-1, -1)))` -> `Obs 1 = (0, 0)`, `Obs 2 = (0, 1/2)` (`|H(p)| = 4`, `E = 0`, `|H(Omega)| = 1`, `U = 3`, `M = 3`, `D = 4`).
  - **`magnetic:nonlinear_energy_coenergy`** (`|K| = 9`, attained joint outputs `|A(R)| = 9`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 5 x 9 = 45`, impossible joint pairs `|N(R)| = 36`): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [0, 1]`, `M in [8, 8]`, `D in [-7, -5]`. Anchor `('nonlinear', -4)` -> `Obs 1 = 272`, `Obs 2 = (-68, 200, 72)` (`|H(p)| = 2`, `E = 7`, `|H(Omega)| = 1`, `U = 1`, `M = 8`, `D = -5`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`DIGIT-4`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 2` excluded (distinct from 7-bit complement `0x7F ^ 0x34 = 0x4B` = `'K'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 1` unresolved (`U in [1, 1]`, `U + E = 3 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 0$ (**Active Null Forbidden Set**: free Cartesian product $A(R) = I_1 \times I_2$) |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 4 \hookrightarrow K'$; 12-bit vector `0xE1F` (`256/4096` closures, key `A0_SINGLETON_JOINT`, `A2_EVEN_PARITY_INDEX`, `A9_CODEWORD_743_UNION`, `A10_MULTI_SCENE_ROLE`; attribute `A5_MAJORITY_EXCLUDED` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 6. Related Dossiers, Closed-Form Sequences & Quick Verification

- **7-Bit Bitwise Complement Partner**: [`LAT-K`](../FIELDS/01_RELATIONS/LAT_K_DOSSIER.md) (`0x7F ^ 0x34 = 0x4B` = `'K'`)
- **Latin & Concept Counterparts**: [`LAT-K`](../FIELDS/01_RELATIONS/LAT_K_DOSSIER.md) (exact 7-bit bitwise complement `'4' ^ 'K' == 0x7F`), [`LAT-D`](../FIELDS/05_NOTATION/LAT_D_DOSSIER.md) (4th letter), [`LAT-F`](../FIELDS/04_NUMERALS_AND_CODES/LAT_F_DOSSIER.md) (4 affine vs. 4 nonlinear ANF coefficients)
- **Greek Operation Interlocks**: `sigma` (`width = 4`, $2^4 = 16$ states, mask `15`), `Pi_prod` & `Sigma_sum` ($2^4 = 16$ subsets of primes `(2,3,5,7)`), `Iota_incidence` & `Gamma_overlap` (4-bit bitsets)
- **Arithmetic & Logical Operators**: Quartic/cube balance $4(w_v - w_{-v}) = v_1 M_1 + v_2 M_2 + v_3 M_3 + v_1 v_2 v_3 M_{123}$, 4-bit Hamming kernel `[7,4,3]` (seats `3,5,6,7`) & `[8,4,4]`, quartic Boltzmann scale $k^4$
- **Numeral Atlas & Master Index**: [`00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md`](00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Primary Integer & Combinatorial Invariants**: Quaternary powers $4^n$, multiples of four $4n$, quotient step $\lfloor 10x/7 \rfloor = 4$ at $x=3$, couple torque $n \cdot 4^{n-1}$
- **Complementary & Kernel Invariants**: Integers not divisible by `4` ($n \bmod 4 \ne 0$), dyadic half-scale $2^n = \sqrt{4^n}$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `(0, 0, 0)` in `interaction_constitution:admission_joint_parameters` ($|K| = 4$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 2$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:admission_joint_parameters`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`DIGIT-4`)**: What observable $O(\text{role}; x)$ and variation law does `DIGIT-4` evaluate on `interaction_constitution:admission_joint_parameters`, and how does its 7-bit mirror `0x7F ^ 0x34` differ from carrier exclusion?
4. **Pure Couple Base $4^L$ & Free Product Check**: Why does $\sum_{v \in \{0,1\}^L} (2^L - 3^{\mathrm{wt}(v)})$ vanish for every $L \ge 1$, what is $\sum_{v \in \{0,1\}^4} C(v)$, and why is `|N(R)| = 0` on `admission_joint_parameters`?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ and $E(x; a) = |K| - |H(p)| = 4 - 2 = 2$, with $1 + 2 = 3 = M(x)$ (`1/3 + 2/3 = 1`).
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 4$ marginal grid combinations, $|A(R)| = 4$ occur, leaving **$|N(R)| = 0$** (free Cartesian product — zero forbidden pairs).
- **Answer 3**: `DIGIT-4` evaluates `O(4; k, a, b) = (a, b) across 4 = 2 x 2 independent states; [7,4,3] message dimension k = 4` with variation law `'4' (0x34) ^ 'K' (0x4B) == 0x7F; sum_{v in {0,1}^L} (2^L - 3^wt(v)) = 4^L - (1+3)^L = 0`. Its 7-bit ASCII mirror is `0x7F ^ 0x34 = 0x4B` (`75` = `'K'`, `52 + 75 = 127`, bit weight `3 + 4 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 2`) depends strictly on the declared domain $K$.
- **Answer 4**: $\sum 2^L = 2^L \cdot 2^L = 4^L$ matches $\sum 3^{\mathrm{wt}(v)} = (1 + 3)^L = 4^L$, giving zero net mass $\sum \mu(v) = 0$; at $L = 4$, $\sum C(v) = 4 \cdot 4^3 = 256$; on `admission_joint_parameters`, all $2 \times 2 = 4$ joint pairs occur (`|N(R)| = 0`).

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Digit 3](NUM_03_THREE_FIRST_GAP_AND_FANO_TRIAD_DOSSIER.md) · **[Numerals & Radix](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [Digit 5](NUM_05_FIVE_SECONDARY_OFFSET_AND_COUPLED_LAWS_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
