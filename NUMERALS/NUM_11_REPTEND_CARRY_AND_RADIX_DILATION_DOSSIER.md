# Numeral `NUM-REPTEND-RADIX` (`142857 / 999999 / 369`) — Reptend 142857, Cyclic Carry Recurrence, {3, 6, 9} Gap Triad & Multi-Radix Ladder

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Numerals & Radix](README.md)** · ← [Hex 0..F / G](NUM_10_HEX_AND_16_PLACE_DISPLAY_BRIDGE_DOSSIER.md) \| [Numerals Atlas](00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: Reptend, Cyclic Carry, `{3, 6, 9}` Selector & Multi-Radix Dossier (`142857`, $u_j = a_j + 10c_j - c_{j+1}$, $X X^T - 4J = Y Y^T$ & Least-Base $a(n)$)

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`NUM-REPTEND-RADIX`)**: Unifies the cyclic carry record `u_j = a_j + 10c_j - c_{j+1}` across `[10,6,4] <-> [8,4,4] <-> [7,4,3]`, the deck identity `X*X^T - 4J = Y*Y^T`, and the generalized least-companion base sequence `a(n) = 2, 3, 10, 6, 15, 91, ...`, proving `(7,10)` is index `n = 4` in an infinite prime-radix family.
- **Misunderstanding Addressed:** Treating a repeating decimal like `142857` as a base-10 curiosity rather than a cyclic carry coboundary $u_j = a_j + 10 c_j - c_{j+1}$ inside an infinite prime-radix family $a(n)$, or discarding interior carries $(c_1, \dots, c_5)$ when the wrap carry $c_0 = 0$.
- **Space Bridged:** Between raw base-10 digit multiplication $u_j$ and carried display digits $a_j$ (`999,999 = 7 * 142857`), and between `(7, 10)` and arbitrary coprime pairs `(m, b)` + $\log_2 3$ Stern–Brocot convergents.
- **7-Bit Complement & Parity Geometry**: `0x31` ('1') $\oplus \mathtt{0x7F} = \mathtt{0x4E}$ ('N'; `49 + 78 = 127`, bit-weights `3 + 4 = 7`) — distinct from carrier exclusion ($E = 116$).
- **Concrete Picture (`1/7` and the cyclic carries):** The six nonzero remainders of `1/7` in base ten follow `1,3,2,6,4,5`. Their digits are `1,4,2,8,5,7`. At remainder zero the digit is zero. Only `3,6,9` are excluded across all seven starts. Compare the columns of `142857 + 285714` with three copies of `142857`. The raw sums `(3,12,7,15,6,11)` and `(3,12,6,24,15,21)` have carries `(0,1,0,1,0,1)` and `(0,1,0,2,1,2)`. Both display `428571`. The [atlas](00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md) counts the compatible populations.
- **Reason:** Summing $10^{5-j}(u_j - a_j)$ telescopes interior carries $c_1..c_5$ to $0$ and isolates $c_0(10^6 - 1)$, so $c_0$ alone controls wrap while $c_1..c_5$ store the digit-by-digit overflow.
- **Failing Twin:** Permuting 142857 to 142875 changes its value by 18. Keeping the previous output and carries then violates the column equations. Recomputing them gives a valid new calculation. A zero wrap alone cannot select either history.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Arithmetic · Logic · Description) |
|---|---|---|
| **`NUM-REPTEND-RADIX`** | Treats cyclic reptend numerals `142857` (`floor(bx/m)`) as an unindexed scalar representation independent of its modular carry seat; folds case or compatibility glyphs together without recording the omitted case bit or codepoint branch. | Adjoins discrete codepoint and case-posture metadata to glyph family (`U -> 0`); generalizes cyclic carry conservation `u_j = a_j + B*c_j - c_{j+1}` across arbitrary coprime `(m, B)` pairs in multi-radix Residue Number Systems. |

- **Minimal Executable Witness (`interaction_constitution:alphabet_encoding_return`, $|K| = 117$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `('1', 49)` retains $|H(p)| = 1$ compatible candidates (**$U = 0$ unresolved aliases** — active null-alias singleton, so no alias row appears below because Observation 1 already pins this state) and leaves **$E = 116$ excluded states** ($U + E = 0 + 116 = 116 = M(x)$), with **$|N(R)| = 7722$** impossible `(Obs 1, Obs 2)` pairs; here all matches agree on both columns ($U = 0$), while elsewhere up to 1 matches differ on the second (`python3 methodologies/implicative_math_engine.py --lookup "NUM-REPTEND-RADIX"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('1', 49)` | `('numeral', 1)` | `('DIGIT-1', 'Numeral:digit:1', cp=49)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('A', 65)` | `('case-family', 'Latin', 'A')` | `('LAT-A', 'Latin:upper:A', cp=65)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('B', 66)` | `('case-family', 'Latin', 'B')` | `('LAT-B', 'Latin:upper:B', cp=66)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('C', 67)` | `('case-family', 'Latin', 'C')` | `('LAT-C', 'Latin:upper:C', cp=67)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`NUM-REPTEND-RADIX`) |
|---|---|
| **Identifier & Notation** | `NUM-REPTEND-RADIX` (`142857 / 999999 / 369`) — **Reptend, Cyclic Carry, `{3, 6, 9}` Selector** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x31` (`49`, `0b0110001`, 4-bit codeword `1011`) $\leftrightarrow$ `0x4E` (`78` = `'N'`; `49 + 78 = 127`, bit weight `3 + 4 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:alphabet_encoding_return` ($\lvert K \rvert = 117$, $\lvert H(p) \rvert \in [1, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('1', 49)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(m, b, x) with b*r_k = m*d_k + r_{k+1} & Fermat quotient W = (b^(p-1) - 1) / p` \| **Evaluation**: `O(REPTEND; m, b, r) = (floor(b*r/m), (b*r) mod m) generating cyclic reptend digits d_k` \| **Difference**: `Midy complement d_k + d_{k+L/2} = b - 1 when p \| (b^(L/2) + 1); prime-power solvability follows the seam congruence in §4` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Displayed digits $a_j = u_j - 10 c_j + c_{j+1} \in \{0..9\}^6$ with $\mathrm{val}_{10}(a) = \mathrm{val}_{10}(u) - c_0(10^6 - 1)$. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Decimal digit section $0 \le a_j \le 9$ ($c_0 = 0$ on multipliers `1..6`, `a = 999999` at `7`). |
| **Kernel Residual ($\ker(q; s)$)** | Interior carry differences with $c_0=0$ are exactly the kernel of integer place evaluation on the raw differences; the entire cyclic carry map itself has zero integer kernel. |
| **Annihilator ($C \cdot E = 0$) & Closure** | Base-10 evaluation $\mathrm{val}_{10}$ annihilates the 5D interior carry coboundary $\{(10 c_0 - c_1, \dots, 10 c_5 - c_0) : c_0 = 0\}$. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** ($U = 0$ here because all matches on 1 also agree on 2; aliases $U=0$, excluded $E=116$, $U+E=116$, forbidden joint pairs $\lvert N(R) \rvert = 7722$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Reptend cycle $d_k(1/7) = (1, 4, 2, 8, 5, 7)$, repunit seams $10^n - 1$, multiplicative order $\mathrm{ord}_p(10)$, $\log_2 3$ convergent numerators \| **Complementary**: 5-smooth terminating denominators $2^a 5^b$ (zero reptend length), non-primitive-root moduli ($\mathrm{ord}_p(b) < p - 1$) \| `python3 methodologies/implicative_math_engine.py --lookup "NUM-REPTEND-RADIX"` |

An additive quotient with a section gives [exact residual reconstruction](../RESIDUAL/RESIDUAL_DOSSIER.md); a split exact sequence additionally requires an additive section.

### Numeral Identity, Nine's-Complement & Constant Census

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `1` (`U+0031` = 49 = `0x31`, 7-bit `0b0110001`, `[7,4,3]` `cw=0x33, syn=2, lead=0x02`, 7-bit complement `0x7F ^ 0x31 = 0x4E` = `'N'`); `4` (`U+0034` = 52 = `0x34`, 7-bit `0b0110100`, `[7,4,3]` `cw=0x34, syn=0, lead=0x00`, 7-bit complement `0x7F ^ 0x34 = 0x4B` = `'K'`); `2` (`U+0032` = 50 = `0x32`, 7-bit `0b0110010`, `[7,4,3]` `cw=0x33, syn=1, lead=0x01`, 7-bit complement `0x7F ^ 0x32 = 0x4D` = `'M'`); `8` (`U+0038` = 56 = `0x38`, 7-bit `0b0111000`, `[7,4,3]` `cw=0x78, syn=7, lead=0x40`, 7-bit complement `0x7F ^ 0x38 = 0x47` = `'G'`); `5` (`U+0035` = 53 = `0x35`, 7-bit `0b0110101`, `[7,4,3]` `cw=0x34, syn=1, lead=0x01`, 7-bit complement `0x7F ^ 0x35 = 0x4A` = `'J'`); `7` (`U+0037` = 55 = `0x37`, 7-bit `0b0110111`, `[7,4,3]` `cw=0x33, syn=3, lead=0x04`, 7-bit complement `0x7F ^ 0x37 = 0x48` = `'H'`); `3` (`U+0033` = 51 = `0x33`, 7-bit `0b0110011`, `[7,4,3]` `cw=0x33, syn=0, lead=0x00`, 7-bit complement `0x7F ^ 0x33 = 0x4C` = `'L'`); `6` (`U+0036` = 54 = `0x36`, 7-bit `0b0110110`, `[7,4,3]` `cw=0x34, syn=2, lead=0x02`, 7-bit complement `0x7F ^ 0x36 = 0x49` = `'I'`); `9` (`U+0039` = 57 = `0x39`, 7-bit `0b0111001`, `[7,4,3]` `cw=0x19, syn=6, lead=0x20`, 7-bit complement `0x7F ^ 0x39 = 0x46` = `'F'`)
- **Nine's-Complement ($C_9(d) = 9 - d$) & `(7, 10)` Status**: The 6 digits of `W = 142857` form $V \setminus \{0\} = \{1, 2, 4, 5, 7, 8\}$, splitting into 3 nine's-complement pairs `(1,8), (4,5), (2,7)` (`142 + 857 = 999`, Midy's theorem), while the complementary 4 digits `{0, 3, 6, 9}` split into `{0}` ($\in V$) and $!V = \{3, 6, 9\}$, forming the 2 antisymmetric pairs `(3 - 6)` and `(0 - 9)` of the $C_9$ eigenbasis.
- **Physical Constant Character Census (`numeral_character_rows()`, 165 total)**: In `numeral_character_rows()`, every one of the 13 physical constants (`Delta_nu_Cs` through `G_F`) is stored as an exact untruncated decimal string parsed rationally over 165 positional occurrences `(name, position)`.

### Five-Axis Scaling Profile (Scale, Phase, Gap Space, Carry Time & Unimodular Matrix)

- **Placewise Cyclic Carry Scaling (7-Row Reptend Carry Table)**: For any 6-place raw vector $u = (u_0, \dots, u_5)$, displayed digits $a = (a_0, \dots, a_5)$, and cyclic carry $c = (c_0, \dots, c_5)$ (indices $\bmod 6$), $u_j = a_j + 10 c_j - c_{j+1}$ and $\mathrm{val}_{10}(u) = \sum_{j=0}^5 u_j 10^{5-j} = \mathrm{val}_{10}(a) + c_0\,(10^6 - 1)$. For row $r$ add the digit blocks for indices $r,r+1$ before carrying, with zero blocks at indices 0 and 7 and the ordinary repeating digits of $i/7$ otherwise. The multiplier gives the value in units of 142857. Across the 7 rows $r = 0..6$: `r=0`: `u=(1,4,2,8,5,7), c=000000, mult=1, a=142857`; `r=1`: `u=(3,12,7,15,6,11), c=010101, mult=3, a=428571`; `r=2`: `u=(6,10,13,12,8,5), c=011100, mult=5, a=714285`; `r=3`: `u=(9,9,9,9,9,9), c=000000, mult=7, a=999999`; `r=4`: `u=(12,8,5,6,10,13), c=100011, mult=9 -> 2 + 7 c_0, a=285714`; `r=5`: `u=(15,6,11,3,12,7), c=101010, mult=11 -> 4 + 7 c_0, a=571428`; `r=6`: `u=(8,5,7,1,4,2), c=000000, mult=6, a=857142`.
- **Circulant Deck Matrix Scaling ($10 \times 10$ Mod-10 Incidence Law)**: On the $10 \times 10$ modulo-10 addition table, let $X_{s,t} = 1[(s+t) \bmod 10 \notin \{3,6,9\}]$ (row sum `7`) and $Y = J - X$ (row sum `3`). Then $X X^T - 4 J = Y Y^T$, $\det(X) = 7$, $\det(Y) = -3$, and $Y^{-1} = -X^{-1} + \frac{1}{21} J$.
- **Multi-Radix Family Scaling (Least-Base Index Sequence $a(n)$ & 33 Charts)**: The `(7, 10)` construction generalizes to all odd primes $p_n = \mathrm{prime}(n)$ ($n \ge 2$): the least base $b = a(n) \ge 2$ with $p_n$ as least odd full-reptend prime gives $a(n) = 2, 3, 10, 6, 15, 91, 21, 120, 55, \dots$ ($a(4) = 10$ at $p_4 = 7$), and `check_pi_dissolution` verifies `33` charts across `7` radices.

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System
**How the Carry Coboundary $10 c_j - c_{j+1}$ Telescopes Under Base-10 Evaluation**: Multiplying $u_j = a_j + 10 c_j - c_{j+1}$ by $10^{5-j}$ and summing over $j = 0..5$ cancels every interior carry $c_1, c_2, c_3, c_4, c_5$ telescopically ($10 \cdot 10^{5-j} c_j - 10^{5-(j-1)} c_j = 0$), leaving **only the wrap-around seam term $c_0(10^6 - 1) = c_0 Q$**, so $c_0 = 1$ emits one exact quantum $Q = 999999 = 7W$.

### Co-Present Coordinates Across the Shared Scene
Unifies modulo remainders `a_j` ([`MOD_DOSSIER.md`](../MOD/MOD_DOSSIER.md)), floor quotients `c_j` ([`Q_DOSSIER.md`](../Q/Q_DOSSIER.md)), affine volume $V_7(d, x, h)$ ([`R_DOSSIER.md`](../R/R_DOSSIER.md)), and coboundary residuals $10 c_j - c_{j+1}$ ([`RESIDUAL_DOSSIER.md`](../RESIDUAL/RESIDUAL_DOSSIER.md)) in one 6-place decimal mechanism.

### Bitwise & Nine's-Complement Involutions
On the $10 \times 10$ deck, $X + Y = J$ (attained + omitted = all-ones $J$), $X X^T - Y Y^T = 4 J$, $\det(X) = +7$, $\det(Y) = -3$, and $Y^{-1} = -X^{-1} + \frac{1}{21} J$.

## 4. Which carries can be recovered from a closed sequence?

For a cyclic carry record write $d_j=u_j-a_j$. Allow the actual place multipliers $b_j$ to vary instead of assuming decimal throughout. The simultaneous equations $d_j=b_jc_j-c_{j+1}$ are indexed cyclically. Choose any place as zero for elimination; substitution gives

$$c_L=P c_0-R,\quad P=\prod_{j=0}^{L-1}b_j,\quad R=\sum_{j=0}^{L-1}d_j\prod_{i=j+1}^{L-1}b_i.$$

Closing the sequence ($c_L=c_0$) requires $(P-1)c_0=R$. For integer carries and $P\ne1$, there is exactly one solution iff $P-1$ divides R. For $P=1$, closure requires $R=0$ and every initial carry works. Once that coordinate is fixed, the remaining equations determine all others without division; no place is intrinsically an initial state. In radix B this recovers the familiar seam $P-1=B^L-1$; the integer cokernel is cyclic of that order, because R modulo $P-1$ is onto (the coefficient of the last d is one) and its kernel is exactly the set of attainable differences.

**Over residues modulo M**, set $g=\gcd(M,P-1)$. There are precisely g carry records if $g\mid R$, and none otherwise. The solutions of the one-variable congruence form a coset of the kernel of multiplication by $P-1$. Each solution extends uniquely around the cycle. This count is independent of the place chosen for elimination and allows nonunit place multipliers. Positivity and digit bounds, when required, further restrict integer carries.

For the adjacent rotations $142857+285714$, the raw digits $(3,12,7,15,6,11)$ and displayed digits $(4,2,8,5,7,1)$ give $d=(-1,10,-1,10,-1,10)$ and $R=0$. The unique integer carries are $(0,1,0,1,0,1)$, even though the seam carry vanishes. Modulo seven the product $10^6$ is one, so all seven initial carries satisfy closure; modulo five the same record has just one solution. A one-unit change to the final difference defeats closure modulo seven.

These simultaneous coefficient relations are a special case of the [general modular equation theorem](https://github.com/TheCosmicPattern/axioms/blob/main/axioms/residual_closure.md#which-joint-relations-determine-a-target). Elimination can begin anywhere on the cycle. Compare the [pose problem](https://github.com/TheCosmicPattern/notes/blob/main/notes/E3_SLAM_HOLONOMY_BRIEF.md), where freely acting group relations have a different compatibility test.

**What is the parity of an exact seam, rather than a modular carry?** Write $D=P-1\ne0$. For any modulus $m\ge2$, the exact closure and initial carry residue are determined by $R\bmod m|D|$: the residue is $Dc_0\bmod m|D|$ for exactly one $c_0\bmod m$ if $D\mid R$, and there is no integer carry otherwise. In particular parity of $c_0$ follows from $R\bmod2|D|$: residues $0,|D|$ give even and odd respectively, while every other residue excludes exact closure. This uses no numerical order of the original digits and works for signed differences.

If only the differences modulo $m$ are given, every modular carry solution has an integer realization for some compatible exact differences: keep all but the last difference fixed and change the last by the multiple of $m$ needed to make $R=Dc_0$. Thus exactly $g=\gcd(m,D)$ different carry residues remain when modular closure is possible and no further digit restrictions are supplied. Distinguishing them requires exactly g additional labels on that scene. The stronger seam residue above does so; following the equations then determines all other carry residues. At $b=3,L=1$ the exact difference can be 0, 2 or 4, giving carries 0, 1 or 2 although every difference reads even; the difference 1 gives no integer carry. At $b=10,L=1$, difference 1 even admits a modular solution for $m=2$ while $9c=1$ excludes every integer carry. If $P=1$, exact closure instead requires $R=0$ and leaves the initial carry free. The exact and modular records retain different information. See the [exact lift criterion](https://github.com/TheCosmicPattern/axioms/blob/main/axioms/residual_closure.md#which-residue-patterns-have-an-exact-realization).

### Which transitions disappear at the seam?

Fix integer place multipliers, even allowing zero. Hold the starting carry fixed and read the terminal carry. Two unrestricted integer difference records give the same reading exactly when

$$
d'_j-d_j=b_j h_j-h_{j+1},\qquad h_0=h_L=0.
$$

Subtract the carry recurrences to obtain $h_j=c'_j-c_j$. Conversely any such displacement gives the second path by adding $h$ to the first. The displacement is unique by forward substitution. Reading further cuts simply sets $h$ to zero there. Thus if $r$ interior cuts are observed, every nonempty fibre is a translate of a free lattice of rank $L-1-r$. No division by a place multiplier enters.

A unit change at a hidden time $i$ changes just two adjacent differences by $-1,b_i$. For any set of hidden cuts these moves form an integral basis. Even a zero multiplier leaves the preceding change visible in the record. Digit bounds intersect this lattice and can remove moves. The rank statement concerns the unrestricted differences.

### Every place as a seam

Write $R_j$ for the weighted difference over a full turn beginning at $j$. The same record gives

$$
R_{j+1}=b_j R_j-(P-1)d_j .
$$

Indeed the outgoing first term of $b_jR_j$ contributes $Pd_j$ and the incoming last term of $R_{j+1}$ contributes $d_j$. The remaining terms coincide. When $P\ne1$, exact closure therefore recovers **every** carry as $c_j=R_j/(P-1)$. Divisibility at one cut propagates all the way around, even across zero multipliers. When $P=1$, every multiplier is a unit and the free seam propagates by the original recurrence. In either case a vanishing $R_j$ alone need not erase an interior transition. [Compare the distinct histories at a shared endpoint](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#how-multiple-scenes-participate-in-one-investigation).

## 5. Prime-Radix Reptend Ladder $a(n)$ & Exact Integer Convergents/Mediants of $\log_2 3$

Both cyclic reptend division ($1/p_n$ in the least base with $p_n$ as least odd full-period prime, $a(n) = 2, 3, 10, 6, 15, 91, \dots$) and dyadic-versus-ternary affine run staircases ($W = 2^p$, $M = 3^q$) satisfy the same exact-integer Euclidean floor staircase $q(M, W; x) = \lfloor W x / M \rfloor$ without floating-point approximation ([`general_mathematics_continuum.py`](../methodologies/general_mathematics_continuum.py), Pillars 1, 2 & 8; [`Q/Q_DOSSIER.md`](../Q/Q_DOSSIER.md)):

| Rational Ratio $p / q$ | Classification in $\log_2 3$ Stern-Brocot Tree | Exact Scales $(W = 2^p,\; M = 3^q)$ | Signed Lever Mass $\mu = 2^p - 3^q$ | Staircase / Prime-Radix Reptend Connection |
|---|---|---|---|---|
| `1 / 1` | 1st convergent (`[1]`) | `(2, 3)` | **`-1`** | Single odd step expands ($2 < 3$; $a(2) = 2$ for $p_2 = 3$) |
| `2 / 1` | 2nd convergent (`[1; 1]`) | `(4, 3)` | **`+1`** | First positive-mass staircase ($4 - 3 = 1$; $a(3) = 3$ for $p_3 = 5$) |
| `3 / 2` | 3rd convergent (`[1; 1, 1]`) | `(8, 9)` | **`-1`** | Catalan pair $3^2 - 2^3 = 1$ (decimal ceiling `9` vs. `[8,4,4]` cube `8`) |
| `7 / 4` | Intermediate `(2+5)/(1+3)` | `(128, 81)` | **`+47`** | Hosts length-7 Three-Rulers witness `(128, 81, 7, 5, 73)` ($x_0 = 7$) |
| `8 / 5` | 4th convergent (`[1; 1, 1, 2]`) | `(256, 243)` | **`+13`** | Byte scale $2^8 = 256$ clears $3^5 = 243$ by $\mu = 13$ ($p_6 = 13$, $a(6) = 15$) |
| `11 / 7` | Mediant `(3+8)/(2+5)` | `(2048, 2187)` | **`-139`** | 7 odd steps exceed $2^{11}$; positive closure at $2^{12} = 4096$ ($\mu = +1909$) |
| `19 / 12` | 5th convergent (`[1; 1, 1, 2, 2]`) | `(524288, 531441)` | **`-7153`** | 12-tone Pythagorean comma ($2^{19} < 3^{12}$; $\mathrm{lcm}(3,4,6) = 12$) |
| `27 / 17` | Mediant `(8+19)/(5+12)` | `(134217728, 129140163)` | **`+5077565`** | Positive mediant aperture at $q = 17$ ($p_7 = 17$, least reptend base $a(7) = 91$) |
| `65 / 41` | 6th convergent (`[1; 1, 1, 2, 2, 3]`) | $(2^{65},\; 3^{41})$ | **`+420491770248316829`** | Positive convergent ($p_{13} = 41$, least reptend base $a(13) = 399$) |
| `84 / 53` | 7th convergent (`[1; 1, 1, 2, 2, 3, 1]`) | $(2^{84},\; 3^{53})$ | **`-40432553845953101497907`** | Denominator `53` equals the `(7, 10)` Frobenius number $7 \cdot 10 - 7 - 10 = 53$ |

Across the convergent sequence `1/1, 2/1, 3/2, 8/5, 19/12, 65/41, 84/53, 485/306`, the exact integer difference $\mu = 2^p - 3^q$ alternates strictly in sign (`-, +, -, +, -, +, -, +`), while whenever $\mu = 2^p - 3^q > 0$, the floor staircase $\lfloor 2^p x / 3^q \rfloor$ omits $\mu$ values in $\{0, \dots, 2^p - 1\}$ just as $\lfloor 10 x / 7 \rfloor$ omits $10 - 7 = 3$ values `{3, 6, 9}` in $\{0, \dots, 9\}$ ($a(4) = 10$ at $p_4 = 7$).

## 6. 5-Prime Cyclotomic Monoid $M_{\{3,7,11,13,37\}}$, Klein-$V_4$ `16 x 4` Divisor Split, Euler-Mass Peeling & Base-`13` Prime Democracy

Factoring $10^6 - 1 = 999{,}999 = \Phi_1(10)\Phi_2(10)\Phi_3(10)\Phi_6(10) = 9 \times 11 \times 111 \times 91 = 3^3 \cdot 7 \cdot 11 \cdot 13 \cdot 37$ (`9 + 11 + 91 = 111 = 3 x 37`) connects four exact multi-radix invariants ([`prime_constants_lenses_and_ideal_splitting.py`](../demonstrators/prime_constants_lenses_and_ideal_splitting.py)):

1. **Ordered 5-Prime Smooth Monoid Positions (`278` & `477`)**: In the ascending free commutative monoid $M_S = \{3^a 7^b 11^c 13^d 37^e\}$, 1-indexed position **`278`** equals **`142,857`** and position **`477`** equals **`999,999`**.
2. **Non-Isomorphic 64-Element Lattices & Klein-$V_4$ `16 x 4` Cosets**: While the 6-cell Boolean subset lattice $B_6$ has $\mu_{B_6}(0,1) = +1$, the 64-divisor lattice $D_{999999} \cong [0,3] \times \{0,1\}^4$ has $\mu(999{,}999) = 0$ ($3^3 \mid 999{,}999$); parity map $d \mapsto ((v_7(d) \oplus v_{13}(d)) \bmod 2,\, (v_3(d) \oplus v_{37}(d)) \bmod 2) \in V_4$ partitions all `64` divisors into **`16 + 16 + 16 + 16`**, with `(0, 0)` equal to the `16` subset products of $(9, 11, 111, 91)$.
3. **Top-Prime Peeling Inverse of Euler's Reciprocal Mass & Wieferich Lift Obstruction**: $M(S) = \prod_{p \in S}\frac{p}{p-1} = \frac{37{,}037}{17{,}280}$ uniquely determines $S$ via iterative top-prime peeling $p_{\max}(S) = p_{\max}(\mathrm{num}(M))$, while prime-power carry solvability is determined by the weighted seam congruence in §4 (with $\Phi_7(3) = 1093$ the smallest base-2 Wieferich prime, $2^{1092} \equiv 1 \pmod{1093^2}$).
4. **Base-`13` Terminal-Digit Prime Democracy**: Primes $> b$ occupy all $b - 1$ nonzero last digits if and only if $b$ is prime (`12/12` in Base `13`, where $3/13 = 0.3_{13},\, 10/13 = 0.\mathrm{A}_{13},\, 39 = 30_{13},\, 137 = \mathrm{A7}_{13}$, vs. `4/9` `{1,3,7,9}` in composite Base `10`).

## 7. Ambiguity Resolution, Boundary Cases & Scope Limits

- **Distinguishability Partition (`interaction_constitution:alphabet_encoding_return`, $|K| = 117$)**: Evaluating Observation 1 at anchor `('1', 49)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 1 - 1 = 0$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 116$ states ($M(x) = 116$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -115$ across $[-115, -113]$):

$$U(x; a) + E(x; a) = 0 + 116 = 116 = M(x), \qquad \frac{0}{116} + \frac{116}{116} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`)**. At `('1', 49)` the counts agreeing on both, 1 alone, 2 alone and neither are `(1, 0, 0, 116)` out of `|K| = 117`, with `U_1(x) = 0` (agreement on 1 implies agreement on 2 here), `U_2(x) = 0` (agreement on 2 implies agreement on 1 here). Case groups have 50 doubletons and 17 singletons including final sigma. Inscriptions distinguish all 117 entries. Case changes need not flip the same bits. Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`).
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Agreement on 2 implies agreement on 1 throughout. Agreement on 1 permits different values of 2 somewhere in this table. Out of `7839` marginal output combinations, only `117` occur on valid states, leaving **`|N(R)| = 7722` impossible joint pairs** (for instance `(('numeral', 1), (('LAT-A', 'Channel Admission, Coordinate Frame Datum & Case Bit Split'), ('Latin', 'upper', 'A'), ('discrete-codepoint', 65))), (('numeral', 1), (('LAT-A', 'Channel Admission, Coordinate Frame Datum & Case Bit Split'), ('Latin', 'lower', 'A'), ('discrete-codepoint', 97)))`).
- **Shared record**: At most 2 distinct joint records agree on Observation 1 and at most 1 on Observation 2. With either column available at decoding, one code for the records needs exactly 2 labels (1 fixed-width bit). See SCENE §1.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:alphabet_encoding_return` (explicit operator annihilator in Section 2).
- **Occurrences**: Each of the 117 records occurs once in this table.
- **Additional Domain Note**: In the 6-place cyclic carry recurrence $u_j = a_j + 10c_j - c_{j+1}$, interior carries $c_1..c_5$ can be nonzero even when wrap carry $c_0 = 0$, and reducing modulo `999999` conflates the whole seam $7 \times 142857 = 999999$ with zero.
- **Verified Equation Domains**:
  - **`interaction_constitution:alphabet_encoding_return`** (`|K| = 117`, attained joint outputs `|A(R)| = 117`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 67 x 117 = 7839`, impossible joint pairs `|N(R)| = 7722`): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [0, 1]`, `M in [116, 116]`, `D in [-115, -113]`. Anchor `('1', 49)` -> `Obs 1 = ('numeral', 1)`, `Obs 2 = (('DIGIT-1', 'numeral value 1'), ('Numeral', 'digit', '1'), ('discrete-codepoint', 49))` (`|H(p)| = 1`, `E = 116`, `|H(Omega)| = 1`, `U = 0`, `M = 116`, `D = -115`).
  - **`magnetic:section_independent_calibration`** (`|K| = 32`, attained joint outputs `|A(R)| = 32`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 16 x 32 = 512`, impossible joint pairs `|N(R)| = 480`): `|H(p)| in [2, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, `U in [1, 1]`, `M in [31, 31]`, `D in [-28, -28]`. Anchor `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` -> `Obs 1 = (2, -10/3, -4/3, -2, -4, 0, 21)`, `Obs 2 = ((1, -5/2, -1, -1, -2, 0, 21/2), (1, -5/6, -1/3, -1, -2, 0, 21/2))` (`|H(p)| = 2`, `E = 30`, `|H(Omega)| = 1`, `U = 1`, `M = 31`, `D = -28`).
  - **`interaction_constitution:finite_return`** (`|K| = 5`, attained joint outputs `|A(R)| = 5`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 3 x 3 = 9`, impossible joint pairs `|N(R)| = 4`): `|H(p)| in [1, 2]`, `|H(f)| in [1, 2]`, `|H(Omega)| in [1, 1]`, `U in [0, 1]`, `M in [4, 4]`, `D in [-3, -1]`. Anchor `('return', 0, 0, 0)` -> `Obs 1 = 0`, `Obs 2 = 0` (`|H(p)| = 2`, `E = 3`, `|H(Omega)| = 1`, `U = 1`, `M = 4`, `D = -1`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`NUM-REPTEND-RADIX`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 116` excluded (distinct from 7-bit complement `0x7F ^ 0x31 = 0x4E` = `'N'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 0` here. All matches on 1 agree on 2. Domain range `U in [0, 1]`, `U + E = 116 = M(x)` |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 7722$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Joint agreement** | All occurrences with the same recorded values $H(x; \Omega)$ | Every joint record occurs once. |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 117 \hookrightarrow K'$; 12-bit vector `0x57B` (`256/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`, `A10_MULTI_SCENE_ROLE`; attribute `A2_EVEN_PARITY_INDEX` is `0` here and `1` at [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](../CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md)) |

## 8. Related Dossiers, Closed-Form Sequences & Quick Verification

- **Core `(7, 10)` & Carry Counterparts**: [`EQUIPOISE_DOSSIER.md`](../CONCEPTS/EQUIPOISE_DOSSIER.md) · [`Q_DOSSIER.md`](../Q/Q_DOSSIER.md) · [`MOD_DOSSIER.md`](../MOD/MOD_DOSSIER.md)
- **Latin & Concept Counterparts**: [`EQUIPOISE_DOSSIER.md`](../CONCEPTS/EQUIPOISE_DOSSIER.md) (`{3,6,9}` selectors across `[10,6,4]`, `[8,4,4]`, `[7,4,3]`), [`LAT-W`](../FIELDS/04_NUMERALS_AND_CODES/LAT_W_DOSSIER.md) (`W = 142857`), [`Q_DOSSIER.md`](../Q/Q_DOSSIER.md) (`Q = 999999 = 7W` & least-base $a(n)$), [`LAT-X`](../FIELDS/07_LINGCODE/LAT_X_DOSSIER.md) & [`LAT-Y`](../FIELDS/01_RELATIONS/LAT_Y_DOSSIER.md) ($10 \times 10$ deck matrices $X, Y$)
- **Greek Operation Interlocks**: `rho` (`(b*r) % m` and `(b*r) // m`), `Phi` & `phi` ($\Phi_7(10) = 111111$, $\mathrm{ord}_p(b)$), `kappa` & `epsilon` (gap word `170`, syndrome `1`), `chi`
- **Arithmetic & Logical Operators**: `(7, 10)` gap triad `{3, 6, 9}` at cuts `1/3, 2/3, 1`, `W = 142857`, carry table $u_j = a_j + 10c_j - c_{j+1}$, $10 \times 10$ deck law $X X^T - 4J = Y Y^T$, multi-radix `check_pi_dissolution`
- **Numeral Atlas & Master Index**: [`00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md`](00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Primary Integer & Combinatorial Invariants**: Reptend cycle $d_k(1/7) = (1, 4, 2, 8, 5, 7)$, repunit seams $10^n - 1$, multiplicative order $\mathrm{ord}_p(10)$, $\log_2 3$ convergent numerators
- **Complementary & Kernel Invariants**: 5-smooth terminating denominators $2^a 5^b$ (zero reptend length), non-primitive-root moduli ($\mathrm{ord}_p(b) < p - 1$)

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('1', 49)` in `interaction_constitution:alphabet_encoding_return` ($|K| = 117$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 1$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Joint constraints**: Which agreements force others across `interaction_constitution:alphabet_encoding_return`? How many combinations of the separate values never occur together?
3. **Coordinate Law & 7-Bit Mirror Guard (`NUM-REPTEND-RADIX`)**: What observable $O(\text{role}; x)$ and variation law does `NUM-REPTEND-RADIX` evaluate on `interaction_constitution:alphabet_encoding_return`, and how does its 7-bit mirror `0x7F ^ 0x31` differ from carrier exclusion?
4. **Lifted 5-Tuple `999999 = 7 x 142857` Carry Coboundary Inverse**: Given $u_j - a_j = 10 c_j - c_{j+1}$ ($j = 0..5 \bmod 6$), how does pinning $c_0$ invert $(c_1, c_2, c_3, c_4, c_5)$?
5. **$\log_2 3$ Convergent & Mediant Integer Check**: What are the exact integer differences $2^{11} - 3^7$ at mediant `11/7` and $2^{27} - 3^{17}$ at mediant `27/17`, and how does denominator `53` of convergent `84/53` connect to `(7, 10)`?
6. **Klein-$V_4$ `16 x 4` Divisor Split & Euler-Mass Peeling Check**: Why are $B_6$ and $D_{999999}$ non-isomorphic despite sharing size `64`, how does $V_4$ partition $D_{999999}$, and how is $S = \{3, 7, 11, 13, 37\}$ recovered from $M(S) = 37037/17280$?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 1 - 1 = 0$ and $E(x; a) = |K| - |H(p)| = 117 - 1 = 116$, with $0 + 116 = 116 = M(x)$ (`0/116 + 116/116 = 1`). Here every match on 1 agrees on 2.
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 7839$ marginal grid combinations, $|A(R)| = 117$ occur, leaving **$|N(R)| = 7722$** impossible joint output pairs.
- **Answer 3**: `NUM-REPTEND-RADIX` evaluates `O(REPTEND; m, b, r) = (floor(b*r/m), (b*r) mod m) generating cyclic reptend digits d_k` with variation law `Midy complement d_k + d_{k+L/2} = b - 1 when p | (b^(L/2) + 1); prime-power solvability follows the seam congruence in §4`. Its 7-bit ASCII mirror is `0x7F ^ 0x31 = 0x4E` (`78` = `'N'`, `49 + 78 = 127`, bit weight `3 + 4 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 116`) depends strictly on the declared domain $K$.
- **Answer 4**: Summing $10^{5-j}(u_j - a_j)$ cancels $c_1..c_5$ and pins $c_0 = (\mathrm{val}_{10}(u) - \mathrm{val}_{10}(a)) / 999999$ ($999999 = 7 \times 142857$) FIRST, after which $c_k = 10^k c_0 - \sum_{j=0}^{k-1} 10^{k-1-j}(u_j - a_j)$ ($1 \le k \le 5$) recovers all 5 interior carries uniquely over $\mathbb{Z}$.
- **Answer 5**: At mediant `11/7 = (3+8)/(2+5)`, $2^{11} - 3^7 = 2048 - 2187 = -139 < 0$; at mediant `27/17 = (8+19)/(5+12)`, $2^{27} - 3^{17} = 5077565 > 0$; and `53` is the exact Frobenius number $7 \cdot 10 - 7 - 10 = 53$ of the `(7, 10)` numerical semigroup (`a(4) = 10` at $p_4 = 7$).
- **Answer 6**: $B_6$ is Boolean with $\mu_{B_6}(0,1) = +1$, whereas $3^3 \mid 999{,}999$ gives $D_{999999} \cong [0,3] \times \{0,1\}^4$ with $\mu(999{,}999) = 0$; $((v_7 \oplus v_{13}) \bmod 2, (v_3 \oplus v_{37}) \bmod 2)$ partitions $D_{999999}$ into `4` cosets of `16` (`(0,0)` being the `16` subset products of $(9,11,111,91)$); and peeling $p_{\max}(\mathrm{num}(M))$ step-by-step via $M \leftarrow M \cdot \frac{p_{\max}-1}{p_{\max}}$ extracts `37 -> 13 -> 11 -> 7 -> 3` uniquely.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Hex 0..F / G](NUM_10_HEX_AND_16_PLACE_DISPLAY_BRIDGE_DOSSIER.md) · **[Numerals & Radix](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [Numerals Atlas](00_NUMERAL_PHASE_TIME_SPACE_DILATION_ATLAS.md) →
<!-- COSMIC-NAV-BOTTOM -->
