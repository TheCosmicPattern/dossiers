# Numeral `DIGIT-2` (`2`) — Doubling Scale D(h) = 2A(h) - N, Parity Modulus, Dyadic Growth 2^s & C9(2) = 7

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Numerals & Radix](README.md)** · ← [Digit 1](NUM_01_ONE_UNIT_ATOM_AND_CARRY_SEAM_DOSSIER.md) \| [Digit 3](NUM_03_THREE_FIRST_GAP_AND_FANO_TRIAD_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: Numeral `2` — Universal Doubling Scale of $D(h) = 2A(h) - N$, Parity Modulus $\bmod 2$, Dyadic Slice Growth $2^s$, Truth Word `2` & `C9(2) = 7`

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`DIGIT-2`)**: ASCII `'2'` (`0x32`) complements `'M'` (`modulus / max span`) via `0x7F`: every step of `D(h) = 2*A(h) - N` scales cell counts by `2`, and all binary carry geometry (`x + y = (x^y) + 2(x&y)`) hinges on the base-2 parity shift.
- **Misunderstanding Addressed**: People routinely reduce `D(h)` modulo `2` (collapsing `T_m` to rank `1`) or truncate bosonic Fock modes at finite `N_max` instead of summing even pairs `2*k_j` analytically first.
- **Space Bridged**: Bridges `D(h) = 2*A(h) - N` (`|det T_m| = 2^{m-1}`) and `divmod(x, 2)` half-even complement transfer `T(x) = q_2 + r_2(x + 1)` with exact `O(2^r n)` Bose-Fermi parity-syndrome equivalence.
- **7-Bit Complement & Parity Geometry**: `0x32` ('2') $\oplus \mathtt{0x7F} = \mathtt{0x4D}$ ('M'; `50 + 77 = 127`, bit-weights `3 + 4 = 7`) — distinct from carrier exclusion ($E = 116$).
- **Concrete Picture (`DIGIT-2` on `alphabet encoding return`)**: Numeral `'2'` (`0x32`, singleton `U = 0` in `alphabet_encoding_return`) is the minimal non-unary radix: every integer `x` and its complement `-1 - x` have opposite parity mod `2`, splitting every coordinate into quotient `floor(x/2)` and parity bit `x mod 2`.
  - **Reason:** Summing even pairs `2*k_j` analytically first collapses infinite Fock fibers onto exact 1-bit parity `p_j = q_j/(1+q_j)` with zero cutoff error, and subtracting `D(h) - D(h-1)` before dividing by `2` recovers `nu(m-h)` intact.
  - **Failing Twin:** Truncating bosonic Fock space at `N_max` incurs tail error `O(q_j^{N_max+1})`, and reducing `D(h) mod 2` collapses `T_m` to rank `1` and erases the entire composition `nu`.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Arithmetic · Logic · Description) |
|---|---|---|
| **`DIGIT-2`** | Treats numeral `2` as an unindexed base-10 scalar literal independent of its binary carry/parity seat; folds case or compatibility glyphs together without recording the omitted case bit or codepoint branch. | Adjoins discrete codepoint and case-posture metadata to glyph family (`U -> 0`); characterizes binary carry shifting (`x + y = (x ^ y) + 2*(x & y)`) and signed contrast `D(h) = 2*A(h) - N` across Walsh–Hadamard transforms and bit-serial arithmetic. |

- **Minimal Executable Witness (`interaction_constitution:alphabet_encoding_return`, $|K| = 117$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `('2', 50)` retains $|H(p)| = 1$ compatible candidates (**$U = 0$ unresolved aliases** — active null-alias singleton, so no alias row appears below because Observation 1 already pins this state) and leaves **$E = 116$ excluded states** ($U + E = 0 + 116 = 116 = M(x)$), with **$|N(R)| = 7722$** impossible `(Obs 1, Obs 2)` pairs; at this anchor Observation 1 already isolates a singleton fiber ($U = 0$ null primary aliasing), while Observation 2 resolves multi-state fibers ($U \le 1$) elsewhere on `interaction_constitution:alphabet_encoding_return` (`python3 methodologies/implicative_math_engine.py --lookup "DIGIT-2"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('2', 50)` | `('numeral', 2)` | `('DIGIT-2', 'Numeral:digit:2', cp=50)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('A', 65)` | `('case-family', 'Latin', 'A')` | `('LAT-A', 'Latin:upper:A', cp=65)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('B', 66)` | `('case-family', 'Latin', 'B')` | `('LAT-B', 'Latin:upper:B', cp=66)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('C', 67)` | `('case-family', 'Latin', 'C')` | `('LAT-C', 'Latin:upper:C', cp=67)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`DIGIT-2`) |
|---|---|
| **Identifier & Notation** | `DIGIT-2` (`2`) — **Universal Doubling Scale of $D(h) = 2A(h) - N$, Parity Modulus $\bmod 2$, Dyadic Slice Growth $2^s$** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x32` (`50`, `0b0110010`, 4-bit codeword `0010`) $\leftrightarrow$ `0x4D` (`77` = `'M'`; `50 + 77 = 127`, bit weight `3 + 4 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:alphabet_encoding_return` ($\lvert K \rvert = 117$, $\lvert H(p) \rvert \in [1, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('2', 50)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `('2', 50) in glyph_multiplex_rows (\|K\| = 117) & dyadic split x = 2*q_2(x) + r_2(x)` \| **Evaluation**: `O(2) = ('numeral', 2) (U = 0); W = 2^L binary run scale & signed step chi = 2*kappa - 1` \| **Difference**: `'2' (0x32) ^ 'M' (0x4D) == 0x7F; between x and n(x) = -1 - x, exactly one is divisible by 2` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Doubling map $u \mapsto 2u$, signed lift $\chi = 2\kappa - 1$, parity $x \bmod 2$, and valuation $\nu_2(n)$. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Half-increment inverse $\nu(m-h) = (D(h) - D(h-1)) / 2$ on parity-matched $d_h \equiv d_m \pmod 2$. |
| **Kernel Residual ($\ker(q; s)$)** | Caseless singleton (`U = 0`) on `alphabet_encoding_return`; modulo-2 projection drops $(D(h) - D(h-1))/2$. |
| **Annihilator ($C \cdot E = 0$) & Closure** | Over $\mathbb{F}_2$, $2x = 0$ collapses $T_m \bmod 2$ to rank `1`; integer differences over $\mathbb{Z}$ invert $T_m$. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** ($U = 0$ at anchor (Obs 1 isolates this state; Obs 2 guards singular/coarser folds); aliases $U=0$, excluded $E=116$, $U+E=116$, forbidden joint pairs $\lvert N(R) \rvert = 7722$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Dyadic powers $2^s$, slice term count $L(s) = (s+2)2^{s-1}$, dyadic slice sum $B(s) = s \cdot 2^{s-1}$, 2-adic valuation $\nu_2(n)$ \| **Complementary**: Odd part $n / 2^{\nu_2(n)}$ after stripping all factors of `2`, odd integer progression $2n + 1$ \| `python3 methodologies/implicative_math_engine.py --lookup "DIGIT-2"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

### Numeral Identity, Nine's-Complement & Constant Census

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `2` (`U+0032` = 50 = `0x32`, 7-bit `0b0110010`, `[7,4,3]` `cw=0x33, syn=1, lead=0x01`, 7-bit complement `0x7F ^ 0x32 = 0x4D` = `'M'`)
- **Nine's-Complement ($C_9(d) = 9 - d$) & `(7, 10)` Status**: Under nine's-complement $C_9(x) = 9 - x$, `2` pairs with `7` (`2 + 7 = 9`, symmetric eigenpair `(2 + 7)` with $C_9$-eigenvalue $+1$, pairing the binary and heptadic primes `2` and `7`). In `(7, 10)`, `2` is **attained in $V$ at $x = 2$** (`floor(20/7) = 2`), is the 3rd digit of `W = 142857`, is the least base $a(2) = 2$ for $p_2 = 3$, and under the order-6 `[8,4,4]` truth action $T = (13, 3, 10, 2)$, the parity-extended `(7,10)` gap word `170` maps to **truth word `2`**, orbiting `2, 3, 14, 11, 12, 8`.
- **Physical Constant Character Census (`numeral_character_rows()`, 165 total)**: Appears **16 times** across `numeral_character_rows()`, including leading digit `'2'` of the exact speed of light `c = 299792458`, and in Coupled Constant Laws 0–4 (`2*pi^5`, `2*alpha*epsilon*h*c`, `2*h*Rinfty`, and fixture `pi = 2*scale`).

### Five-Axis Scaling Profile (Scale, Phase, Gap Space, Carry Time & Unimodular Matrix)

- **Contrast / Amplitude Scaling ($D(h) = 2A(h) - N$ & $D(h) - D(h-1) = 2\nu(m-h)$)**: Moving one unit of mass from the complementary prefix ($-1$) into the included suffix ($+1$) shifts the signed balance $D = A - (N - A) = 2A - N$ by **$+1 - (-1) = +2$**; hence $|\det T_m| = 2^{m-1}$, making $T_m$ invertible over every field of characteristic $\ne 2$.
- **Slice / Time Scaling ($2^s$, $L(s) = (s+2)2^{s-1}$, $B(s) = s 2^{s-1}$)**: Advancing $s \mapsto s + 1$ doubles profile count from $2^s$ to $2^{s+1}$, scaling slice term count $L(s) = (s+2)2^{s-1}$ and cumulative start index $B(s) = s \cdot 2^{s-1}$.
- **Fermionic & Bosonic Parity Scaling ($D(h) - D(h-1) \in \{0, 2\}$, $n_r = 2k_r + \epsilon_r$)**: Binary occupations $\nu(r) \in \{0, 1\}$ yield step jumps of `0` or `2` in $D(h)$, while integer occupations $n_r = 2k_r + \epsilon_r$ split into a doubled pair count $2k_r$ plus parity bit $\epsilon_r \in \{0, 1\}$ ($D(n) = 2D(k) + D(\epsilon)$).
- **Space / Matrix Scaling ($H_{16}$ Col 1)**: In `integer_h_prime_matrix()`, `2` is Column 1 (`bits = (0, 1, 0, 0)`, $\nu_2(2) = 1$, all other $\nu_p(2) = 0$).

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System
1. **Null Case-Alias Singleton (`U = 0` on `alphabet_encoding_return`)**: Digit `'2'` lacks case-folding twins in the 117-glyph multiplex (`|H(p)| = 1, U = 0`), contrasting with 2-element Latin/Greek case pairs (`|H(p)| = 2, U = 1`).
2. **Why `2` Is the Exact Doubling Factor of Complementary Counting (`D = A - (N - A) = 2A - N`)**: When a whole of total $N$ partitions into suffix mass $A$ and complementary prefix mass $N - A$, one counter $D = 2A - N$ suffices for both parts, doubling each transferred unit (`+1 - (-1) = +2`), while parity invariance $D(h) \equiv N \pmod 2$ certifies integrality $(D(h) - D(h-1))/2 \in \mathbb{Z}$.

### Co-Present Coordinates Across the Shared Scene
In binary arithmetic, $\mathrm{wt}(x) + \mathrm{wt}(y) - \mathrm{wt}(x \oplus y) = 2\,\mathrm{wt}(x \mathbin{\&} y)$ (`x + y = (x ^ y) + 2*(x & y)`), so `2` measures the exact carry overlap between addition `+` and bitwise XOR `^`.

### Bitwise & Nine's-Complement Involutions
ASCII `'2'` (`0x32 = 50 = 0b0110010`, weight 3) has 7-bit bitwise complement `0x7F ^ 0x32 = 0x4D` (`77 = 'M'`, [`LAT-M`](../FIELDS/05_NOTATION/LAT_M_DOSSIER.md)): `50 + 77 = 127` and bit-weight sum `3 + 4 = 7`. Decimal nine's-complement pairs `2` and `7` (`2 + 7 = 9`).

## 4. 2-Adic Complement Parity Split (`divmod(x, 2)`) & Half-Even Transfer $h(x)$

Under two's-complement inversion $n(x) = -1 - x$, the sum $x + n(x) = -1$ is odd, so **between $x$ and $n(x)$ (`{x, -1 - x}`) exactly one member is divisible by `2`** (`(x % 2 == 0) != (n(x) % 2 == 0)`). Writing $(q_2, r_2) = \mathrm{divmod}(x, 2)$ ($x = 2q_2 + r_2$, $r_2 \in \{0, 1\}$) reveals a branch-free parity transfer law ([`general_mathematics_continuum.py`](../methodologies/general_mathematics_continuum.py), Pillar 8; [`MOD/MOD_DOSSIER.md`](../MOD/MOD_DOSSIER.md)):

$$h(x) \;:=\; \begin{cases} x/2 = q_2 & (r_2 = 0,\; x \text{ even}), \\ n(x)/2 = (-1 - x)/2 = -(q_2 + 1) & (r_2 = 1,\; n(x) \text{ even}), \end{cases}$$

$$T(x) \;=\; x - h(x) \;=\; q_2 + r_2(x + 1), \qquad n(T(x)) \;=\; n(x) + h(x) \;=\; n(q_2) + r_2\,n(x).$$

- **Exact Sum Conservation ($T(x) + n(T(x)) = -1$)**: Moving $h(x)$ out of $x$ and into $n(x)$ preserves the complement invariant $(x - h(x)) + (n(x) + h(x)) = x + n(x) = -1$ at every step.
- **Quotient-Parity Lock ($T(x) \equiv q_2 \pmod 2$)**: Since $x + 1 = 2q_2 + r_2 + 1$, the correction term $r_2(x + 1) = 2 r_2(q_2 + 1)$ is **always an even multiple of `2`** (`0` when $r_2 = 0$, $2(q_2 + 1)$ when $r_2 = 1$), so the next step's parity bit $T(x) \bmod 2$ equals $q_2 \bmod 2$ (bit 1 of $x$) identically.

## 5. Bose–Fermi Parity-Syndrome Equivalence in $O(2^r n)$ With Zero Fock Cutoff Error

Across $n$ independent modes equipped with an $r \times n$ binary parity-check matrix $H \in \mathbb{F}_2^{r \times n}$, decomposing unbounded bosonic occupation numbers $n_j = 2 k_j + \varepsilon_j$ ($k_j \in \mathbb{Z}_{\ge 0},\; \varepsilon_j = n_j \bmod 2 \in \{0, 1\}$) proves an exact **Bose–Fermi Parity-Syndrome Equivalence**:

$$\Pr_{\mathrm{Bose}}\bigl(H n \equiv s \pmod 2\bigr) \;=\; \Pr_{\mathrm{Fermi}}\bigl(H \varepsilon \equiv s \pmod 2\bigr) \qquad (\forall s \in \mathbb{F}_2^r),$$

whenever each mode's odd-occupation probability $p_j = \Pr_{\mathrm{Bose}}(n_j \equiv 1 \pmod 2) = \frac{q_j}{1 + q_j}$ (for geometric thermal weight $q_j^m(1 - q_j)$) matches the Bernoulli/Fermi occupation parameter $p_j = \Pr_{\mathrm{Fermi}}(\varepsilon_j = 1)$.

- **`evaluation order` & Zero Fock Cutoff Error**: Summing the even pair lattice $2 k_j \in 2\mathbb{Z}$ analytically FIRST reduces each infinite bosonic Fock fiber to its exact 1-bit parity marginal $1 - 2 p_j = \frac{1 - q_j}{1 + q_j}$, and applying the $r$-bit Walsh–Hadamard transform NEXT evaluates all $2^r$ syndrome probabilities in **$O(2^r n)$** arithmetic operations with **zero Fock-space truncation error** (whereas truncating each mode at $n_j \le N_{\max}$ before syndrome projection costs $O((N_{\max}+1)^n)$ or introduces tail-cutoff error $O(q_j^{N_{\max}+1})$).

## 6. Ambiguity Resolution, Boundary Cases & Scope Limits

- **Distinguishability Partition (`interaction_constitution:alphabet_encoding_return`, $|K| = 117$)**: Evaluating Observation 1 at anchor `('2', 50)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 1 - 1 = 0$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 116$ states ($M(x) = 116$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -115$ across $[-115, -113]$):

$$U(x; a) + E(x; a) = 0 + 116 = 116 = M(x), \qquad \frac{0}{116} + \frac{116}{116} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`) — Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)**: At anchor `('2', 50)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 0, 0, 116)` (summing to `|K| = 117`) exhibits `U_1(x) = 0` (null primary aliasing at anchor — Obs 1 already isolates this fiber); `U_2(x) = 0` (null reverse aliasing — Obs 2 refines Obs 1 at anchor). Caseless numerals (`0..9`), punctuation, and technical variants (`VAR-*`) already sit at null primary aliasing (`U = 0`, singleton fiber), whereas ordinary Latin and Greek letters form 2-state uppercase/lowercase fibers (`U = 1`, bit-5 `0x20` shift) until Observation 2 restores exact codepoints. Because a contingency cell vanishes, `xor_gap = 1` pair(s) of inhabited disagreement signatures fail Boolean XOR closure.
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Observation 1 leaves unresolved aliases ($U > 0$) that Observation 2 resolves uniquely. Out of `7839` marginal output combinations, only `117` occur on valid states, leaving **`|N(R)| = 7722` impossible joint pairs** (for instance `(('numeral', 2), (('LAT-A', 'Channel Admission, Coordinate Frame Datum & Case Bit Split'), ('Latin', 'upper', 'A'), ('discrete-codepoint', 65))), (('numeral', 2), (('LAT-A', 'Channel Admission, Coordinate Frame Datum & Case Bit Split'), ('Latin', 'lower', 'A'), ('discrete-codepoint', 97)))`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 and Observation 2 on the shared state of `interaction_constitution:alphabet_encoding_return` **first** before taking marginal projections; projecting onto separate marginals before joining discards the common-occurrence index and fabricates $\lvert N(R)\rvert = 7722$ inadmissible `(Obs 1, Obs 2)` pairs (`7839 - 117 = 7722`). Minimal cross-boundary interaction requires `1` bit(s) from Observation 2 ($\lceil \log_2(2) \rceil = 1$ across $U \in [0, 1]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:alphabet_encoding_return` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: At this role's anchor `('2', 50)`, primary aliasing vanishes (`U(x; a) = 0`, `|H(p)| = 1`), forming a regular singleton locus; across other strata of `interaction_constitution:alphabet_encoding_return` where fiber size reaches `|H(p)| <= 2` (`U <= 1`), pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:alphabet_encoding_return`).
- **Additional Domain Note**: Reducing $D(h) \bmod 2$ determines only the parity of total mass $N$, and $T_m \bmod 2$ collapses to rank 1; integer subtraction $D(h) - D(h-1)$ prior to division by `2` is required to recover the profile $\nu$.
- **Verified Equation Domains**:
  - **`interaction_constitution:alphabet_encoding_return`** (`|K| = 117`, attained joint outputs `|A(R)| = 117`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 67 x 117 = 7839`, impossible joint pairs `|N(R)| = 7722`): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [0, 1]`, `M in [116, 116]`, `D in [-115, -113]`. Anchor `('2', 50)` -> `Obs 1 = ('numeral', 2)`, `Obs 2 = (('DIGIT-2', 'numeral value 2'), ('Numeral', 'digit', '2'), ('discrete-codepoint', 50))` (`|H(p)| = 1`, `E = 116`, `|H(Omega)| = 1`, `U = 0`, `M = 116`, `D = -115`).
  - **`interaction_constitution:passive_storage_balance`** (`|K| = 25`, attained joint outputs `|A(R)| = 25`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 6 x 25 = 150`, impossible joint pairs `|N(R)| = 125`): `|H(p)| in [1, 8]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [0, 7]`, `M in [24, 24]`, `D in [-23, -9]`. Anchor `(-2, -1)` -> `Obs 1 = 5/2`, `Obs 2 = ((-1, 3), -1, -1)` (`|H(p)| = 8`, `E = 17`, `|H(Omega)| = 1`, `U = 7`, `M = 24`, `D = -9`).
  - **`interaction_constitution:dependent_constants`** (`|K| = 16`, attained joint outputs `|A(R)| = 16`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 2 x 16 = 32`, impossible joint pairs `|N(R)| = 16`): `|H(p)| in [8, 8]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [7, 7]`, `M in [15, 15]`, `D in [0, 0]`. Anchor `(1/137, 1, 1, 1)` -> `Obs 1 = 1`, `Obs 2 = (1/137, 2/137, 137/2)` (`|H(p)| = 8`, `E = 8`, `|H(Omega)| = 1`, `U = 7`, `M = 15`, `D = 0`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`DIGIT-2`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 116` excluded (distinct from 7-bit complement `0x7F ^ 0x32 = 0x4D` = `'M'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 0` at anchor (**Active Null Alias**: Obs 1 already isolates this state; domain range `U in [0, 1]`, `U + E = 116 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 7722$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 117 \hookrightarrow K'$; 12-bit vector `0xD7F` (`1024/4096` closures, key `A1_PRINTABLE_MIRROR`, `A2_EVEN_PARITY_INDEX`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`, `A11_STAIRCASE_OR_SLICE_INVARIANT`; all 12 specimen attributes active) |

## 7. Related Dossiers, Closed-Form Sequences & Quick Verification

- **7-Bit Bitwise Complement Partner**: [`LAT-M`](../FIELDS/05_NOTATION/LAT_M_DOSSIER.md) (`0x7F ^ 0x32 = 0x4D` = `'M'`)
- **Latin & Concept Counterparts**: [`LAT-M`](../FIELDS/05_NOTATION/LAT_M_DOSSIER.md) (exact 7-bit bitwise complement `'2' ^ 'M' == 0x7F`), [`LAT-D`](../FIELDS/05_NOTATION/LAT_D_DOSSIER.md) ($D = 2A - N$), [`LAT-B`](../FIELDS/02_LOGIC_AND_COMPOSITION/LAT_B_DOSSIER.md) (binary radix $B = 2$)
- **Greek Operation Interlocks**: `psi` (`2 * x + bit`), `chi` (`2 * kappa - 1`, `x % 2 == 0`), `Gamma_overlap` (`wt(x)+wt(y)-wt(x^y) = 2*wt(x&y)`), `nu_p` ($\nu_2(n)$ at $p = 2$), `Pi_prod` (first prime factor `2`)
- **Arithmetic & Logical Operators**: Signed balance `D(h) = 2A(h) - N`, half-increment law `D(h) - D(h-1) = 2*nu(m-h)`, slice powers `(2^s, (s+2)2^(s-1), s*2^(s-1))`, parity remainder `mod 2`
- **Numeral Atlas & Master Index**: [`00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md`](00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Primary Integer & Combinatorial Invariants**: Dyadic powers $2^s$, slice term count $L(s) = (s+2)2^{s-1}$, dyadic slice sum $B(s) = s \cdot 2^{s-1}$, 2-adic valuation $\nu_2(n)$
- **Complementary & Kernel Invariants**: Odd part $n / 2^{\nu_2(n)}$ after stripping all factors of `2`, odd integer progression $2n + 1$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('2', 50)` in `interaction_constitution:alphabet_encoding_return` ($|K| = 117$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 1$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:alphabet_encoding_return`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`DIGIT-2`)**: What observable $O(\text{role}; x)$ and variation law does `DIGIT-2` evaluate on `interaction_constitution:alphabet_encoding_return`, and how does its 7-bit mirror `0x7F ^ 0x32` differ from carrier exclusion?
4. **Complement Parity & `divmod(x, 2)` Transfer Check**: At $x = 7$, which of $\{7, n(7)\}$ is even, what is $h(7)$, and why does $T(x) = q_2 + r_2(x + 1)$ always share the parity of $q_2$?
5. **Bose–Fermi Parity-Syndrome Equivalence**: Why does $\Pr_{\mathrm{Bose}}(H n \equiv s \pmod 2) = \Pr_{\mathrm{Fermi}}(H \varepsilon \equiv s \pmod 2)$ hold with zero Fock cutoff error in $O(2^r n)$?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 1 - 1 = 0$ and $E(x; a) = |K| - |H(p)| = 117 - 1 = 116$, with $0 + 116 = 116 = M(x)$ (`0/116 + 116/116 = 1`). Active null primary aliasing ($U = 0$) isolates this anchor on Observation 1 alone.
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 7839$ marginal grid combinations, $|A(R)| = 117$ occur, leaving **$|N(R)| = 7722$** impossible joint output pairs.
- **Answer 3**: `DIGIT-2` evaluates `O(2) = ('numeral', 2) (U = 0); W = 2^L binary run scale & signed step chi = 2*kappa - 1` with variation law `'2' (0x32) ^ 'M' (0x4D) == 0x7F; between x and n(x) = -1 - x, exactly one is divisible by 2`. Its 7-bit ASCII mirror is `0x7F ^ 0x32 = 0x4D` (`77` = `'M'`, `50 + 77 = 127`, bit weight `3 + 4 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 116`) depends strictly on the declared domain $K$.
- **Answer 4**: $n(7) = -1 - 7 = -8$ is the unique even member, giving $h(7) = -8/2 = -4$ and $T(7) = 7 - (-4) = 11 = 3 + 1(8)$. Because $r_2(x+1) = 2r_2(q_2+1)$ is always even, $T(x) \equiv q_2 \pmod 2$ (`11 % 2 == 3 % 2 == 1`).
- **Answer 5**: Writing $n_j = 2k_j + \varepsilon_j$ annihilates $2 H k \equiv 0 \pmod 2$ identically across all $k \in \mathbb{Z}_{\ge 0}^n$; summing geometric weights over $2k_j$ gives exact odd-parity probability $p_j = q_j/(1 + q_j)$, after which the $2^r$-point Walsh–Hadamard character sum $\frac{1}{2^r}\sum_{u \in \mathbb{F}_2^r}(-1)^{u \cdot s}\prod_{j=1}^n (1 - 2 p_j [u^T H_j = 1])$ computes all $2^r$ syndromes in $O(2^r n)$ with zero truncation error.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Digit 1](NUM_01_ONE_UNIT_ATOM_AND_CARRY_SEAM_DOSSIER.md) · **[Numerals & Radix](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [Digit 3](NUM_03_THREE_FIRST_GAP_AND_FANO_TRIAD_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
