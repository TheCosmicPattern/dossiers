# `OP-UNDERSCORE-SCRIPT` (`_`) — Subscript x(1), Unfilled Template Slot ____, Identifier Binder & '_' ^ ' ' = 0x7F

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Operators & Punctuation](README.md)** · ← [OP-19 ;](OP_19_SEMICOLON_SCENE_HEADER_AND_STRATUM_SEAM_DOSSIER.md) \| [Operators Atlas](00_OPERATOR_SYMBOLOGY_ATLAS.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: Underscore `_` — Subscript Coordinate $x(1)$, Unfilled Template Slot `____` vs. Numeric Zero `0`, Identifier Connector & Complement `'_' ^ ' ' == 0x7F`

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`OP-UNDERSCORE-SCRIPT`)**: `'_'` (`95`, weight 6, decoding to `0x7F`) complements `' '` (`32`, weight 1, decoding to `0x00`), a code-level complement. Indexing, exponentiation, a placeholder and a token boundary are distinct grammatical roles; covariance or contravariance requires a transformation law, not simply placement above or below.
- **7-Bit Complement & Parity Geometry**: `0x5F` ('_') $\oplus \mathtt{0x7F} = \mathtt{0x20}$ (SPACE; `95 + 32 = 127`, bit-weights `6 + 1 = 7`) — distinct from carrier exclusion ($E = 115$).
- **Concrete Picture (`OP-UNDERSCORE-SCRIPT` on `alphabet encoding return`)**: Flattening `x_2` and `x^2` into plain text `x2` turns subscript address `x_2` (2nd coordinate) and square `x^2` (`x * x`) into the exact same characters; `'_'` (`0x5F`, complementing space `' '` `0x20`) preserves downward index binding in 1D ASCII.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`OP-UNDERSCORE-SCRIPT`** | Conflates unfilled template slot `____` with numeric `0` and strips upright-vs.-italic subscript posture; folds case or compatibility glyphs together without recording the omitted case bit or codepoint branch. | Adjoins discrete codepoint and case-posture metadata to glyph family (`U -> 0`); separates index roles (`x_i`), exponents (`x^n`), and placeholders in the declared grammar. |

- **Minimal Executable Witness (`interaction_constitution:alphabet_encoding_return`, $|K| = 117$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `('A', 65)` retains $|H(p)| = 2$ compatible candidates (`1` reference state + **$U = 1$ unresolved aliases**) and leaves **$E = 115$ excluded states** ($U + E = 1 + 115 = 116 = M(x)$), with **$|N(R)| = 7722$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 1$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "OP-UNDERSCORE-SCRIPT"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('A', 65)` | `('case-family', 'Latin', 'A')` | `('LAT-A', 'Latin:upper:A', cp=65)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('a', 97)` | `('case-family', 'Latin', 'A')` | `('LAT-A', 'Latin:lower:A', cp=97)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('B', 66)` | `('case-family', 'Latin', 'B')` | `('LAT-B', 'Latin:upper:B', cp=66)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('C', 67)` | `('case-family', 'Latin', 'C')` | `('LAT-C', 'Latin:upper:C', cp=67)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`OP-UNDERSCORE-SCRIPT`) |
|---|---|
| **Identifier & Notation** | `OP-UNDERSCORE-SCRIPT` (`_`) — **Subscript Coordinate $x(1)$, Unfilled Template Slot `____` vs. Numeric Zero `0`, Identifier Connector** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x5F` (`95`, `0b1011111`, 4-bit codeword `1100`) $\leftrightarrow$ `0x20` (`32` = `' '`; `95 + 32 = 127`, bit weight `6 + 1 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:alphabet_encoding_return` ($\lvert K \rvert = 117$, $\lvert H(p) \rvert \in [1, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('A', 65)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `('_', 95) & subscript/superscript address pair x_i^k across glyph_multiplex_rows (\|K\| = 117)` \| **Evaluation**: `O(SUB_SUPER; base, i) = base_i (downward locus/index binding vs upward power x^k)` \| **Difference**: `'_' (0x5F) ^ ' ' (0x20) == 0x7F (visible binding floor '_' mirrors blank ASCII space ' ')` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | **For Subscript Binding `stem_sub` (`<msub>`)**: Projects `(stem, sub)` onto the indexed coordinate $q_{\text{sub}}(\text{stem})$ at seat `sub`. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | **For Subscript Binding `stem_sub`**: Principal/ground-index section (`sub = 0` or `s(0)` in `section_independent_calibration`). |
| **Kernel Residual ($\ker(q; s)$)** | **When Subscripts Are Stripped or Flattened (`stem_sub -> stem + sub`)**: Collapsing `x_i` to `xi` or `K_cd` to `Kcd` destroys the two-level AST depth (`<msub>`), causing homograph collisions (`nu_p` $p$-adic valuation vs. $\nu \cdot p$; `m_e` electron mass vs. $m \cdot e$). |
| **Annihilator ($C \cdot E = 0$) & Closure** | In `passive_storage_balance` ($\lvert K\rvert=25$) and `section_independent_calibration` ($\lvert K\rvert=32$), shifting the reference subscript $s(0) \mapsto s(1)$ adds a constant gauge offset that is canceled by the difference coboundary $\Delta(s(0), s(2)) - (\Delta(s(0), s(1)) + \Delta(s(1), s(2))) = 0$. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (joint agreement has $U = 0$; aliases $U=1$, excluded $E=115$, $U+E=116$, forbidden joint pairs $\lvert N(R) \rvert = 7722$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Positive integer subscript indices $n \in \mathbb{Z}_{>0} = \{1, 2, 3, \dots\}$, non-negative subscript indices $n \in \mathbb{N} = \{0, 1, 2, \dots\}$ including ground index $0$ \| **Complementary**: Constant zero sequence $0, 0, 0, \dots$ (distinct from the unfilled template slot `____`) \| `python3 methodologies/implicative_math_engine.py --lookup "OP-UNDERSCORE-SCRIPT"` |

Distinct strings can share a case label. A section selects a spelling for each attained label. That choice leaves the other spellings in its fibre, just as decoding a codeword leaves the role of the underscore unresolved.

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `_` (`U+005F` = 95 = `0x5F`, 7-bit `0b1011111`, `[7,4,3]` codeword `0x7F`, syndrome `6`, leader `0x20`, 7-bit complement `0x7F ^ 0x5F = 0x20` = `' '`)

### Domain & Projection Structure

The codeword identifies a row. The use of the mark in each expression distinguishes the six roles below.

- Subscripts locate elements or qualify a symbol; superscripts can indicate indices, exponents or other roles. In tensor notation the transformation law determines covariance and contravariance.
- The template `____` marks an available argument slot. In the displayed equilibrium record $Q^*=(1,5,\text{\_\_\_\_},4,1/2,0,(4,8),0.5)$ the separate balance $E(h)=my(h)-d=0$ does not make the slot the number zero. In a numeral record it can name an as-yet-unsupplied relational description.
- A MathML `<msub>` tree retains scope and the index. Removing it can identify different parses. Upright descriptive qualifiers and italic indices are distinct conventions; see [Presentation](../PRESENTATION/PRESENTATION_DOSSIER.md).
- In a declared programming grammar `passive_storage_balance` can be one identifier, while spaces can separate tokens. This role is not derived from the two ASCII codes being complements. The [notation linter](https://github.com/TheCosmicPattern/mathlint) keeps code points, source positions and normalized identifiers separately.

The actual 117-state alphabet table tests case-family versus inscription. Its refinement is not a test of all the subscript or tensor roles above. The passive-storage and calibration scenes illustrate genuine balance and reference differences.

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

1. **7-Bit Hardware All-Ones vs. All-Zeros Involution (`'_' ^ ' ' == 0x7F`)**: In 7-bit ASCII, `' '` (Space, `0x20 = 32 = 0b0100000`, Hamming weight 1) and `'_'` (Underscore, `0x5F = 95 = 0b1011111`, Hamming weight 6) are exact bitwise complements under `0x7F`:

   $$\mathtt{'\_'} \;(95 = \mathtt{0b1011111}) \;\oplus\; \mathtt{'\ '} \;(32 = \mathtt{0b0100000}) = \mathtt{0x7F} \;(127 = \mathtt{0b1111111}), \qquad \mathrm{popcount}(95) + \mathrm{popcount}(32) = 6 + 1 = 7.$$

   Under some grammars a space separates tokens, while an underscore binds them or marks a slot. An exact complement of the character codes does not prove a corresponding operation on parsed values.
  2. **Orthogonal Vertical Units (Superscript `x^1` vs. Subscript `x_1`)**: Under the `[8,4,4]` syntactic partition, horizontal adjacency (`0001..0011`) and the fraction bar (`0100..0111`) occupy the baseline and its horizontal split, leaving vertical displacements (`+1` superscript `1000..1011`; `-1` subscript `1100..1110`) to mark distinct syntactic roles in the declared chart; the chart itself does not prove a tensor transformation law.

### Co-Present Coordinates Across the Shared Scene

Works in tandem with [`UNDERSCORE/UNDERSCORE_DOSSIER.md`](../UNDERSCORE/UNDERSCORE_DOSSIER.md) ([`FOUNDATIONAL-UNDERSCORE`](../UNDERSCORE/UNDERSCORE_DOSSIER.md)), `^` ([`OP-CARET`](OP_07_CARET_BIT_XOR_SURFACE_DOSSIER.md), superscript `<msup>` and XOR) to form `<msubsup>` ($x_i^k$, $H(x; J)$, $V(m; d, x, h)$), and [`CONCEPT-INDEX`](../CONCEPTS/INDEX_DOSSIER.md) (`[]` indexing) to distinguish subscripted family parameters $H(x)$ from bracketed reading arguments $[J]$.

### Involutions, Complements & Annihilators

$$\mathtt{'\_'} \;(\mathtt{0x5F} = 95) \;\oplus\; \mathtt{'\ '} \;(\mathtt{0x20} = 32) = \mathtt{0x7F} \;(127), \qquad \mathrm{hamming7\_return}(95) = (\mathtt{0x7F} = 127,\, \mathrm{syn}=6,\, \mathrm{lead}=32), \qquad \mathrm{hamming7\_return}(32) = (\mathtt{0x00} = 0,\, \mathrm{syn}=6,\, \mathrm{lead}=32).$$

`'_'` (`95`) decodes to the all-ones `[7,4,3]` codeword `0x7F = 127`, while `' '` (`32`) decodes to the all-zeros `[7,4,3]` codeword `0x00 = 0`, sharing the single-bit error leader `32 = 0x20`.

### When do different spacings first yield the same sum?

In radix b≥2 take n copies of the digit 1. At each internal gap choose whether to put a space. Read each maximal block as a base-b integer, then add the block values. There are $2^{n-1}$ ordered ways to place spaces for n≥1. For example `1 111` and `111 1` have equal sums, while `11 11` has a different sum. Does the sum determine at least the unordered multiset of block lengths?

Let $c_i$ be the number of blocks longer than i, i≥0. Then c is a finite nonincreasing sequence of nonnegative integers, $\sum c_i=n$, and the sum is $\sum c_i b^i$. Every such sequence corresponds to one multiset: the number of blocks of length j is $c_{j-1}-c_j$.

For two multisets with equal n, put $e_i=c_i-d_i$. Their sums agree iff the integer polynomial $E(X)=\sum e_i X^i$ has the factor $b-X$. Writing $E(X)=(b-X)Q(X)$ gives $e_i=bq_i-q_{i-1}$ with $q_{-1}=0$ and finitely many nonzero integer q's; equal n is exactly $\sum q_i=0$. This describes every rival, subject to the actual nonincreasing count sequences.

**The first collision between different multisets occurs at n=2b+4, and is unique there up to exchanging the two multisets.** For the lower bound, orient a nonzero Q so its first nonzero coefficient is positive. Let j be its first negative coefficient. Since q eventually ceases to be negative, there is a later k with $e_k\ge1$; hence $c_j\ge c_k\ge1$. As $q_{j-1}\ge0$, $d_j=c_j-bq_j+q_{j-1}\ge b+1$. If j≥2, then n≥3(b+1)>2b+4. If j=1, $q_0\ge1$ gives $d_1\ge b+2$, so n≥2(b+2).

At equality we must have $d_0=d_1=b+2$ and all later d's zero. The bound then forces $q_0=1, q_1=-1, c_1=1$; $c_0=2b+2$ and the remaining digit requires $c_2=1$ and all later c's zero. Thus the two multisets are b+2 blocks of length 2, or one length-3 block and 2b+1 length-1 blocks. Their sums agree at $(b+1)(b+2)$, proving existence and uniqueness.

Before this threshold the partition number p(n) counts distinct sums; at the threshold the count is p(n)−1. At radix ten, 24 ones are needed for the first multiset collision: twelve `11` blocks versus one `111` and twenty-one single ones, each summing to 132. Moving the same blocks had already lost spatial order at smaller n. Thus exact recovery of the **sum**, of the lengths, and of actual space positions are three different tasks. Changing reader, alphabet or block constraints changes the question.

**What if the reader retains the first r width counts as well as the sum?** For r≥0 let the reading be $(n,\sum c_i b^i,c_0,\ldots,c_{r-1})$. Its first multiset collision is exactly

$N_b(r)=\min\{r(2b+2)+2b+4,\ r(2b+1)+3(b+1)\}.$

To prove this, equal retained counts force $q_i=0$ for i<r. Orient Q as above; let k≥r be its first nonzero index and j>k its first negative index. Again $c_j\ge1$ and $d_j\ge b+1$. If j=k+1 then $d_j\ge b+2$, $d_k\ge b+2$ and $c_k=d_k+bq_k\ge2b+2$. Thus each of the k common prefix counts is at least 2b+2 and the remaining d-counts sum to at least 2b+4. If j≥k+2 the first three d-counts from k onwards are at least b+1, and $c_k\ge2b+1$; the lower bound is then $k(2b+1)+3(b+1)$. Both bounds increase with k.

Both are attained at k=r: prepend r common counts of 2b+2 to the tails $(2b+2,1,1)$ and $(b+2,b+2)$, or r common counts of 2b+1 to the tails $(2b+1,b,1,1)$ and $(b+1,b+1,b+1)$. The respective differences arise from $Q=X^r(1-X)$ and $Q=X^r(1-X^2)$, so each pair agrees on n, the sum and every retained count.

The mechanisms exchange precedence at r=b−1. At radix ten, retaining the block count delays the first collision from 24 to 46 ones; the two mechanisms meet at nine retained counts (222 ones). The effect of an additional observation is therefore not a fixed increment: the first r width counts change which rival construction can emerge earliest. This is an exact recovery threshold for unordered widths, not for the order of the blocks.

### What can the spaces and digits discern together?

Let $d_1,\ldots,d_n$ be **any** digit occurrences in an integer radix $b\ge2$, with $0\le d_i<b$. Reading each maximal unspaced block as an integer and adding, put $g_i=1$ for the unspaced gap between $d_i,d_{i+1}$ and zero for a space. The entire sum is

$$S(g)=\sum_{i=1}^n d_i+(b-1)\sum_{1\le i\le j<n}d_i b^{j-i}\prod_{h=i}^{j}g_h.$$

A digit with $t$ further marks in the same block contributes $d_i b^t=d_i[1+(b-1)\sum_{k=0}^{t-1}b^k]$; every term occurs exactly when its intervening gaps are unspaced. Thus the actual digit weights, the contiguous stretches and the evaluation rule determine every coefficient jointly. The earlier equal-one scene is the case $d_i=1$.

For a nonempty set $A$ of varied gaps, keep all other gaps fixed. Write $a=\min A$, $z=\max A$, and let $L,M$ count the consecutive fixed unspaced gaps just before $a$ and after $z$. The alternating difference $D_A S$ (sign $(-1)^{|A|-\sum_{i\in A}g_i}$ over the $2^{|A|}$ assignments to $A$) is zero if there is a fixed space strictly between $a,z$. Otherwise it equals

$$D_A S=(b-1)b^{z-a}\left(\sum_{i=a-L}^{a}d_i b^{a-i}\right)(1+b+\cdots+b^M).$$

Indeed only monomials containing every varied gap survive, and their contiguous intervals must cover $[a,z]$. Their endpoint extensions are independent exactly within the two indicated unspaced runs. For five ones, varying gaps 1, 3 and 4 gives $(b-1)b^3$ if gap 2 is unspaced and zero if it is spaced. For arbitrary digits, even with every intervening gap unspaced, the left weighted sum can vanish. Thus neither unchanged positions nor a zero joint effect can be interpreted without the actual marks. Moving a space in `1 111` to obtain `111 1` still preserves the sum, even though each individual toggle changes it.

**Can changes of spaces reveal an unknown radix and the hidden digits?** Read the all-spaced sum $T$ and the sums after opening each individual gap. Write $A_i=S(\{i\})-T$. For adjacent gaps $i,i+1$ also read their joint opening and subtract the two separate effects, obtaining $B_i=S(\{i,i+1\})-S(\{i\})-S(\{i+1\})+T$. The polynomial gives

$$A_i=(b-1)d_i,\qquad B_i=b A_i.$$

If even one $A_i\ne0$ with $i\le n-2$, its adjacent joint reading identifies $b=B_i/A_i$. The other single-gap readings recover every $d_i$ except the last by division by $b-1$; the all-spaced sum recovers the last. Check that these are actual admissible digits in the recovered radix. No longer stretches need be observed. For example, three hidden digits give $T=8$, separate gap changes $4,6$, and a combined increase of $22$; the induced joint effect is $12$, giving radix $3$ and digits $(2,3,3)$ **which are not admitted** at radix three. By contrast $T=5$, changes $4,2$ and combined increase $18$ give joint effect $12$, radix three, digits $(2,1,2)$ and a genuine realization.

If every $A_i$ with $i\le n-2$ vanishes, the early digits are all zero. The *entire* family of spacings then gives only $T+A_{n-1}g_{n-1}$. All remaining admissible radices are exactly the integers $b\ge2$ such that $d_{n-1}=A_{n-1}/(b-1)$ and $d_n=T-d_{n-1}$ are integers in $[0,b-1]$. When there is only one digit, only its value $T$ is read and every radix $b>T$, $b\ge2$, is admitted. Thus full reading of all spacings sometimes identifies the reader as well as the marks, and sometimes cannot. Leading zeroes are doing mathematical work here. This is an exact contextual grammar calculation, not a law of all natural-language spaces. See [the presentation review skill](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/plugins/presentation-accountability/skills/presentation-accountability/SKILL.md) for its participation in assessing other presentations.

### Can irregular spacing observations discern the radix itself?

Suppose only selected gap configurations are recorded, each on the same unknown digit occurrences. Let $\ell_{ji}$ count the consecutive unspaced gaps immediately after occurrence $i$ in record $j$. Write $S_j=\sum_i b^{\ell_{ji}}d_i$. No all-spaced reading, isolated gap, consecutive record order or known radix is required.

If some recorded sums differ, every admissible radix has $b-1$ dividing the positive greatest common divisor $D$ of the recorded differences: every place weight equals 1 modulo $b-1$. For each divisor $e\mid D$, set $b=e+1$ and retain exactly the simultaneous digit assignments $0\le d_i<b$ satisfying the actual equations for all records. The number at that radix is the coefficient of $\prod_j z_j^{S_j}$ in

$$\prod_{i=1}^{n}\left(\sum_{d=0}^{b-1}\prod_j z_j^{d b^{\ell_{ji}}}\right).$$

Expansion chooses one digit for each occurrence across every record, so the coefficient counts precisely the joint realizations, not independent choices in different records.

For three unknown digits, joining the first gap alone gives 9 and joining the last alone gives 7. The difference 2 allows only radices 2 and 3. Radix 2 cannot produce 9 (its largest possible reading here is 4). At radix 3, $3d_1+d_2+d_3=9$ and $d_1+3d_2+d_3=7$ imply $d_1=d_2+1$; the digit bounds give exactly $(2,1,2)$. These two partial readings discern both the radix and every digit.

If every sum equals $T$, the admissible scene is different. For any $b>T$, a digit with a nonzero exponent in even one record must be zero, since a positive such digit contributes at least $b$. Let $f$ count occurrences whose exponents are zero in every record (the final occurrence ensures $f\ge1$). Every sufficiently large radix admits exactly $\binom{T+f-1}{f-1}$ assignments: the remaining digits freely compose $T$. Thus equality of all records cannot discern the radix, even from many spacings. Every smaller radix can still be examined by the same coefficient. The actual distribution of gaps determines which occurrences remain discernible, not just the quantity of observations.

## 4. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:alphabet_encoding_return`, $|K| = 117$)**: Evaluating Observation 1 at anchor `('A', 65)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 115$ states ($M(x) = 116$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -113$ across $[-115, -113]$):

$$U(x; a) + E(x; a) = 1 + 115 = 116 = M(x), \qquad \frac{1}{116} + \frac{115}{116} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`)**. At `('A', 65)` the counts agreeing on both, 1 alone, 2 alone and neither are `(1, 1, 0, 115)` out of `|K| = 117`, with `U_2(x) = 0` (agreement on 2 implies agreement on 1 here), `U_min = 0 < U_max = 1` (the implication from 1 to 2 holds elsewhere). Case groups have 50 doubletons and 17 singletons including final sigma. Inscriptions distinguish all 117 entries. Case changes need not flip the same bits. One XOR of present disagreement patterns is missing (`xor_gap = 1`).
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Agreement on 2 implies agreement on 1 throughout. Agreement on 1 permits different values of 2 somewhere in this table. Out of `7839` marginal output combinations, only `117` occur on valid states, leaving **`|N(R)| = 7722` impossible joint pairs** (for instance `(('case-family', 'Latin', 'A'), (('LAT-B', 'Radix Base, Buffer Capacity & Bridge Coupling'), ('Latin', 'upper', 'B'), ('discrete-codepoint', 66))), (('case-family', 'Latin', 'A'), (('LAT-B', 'Radix Base, Buffer Capacity & Bridge Coupling'), ('Latin', 'lower', 'B'), ('discrete-codepoint', 98)))`).
- **Shared record**: At most 2 distinct joint records agree on Observation 1 and at most 1 on Observation 2. With either column available at decoding, one code for the records needs exactly 2 labels (1 fixed-width bit). See SCENE §1.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:alphabet_encoding_return` (explicit operator annihilator in Section 2).
- **Occurrences**: Each of the 117 records occurs once in this table.
- **Verified Equation Domains**:
  - **`interaction_constitution:alphabet_encoding_return`** (`|K| = 117`, attained output pairs `|A(R)| = 117`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 67 x 117 = 7839`, **impossible joint pairs `|N(R)| = 7722`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [116, 116]`, contrast `D in [-115, -113]`. Anchor `('A', 65)` -> `Obs 1 = ('case-family', 'Latin', 'A')`, `Obs 2 = (('LAT-A', 'Channel Admission, Coordinate Frame Datum & Case Bit Split'), ('Latin', 'upper', 'A'), ('discrete-codepoint', 65))` (`|H(p)|=2`, `E=115`, `|H(Omega)|=1`, `U=1`, `M=116`, `D=-113`).
  - **`interaction_constitution:passive_storage_balance`** (`|K| = 25`, attained output pairs `|A(R)| = 25`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 6 x 25 = 150`, **impossible joint pairs `|N(R)| = 125`**): `|H(p)| in [1, 8]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 7]`, span `M in [24, 24]`, contrast `D in [-23, -9]`. Anchor `(-2, -1)` -> `Obs 1 = 5/2`, `Obs 2 = ((-1, 3), -1, -1)` (`|H(p)|=8`, `E=17`, `|H(Omega)|=1`, `U=7`, `M=24`, `D=-9`).
  - **`magnetic:section_independent_calibration`** (`|K| = 32`, attained output pairs `|A(R)| = 32`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 16 x 32 = 512`, **impossible joint pairs `|N(R)| = 480`**): `|H(p)| in [2, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [1, 1]`, span `M in [31, 31]`, contrast `D in [-28, -28]`. Anchor `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` -> `Obs 1 = (2, -10/3, -4/3, -2, -4, 0, 21)`, `Obs 2 = ((1, -5/2, -1, -1, -2, 0, 21/2), (1, -5/6, -1/3, -1, -2, 0, 21/2))` (`|H(p)|=2`, `E=30`, `|H(Omega)|=1`, `U=1`, `M=31`, `D=-28`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`OP-UNDERSCORE-SCRIPT`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 115` excluded (distinct from 7-bit complement `0x7F ^ 0x5F = 0x20` = `' '`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 1` unresolved (`U in [0, 1]`, `U + E = 116 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 7722$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Joint agreement** | All occurrences with the same recorded values $H(x; \Omega)$ | Every joint record occurs once. |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 117 \hookrightarrow K'$; 12-bit vector `0x57F` (`512/4096` closures, key `A0_SINGLETON_JOINT`, `A1_PRINTABLE_MIRROR`, `A2_EVEN_PARITY_INDEX`, `A3_INTERIOR_SLOT`, `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`, `A10_MULTI_SCENE_ROLE`; all 12 specimen attributes active) |

## 5. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`OPERATORS/00_OPERATOR_SYMBOLOGY_ATLAS.md`](00_OPERATOR_SYMBOLOGY_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: index vs. value distinction (`x_i`), occurrence vs. state distinction, [`FOUNDATIONAL-UNDERSCORE`](../UNDERSCORE/UNDERSCORE_DOSSIER.md), `[8,4,4]` script constraints (`1100, 1101, 1110`), `ISO/IEC 40314` (`<msub>`, `<msup>`, `<msubsup>`), `ISO 80000-2` (upright descriptive subscripts vs. italic index subscripts)
- **Typed Greek Operations**: `nu_p` ($p$-adic valuation subscript $p$), `Gamma_overlap`, `Iota_incidence`, `Delta_nu_Cs` ($\Delta\nu_{\mathrm{Cs}}$)
- **Latin & Companion Roles**: [`FOUNDATIONAL-UNDERSCORE`](../UNDERSCORE/UNDERSCORE_DOSSIER.md), [`CONCEPT-DESCRIPTION-AS-SUBJECT-16-NOTS`](../CONCEPTS/DESCRIPTION_AS_SUBJECT_16_OPERATOR_NOTS_AND_5_DISPLACEMENTS_DOSSIER.md), [`CONCEPT-EQUIPOISE`](../CONCEPTS/EQUIPOISE_DOSSIER.md), [`CONCEPT-INDEX`](../CONCEPTS/INDEX_DOSSIER.md) ($x_i$ subscript indexing), [`LAT-K`](../FIELDS/01_RELATIONS/LAT_K_DOSSIER.md) (`K_cd`), [`LAT-G`](../FIELDS/04_NUMERALS_AND_CODES/LAT_G_DOSSIER.md) (`G_F`), [`LAT-M`](../FIELDS/05_NOTATION/LAT_M_DOSSIER.md) (`m_p_over_m_e`), ASCII Space `' '` (`0x20 = 32`, `'_' ^ ' ' = 0x7F`)
- **Verified Equation Domains**: `interaction_constitution:alphabet_encoding_return`, `interaction_constitution:passive_storage_balance`, `magnetic:section_independent_calibration`
- **Primary Integer & Combinatorial Invariants**: Positive integer subscript indices $n \in \mathbb{Z}_{>0} = \{1, 2, 3, \dots\}$, non-negative subscript indices $n \in \mathbb{N} = \{0, 1, 2, \dots\}$ including ground index $0$
- **Complementary & Kernel Invariants**: Constant zero sequence $0, 0, 0, \dots$ (distinct from the unfilled template slot `____`)

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('A', 65)` in `interaction_constitution:alphabet_encoding_return` ($|K| = 117$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 2$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Joint constraints**: Which agreements force others across `interaction_constitution:alphabet_encoding_return`? How many combinations of the separate values never occur together?
3. **Coordinate Law & 7-Bit Mirror Guard (`OP-UNDERSCORE-SCRIPT`)**: What observable $O(\text{role}; x)$ and variation law does `OP-UNDERSCORE-SCRIPT` evaluate on `interaction_constitution:alphabet_encoding_return`, and how does its 7-bit mirror `0x7F ^ 0x5F` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ and $E(x; a) = |K| - |H(p)| = 117 - 2 = 115$, with $1 + 115 = 116 = M(x)$ (`1/116 + 115/116 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 7839$ marginal grid combinations, $|A(R)| = 117$ occur, leaving **$|N(R)| = 7722$** impossible joint output pairs.
- **Answer 3**: `OP-UNDERSCORE-SCRIPT` evaluates `O(SUB_SUPER; base, i) = base_i (downward locus/index binding vs upward power x^k)` with variation law `'_' (0x5F) ^ ' ' (0x20) == 0x7F (visible binding floor '_' mirrors blank ASCII space ' ')`. Its 7-bit ASCII mirror is `0x7F ^ 0x5F = 0x20` (`32` = `' '`, `95 + 32 = 127`, bit weight `6 + 1 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 115`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [OP-19 ;](OP_19_SEMICOLON_SCENE_HEADER_AND_STRATUM_SEAM_DOSSIER.md) · **[Operators & Punctuation](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [Operators Atlas](00_OPERATOR_SYMBOLOGY_ATLAS.md) →
<!-- COSMIC-NAV-BOTTOM -->
