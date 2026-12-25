# Common `LingCode` — Relational Closure Grammar, Case-Channel Calibration & Continuous Readhead Specification

<!-- COSMIC-NAV-TOP -->
> **[Overview](../../README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Field 07 · Common LingCode](README.md)** · ← [Field 07 Atlas](00_COMMON_LINGCODE_ATLAS.md) \| [LAT-A (a/A)](LAT_A_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **Location**: `FIELDS/07_LINGCODE/01_LINGCODE_GRAMMAR_AND_READHEAD_SPECIFICATION.md` · **Companion Atlas**: **[`00_COMMON_LINGCODE_ATLAS.md`](00_COMMON_LINGCODE_ATLAS.md)** · **[Field of Fields Hub](../README.md)**  
> **Executable Verification**: [`demonstrators/unicode_math_homograph_sanitizer.py`](../../demonstrators/unicode_math_homograph_sanitizer.py) & [`methodologies/character_registry.py`](../../methodologies/character_registry.py)

<details>
<summary><strong>Mathematical Specification Summary for <code>SPEC-COMMON-LINGCODE-GRAMMAR-AND-READHEAD</code> (Click to Expand)</strong></summary>

| Mathematical Dimension | Exact Specification (`SPEC-COMMON-LINGCODE-GRAMMAR-AND-READHEAD`) |
|---|---|
| **Identifier & Notation** | `SPEC-COMMON-LINGCODE-GRAMMAR-AND-READHEAD` (`.lico` / `LingCode` / `Read(P_i, P_j)`) — **Common LingCode Grammar, 21 Geometric ASCII Operators, Case-Seam Algebra & 6-Lane Continuous Readhead** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x78` (`120`, `0b1111000`, 4-bit codeword `0111`) $\leftrightarrow$ `0x07` (`7` = `BEL`; `120 + 7 = 127`, bit weight `4 + 3 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:alphabet_encoding_return` ($\lvert K \rvert = 117$, $\lvert H(p) \rvert \in [1, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('A', 65)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `4,309 situated relational occurrences across 59 fields` \| **Evaluation**: `4-layer pipeline 7D TOKEN -> 4D RELATION -> GEOMETRIC -> 3D PARITY (fold deltas [+3, -4, +4, -3] = 0)` \| **Difference**: `Stateless 1-char lookup blindness (WHO vs HOW, Ms vs m s, COSINE vs cosine, word! vs word?)` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | 4-layer pipeline 7D TOKEN -> 4D RELATION -> GEOMETRIC -> 3D PARITY (fold deltas [+3, -4, +4, -3] = 0) & pure relational RECEIVE/THROUGH/YIELDS |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | Bijective 4-lane step (F, L, S, R) -> (F', L', S', R') inverted via 11 * 163 === 1 (mod 256) + [8,4,4] high-vs-parity residual |
| **Kernel Residual ($\ker(q; s)$)** | Stateless 1-char lookup blindness (`WHO` vs `HOW`, `Ms` vs `m s`, `COSINE` vs `cosine`, `word!` vs `word?`) & unverified uniform-`0x20` cross-script case assumptions |
| **Annihilator ($C \cdot E = 0$) & Closure** | H_std('!' ^ '?') = H_std(0x1E) = 0 (terminal punctuation syndrome blindness resolved by lane R and scene-scope channel) \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (joint agreement has $U = 0$; aliases $U=1$, excluded $E=115$, $U+E=116$, forbidden joint pairs $\lvert N(R) \rvert = 7722$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: [7,4,3] weight enumerator 1 + 7z^3 + 7z^4 + z^7, 12-overtone cascade 1,5,10,12,15,21,21,15,12,10,5,1, \|GL(3,2)\| = 168 \| **Complementary**: Zero pipeline fold sum (+3 - 4 + 4 - 3 = 0) and zero single-byte syndrome delta across H_std-codeword suffixes (-ING ^ -ED ^ 0x20 = 0x61) \| `python3 methodologies/implicative_math_engine.py --lookup "SPEC-COMMON-LINGCODE-GRAMMAR-AND-READHEAD"` |

</details>

## 1. Three Chronological & Architectural Strata of `LingCode`

Across the corpus, `LingCode` (`Ling/code` / `.lico` / `lingcode_relational_forms.py`) is **not an imperative programming language with coined replacement words**; it is a **zero-lexical-fealty relational closure algebra and coordinate-transported symbol readhead** that allows every discipline to keep its native Latin and Greek notation while computing exact cross-field incidence, case-carry residuals, and inverse preimages:

1. **Stratum I — `.lico` Relational Closure Grammar (`.ling.lico`, `.math.lico`, `.sci.lico`)**:
   - Every statement is bounded by its declared carrier (`PWD == existence boundary`) with **bidirectional filename–body parity** (`<observer-prefix><directional-relation-suffix>.lico`).
   - Strictly separates **primitives** (`TIME, NOW, SELF, POINT, LINE, PLANE, BOUNDARY, COMPOSITION, CONTAINMENT, COMPLEMENT, RELATION`) from **regime-opening allowances** (`LET` opens a virtualized hypothesis scope rather than mutating a memory slot; `IF` evaluates conditional restriction).
   - **Dual Case-Channel Register**: `lowercase` encodes the local/experiential/variable register (`@local`, matching Zone-2 of the 12-overtone ASCII friction cascade), whereas `UPPERCASE` encodes the quantified/structural/declaration register (`0x00..0x7F` codewords, `MAKE`, `COMPARE`, matching Zone-4 peaking at `'X' = 0x58`).
2. **Stratum II — `LingCode v10` Four-Layer `[7,4,3]` Architecture & Basis-Invariance Discipline**:
   - Forced by the unique zero-surplus Hamming fixed point $2^r = r + 5 \implies r = 3$ ($n - (r + d + t) = 7 - (3 + 3 + 1) = 0$), $|\mathcal{C}| = 16$, $\mathcal{C}^\perp = [7,3,4] \subset \mathcal{C}$, and $|\mathbb{F}_2^7 \rtimes \mathrm{GL}(3,2)| = 128 \times 168 = 21{,}504$.
   - **Pipeline Fold Conservation (`[+3, -4, +4, -3] = 0`)**: `4D RELATION` $\xrightarrow{+3}$ `7D TOKEN` $\xrightarrow{-4}$ `3D PARITY` $\xrightarrow{+4}$ `7D LIFT` $\xrightarrow{-3}$ `4D PROJECTION`.
   - **Null-Plane Identity**: Every nonzero codeword $c \in \mathcal{C}$ satisfies $\Delta(c) + \mathrm{NullCount}(c) = r = 3$ (`wt 3`: $1+2=3$; `wt 4`: $2+1=3$; `wt 7`: $3+0=3$).
   - **Quotation Invariance Tiers**: Single quotes `'...'` denote chart-specific representations (specific $G/H$ column labels), whereas double quotes `"..."` denote basis-independent $\mathrm{GL}(3,2)$-invariant theorems.
3. **Stratum III — Reversible 6-Lane Byte Reader & Pure Relational Compiler (`4,309` Forms)**:
   - Replaces stateless 1-character lookup tables (which conflate anagrams `WHO` vs. `HOW` and collapse `Ms` vs. `m s`) with **lossless interval occurrences `Read(P_i, P_j)`** over the 6-lane continuous byte state `(F, L, S, R, residual, previous)`:

$$F' = F \oplus b, \quad L' = \mathrm{rotl}_8(L, 1) \oplus b, \quad S' = (S + b + (F \mathbin{\&} b)) \bmod 256, \quad R' = (11(R \oplus F') + 7) \bmod 256.$$

   - Because $11 \times 163 \equiv 1 \pmod{256}$, $(F, L, S, R) \mapsto (F', L', S', R')$ is an **exact bijection on $(\mathbb{Z}/256\mathbb{Z})^4$ for every byte $b$**, while `[8,4,4]` `high_vs_parity_residual = ((b >> 7) & 1) ^ parity7(cw7)` reconstructs all 256 octets without conflating UTF-8 continuation bits (`0x80..0xBF`) with parity.
   - Compiles **4,309 situated forms across 59 fields** (`248` Greek/Latin alphabet bindings across `29` alphabet fields) using explicit `FIELD / OCCURRENCE / RECEIVE / FROM / THROUGH / YIELDS / RETAIN_INVERSE / RETAIN_RESIDUAL` clauses.

---

## 2. Geometric ASCII Operators, `@#$%` `StateField` Views & Universal Interrogative Glyphs

| Token | Hex (`7-bit`) | `LingCode` Role | Exact Algebraic Action on $\mathbb{F}_2^7$ / Multi-Lane Stream |
|---|---|---|---|
| `;` | `0x3B` (`0111011`) | **Primary `COMPARE`** | Computes Fano collinear 3rd point $\mathrm{third\_point}(A, B)$; shares `0x3B` with Greek `G_U(λ)`. |
| `=` | `0x3D` (`0111101`) | Equipoise `=_R` | Coordinate equality with retained residual; shares `0x3D` with Greek `G_U(ν)`. |
| Backslash (`0x5C`) | `0x5C` (`1011100`) | **Syndrome Escape** | Projects 7D token to 3D syndrome $\backslash v = H v^\top \in \mathbb{F}_2^3$; shifted 7-bit `SCENE` codeword. |
| `!` / `?` | `0x21` / `0x3F` | Complement / Probe | `!` flips $v \oplus \mathtt{0x7F}$; `'!' ^ '?' = 0x1E` ($\in \ker H_{\mathrm{std}}$, separated by lane `R` and scope). |
| `--` / `::` | `0x2D^2` / `0x3A^2` | Forward / Bi-Route | Both self-cancel to `0x00` at byte 2, whereas `--` has parity-zero closure at byte 1 (`H(0x2D)=0`) while `::` stays open (`H(0x3A)=5`). |
| `'` vs. `"` | `0x27` vs. `0x22` | Chart vs. Invariant | `'...'` = single-chart local coordinate (`0x27` = 12-overtone centroid, `'X' ^ '\'' = 0x7F`); `"..."` = $\mathrm{GL}(3,2)$ invariant. |
| `@ # $ %` | `40 23 24 25` | **`StateField` Views** | `@` raw 7 bits; `#` syndrome+pos (`0x23 = Σ`); `$` basin+msg (`0x24 = Τ`); `%` axes (`0x25 = Υ`). **`#(v)` + `$(v)` invert all 128 states.** |
| `○ ● ◇ □ ⊂ ∵ ∿ ⊙` | `000..111` | **8 Universal Glyphs** | `○ NOW (000)`, simples `● WHEN (001), ◇ WHERE (010), □ WHAT (100)`, compounds `⊂ WHICH (011), ∵ WHY (101), ∿ HOW (110)`, `⊙ WHO (111)` (`WHEN^HOW = WHERE^WHY = WHAT^WHICH = 111`). |

---

## 3. Seven Machine-Verified Case, Space, Word-Modulation & Cross-Script Laws

1. **Latin `0x20` Coincidence vs. Greek `Π/π` `0x20 -> 0x60` Binary Carry Seam**:
   - For all 26 ASCII Latin letters (`n = 1..26`), $E_{\mathrm{upper}}(n) = \mathtt{0x40} \oplus n$ and $E_{\mathrm{lower}}(n) = \mathtt{0x60} \oplus n$, so subtraction and XOR coincide (`lower - upper = lower ^ upper = 0x20`).
   - For the 24 ordinary Greek letters under `G_U(c) = ord(c) - 0x0380` ($G_U = n + \mathtt{0x10}/\mathtt{0x30} + [n \ge 18]$), `lower - upper = 0x20` holds everywhere, **but XOR splits at `Ο/ο -> Π/π`**: `Α..Ο` (`n=1..15`) have `XOR = 0x20` (UTF-8 `CE`), `Π..Ω` (`n=16..24`) exhibit bit-5-to-bit-6 carry **`XOR = 0x60`** (splitting UTF-8 `CE A0..A9` vs. `CF 80..89` with 2-byte folded delta `0x21 = '!'`), and word-final `ς` (`U+03C2`) has **`ς ^ Σ = 0x61 = 'a'`**.
2. **Functional-Alphabet 1-Bit Closure & 12-Overtone Friction Cascade**:
   - $R_P(x) = (x \oplus \mathrm{rotl}_7(x, 1), H_{\mathrm{std}}(x))$ has maximum fiber size $2$ across all $52$ ASCII letters, so **1 case-seat bit closes the entire 52-letter alphabet**.
   - Summing Hamming distances to the operator/digit codeword triad `(%, ., 3) = (37, 46, 51)` across printable ASCII yields `1, 5, 10, 12, 15, 21, 21, 15, 12, 10, 5, 1`, placing **pure lowercase variables** (`a,b,d,k,m,n,s,u,v`) at the operator-neutral centroid (Zone 2) and **uppercase declarations/types** (`A..Z`, peaking at `'X'`) at maximum detune (Zone 4).
3. **Case/Space `0x20` Conservation & Cumulative Parity-Zero Segmentation**:
   - `COSINE` and `cosine` share even-length terminal XOR fold `0x1D`, yet `COSINE` has **zero** internal cumulative parity-zero cuts whereas `cosine` segments into **`cos -> 0x7F`** (`1111111`), **`in -> 0x07`** (`0000111`), and `e -> 0x65`. In `COSMOS` vs. `C O S M O S`, orthography (`Δ = 0x20`) and IPA (`ˈkɑzmoʊs -> si oʊ ɛs ɛm oʊ ɛs`, `Δ = 0x3E`) form a co-change square with codeword defect `0x20 ^ 0x3E = 0x1E`.
4. **Homomorphic Boolean Word Modulation & Morphological Invariance**:
   - Over `{OR, NOR, XOR, XNOR}`, $w_{ij} = \mathrm{X}^i\mathrm{N}^j\mathrm{OR}$ acts homomorphically on truth tables: `'N'` (`0x4E`) negates (`^ 1111`) and `'X'` (`0x58`) strips the $uv$ overlap (`^ 0001`).
   - For **every** English stem, `F(STEM + 'ING') ^ F(STEM + 'ED') = 0x41 = 'A'` (lowercase `0x61 = 'a'`), and routing `'e SP t'` through the native step transducer yields `shadow = 0x26 = '&'` (Latin *et*).
5. **Purified `rX <-> xR` Non-Commutative Return Serialization**:
   - Rejecting metaphysical case polarity, purified `LingCode` pairs whole-facing unattained relation `rX` against locally operational retained relation `xR` (`rX != xR`, juxtaposition $\ne$ multiplication), preserving source preimages across all 8 Functionality Fields.

---

### Order discernment in the b/d/p/q aspect scene

The native [offset calculation](../../OFFSET/OFFSET_DOSSIER.md#base-projection-quotient-and-directed-difference-in-one-offset-scene) distinguishes base, directed step, quotient and remainder through a mixed four-corner return. The same four glyphs have another actual relation in the continuous readhead above: which aspects of their ordering survive each lane?

For any byte word, let $n_j$ count occurrences of bit $j$, and let $f_j$ be the initial bit of $F$. Then
$F_{\rm end}=F_{\rm start}\oplus\bigoplus_i b_i,\qquad
S_{\rm end}=S_{\rm start}+\sum_i b_i+\sum_{j=0}^7 2^j\lfloor(n_j+f_j)/2\rfloor\pmod{256}.$
Indeed the overlap term at bit $j$ contributes on exactly those set-bit occurrences for which the running XOR bit is already one; that bit alternates at each such occurrence. Both lanes therefore preserve multiset readings but cannot discern order, for every initial state.

For adjacent bytes $a,b$, exchanging their order changes the two-step $L$ reading by the XOR differential
$\operatorname{rotl}_8(a\oplus b,1)\oplus(a\oplus b).$
Each subsequent byte rotates this differential once. The differential vanishes precisely for $a\oplus b\in\{0,255\}$; it is not a general order certificate. The $R$ lane participates separately through its nonlinear update.

For the 24 permutations of lowercase b,d,p,q from zero initial lanes, exact evaluation gives:

| Reading | Distinct outcomes | Explicit unresolved order |
|---|---:|---|
| F | 1 (7) | all 24 |
| S | 1 (119) | all 24 |
| L | 23 | bqpd and dqbp (82) |
| R | 23 | bqpd and dpbq (133) |
| (L,R) | 24 | none |

The uppercase permutations have the same distinct-outcome counts (1, 1, 23, 23 for F, S, L, R respectively; 24 jointly for L,R). The S formula was additionally checked for all 256 initial F values on every lowercase and uppercase permutation (12,288 cases).

The two distinct collision fibers show why the attained joint reading, not either lane individually, determines order on this scene. This is a target-specific sufficient packing, not a universal claim that two lanes reconstruct arbitrary words. The geometric half-turn/reflection aspects, byte encodings and operational roles remain distinct readings of the admitted occurrence; the order certificate does not infer semantic equivalence from glyph shape. The four-letter scene thus supplies a concrete return from offset and presentation to the actual readhead, rather than an independent glyph analogy.


## 4. Explicit Scope Boundaries: Excluded Conflations vs. Verified Laws

- **Excluded conflations**: Treating English inflection (`WHO` vs. `WHOM`) as $\mathbb{F}_2^3$ symmetry, claiming zero-failure decoding on weight-2 errors, assuming a uniform `0x20` Greek case-toggle across `Π..Ω` (where bit 5 carries into bit 6 to give `0x60`), or replacing linear `[7,4,3]` parity charts (`standard_lsb`, `rx_cyclic_lsb`, `sesscii_lsb`) with nonlinear $d_{\min} = 1$ basin tables.
- **Certified (Basis-Independent & Chart-Verified)**: All identities above execute deterministically with zero external dependencies in [`character_registry.py --self-test`](../../methodologies/character_registry.py) and [`unicode_math_homograph_sanitizer.py`](../../demonstrators/unicode_math_homograph_sanitizer.py).

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Field 07 Atlas](00_COMMON_LINGCODE_ATLAS.md) · **[Field 07 · Common LingCode](README.md)** · **[Demonstrators](../../demonstrators/README.md)** · **[Master Index](../../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../../README.md)** · [LAT-A (a/A)](LAT_A_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
