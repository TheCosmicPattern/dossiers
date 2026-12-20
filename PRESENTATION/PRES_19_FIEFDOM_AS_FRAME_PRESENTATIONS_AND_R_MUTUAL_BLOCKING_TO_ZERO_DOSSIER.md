# `PRES-19-FRAME-PRESENTATIONS-R-BLOCKING-ZERO` (`FRAME PRESENTATIONS & MUTUAL BLOCKING`) — Frame Presentations & Multi-Step Constraint Blocking to Zero Aliasing (U -> 0)

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[2D Presentation & Tenets](README.md)** · ← [PRES-18 Scope & PRCT](PRES_18_CONTINUATION_AND_SCOPE_PLUS4_PRCT_INTERWORKING_DOSSIER.md) \| [Presentation Atlas](00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md) →
<!-- COSMIC-NAV-TOP -->

> **Full Scope**: Frame Presentations & Multi-Step Constraint Blocking to Zero Aliasing ($U \to 0$)

## 1. Overview, Intuition & Concrete Witness (Frame Presentations & Mutual Blocking)

- **Mathematical Insight (`PRES-19-FRAME-PRESENTATIONS-R-BLOCKING-ZERO`)**: An occurrence survives every observation exactly when none excludes it. Even at a positive entropy rate of 1/6 the same sign and rate can conceal changes in both temperatures and conductance.
- **Misunderstanding Addressed**: Two identical records need not describe the same physical state.
- **Space Bridged**: Joint exclusions count the compatible states. Their number sets a lower bound on the information needed to distinguish them.
- **7-Bit Complement & Parity Geometry**: `0x52` ('R') $\oplus \mathtt{0x7F} = \mathtt{0x2D}$ ('-'; `82 + 45 = 127`, bit-weights `3 + 4 = 7`) — distinct from carrier exclusion ($E = 220$).
- **Concrete Picture (`PRES-19-FRAME-PRESENTATIONS-R-BLOCKING-ZERO` on `thermochemical sign`)**: Among 24 zero thermal rates, six have a negative temperature difference. For any one of these six, `U = 24 - 6 = 18` with the rate alone. The sign leaves all six together.
  - **Reason:** The full record here contains the rate and the sign of the temperature difference. The heat current is absent.
  - **Failing Twin:** At the same rate and sign, changing the conductance can double the current. Section 4 computes both.

| Role | Isolated Projection (Information Omitted) | Split-Exact Formulation (Description · Logic · Arithmetic) |
|---|---|---|
| **`PRES-19-FRAME-PRESENTATIONS-R-BLOCKING-ZERO`** | Caps observation families at a fixed container width rather than intersecting arbitrary frame projections; treats equal dissipation as evidence of equal temperature contrast or equal reaction rates. | Distinguishes thermal contrast at zero flow and keeps chemical current with its logarithm argument; counts the matches that survive every observation, including repeated records. |

- **Minimal Executable Witness (`interaction_constitution:thermochemical_sign`, $|K| = 244$)**: **Transverse Complementarity (joint intersection needed)** — checking Observation 1 at `('thermal', 1, 2, 0)` retains $|H(p)| = 24$ compatible candidates (`6` occurrences agreeing on both columns, including the anchor, plus **$U = 18$ unresolved aliases**) and leaves **$E = 220$ excluded states** ($U + E = 18 + 220 = 238 = M(x)$), with **$|N(R)| = 5586$** impossible `(Obs 1, Obs 2)` pairs; adjoining Observation 2 drops unresolved aliases from $U = 18$ down to `0`. Across the table up to 14 occurrences still share both values (`python3 methodologies/implicative_math_engine.py --lookup "PRES-19-FRAME-PRESENTATIONS-R-BLOCKING-ZERO"`).

| Sample State ($y \in K$) | Observation 1 (Primary) | Observation 2 (Complementary) | Classification |
|---|---|---|---|
| `('thermal', 1, 2, 0)` | `0` | `-1` | **Reference State** ($x \in H(\Omega; x)$) |
| `('thermal', 1, 3, 0)` | `0` | `-1` | **Repeated record** ($y \in H(\Omega; x) \setminus \{x\}$, same readings at a different occurrence) |
| `('thermal', 1, 1, 0)` | `0` | `0` | **Unresolved Alias** ($y \in H(x; p) \setminus H(\Omega; x)$: same Obs 1, different Obs 2) |
| `('thermal', 1, 2, 1)` | `1/2` | `-1` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |
| `('thermal', 1, 2, 2)` | `1` | `-1` | **Excluded State** ($y \in K \setminus H(x; p)$: ruled out by Obs 1) |

## 2. Mathematical Specification (Quotient, Section, Kernel & Invariants)

| Mathematical Dimension | Exact Specification (`PRES-19-FRAME-PRESENTATIONS-R-BLOCKING-ZERO`) |
|---|---|
| **Identifier & Notation** | `PRES-19-FRAME-PRESENTATIONS-R-BLOCKING-ZERO` (`FRAME PRESENTATIONS & MUTUAL BLOCKING`) — **Frame Presentations & Multi-Step Constraint Blocking to Zero Aliasing ($U \to 0$)** |
| **7-Bit Code & XOR Mirror** | `low7 = 0x52` (`82`, `0b1010010`, 4-bit codeword `0010`) $\leftrightarrow$ `0x2D` (`45` = `'-'`; `82 + 45 = 127`, bit weight `3 + 4 = 7`) |
| **Verification Domain ($K$)** | `interaction_constitution:thermochemical_sign` ($\lvert K \rvert = 244$, $\lvert H(p) \rvert \in [1, 24]$, $\lvert H(\Omega) \rvert \in [1, 14]$; anchor `('thermal', 1, 2, 0)`) |
| **Evaluated Coordinate $O(x)$** | **State**: `Occurrence x and any subset J of the observations on thermochemical_sign (\|K\| = 244)` \| **Evaluation**: `O(PRES-19; x, J) = U(x; J) = \|H(x; J)\| - \|H(x; Omega)\|` \| **Difference**: `An added observation removes exactly the matches disagreeing on it. Repeats remain.` |
| **Forward Projection ($q : K \twoheadrightarrow I_p$)** | The quotient identifies occurrences agreeing on every recorded value. Any subset of readings admits at least those matches. Its excess is U. For infinite families use the set difference itself to avoid subtracting infinite cardinalities. |
| **Right-Inverse Section ($s : I_p \hookrightarrow K$)** | A section selects one occurrence per record. It reproduces the record. Recovering the actual occurrence also requires evidence distinguishing it from every other match. |
| **Kernel Residual ($\ker(q; s)$)** | The union of exclusions is the complement of joint agreement. In the 244 rows, 220 to 243 fail the first reading alone and 230 to 243 fail at least one reading. |
| **Annihilator ($C \cdot E = 0$) & Closure** | **Observational Aliasing Null (`U(x; Omega) = \|H(x; Omega)\| - \|H(x; Omega)\| = 0`)**: Vanishes identically across all 33 scenes once all declared frame observations arrive. \| `Obs 1 => Obs 2`: **`False`**, `Obs 2 => Obs 1`: **`False`** (joint agreement has $U = 0$, with 1 to 14 occurrences per joint record; aliases $U=18$, excluded $E=220$, $U+E=238$, forbidden joint pairs $\lvert N(R) \rvert = 5586$) |
| **Closed-Form Invariants & Live CLI** | **Primary**: Joint agreement has $U(x; \Omega) = 0$ at all 244 occurrences, distributed across 204 records. \| **Complementary**: Fixed-width `7k` cardinality bounds, refuted across verified finite domains (`\|K\| in {4, 16, 75, 117, 244}`) \| `python3 methodologies/implicative_math_engine.py --lookup "PRES-19-FRAME-PRESENTATIONS-R-BLOCKING-ZERO"` |

Full-record agreement partitions these typed occurrences; no additive decomposition of the set of thermal and chemical records is asserted.

- **Glyph Codepoints & `[7,4,3]` Decomposition**: `R` (`U+0052` = 82 = `0x52`, 7-bit `0b1010010`, `[7,4,3]` codeword `0x52`, syndrome `0`, leader `0x00`, 7-bit complement `0x7F ^ 0x52 = 0x2D` = `'-'`); `!` (`U+0021` = 33 = `0x21`, 7-bit `0b0100001`, `[7,4,3]` codeword `0x61`, syndrome `7`, leader `0x40`, 7-bit complement `0x7F ^ 0x21 = 0x5E` = `'^'`); `0` (`U+0030` = 48 = `0x30`, 7-bit `0b0110000`, `[7,4,3]` codeword `0x34`, syndrome `3`, leader `0x04`, 7-bit complement `0x7F ^ 0x30 = 0x4F` = `'O'`); `P` (`U+0050` = 80 = `0x50`, 7-bit `0b1010000`, `[7,4,3]` codeword `0x52`, syndrome `2`, leader `0x02`, 7-bit complement `0x7F ^ 0x50 = 0x2F` = `'/'`)

### Domain & Projection Structure

- **Full Domain ($K$)**: Establishes **Frame Presentations & Multi-Step Constraint Blocking to Zero Aliasing ($U \to 0$)** on `interaction_constitution:thermochemical_sign` ($|K| = 244$): 1. **Frame Presentations Without Fixed-Container Caps**: A domain's presentation family $\mathcal{P}(K) = \{p_a : K \to Y_a\}_{a \in A}$ is simply the family of compatible coordinate projections of carrier frame $K$—never an external meta-container restricted to a fixed size such as `7` (across the 33 checked equation scenes, $|K|$ ranges freely across `25` distinct cardinalities from `3` up to `244`). 2. **At-Rest Surviving Locus vs. Sequential Step Process**: The standing representation at rest is the surviving intersection $R = \bigcap_{a \in A} R_a = K \setminus \bigcup_{a \in A} (K \setminus R_a)$ remaining once incompatible candidates mutually block one another out. 3. **Repeated records**. On finite tables U counts matches that disagree on some remaining observation. Adding an observation may leave U unchanged. At full agreement the number of occurrences still matters.
- **Forward Projection ($q : K \twoheadrightarrow I_p$)**: The quotient identifies occurrences agreeing on every recorded value. Any subset of readings admits at least those matches. Its excess is U. For infinite families use the set difference itself to avoid subtracting infinite cardinalities.
- **Right-Inverse Section ($s : I_p \hookrightarrow K$)**: A section selects one occurrence per record. It reproduces the record. Recovering the actual occurrence also requires evidence distinguishing it from every other match.
- **Kernel Residual ($\ker(q; s)$)**: The union of exclusions is the complement of joint agreement. In the 244 rows, 220 to 243 fail the first reading alone and 230 to 243 fail at least one reading.

## 3. Scene Relations, Co-Present Coordinates & Involutions

### How This Arises Within the Joint System

**De Morgan Duality Between Mutual Exclusion and Compatible Intersection**: For each occurrence outside the intersection there is some observation it fails. Different occurrences may fail different observations. A single explanation common to every excluded occurrence need not exist.

### Co-Present Coordinates Across the Shared Scene

Together with `OFFSET_DOSSIER.md`, `ORDER_DOSSIER.md`, `VINCULUM_DOSSIER.md`, and `NOMINAL_DOSSIER.md`, completes the **21-file** `PRESENTATION/` suite across carrier scales $|K| \in \{3..244\}$.

### Involutions, Complements & Annihilators

$$H(x; A) = \bigcap_{a \in A} R_a(x) = K \setminus \bigcup_{a \in A} (K \setminus R_a(x)).$$

## 4. Which occurrences share the full record?

Each column describes a choice of evidence. A zero value of U means every remaining match agrees on the full record. How many occurrences share it?

| Equation table | No readings | First column alone | Joint record | Which distinctions survive? |
|---|---|---|---|---|
| **`admission_joint_parameters`** ($\lvert K\rvert = 4$, $\lvert N(R)\rvert = 0$) | $\lvert H(\varnothing)\rvert = 4$, $U = 3$, $E = 0$ on $(k, a, b)$ | At $(0,0,0)$ ($a = 0$): $\lvert H(p)\rvert = 2$, $U = 1$, $E = 2$ | Intersecting $b = 0$: $\lvert H(\Omega)\rvert = 1$, **$U = 0$**, $E = 3$ | **No external pin required**: free product $I_1 \times I_2 = 2 \times 2$ closes every state to $\lvert H(\Omega)\rvert = 1$. |
| **`dependent_constants`** ($\lvert K\rvert = 16$, $\lvert N(R)\rvert = 16$) | $\lvert H(\varnothing)\rvert = 16$, $U = 15$, $E = 0$ on $(\alpha, h, e, c)$ | At $(1/137,1,1,1)$ ($1/c^2 = 1$): $\lvert H(p)\rvert = 8$, $U = 7$, $E = 8$ | Adjoining $(\alpha, \mu_0, \varepsilon_0)$: $\lvert H(\Omega)\rvert = 1$, **$U = 0$**, $E = 15$ | **No external pin required**: uniform $8 \to 1$ bundle resolves $2\alpha h / e^2$ cancellation completely ($\lvert H(\Omega)\rvert = 1$). |
| **`port_dual_transport`** (390 excluded) | 75 occurrences, U from 72 to 74 | Zero power leaves 27 matches, U from 24 to 26 | Eight records occur twice and (0,0) in the scaled variables occurs three times. | Both (1,2,1) and (2,1,2) have power 2 and scaled values (1,2). Knowing s distinguishes them. |
| **`alphabet_encoding_return`** (7722 excluded) | 117 occurrences, U = 116 | 100 entries share their case value with one other, 17 stand alone including final sigma. | Each code point occurs once. | A case flag suffices with the case value. The code point alone also suffices. |
| **`thermochemical_sign`** (5586 excluded) | 244 occurrences, U from 230 to 243 | At (1,2,0) zero thermal rate leaves 24 matches, U = 18. | The temperature contrast is negative in six, zero in twelve, positive in six. | At equal temperatures even known levels leave three conductances. At detailed balance 14 common chemical rates share one record. |

**A positive rate can hide a different current.** For temperatures x and y with conductance k, the triples (2,3,1) and (3,4,2) have the same negative contrast and entropy rate 1/6. Their currents are −1 and −2. Even knowing the current can leave the temperatures open. Triples (2,3,1) and (3,6,1/3) have equal current and rate. The latter belongs to the positive continuous law outside the sampled grid.

**All contacts together.** Write $J=k(x-y)$ and $S=J(1/y-1/x)$ with positive temperatures and unknown nonnegative k. For nonzero J the rate must be positive. The reciprocal temperature difference is $S/J$ and $k=J/(x-y)$ is then positive. When J vanishes, S must vanish too. A known conducting contact then requires equal temperatures. Otherwise unequal temperatures require k = 0 and equal temperatures allow any nonnegative k.

Keep all required differences, including the required zeros. Their signed sums must vanish around every circuit. Conversely path sums then define reciprocal temperatures up to a common shift on each connected component, including isolated sites. Every shift preserving positivity works, with conductances as above. Thus a contact carrying nothing can rule out an entire arrangement. In a triangle with successive reciprocal differences 1/6 and 1/6, the remaining side cannot conduct at zero current. It can have zero conductance. The implementation `thermal_family` retains these alternatives. For known conductances see [the bound with unknown temperatures](../CONCEPTS/SCENE_DOSSIER.md#what-can-a-zero-rate-conceal).

**Which shifts remain?** Write reciprocal levels as $a_i+c$, taking the smallest offset in each component to be zero. Then $c>0$. A known positive conductance on a zero current contact requires equality but leaves the common shift free. At nonzero current a known conductance instead requires

$$(a_i+c)(a_j+c)=k S/J^2.$$

The left side increases strictly for positive c. A shift exists exactly when the right side exceeds the product of the offsets, and every such contact in the component must admit the same shift. Subtracting two of these monic quadratics leaves at most a linear condition. This checks compatibility exactly even for irrational levels. In the triangle above with currents 1 and 1, conductances 1 and 2 coexist at reciprocal levels 1/3, 1/2 and 2/3. Replace 2 by 5/3. Each equation still admits a positive shift on its own, but their shifts disagree.

**When currents are not read, what do rate and sign jointly determine?** For a contact with both entropy rate S and sign of $x-y$ retained, and positive known conductance k, put $h=S/k$. Then $x/y+ y/x=2+h$. The ratio is one at $S=0$ (requiring sign zero), and is $(2+h\pm\sqrt{h(h+4)})/2$ at $S>0$, with the nonzero sign distinguishing the two possibilities; sign zero at positive S is impossible. Zero conductance instead requires zero S and permits any ratio consistent with the observed sign. With unknown nonnegative conductance, sign zero requires S=0 and equality; sign nonzero requires strict order, with the unique $k=Sxy/(x-y)^2$ for any such temperatures, including k=0 when S=0. Negative rates are inadmissible. These are different relations at an actual contact, not merely different filters on its report.

For a finite contact network these conditions completely solve joint feasibility of the rate/sign reports with a mixture of known and separately unknown conductances. First retain all fixed positive ratios, including equality; their products around every closed walk must be one, accounting for orientation by reciprocal ratios. Conversely that condition defines positive relative levels $a_i$ in each connected ratio component, so all candidate temperatures there are $x_i=a_i c_C$ with an independent positive factor $c_C$. For each remaining required strict order $x_i>x_j$ retain the inequality $c_{C(j)}<(a_i/a_j)c_{C(i)}$. If the two places belong to one component, test that inequality there directly.

For the remaining different components, a closed directed comparison of the factors must have product of its right-hand multipliers strictly greater than one. This condition is also sufficient: for finitely many simple cycles choose a common $\rho<1$, positive and sufficiently close to one that multiplying each edge weight w by $\rho$ leaves every cycle product at least one (if no cycles, any such $\rho$ works). For each component v take the minimum product along any finite directed walk ending at v, including the empty walk of weight one, with these reduced weights. Removing cycles cannot increase the product, so the minimum is positive and attained by a simple walk. Extending a minimizing walk by an edge gives $c_v\le\rho w c_u<w c_u$. The construction uses an ordering of comparisons, not an asserted thermal flow or preferred component. Finally recover every unknown conductance by the original formula when the contrast is nonzero, or retain all nonnegative conductances at equal levels. This proves both necessity and sufficiency without presuming the current, temperature scale, a dual network or a preferred route.

Example: let three sites have known conducting contacts requiring ratios $x/y=2$ and $y/z=2$, and a third contact of unknown conductance with positive rate and sign $z-x>0$. Each separate contact is feasible and each proper pair of these reports is feasible, but the whole is not: $x/z=4$ conflicts with $z>x$. Reverse the third sign and all three work; taking $(x,y,z)=(4,2,1)$ gives $k=4S/9$ on the third contact. This is precisely the distinction between individually available witnesses and a common realization. [The original entropy-rate bounds](../CONCEPTS/SCENE_DOSSIER.md#what-can-a-zero-rate-conceal) answer the different question of minimizing the total when temperatures and conductances are prescribed.

**What turns separate conductance reports into one physical condition?** The preceding criterion allows separately unknown conductances. Suppose instead that contacts belong to groups whose members have the *same actual* unknown positive conductance $k_g$ and the same prescribed positive rate $s_g$. Rates may differ across groups. Retain whatever contrast signs are known; an unread sign is not a zero sign. A supplied zero sign contradicts positive rate.

For every jointly admitted choice $\epsilon_e\in\{-1,1\}$ of the remaining signs, set $z_i=\log T_i$ and introduce the group difference $a_g>0$. The physical equations are equivalent to

$z_i-z_j=\epsilon_e a_g,\qquad k_g=\frac{s_g}{2\cosh a_g-2}.$

Let $B$ have one row for each actual contact $e=(i,j)$, giving $z_i-z_j$, and let $C$ have in that row $\epsilon_e$ at group $g$ and zero elsewhere. If the rows of $N$ span the left nullspace of $B$, the exact admissibility criterion is

$NCa=0,\qquad a_g>0.$

Indeed $Bz=Ca$ is solvable precisely under these equations; every such solution returns positive temperatures and conductances by the displayed laws. All solutions for $z$ are retained, including the additive freedom on each connected component. Neither the path of a current nor a selected temperature is needed. The contact labels supply the incidence; logarithms and nullspace coordinates are ways of doing the calculation, not an extra physical mechanism.

This criterion has an exact finite decision even with no temperature scale given. By homogeneity replace $a_g>0$ with $a_g\ge1$. The rational system $NCa=0$ with these coordinate lower bounds has a rational solution whenever it has any solution: minimize $\sum_g a_g$ on the feasible set; a nonempty bounded sublevel is compact, and a minimizing extreme point is obtained by adjoining enough active equalities $a_g=1$ to achieve full rank. Enumerating those choices and solving rational linear equations decides each sign choice. Solve $Bz=Ca$ rationally and clear all denominators by a common positive integer $D$. Taking $T_i=2^{Dz_i}$ and $k_g=s_g/(2^{Da_g}+2^{-Da_g}-2)$ gives a rational physical witness when the rates are rational. The base 2 is used only to construct a witness; no restriction to these temperatures is imposed on the solution family.

**An odd cycle of equal reports may be impossible.** In one group of common conductance and common positive rate, every contact has the same nonzero absolute log difference. Around a closed walk the signed number of such differences must sum to zero, excluding every odd cycle. Conversely, if the contact graph is bipartite and no signs are prescribed, its two classes can be given any distinct positive levels of the required ratio. Thus bipartiteness is an exact existence condition in this particular scene. It does not assert two physical fields or two actual temperature levels. With signs prescribed the full signed criterion above still applies.

**Three contacts, no presumed two-way classification.** If $x>y>z$ and the first two contacts share $k_G,s_G>0$, the closing contact between $x,z$ must have twice their absolute log difference. With its own rate $s_H>0$ its required conductance is

$k_H=\frac{s_H}{(s_G/k_G)(s_G/k_G+4)}.$

This follows from $\rho^2+\rho^{-2}-2=(\rho+\rho^{-1}-2)(\rho+\rho^{-1}+2)$. For all three rates equal to one, $(x,y,z)=(4,2,1)$ gives $k_G=2$ and $k_H=4/9$. Requiring the very same conductance on the third contact now makes the three reports impossible, despite their individual feasibility. Which conductances are actually shared changes the material admissibility, not merely the description. If one shared conductance instead has unequal rates on its contacts, retain $a_e(k_g)=\operatorname{arcosh}(1+s_e/(2k_g))$ in the simultaneous equations; the homogeneous group criterion above does not substitute for those nonlinear conditions.

**Which odd, even or excluded group relations survive?** The preceding single-group result concerns the parity of closed contact walks, not a division into two temperatures. Along two successive increasing contacts of the same group, levels 1, 2, 4 already attain three distinct temperatures. The ends of that even-length walk can also coincide if the contrasts have opposite signs. Relative parity is not equality.

For a feasible sign choice write $A=NC$. If the positive group log lengths are commensurate, normalize their common unit so that the resulting integer vector $u>0$ has greatest common divisor one. Its parity pattern is meaningful relative to that normalization, not to temperatures or an arbitrary logarithm base. Incommensurate lengths are also permitted by the real equations; no integer parity is assigned to them.

There is an exact test for *all* primitive parity patterns in each feasible branch. Clear rational denominators in $A$, choose independent integer rows, and while their reductions modulo two are dependent, replace a row in a nonempty dependency by half the sum of the dependent rows. The new row is integral and the rational row space is unchanged. A fixed nonzero maximal minor has its absolute determinant halved at each replacement, so the process terminates with an integer matrix $R$ whose rows are independent modulo two. Then the admitted primitive patterns are precisely

$p\ne0,\qquad Rp=0\pmod2.$

To prove sufficiency, choose a maximal minor of $R$ with odd determinant. Complete the free integer coordinates with the desired parities and solve for the other coordinates over the rationals. Multiplying by the odd determinant (or its absolute value) gives an integer null vector with the original parity pattern. A strictly positive rational null vector exists by feasibility; clear its denominators to obtain a positive integer vector $v$. Adding $2Mv$ for sufficiently large $M$ makes the lift positive without changing its parity. Its common divisor is odd since $p\ne0$; dividing by that divisor preserves its parity and makes it primitive. Necessity follows from the row equations and primitivity. With no group lengths there is no primitive parity question. If signs are unread, retain the union over the jointly feasible sign choices, not a separate union of marginal permissions.

In the three-contact example below the lengths satisfy $u_H=2u_G$, so the unique primitive pattern is (odd, even). On a four-contact circuit with two successive increasing G contacts and two decreasing H contacts, cancellation gives $2u_G-2u_H=0$. Reducing this unqualified equation modulo two loses everything; division gives $u_G=u_H$ and only (odd, odd) in primitive form. Neither positive even length nor a missing sign is a zero difference. This reveals a distinction concealed by the raw parity of each circuit's counts. The exact implementation `integer_kernel_parity` retains the saturated modulo-two equations; it does not assign parity to an arbitrary real temperature.

**When does an odd contact circuit actually survive?** For three sites with one shared unknown *positive* conductance $k$ and three positive, not necessarily equal rates, call the largest rate $w$ and the others $u,v$. In a realization the largest contact joins the extreme temperatures. Its log difference is the sum of the other two. Using $2\cosh a-2=s/k$ at each contact gives

$w=u+v+\frac{uv+\sqrt{uv(4k+u)(4k+v)}}{2k}.$

As $k$ ranges over finite positive values, the right side decreases strictly from infinity to $(\sqrt u+\sqrt v)^2$, the latter never attained. This follows directly by substituting $t=1/(2k)$: the varying terms become $uvt+\sqrt{uv(2+ut)(2+vt)}$. Therefore **the triangle exists exactly when $\sqrt w>\sqrt u+\sqrt v$** and the retained signs allow the largest contact to join the extremes. Its common conductance is then uniquely

$k=\frac{uvw}{(w-u-v)^2-4uv}.$

Squaring the preceding identity gives this expression; the strict bound ensures the unsquared identity and excludes a spurious branch. Conversely, choosing adjacent ratios from the positive roots for $u,v$ produces the required third ratio and all temperatures up to a common positive scale, in either compatible orientation. Thus the criterion proves existence and uniqueness of the conductance, not only an obstruction. Example: temperatures 4, 2, 1 at $k=1$ give rates $1/2,1/2,9/4$. The same actual triangle fails when all positive rates are forced equal. At rates 1, 1, 4 the limit is not a finite realization.

**What does NOT participate in an active odd circuit?** With one shared unknown nonnegative conductance, any positive rate anywhere requires that conductance to be positive. Every zero-rate contact in that group then imposes equal temperatures, even if its contrast sign was unread. Its compatible supplied sign is zero. When all positive rates in the group agree, identify the equality-connected places first: the remaining positive contacts admit an arrangement with unread signs exactly if that contracted graph is bipartite, including the exclusion of a positive self-contact. A triangle with one zero rate and two equal positive rates thus works; a triangle with one positive rate and two zero rates cannot work. If *all* rates vanish, $k=0$ admits arbitrary temperatures consistent with the retained contrasts, while $k>0$ requires equality along every actual contact. No reading is erased. Exclusion of a proposed joint realization, zero active contrast, absence of a sign observation, and zero conductance are different conditions.

For an entire finite network of one common conductance with differing positive rates, any actual three-distinct-temperature triangle determines the shared $k$ by the formula above. Every such triangle must yield the same $k$; the remaining contacts, including those in no triangle, must then satisfy the simultaneous known-conductance ratio criterion already proved. Triangles alone cannot certify a general network. On a complete contact network this provides an exact alternative: if no triangle has three positive rates, check that zero-rate contacts form an equivalence relation (including reflexivity by convention). Either all rates vanish or there must be exactly two equality classes, with one common positive rate between classes. This condition is sufficient with compatible signs under the two-level construction. In either case test the supplied contrasts; if three levels are required, the conductance is fixed, and the full known-conductance criterion closes every remaining relation.

**Can a longer circuit fix the shared conductance more than once?** With a shared positive conductance $k$, put $t=1/(2\sqrt{k})$. A positive observed rate $s_e$ and a declared signed contrast $\epsilon_e\in\{-1,1\}$ impose the log-temperature difference $2\epsilon_e\operatorname{arsinh}(\sqrt{s_e}\,t)$. At zero rate the difference is zero. A circuit closes iff the signed sum of these differences is zero; a family of circuit equalities (a cycle basis suffices for fixed signs) is equivalent to simultaneous compatible temperatures, up to a positive scale in each connected component, by the exact log-difference equations.

Collect equal $\sqrt{s_e}=a_i>0$ in an actual circuit, retaining the signed multiplicities $c_i$. Omit only zero net coefficients. If every coefficient vanishes, the circuit closes at every positive conductance. Otherwise, with $m$ distinct remaining rates, its function

$$F(t)=\sum_{i=1}^m c_i\operatorname{arsinh}(a_i t)$$

has at most $m-1$ distinct positive roots. Indeed $F(0)=0$ and $F'(t)=\sum_i c_i(t^2+a_i^{-2})^{-1/2}$. For distinct positive $\lambda_i$ and $\alpha>0$, any nonzero combination $\sum_i c_i(x+\lambda_i)^{-\alpha}$ with $m$ nonzero coefficients has at most $m-1$ distinct zeros on $x>0$: multiply by $(x+\lambda_1)^\alpha$ and differentiate. The derivative equals $\alpha(x+\lambda_1)^{\alpha-1}\sum_{i>1}c_i(\lambda_i-\lambda_1)(x+\lambda_i)^{-\alpha-1}$, which by induction has at most $m-2$ zeros; Rolle proves the claim (one term starts the induction). Apply this to $x=t^2$ and then use Rolle including the root at $t=0$. Hence for any fixed compatible sign assignment, the network admits every positive $k$ if all cycle equations balance identically, or admits at most $m-1$ conductances from any one nonidentically balanced cycle, subject to ALL remaining equations. For unread signs take the union over compatible choices; no common conductance is inherited from a separately solved cycle merely because it has a root.

A five-contact circuit already has exactly **two** different finite shared conductances for the same specified signed rates. Take $\sqrt{s_e}=11,1,1,6,6$ with signs $+,+,+,-,-$. Here $F'(0)=1$, so $F>0$ near zero. At $t=1/2$, the positive exponential product is $(11+\sqrt{125})/2\cdot((1+\sqrt5)/2)^2<(23/2)(13/8)^2<36$, while the negative product $(3+\sqrt{10})^2>36$; hence $F<0$. As $t\to\infty$, $F(t)=\log t+O(1)\to+\infty$. Continuity gives two positive roots, and the preceding bound for three distinct rates excludes any others. One conductance lies below 1 and one above 1. Both supply actual positive temperatures by the signed log-difference reconstruction; this is not a zero-rate or sign ambiguity.

For four positive contacts with two increases of root rates $a,b$ and two decreases of root rates $c,d$, let $C=\cosh(\operatorname{arsinh}(at)+\operatorname{arsinh}(bt))$. Squaring the expression $C-abt^2=\sqrt{(1+a^2t^2)(1+b^2t^2)}$ gives $C^2-1=t^2(a^2+b^2+2abC)$. The other two sides give the same identity with $c,d$. If $ab\ne cd$, the sole candidate is $C=(c^2+d^2-a^2-b^2)/(2(ab-cd))$; it is feasible exactly when $C>1$, giving $t^2=(C^2-1)/(a^2+b^2+2abC)$ and $k=1/(4t^2)$. Both unsquared cosh expressions are the unique positive root of their respective quadratic in $C$, so this construction is sufficient. If $ab=cd$, compatibility requires $a^2+b^2=c^2+d^2$, then the two unordered root-rate collections agree and all $k$ work; otherwise none. For $a,b,c,d=1,5,2,3$, $C=13/2$ and $k=91/165$ exactly. These are consequences of the full signed contact scene, not an assumption of only two temperature levels.

**Orientation under joint constraints.** For binary vectors u and v,

$$u + v = 2(u \mathbin{\&} v) + (u \oplus v),$$

The sum is coordinatewise over the integers. At fixed AND and XOR, every zero XOR position already has both entries fixed by AND. Each of the d remaining positions admits either orientation. For unrestricted binary vectors all $2^d$ assignments coexist, so d bits are necessary and sufficient. With shared constraints count the assignments that still coexist. For example, a common orientation across all d positive XOR positions needs one bit when d is positive and both choices remain possible.

**Any number of contributors.** Let each of m named contributors hold a word in the seven-position code. Suppose every position is occupied exactly once. Without the checks there are $m^7$ assignments. With them there are exactly

$$m+7m(m-1).$$

Every nonempty word occupies at least three positions, so at most two contributors can be active here. Either one holds all seven, or one holds three and another the complementary four. Any two of the seven distinct nonzero check columns have a unique third completing their zero sum. Each triple is counted three times, so there are seven triples. All seven columns sum to zero, so every complement works. At m = 3 the counts are 2187 and 45. The full assignment therefore needs six bits with the checks, while identifying the occupied contributors alone takes only three. The seven choices within each split would disappear from a list of names.

For arbitrary prescribed column counts, associate a variable with each position. For each contributor sum the squarefree monomials of all its allowed words, including 1 for the empty word when allowed. In the product, the coefficient at the prescribed exponents counts assignments because every choice contributes once. This product assumes independent choices prior to the count restrictions. For additional joint exclusions retain only the compatible terms before collecting equal powers.

## 5. Ambiguity Resolution, Null-Place Structure & Boundary Limits

- **Distinguishability Partition (`interaction_constitution:thermochemical_sign`, $|K| = 244$)**: Evaluating Observation 1 at anchor `('thermal', 1, 2, 0)` leaves $U(x; a) = |H(p)| - |H(\Omega)| = 24 - 6 = 18$ unresolved aliases and excludes $E(x; a) = |K| - |H(p)| = 220$ states ($M(x) = 238$, signed contrast $D(x; a) = 2|H(x; a)| - |K| = -196$ across $[-242, -196]$):

$$U(x; a) + E(x; a) = 18 + 220 = 238 = M(x), \qquad \frac{18}{238} + \frac{220}{238} = 1.$$

- **Null-Place Structure & 4-Cell Contingency**: **Archetype V (`max |H(Omega)| > 1`)**. At `('thermal', 1, 2, 0)` the counts agreeing on both, 1 alone, 2 alone and neither are `(6, 18, 12, 208)` out of `|K| = 244`, with `U_min = 0 < U_max = 18` (the implication from 1 to 2 holds elsewhere), `|H(Omega)| in [1, 14]` (some records repeat). Zero thermal entropy rate allows six negative, twelve zero and six positive temperature differences. In the chemical rows all 14 equal forward and reverse rates share zero current and ratio one. Inhabited disagreement signatures close under symmetric difference (`xor_gap = 0`).
- **Directional Determination (`Transverse Complementarity (joint intersection needed)`)**: In each column some value admits several values in the other. The intersection records all occurrences agreeing on both. Out of `5790` marginal output combinations, only `204` occur on valid states, leaving **`|N(R)| = 5586` impossible joint pairs** (for instance `(0, (0, 0)), (0, (-1, 1))`).
- **Shared record**: At most 3 distinct joint records agree on Observation 1 and at most 13 on Observation 2. With either column available at decoding, one code for the records needs exactly 13 labels (4 fixed-width bits). See SCENE §1.
- **Law-Derived Annihilator ($C \cdot E = 0$)**: Verified $\ker(C) = \mathrm{im}(E)$ on `interaction_constitution:thermochemical_sign` (explicit operator annihilator in Section 2).
- **Occurrences**: 244 occurrences share 204 records. Up to 14 agree throughout. Only an encoder with access to the occurrences can distinguish repeats. With either column at decoding, the minimum for occurrences is 24 labels.
- **Verified Equation Domains**:
  - **`interaction_constitution:thermochemical_sign`** (`|K| = 244`, attained output pairs `|A(R)| = 204`, `unique_occurrence_by_state = False`, marginal grid `|U(R)| = 193 x 30 = 5790`, **impossible joint pairs `|N(R)| = 5586`**): `|H(p)| in [1, 24]`, `|H(f)| in [1, 18]`, `|H(Omega)| in [1, 14]`, aliases `U in [0, 18]`, span `M in [230, 243]`, contrast `D in [-242, -196]`. Anchor `('thermal', 1, 2, 0)` -> `Obs 1 = 0`, `Obs 2 = -1` (`|H(p)|=24`, `E=220`, `|H(Omega)|=6`, `U=18`, `M=238`, `D=-196`).
  - **`interaction_constitution:dependent_constants`** (`|K| = 16`, attained output pairs `|A(R)| = 16`, `unique_occurrence_by_state = True`, marginal grid `|U(R)| = 2 x 16 = 32`, **impossible joint pairs `|N(R)| = 16`**): `|H(p)| in [8, 8]`, `|H(f)| in [1, 1]`, `|H(Omega)| in [1, 1]`, aliases `U in [7, 7]`, span `M in [15, 15]`, contrast `D in [0, 0]`. Anchor `(1/137, 1, 1, 1)` -> `Obs 1 = 1`, `Obs 2 = (1/137, 2/137, 137/2)` (`|H(p)|=8`, `E=8`, `|H(Omega)|=1`, `U=7`, `M=15`, `D=0`).
  - **`interaction_constitution:port_dual_transport`** (`|K| = 75`, attained output pairs `|A(R)| = 65`, `unique_occurrence_by_state = False`, marginal grid `|U(R)| = 7 x 65 = 455`, **impossible joint pairs `|N(R)| = 390`**): `|H(p)| in [6, 27]`, `|H(f)| in [1, 3]`, `|H(Omega)| in [1, 3]`, aliases `U in [5, 26]`, span `M in [72, 74]`, contrast `D in [-63, -21]`. Anchor `(-2, 0, 1)` -> `Obs 1 = 0`, `Obs 2 = (-2, 0)` (`|H(p)|=27`, `E=48`, `|H(Omega)|=1`, `U=26`, `M=74`, `D=-21`).

### Distinct Negative, Zero & Boundary Conditions

| Condition Kind | Mathematical Definition | Live Value / Witness (`PRES-19-FRAME-PRESENTATIONS-R-BLOCKING-ZERO`) |
|---|---|---|
| **Excluded State** | Elements ruled out by Observation 1 ($K \setminus H(x; a)$) | `E = 220` excluded (distinct from 7-bit complement `0x7F ^ 0x52 = 0x2D` = `'-'`) |
| **Unresolved Alias** | Elements matching Observation 1 yet separated by Observation 2 ($H(x; a) \setminus H(x; \Omega)$) | `U = 18` unresolved (`U in [0, 18]`, `U + E = 238 = M(x)`) |
| **Impossible Joint Pair** | Cartesian output pairs $(y_1, y_2)$ forbidden by the shared law ($(I_1 \times I_2) \setminus A(R)$) | $\lvert N(R)\rvert = 5586$ impossible `(Obs 1, Obs 2)` pairs |
| **Balanced Zero** | Valid zero value / linear annihilator ($C \cdot y = 0$), distinct from missing data | Certified by law-derived annihilator $C \cdot E = 0$ |
| **Joint agreement** | All occurrences with the same recorded values $H(x; \Omega)$ | Joint multiplicities range from 1 to 14. Selecting a representative can conceal a repeat. |
| **Joint exclusion / every exclusion / undefined** | Joint exclusion $=\bigcup_j(K\setminus H(x;j))$; exclusion by every reading $=\bigcap_j(K\setminus H(x;j))$; undefined is separate | Never coerced into numeric `0` or boolean `False` |
| **Finite-Domain Scope Guard** | Hypotheses verified on finite carrier $K$ or `4096` lattice specimen | Verify hypotheses when extending $\lvert K\rvert = 244 \hookrightarrow K'$; 12-bit vector `0x67E` (`256/4096` closures, key `A2_EVEN_PARITY_INDEX`, `A5_MAJORITY_EXCLUDED`, `A9_CODEWORD_743_UNION`, `A10_MULTI_SCENE_ROLE`; attribute `A0_SINGLETON_JOINT` is `0` here and `1` at [`CONCEPT-4096-COMPLETION`](../CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md)) |

## 6. Related Dossiers, Sequence Bridges & Quick Verification

- **Atlas & Master Index**: [`PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md`](00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md) · [`ALPHABET_DOSSIER_INDEX.md`](../ALPHABET_DOSSIER_INDEX.md)
- **Related Operators**: Frame Observation Families $\mathcal{P}(K)$, Multi-Step Constraint Blocking $R = \bigcap_{a \in A} R_a = U \setminus \bigcup_{a \in A} (U \setminus R_a)$, Surviving Gauge Fiber $H(x; \Omega)$, Linear Annihilator $C y = 0$, [`FOUNDATIONAL-PRESENTATION`](PRESENTATION_DOSSIER.md), [`FOUNDATIONAL-OFFSET`](../OFFSET/OFFSET_DOSSIER.md), [`FOUNDATIONAL-ORDER`](../ORDER/ORDER_DOSSIER.md)
- **Typed Greek Operations**: `beta` & `mu` (`thermochemical_sign` $|K|=244$), `Gamma_overlap` ($I - I^T = 0$ symmetric co-incidence), `Xi` ($\Xi(u, v, w)$ division-free remainder recovery), `kappa` ($\kappa_m(v, h) - \kappa_m(v,\sigma_m(u, h))$)
- **Latin & Companion Roles**: [`LAT-W`](../FIELDS/04_NUMERALS_AND_CODES/LAT_W_DOSSIER.md) (`thermochemical_sign`), [`FOUNDATIONAL-R`](../R/R_DOSSIER.md), [`FOUNDATIONAL-PRESENTATION`](PRESENTATION_DOSSIER.md), [`PRES-07-SIXTEEN-SEATS-AND-ARBITRARY-SUBSET-LATTICE`](PRES_07_SIXTEEN_SEATS_P_PROSE_AND_ARBITRARY_SUBSET_PROJECTION_DOSSIER.md), [`DIGIT-0`](../NUMERALS/NUM_00_ZERO_VACUUM_APEX_AND_SEAM_DOSSIER.md) (`0` Zero-Discrepancy Certificate)
- **Verified Equation Domains**: `interaction_constitution:thermochemical_sign`, `interaction_constitution:dependent_constants`, `interaction_constitution:port_dual_transport`
- **Primary Integer & Combinatorial Invariants**: Joint agreement has $U(x; \Omega) = 0$ at all 244 occurrences, distributed across 204 records.
- **Complementary & Kernel Invariants**: Fixed-width `7k` cardinality bounds, refuted across verified finite domains (`|K| in {4, 16, 75, 117, 244}`)

### Quick Verification Questions
1. **Ambiguity & Null-Place Partition**: At `('thermal', 1, 2, 0)` in `interaction_constitution:thermochemical_sign` ($|K| = 244$, $|H(\Omega)| = 6$), Observation 1 matches $|H(p)| = 24$ states. What are $U(x; a)$, $E(x; a)$, and which null places (if any) are active here?
2. **Joint constraints**: Which agreements force others across `interaction_constitution:thermochemical_sign`? How many combinations of the separate values never occur together?
3. **Coordinate Law & 7-Bit Mirror Guard (`PRES-19-FRAME-PRESENTATIONS-R-BLOCKING-ZERO`)**: What observable $O(\text{role}; x)$ and variation law does `PRES-19-FRAME-PRESENTATIONS-R-BLOCKING-ZERO` evaluate on `interaction_constitution:thermochemical_sign`, and how does its 7-bit mirror `0x7F ^ 0x52` differ from carrier exclusion?
4. Why do equal temperature readings still leave uncertainty at zero production?
5. **Support-Restricted Pair Orientation Coding (`minimal interface` Bit Budget)**: Why does reconstructing an ordered binary pair $(u, v) \in \{0, 1\}^n$ from its symmetric sum and overlap require only $\mathrm{wt}(u \oplus v)$ orientation bits?

<details>
<summary><strong>Worked Answers (Click to Expand)</strong></summary>

- **Answer 1**: $U(x; a) = |H(p)| - |H(\Omega)| = 24 - 6 = 18$ and $E(x; a) = |K| - |H(p)| = 244 - 24 = 220$, with $18 + 220 = 238 = M(x)$ (`18/238 + 220/238 = 1`). Both readings agree on 6 occurrences.
- **Answer 2**: The global regime is **Transverse Complementarity (joint intersection needed)** (`Obs 1 => Obs 2: False`, `Obs 2 => Obs 1: False`). Out of $|U(R)| = 5790$ marginal grid combinations, $|A(R)| = 204$ occur, leaving **$|N(R)| = 5586$** impossible joint output pairs.
- **Answer 3**: `PRES-19-FRAME-PRESENTATIONS-R-BLOCKING-ZERO` evaluates `O(PRES-19; x, J) = U(x; J) = |H(x; J)| - |H(x; Omega)|` with variation law `An added observation removes exactly the matches disagreeing on it. Repeats remain.`. Its 7-bit ASCII mirror is `0x7F ^ 0x52 = 0x2D` (`45` = `'-'`, `82 + 45 = 127`, bit weight `3 + 4 = 7`), acting inside the fixed 128-code register $\mathbb{F}_2^7$, whereas carrier exclusion $K \setminus H(x; a)$ (`E = 220`) depends strictly on the declared domain $K$.
- **Answer 4**: Each of the four common temperatures admits three conductances. Without the common level all twelve agree on the rate and sign. With both temperatures known three still agree.
- **Answer 5**: Each coordinate with sum one has two possible orientations. In the unrestricted family every combination occurs. With constraints the fixed binary width is the ceiling of the base-two logarithm of the number still possible.

</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [PRES-18 Scope & PRCT](PRES_18_CONTINUATION_AND_SCOPE_PLUS4_PRCT_INTERWORKING_DOSSIER.md) · **[2D Presentation & Tenets](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [Presentation Atlas](00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md) →
<!-- COSMIC-NAV-BOTTOM -->
