# `CONCEPT-SCENE` (`SCENE` ($K$, Complemented Domains)) — Finite Verification Domains K and Self-Complementing Partition Structure

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Concepts & Continuum](README.md)** · ← [4096 Lattice](IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md) \| [Index & Bijection](INDEX_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

## 1. Overview, Intuition & Concrete Scene Witness

- **Mathematical Insight (`CONCEPT-SCENE`)**: Which distinctions remain when the description changes? Across the 33 finite tables the unresolved and excluded occurrences account for the entire difference between the full record and no observation. Thus `U + E = M`, including when M is zero. Only for positive M does division yield `U/M + E/M = 1`.
- **Misunderstanding Addressed**: A missing distinction in one description can be present in the relationships among all the others.
- **Space Bridged**: The five forms of complement below have different domains. Bitwise complementation, excluded occurrences and impossible combinations need separate counts.
- **7-Bit Complement & Parity Geometry**: `0x53` ('S') $\oplus \mathtt{0x7F} = \mathtt{0x2C}$ (','; `83 + 44 = 127`, bit-weights `4 + 3 = 7`) — distinct from carrier exclusion ($E = 115$).
- **Concrete Picture (`CONCEPT-SCENE` on `alphabet encoding return`)**: Of the 117 occurrences, S and s share a case family. Relative to S, one occurrence agrees throughout, one differs only in the detailed description, none differs only in family and 115 differ in both. The empty class follows from the shared inscription. It is separate from an unrecorded observation and from the comma in the register calculation.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Logic · Arithmetic · Description) |
|---|---|---|
| **`CONCEPT-SCENE`** | Folds case or compatibility glyphs together without recording the omitted case bit or codepoint branch. | Adjoins discrete codepoint and case-posture metadata to glyph family (`U -> 0`); classifies finite observation benchmarks into five exact null-place archetypes (`1 + 1 + 4 + 16 + 11 = 33`) conserving `U/M + E/M = 1`. |

- **Minimal Executable Witness (`interaction_constitution:alphabet_encoding_return`, $|K| = 117$)**: **Strict Refinement (Obs 2 -> Obs 1, forward fails)** — checking Observation 1 at `('S', 83)` retains $|H(p)| = 2$ compatible candidates (`1` reference state + **$U = 1$ unresolved aliases**) and leaves **$E = 115$ excluded states** ($U + E = 1 + 115 = 116 = M(x)$), with **$|N(R)| = 7722$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 1$ down to `0` (`python3 methodologies/implicative_math_engine.py --lookup "CONCEPT-SCENE"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('S', 83)` | `('case-family', 'Latin', 'S')` | `('LAT-S', 'Latin:upper:S', cp=83)` | **Reference State** ($x \in H(\Omega; x)$) |
| `('s', 115)` | `('case-family', 'Latin', 'S')` | `('LAT-S', 'Latin:lower:S', cp=115)` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('A', 65)` | `('case-family', 'Latin', 'A')` | `('LAT-A', 'Latin:upper:A', cp=65)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('B', 66)` | `('case-family', 'Latin', 'B')` | `('LAT-B', 'Latin:upper:B', cp=66)` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

### Which distinctions depend on the description?

The two observation columns above are one arrangement of the six observations in `glyph_multiplex_rows`. Observation 1 is case relation. Observation 2 includes role, inscription (script, form and family) and code point. The source also records parity of the code point and a single tuple of five flags for Latin, Greek, numeral, upper and lower.

**Reason:** For any family of observations, mark the places of disagreement between occurrences. A selection preserves every distinction in the full records exactly when it meets every nonempty mark set. A missed set witnesses a lost distinction. Conversely, agreement on the selection then precludes any disagreement. This argument needs no order or bound on the number of observations.

Among these 117 occurrences, the inclusion-minimal nonempty disagreement sets are

- inscription, code point and flags (S and s),
- inscription, code point, role and case relation (A and C).

Indeed inscription and code point each distinguish every occurrence here. Within a role the forms have distinct flags. Within a case relation they do too. Thus every disagreement includes flags or includes both role and case relation. The displayed occurrences attain each minimum.

The inclusion-minimal sufficient selections are therefore **inscription**, **code point**, **flags with role**, and **flags with case relation**. Of all 64 selections, 48 include inscription or code point. Six more contain flags and at least one of role and case relation. All 54 retain the full distinctions. A repeated occurrence with identical readings would remain a separate occurrence in the same class.

**Failing Twin:** Within the sigma role, capital Σ (931) and ordinary σ (963) are odd. Final ς (962) is even. Role with parity therefore separates final sigma. In fact this combination and case relation have identical classes throughout this table. The only role with three forms is sigma. In each of the 50 case families the ordinary upper and lower forms share parity. The other 16 roles occur singly. Yet parity occurs in no minimal sufficient selection. Its local contribution and its global dispensability coexist.

Exchange the parity labels of σ and ς in the record. The parity totals and the sizes of all 67 classes by role and parity survive. Now Σ shares a class with ς instead of σ. The original equivalence depends on which occurrences share a distinction, even when every class size agrees.

### When can a redundant observation become essential?

For finitely many observations, a place belongs to some inclusion-minimal sufficient selection exactly when it belongs to some inclusion-minimal nonempty disagreement set.

Indeed, deleting that place from a minimal selection misses a disagreement. Shrink that disagreement to a minimal one. Its only meeting with the selection must still be the deleted place. Conversely, take a minimal disagreement containing the place. Keep the place and everything outside that disagreement. Any missed disagreement would be a proper nonempty subset of the minimal one. Shrink this sufficient selection. The place must remain, since it alone meets the original disagreement.

Adjoin the [three-bit check on the same inscriptions](../FIELDS/06_DESCRIPTION/GR_18_SIGMA_DOSSIER.md#which-forms-share-a-zero-change). It is computed from the code point, so the full records distinguish exactly the same occurrences. Yet parity now belongs to a minimal selection. The minimal disagreement sets all include inscription and code point. Their remaining entries are

- flags and check (S and s),
- role and case relation (D and Z),
- parity, flags and case relation (Σ and ς).

For different roles, case relations also differ in this table. Within a role, ordinary upper and lower forms differ in flags and check. The remaining possibilities involve final sigma and differ in parity, flags and case relation. Each displayed example attains its set exactly. The four earlier minimal selections remain and two more suffice minimally, **case relation with check** and **role with parity and check**. Of 128 selections, 113 suffice. The only new choices beyond the 54 earlier selections with or without the check are four containing case relation and check without flags, inscription or code point, and one containing just role, parity and check.

### One record under changing conditions

Which distinctions need different labels? Keep all allowed occasions for decoding together. Two records must differ in label whenever some occasion leaves them indistinguishable but requires different answers. Conversely, when every such conflict has different labels, each available observation and label admits only one required answer. The least number of labels is therefore the chromatic number of this conflict graph. The rule allows arbitrary families of observations for a single-valued required answer. If the encoder itself sees less, identify records it cannot distinguish. A conflict within one such class makes recovery impossible. When several answers are genuinely allowed, a pairwise conflict graph is no longer sufficient: a label class must have a common allowed answer on every applicable occasion. Three answer sets $\{0,1\},\{1,2\},\{0,2\}$ are an exact twin—every pair can share a mark, but the three cannot. [General answer-set marking theorem](https://github.com/TheCosmicPattern/axioms/blob/main/axioms/residual_closure.md#when-does-a-common-answer-exist-without-a-common-description).

**The two displayed columns.** Suppose the encoder knows the joint record and either column may be available at decoding, with its identity known. The largest number of distinct records sharing a value in either column is the exact minimum number of labels. For a single prescribed column use only that column’s maximum. A fixed binary width must accommodate that many labels.

For the proof, regard each record as an edge from its value in one column to its value in the other, keeping the columns distinct. Incident edges need different colors. With as many colors as the maximum degree, add an edge to a partial coloring. Each end has a free color. If they differ, follow the alternating path of these colors from one end. It cannot reach the other end. Such a path would have odd length and would arrive in the color missing there. Exchanging the colors along the path frees one color at both ends. This proves the bound, including parallel edges, by induction. The construction order does not restrict the records. This is [König’s edge coloring theorem](https://ti.inf.ethz.ch/ew/lehre/GT03/lectures/PDF/lecturecf.pdf), implemented in `shared_labels`.

Use parallel edges only when the encoder can distinguish repeated occurrences and the answer requires their identities. The maximum degree then counts occurrences. Adding separate worst-case widths for records and repetitions can overcharge. With both columns available the largest multiplicity alone is the corresponding label count. A missing observation, a measured zero and a forbidden combination make different demands.

**Three or more descriptions.** In the seven supplied quantum states, every two of the origin and the six signed coordinate vectors agree on at least one coordinate. Each coordinate alone leaves at most five states tied. A code usable with any one of the three coordinates still needs seven labels. The same argument needs all $2n+1$ labels on the signed axes and zero in dimension $n$ at least three. This counts the stated coordinates, with no claim about physically simultaneous measurements.

### What can a zero rate conceal?

At a thermal contact with positive temperatures $x,y$ and conductance $k$ the entropy rate is $k(x-y)^2/(xy)$. Among the 48 thermal rows, 24 have rate zero. Equal temperatures account for 12. Zero conductance accounts for 16. Four belong to both. The signs of $x-y$ at zero rate have counts 6, 12, 6. Neither a closed heat path nor equal temperatures alone describes this whole set.

In the combined thermal and chemical table the two columns are the entropy expression and the branch reading. Chemical expressions keep the signed current and exact logarithm argument. At most three distinct joint records agree on an expression and at most 13 on a branch reading. Thus two bits suffice with the expression known and four bits work with either column. Distinguishing all 244 occurrences instead requires 24 labels, or five bits, when either column is available. The 14 equal forward and reverse chemical rates share one record. Their common value is absent from both columns.

**While the contact changes.** At equal temperatures an increase of conductance alone leaves the rate zero. At unequal temperatures the change per unit conductance is $(x-y)^2/(xy)$. When a clock belongs to the experiment, suppose near contact the conductance and temperature difference have leading powers $a t^m$ and $b t^n$ on one side, with positive limiting temperatures $x_0,y_0$. The rate has leading term $ab^2 t^{m+2n}/(x_0 y_0)$. A vanishing conductance and a vanishing contrast can mask each other’s order. No power expansion is needed for the exact identity.

The surrounding contacts also matter. Zero total rate in a passive network requires equal temperatures along every positive conductance. Even across a contact of zero conductance, another active path can force equality. Without such a path the two components can have independent positive levels. The [network calculation](../methodologies/internal_relations_and_registry.py) retains every contact address in `thermal_exchange_relation`.

**How much must still be present?** Keep any measured temperatures on a finite network. Let every unmeasured temperature vary freely over positive values. For each connected pair of measured sites, let $w$ be the largest conductance threshold at which they remain connected using edges at or above the threshold. For measured levels $x,y$ put

$$M=\max w\frac{(x-y)^2}{xy},\qquad \frac{r M}{N-1}\leq\min \sum_e \sigma_e\leq L M.$$

Here $N$ is the number of sites (at least two), $L$ counts positive contacts including parallel ones, and $r$ is the smallest measured temperature divided by the largest. With no connected comparison take $M=0$ and with no measurements take $r=1$. The minimum is attained because clipping to the measured range can only reduce absolute log differences. A component without measurements can be constant.

For the lower bound each edge costs $4k\sinh^2((\log x-\log y)/2)\ge k(\log x-\log y)^2$ at its own levels. Sum along a simple path realizing the threshold. Cauchy–Schwarz bounds the cost below by $w\log^2(x/y)/(N-1)$ for the measured ends. Use $|\log(x/y)|\ge |x-y|/\max(x,y)$.

For the upper bound consider the nested components at every positive threshold. Each unmeasured site may take a measured level in the smallest such component containing it and a measurement. Sites never connected to a measurement may all take level 1. At the threshold of each edge, both assigned levels therefore come from its own component or agree. Its cost is at most $M$. This works simultaneously across ties. The implementation `thermal_bounds` retains one such assignment and the individual costs for connected measured sites.

For example, let two routes between levels 1 and $1+t$ have successive conductances $(1,t^3)$ and $(t,t)$, for $0<t<1$. The least possible total rate is of order $t^3$. Close either contact of the second route and the order becomes $t^5$. The direct contact can remain closed throughout. In general with measured ratios bounded away from zero, the order is the least over measured comparisons of the best path exponent plus twice the order of relative temperature contrast. The best path minimizes the largest conductance exponent along it. This follows from the bounds for finitely many positive power laws. No trajectory of the unmeasured sites is assumed. If instead the rates and contrast signs are supplied and some conductances are separately unknown, the contact laws yield fixed temperature ratios and strict comparisons between their relative scales. The nature of the unknown changes if conductances actually participate across contacts: equal positive rates and one common conductance force equal nonzero absolute log-temperature differences, excluding every odd cycle. With unspecified signs, every bipartite contact graph is realizable. With multiple equal-rate conductance groups, the signed simultaneous nullspace criterion in the same dossier gives all possible relative levels and conductances. For example, levels 4, 2, 1 at rate one require conductances 2, 2, 4/9; making the last conductance common too destroys the realization. [The exact joint-feasibility criterion](../PRESENTATION/PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md#which-occurrences-share-the-full-record) uses multiplicative cycle conditions and retains all admissible conductances; it does not presume a current reading.

### When does parity discern an actual distinction?

An odd/even reading of a declared integral quantity does not by itself determine its role. In the inscription scene, codepoint parity alone loses case differences, yet can become necessary in a minimal sufficient selection when a different check is available. In the equal-rate thermal scene, the parity of a closed contact walk is an existence condition when one conductance determines all nonzero contrasts. That does not divide temperatures into two actual levels. A positive even normalized log difference still denotes unequal temperatures; an arbitrary real log difference need not admit an integer unit at all.

When several groups have commensurate positive log lengths, their primitive joint parity patterns are exactly the nonzero parity lifts of the **exact** simultaneous equations in every feasible sign branch. Reducing the unqualified equation $2a-2b=0$ modulo two loses the restriction that both primitive lengths must be odd. For unequal rates at three contacts, sharing one conductance instead determines a unique finite value exactly when the square root of the largest rate exceeds the sum of the other two square roots. Zero-rate contacts in an active shared group impose equality and change which contact cycles exist after those equalities are taken into account. These are [attained thermal relations](https://github.com/TheCosmicPattern/dossiers/blob/main/PRESENTATION/PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md#which-occurrences-share-the-full-record), not assignments of odd/even to positive/negative.

For an exact integer relation $Ax=b$, a reported residue $p$ modulo $m$ satisfying $Ap=b\pmod m$ retains the residual class of $(b-A\widehat p)/m$ modulo $A\mathbb Z^n$. The class does not depend on the representative; it vanishes exactly when the same relation has an exact realization with that reading. For $2a-2b=0$ this detects the missing parity of the difference, not a second scene independently selected. [Exact residual proof](https://github.com/TheCosmicPattern/axioms/blob/main/axioms/residual_closure.md#which-residue-patterns-have-an-exact-realization).

In an actual cyclic carry scene, an exact seam quotient may fail to exist even when modular closure holds. [The exact seam-residue calculation](https://github.com/TheCosmicPattern/dossiers/blob/main/NUMERALS/NUM_11_REPTEND_CARRY_AND_RADIX_DILATION_DOSSIER.md#which-carries-can-be-recovered-from-a-closed-sequence) retains the condition for an odd carry, an even carry, or no admitted integer carry, including when the direct parity equations cannot tell. The [general integer-lift law](https://github.com/TheCosmicPattern/axioms/blob/main/axioms/residual_closure.md#which-residue-patterns-have-an-exact-realization) explains the difference with no privileged radix. NOT of a proposed joint realization, an unread mark, an even nonzero quantity, actual equality and a quantity outside the scope of parity are not interchangeable. Investigate which of these can actually participate in each scene.

## 2. Mathematical Specification (Carrier, Horizons, Signatures & Split Exactness)

| Mathematical Dimension | Exact Specification (`CONCEPT-SCENE`) |
|---|---|
| **Identifier & Notation** | `CONCEPT-SCENE` (`SCENE` ($K$, Complemented Domains)) — **Finite Verification Domains K and Self-Complementing Partition Structure** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x53` (`83`, `0b1010011`, 4-bit codeword `0000`) $\leftrightarrow$ `0x2C` (`44` = `','`; `83 + 44 = 127`, bit weight `4 + 3 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:alphabet_encoding_return` ($\lvert K \rvert = 117$, $\lvert H(p) \rvert \in [1, 2]$, $\lvert H(\Omega) \rvert \in [1, 1]$; anchor `('S', 83)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `(K, Omega, {q_a}_{a in Omega}, H(x; J)) anchored on alphabet_encoding_return (\|K\| = 117) across all 33 scenes` \| **Evaluation**: `O(SCENE; x, J) = (\|H(Omega)\|, U_1, U_2, E_12) partitioning K into 4 agreement/disagreement cells with U/M + E/M = 1` \| **Difference**: `5 Null-Place Scene Archetypes (E=0, \|N(R)\|=0, uniform bundle, rank-drop seam U in [0, 1] on \|K\|=117, gauge nullspace \|H(Omega)\|>1)` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | At any anchor $x \in K$ and retained observation subset $J \subseteq J_{\text{avail}}$, the domain partitions $K$ into the compatible horizon $H(x; J) = \{y \in K : q(J; y) = q(J; x)\}$ and its complementary excluded set $K \setminus H(x; J) = \{y \in K : q(J; y) \ne q(J; x)\}$. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | The disagreement-signature fiber partition across $J_{\text{avail}}$, where each candidate $y \in K$ is indexed by its exact disagreement subset `signature(y) = {j in J_avail : q(j; y) != q(j; x)}`, and `fibers[frozenset()] = H(Omega; x)` is the zero-disagreement equilibrium fiber. |
| **Kernel Residual ($\ker(q; s)$)** | The unresolved alias fiber $H(x; J) \setminus H(\Omega; x)$ of size $U(x; J) = \lvert H(x; J)\rvert - \lvert H(\Omega; x)\rvert$ (consisting of all candidates $y \in K$ whose disagreement signature `signature(y)` is non-empty on $J_{\text{avail}}$ yet disjoint from $J$: `signature(y) & J == frozenset()`), plus the intrinsic symmetry fiber $H(\Omega; x)$ whenever $\lvert H(\Omega; x)\rvert > 1$. |
| **Annihilator ($C \cdot E = 0$) & Closure** | With disagreement bitsets $\Sigma(x; y) = \{j \in J_{\text{avail}} : q(j; y) \ne q(j; x)\}$, restricting observations to a subset $J \subseteq J_{\text{avail}}$ applies the bitwise projection mask $\Sigma(x; y) \mapsto \Sigma(x; y) \cap J$. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`True`** (joint agreement has $U = 0$; aliases $U=1$, excluded $E=115$, $U+E=116$, forbidden joint pairs $\lvert N(R) \rvert = 7722$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Dyadic register powers $2^w$, width-$w$ ones'-complement $(2^w - 1) \oplus x$, signed contrast profile $D(h)$, and `[7,4,3]` / `[8,4,4]` Hamming weight enumerators \| **Complementary**: All-ones Mersenne masks $2^w - 1$ and variable-modulus Euclidean remainder fibers $n \bmod m$ \| `python3 methodologies/implicative_math_engine.py --lookup "CONCEPT-SCENE"` |

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \stackrel{q}{\underset{s}{\rightleftarrows}} I_p \longrightarrow 0, \qquad x = s(q(x)) + \bigl(x - s(q(x))\bigr).$$

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `S` (`U+0053` = 83 = `0x53`, 7-bit `0b1010011`, `[7,4,3]` codeword `0x52`, syndrome `1`, leader `0x01`, 7-bit complement `0x7F ^ 0x53 = 0x2C` = `','`); `K` (`U+004B` = 75 = `0x4B`, 7-bit `0b1001011`, `[7,4,3]` codeword `0x4B`, syndrome `0`, leader `0x00`, 7-bit complement `0x7F ^ 0x4B = 0x34` = `'4'`)

## 3. Five-Level Self-Complementing Partition Structure & Conservation Laws

### How This Arises Within the Joint System

**Scene as Joint Reference Context (`Contain + Exclusion = Scene Context`)**: A `SCENE` $\mathcal{S} = (K, \{O_j\}_{j \in \Omega})$ is a finite verification chart of the declared candidate set and observation family held together ($K = H(x; J) \sqcup (K \setminus H(x; J))$). Intersecting what readings $J \subseteq \Omega$ do not exclude narrows *inward* to compatible possibilities (`BETWIXT` & `BECAUSE` co-holding set tested by removal enlargement $H(x; J \setminus \{j\}) \supsetneq H(x; J)$, [`METHODS.md`](../METHODS.md) §2 `M7`), while differences defined in a common additive space satisfy the anti-parent cocycle $\delta_{\gamma \leftarrow \alpha}(x) = \delta_{\gamma \leftarrow \beta}(x) + \delta_{\beta \leftarrow \alpha}(x)$ and cross-scene continuations stand on an explicit transition carrier $A_T$ (`s: A_T -> K, t: A_T -> K'`). Across five concrete levels, $K$ forms a self-complementing binary partition:
1. **7-Bit Register Complement & Shared Code Core**: Every 7-bit register state $w \in \{0..127\}$ pairs with its bitwise complement $w' = \mathtt{0x7F} \oplus w = 127 - w$, satisfying $w + w' = 127$ and $\mathrm{wt}(w) + \mathrm{wt}(w') = 7$. Because `0x7F = 127` lies in the 8-element shared `[7,3,3]` core `{0, 25, 45, 52, 75, 82, 102, 127}`, complementing all 7 bits preserves both standard and cyclic `[7,4,3]` codewords.
2. **8-Seat Boolean Truth-Table Complement**: Every 3-input Boolean truth table `mask` $\in \{0..255\}$ pairs with its bitwise output complement `255 ^ mask`, while its Algebraic Normal Form (`ANF`) separates affine terms (`wt <= 1`) from nonlinear synergy terms (`wt > 1`).
3. **Carrier Indicator & Signed-Character Complement**: Inside any domain $K$, the indicator vector of compatible states $\mathbf{1}_{H(x; J)} \in \{0,1\}^K$ and the indicator vector of excluded states $\mathbf{1}_{K \setminus H(x; J)}$ are exact bitwise complements:

   $$\mathbf{1}_{K \setminus H(x; J)}(y) = 1 \oplus \mathbf{1}_{H(x; J)}(y), \qquad \chi_{K \setminus H(x; J)}(y) = -\chi_{H(x; J)}(y) \in \{-1, +1\},$$

   and joining two observations with signed indicators $\chi_0, \chi_1$ gives $\chi_{H_0 \cap H_1} = \frac{\chi_0 \chi_1 + \chi_0 + \chi_1 - 1}{2}$.
4. **Reverse-Complement Histogram Profile**: Reversing a histogram row $\nu \mapsto \nu^{\mathrm{rev}}$ reverses and negates its entire signed contrast profile: $D(\nu^{\mathrm{rev}})_h = -D(\nu)_{m-h}$ (with $D_0 = -D_m = -N$).
5. **Complementary Floor and Ceiling Sections**: On `{0, ..., B-1}`, the $m$ attained floor positions $V(m, B; x) = \lfloor B x / m \rfloor$ and the $n = B - m$ omitted ceiling positions $H(m, B)(j) = \lfloor (B j - 1)/(B - m) \rfloor$ partition `{0, ..., B-1}` disjointly, shifting each attained element by $V(m, B; x) - x = \beta(m, B; x)$.

### Co-Present Coordinates Across the Shared Scene

Because a verification domain $K$ partitions cleanly into compatible states $H(x; J)$ and excluded states $K \setminus H(x; J)$, it defines the **domain-normalization capacity** $M(x) = |K| - |H(\Omega; x)| = U(x; J) + E(x; J)$ co-present in [`CONCEPTS/INDEX_DOSSIER.md`](INDEX_DOSSIER.md) and [`OP-NORM-SCENE`](../OPERATORS/OP_13_DOUBLE_SLASH_SCENE_NORM_DOSSIER.md) (`//s`). Without a declared domain $K$, complementation `!` lacks a finite normalization denominator $M(x)$.

### Involutions, Complements & Annihilators

**Finite-domain counting conservation**: For any finite domain $K$, anchor $x \in K$, available observations $J_{\text{avail}}$, and retained subset $J \subseteq J_{\text{avail}}$:

$$U(x; J) + E(x; J) = M(x), \qquad (D_{\text{empty}} - D_{\text{full}})\,U(x; J) = (D(J; x) - D_{\text{full}}(x))\,M(x),$$

where $D_{\text{empty}} = |K|$, $D_{\text{full}}(x) = 2|H(\Omega; x)| - |K|$, and $D(J; x) = 2|H(x; J)| - |K| = |H(x; J)| - |K \setminus H(x; J)|$. At $J = \varnothing$, $(U, E) = (M(x), 0)$; at $J = J_{\text{avail}}$, $(U, E) = (0, M(x))$.

## 4. The Five Null-Place Scene Archetypes — Exact 1 + 1 + 4 + 16 + 11 = 33 Partition

Every verified equation scene $K$ induces a two-observation contingency partition around its anchor $x \in K$, splitting $K$ into four disjoint agreement/disagreement cells $(F_\varnothing,\, F_{\{1\}},\, F_{\{0\}},\, F_{\{0,1\}})$ of sizes $(\lvert H(\Omega; x)\rvert,\, U_1(x),\, U_2(x),\, E_{12}(x))$ summing to $\lvert K\rvert$, alongside the global forbidden-pair set $N(R) = (I_1 \times I_2) \setminus A(R)$. Classifying where these invariants vanish partitions all **33 verified scenes** into **five mutually exclusive Null-Place Archetypes (`1 + 1 + 4 + 16 + 11 = 33`)**:

| Null-Place Archetype | Defining Null / Gauge Invariant | Count | Representative Scenes | Structural Mechanism |
|---|---|---:|---|---|
| **Archetype I** (Null Boundary Exclusion & Null Forbidden Pairs) | $E(x) = 0,\; \lvert N(R)\rvert = 0,\; \lvert H(p)\rvert = \lvert K\rvert$ | **`1`** | `holonomy_not_emission` | Closed-loop boundary circulation vanishes identically across all states (`E = 0`, `\|H(p)\| = \|K\| = 4`), emptying both excluded contingency shells (`\|F_{0}\| = \|F_{0,1}\| = 0`) and leaving interior Poynting cross-flux `E x B` and field energy density in Observation 2. |
| **Archetype II** (Null Forbidden Joint Pairs (Free Cartesian Product)) | $\lvert N(R)\rvert = 0,\; E(x) > 0,\; \lvert H(\Omega)\rvert = 1$ | **`1`** | `admission_joint_parameters` | Zero joint output pairs are forbidden (`N(R) = empty <=> A(R) = I_1 x I_2 = 2 x 2 = 4`), so all four agreement/disagreement contingency cells have unit weight `(1, 1, 1, 1)` and independent marginal channels intersect uniquely without cross-channel coupling defects. |
| **Archetype III** (Uniform Positive-Alias Fiber Bundle (No Singular Rank Seam)) | $U_{\min} > 0,\; \lvert N(R)\rvert > 0,\; \lvert H(\Omega)\rvert = 1$ | **`4`** | `dependent_constants`, `empty_source_not_zero`, `electromagnetic_gauge_transport` (+1 more) | Single-observation unresolved aliasing is strictly positive at every state (`U_min >= 1`), while joint observation resolves every point to a singleton (`\|H(Omega)\| = 1`), giving non-singleton primary agreement classes at every sampled occurrence (e.g., gauge shifts cancelling uniformly or midpoint calibration telescoping). |
| **Archetype IV** (Mixed Regular/Singular Stratum (Null-Alias Loci vs. Rank-Drop Seams)) | $U_{\min} = 0 < U_{\max},\; \lvert H(\Omega)\rvert = 1$ | **`16`** | `alphabet_encoding_return`, `ancilla_counterexample`, `cosmological_units` (+13 more) | Regular loci already have null aliasing (`U = 0`: digits and `VAR-*` variants without uppercase twins, or `dv != 0` dynamic trajectories), whereas singular/symmetric loci jump to `U > 0` (`t = 0` flat lift, `dv = 0` turnaround valley, `s = 0` Kraus damping, or `A/a` case pairs) until Observation 2 pins the branch. |
| **Archetype V** (Intrinsic Gauge / Symmetry Nullspace Surviving Joint Observation) | $\max \lvert H(\Omega)\rvert > 1$ (surviving symmetry fiber) | **`11`** | `action_coefficient_return`, `atomic_dependencies`, `energy_coercive_bound` (+8 more) | Even after adjoining all declared observations (`U(x; Omega) = 0`), a non-singleton symmetry or singular fiber `\|H(Omega)\| > 1` survives (transformer zero-power origin `(0,0,s)`, `O(2)` wave phase in `maxwell_flux_bound`, sign reflection `q <-> -q`, or `m = 0` pencil degeneracy), exhibiting unresolved distinctions in the two supplied readings; a further native condition or reading may distinguish them, without requiring an external pin. |

### Complete 33-Row Master Scene Null-Place Table

| Scene (`domain:scene_name`) | Archetype | $\lvert K\rvert$ | $\lvert H(p)\rvert$ | $\lvert H(\Omega)\rvert$ | `U` Range | $\lvert N(R)\rvert$ | 4-Cell Contingency `(Agree, Obs1Only, Obs2Only, Neither)` |
|---|---|---:|---|---|---|---:|---|
| `interaction_constitution:action_coefficient_return` | **Archetype V** | `54` | `[1, 14]` | `[1, 3]` | `[0, 12]` | `188` | `(2, 12, 1, 39)` (`xor_gap=0`) |
| `interaction_constitution:admission_joint_parameters` | **Archetype II** | `4` | `2` | `1` | `1` | `0` | `(1, 1, 1, 1)` (`xor_gap=0`) |
| `interaction_constitution:alphabet_encoding_return` | **Archetype IV** | `117` | `[1, 2]` | `1` | `[0, 1]` | `7722` | `(1, 1, 0, 115)` (`xor_gap=1`) |
| `interaction_constitution:ancilla_counterexample` | **Archetype IV** | `3` | `[1, 2]` | `1` | `[0, 1]` | `3` | `(1, 1, 0, 1)` (`xor_gap=1`) |
| `interaction_constitution:atomic_dependencies` | **Archetype V** | `24` | `[6, 12]` | `[1, 2]` | `[5, 10]` | `30` | `(2, 10, 0, 12)` (`xor_gap=1`) |
| `interaction_constitution:cosmological_units` | **Archetype IV** | `48` | `[1, 5]` | `1` | `[0, 4]` | `176` | `(1, 4, 2, 41)` (`xor_gap=0`) |
| `interaction_constitution:dependent_constants` | **Archetype III** | `16` | `8` | `1` | `7` | `16` | `(1, 7, 0, 8)` (`xor_gap=1`) |
| `interaction_constitution:empty_source_not_zero` | **Archetype III** | `5` | `[2, 3]` | `1` | `[1, 2]` | `5` | `(1, 2, 0, 2)` (`xor_gap=1`) |
| `interaction_constitution:energy_coercive_bound` | **Archetype V** | `36` | `[1, 8]` | `[1, 3]` | `[0, 7]` | `49` | `(1, 7, 5, 23)` (`xor_gap=0`) |
| `interaction_constitution:finite_return` | **Archetype IV** | `5` | `[1, 2]` | `1` | `[0, 1]` | `4` | `(1, 1, 1, 2)` (`xor_gap=0`) |
| `interaction_constitution:holonomy_not_emission` | **Archetype I** | `4` | `4` | `1` | `3` | `0` | `(1, 3, 0, 0)` (`xor_gap=0`) |
| `interaction_constitution:join_projection_order` | **Archetype IV** | `5` | `[1, 2]` | `1` | `[0, 1]` | `4` | `(1, 1, 1, 2)` (`xor_gap=0`) |
| `interaction_constitution:linear_elimination` | **Archetype IV** | `25` | `[1, 5]` | `1` | `[0, 4]` | `200` | `(1, 4, 0, 20)` (`xor_gap=1`) |
| `interaction_constitution:maxwell_flux_bound` | **Archetype V** | `81` | `[1, 32]` | `[1, 16]` | `[0, 20]` | `15` | `(4, 20, 16, 41)` (`xor_gap=0`) |
| `interaction_constitution:passive_storage_balance` | **Archetype IV** | `25` | `[1, 8]` | `1` | `[0, 7]` | `125` | `(1, 7, 0, 17)` (`xor_gap=1`) |
| `interaction_constitution:port_dual_transport` | **Archetype V** | `75` | `[6, 27]` | `[1, 3]` | `[5, 26]` | `390` | `(1, 26, 0, 48)` (`xor_gap=1`) |
| `interaction_constitution:power_preserving_interconnection` | **Archetype V** | `50` | `[2, 16]` | `[1, 2]` | `[0, 15]` | `197` | `(1, 15, 0, 34)` (`xor_gap=1`) |
| `interaction_constitution:quantum_channel_admission` | **Archetype V** | `21` | `[1, 9]` | `[1, 3]` | `[0, 8]` | `72` | `(1, 8, 2, 10)` (`xor_gap=0`) |
| `interaction_constitution:quantum_context_return` | **Archetype IV** | `7` | `[1, 5]` | `1` | `[0, 4]` | `8` | `(1, 4, 2, 0)` (`xor_gap=1`) |
| `interaction_constitution:quantum_gram_bound` | **Archetype V** | `36` | `[1, 9]` | `[1, 4]` | `[0, 7]` | `48` | `(2, 7, 0, 27)` (`xor_gap=1`) |
| `interaction_constitution:regular_lift_counterexample` | **Archetype IV** | `9` | `[1, 2]` | `1` | `[0, 1]` | `6` | `(1, 1, 3, 4)` (`xor_gap=0`) |
| `interaction_constitution:rlc_mechanical_return` | **Archetype V** | `144` | `[8, 16]` | `[1, 4]` | `[4, 15]` | `757` | `(1, 15, 1, 127)` (`xor_gap=0`) |
| `interaction_constitution:thermochemical_sign` | **Archetype V** | `244` | `[1, 24]` | `[1, 14]` | `[0, 18]` | `5586` | `(6, 18, 12, 208)` (`xor_gap=0`) |
| `magnetic:common_reference_return` | **Archetype IV** | `125` | `[1, 19]` | `1` | `[0, 18]` | `200` | `(1, 18, 4, 102)` (`xor_gap=0`) |
| `magnetic:cycle_flux_return` | **Archetype IV** | `27` | `[1, 7]` | `1` | `[0, 6]` | `162` | `(1, 6, 0, 20)` (`xor_gap=1`) |
| `magnetic:electromagnetic_gauge_transport` | **Archetype III** | `6` | `3` | `1` | `2` | `6` | `(1, 2, 0, 3)` (`xor_gap=1`) |
| `magnetic:grounded_harmonic_offset` | **Archetype IV** | `108` | `[1, 6]` | `1` | `[0, 5]` | `984` | `(1, 5, 8, 94)` (`xor_gap=0`) |
| `magnetic:magnetic_absolute_scale_return` | **Archetype IV** | `81` | `[1, 3]` | `1` | `[0, 2]` | `1890` | `(1, 2, 2, 76)` (`xor_gap=0`) |
| `magnetic:mutual_energy_cross_terms` | **Archetype IV** | `25` | `[1, 4]` | `1` | `[0, 3]` | `200` | `(1, 3, 0, 21)` (`xor_gap=1`) |
| `magnetic:nonlinear_energy_coenergy` | **Archetype IV** | `9` | `[1, 2]` | `1` | `[0, 1]` | `36` | `(1, 1, 0, 7)` (`xor_gap=1`) |
| `magnetic:nonlinear_feedforward_composes` | **Archetype IV** | `30` | `[1, 2]` | `1` | `[0, 1]` | `190` | `(1, 1, 19, 9)` (`xor_gap=0`) |
| `magnetic:section_independent_calibration` | **Archetype III** | `32` | `2` | `1` | `1` | `480` | `(1, 1, 0, 30)` (`xor_gap=1`) |
| `magnetic:sensor_law_not_storage_law` | **Archetype V** | `20` | `[2, 4]` | `[1, 2]` | `[1, 2]` | `72` | `(2, 2, 0, 16)` (`xor_gap=1`) |

## 5. The Four Null-Place Regimes of the 21 Typed Greek Operations — Exact 4 + 2 + 8 + 7 = 21 Partition

Across the **21 typed Greek operations** (`ax_mod.GREEK_OPERATOR_NAMES`), the same null-place invariants classify how primary arithmetic/combinatorial projections interact with their companion coordinates into **four exact regimes (`4 + 2 + 8 + 7 = 21`)**:

| Regime | Defining Invariant | Count | Operations | Structural Role |
|---|---|---:|---|---|
| **Regime G1** | $U(x) = 0$ globally, $\lvert H(\Omega)\rvert = 1$ | **`4`** | `zeta`, `sigma`, `psi`, `Pi_prod` | Observation 1 is already injective on `K` (`\|H(p)\| = 1, U = 0` at every state), so Observation 2 extracts a coarser structural invariant (divisor-totient decomposition, Hamming weight, LSB parity, or prime-subset sum) rather than resolving primary collisions. |
| **Regime G2** | $\lvert N(R)\rvert = 0$ ($8 \times 16 = 128$), $U > 0$, $\lvert H(\Omega)\rvert = 1$ | **`2`** | `epsilon`, `kappa` | Zero joint pairs are forbidden (`\|N(R)\| = 0` on `8 x 16 = 128` words): `[7,4,3]` syndrome leader `epsilon(w)` (`\|H\| = 16`) and codeword center `kappa(w)` (`\|H\| = 8`) factor `F_2^7` into an exact Cartesian product `w = epsilon(w) ^ kappa(w)`. |
| **Regime G3** | $\lvert N(R)\rvert > 0,\; U_{\max} > 0,\; \lvert H(\Omega)\rvert = 1$ | **`8`** | `Phi`, `mu`, `tau`, `omega`, `chi`, `Delta`, `Sigma_sum`, `Theta_total` | Observation 1 collapses arithmetic or coboundary equivalence classes (`U > 0`, e.g. `2 + 5 = 7` in `Sigma_sum`, constant shifts `(1,1,1)` in `Delta`, equal totients in `mu`), and Observation 2 eliminates all aliases down to `\|H(Omega)\| = 1` across a constrained joint locus (`\|N(R)\| > 0`). |
| **Regime G4** | $\max \lvert H(\Omega)\rvert > 1$ (intentional symmetry/torsion quotient) | **`7`** | `phi`, `lambda`, `nu_p`, `rho`, `Iota_incidence`, `Gamma_overlap`, `Eta_unit` | Joint `(Obs 1, Obs 2)` invariants intentionally quotient out a finite symmetry or non-divisibility fiber (`S_4` bit-position permutations in `Iota_incidence` / `Gamma_overlap`, `k nmid L` zero-gated pairs in `phi`, `nu_p(n) = 0` prime independence in `nu_p`, or `r = 0` zero-absorber in `rho`). |

### Complete 21-Row Typed Greek Operation Null-Place Table

| Operation | Regime | $\lvert K(\mathrm{op})\rvert$ | $\lvert H(p)\rvert$ | $\lvert H(f)\rvert$ | $\lvert H(\Omega)\rvert$ | `U` Range | Marginal Grid $\lvert U(R)\rvert$ | $\lvert N(R)\rvert$ |
|---|---|---:|---|---|---|---|---|---:|
| `Phi` | **Regime G3** | `34` | `[1, 11]` | `1` | `1` | `[0, 10]` | `12x34=408` | `374` |
| `phi` | **Regime G4** | `72` | `[2, 43]` | `[2, 12]` | `[2, 12]` | `[0, 37]` | `4x11=44` | `33` |
| `zeta` | **Regime G1** | `16` | `1` | `1` | `1` | `0` | `16x16=256` | `240` |
| `mu` | **Regime G3** | `16` | `[1, 4]` | `1` | `1` | `[0, 3]` | `7x16=112` | `96` |
| `lambda` | **Regime G4** | `15` | `[1, 5]` | `[1, 3]` | `[1, 3]` | `[0, 3]` | `6x8=48` | `40` |
| `tau` | **Regime G3** | `24` | `[1, 9]` | `1` | `1` | `[0, 8]` | `7x24=168` | `144` |
| `omega` | **Regime G3** | `24` | `[1, 13]` | `1` | `1` | `[0, 12]` | `3x24=72` | `48` |
| `nu_p` | **Regime G4** | `72` | `[1, 48]` | `[1, 10]` | `[1, 3]` | `[0, 47]` | `5x24=120` | `80` |
| `rho` | **Regime G4** | `112` | `[6, 26]` | `[1, 62]` | `[1, 21]` | `[2, 24]` | `7x6=42` | `16` |
| `chi` | **Regime G3** | `16` | `8` | `1` | `1` | `7` | `2x16=32` | `16` |
| `Delta` | **Regime G3** | `27` | `[1, 3]` | `1` | `1` | `[0, 2]` | `19x27=513` | `486` |
| `epsilon` | **Regime G2** | `128` | `16` | `8` | `1` | `15` | `8x16=128` | `0` |
| `kappa` | **Regime G2** | `128` | `8` | `16` | `1` | `7` | `16x8=128` | `0` |
| `sigma` | **Regime G1** | `16` | `1` | `[1, 6]` | `1` | `0` | `16x5=80` | `64` |
| `psi` | **Regime G1** | `16` | `1` | `8` | `1` | `0` | `16x2=32` | `16` |
| `Pi_prod` | **Regime G1** | `16` | `1` | `[1, 2]` | `1` | `0` | `16x12=192` | `176` |
| `Sigma_sum` | **Regime G3** | `16` | `[1, 2]` | `1` | `1` | `[0, 1]` | `12x16=192` | `176` |
| `Iota_incidence` | **Regime G4** | `256` | `[1, 81]` | `[1, 108]` | `[1, 32]` | `[0, 80]` | `16x5=80` | `32` |
| `Gamma_overlap` | **Regime G4** | `256` | `[1, 108]` | `[1, 108]` | `[1, 108]` | `0` | `5x5=25` | `20` |
| `Eta_unit` | **Regime G4** | `62` | `[1, 5]` | `[1, 5]` | `[1, 5]` | `[0, 4]` | `32x32=1024` | `988` |
| `Theta_total` | **Regime G3** | `64` | `[1, 12]` | `1` | `1` | `[0, 11]` | `10x64=640` | `576` |

## 6. What actually participates in the wording?

“Motion” and “rest” can be distinguished when the scene supplies them; they are not two grammatical registers into which every assertion falls. A mathematical law, an evolving arrangement, a possible occurrence, an observation, a calculation, a proof and their inscription can participate together. The surrounding conditions determine the function of particular words, notation and their placement.

- In the Collatz scene, a start **descends below itself** refers to an attained relative inequality under the actual iteration. A statement that a start **can descend** has a different quantifier. Neither licenses a universal trajectory bound by itself. A standing criterion can participate in an event without itself being a moving object.
- In an affine run $u+Wq$ and $v+Mq$, expressing the relation as “takes” is legitimate when the specified map acts on those inputs; neither the word nor the ordered display defines a privileged direction in a different scene.
- At the thermal junction, “matched” can retain arbitrary support motion under maintained damping, but a sustained match with heating-induced damping forces zero junction velocity. The word, aspect, duration, heat law and measurement together discern the result. Negating “motion” or replacing the verb cannot supply that relation. See [the heated contact](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#what-if-the-motion-itself-changes-the-damping).
- In the equal-rate contact network above, “each conductance is unknown” and “the same conductance is unknown” allow different arrangements. The scope of a determiner and all the actual contacts participate; the resulting algebra distinguishes a feasible triangle from one that cannot occur.

Read grammatical constructions, punctuation, grouping, diagrams, whitespace and mathematical notation with the same accountability. An aspect, spatial relation, implication, modality, restriction, comparison, attribution, omission or reference may contribute independently or jointly here; what it does is discerned in the whole field of fields, not assigned by its name. The [shared working source](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/plugins/presentation-accountability/skills/presentation-accountability/SKILL.md) gives further resources. The purpose is to make each actual claim and its consequences discernible, not to identify every sentence with a preselected partition.

### Five Distinct Negation and Complement Operations Across a Scene

Conflating bitwise flips, set complements, forbidden pairs, and rounding reflections causes false closure claims. These five complement operations in the present constructions must remain strictly typed; other scenes need not have these operations:

| Level | Operation & Formula | Carrier & Ambient Bound | Involution / Conservation Law | What It Excludes or Swaps |
|---|---|---|---|---|
| **1. 7-Bit Register Flip** | $c' = \mathtt{0x7F} \oplus c = 127 - c$ | Fixed 7-bit ASCII cube $\mathbb{F}_2^7$ (`128` words) | $c + c' = 127$, $\mathrm{wt}(c) + \mathrm{wt}(c') = 7$, preserves shared `[7,3,3]` code core | Mirrors punctuation/digits `0x20..0x3F` onto `@, A..Z, [_]` `0x40..0x5F` |
| **2. Width-Wall / 2-Adic Flip** | $\sigma_w(x) = (2^w - 1) \oplus x$ and $n(z) = -1 - z$ | Finite register $\{0..2^w-1\}$ or unbounded $\mathbb{Z}$ | $(-x) \bmod 2^w = (\sigma_w(x) + 1) \bmod 2^w$; $z + n(z) = -1$ flips parity | Separates carry-free ones'-complement bit inversion from additive negation |
| **3. Carrier Exclusion (`!`)** | $K \setminus H(x; J) = \{y \in K : q(J; y) \ne q(J; x)\}$ | Declared finite verification scene $K$ | $U(x; J) + E(x; J) = M(x)$; involutive only while $K$ stays fixed | Rules out states incompatible with retained observations $J$ (`E` states) |
| **4. Forbidden Joint Pairs** | $N(R) = (I_1 \times I_2) \setminus A(R)$ | Marginal output grid $U(R) = I_1 \times I_2$ | $\lvert U(R)\rvert = \lvert A(R)\rvert + \lvert N(R)\rvert$; vanishes iff the recorded joint output set is the full product of its marginals; this does not imply independent native parameters or multiplicities | Isolates phantom cross-channel combinations never co-realized on any $x \in K$ |
| **5. Floor / Ceiling Section Swap** | $\lfloor x \rfloor + (-\lfloor -x \rfloor) = \lfloor x \rfloor + \lceil x \rceil$ | Real/rational quotients $x = b n / m \in \mathbb{Q}$ and deck $\{0..B-1\}$ | $\lceil x \rceil - \lfloor x \rfloor = [x \notin \mathbb{Z}]$; $V(m,B) \sqcup H(m,B) = \{0..B-1\}$ | Swaps lower attained staircase $V(m,B)$ against upper omitted cut set $H(m,B)$ |

### Five Centrality Biases Removed Across Scenes, Charts & Models

1. **Radix & Single-Plane Bias ($\chi(a b^j) = \chi(a)(-1)^{H j}$)**: For any odd prime $p$ and coprime base $b$ ($L = \operatorname{ord}_p(b)$, $H = (p-1)/L$), quadratic character along the orbit alternates iff $H$ is odd. At $p = 7$, $A = \{1, 2, 4\}$ ($x^3 + x + 1$) and $B = \{3, 5, 6\} = -A$ ($x^3 + x^2 + 1$) form two co-equal projective planes of order $2$ sharing only $\{0, \mathbf{1}_7\}$ (`42 = 21 + 21` affine group split, Betti `(1, 8, 0)`). Power-of-2 / byte / hex radices ($b \equiv 1, 2, 4 \pmod 7$) stay on one plane under shift motion, whereas $b = 10 \equiv 3 \pmod 7$ exchanges $A \leftrightarrow B$ at every step ([`spectral_deconvolution_and_secded_stream.py`](../demonstrators/spectral_deconvolution_and_secded_stream.py)).
2. **Single-Model Conservation & Central-Hub Port Bias (`77 / 140 / 168` Arbitrage)**: On the `42`-contact `7`-port `14`-parity monitor $(d_s, c_s)$, neither unconstrained placement (`1,024` words, `616` size-10 families) nor conserved population ($\sum_s c_s = 0$, `512` words, `1,232` size-9 families) stands alone: their delta has `77` invariant 4-footprints, `140 = 28 + 112` odd footprints absent under conservation, and `168` minimal 6-footprints (each uniquely two disjoint triples), while every one of the `14` readings appears in `792 / 1,232` sufficient balanced families (`0` hub centrality, $\operatorname{im}_{\mathrm{free}} = \operatorname{im}_{\mathrm{bal}} \cup (\operatorname{im}_{\mathrm{bal}} \oplus P)$; [`sensor_calibration_permutation_tomography.py`](../demonstrators/sensor_calibration_permutation_tomography.py)).
3. **State Displacement vs. Observer Seating Delta (`d` vs. `rd`)**: Aligning cyclic polynomial coefficient order ($\alpha^i = c_0 + c_1 x + c_2 x^2$) with bit-reversed numeral order leaves observer reading delta $\mathrm{rd} = 0$ on the `3` palindromic syndromes $\{010, 101, 111\}$ (`64` 7-bit words including `000`) and $\mathrm{rd} = 101_2$ on the `4` chiral syndromes (`64` words), keeping state residual $d$ distinct from observer chart delta $\mathrm{rd}$ ([`non_von_neumann_epoch_and_untime_control.py`](../demonstrators/non_von_neumann_epoch_and_untime_control.py)).
4. **Composite Readout-Complement Kernel & Unitary Local-Factor Separation**: Across any base $b \ge 2$ and modulus $m \ge 2$, $W_N(r) + W_N((-r)\bmod m) = (b^N - 1)[r \ne 0] + [r \in K_N \wedge r \ne 0]$ ($K_N = \{r : m \mid b^N r\}$), while unitary residue-cycle determinants $\det(I - \rho p^{1/2-s}U)$ have zeros on $\operatorname{Re}(s) = \frac{1}{2} + \frac{\log\rho}{\log p}$ (`1/2` iff $\rho = 1$) yet differ from Riemann Euler coefficients $1/n$ already at $n = 1$ whenever $L > 1$.
5. **Rectangular Aspect-Ratio & Hard-Threshold Spectral Bias**: On rectangular $M \times N$ Casorati patches ($\lambda_\pm = \sigma(\sqrt{M}\pm\sqrt{N})$), $D(y) = (y^2 - \lambda_+^2)(y^2 - \lambda_-^2)$ separates unbiased spike magnitude $\theta_{\mathrm{spike}}(y)^2 = \frac{1}{2}(y^2 - \frac{\lambda_+^2+\lambda_-^2}{2} + \sqrt{D(y)})$ from subspace-cosine-weighted Frobenius reconstruction $\eta_{\mathrm{GD}}(y)^2 = \theta_{\mathrm{spike}}(y)^2 c_U^2 c_V^2 = D(y)/y^2$, eliminating both hard-threshold boundary bias and square-matrix ($\lambda_- = 0$) aspect bias ([`spiked_casorati_svd_and_fd_epoch_sieve.py`](../demonstrators/spiked_casorati_svd_and_fd_epoch_sieve.py)).

## 7. Anchor Ambiguity Resolution, Boundary Conditions & Scope Guard

- **Distinguishability Partition (`interaction_constitution:alphabet_encoding_return`, $|K| = 117$)**: Evaluating Observation 1 at anchor `('S', 83)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 115$ states ($M(x) = 116$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -113$ across $[-115, -113]$):

$$U(x; a) + E(x; a) = 1 + 115 = 116 = M(x), \qquad \frac{1}{116} + \frac{115}{116} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype IV (`U_min = 0 < U_max, |H(Omega)| = 1`)**. At `('S', 83)` the counts agreeing on both, 1 alone, 2 alone and neither are `(1, 1, 0, 115)` out of `|K| = 117`, with `U_2(x) = 0` (agreement on 2 implies agreement on 1 here), `U_min = 0 < U_max = 1` (the implication from 1 to 2 holds elsewhere). Case groups have 50 doubletons and 17 singletons including final sigma. Inscriptions distinguish all 117 entries. Case changes need not flip the same bits. One XOR of present disagreement patterns is missing (`xor_gap = 1`).
- **Directional Determination (`Strict Refinement (Obs 2 -> Obs 1, forward fails)`)**: Agreement on 2 implies agreement on 1 throughout. Agreement on 1 permits different values of 2 somewhere in this table. Out of `7839` marginal output combinations, only `117` occur on valid states, leaving **`|N(R)| = 7722` impossible joint pairs** (for instance `(('case-family', 'Latin', 'S'), (('LAT-A', 'Channel Admission, Coordinate Frame Datum & Case Bit Split'), ('Latin', 'upper', 'A'), ('discrete-codepoint', 65))), (('case-family', 'Latin', 'S'), (('LAT-A', 'Channel Admission, Coordinate Frame Datum & Case Bit Split'), ('Latin', 'lower', 'A'), ('discrete-codepoint', 97)))`).
- **Shared occurrence**: The separate columns admit `7839` combinations. Only `117` occur together. Forgetting their correspondence admits `7722` impossible combinations. No evaluation order is required. With case relation available, one further upper-case bit suffices throughout this table. S and s show why zero bits cannot suffice uniformly.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:alphabet_encoding_return` (explicit operator annihilator in Section 2).
- **Change of description**: The detailed column alone distinguishes all 117 entries. Even its inscription alone suffices. The selections in Section 1 describe all alternatives available in the six native observations.
- **Additional Domain Note**: Across all `33` verified scenes (`1 + 1 + 4 + 16 + 11 = 33`) and `21` typed Greek operations (`4 + 2 + 8 + 7 = 21`), five distinct complement operations (`0x7F ^ c`, `(2^w-1) ^ x`, `K \ H(x; J)`, `N(R)`, and floor/ceiling section swap) act on separate carriers and never interchange without an explicit intertwiner. On binary relations $R \subseteq \{0,1\}^n$, coordinatewise-AND positive Horn closure fabricates `28` false words on `[7,4,3]` and `36` on `[8,4,4]`, whereas complement polarization $\iota(x) = (x, \mathbf{1}_n \oplus x)$ yields `0` hallucinations; under row restriction $R' \subseteq R$, target determinism holds monotonically while count independence $\Delta(x,y) = 0$ holds across all `16` $2\times 2$ survival masks $H \in \{0,1\}^{2\times 2}$ iff $\det H = 0$; and non-metric relabeling equivalence $g = \pi \circ f$ holds iff $\ker f = \ker g$ (`5,056 / 65,536` 4-state function pairs).
- **Verified Equation Domains**:
  - **`interaction_constitution:alphabet_encoding_return`** (`|K| = 117`, attained output pairs `|A(R)| = 117`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 67 x 117 = 7839`, **impossible joint pairs `|N(R)| = 7722`**): `|H(p)| in [1, 2]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 1]`, span `M in [116, 116]`, contrast `D in [-115, -113]`. Anchor `('S', 83)` -> `Obs 1 = ('case-family', 'Latin', 'S')`, `Obs 2 = (('LAT-S', 'Canonical Section, Kraus Damping & Prefix Summation'), ('Latin', 'upper', 'S'), ('discrete-codepoint', 83))` (`|H(p)|=2`, `E=115`, `|H(Omega)|=1`, `U=1`, `M=116`, `D=-113`).
  - **`interaction_constitution:passive_storage_balance`** (`|K| = 25`, attained output pairs `|A(R)| = 25`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 6 x 25 = 150`, **impossible joint pairs `|N(R)| = 125`**): `|H(p)| in [1, 8]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 7]`, span `M in [24, 24]`, contrast `D in [-23, -9]`. Anchor `(-2, -1)` -> `Obs 1 = 5/2`, `Obs 2 = ((-1, 3), -1, -1)` (`|H(p)|=8`, `E=17`, `|H(Omega)|=1`, `U=7`, `M=24`, `D=-9`).
  - **`interaction_constitution:linear_elimination`** (`|K| = 25`, attained output pairs `|A(R)| = 25`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 9 x 25 = 225`, **impossible joint pairs `|N(R)| = 200`**): `|H(p)| in [1, 5]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [0, 4]`, span `M in [24, 24]`, contrast `D in [-23, -15]`. Anchor `(-2, 2)` -> `Obs 1 = 0`, `Obs 2 = (-2, 2)` (`|H(p)|=5`, `E=20`, `|H(Omega)|=1`, `U=4`, `M=24`, `D=-15`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`CONCEPT-SCENE`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 115` excluded (distinct from 7-bit complement `0x7F ^ 0x53 = 0x2C` = `','`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 1` unresolved (`U in [0, 1]`, `U + E = 116 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 7722$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Joint agreement** | All occurrences with the same recorded values $H(x; \Omega)$ | Every joint record occurs once. |
| **Every-reading exclusion / Out-of-domain** | States ruled out by every reading ($\bigcap_j (K \setminus H(x; j))$) differ from joint incompatibility (excluded by at least one: $\bigcup_j (K \setminus H(x; j))$). An input outside the domain belongs to neither set. | An unavailable value is not numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 117 \hookrightarrow K'$; 12-bit vector `0xD77` (`512/4096` closures, key `A1_PRINTABLE_MIRROR`, `A2_EVEN_PARITY_INDEX`, `A5_MAJORITY_EXCLUDED`, `A8_OBS2_DETERMINES_OBS1`, `A11_STAIRCASE_OR_SLICE_INVARIANT`; attribute `A3_INTERIOR_SLOT` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 8. Related Dossiers, Sequence Bridges & Self-Check Verification

- **Atlas & Master Index**: [`CONCEPTS/00_SCENE_AND_INDEX_ATLAS.md`](00_SCENE_AND_INDEX_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: logical complement, bitwise complement, fixed-carrier set complement, kernel pair `Eq`, and Hamming syndrome
- **Typed Greek Operations**: `sigma` (`(2^w - 1) ^ x`), `Eta_unit` (`(((2^w - 1) ^ x) + 1) mod 2^w`), `epsilon` & `kappa` (`w = kappa(w) ^ epsilon(w)`), `chi` (signed indicator)
- **Latin & Companion Roles**: [`LAT-S`](../FIELDS/08_PHYSICS/LAT_S_DOSSIER.md) (canonical section & domain index), [`LAT-H`](../FIELDS/06_DESCRIPTION/LAT_H_DOSSIER.md) (compatible horizon $H(x; J)$), [`LAT-N`](../FIELDS/02_LOGIC_AND_COMPOSITION/LAT_N_DOSSIER.md) (excluded complement $K \setminus H(x; J)$), [`LAT-G`](../FIELDS/04_NUMERALS_AND_CODES/LAT_G_DOSSIER.md) (grounded harmonic offset)
- **Verified Equation Domains**: `interaction_constitution:alphabet_encoding_return`, `interaction_constitution:passive_storage_balance`, `interaction_constitution:linear_elimination`
- **Primary Integer & Combinatorial Invariants**: Dyadic register powers $2^w$, width-$w$ ones'-complement $(2^w - 1) \oplus x$, signed contrast profile $D(h)$, and `[7,4,3]` / `[8,4,4]` Hamming weight enumerators
- **Complementary & Kernel Invariants**: All-ones Mersenne masks $2^w - 1$ and variable-modulus Euclidean remainder fibers $n \bmod m$

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('S', 83)` in `interaction_constitution:alphabet_encoding_return` ($|K| = 117$, $|H(\Omega)| = 1$), Observation 1 matches $|H(p)| = 2$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Joint constraints**: Which agreements force others across `interaction_constitution:alphabet_encoding_return`? How many combinations of the separate values never occur together?
3. **Coordinate Law & 7-Bit Mirror Guard (`CONCEPT-SCENE`)**: What observable $O(\text{role}; x)$ and variation law does `CONCEPT-SCENE` evaluate on `interaction_constitution:alphabet_encoding_return`, and how does its 7-bit mirror `0x7F ^ 0x53` differ from carrier exclusion?
4. **Five-Archetype Scene Partition (`1 + 1 + 4 + 16 + 11 = 33`)**: How do the 33 verified equation scenes partition into five mutually exclusive Null-Place Archetypes, and which single scenes realize Archetype I and Archetype II?
5. **Why Vanishing Contingency Cells Break Boolean `XOR` Closure**: Around an anchor $x \in K$ with 4-cell signature partition $(F_\varnothing, F_{\{1\}}, F_{\{0\}}, F_{\{0,1\}})$, why, when the other two off-core cells are inhabited, does a vanishing off-core cell ($U_2 = \lvert F_{\{0\}}\rvert = 0$ or $E_{12} = \lvert F_{\{0,1\}}\rvert = 0$) prevent the inhabited disagreement signatures from forming a Boolean subgroup under symmetric difference?
6. **Berkson $2\times 2$ Restriction Minor, Adaptive Probing & Kernel Bijection**: Under row restriction $R' \subseteq R$, contrast functional determinism with count independence $\Delta(x,y) = 0$, compare Bellman adaptive depth against static hitting width on `[[0,0,0,0],[0,0,1,1],[1,0,0,2],[1,1,0,3]]`, and state when $g = \pi \circ f$ holds for a bijection $\pi$.

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 2 - 1 = 1$ and $E(x; a) = |K| - |H(p)| = 117 - 2 = 115$, with $1 + 115 = 116 = M(x)$ (`1/116 + 115/116 = 1`).
- **Answer 2**: The global regime is **Strict Refinement (Obs 2 -> Obs 1, forward fails)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: True`). Out of $|U(R)| = 7839$ marginal grid combinations, $|A(R)| = 117$ occur, leaving **$|N(R)| = 7722$** impossible joint output pairs.
- **Answer 3**: `CONCEPT-SCENE` evaluates `O(SCENE; x, J) = (|H(Omega)|, U_1, U_2, E_12) partitioning K into 4 agreement/disagreement cells with U/M + E/M = 1` with variation law `5 Null-Place Scene Archetypes (E=0, |N(R)|=0, uniform bundle, rank-drop seam U in [0, 1] on |K|=117, gauge nullspace |H(Omega)|>1)`. Its 7-bit ASCII mirror is `0x7F ^ 0x53 = 0x2C` (`44` = `','`, `83 + 44 = 127`, bit weight `4 + 3 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 115`) depends strictly on the declared domain $K$.
- **Answer 4**: The 33 scenes partition as `1 + 1 + 4 + 16 + 11 = 33`: **Archetype I (`1`)** is `holonomy_not_emission` ($E = 0,\; \lvert N(R)\rvert = 0$, total boundary annihilation); **Archetype II (`1`)** is `admission_joint_parameters` ($\lvert N(R)\rvert = 0,\; E > 0,\; \lvert H(\Omega)\rvert = 1$, free $2 \times 2 = 4$ Cartesian product); **Archetype III (`4`)** comprises uniform positive-alias fiber bundles ($U_{\min} > 0,\; \lvert H(\Omega)\rvert = 1$); **Archetype IV (`16`)** comprises mixed regular/singular rank-drop strata ($U_{\min} = 0 < U_{\max},\; \lvert H(\Omega)\rvert = 1$); and **Archetype V (`11`)** comprises scenes with a surviving internal gauge/symmetry nullspace ($\max \lvert H(\Omega)\rvert > 1$).
- **Answer 5**: Because $x \in F_\varnothing$ ensures $\varnothing \in \mathrm{im}(\Sigma_x)$, any $\triangle$-closed subset of $\mathcal{P}(\{0, 1\}) \cong \mathbb{F}_2^2$ must be a linear subspace of size $1, 2,$ or $4$. When exactly one of $F_{\{0\}}$ or $F_{\{0,1\}}$ vanishes while the other two non-empty signatures survive ($3$ inhabited cells total), their symmetric difference ($\{1\} \triangle \{0,1\} = \{0\}$ or $\{1\} \triangle \{0\} = \{0,1\}$) lands in the empty fourth cell, forcing `xor_gap = 1`.
- **Answer 6**: Restricting rows $R' \subseteq R$ preserves functional target determinism monotonically, whereas integer count factorization $\Delta(0,0) = N H_{00} - R_0 C_0$ equals $\det H = H_{00}H_{11} - H_{01}H_{10}$ (`-1` on collider $X + Y \le 1$). On the 4-row witness table, every 2-column static projection collides at least one target pair (`static width = 3`), whereas querying column `0` first and branching to column `2` (if `0`) or column `1` (if `1`) resolves all targets in `2` queries. Across any carrier $X$, a bijection $\pi : \operatorname{im}(f) \to \operatorname{im}(g)$ with $g = \pi \circ f$ exists (uniquely) if and only if $\ker f = \ker g$.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [4096 Lattice](IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md) · **[Concepts & Continuum](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [Index & Bijection](INDEX_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
