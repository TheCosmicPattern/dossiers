# Numeral `DIGIT-7` (`7`) — [7,4,3] Hamming Width 7, Reptend Prime 7 * 142857 = 999999, det(X) = 7 & C9(7) = 2

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Numerals & Radix](README.md)** · ← [Digit 6](NUM_06_SIX_REPTEND_PERIOD_AND_SECOND_GAP_DOSSIER.md) \| [Digit 8](NUM_08_EIGHT_EXTENDED_PARITY_CUBE_AND_TOP_ATTAINED_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: Numeral `7` — `[7,4,3]` Fano/Hamming Aperture Width `7`, Reptend Prime Divisor $7 \times 142857 = 999999$, $\det(X) = 7$ & `C9(7) = 2`

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`DIGIT-7`)**: ASCII `'7'` (`0x37`) complements `'H'` (`72`) directly across the binary-cube seam (`0b0110111 ^ 0b1001000 = 0x7F`), unifying `[7,4,3]` Hamming length `7`, `det(X) = 7`, `7 * 142857 = 999999`, and `quantum_context_return` (`|K|=7`).
- **Misunderstanding Addressed**: People routinely assume a multiplicative unit-group homomorphism exists between `(Z/7Z)^x` (order `6`) and `F_8^x` (order `7`), or assume binary reptend period `L_2(p)` bounds decimal period `L_10(p)` from above.
- **Space Bridged**: Bridges `[7,4,3]` Fano parity (`7 = 2^3 - 1`, `det(2I_7 + J_7) = 24^2`), `quantum_context_return` (`|K| = 7`), the length-7 Three-Rulers witness `(128, 81, 7, 5, 73)`, and inverse-Doppler expansion `L_2(7) = 3 -> L_10(7) = 6`.
- **7-Bit Complement & Parity Geometry**: `0x37` ('7') $\oplus \mathtt{0x7F} = \mathtt{0x48}$ ('H'; `55 + 72 = 127`, bit-weights `5 + 2 = 7`) — distinct from carrier exclusion ($E = 2$).
- **Concrete Picture (`DIGIT-7` on `quantum context return`)**: `7 = 2^3 - 1` unites the 7 points and 7 lines of the Fano plane `[7,4,3]`, the 7-state Bloch tomography cross (`E_12 = 0`), the first base-10 full-reptend prime `1/7`, and the canonical length-7 lever witness `(W,M,u,v,C) = (128,81,7,5,73)`.
  - **Reason:** Because `gcd(6, 7) = 1`, `(7, 10)` couples to `[7,4,3]` via coordinate permutation in `Aff(F_7)` (`42 = 6 x 7`), and `73 = 128*5 - 81*7` sits outside `<128,81> U <81,47> U <128,47>` to certify `Delta >= 1`.
  - **Failing Twin:** Looking for a group homomorphism `F_7^x -> F_8^x` yields only the trivial map, and measuring `Z`-basis `(1/2, 1/2)` alone leaves `U = 4` equatorial Bloch aliases unresolved.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Arithmetic · Logic · Description) |
|---|---|---|
| **`DIGIT-7`** | Treats numeral `7` as an unindexed base-10 scalar literal independent of its binary carry/parity seat; measures diagonal `z`-axis populations alone, omitting transverse `(x, y)` phase coherence. | Pairs diagonal `z`-populations with transverse `(x/2, -y/2)` coherence (`U -> 0`); provides the minimal projective plane `PG(2, 2)` (`[7,4,3]`) supporting single-bit error correction and multiplication-free `GF(2^3)` trace contraction. |

- **Minimal Executable Witness (`interaction_constitution:quantum_context_return`, $|K| = 7$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `('quantum', 0, 0, 0)` retains $|H(p)| = 5$ compatible candidates (`1` reference state + **$U = 4$ unresolved aliases**) and leaves **$E = 2$ excluded states** ($U + E = 4 + 2 = 6 = M(x)$), with **$|N(R)| = 8$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 4$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "DIGIT-7"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('quantum', 0, 0, 0)` | `(1/2, 1/2)` | `(0, 0)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('quantum', 1, 0, 0)` | `(1/2, 1/2)` | `(1/2, 0)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('quantum', 0, 0, 1)` | `(1, 0)` | `(0, 0)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('quantum', 0, 0, -1)` | `(0, 1)` | `(0, 0)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`DIGIT-7`) |
|---|---|
| **Identifier & Notation** | `DIGIT-7` (`7`) — **`[7,4,3]` Fano/Hamming Aperture Width `7`, Reptend Prime Divisor $7 \times 142857 = 999999$** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x37` (`55`, `0b0110111`, 4-bit codeword `0111`) $\leftrightarrow$ `0x48` (`72` = `'H'`; `55 + 72 = 127`, bit weight `5 + 2 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:quantum_context_return` ($\lvert K \rvert = 7$, $\lvert H(p) \rvert \in [1, 5]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('quantum', 0, 0, 0)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `7-point Bloch cross (\|K\| = 7), [7,4,3] Fano locus, & orbit (128, 81, 7, 5, 73)` \| **Evaluation**: `O(7) = 7 nonzero syndromes of PG(2, 2), first full-reptend prime m = 7 in base 10` \| **Difference**: `'7' (0x37) ^ 'H' (0x48) == 0x7F; Three-Rulers witness 73 = 128*5 - 81*7 = 47*7 - 128*2 = 47*5 - 81*2` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Heptadic quotient $\lfloor(u + h - 1)/7\rfloor$, remainder $u \bmod 7$, syndrome $L(w) \in \{0..7\}$, and $\nu_7(n)$. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Floor section $V = \{\lfloor 10x/7 \rfloor : 0 \le x < 7\} = \{0, 1, 2, 4, 5, 7, 8\}$ and 4th data seat `7`. |
| **Kernel Residual ($\ker(q; s)$)** | Omits $!V = \{3, 6, 9\}$ in `(7, 10)`; $z$-axis merges 5 equatorial Bloch states (`U = 4, M = 6`). |
| **Annihilator ($C \cdot E = 0$) & Closure** | $3 \times 7$ parity-check matrix $H$ maps $\mathbb{F}_2^7 \to \mathbb{F}_2^3$, annihilating the 16-word `[7,4,3]` code $\ker(H)$. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (adjoin Obs 2 to set $U = 0$; aliases $U=4$, excluded $E=2$, $U+E=6$, forbidden joint pairs $\lvert N(R) \rvert = 8$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Heptadic powers $7^n$, 7-adic valuation $\nu_7(n)$, multiples of seven $7n$, Euclidean quotient staircase $\lfloor 10x/7 \rfloor$ \| **Complementary**: Integers coprime to `7` ($n \bmod 7 \ne 0$), base-10 reptend cycle $d_k(1/7) = (1, 4, 2, 8, 5, 7)$ \| `python3 methodologies/implicative_math_engine.py --lookup "DIGIT-7"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

### Numeral Identity, Nine's-Complement & Constant Census

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `7` (`U+0037` = 55 = `0x37`, 7-bit `0b0110111`, `[7,4,3]` `cw=0x33, syn=3, lead=0x04`, 7-bit complement `0x7F ^ 0x37 = 0x48` = `'H'`)
- **Nine's-Complement ($C_9(d) = 9 - d$) & `(7, 10)` Status**: Under nine's-complement $C_9(x) = 9 - x$, `7` pairs with `2` (`7 + 2 = 9`, symmetric eigenpair `(2 + 7)`). In `W = 142857`, `7` is the terminal 6th digit, since $7 \times 7 = 49 \equiv 9 \pmod{10}$ forces $7 \times 142857$ to terminate in `9`.
- **Physical Constant Character Census (`numeral_character_rows()`, 165 total)**: Appears **15 times** across `numeral_character_rows()`, matching the **7 exact SI defining constants** (vs. 6 recommended estimates), leading digit `'7'` of `'alpha = 7.2973525643e-3'`, and two `'7'`s in `'Delta_nu_Cs = 9192631770'` and `'G_F = 1.1663787e-5'`.

### Five-Axis Scaling Profile (Scale, Phase, Gap Space, Carry Time & Unimodular Matrix)

- **Aperture / Space Scaling ($m = 7$ in `(7, 10)` & `[7,4,3]` Code Length `7`)**: (1) In `(7, 10)`, $m = 7$ is the size of the attained floor section $V = \{\lfloor 10x/7 \rfloor : 0 \le x < 7\} = \{0, 1, 2, 4, 5, 7, 8\}$ (`|V| = 7`), whose $10 \times 10$ circulant matrix $X_{s,t} = 1[(s+t) \bmod 10 \notin \{3,6,9\}]$ has **$\det(X) = 7$** (with complementary $\det(Y) = -3$ and $Y^{-1} = -X^{-1} + J/21$ where $21 = 7 \times 3$); (2) in `[7,4,3]`, $7 = 2^3 - 1$ counts the non-zero vectors of $\mathbb{F}_2^3$, the 7 columns of $H$, the 7 non-zero syndromes, the 7 weight-3 Fano lines, the 7 weight-4 complements, and the **4th free data seat `7`** in `(3, 5, 6, 7)` (and 3rd active bit of `{3, 5, 7}`).
- **Gap-Shift Address Scaling ($q_5 = \lfloor 50/7 \rfloor = 7$)**: At $x = 5$, two omitted gaps (`3` and `6`) lie below $q_5$, shifting $x = 5$ to $y_5 = 5 + \beta_{7,10}(5) = 5 + 2 = 7$.
- **Multiplicative Seam Scaling ($7 \times 142857 = 999999 = 10^6 - 1$)**: In the 7-row cyclic reptend carry table, row $r = 3$ has multiplier **`7`**, carrying $W = 142857$ to $7 W = 999999 = Q = 10^6 - 1$.
- **Calibration & Context Scaling (`quantum_context_return` `|K|=7` & `section_independent_calibration` 7 Target Laws)**: `quantum_context_return` spans `|K| = 7` Bloch states, and `section_independent_calibration` evaluates `7` simultaneous target laws.
- **Matrix Scaling ($H_{16}$ Col 6)**: In `integer_h_prime_matrix()`, `7` is Column 6 (`bits = (1, 1, 1, 0)`, $\nu_7(7) = 1$, the all-ones 3-bit Mersenne column).

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System
**Why `'7'` and `'H'` Are Exact 7-Bit Bitwise Complements Across the 3-Bit / 4-Bit Seam (`'7' ^ 'H' == 0x7F`)**: ASCII `'7'` (`0x37 = 55 = 0b0110111`) has low nibble `0111` (`7`, the three active syndrome bits of $\mathbb{F}_2^3$), while `'H'` (`0x48 = 72 = 0b1001000`, [`LAT-H`](../FIELDS/06_DESCRIPTION/LAT_H_DOSSIER.md), the `[7,4,3]` parity-check matrix $H$) has low nibble `1000` (`8`, the parity bit extending `[7,4,3]` to `[8,4,4]`): `55 + 72 = 127 = 2^7 - 1` (`0x7F`).

### Co-Present Coordinates Across the Shared Scene
In the $10 \times 10$ circulant deck law, $\det(X) = 7$ (attained width) and $\det(Y) = -3$ (omitted width) multiply to $-21$, giving the exact Sherman-Morrison coupling denominator in $Y^{-1} = -X^{-1} + \frac{1}{21}J$.

### Bitwise & Nine's-Complement Involutions
ASCII `'7'` (`0x37 = 55 = 0b0110111`, weight 5) $\oplus$ `'H'` (`0x48 = 72 = 0b1001000`, weight 2) $= \mathtt{0x7F}$ (`55 + 72 = 127`, bit-weight sum `5 + 2 = 7`). On `(7, 10)`, $|V| = 7$ and $|!V| = 3$ satisfy $|V| + |!V| = 10$ and $\det(X) + |\det(Y)| = 7 + 3 = 10$.

## 4. The Length-7 Three-Rulers Witness `(W, M, u, v, C) = (128, 81, 7, 5, 73)`

Starting at $x_0 = 7$ under the compressed step map $T(x) = x/2$ (even) or $(3x + 1)/2$ (odd), the length-$L = 7$ trajectory walks $7 \to 11 \to 17 \to 26 \to 13 \to 20 \to 10 \to 5$ with parity vector $(1, 1, 1, 0, 1, 0, 0)$ ($k = 4$ odd steps). Its affine run class $(W, M, u, v, C) = (128, 81, 7, 5, 73)$ ($128 = 2^7$, $81 = 3^4$) has positive lever mass $\mu = W - M = 128 - 81 = 47 > 0$ and descent $\Delta = u - v = 7 - 5 = 2 \ge 1$, exemplifying the **Three-Rulers Identity** and **Double Semigroup-Gap Descent Law** at rest ([`general_mathematics_continuum.py`](../methodologies/general_mathematics_continuum.py), Pillar 8; [`Q/Q_DOSSIER.md`](../Q/Q_DOSSIER.md)):

$$73 \;=\; W v - M u \;=\; 128 \cdot 5 - 81 \cdot 7 \;=\; 640 - 567,$$

$$73 \;=\; \mu u - W \Delta \;=\; 47 \cdot 7 - 128 \cdot 2 \;=\; 329 - 256,$$

$$73 \;=\; \mu v - M \Delta \;=\; 47 \cdot 5 - 81 \cdot 2 \;=\; 235 - 162.$$

- **Simultaneous Three-Semigroup Gap Witness**: Because $0 < 73 < 81 < 128$ and $47 < 73 < 94 = 2 \cdot 47$, the offset $C = 73$ cannot be written as a non-negative integer combination of any two of the three rulers $(W, M, \mu) = (128, 81, 47)$:

$$73 \;\notin\; \langle 128, 81 \rangle \;\cup\; \langle 81, 47 \rangle \;\cup\; \langle 128, 47 \rangle.$$

- **Omitted Floor-Quotient Count**: In $V_{81, 128} = \{\lfloor 128 x / 81 \rfloor : 0 \le x < 81\} \subset \{0, \dots, 127\}$, the count of omitted integers strictly below $\lfloor 128 \cdot 5 / 81 \rfloor = 7$ is $\lfloor \mu v / M \rfloor = \lfloor 47 \cdot 5 / 81 \rfloor = \lfloor 235 / 81 \rfloor = 2$, matching $\Delta = \lfloor \mu v / M \rfloor - \lfloor C / M \rfloor = 2 - 0 = 2$.

## 5. Guardian Duad-Defect Determinant $\det(2 I_7 + J_7) = 576 = 24^2$ & 7-Point Fano Gram Closure

Across the $7$ points/lines of the `[7,4,3]` Fano design (and duad-incidence complement over $\mathbb{Z}$), the $7 \times 7$ symmetric **Guardian Duad-Defect Matrix** $G_7 = 2 I_7 + J_7$ has spectrum $\{2 + 7 = 9\text{ (mult }1\text{)},\; 2\text{ (mult }6\text{)}\}$, giving an exact square integer determinant:

$$\det(2 I_7 + J_7) \;=\; 2^6(2 + 7) \;=\; 64 \times 9 \;=\; 576 \;=\; 24^2, \qquad (2 I_7 + J_7)^{-1} \;=\; \frac{1}{18}(9 I_7 - J_7).$$

- **Exact Square Discriminant & `S_4` Order Match**: Because $2^6 = 8^2$ and $2 + 7 = 9 = 3^2$, $m = 7$ makes $2^{m-1}(2 + m) = (8 \cdot 3)^2 = 24^2 = \lvert S_4\rvert^2$ a perfect integer square, ensuring rational unimodular square-root normalization and exact Sherman–Morrison inversion over $\mathbb{Z}[1/2, 1/3]$ alongside the `7` nonzero columns of the Standard Model Higgs–Yukawa sign kernel.

## 6. Inverse-Doppler Period Expansion at $p = 7$, Decimal Optimality Modulo `105` & Coprime `6 vs 7` Obstruction

Across the 5 prime divisors $S = \{3, 7, 11, 13, 37\}$ of $10^6 - 1 = 999{,}999$ ([`prime_constants_lenses_and_ideal_splitting.py`](../demonstrators/prime_constants_lenses_and_ideal_splitting.py)), comparing binary reptend period $L_2(p) = \mathrm{ord}_p(2)$ against decimal reptend period $L_{10}(p) = \mathrm{ord}_p(10)$ isolates **`7`** by three exact arithmetic properties:

1. **Unique Binary-to-Decimal Period Expansion (`L_2 = 3 -> L_10 = 6`)**: Modulo $p \in \{3, 11, 13, 37\}$, $10$ lies inside the subgroup $\langle 2 \rangle \subset (\mathbb{Z}/p\mathbb{Z})^\times$, contracting binary periods by ratios $(1/2,\, 1/5,\, 1/2,\, 1/12)$. At **$p = 7$ alone**, $2$ generates the index-2 quadratic-residue subgroup $\{1, 2, 4\}$ ($L_2(7) = 3$) while $10 \equiv 3 \pmod 7$ is a quadratic non-residue ($10 \notin \langle 2 \rangle$), **doubling the period from `3` to `6`** ($L_{10}(7)/L_2(7) = 2$).
2. **Decimal Optimality Modulo `105 = 3 x 5 x 7`**: Prime `7` is the least odd full-reptend prime in base $b \ge 2$ if and only if $b \not\equiv 2 \pmod 3$, $b \not\equiv 2, 3 \pmod 5$, and $b \equiv 3, 5 \pmod 7$, selecting **exact `12` residue classes modulo `105`** (`{10, 19, 24, 31, 40, 45, 54, 61, 66, 75, 94, 96}`, natural density $12/105 = 4/35$) whose **minimum positive integer is $b = 10$**.
3. **Coprime-Order `6 vs 7` Homomorphism Obstruction & `Z/42Z` Affine Walk**: Because $\lvert\mathbb{F}_7^\times\rvert = 6$ and $\lvert\mathbb{F}_8^\times\rvert = 7$ satisfy $\gcd(6, 7) = 1$, every group homomorphism $\mathbb{F}_7^\times \to \mathbb{F}_8^\times$ is trivial; `(7, 10)` couples to `[7,4,3]` via coordinate permutation inside $\mathrm{Aff}(\mathbb{F}_7)$ ($\lvert\mathrm{Aff}(\mathbb{F}_7)\rvert = 42 = 6 \times 7$, traversed as a single $\mathbb{Z}/42\mathbb{Z}$ CRT diagonal orbit) rather than a multiplicative unit-group map.

## 7. Ambiguity Resolution, Boundary Cases & Scope Limits

- **Distinguishability Partition (`interaction_constitution:quantum_context_return`, $|K| = 7$)**: Evaluating Observation 1 at anchor `('quantum', 0, 0, 0)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 5 - 1 = 4$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 2$ states ($M(x) = 6$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = 3$ across $[-5, 3]$):

$$U(x; a) + E(x; a) = 4 + 2 = 6 = M(x), \qquad \frac{4}{6} + \frac{2}{6} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `('quantum', 0, 0, 0)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 4, 2, 0)` (summing to `|K| = 7`) exhibits `E_12(x) = 0` (total union cover `H(p) union H(f) = K` — every state matches at least one observation); `U_min = 0 < U_max = 4` (mixed regular/singular rank-drop seam across `K`). Across the 7-point Bloch cross, Pauli-Z and Pauli-X axes cover the origin so `E_12(x) = 0` at the center (`xor_gap = 1`), while off-axis states jump up to `U = 4` until complementary Pauli readings intersect at `|H(Omega)| = 1`. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: Neither observation alone determines the other; only their joint intersection $H(x; \{0\}) \cap H(x; \{1\})$ closes ambiguity. Out of `15` marginal output combinations, only `7` occur on valid states, leaving **`|N(R)| = 8` impossible joint pairs** (for instance `((1, 0), (1/2, 0)), ((1, 0), (-1/2, 0))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:quantum_context_return` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 8$ inadmissible `(Obs 1, Obs 2)` pairs (`15 - 7 = 8`). Minimal cross-boundary interaction requires `3` bit(s) from Observation 2 ($\lceil \log_2(5) \rceil = 3$ across $U \in [0, 4]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:quantum_context_return` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:quantum_context_return`, Observation 1 fiber size reaches `|H(p)| <= 5` (with `U(x; a) = 4` here and `U <= 4` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:quantum_context_return`).
- **Additional Domain Note**: At `(7, 10)` index $x$, digit `7` is attained inside $V = \{0,1,2,4,5,7,8\}$ via shift $\beta_{7,10}(x)$, while in `integer_h_prime_matrix()` single column values still require the full 16-row unimodular system to invert.
- **Verified Equation Domains**:
  - **`interaction_constitution:quantum_context_return`** (`|K| = 7`, attained joint outputs `|A(R)| = 7`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 3 x 5 = 15`, impossible joint pairs `|N(R)| = 8`): `|H(p)| in [1, 5]`, `|H(f)| in [1, 3]`, `|H(Omega)| in [1, 1]`, `U in [0, 4]`, `M in [6, 6]`, `D in [-5, 3]`. Anchor `('quantum', 0, 0, 0)` -> `Obs 1 = (1/2, 1/2)`, `Obs 2 = (0, 0)` (`|H(p)| = 5`, `E = 2`, `|H(Omega)| = 1`, `U = 4`, `M = 6`, `D = 3`).
  - **`magnetic:section_independent_calibration`** (`|K| = 32`, attained joint outputs `|A(R)| = 32`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 16 x 32 = 512`, impossible joint pairs `|N(R)| = 480`): `|H(p)| in [2, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [1, 1]`, `M in [31, 31]`, `D in [-28, -28]`. Anchor `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` -> `Obs 1 = (2, -10/3, -4/3, -2, -4, 0, 21)`, `Obs 2 = ((1, -5/2, -1, -1, -2, 0, 21/2), (1, -5/6, -1/3, -1, -2, 0, 21/2))` (`|H(p)| = 2`, `E = 30`, `|H(Omega)| = 1`, `U = 1`, `M = 31`, `D = -28`).
  - **`interaction_constitution:alphabet_encoding_return`** (`|K| = 117`, attained joint outputs `|A(R)| = 117`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 67 x 117 = 7839`, impossible joint pairs `|N(R)| = 7722`): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [0, 1]`, `M in [116, 116]`, `D in [-115, -113]`. Anchor `('7', 55)` -> `Obs 1 = ('numeral', 7)`, `Obs 2 = (('DIGIT-7', 'numeral value 7'), ('Numeral', 'digit', '7'), ('discrete-codepoint', 55))` (`|H(p)| = 1`, `E = 116`, `|H(Omega)| = 1`, `U = 0`, `M = 116`, `D = -115`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`DIGIT-7`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 2` excluded (distinct from 7-bit complement `0x7F ^ 0x37 = 0x48` = `'H'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 4` unresolved (`U in [0, 4]`, `U + E = 6 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 8$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 7 \hookrightarrow K'$; 12-bit vector `0xC5B` (`128/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A3_INTERIOR_SLOT`, `A6_HAS_FORBIDDEN_JOINT_PAIRS`, `A10_MULTI_SCENE_ROLE`, `A11_STAIRCASE_OR_SLICE_INVARIANT`; attribute `A2_EVEN_PARITY_INDEX` is `0` here and `1` at [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](../CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md)) |

## 8. Related Dossiers, Closed-Form Sequences & Quick Verification

- **7-Bit Bitwise Complement Partner**: [`LAT-H`](../FIELDS/06_DESCRIPTION/LAT_H_DOSSIER.md) (`0x7F ^ 0x37 = 0x48` = `'H'`)
- **Latin & Concept Counterparts**: [`LAT-H`](../FIELDS/06_DESCRIPTION/LAT_H_DOSSIER.md) (7-bit bitwise complement `'7' ^ 'H' == 0x7F` — parity-check matrix $H$), [`LAT-G`](../FIELDS/04_NUMERALS_AND_CODES/LAT_G_DOSSIER.md) (Catalan $G = 7 \cdot \text{scale}$ in Coupled Constant Law 0), [`LAT-Q`](../FIELDS/03_ARITHMETIC/LAT_Q_DOSSIER.md), [`FOUNDATIONAL-Q`](../Q/Q_DOSSIER.md)
- **Greek Operation Interlocks**: `epsilon` & `kappa` (7-bit Hamming word `0..127`, 7 non-zero syndromes `1..7`), `Pi_prod` (4th prime `7` in `(2,3,5,7)` with primorial `210`), `rho` (`modulus` up to `7`), `Phi` & `phi`
- **Arithmetic & Logical Operators**: `(m, B) = (7, 10)` floor-section & cyclic carry law, `[7,4,3]` 7 columns of $\mathbb{F}_2^3$, $7 \times 142857 = 999999$, $10 \times 10$ circulant determinant $\det(X) = 7$
- **Numeral Atlas & Master Index**: [`00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md`](00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Primary Integer & Combinatorial Invariants**: Heptadic powers $7^n$, 7-adic valuation $\nu_7(n)$, multiples of seven $7n$, Euclidean quotient staircase $\lfloor 10x/7 \rfloor$
- **Complementary & Kernel Invariants**: Integers coprime to `7` ($n \bmod 7 \ne 0$), base-10 reptend cycle $d_k(1/7) = (1, 4, 2, 8, 5, 7)$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('quantum', 0, 0, 0)` in `interaction_constitution:quantum_context_return` ($|K| = 7$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 5$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:quantum_context_return`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`DIGIT-7`)**: What observable $O(\text{role}; x)$ and variation law does `DIGIT-7` evaluate on `interaction_constitution:quantum_context_return`, and how does its 7-bit mirror `0x7F ^ 0x37` differ from carrier exclusion?
4. **Length-7 Three-Rulers & Semigroup-Gap Check**: For $x_0 = 7$ along parity vector $(1, 1, 1, 0, 1, 0, 0)$, what are $(W, M, u, v, C)$, $\mu = W - M$, and why does $73 \notin \langle 81, 47 \rangle \cup \langle 128, 47 \rangle$ certify descent $\Delta \ge 1$?
5. **Guardian Duad-Defect Determinant $\det(2 I_7 + J_7)$**: Evaluate $\det(2 I_7 + J_7)$ and $(2 I_7 + J_7)^{-1}$, and explain why $576 = 24^2$ is a perfect square.
6. **Inverse-Doppler `7` & Modulo-`105` Optimality Check**: Why does $p = 7$ expand binary period $L_2 = 3$ to decimal period $L_{10} = 6$ while $\{3, 11, 13, 37\}$ contract, and what is the smallest base $b \ge 2$ where `7` is the least odd full-reptend prime?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 5 - 1 = 4$ and $E(x; a) = |K| - |H(p)| = 7 - 5 = 2$, with $4 + 2 = 6 = M(x)$ (`4/6 + 2/6 = 1`).
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 15$ marginal grid combinations, $|A(R)| = 7$ occur, leaving **$|N(R)| = 8$** impossible joint output pairs.
- **Answer 3**: `DIGIT-7` evaluates `O(7) = 7 nonzero syndromes of PG(2, 2), first full-reptend prime m = 7 in base 10` with variation law `'7' (0x37) ^ 'H' (0x48) == 0x7F; Three-Rulers witness 73 = 128*5 - 81*7 = 47*7 - 128*2 = 47*5 - 81*2`. Its 7-bit ASCII mirror is `0x7F ^ 0x37 = 0x48` (`72` = `'H'`, `55 + 72 = 127`, bit weight `5 + 2 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 2`) depends strictly on the declared domain $K$.
- **Answer 4**: $(W, M, u, v, C) = (128, 81, 7, 5, 73)$ with $\mu = 47$ and $\Delta = 7 - 5 = 2$; since $73 < 81 < 128$ and $47 < 73 < 94$, $73$ lies outside all three pairwise numerical semigroups, which is equivalent to $\Delta = \lfloor 47 \cdot 5 / 81 \rfloor - \lfloor 73 / 81 \rfloor = 2 \ge 1$.
- **Answer 5**: On $\mathrm{span}(\mathbf{1}_7)$, $2 I_7 + J_7$ has eigenvalue $2 + 7 = 9 = 3^2$, and on $\mathbf{1}_7^\perp$ (dimension $6$) it has eigenvalue $2$ with multiplicity $6$ ($2^6 = 64 = 8^2$), giving $\det(2 I_7 + J_7) = 9 \cdot 64 = 576 = 24^2$ and inverse $\frac{1}{2}(I_7 - \frac{1}{9}J_7) = \frac{1}{18}(9 I_7 - J_7)$.
- **Answer 6**: Modulo $7$, $\langle 2 \rangle = \{1, 2, 4\}$ has order $3$ whereas $10 \equiv 3 \notin \langle 2 \rangle$ is a primitive root of order $6$ ($L_{10}/L_2 = 2$), unlike $\{3, 11, 13, 37\}$ where $10 \in \langle 2 \rangle$; solving $b \not\equiv 2 \pmod 3$, $b \not\equiv 2, 3 \pmod 5$, and $b \equiv 3, 5 \pmod 7$ yields `12` classes modulo `105` with minimum $b = 10$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Digit 6](NUM_06_SIX_REPTEND_PERIOD_AND_SECOND_GAP_DOSSIER.md) · **[Numerals & Radix](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [Digit 8](NUM_08_EIGHT_EXTENDED_PARITY_CUBE_AND_TOP_ATTAINED_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
