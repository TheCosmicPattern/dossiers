# `CONCEPT-INDEX` (`INDEX`) — Bijective Indexing, Positional Gap-Shift & Least-Base Family Sequence

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Concepts & Continuum](README.md)** · ← [Scene (33 Domains)](SCENE_DOSSIER.md) \| [Equipoise](EQUIPOISE_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Witness

- **Mathematical Insight (`CONCEPT-INDEX`)**: Unifies 5 indexing strata (normalized scene-fraction indexing `U/M + E/M = 1`, `encode/decode` bijective bar-rank `D(h) = s+k-2b_{k-h}-2h`, `V(m,B;x) = x + beta`, hex slot `15`, and least-base sequence `a(n)`), proving ordinal slot never determines value while `V(x) - x` counts exact omitted gaps below `x`.
- **Misunderstanding Addressed**: People routinely conflate a storage slot or ordinal address (`k`) with the value stored inside it (`O(k)`), or assume an indexing key can be included inside the tested observation set without trivializing fiber size.
- **Space Bridged**: Bridges ordinal combinadic addressing (`encode/decode`), floor-gap counting (`V(m,B;x) - x = beta(m,B;x)`), and prime-to-least-base indexing (`a(n)`) into one non-circular coordinate system.
- **7-Bit Complement & Parity Geometry**: `0x69` ('i') $\oplus \mathtt{0x7F} = \mathtt{0x16}$ (SYN; `105 + 22 = 127`, bit-weights `4 + 3 = 7`) — distinct from carrier exclusion ($E = 2$).
- **Concrete Picture (`CONCEPT-INDEX` on `admission joint parameters`)**: An array index `k` is the mailbox number, not the letter inside: two distinct mailboxes `k = 2` and `k = 3` can share channel `a = 1`, and across prime moduli `p_n`, the index sequence `a(n)` pins the smallest base `b` whose `1/p_n` reptend achieves full length `p_n - 1`.
  - **Reason:** Keeping the ordinal slot `k` outside the observation tuple lets `Obs 1` and `Obs 2` test genuine structural separation (`|H(p)| = 2, U = 1, |N(R)| = 0`) while `V(m, B; x) - x` counts exact omitted gap slots below `V(m, B; x)`.
  - **Failing Twin:** Feeding the raw state identifier `k` into `Obs 1` collapses every fiber to `|H(p)| = 1` by tautology, and assuming slot `15` fixes value confuses `'0'` (`0`) with `'G'` (`not-a-hexadecimal-digit`).

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Logic · Arithmetic · Description) |
|---|---|---|
| **`CONCEPT-INDEX`** | Evaluates a single channel in isolation without tracking companion-channel constraints on joint outcomes. | Intersects channel fibers `H_a(x) cap H_b(x)` across independent `(a, b)` (`U -> 0`); separates ordinal slot addresses from stored values in zero-copy columnar layouts and rank-select succinct data structures. |

- **Minimal Executable Witness (`interaction_constitution:admission_joint_parameters`, $|K| = 4$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `(0, 0, 0)` retains $|H(p)| = 2$ compatible candidates (`1` reference state + **$U = 1$ unresolved aliases**) and leaves **$E = 2$ excluded states** ($U + E = 1 + 2 = 3 = M(x)$), with **$|N(R)| = 0$** forbidden joint pairs (free Cartesian product $A(R) = I_1 \times I_2$); adjoining Observation 2 drops unresolved aliases from $U = 1$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "CONCEPT-INDEX"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `(0, 0, 0)` | `0` | `0` | **Reference State** ($x \in H(\Omega; x)$) |
| `(1, 0, 1)` | `0` | `1` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `(2, 1, 1)` | `1` | `1` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`CONCEPT-INDEX`) |
|---|---|
| **Identifier & Notation** | `CONCEPT-INDEX` (`INDEX`) — **Bijective Indexing, Positional Gap-Shift & Least-Base Family Sequence** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x69` (`105`, `0b1101001`, 4-bit codeword `1010`) $\leftrightarrow$ `0x16` (`22` = `0x16 (SYN)`; `105 + 22 = 127`, bit weight `4 + 3 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:admission_joint_parameters` ($\lvert K \rvert = 4$, $\lvert H(p) \rvert \in [2, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `(0, 0, 0)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(k, a, b) in admission_joint_parameters (\|K\| = 4, \|N(R)\| = 0) & least-base sequence a(n)` \| **Evaluation**: `O(INDEX; k, a, b) = k (provenance key) vs (a, b) (value tuple); a(n) = 2, 3, 10, 6, 15, 91, ...` \| **Difference**: `Separates ordinal address k from stored payload O(k) and maps prime(n) -> least full-reptend base a(n)` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | The coordinate lookup map $q_{\text{index}} : \text{Index} \to \text{Value}$ (such as $j \mapsto a(j) = D(\nu)_{h-1}$, $x \mapsto V(m, B; x) = \lfloor B x / m \rfloor$, or `position = 15` $\mapsto$ `'0'` / `'G'`). |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | The combinadic inverse `encode(nu, h) -> j` ($j = \mathrm{slice\_start}(s) + \mathrm{block\_start}(s, k) + m \cdot \mathrm{lex\_rank}(\mathrm{bars}, s) + h - 1$ with $s = N + m - 1, k = m - 1$), or the first-occurrence inverse $p_n \mapsto a(n) = \min\{b \ge 2 : A_{\text{companion}}(b) = p_n\}$ in [`Q/Q_DOSSIER.md`](../Q/Q_DOSSIER.md). |
| **Kernel Residual ($\ker(q; s)$)** | **Two Index Separation Laws**: *Ordinal position never determines cardinal value or operational validity*: in `123456789ABCDEF{0\|G}`, `'0'` and `'G'` both occupy slot `15`, yet `'0'` yields `('defined', 0)` while `'G'` yields `('undefined', 'not-a-hexadecimal-digit')` and stands in [`LAT-G`](../FIELDS/04_NUMERALS_AND_CODES/LAT_G_DOSSIER.md)'s three equation domains. |
| **Annihilator ($C \cdot E = 0$) & Closure** | **Value Projection vs. Index Retention**: Mapping $(j, a(j)) \mapsto a(j)$ discards the index $j$, merging all positions with equal values (e.g. $a(0) = a(2) = a(3) = 0$) into one fiber, while retaining $j$ via `decode(j) = (nu, h)` recovers the full `(histogram, address)` pair. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (adjoin Obs 2 to set $U = 0$; aliases $U=1$, excluded $E=2$, $U+E=3$, forbidden joint pairs $\lvert N(R) \rvert = 0$ (free direct product)) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Dyadic slice start $B(s) = s \cdot 2^{s-1}$, slice length $L(s) = (s+2)2^{s-1}$, tetrahedral combinadic coordinates $(s, k, h)$, and the least-base relational family sequence $a(n) = 2, 3, 10, 6, 15, 91, 21, 120, 55, \dots$ ([`Q/Q_DOSSIER.md`](../Q/Q_DOSSIER.md)) \| **Complementary**: Least prime admitting primitive root $b$ including $p = 2$ (whereas the reptend companion excludes $2$ and sends squares $b = k^2 \mapsto 0$) and intra-block remainder `offset = t % m` in `decode(j)` \| `python3 methodologies/implicative_math_engine.py --lookup "CONCEPT-INDEX"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `i` (`U+0069` = 105 = `0x69`, 7-bit `0b1101001`, `[7,4,3]` codeword `0x61`, syndrome `4`, leader `0x08`, 7-bit complement `0x7F ^ 0x69 = 0x16` = `0x16 (SYN)`); `j` (`U+006A` = 106 = `0x6A`, 7-bit `0b1101010`, `[7,4,3]` codeword `0x2A`, syndrome `7`, leader `0x40`, 7-bit complement `0x7F ^ 0x6A = 0x15` = `0x15 (NAK)`); `h` (`U+0068` = 104 = `0x68`, 7-bit `0b1101000`, `[7,4,3]` codeword `0x78`, syndrome `5`, leader `0x10`, 7-bit complement `0x7F ^ 0x68 = 0x17` = `0x17 (ETB)`); `s` (`U+0073` = 115 = `0x73`, 7-bit `0b1110011`, `[7,4,3]` codeword `0x33`, syndrome `7`, leader `0x40`, 7-bit complement `0x7F ^ 0x73 = 0x0C` = `0x0C (FF)`)

### Domain & Projection Structure

- **Full Domain ($K$)**: The five interlocked indexing strata:
  1. **Domain-Normalization Index**: `s` in `//s`, normalizing $U(x; J)$ and $E(x; J)$ by $M(x)$ across all 33 verified equation domains and 21 typed Greek operations.
  2. **Tetrahedral Slice & Combinadic Address**: $j \ge 0 \leftrightarrow (\nu, h)$ via `encode(nu, h)` and `decode(j)` (verified for $j = 0..24999$).
  3. **Ordinal-to-Value Gap-Shift Index**: $x \in \{0..m-1\} \mapsto V(m, B; x) = x + \beta(m, B; x)$.
  4. **16-Place Display Ordinal Index**: `position` $\in \{0..15\}$ distinguishing `'0'` and `'G'` at slot 15.
  5. **Prime-to-Least-Base Family Index Sequence**: $n \mapsto (p_n, a(n))$ with $a(4) = 10$ for $p_4 = 7$ ([`Q/Q_DOSSIER.md`](../Q/Q_DOSSIER.md)).
- **Forward Projection ($q : K \twoheadrightarrow I_p$)**: The coordinate lookup map $q_{\text{index}} : \text{Index} \to \text{Value}$ (such as $j \mapsto a(j) = D(\nu)_{h-1}$, $x \mapsto V(m, B; x) = \lfloor B x / m \rfloor$, or `position = 15` $\mapsto$ `'0'` / `'G'`).
- **Right-Inverse Section ($s : I_p \hookrightarrow K$)**: The combinadic inverse `encode(nu, h) -> j` ($j = \mathrm{slice\_start}(s) + \mathrm{block\_start}(s, k) + m \cdot \mathrm{lex\_rank}(\mathrm{bars}, s) + h - 1$ with $s = N + m - 1, k = m - 1$), or the first-occurrence inverse $p_n \mapsto a(n) = \min\{b \ge 2 : A_{\text{companion}}(b) = p_n\}$ in [`Q/Q_DOSSIER.md`](../Q/Q_DOSSIER.md).
- **Kernel Residual ($\ker(q; s)$)**: **Two Index Separation Laws**:
  1. *Ordinal position never determines cardinal value or operational validity*: in `123456789ABCDEF{0|G}`, `'0'` and `'G'` both occupy slot `15`, yet `'0'` yields `('defined', 0)` while `'G'` yields `('undefined', 'not-a-hexadecimal-digit')` and stands in [`LAT-G`](../FIELDS/04_NUMERALS_AND_CODES/LAT_G_DOSSIER.md)'s three equation domains.
  2. *The occurrence identifier stays outside the tested observation set*: including the raw state identifier itself as an observation would collapse every fiber to $|H| = 1$ by tautology instead of testing whether the defining equations separate the states.

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

How indexing arises from structural complements across the three core mechanisms:
1. **Positional Gap-Shift Law**: When $m$ attained slots and $n = B - m$ omitted gap slots share a $B$-element range `{0, ..., B-1}`, the $x$-th attained element does not sit at index $x$; it sits at

   $$V(m, B; x) = x + \beta(m, B; x), \qquad \beta(m, B; x) = \left\lfloor \frac{(B - m) x}{m} \right\rfloor = \#\{h \in H(m, B) : h < V(m, B; x)\}.$$

   Thus $V(m, B; x) - x = \beta(m, B; x)$ counts the exact number of omitted gap elements sitting below $V(m, B; x)$.
2. **Stars-and-Bars Marked-Bar Index Formula**: Representing a weak composition $\nu$ of $N$ into $m$ parts by its $k = m - 1$ divider bar positions $b_0 < b_1 < \dots < b_{k-1} \in \{0, \dots, s-1\}$ ($s = N + m - 1$) lets $D(h)$ be computed directly from the single bar index $b_{k-h}$ without summing $\nu$:

   $$D(h) = s + k - 2\,b_{k - h} - 2\,h \qquad (\text{with } b_{-1} = -1 \text{ at } h = k + 1).$$

3. **Canonical Least-Base Family Index Sequence** ([`Q/Q_DOSSIER.md`](../Q/Q_DOSSIER.md)): Mapping each base $b \ge 2$ to the least odd prime $p$ having $b$ as a primitive root (`3, 5, 0, 3, 11, 5, 3, 0, 7, ...` for $b = 2..10$, with perfect squares $b = 4, 9$ mapped to `0`) isolates $b = 10$ as the first base where $p_4 = 7$ appears, placing `(m, b) = (7, 10)` at index `n = 4` of $a(n) = 2, 3, 10, 6, 15, 91, 21, 120, 55, \dots$.

### Co-Present Coordinates Across the Shared Scene

1. The bijective pair `encode(nu, h) <-> decode(j)` flattens the multi-index `(slice s, width m = k+1, bar-rank r, address h)` into one nonnegative integer index $j \ge 0$ emitting a single bijectively indexed 1D integer sequence $a(j)$.
2. The slice index $s = N + m - 1$ (`slice_start(s) = s * 2^(s-1)`, `slice_length(s) = (s+2) * 2^(s-1)`) defines exact dyadic block boundaries shared across [`LAT-S`](../FIELDS/08_PHYSICS/LAT_S_DOSSIER.md), `+`, and `*`.

### Involutions, Complements & Annihilators

In $D(h) = s + k - 2\,b_{k-h} - 2\,h$, every unit increase in bar index $b_{k-h} \mapsto b_{k-h} + 1$ (shifting one unit from the suffix to the prefix) or address $h \mapsto h + 1$ decreases $D(h)$ by `2`. Under row reversal $r \mapsto m - 1 - r$, bar indices reflect as $b_i \mapsto (s - 1) - b_{k - 1 - i}$, negating $D(h)$ to $-D(m - h)$.

## 4. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:admission_joint_parameters`, $|K| = 4$)**: Evaluating Observation 1 at anchor `(0, 0, 0)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 2$ states ($M(x) = 3$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = 0$ across $[0, 0]$):

$$U(x; a) + E(x; a) = 1 + 2 = 3 = M(x), \qquad \frac{1}{3} + \frac{2}{3} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype II (`|N(R)| = 0, |H(Omega)| = 1`) — Null Forbidden Joint Pairs (Free Cartesian Product)**: At anchor `(0, 0, 0)`, the 4-cell agreement/disagreement partition `(|F_empty|, |F_{1}|, |F_{0}|, |F_{0,1}|)` = `(1, 1, 1, 1)` (summing to `|K| = 4`) exhibits `|N(R)| = 0` (null forbidden joint pairs — free direct-product independence `A(R) = I_1 x I_2`). Zero joint output pairs are forbidden (`|N(R)| = 0`, `A(R) = I_1 x I_2 = 2 x 2 = 4`), so all four contingency cells carry unit weight `(1, 1, 1, 1)` and independent marginal channels `(a, b)` intersect uniquely without cross-channel coupling defects. Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`).
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: Neither observation alone determines the other; only their joint intersection $H(x; \{0\}) \cap H(x; \{1\})$ closes ambiguity. All `4` marginal combinations occur (`|N(R)| = 0` — independent Cartesian product on `interaction_constitution:admission_joint_parameters`).
- **Stage Precedence (`First -> Next`) & Minimal Interaction**: Evaluate Observation 1 on `interaction_constitution:admission_joint_parameters` **first** to partition the carrier into fibers of size $\lvert H(p)\rvert \in [2, 2]$, **next** intersect with Observation 2 across the free product $\lvert N(R)\rvert = 0$ (`4` joint pairs, `0` cross-channel coupling overhead). Minimal cross-boundary interaction requires `1` bit(s) from Observation 2 ($\lceil \log_2(2) \rceil = 1$ across $U \in [1, 1]$) and `0` external gauge pins ($\lvert H(\Omega)\rvert = 1$).
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:admission_joint_parameters` (explicit operator annihilator in Section 2).
- **Three-Step Determination Status**: Across `interaction_constitution:admission_joint_parameters`, Observation 1 fiber size reaches `|H(p)| <= 2` (with `U(x; a) = 1` here and `U <= 1` domain-wide), so single-observation closure fails; pairing Observation 1 with Observation 2 eliminates all ambiguity (`U = 0`, single-state horizon `|H(Omega)| = 1` across `interaction_constitution:admission_joint_parameters`).
- **Verified Equation Domains**:
  - **`interaction_constitution:admission_joint_parameters`** (`|K| = 4`, attained output pairs `|A(R)| = 4`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 2 x 2 = 4`, **impossible joint pairs `|N(R)| = 0`**): `|H(p)| in [2, 2]`, `|H(f)| in [2, 2]`, `|H(Omega)| in [1, 1]`, aliases `U in [1, 1]`, span `M in [3, 3]`, contrast `D in [0, 0]`. Anchor `(0, 0, 0)` -> `Obs 1 = 0`, `Obs 2 = 0` (`|H(p)|=2`, `E=2`, `|H(Omega)|=1`, `U=1`, `M=3`, `D=0`).
  - **`interaction_constitution:alphabet_encoding_return`** (`|K| = 117`, attained output pairs `|A(R)| = 117`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 67 x 117 = 7839`, **impossible joint pairs `|N(R)| = 7722`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [116, 116]`, contrast `D in [-115, -113]`. Anchor `('i', 105)` -> `Obs 1 = ('case-family', 'Latin', 'I')`, `Obs 2 = (('LAT-I', 'Identity Operator, Instance Resolution & Intersection'), ('Latin', 'lower', 'I'), ('discrete-codepoint', 105))` (`|H(p)|=2`, `E=115`, `|H(Omega)|=1`, `U=1`, `M=116`, `D=-113`).
  - **`magnetic:section_independent_calibration`** (`|K| = 32`, attained output pairs `|A(R)| = 32`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 16 x 32 = 512`, **impossible joint pairs `|N(R)| = 480`**): `|H(p)| in [2, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [1, 1]`, span `M in [31, 31]`, contrast `D in [-28, -28]`. Anchor `('calibrated-sections', 5, 2, -1, -2, (-2, -4, -6))` -> `Obs 1 = (2, -10/3, -4/3, -2, -4, 0, 21)`, `Obs 2 = ((1, -5/2, -1, -1, -2, 0, 21/2), (1, -5/6, -1/3, -1, -2, 0, 21/2))` (`|H(p)|=2`, `E=30`, `|H(Omega)|=1`, `U=1`, `M=31`, `D=-28`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`CONCEPT-INDEX`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 2` excluded (distinct from 7-bit complement `0x7F ^ 0x69 = 0x16` = `0x16 (SYN)`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 1` unresolved (`U in [1, 1]`, `U + E = 3 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 0$ (**Active Null Forbidden Set**: free Cartesian product $A(R) = I_1 \times I_2$) |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Omitted Kernel / Gauge Fiber** | Coordinate forgotten by projection $q$ ($x - s(q(x)) \in \ker(q; s)$) | Distinguished on the same state by Observation 2 (`\|H(Omega)\| = 1` across `K`) |
| **Joint Exclusion / Out-of-Domain** | States ruled out by all observations ($\bigcap_j (K \setminus H(x; j))$) or undefined input `(0, unavailable)` | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 4 \hookrightarrow K'$; 12-bit vector `0xC1D` (`64/4096` closures, key `A0_SINGLETON_JOINT`, `A2_EVEN_PARITY_INDEX`, `A3_INTERIOR_SLOT`, `A10_MULTI_SCENE_ROLE`, `A11_STAIRCASE_OR_SLICE_INVARIANT`; attribute `A1_PRINTABLE_MIRROR` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 5. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`CONCEPTS/00_SCENE_AND_INDEX_ATLAS.md`](00_SCENE_AND_INDEX_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: index/subscript address role, discrete log/phase index `ind`, Euclidean `divmod`, and combinadic rank/unrank
- **Typed Greek Operations**: `beta` ($\beta(m, B; x) = \lfloor(B-m)x/m\rfloor$ gap shift of index $x$), `kappa` ($\kappa(m; u, h)$), `chi` ($\chi_m(u,h)$), `psi` ($2x + b$ dyadic index tree)
- **Latin & Companion Roles**: [`LAT-I`](../FIELDS/01_RELATIONS/LAT_I_DOSSIER.md) (instance coordinate $i$), [`LAT-J`](../FIELDS/01_RELATIONS/LAT_J_DOSSIER.md) (linear sequence index $j$), [`LAT-S`](../FIELDS/08_PHYSICS/LAT_S_DOSSIER.md) (slice index $s = N + m - 1$), [`LAT-H`](../FIELDS/06_DESCRIPTION/LAT_H_DOSSIER.md) (within-row address $1 \le h \le m$), [`LAT-G`](../FIELDS/04_NUMERALS_AND_CODES/LAT_G_DOSSIER.md) (`123456789ABCDEF{0|G}` slot 15)
- **Verified Equation Domains**: `interaction_constitution:admission_joint_parameters`, `interaction_constitution:alphabet_encoding_return`, `magnetic:section_independent_calibration`
- **Primary Integer & Combinatorial Invariants**: Dyadic slice start $B(s) = s \cdot 2^{s-1}$, slice length $L(s) = (s+2)2^{s-1}$, tetrahedral combinadic coordinates $(s, k, h)$, and the least-base relational family sequence $a(n) = 2, 3, 10, 6, 15, 91, 21, 120, 55, \dots$ ([`Q/Q_DOSSIER.md`](../Q/Q_DOSSIER.md))
- **Complementary & Kernel Invariants**: Least prime admitting primitive root $b$ including $p = 2$ (whereas the reptend companion excludes $2$ and sends squares $b = k^2 \mapsto 0$) and intra-block remainder `offset = t % m` in `decode(j)`

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `(0, 0, 0)` in `interaction_constitution:admission_joint_parameters` ($|K| = 4$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 2$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Directional Determination & Joint Constraints**: Does Observation 1 alone determine Observation 2 across `interaction_constitution:admission_joint_parameters`, and how many `(Obs 1, Obs 2)` output combinations are forbidden (`|N(R)|`)?
3. **Coordinate Law & 7-Bit Mirror Guard (`CONCEPT-INDEX`)**: What observable $O(\text{role}; x)$ and variation law does `CONCEPT-INDEX` evaluate on `interaction_constitution:admission_joint_parameters`, and how does its 7-bit mirror `0x7F ^ 0x69` differ from carrier exclusion?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ and $E(x; a) = |K| - |H(p)| = 4 - 2 = 2$, with $1 + 2 = 3 = M(x)$ (`1/3 + 2/3 = 1`).
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 4$ marginal grid combinations, $|A(R)| = 4$ occur, leaving **$|N(R)| = 0$** (free Cartesian product — zero forbidden pairs).
- **Answer 3**: `CONCEPT-INDEX` evaluates `O(INDEX; k, a, b) = k (provenance key) vs (a, b) (value tuple); a(n) = 2, 3, 10, 6, 15, 91, ...` with variation law `Separates ordinal address k from stored payload O(k) and maps prime(n) -> least full-reptend base a(n)`. Its 7-bit ASCII mirror is `0x7F ^ 0x69 = 0x16` (`22` = `0x16 (SYN)`, `105 + 22 = 127`, bit weight `4 + 3 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 2`) depends strictly on the declared domain $K$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Scene (33 Domains)](SCENE_DOSSIER.md) · **[Concepts & Continuum](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [Equipoise](EQUIPOISE_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
