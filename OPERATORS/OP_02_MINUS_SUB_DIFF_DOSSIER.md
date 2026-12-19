# `OP-MINUS` (`-`) — Directed Difference, Unary Negation, Prefix-Complement Subtraction & Coboundary

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Operators & Punctuation](README.md)** · ← [OP-01 ( )](OP_01_PAREN_ENCLOSURE_DOSSIER.md) \| [OP-03 +](OP_03_PLUS_ADD_SUM_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Misunderstanding Addressed, Intuition & Concrete Witness

- **Misunderstanding Addressed:** Treating a differential reading `signal - reference - path` as an absolute potential, or multiplying an affine-biased record `R(x) = alpha*x + beta` by `a` *before* subtracting `beta` (`a*R(x) - beta` vs. `a*(R(x) - beta)`).
- **Space Bridged:** Between a floating differential voltage (`U <= 18` aliases) and its pinned ground `(signal, reference)`, and between complement-conjugated subtraction `~ADD(~a, b)` and affine centering `R(x) - beta`.
- **Concrete Picture (`Floating Voltmeter` & `880 / 1,023` Affine Defect):**
  1. Measuring `signal - reference - path = 0` on `common_reference_return` (`|K| = 125`) leaves `19` states sharing reading `0` (`U = 18` aliases) until `(signal, reference)` pins ground (`(-2, -2)` vs `(-2, -1)`).
  2. In `a*(R(x) - beta) = a*alpha*x`, centering first kills `beta` cleanly; multiplying first (`a*R(x) - beta`) leaves the nonzero defect `(a - 1)*beta`, failing on `880 / 1,023` nonzero prime-base reptend pairs.
- **Reason:** Subtraction annihilates common-mode shifts `(x, y) -> (x + c, y + c)`, while `a` scales `beta` unless `beta` is subtracted first.
- **Failing Twin:** Scaling before centering leaves `(a - 1)*beta != 0` (`880 / 1,023` pairs); masking carry before Kogge–Stone propagation severs multi-bit borrows.
- **7-Bit Complement & Parity Geometry:** `0x2D` (`'-'`) $\oplus \mathtt{0x7F} = \mathtt{0x52}$ (`'R'`; `45 + 82 = 127`, bit-weights `4 + 3 = 7`) — fixed-width bitwise duality, distinct from carrier exclusion ($E = 106$).

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Arithmetic · Logic · Description) |
|---|---|---|
| **`OP-MINUS`** | Evaluates subtraction `a - b` without retaining ground basepoint `(a, b)`, borrow chain, or affine offset centering before multiplication; treats a differential reading as an absolute potential without pinning ground reference and return-path drop. | Pins common-mode ground references alongside `s_k - s_0`, conjugates prefix-carry adders via `~ADD(~a, b)`, and centers affine records before bilinear products. |

- **Minimal Executable Witness (`magnetic:common_reference_return`, $|K| = 125$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `('reference', -2, -2, 0)` retains $|H(p)| = 19$ compatible candidates (`1` reference state + **$U = 18$ unresolved aliases**) and leaves **$E = 106$ excluded states** ($U + E = 18 + 106 = 124 = M(x)$), with **$|N(R)| = 200$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 18$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "OP-MINUS"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('reference', -2, -2, 0)` | `0` | `(-2, -2)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('reference', -2, -1, -1)` | `0` | `(-2, -1)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('reference', -2, -2, -2)` | `2` | `(-2, -2)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('reference', -2, -2, -1)` | `1` | `(-2, -2)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`OP-MINUS`) |
|---|---|
| **Identifier & Notation** | `OP-MINUS` (`-`) — **Directed Difference, Unary Negation, Prefix-Complement Subtraction & Coboundary** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x2D` (`45`, `0b0101101`, 4-bit codeword `0011`) $\leftrightarrow$ `0x52` (`82` = `'R'`; `45 + 82 = 127`, bit weight `4 + 3 = 7`) |
| **Verification Domain ($K$)** | `magnetic:common_reference_return` ($\lvert K \rvert = 125$, $\lvert H(p) \rvert \in [1, 19]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('reference', -2, -2, 0)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(signal, reference, path) in common_reference_return (\|K\| = 125) & prefix-conjugated ~CROSS(M,0,M,0; ~a, b)` \| **Evaluation**: `O(MINUS; sig, ref, path) = sig - ref - path; modular sub ~ADD(~a, b) & centering R(x) - beta` \| **Difference**: `'-' (0x2D) ^ 'R' (0x52) == 0x7F; common shift cancels in sig - ref - path (U <= 18); centering precedes product` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | Directed difference $q_-(x, y) = y - x$, or differential reading `signal - reference - path`. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Zero-reference section $s(d) = (0, d)$ anchoring the subtracted reference at `0`. |
| **Kernel Residual ($\ker(q; s)$)** | The omitted common-mode translation / reference ground $x$ (or `(signal, reference)` in `common_reference_return`, and total mass $N = D(m)$ in $D(h) - D(h-1) = 2\nu(m-h)$). |
| **Annihilator ($C \cdot E = 0$) & Closure** | On any vector space or abelian group, the difference operator $C_- = \begin{pmatrix} -1 & 1 \end{pmatrix}$ annihilates the diagonal common-mode subspace $B_{\mathrm{diag}} = \begin{pmatrix} 1 \\ 1 \end{pmatrix}$ ($C_- B_{\mathrm{diag}} = 0$). \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (joint agreement has $U = 0$; aliases $U=18$, excluded $E=106$, $U+E=124$, forbidden joint pairs $\lvert N(R) \rvert = 200$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Canonical alternating signed integers $a_n = (-1)^{n+1}\lfloor(n+1)/2\rfloor$ ($0, 1, -1, 2, -2, \dots$), non-divisor count $n - \tau(n)$, and Euler cototient $n - \varphi(n)$ \| **Complementary**: Constant all-ones sequence $1, 1, 1, \dots$ (annihilated by finite difference $\Delta$) and cumulative positive integers $n = \sum_{k=1}^n 1$ (antidifference inverse of $\Delta$) \| `python3 methodologies/implicative_math_engine.py --lookup "OP-MINUS"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `-` (`U+002D` = 45 = `0x2D`, 7-bit `0b0101101`, `[7,4,3]` codeword `0x2D`, syndrome `0`, leader `0x00`, 7-bit complement `0x7F ^ 0x2D = 0x52` = `'R'`)

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

Across discrete composition profiles and fixed-width arithmetic (`|K(op)| = 27` for `Delta`, `|K(op)| = 62` for `Eta_unit`), distinguish three mechanisms:
1. **Unit-Shift & Signed-Cut Recovery**: Subtracting `1` from positive compositions $\alpha \in \mathbb{Z}_{>0}^m$ produces zero-capable weak compositions $\nu(r) = \alpha_r - 1$; subtracting the prefix sum $\sum_{r < m-h} \nu(r)$ from the suffix sum $\sum_{r \ge m-h} \nu(r)$ yields $D(h) = 2\sum_{r \ge m-h} \nu(r) - N$, whose adjacent difference $D(h) - D(h-1) = 2\nu(m-h)$ recovers every histogram entry without dividing by $m$.
2. **Modular Two's-Complement & Prefix-Conjugated Subtraction**: In `Eta_unit`, modular negation $(-x) \bmod 2^w$ splits into ones'-complement bitwise inversion `(2^w - 1) ^ x` plus unit carry `+1`; in the 16-op prefix-carry selector $\mathrm{CROSS}(L_p, L_g, L_c, L_n;\, a, b) = (P \mathbin{\&} L_p) \oplus (G \mathbin{\&} L_g) \oplus ((C \ll 1) \mathbin{\&} L_c) \oplus L_n$, modular subtraction $(a - b) \bmod 2^w = \lnot\mathrm{CROSS}(M, 0, M, 0;\, \lnot a, b)$ conjugates `a` by ones'-complement **first** before running the prefix-carry adder.
3. **Affine Centering Before Multiplication (`880 / 1,023` Defect Prevention)**: Under any affine record $R(x) = \alpha x + \beta$, the two orders differ by $(a-1)\beta$. In a field they agree exactly when $a=1$ or $\beta=0$; the reported nonzero defect corrupts `880 / 1,023` nonzero pairs across the first `7` prime-base reptend blocks (`minimal interface`: retain `(reference, scale)` alongside differential readings).

### Co-Present Coordinates Across the Shared Scene

Because directed subtraction $y - x$ annihilates any common translation $(x, y) \mapsto (x + c, y + c)$, the omitted common-mode fiber defines the invariant reference ground needed by `+` ([`OP-PLUS`](OP_03_PLUS_ADD_SUM_DOSSIER.md), `Theta_total` $a+b+c$) and [`LAT-G`](../FIELDS/04_NUMERALS_AND_CODES/LAT_G_DOSSIER.md) (`grounded_harmonic_offset`, where $d_n = y_{n+1} - y_n$ cancels $g$ to isolate $\chi$, and then recovers $g$).

### How much information does grouping carry?

Keep n ordered independent integer arguments, n≥2, and only binary minus signs between them. Vary every full binary grouping while retaining the order. Each evaluation is a signed sum: signs are the parity of right-subtree traversals. Its first coefficient is +1 and the second −1 (the first split separating these adjacent leaves puts the latter on the right; earlier traversals are left). Every remaining sign can be chosen freely.

For the constructive converse, begin at the first argument. At each requested negative coefficient start a block and include all following positive coefficients up to the next negative. Left-associate subtraction within that block; subtract the grouped blocks from the first argument, left-associatively. This gives exactly the requested linear sum. Distinct signatures are distinct functions of independent integer arguments (vary one argument). Even the single test tuple $(1,3,9,\ldots,3^{n-1})$ distinguishes them: in a difference of two signatures the leading nonzero power exceeds the sum of the lower ones.

Thus there are exactly $2^{n-2}$ different evaluations as functions, and exactly n−2 bits suffice and are necessary for an arbitrary fixed-width code of a grouping that must recover the evaluation for all argument assignments. Actual grouping has $C_{n-1}=\binom{2n-2}{n-1}/n$ possibilities: splitting after each possible left subtree gives the Catalan recurrence. For n=4, $a-(b-(c-d))$ and $(a-(b-c))-d$ have the same signed function though they are different parses. Addition has just one function for every n by associativity. Equal numeric arguments or characteristic two can further collapse the evaluation scene. The mathematical role of parentheses is not a universal bit cost attached to their glyphs.

### Involutions, Complements & Annihilators

ASCII `-` (`0x2D` = `45` = `0b0101101`) is one of the **8 codewords of the shared `[7,3,3]` code core** `{0, 25, 45, 52, 75, 82, 102, 127}`, meaning its syndrome is `0` in **both** the standard `[7,4,3]` Hamming code and the cyclic `[7,4,3]` Hamming code. Its 7-bit bitwise complement `0x7F ^ 0x2D = 0x52` (`82` = `'R'`, Return) lies in the same shared `[7,3,3]` core (`45 + 82 = 127`), so their **codes** form a complementary pair; the arithmetic roles require the separately declared operation.

## 4. 16-Operation Prefix-Carry Unification & Support-Restricted Pair Orientation

Over bitwise propagate $P = a \oplus b$, generate $G = a \mathbin{\&} b$, and parallel Kogge–Stone prefix carry $C = \mathrm{carry}(a, b)$, a single 4-mask selector unifies all Boolean gates with modular addition and subtraction:

$$\mathrm{CROSS}(L_p, L_g, L_c, L_n;\, a, b) \;=\; (P \mathbin{\&} L_p) \;\oplus\; (G \mathbin{\&} L_g) \;\oplus\; \bigl((C \ll 1) \mathbin{\&} L_c\bigr) \;\oplus\; L_n.$$

| Operation | Selector Masks `(Lp, Lg, Lc, Ln)` | Algebraic Formula | Carry / Complement Coupling |
|---|---|---|---|
| **Bitwise `XOR` (`^`)** | `(M, 0, 0, 0)` | $P = a \oplus b$ | Zero carry mask (`Lc = 0`), linear over $\mathbb{F}_2$ |
| **Bitwise `AND` (`&`)** | `(0, M, 0, 0)` | $G = a \mathbin{\&} b$ | Doubly occupied carry-generator seats |
| **Bitwise `OR` (`\|`)** | `(M, M, 0, 0)` | $P \oplus G = a \mathbin{\vert} b$ | Disjoint union of single-bit $P$ and overlap $G$ |
| **Modular `ADD` (`+`)** | `(M, 0, M, 0)` | $P \oplus (C \ll 1) = (a + b) \bmod 2^w$ | Prefix carry tree $C$ folded into bit $i + 1$ |
| **Modular `SUB` (`-`)** | `~CROSS(M, 0, M, 0; ~a, b)` | $\lnot(\lnot a + b) \equiv a - b \pmod{2^w}$ | Ones'-complement conjugation avoids extra `+1` chain |

- **Support-Restricted Pair Orientation (`wt(k)` Bits)**: In $u + v = 2(u \mathbin{\&} v) + (u \oplus v)$, shared meet $h = u \mathbin{\&} v$ and symmetric difference $k = u \oplus v$ satisfy $h \mathbin{\&} k = 0$. Reconstructing the ordered pair $(u, v)$ requires **only** $\mathrm{wt}(k)$ orientation bits $s = u \mathbin{\&} k \subseteq k$ via $u = h \oplus s$ and $v = h \oplus (k \oplus s)$ (`0` bits needed on agreed-`0` or agreed-`1` seats).
- **Evaluation Precedence (`evaluation order`) & Minimal Interface (`minimal interface`)**: Compute parallel prefix carry $C$ from $(P, G)$ **first** before masking $(C \ll 1) \mathbin{\&} L_c$; gating before prefix propagation severs multi-bit carry chains. Across `1,023` pairs of the first `7` prime-base blocks `(3,2)..(19,21)`, `divmod(b(x+y), p)` transports additively via `(q_x + q_y + (r_x + r_y)//p, (r_x + r_y)%p)`, passing only the single carry bit `(r_x + r_y)//p in {0, 1}`.

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`magnetic:common_reference_return`, $|K| = 125$)**: Evaluating Observation 1 at anchor `('reference', -2, -2, 0)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 19 - 1 = 18$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 106$ states ($M(x) = 124$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -87$ across $[-123, -87]$):

$$U(x; a) + E(x; a) = 18 + 106 = 124 = M(x), \qquad \frac{18}{124} + \frac{106}{124} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`)**. At `('reference', -2, -2, 0)` the counts agreeing on both, 1 alone, 2 alone and neither are `(1, 18, 4, 102)` out of `|K| = 125`, with `U_min = 0 < U_max = 18` (the implication from 1 to 2 holds elsewhere). The path contribution equals signal minus reference minus the reported difference. Equal shifts of signal and reference cancel in that difference. Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`).
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: In each column some value admits several values in the other. The intersection records all occurrences agreeing on both. Out of `325` marginal output combinations, only `125` occur on valid states, leaving **`|N(R)| = 200` impossible joint pairs** (for instance `(0, (-2, 1)), (0, (-2, 2))`).
- **Shared record**: At most 19 distinct joint records agree on Observation 1 and at most 5 on Observation 2. With either column available at decoding, one code for the records needs exactly 19 labels (5 fixed-width bits). See SCENE §1.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `magnetic:common_reference_return` (explicit operator annihilator in Section 2).
- **Occurrences**: Each of the 125 records occurs once in this table.
- **Additional Domain Note**: Ones'-complement conjugation $\lnot(\lnot a + b) \equiv a - b \pmod{2^w}$ requires complementing $a$ FIRST before prefix-carry propagation; under affine coding $R(x) = \alpha x + \beta$, omitting subtraction of $\beta$ before multiplication fails on `880 / 1,023` nonzero reptend-block pairs.
- **Verified Equation Domains**:
  - **`magnetic:common_reference_return`** (`|K| = 125`, attained output pairs `|A(R)| = 125`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 13 x 25 = 325`, **impossible joint pairs `|N(R)| = 200`**): `|H(p)| in [1, 19]`, `|H(f)| in [5, 5]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 18]`, span `M in [124, 124]`, contrast `D in [-123, -87]`. Anchor `('reference', -2, -2, 0)` -> `Obs 1 = 0`, `Obs 2 = (-2, -2)` (`|H(p)|=19`, `E=106`, `|H(Omega)|=1`, `U=18`, `M=124`, `D=-87`).
  - **`interaction_constitution:thermochemical_sign`** (`|K| = 244`, attained output pairs `|A(R)| = 204`, `unique_occurrence_by_state = False`, marginal grid `|U(R)| = 193 x 30 = 5790`, **impossible joint pairs `|N(R)| = 5586`**): `|H(p)| in [1, 24]`, `|H(f)| in [1, 18]`, `|H(Omega)| in [1, 14]`, aliases `U in [0, 18]`, span `M in [230, 243]`, contrast `D in [-242, -196]`. Anchor `('thermal', 1, 2, 0)` -> `Obs 1 = 0`, `Obs 2 = -1` (`|H(p)|=24`, `E=220`, `|H(Omega)|=6`, `U=18`, `M=238`, `D=-196`).
  - **`magnetic:section_independent_calibration`** (`|K| = 32`, attained output pairs `|A(R)| = 32`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 16 x 32 = 512`, **impossible joint pairs `|N(R)| = 480`**): `|H(p)| in [2, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [1, 1]`, span `M in [31, 31]`, contrast `D in [-28, -28]`. Anchor `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` -> `Obs 1 = (2, -10/3, -4/3, -2, -4, 0, 21)`, `Obs 2 = ((1, -5/2, -1, -1, -2, 0, 21/2), (1, -5/6, -1/3, -1, -2, 0, 21/2))` (`|H(p)|=2`, `E=30`, `|H(Omega)|=1`, `U=1`, `M=31`, `D=-28`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`OP-MINUS`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 106` excluded (distinct from 7-bit complement `0x7F ^ 0x2D = 0x52` = `'R'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 18` unresolved (`U in [0, 18]`, `U + E = 124 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 200$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Joint agreement** | All occurrences with the same recorded values $H(x; \Omega)$ | Every joint record occurs once. |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 125 \hookrightarrow K'$; 12-bit vector `0xE7B` (`512/4096` closures, key `A5_MAJORITY_EXCLUDED`, `A9_CODEWORD_743_UNION`, `A10_MULTI_SCENE_ROLE`, `A11_STAIRCASE_OR_SLICE_INVARIANT`; attribute `A2_EVEN_PARITY_INDEX` is `0` here and `1` at [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](../CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md)) |

## 6. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md`](00_OPERATOR_SYMBOLOGY_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: subtraction (`-`), set difference, finite difference, boundary, coboundary, and section residual
- **Typed Greek Operations**: `Delta` (`(b-a, c-b, a-c)`), `Eta_unit` (`(-x) mod 2^w = ((2^w-1)^x + 1) mod 2^w`), `chi` (`2*kappa - 1`)
- **Latin & Companion Roles**: [`LAT-D`](../FIELDS/05_NOTATION/LAT_D_DOSSIER.md) (directed coboundary difference), [`LAT-N`](../FIELDS/02_LOGIC_AND_COMPOSITION/LAT_N_DOSSIER.md) (additive negation), [`LAT-R`](../FIELDS/01_RELATIONS/LAT_R_DOSSIER.md) (section residual $x - s(q(x))$), [`LAT-V`](../FIELDS/05_NOTATION/LAT_V_DOSSIER.md) (differential potential)
- **Verified Equation Domains**: `magnetic:common_reference_return`, `interaction_constitution:thermochemical_sign`, `magnetic:section_independent_calibration`
- **Primary Integer & Combinatorial Invariants**: Canonical alternating signed integers $a_n = (-1)^{n+1}\lfloor(n+1)/2\rfloor$ ($0, 1, -1, 2, -2, \dots$), non-divisor count $n - \tau(n)$, and Euler cototient $n - \varphi(n)$
- **Complementary & Kernel Invariants**: Constant all-ones sequence $1, 1, 1, \dots$ (annihilated by finite difference $\Delta$) and cumulative positive integers $n = \sum_{k=1}^n 1$ (antidifference inverse of $\Delta$)

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('reference', -2, -2, 0)` in `magnetic:common_reference_return` ($|K| = 125$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 19$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Joint constraints**: Which agreements force others across `magnetic:common_reference_return`? How many combinations of the separate values never occur together?
3. **Coordinate Law & 7-Bit Mirror Guard (`OP-MINUS`)**: What observable $O(\text{role}; x)$ and variation law does `OP-MINUS` evaluate on `magnetic:common_reference_return`, and how does its 7-bit mirror `0x7F ^ 0x2D` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 19 - 1 = 18$ and $E(x; a) = |K| - |H(p)| = 125 - 19 = 106$, with $18 + 106 = 124 = M(x)$ (`18/124 + 106/124 = 1`).
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 325$ marginal grid combinations, $|A(R)| = 125$ occur, leaving **$|N(R)| = 200$** impossible joint output pairs.
- **Answer 3**: `OP-MINUS` evaluates `O(MINUS; sig, ref, path) = sig - ref - path; modular sub ~ADD(~a, b) & centering R(x) - beta` with variation law `'-' (0x2D) ^ 'R' (0x52) == 0x7F; common shift cancels in sig - ref - path (U <= 18); centering precedes product`. Its 7-bit ASCII mirror is `0x7F ^ 0x2D = 0x52` (`82` = `'R'`, `45 + 82 = 127`, bit weight `4 + 3 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 106`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [OP-01 ( )](OP_01_PAREN_ENCLOSURE_DOSSIER.md) · **[Operators & Punctuation](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [OP-03 +](OP_03_PLUS_ADD_SUM_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
