# Residual transport between decimal gaps, parity checks and the eight fields

<!-- COSMIC-NAV-TOP -->
> **[Overview](README.md)** · **[Demonstrators](demonstrators/README.md)** · **[Master Index](ALPHABET_DOSSIER_INDEX.md)** · **[Bit-by-Bit Guide](BIT_BY_BIT_GUIDE.md)** · **[Methods](METHODS.md)**
<!-- COSMIC-NAV-TOP -->

## 0. Which reading has a return?

In [the eight fields](FIELDS/README.md) the adjoint identity $\epsilon_2(Tx,c')=\epsilon_1(x,T^\sharp c')$ transports a test back to the source. For an additive split projection, $x-s(qx)$ records what the projection lost. A nonzero syndrome certifies failure of a specified check. These play different roles in the proposed comparison between $E_F=\mathrm{Sh}(C_F,J_F)$ and “When Positivity Cannot Survive Arithmetic Quotients”. To transfer a failure one must specify the source, the test and the pullback identity. No equivalence of sheaf categories follows from the shared notation.

## 1. What the two orientations of the decimal gap recover

**Reference State** — For $r=0,\ldots,6$ read $d_r=\lfloor10r/7\rfloor$. In order these are $V=(0,1,2,4,5,7,8)$. Their occupancy word is `1110110110`. Let $G=\{3,6,9\}$ be the omitted digits, $g$ their indicator and $C(d)=9-d$. Keep the two readings on the **same** digit.

| $g(d)$ | $g(Cd)$ | Compatible originals | Count |
|---|---|---|---|
| 0 | 0 | 1, 2, 4, 5, 7, 8 | 6 |
| 1 | 1 | 3, 6 | 2 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 9 | 1 |

The union $G\cup C(G)$ gives the four multiples of three. The intersection consists of the digits congruent to 3 or 6 modulo nine. The signed difference $g-g\circ C=e_9-e_0$ recovers which endpoint was omitted. Reducing modulo nine before taking this difference identifies the two endpoints. Both 3 and 6 have record (1,1). Their numerical order distinguishes them when retained. The [Collatz predecessor sieve](CONCEPTS/COLLATZ_STANDALONE_STRUCTURAL_AND_CARRY_DOSSIER.md) has a different test, already excluding 2 modulo 9.

This extends to $B=3h+1$, $m=B-3$, $h\ge2$. Digit $d$ occurs iff $[md/B,m(d+1)/B)$ contains an integer. Its count is $1-\lfloor3(d+1)/B\rfloor+\lfloor3d/B\rfloor$. The omissions are $h,2h,3h$, their reflected intersection $h,2h$ and their signed discrepancy $e_{3h}-e_0$.

For Field 04 (`0x19 ↔ 0x66`), on real digit functions the five transpositions of $C$ each give one sum and one difference. Both eigenspaces have dimension five. The proposed negative sector on multiples of three is exactly the **supported part** spanned by $e_0-e_9,e_3-e_6$. To recover the proposed two-sector picture impose $f(Cd)=-f(d)$ on multiples of three and $f(Cd)=f(d)$ elsewhere. The resulting five-dimensional space has two negative and three positive directions. Without that restriction $e_1-e_8$ is another negative direction. On the reptend, complement sends `142857` to `857142`, a three-place rotation.

### All the starts at once

For a fixed digit d retain the **set of starts excluding it**, $S_d=\{s:d\in s+G\}=d-G$ modulo B. In decimal, $S_3=\{0,4,7\}$ and $S_6=\{0,3,7\}$. Each has three exclusions. Their incidences already differ. The order test above was one available distinction.

For any B and omission set G, equality of two such sets means exactly that the displacement between the digits preserves G. Every orbit of that translation has the same length, which divides B and also divides the size of G. Here B is one more than a multiple of three and G has size three. Hence only the identity translation preserves G. The entire family determines every digit when the starts are labelled. Equivalently, the sum of the three excluding starts is $3d-\sum G$ modulo B, and three is invertible there. If starts share an unknown shift, subtracting the sums still determines every relative displacement. For a contrasting case, take B equal to nine and G equal to {0,3,6}. Translation by three now preserves every exclusion set.

Changing scale requires a further choice. For the family B = 3h + 1, pulling G back to width kB by reduction gives k copies of each excluded residue. Every displacement by B preserves this enlarged set, and any symmetry reduces to a symmetry of G. Thus there are exactly k indistinguishable lifts per original digit. Marking a single lift in each excluded residue can destroy that symmetry. For example, retaining exactly {3,6,9} at width twenty leaves no nonidentity translation by the same orbit argument. Compare the [joint subdivision calculation](https://github.com/TheCosmicPattern/exact-residuals/blob/724c458b761cc23d2ab2ad3fe2929b09d925e6b8/docs/PROOFS_AND_PLAYBOOKS.md#which-alignments-survive-a-change-of-subdivision).

### Distinct Negative, Zero & Boundary Conditions

Now let the excluded set itself vary. Keep every count at every proper divisor of ten, including the counts of retained digits. Each occupied residue of the exclusions modulo five has an odd lift and an even lift. Exactly one must be even. The complete list follows.

| Excluded digits | Even, odd | Counts at residues 0 through 4 | Consecutive exclusions on the ten-cycle |
|---|---|---|---|
| 1, 3, 4 | 1, 2 | 0, 1, 0, 1, 1 | 3 and 4 |
| 1, 8, 9 | 1, 2 | 0, 1, 0, 1, 1 | 8 and 9 |
| 3, 6, 9 | 1, 2 | 0, 1, 0, 1, 1 | none |

Every translated coarse count agrees. Zero adjacent exclusions determines the original arrangement among these possibilities. The arithmetic fixes it independently. At arbitrary width n the [integer reconstruction proof](https://github.com/TheCosmicPattern/exact-residuals/blob/c09c92b1750ffe919a2a1fe2ecd1b657a15a06c0/docs/PROOFS_AND_PLAYBOOKS.md#what-survives-every-proper-subdivision) gives φ(n) independent signed variations invisible to the proper reductions. The decimal example has four such directions but just three admissible binary arrangements at these counts.

### Which exclusions move together?

Take any integer lift x of a gap and any reference t. Write the signed displacement as

$$x-t=mq+u,\qquad 0\le u<m.$$

The sign is negative exactly for q below zero. Equality requires both q and u zero. For odd m the parity of the displacement is the parity of q+u. At even m it is the parity of u alone. In both cases the parity of q **at that remainder** determines the lift modulo 2m, since its address is u plus m times that parity. Changing the lift by 2m can change its sign. A circular address alone has no intrinsic positive or negative representative.

At t = 0 and m = 5 the three rows above all have remainders 1, 3, 4. In that order their quotient parities are 000, 011 and 101. This association already distinguishes every row without the adjacency test. At t = 5 the last row has displacements 1, −2, 4 in remainder order. The middle displacement has quotient −1 and remainder 3. At t = 6 the same row contains an actual zero. All choices of t work. The [check](org_constellation/ascii-hamming-silicon/verify_ascii_hamming_silicon.py) uses both directions and all ten references.

Reversal changes (q,u) to (−q,0) when u vanishes and to (−q−1,m−u) elsewhere. Thus the zero remainder determines precisely where reversal preserves quotient parity. For any family of signed contributions with common width m, the quotient of their sum equals the sum of their quotients plus the whole part of the sum of their remainders divided by m. The correction can exceed one. For the three gaps at t = 0 the remainders total eight. Their joint contribution to the quotient is one even in the first row where every individual quotient vanishes.

The same identities hold for a positive rational period and exact rational times, with parity attached to the integer quotient. At each lane of the [recurring window](demonstrators/non_von_neumann_epoch_and_untime_control.py), let x be arrival and t expectation. In a common change of units on that lane, x and t become ax+b and at+b while m becomes am, with a positive. Then q is fixed and u becomes au. The next expectation x+m transforms by exactly the same rule. This continues through any number of arrivals by substitution. Cross-lane comparison still needs the clock correspondences.

Change just one period instead. For arrivals −½, 5/2, 9/2, 19/2 starting at expectation zero, periods 3/2 and 3 give respective signed deviations (−½, 3/2, ½, 7/2) and (−½, 0, −1, 2). At the second contact both phases vanish. One arrival is a whole period late and the other punctual. At the next contact the signs differ. These stipulated times test the arithmetic of the schedule. The decimal inscription alone specifies no physical clock.

### Which vacancies are forced together?

Use the gaps as the measuring positions. At address $t$ take the number of occupants whose address plus $t$ ends in 3, 6 or 9 and subtract everyone else. Retain the results at the eight addresses $9,2,7,4,3,5,1,8$. One occupant at each of those addresses gives $(-4,-2,-4,-2,-6,-2,-2,-2)$. What does the whole family of nonnegative integer loads giving **k times** this report permit, for any positive integer $k$?

Write $a=x_0$, $b=x_6$. Every solution in address order is

$$x=(a,k+a,k+a,h,k+b,k+b,b,h,h,h),\qquad a+b+2h=2k.$$

To see completeness, first allow real weights. The ten reports $C_t$ satisfy $\sum C_t=-4\sum x_i$ and $C_{t+7}-C_t=2(x_{2-t}-x_{3-t})$ with indices taken modulo ten. The second identity follows by cancelling the two shared positions. The total and all successive differences recover all loads. Thus the eight retained rows are independent. The displayed two-parameter family satisfies them by substitution and exhausts the solutions.

The boundaries now follow from the loads. Nonnegativity gives exactly $a,b,h\ge0$. With real weights each can vanish without the other two vanishing. At $h=0$ the **four** vacancies at 3, 7, 8 and 9 are inseparable. At $a=0$ the loads at 1 and 2 must both equal $k$. At $b=0$ the corresponding places are 4 and 5. All three conditions cannot hold together. The six places that can be vacant therefore admit only seven joint vacancy patterns for real weights, including no vacancies. Each pattern occurs by distributing the positive total among precisely the nonvanishing terms in $a+b+2h=2k$.

Every allowed variation at fixed $k$ obeys $da+db+2\,dh=0$. With $h$ fixed, a change in $a$ requires the opposite change in $b$. With $b$ fixed, it changes **each** of the four equal loads by half as much in the opposite direction. Where $h$ is positive the relative change is $dh/h=-(da+db)/(2k-a-b)$. The same absolute change can have very different relative effects. At a vacancy this ratio is undefined and the one-sided feasibility condition remains. These are dependencies among weights. No elapsed time or preferred traversal of this triangle was supplied.

For integer loads put $j=k-h$. At each $0\le j\le k$ the choices for $a$ run from zero through $2j$, with $b=2j-a$. Thus $(k+1)^2$ populations survive. At $k=1$ call the populations with $(a,b)=(0,0),(2,0),(1,1),(0,2)$ respectively A, B, C and D. A and C have opposite parity at every place. Every even-sized exclusive OR agrees, including after complementing any fixed selection of the inputs in both rows. B and D have identical parities everywhere and different vacancies. Conversely, the vacancies alone distinguish all four. At $k=2$ the choices $(1,3)$ and $(3,1)$ agree on all ten parities and all vacancies. At 1 and 2 the loads are three in one case and five in the other.

**Even the complete population can conceal the source of a vacancy.** Consider decompositions into $k$ contributions from A through D, ignoring their order. Exactly $h$ must be A. If $c$ are C, the counts of B and D must be $(a-c)/2$ and $(b-c)/2$. Every $c$ from zero to $\min(a,b)$ of the same parity as $a$ works. Hence there are $1+\lfloor\min(a,b)/2\rfloor$ decompositions. At $(2,2)$ for $k=2$, B + D and C + C agree at every address. In B + D the contributors have vacancies at different places among 0 and 6. In C + C neither has one. Both histories would disappear behind one answer if the only check were addition.

At fixed $j$ there are $\binom{j+2}{2}$ ways to distribute the $j$ contributions among B, C and D, against $2j+1$ loads. The excess is $j(j-1)/2$. Its increment from $j$ to $j+1$ is $j$, although the number of new loads is always two. This varying difference is determined by coexistence. There is no assumption that the populations were assembled by such a process. The [independent enumeration](tests/test_recovery.py) checks the actual decompositions against the [formula](org_constellation/ascii-hamming-silicon/verify_ascii_hamming_silicon.py).

### The carry already present in the contributors

At every address add the low bits of the individual loads. Keep the ordinary carry out of that column, including its full magnitude. Sum these carries over **all** addresses to obtain $T$. This treats every place alike. Let $P$ count the odd final loads. The low bits contributed by A, B, C and D number 8, 4, 2 and 4 respectively. Hence

$$2T+P=8h+4(k-h-c)+2c=4(k+h)-2c.$$

For B + D the odd inputs coincide at 1, 2, 4 and 5, so $T=4$. For C + C they coincide at 0 and 6, so $T=2$. Both final rows are entirely even. The carry arises where the individual parities disappear in the sum. It can be kept during addition. It cannot be read back from that sum alone.

For every feasible total, $c=2(k+h)-T-P/2$ recovers the unordered decomposition. The extra information needed with this total is exactly $1+\lfloor\min(a,b)/2\rfloor$ possible labels. Indeed the feasible values of $c$ advance by two, so the carry totals differ by two. The index $(T_{\max}-T)/2$ uses each label once. Fewer labels would merge different contributions. At a forced decomposition no extra bit is required. At B + D versus C + C one bit suffices. If the contributors have names or roles to preserve, B followed by D and D followed by B have equal carries and different assignments.

**When does this generalize?** Let the columns of an integer matrix $M$ be any finite list of nonnegative load vectors with a row of ones appended to retain the number of contributors. For multiplicities $n$ keep $Mn$. In any base $b\ge2$, let $s_i$ be the sum of the least nonnegative residues of the loads in contributor $i$, omitting the appended row. The total first-column carry obeys

$$bT=\sum_i s_i n_i-\sum_j[(Mn)_j]_b,$$

where the second sum also omits that row. This follows at each place by division and addition. Within each fixed report the information in the carry is exactly the information in the additive count $s\cdot n$.

For **all** nonnegative integer multiplicities, a family of such counts recovers the contributors up to order exactly when the corresponding linear forms have no common nonzero kernel on the rational null space of $M$. Indeed any surviving rational variation clears denominators to an integer vector. Its positive and negative parts are two possible multiplicities with the same report and retained counts. Conversely any ambiguity gives such a variation. Thus the dimension of the null space is the least number of additional rational additive counts when arbitrary such counts are allowed. Extend a basis of its dual to the ambient space to attain the bound. Actual carries can attain it only when their restrictions span that dual. Under extra capacity or incidence restrictions the positive and negative parts need their own admissibility check.

Here the whole ambiguity is generated by replacing B + D with C + C. The binary carry falls from four to two. In base three the residues in B and D each total four, and in C they total ten. The carry **rises** by $(20-8)/3=4$. With base four or higher every individual load is below the base. The total first-column carry is then already fixed by the final loads. Thus the very same substitution changes the carry in opposite directions or leaves it fixed, according to the base.

### When changing the unit reverses a carry

Multiply **each load** in every contribution by a positive integer $d$. This keeps its vacancy pattern. Replicating a contributor $d$ times would change the number of names and the incoming digits. Allow every base $b\ge2$, and compare the outgoing carries at every place and every digit boundary $m=b^i$, $i\ge1$. Take B + D **minus** C + C. All other contributors and the final loads agree across the substitution.

Put $r=(d\bmod m)/m$, $x=\lfloor 2r\rfloor$ and $y=\lfloor 3r\rfloor$. The following changes occur simultaneously.

| Places | Change at each place | Why |
| --- | ---: | --- |
| 0, 6 | $-x$ | $2d+0$ in place of $d+d$ |
| 1, 2, 4, 5 | $2x-y$ | $3d+d$ in place of $2d+2d$ |
| 3, 7, 8, 9 | $0$ | Every omitted contributor is unchanged |

Indeed the outgoing carry at this cut equals the floor of the total divided by $m$ minus the sum of the corresponding floors of the inputs. The first floor cancels. Whole turns of $d$ cancel because the total weight is unchanged at each address. The formula therefore survives any common surrounding contributions, including their incoming carries. Reversing the substitution reverses every sign.

The whole change $6x-4y$ is respectively $0,-4,+2,-2$ on the intervals cut by $0,1/3,1/2,2/3,1$, with each left edge included. At one width a zero total forces every local change to vanish. Across widths the consequence reverses. In binary at $d=53$, the changes at $2,4,8,16,32,64,128$ are

$$+2,\ 0,\ +2,\ 0,\ +2,\ -2,\ -4.$$

Their sum vanishes while five columns differ. At $d=1$ in base ten even the complete record agrees. In that same base $d=4$ gives $-4$ and $d=5$ gives $+2$. On the full family any nonzero column separates **all** unordered decompositions at the given loads, because each substitution adds that same nonzero increment. If every column vanishes, none distinguish the alternatives. This is different from knowing which name was assigned to which contribution.

All three signs of the total occur at arbitrarily large scales in **every base**. For bases 2, 3 and 4 respectively, scales giving negative, zero and positive totals are $(3,53,1)$, $(1,5,14)$ and $(3,1,2)$ by the formula. For $b\ge5$ take $\lceil b/3\rceil,1,\lceil b/2\rceil$. Only the first cut can contribute and the fractions lie in the indicated intervals. Multiplying by any power of the base inserts zero columns. For bases 2 and 3 the lowest nonzero digit always gives $r\ge1/3$, so total cancellation still leaves a visible column. These statements vary the base, total and surrounding population without treating a carry as an independent input.

For this substitution every column agrees exactly when multiplying $d$ by three produces no digit carry in the chosen base. Indeed $3(d\bmod m)<m$ must hold at every cut. Equivalently every digit of $d$ is at most $\lfloor(b-1)/3\rfloor$. Among $0\le d<b^j$ this leaves $(1+\lfloor(b-1)/3\rfloor)^j$ choices including zero. The reason is local in the digits only after requiring agreement at **all** cuts.

### What all carry measurements recover without a given total

Take any finite collection of integer additions, of any arities, with repetitions and shared intermediate values. Count each occurrence of an integer $n$ as an input with sign $+1$ and as a result with sign $-1$. Call the net multiplicity $c_n$. Then $\sum_n n c_n=0$. Each internal value used once cancels. Reuse, branching and several outputs need their actual multiplicities.

Scale every entry by the same positive integer $d$. At width $m\ge2$ add the least nonnegative residues of the scaled inputs of each addition and take the quotient by $m$. Add these quotients across the collection. With $r=d/m$ this count is

$$C(r)=-\sum_{n\ne0}c_n\lfloor nr\rfloor.$$

The result follows by subtracting the residue of each scaled output. It includes incoming carries through all lower positions, even for negative integers. No chronology, total or single base has been supplied. The balance makes $C$ periodic with period one.

**Exact inverse.** Measurements for every $d,m$ recover precisely $c_n$ for all $n\ne0$. For a positive integer $q$, observe at $r=1/q$ and immediately to either side. Form

$$x_q=C(r^-)-C(r)=\sum_{j\ge1}c_{jq},\qquad y_q=C(r^+)-C(r)=\sum_{j\ge1}c_{-jq}.$$

A positive input floor jumps on arrival at an integer. A negative one jumps on departure, in the opposite direction. Both tests use the very same rational boundary, and $q=1$ includes the full turn. Reversing the signs of all values exchanges the two tests. Descending from the largest magnitude, subtract the contributions already known at strict multiples. This recovers each signed multiplicity. Conversely those multiplicities give every measurement by the first equation. Hence equality of the full measurements is equivalent to equality of the nonzero net multiplicities, even for unrelated addition patterns.

The side values are exact. With a bound $B\ge1$ on magnitudes, the three multipliers $2B-1,2B,2B+1$ at width $2Bq$ give those values for each $1\le q\le B$. A different jump $a/n$ is at distance at least $1/(qB)$ from $1/q$. No other jump intervenes. Without the bound the full-family assertion follows by comparing any two finite collections with their common bound. A finite experiment cannot certify an unknown bound.

**Exactly $2B-1$ carry measurements suffice and are necessary in the worst case**, even when later measurements can depend on earlier answers. The domain is all finite collections within the magnitude bound, with no limit on the number of occurrences. Each query returns one summed carry at a chosen multiplier and width. Use

$$D=C(1/(2B)),\qquad C(1/q),\ C((2B+1)/(2Bq))\quad(2\le q\le B).$$

Here $D=\sum_{n=1}^B c_{-n}$. Subtract this baseline. A magnitude below $q$ contributes zero to both corrected measurements. At magnitude $q$ the first measurement contributes $-c_q$ and the second $-c_q+c_{-q}$. The larger magnitudes enter with known floor coefficients. This is a triangular system with unit diagonal up to signs. The last equations are $c_{-1}=D-\sum_{n=2}^B c_{-n}$ and $c_1=-\sum_{n\ne 0,1} n c_n$. They apply even at $B=1$.

For necessity consider the additions $1+(-1)=0$, $1+(j-1)=j$ and $-1-(j-1)=-j$ for $2\le j\le B$. Their $2B-1$ net multiplicity vectors are independent. The largest magnitude in a putative dependence first forces the coefficients of the corresponding signed additions to vanish, leaving only the first vector. Each measurement is an integer linear form. Fewer forms leave a nonzero rational dependence among the measured columns. Clear denominators to give an integer variation.

The adaptive case needs one collection that works regardless of the questions chosen. On these elementary additions every measurement has a row of zeros and ones, since two residues sum to less than twice the width. Thus even with arbitrarily large multipliers and widths there are only finitely many different rows. For each list shorter than $2B-1$ choose one nonzero integer variation as above. Take a common multiplicity larger than every absolute entry of all the chosen variations. Run the proposed procedure on that many copies of each addition. If it stops early, add the variation for its actual list. Every multiplicity stays nonnegative. Every answer stays fixed, so the procedure asks exactly the same questions and stops at the same place. Independence makes the two net multiplicities different. This proves the lower bound. Restricted participation, side information and a budget on multiplicities change the problem.

One can dispense with any choice of additions in the inverse itself. Take any finite integer relation $\sum n c_n=0$, for instance an equality of two weighted sums with repetitions. Its signed discrepancy at a cut is $\sum c_n(dn\bmod m)/m$. Balance makes this exactly the same floor expression. It can now be negative. The inverse still applies and the necessary bound persists because the earlier collections remain possible. Unlike the general signed discrepancy, the sum of actual outgoing carries must be nonnegative. The executable inverse defaults to that stronger measurement condition.

For a single sum, a negative coefficient identifies the result and adding one back there recovers every nonzero input multiplicity. With nonnegative inputs and at least two positive ones this always happens. The first positive carry appears at the reciprocal of the total. For signed inputs the result can itself be an input. Removing that occurrence leaves a zero-sum collection. Adjoining **any** integer as both input and total leaves all measurements unchanged. Thus $3+(-3)+5=5$ and $3+(-3)+8=8$ have identical profiles even though their totals, parities and subsequent uses differ. Zero occurrences, names, assignments to particular additions and internal changes that cancel in $c$ require the original incidences or other evidence.

The freedom to change width matters. For $a+(-a)=0$ the carry vanishes exactly when $m$ divides $ad$ and otherwise equals one. All odd positive $a$ give identical records at every power of two for every multiplier. Width three distinguishes 1 from 3. This is why the inverse uses the boundary itself as well as the observations on both sides. The [implementation](org_constellation/ascii-hamming-silicon/verify_ascii_hamming_silicon.py) accepts observations through a function of the multiplier and width alone. [Tests](tests/test_recovery.py) retain the source occurrences independently.

### What the return to 2 still carries

In [Figure 1](https://github.com/TheCosmicPattern/collatz/blob/c82c9c4c609ee9aa58ae2110ea95461446efccb0/manuscript/figures/F1_seam_cascade.svg) the return $2\to1\to2$ has zero net crossings at **every** offset at every width. Use exactly the same steps in the additions $x_{j+1}+h_j=x_j$. Each intermediate state cancels in the net multiplicity. On any closed walk only the transfers remain. Therefore

$$C(d/m)=\sum_j\frac{dh_j\bmod m}{m},\qquad C(d/m)+C(-d/m)=\#\{j:m\nmid dh_j\}.$$

Each nonzero residue and its negative add to one full width. The negative multiplier is available by periodicity. For $d=1$ and $m$ larger than every transfer magnitude, the first count is the number of negative transfers, since the transfers sum to zero. The second is the number of positive ones. At $m=b^i$, subtracting consecutive combined counts isolates the multiplicity with exact exponent $i$ of divisibility by $b$. These statements need only balance at the intermediate states and hold also for any finite collection with as many arrivals as departures at every integer.

Thus the return to 2 gives one carry in either direction at every width greater than one. Fixed states give zero. At a finer resolution the full inverse gives every nonzero transfer multiplicity. A permutation preserves these measurements. Yet for the rule of [§1](https://github.com/TheCosmicPattern/collatz/blob/c82c9c4c609ee9aa58ae2110ea95461446efccb0/arxiv_submission/Collatz_Residual.tex) even an unordered collection has much more structure. The zero crossing balance and the positive carry are consequences of the very same cancellation of intermediate occurrences.

### Recovering the signed starts with every step out of order

Take any finite multiset of steps $u\to v=T(u)$ on the integers, where $T$ halves an even input and takes $(3u+1)/2$ on an odd input. Allow repetitions, unrelated stretches and incomplete runs. Put $h=H(u)=u-v$. Add the signed crossings at each offset and measure the carries in $v+h=u$ as above. Together these records recover **how many times each moving integer occurs as a start**. No time stamps, run boundaries or identification of neighbouring steps are required.

Write $g(z)$ for arrivals minus departures at $z$. At width $m$ let $B_t$ be the sum of $\lfloor(v-t)/m\rfloor-\lfloor(u-t)/m\rfloor$. Then

$$B_t-B_{t+1}=\sum_{z\equiv t\bmod m}g(z),\qquad N_h=c_h-g(h)\quad(h\ne0).$$

The first identity follows by differencing the floors. One width larger than twice a known magnitude bound separates the signed integers. The second counts transfers by subtracting the state occurrences in the addition. A step with $h=0$ is a loop at $0$ or $-1$ and contributes nothing to either record. In the balanced case $g=0$ the carries alone suffice.

For each nonzero $h$ let $o_h$ of the $N_h$ starts be odd. The even and odd possibilities for the start are $2h$ and $-2h-1$. The corresponding transfers at the arrivals are $a=H(h)$ and $b=H(3h)$. With $e_j$ a unit at $j$, the entire constraint on transfer counts at arrivals is

$$\sum_{h\ne0} o_h(e_{b(h)}-e_{a(h)})=\sum_z g(z)e_{H(z)}+\sum_{h\ne0}N_h(e_h-e_{a(h)}).$$

Indeed each step contributes the transfer at its arrival minus the transfer at its departure to the first sum on the right. The remaining sum removes the contributions already accounted for by taking all starts even.

Why is there at most one split? For $h=2n$ the indices are $a=n,b=3n$. For $h=-2n-1$ they are $a=n,b=3n+1$. Thus every $b$ occurs at most once, and $|b|>|a|$ for every nonzero $h$. In a finite dependence, take a largest $|b|$ among terms with nonzero coefficient. Its coordinate cannot cancel. Equivalently, subtract the term at each such outer coordinate with its measured coefficient. Ties admit every order. The two fixed points are exactly where this argument loses the distinction.

For proposed data require nonnegative integral counts, $0\le o_h\le N_h$, zero residual in the displayed equation and agreement back at **each original integer**. Check the proposed measurements too if their attainability was unknown. The recovered starts with these counts then realize the data as a multiset. The transfer equation alone can succeed on an impossible record.

For example, consider the circular list $-3,1,-2,-3,4,2,3,-2$. Its sum is zero. Every transition, including the return, is possible in isolation. With $g=0$ the unique split above gives starts $-6,-3,3,5,8,-5,6,3$. Their arrivals are $-3,-4,5,8,4,-7,3,5$. Transfer counts balance, but two steps leave 3 and only one arrives there. **No rearrangement** of these transfers can close the deficit. Contrast the actual return $-5\to-7\to-10\to-5$, with transfers $2,3,-5$. Every integer balances. Repeating either valid cycle any number of times retains its own multiplicities. The [implementation](demonstrators/collatz_seam_carry_and_horizon_bit.py) checks the original integers after reconstruction.

The rule fixes the destination of each recovered start. In a finite balanced multiset the moving steps therefore form whole cycles with multiplicities. Following any edge eventually repeats a state, and removing one copy of that cycle preserves balance. Repeat until empty. The observations leave the number and placement of fixed steps, labels of repeated occurrences and any choice of where to begin a cycle open. No assertion about eventual return of an arbitrary start enters the proof.

### What survives a change of rule?

Keep the transfers $h=u-T(u)$ on integers and change the rule to $T_q(u)=u/2$ on even inputs and $(3u+q)/2$ on odd inputs, for **any odd integer** $q$. The same unordered reconstruction holds. The preceding proof can fail even on three terms.

At $q=13$ use $h=-4,-1,-3$. Even starts $-8,-2,-6$ arrive at $-4,-1,-3$. Odd starts $-5,-11,-7$ arrive at $-1,-10,-4$. The transfers at the arrivals are respectively $(-2,-6,-5)$ and $(-6,-5,-2)$. Thus the next transfer counts agree. Even the changes from one choice to the other form a closed circuit on those three labels. At the original integers the arrival and departure counts differ.

**Proof using the whole balance.** Suppose two finite collections have identical crossing and carry data. Remove all fixed steps. Write $z(u)$ for the difference of their start counts. Equality of the excesses gives $z(v)=\sum_{T_q(u)=v}z(u)$. Equality of the nonzero transfer counts gives $z(2h)+z(-2h-q)=0$. The first equation also holds for $w=|z|$. Indeed $|z(v)|\le\sum_{T_q(u)=v}|z(u)|$ everywhere and both sides have the same finite sum. Thus every sum against $w$ is unchanged on replacing $u$ by $T_q(u)$.

Apply this to the functions $u$ and $u^2$. The two possible starts of transfer $h$ have identical weight $w(2h)$ and their sum is $-q$. Their arrivals are obtained by subtracting $h$ from each. Consequently

$$0=\sum_{h\ne0} 2h\,w(2h),\qquad 0=\sum_{h\ne0}(2h^2+2qh)\,w(2h).$$

Subtract $q$ times the first identity from the second. What remains is a sum of nonnegative terms, strictly positive at any changed moving start. Hence no such change exists. The proof works at any reference because translating the squared values adds only a first moment and a constant. The transfer identity specific to $q=1$ has disappeared.

For computation use the original integer equations directly. For every observed nonzero $h$, take the column $e_v-e_u$ at each admissible start $u$, together with one unit in the row for its transfer. Solve for the counts with right side $(g,N)$. The same proof for real differences proves independence. Check nonnegative integrality and every original row. Empty records and the two loops at $0,-q$ retain their previous interpretation.

### How much of this needs arithmetic?

For a deterministic rule on any set with any labels on its steps, suppose the observations are the excess at each state and the total count at each label. Ignore steps declared outside the problem throughout. There is a precise criterion for uniqueness on all finite multisets. For each permitted finite directed cycle without repeated vertices, count the occurrences of each label. Include every cycle once up to rotation. **These vectors must be linearly independent over the rationals.** There is no bound on how many states a label may occupy.

Indeed, for a difference invisible to the excess observations, the absolute counts are balanced by the same inequality as above. They lie on a finite union of cycles. In a deterministic rule those cycles are disjoint, and the original signed difference is constant around each one. Equality of labelled counts is therefore a dependence of their vectors. Conversely clear denominators in any nontrivial finite dependence. The positive and negative parts give different whole collections with equal excesses and equal label counts. For example two disjoint cycles with identical label counts can trade an entire traversal. For the signed shortcut rules the preceding square calculation rules out every such dependence on moving cycles, without enumerating them or assuming how many exist.

For arbitrary simultaneous finite incidences with additive observations the underlying criterion is independence of the columns of the complete observation matrix over the rationals, when its entries are rational and multiplicities unrestricted. The same clearing of denominators proves both directions. Only the reduction to disjoint cycles uses determinism. With joint exclusions on multiplicities the exact obstruction is a nonzero null vector that is a difference of two **admissible** collections. With nonlinear observations even the matrix representation needs a separate justification.

### Where a vacancy and a carry give the same information

At place 0 the contributions to B + D are 2 and 0. Those to C + C are 1 and 1. One vacancy disappears and one binary carry appears. Place 6 has the same exchange with the contributors reversed. Yet the total first-column carry **falls** by two. At 1, 2, 4 and 5 a 3 and a 1 become two 2s. Each such place loses one first-column carry. At 3, 7, 8 and 9 both contributors must be vacant. The changes at the other places explain the reversal.

Here is the identity at any place, for any finite number $k$ of nonnegative integer contributions in any integer base $b\ge2$. Let $X$ be their sum, $s(n)$ the sum of the base-$b$ digits of $n$, and $H$ the sum of the outgoing carries **over all digit columns**, counting their magnitudes. Write $x$ for the number of zero contributions and $y$ for the sum of $s(n)-1$ over the nonzero contributions. Then

$$x+(b-1)H=k-s(X)+y.$$

Indeed the inputs contain $k-x+y$ digit units. Each unit of carry exchanges $b$ units in one column for one in the next. Summing the column balances cancels all internal transfers with this net cost, including propagation beyond the highest input column. The identity is independent of the order of addition. At fixed $k,b,X$, keeping $H$ is equivalent to keeping $x-y$. The correction $y$ vanishes exactly when every occupied contribution is a single power of the base. Even the complete column totals cannot distinguish binary inputs (0,3) from (1,2). Both have one unit in each of the first two columns. Regrouping those units changes $x$ and $y$ together.

For any joint restrictions on the contributors, keep just the attainable points $(x,y)$ at those fixed data. With $H$ available, the possible vacancy counts are exactly the first coordinates on the corresponding diagonal $x-y=k-s(X)-(b-1)H$. Distinct points there have distinct vacancy counts. The largest number of points on any one such diagonal is therefore the least size of a supplementary alphabet for exact vacancy recovery on a nonempty family. A smaller alphabet merges two counts there. Indexing the points separately within each diagonal attains the bound. This also works when the possible counts have gaps. It promises no recovery of names.

In our ten-place family each contribution at 0 or 6 is 0, 1 or 2. Hence $y=0$ there in binary. At either place the vacancy count and the full carry count are interchangeable given the sum. Even the carry out of the first column suffices. If $u$ of the $k$ contributions equal 2, that carry is $\lfloor X/2\rfloor-u$ and the vacancy count is $k-X+u$. At 0 the count $u$ is the number of B contributions. At 6 it is the number of D contributions. At fixed loads either vacancy count runs through consecutive integers, one per decomposition. Its displacement from the least feasible value uses precisely the minimum number of labels proved above.

**What can every proper selection miss?** Consider $k$ named contributors with the four choices A through D. Separate all assignments by the exclusive OR of their vacancy indicators at 0. On *any* $r<k$ names every particular assignment occurs $4^{k-r}/2$ times on each side. Indeed at the omitted names all but one are free and exactly two choices at the remaining name have the required vacancy. This argument privileges no name. The two families have identical proper projections even with multiplicities, prior to any condition on the loads.

Intersect each family with the same ten loads. At $k=2$ and $(a,b)=(2,2)$ odd vacancy parity admits precisely B + D with either assignment of names. Even parity admits only C + C. If a particular name is known to have B, the other must have D and even parity is impossible. No extra carry is then needed. With both names unknown, the carry still cannot tell which one has B. In general each replacement of B + D by C + C reverses vacancy parity at 0 and 6 together. Their exclusive OR stays fixed. At $k=4$ and $(a,b)=(4,4)$ both B + B + D + D and four Cs have even parity at both places. The full counts of vacancies are two and zero. This is the distinction lost by keeping just their parity.

## 2. Seven, eight and ten positions with an explicit inverse

The binary Hamming check uses the seven nonzero triples. Append seat zero and a row of ones for overall parity. This gives the self-dual binary $[8,4,4]$ since the four independent rows are mutually orthogonal, three columns are independent and columns 0 through 3 sum to zero. Puncturing seat zero returns $[7,4,3]$. The proposed $[10,6,4]$ cannot be binary, even without linearity. Puncturing once would give 64 length-nine words at distance at least three. Their disjoint radius-one balls would require $64\cdot10>512$ positions. With binary columns $(1,x)$ for four-bit $x=0,\ldots,9$ one obtains $[10,5,4]$, and adding $x=10$ gives $[11,6,4]$. Rank five follows from zero and the four unit vectors. The same parity and square argument gives distance four.

**Keeping all ten decimal positions and the original checks.** Work over $\mathbf F_4=\mathbf F_2[a]/(a^2+a+1)$. Assign columns $(1,x_0,x_1,x_2)$ of binary labels $x=x_0+2x_1+4x_2$ in order to decimal positions $(9,0,1,2,4,5,7,8)$. At decimal positions 3 and 6 add

$$P=(0,1,a,0),\qquad Q=(0,0,1,a).$$

The first eight retain rank four. Three affine columns cannot be dependent because distinct nonzero binary differences cannot be proportional over this field. Neither added column is proportional to a binary difference. Together they are independent, and their first entries vanish, so they cannot span an affine column. The old square remains. This proves $[10,6,4]_4$.

Choose symbols freely at labels 3,5,6,7 and at $P,Q$. Solve rows 1,2,3 for labels 1,2,4, then row 0 for label 0. Reading back the free entries gives the inverse. Writing each as $u+av$ gives a specified twelve-bit address for $4^6=4096$ words. For a binary word the coefficients of $a$ in the last two rows force both added symbols to vanish. Removing those zeros returns exactly the original sixteen extended words. Mere puncture of unrestricted quaternary words would lose this guarantee.

**Return to [Theorem 4096-I](CONCEPTS/IMPLICATION_4096_AND_COMPLETION_OF_UNDERSTANDING_DOSSIER.md).** In the displayed free-symbol order, pair consecutive symbols and read each pair as a base-four integer $j=4u+v$. Send $j$ to the seven-bit kernel vector with coefficients the four low-to-high bits of $j$ on $(11,22,44,88)$. Add the three resulting vectors to the unique equivariant section at syndrome inputs $1,2,4$, respectively, and extend linearly. Every section occurs once because its difference from that section takes values in the kernel. Invert by subtracting those three fixed representatives, solving in that basis and splitting the indices. This is a choice of binary coordinates. It sends the zero word to the equivariant section, with no assertion that quaternary weights equal section defects.

## 3. What didn't change under a flip?

The seven physical single-seat flips change the Hamming syndrome by the seven distinct column labels. Flipping one of four information bits and encoding again stays in the zero coset. Flipping all four information bits and encoding complements the word, since the all-ones word belongs to the code. This exchanges the weight-three and weight-four partners and also zero with weight seven.

The jumps of $d_r$ with boundary $d_7=10$ mark one-based seats $\{3,5,7\}$. Their XOR is 1. The unique single-seat correction toggles seat 1, returning the quartet $\{1,3,5,7\}$. Its complement $\{2,4,6\}$ is a Fano line. Thus the omitted digits, the jump seats and the line are connected by explicit operations. To reverse them complement, toggle seat 1 and take $d_{i-1}+1$ at each returned jump seat $i$.

### Which coordinates were computed?

Take a full row rank $r$ matrix $H$ over a field. Choose any basis $B$ of its labelled columns. Write $s_B(y)$ for the unique vector supported on $B$ with $Hs_B(y)=y$. Recomputing the entries in $B$ while leaving the rest alone is

$$P_B x=x-s_B(Hx).$$

Every choice gives exactly the same completed records $\ker H$. Even observing all completed records cannot tell which entries were computed. After a change $v$ to a completed record, the response is $P_B v$. Knowing the change and the whole response gives the correction $s_B(Hv)$.

**Exact comparison.** For bases $B,C$ the image of $P_B-P_C$ is exactly the space of kernel vectors supported on $B\cup C$, of dimension $r-|B\cap C|$. Indeed the difference is supported there and has zero syndrome. The two corrections coincide precisely when the syndrome belongs to the span of the common columns, by uniqueness on each basis. Rank and dimension now agree. In particular $P_BP_C=P_C$ and $P_CP_B=P_B$. Either order finishes at equilibrium. The first operation still determines which equilibrium.

**Least information for distinguishing the rule.** A set of probe syndromes distinguishes every possible basis precisely when it lies in no span of $r-1$ independent columns having two distinct one-column completions to a basis. Two completions give identical corrections on that span. Conversely, for two tied distinct bases retain their intersection and remove one column outside it from the first basis. Some column of the second lies outside the resulting hyperplane and supplies a different completion. This proves necessity and sufficiency. Thus the minimum pack of probes meets the complement of every such span. It depends on the whole column family and the permitted probes.

For the binary Hamming matrix with every nonzero $r$-bit column once, $r\ge2$, the sharp worst-case cost is **$r$ full responses even with adaptive probes**. A spanning set suffices. For the lower bound, whenever a query leaves the span of earlier ones, use the column equal to that query as a fresh basis column and answer with its single position. Answer dependent queries by linearity. Every completion of the selected columns gives these same answers. With fewer than $r$ probes, extend to $r-1$ columns. At least two columns remain outside that span. No adaptive strategy can yet distinguish their completions.

For seven positions this means three probes for 28 bases. [Rubicon checks the adaptive decision tree](https://github.com/TheCosmicPattern/Rubicon/blob/main/verify_rubicon.py). Compare the [four timed decisions](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#when-a-rule-becomes-a-participant). With one parity equation and repeated columns, a single odd change reveals the recomputed position. The same completed parity law by itself reveals none.

### Which parts of a response must survive?

Keep the same unknown basis throughout and supply syndromes spanning the check space. A channel is a linear functional on corrections. Its record is the whole row of answers across those probes. A fault can replace an entire channel record arbitrarily. Assume at least two bases and finitely many labelled columns and channels.

**The minimum number of channel records separating distinct bases is the smallest number of channels nonzero on any circuit vector of support size at least two.** A circuit vector is a nonzero kernel vector of minimal nonempty support. A singleton is a zero column and can never be exchanged into a basis.

Indeed the difference image just computed contains a circuit vector obtained by adjoining a column of the second basis to the first. Every channel seeing that vector differs somewhere on the spanning probes. Conversely remove one element of a circuit and extend the independent remainder to a basis. Exchange a second circuit element for the omitted one. The difference image is now exactly that circuit line. This attains the minimum. Thus $t$ arbitrary faulty channels and $e$ known erasures are tolerable exactly when the minimum exceeds $2t+e$. Below that distance erase up to $e$ differences and split the rest between two explanations. Above it two explanations cannot meet.

For coordinate channels on a loopless matrix, the unobserved columns must be independent for exact recovery. The smallest number observed is therefore $n-r$. On the seven-position Hamming matrix this costs four fixed positions. Three unrestricted binary linear channels suffice. On the four-dimensional code take the quotient by the all-ones line and extend the three resulting coordinates to the ambient space. Distinct nonzero columns exclude weights 1 and 2. Their total XOR vanishes, so complements exclude 5 and 6. A proper nonempty support is a circuit since splitting it into two nonzero codewords would require at least six places. Any kernel of dimension at least two on the code contains a proper nonzero support. Thus two channels cannot suffice. With all seven coordinate records the distance is three, so even one consistently faulty position is correctable.

[Five changing single-position readings](https://github.com/TheCosmicPattern/Rubicon#what-does-a-previous-answer-buy) ask a different question. There the next instrument depends on the preceding answer. [Routing through a graph](https://github.com/TheCosmicPattern/exact-residuals/blob/main/docs/PROOFS_AND_PLAYBOOKS.md#which-tree-carried-the-correction) realizes these circuits as cycles.

### Which simultaneous changes are invisible?

Number the bits of a seven-bit word from 1 at the low end. Its syndrome is the XOR of the indices of its set bits. The corrected jump word above is $1+4+16+64=85$. There is a second route to these same bits. The ASCII words for H, X, E have syndromes 3, 6, 5 and combined XOR $72\oplus88\oplus69=85$. Every proper nonempty selection has nonzero syndrome. Adding this entire change by XOR takes 8 to 93. Both words are invariant under reversal and have syndrome 4. In fact the complete list with those properties is 8, 34, 93 and 119. In a palindrome the contributions of the outer positions are $1\oplus7=6$, $2\oplus6=4$, $3\oplus5=6$, with 4 from the middle. The two choices contributing 6 must agree and exactly one choice contributing 4 is present. This explains the four words without assigning priority to a particular one.

There is a further placement issue in the [executable calculation](org_constellation/ascii-hamming-silicon/verify_ascii_hamming_silicon.py). Its eight-bit convention reserves bit 0 for an additional parity check. There the corrected quartet is 170 and its complement **within positions 1 through 7** is 84. Shifting both words down one place returns 85 and 42. The same integer written without its bit positions can change the test.

For any finite family of occurrences let $s_i$ denote the syndrome of occurrence $i$. Index the jointly permitted selections by $\mathcal A$. The expression

$$\frac18\sum_{a\in\mathbb F_2^3}\sum_{S\in\mathcal A}(-1)^{a\cdot(\bigoplus_{i\in S}s_i)}\prod_{i\in S} z_i$$

retains exactly the selections with zero combined syndrome. At a nonzero bit of a combined syndrome, toggling the corresponding bit of $a$ reverses the sign, so the sum vanishes. Otherwise all signs agree. Keep each monomial attached to its actual selection. For independently available occurrences the inner sum factors as $\prod_i(1+(-1)^{a\cdot s_i}z_i)$. Using this product for an arbitrary family would admit forbidden combinations. Replacing the three-bit check by any $r$ independent binary checks changes the divisor to $2^r$ and the summation to the corresponding binary space.

Take the 25 lowercase code points U+03B1 through U+03C9 once each, including both forms of sigma. Use their low seven bits. The counts by syndrome 0 through 7 are $2,2,3,2,4,4,4,4$. Among triples **17** have a common syndrome, by summing the binomial coefficients of order three. In contrast **294** have zero combined syndrome, by taking the degree-three coefficient with all $z_i=z$. Of these, 58 contain one zero and a repeated nonzero syndrome. The other 236 have three distinct nonzero syndromes. None of the 17 belongs to the 294. A common syndrome repeated three times has that same syndrome as its XOR, and there are only two zero occurrences. With the 24 uppercase code points also present the corresponding counts become 220 and 2,324.

At the actual change of case, final sigma goes from the low word 66 to 35 with no change of syndrome. Ordinary sigma goes from 67 to the same 35 with a syndrome change of 1. Counting only the uppercase destinations would identify these different occurrences. Keeping only the change in syndrome would identify the first change with no change at all.

## 4. Transfer obligations across the component lemmas

Each of the following comparisons requires its own hypotheses and witness. Lemma 2.1 (Hankel-PSD ⟺ real/positive atoms), Lemma 2.2 (the exact
inverse-congruence bridge `H_N(a)=Σ d(k)k⁻² D_k H_N(b) D_k`, confirmed with rational arithmetic),
Theorem 3.1 (conjugate-pair inertia ±2|w|), Section 6 Gram det `1−|a|²−|b|²−|c|²+2Re(abc)`, Section 6
Hamming pin `s_a+s_b=(a+b)p`, Prop 4.1 (Schur site-cut inertia, under the paper's negative-counting
convention `N(a)=#{λ>a}`), Prop 4.2 (positive-source backward-heat countermodel at `τ=−log q`).

For the Hankel statement retain distinct nonzero-weight atoms, the size needed for interpolation and the difference between positivity of weights and positivity of locations. The unit mass at $-1$ has positive semidefinite unshifted Hankel matrices. For the conjugate pair specify whether inertia or eigenvalues are compared. Congruence preserves sign counts and can change magnitudes. The Hamming pin, three-vector Gram test and Collatz cylinder require separate pullbacks. Theorem 2.3(1) is conditional and the stated finite-order failures in 2.3(2) concern explicit tiles. Section 7 leaves the general RH transfer open.

### The same carry in a held string

The [discrete Green function](demonstrators/dirichlet_greens_carry_and_schur_memory.py) already contains an example where a fixed zero matters at every interior position. Put marks $j=0,\ldots,s$ at spacing $\ell=L/s$ on an ideal string of tension $T$ with fixed ends. Small transverse displacements are positive upwards. A point force $F_r$ at mark $0<r<s$ holds the piecewise linear static shape. The equations for any number of such forces are

$$u_0=u_s=0,\qquad T(2u_j-u_{j-1}-u_{j+1})/\ell=F_j.$$

Write $K(r,j)=\min(r,j)(s-\max(r,j))$ and $C(r,h)=s\lfloor(r+h)/s\rfloor-r$. The following equality uses the same carry as the integer division above, with the segment index reversed.

$$K(r,j+1)-K(r,j)=C(r,s-1-j)=s[j<r]-r.$$

The slopes are constant on each side of mark $r$, with a drop of $s$ in this normalization. Each row sums to zero over the segments because both supports have the same displacement. Consequently

$$u_j=\frac{\ell}{Ts}\sum_r F_r K(r,j),\qquad \frac{u_{j+1}-u_j}{\ell}=\frac{1}{Ts}\sum_r F_r C(r,s-1-j).$$

The slope jumps give the prescribed forces. Two solutions differ by a straight line vanishing at both ends. This proves uniqueness. The term $-r$ in every segment is precisely the correction required for the right support to return to zero. Remove that constraint and the slope jumps alone permit an arbitrary common tilt. At a fixed support velocity and transmitted power vanish even when transverse reaction is nonzero.

For $s=3$ and equal upward forces $F$ at the interior marks, the slopes are $(F,0,-F)/T$. Replace the forces by $F+D,F-D$. The slopes become $(F+D/3,-2D/3,-F+D/3)/T$. The middle segment, formerly level, registers the redistribution at unchanged total force. Both supports stay fixed.

### Which forces remain distinguishable after release?

Release all interior contacts simultaneously from rest. Keep the end supports. In the ideal wave equation $u_{tt}=c^2u_{xx}$ the displacement coefficient at mode $n\ge1$ is $A_n\cos(n\pi ct/L)$. Integration by parts on the initial straight spans, using slope drops $F_i/T$ at positions $a_i$, gives

$$M_n=\frac{T\pi^2 n^2}{2L}A_n=\sum_i F_i\sin(n\pi a_i/L).$$

At thirds $M_1=\sqrt3 F$, $M_2=\sqrt3 D$ and $M_3=0$. At mode 3 each coupling vanishes. At mode 2 cancellation requires equal forces. During motion a third kind of zero occurs when the cosine vanishes with nonzero amplitude. The rate then has magnitude $n\pi c|A_n|/L$. A stationary finger at a third permits the undisturbed third mode, yet plucking from rest there with a single point force excites none of it.

**Exact bound for a finite set of contacts.** Assume at most $k\ge1$ distinct interior positions with nonzero net force, with known tension and length. The first $2k$ signed initial amplitudes suffice to identify the positions and net forces. In general the first $2k-1$ do not, even for positive forces of known total.

Put $\theta_i=\pi a_i/L$, $z_i=\cos\theta_i$ and $w_i=F_i\sin\theta_i$. Then $M_{j+1}=\sum_i w_i U_j(z_i)$, since $\sin((j+1)\theta)=\sin\theta\,U_j(\cos\theta)$ by the sine addition formula. Here $U_0=1,U_1=2z,U_{j+1}=2zU_j-U_{j-1}$. These polynomials have degree $j$ and leading coefficient $2^j$. Thus the data are equivalent to the ordinary moments $m_j=\sum_i w_i z_i^j$ for $0\le j<2k$. A difference between two candidate arrangements has at most $2k$ locations. Interpolating a polynomial equal to one at any one location and zero at all the others shows that its weight difference vanishes. Cosine is injective and sine positive in the interior.

For reconstruction the largest nonsingular leading Hankel matrix $(m_{i+j})_{0\le i,j<p}$ has size equal to the number of locations. At that size it factors as a square Vandermonde matrix, the diagonal of the nonzero signed weights and the transposed Vandermonde matrix. Larger sizes are singular. With no such matrix the arrangement is empty. Solve for the monic polynomial $P$ of degree $p$ with $\sum_{j=0}^p P_j m_{i+j}=0$ for $0\le i<p$. Its roots are the locations in cosine coordinates, since their monic product solves these same equations. The first $p$ moments then give the weights by interpolation.

For sharpness take $2k$ equally spaced points $z_j=(2j-2k+1)/(2k)$, $0\le j<2k$. Give the even indices to one arrangement and the odd indices to another, with weights $\binom{2k-1}{j}$ in each. Their difference on any polynomial of degree below $2k-1$ is zero by repeated finite differencing. At degree $2k-1$ the leading term survives. The corresponding forces are weights divided by $\sqrt{1-z_j^2}$. Reflection interchanges the arrangements, so both total forces agree. In fact their **entire sequences of modal energies** agree, since reflection changes only the signs of even modes. Exact signed measurement and energy measurement have different consequences.

Coincident forces with the same sum remain indistinguishable. End reactions have zero sine coupling at every mode.

### What can a stationary instrument miss throughout the motion?

Keep the release from rest. At any nonempty finite set of positions suppose the signed displacement is known continuously for $0\le t\le L/c$. Assume the instruments exert no force. Write their positions as fractions of the length. Let $d$ be the least common multiple of their reduced denominators, or infinity if any fraction is irrational.

**Every loading on at most $k$ interior points is distinguishable exactly when $d>2k$.** The count concerns distinct places with nonzero net force. The positive result allows signed forces. Even positive forces suffice for the ambiguity.

To see where the bound comes from, let $f$ be the difference of the initial shapes in units of horizontal length $L$, extended oddly about zero and periodically with period 2. At a fractional position $p$ put $a=ct/L$. The displacement difference is

$$\frac{f(p+a)+f(p-a)}2.$$

These traveling waves have the prescribed initial shape and zero initial velocity in the wave equation and satisfy both fixed supports. During the observation interval their arguments cover a full period together. A null trace is exactly odd symmetry about $p$. Since $f$ is already odd about zero, this is equivalent to invariance under translation by $2p$. An irrational position gives a dense set of periods, forcing the continuous odd shape to vanish. For rational positions the integer combinations of 2 and all the shifts $2p$ give precisely the multiples of $2/d$ by the greatest common divisor identity.

Any nonzero such piecewise linear shape must have a slope jump. Odd symmetry forbids a jump at every multiple of $1/d$. Translation through $2/d$ and reflection about zero repeat any other jump at $2d$ distinct sites per full period, exactly $d$ of them interior to the string. A difference of the proposed loadings has at most $2k$ interior jumps. This proves sufficiency. Conversely put unit forces at $(2j+1)/(2d)$ for $0\le j<d$, assigning the even indices to one loading and the odd indices to the other. Their difference has alternating loads. Its odd extension repeats the signed jumps every $2/d$. The translated shape minus the original is therefore affine, periodic and of mean zero, hence zero. Each loading uses at most $k$ sites when $d\le 2k$.

At the midpoint all changes of the redistribution $D$ at thirds disappear throughout the motion. At one third the second mode is visible. Together these positions have $d=6$. Either position alone can miss a difference between loadings of at most two forces. Together they distinguish every such loading. At three forces per loading even the combined record can agree. Place equal forces at marks 1, 5, 9 of twelve equal spans in one case and 3, 7, 11 in the other. Both have the same total. Both traces agree at both instruments for all time, including their rates wherever defined.

**How quickly does the distinction return near a node?** In the twelve-span example let each load be $F>0$ and one span have length $\ell=L/12$. The initial difference is zero at every even mark and alternates between $\pm F\ell/(2T)$ at the odd marks. These slopes give exactly the required jumps and fixed ends. Its greatest absolute slope is $F/(2T)$, a bound preserved by averaging the traveling waves. At distance $b\le\ell$ from the nearest even mark, the largest absolute displacement difference over time is therefore exactly $Fb/(2T)$, already attained at release. In particular the separation can be arbitrarily small at an instrument that does distinguish the loads. At an odd mark the difference crosses zero at $t=\ell/c$ with speed $cF/(2T)$. At an even mark the difference stays zero. These are differences between motions, so either string can be moving there.

The mode calculation gives the same criterion for visibility. Mode $n$ vanishes at every instrument precisely when each $np$ is integral. For finite $d$ these are the multiples of $d$. With displacement $u$ at any fractional position $p$ where $\sin(n\pi p)\ne0$, cosine orthogonality gives

$$A_n=\frac{2c}{L\sin(n\pi p)}\int_0^{L/c}u(pL,t)\cos(n\pi ct/L)\,dt.$$

The position can differ for every mode. Small sine factors magnify error. Finite precision, sensor loading, moving supports, damping and nonsimultaneous release still require separate evidence.

### What is measurable at the support that never moves?

Use the very same release and let $f(x)$ now denote the initial displacement in physical coordinates, extended oddly at the supports. Take the transverse force **of the string on** the left support as positive upwards. Its displacement, velocity and transmitted power vanish throughout. Its force during the first transit is

$$R(t)=T u_x(0,t)=\frac{T}{2}\big(f'(-ct)+f'(ct)\big)=T f'(ct),\qquad 0<t<L/c.$$

The derivative of the odd extension is even. Use one-sided limits at a change of slope. Every interior force $F_i$ present in the static loading gives a jump of $-F_i$ at $t_i=a_i/c$. Thus the signed jump gives the net load, and the fraction $t_i/(L/c)$ gives its fractional position. This needs a known transit duration and release instant. A quiet initial or final span makes the first and last observed changes unreliable substitutes for them. No upper bound on the number of distinct point loads enters the argument.

In fact for any absolutely continuous initial shape with fixed zero ends and release from rest, integration recovers the shape from the force almost everywhere,

$$f(x)=\frac{c}{T}\int_0^{x/c}R(t)\,dt,\qquad \int_0^{L/c} R(t)\,dt=0.$$

The integral vanishes because $f(L)=f(0)$. For readings $Y_j=R_j+b$ constant over unequal durations $\tau_j$ covering a full transit, put $w_j=\tau_j/\sum_i\tau_i$. The constant calibration offset is $b=\sum_j w_jY_j$. The fractional position of the boundary after span $j$ is $\sum_{i\le j}w_i$. A common change of time unit cancels throughout. Splitting any span preserves the weighted mean and adds a mark with net force zero. A single force $F$ at a third gives levels $2F/3,-F/3$ for fractions $1/3,2/3$. Averaging the entries equally would invent a bias of $F/6$.

When the force varies within an interval, the integral uses the whole variation. A varying error of zero mean can imitate a different shape. An omitted open interval also matters. A triangular change supported inside its corresponding span leaves the measured force elsewhere unchanged. Its slope jumps are signed loads with zero total.

On $s$ equal spans the value during the passage of span $j$ is exactly $\sum_r F_r C(r,s-1-j)/s$ from the static calculation. For the twelve-span loads above the first levels are $7F/4$ and $5F/4$. The observed jumps occur at 1, 5, 9 or at 3, 7, 11 in units of one span transit. Exchanging the arrangements preserves both interior records, the total applied force and the mean reaction. It changes the support record.

### What if the string is already moving?

Take the same ideal string with initial displacement $f$, initial transverse velocity $g$, transit time $\tau=L/c$ and impedance $Z=T/c$. At each end let $V$ be the support velocity and $R$ the force of the string on it, both positive upwards. Thus $R=T u_x$ at the left and $R=-T u_x$ at the right. The incoming wave at **either** end is $A=V+R/Z$. At a fixed support only the force term remains. At a free end only the velocity term remains.

For each fractional position $p$ use the arrivals from that very position,

$$X(p)=A_{\rm left}(p\tau),\qquad Y(p)=A_{\rm right}((1-p)\tau).$$

Since $(\partial_t\mp c\partial_x)(u_t\pm c u_x)=0$, the values are $g(pL)\pm c f'(pL)$ respectively. Hence

$$g(pL)=\frac{X(p)+Y(p)}2,\qquad f(pL)=f(0)+\frac{\tau}{2}\int_0^p\big(X(q)-Y(q)\big)\,dq.$$

The integral must reach the actual right height. Without a height reference a common translation remains free. For two unknown constant offsets in $X,Y$, the height condition fixes their difference. A common offset can still imitate uniform initial velocity. Identical prescribed support motions cancel across experiments with the same wave law. Load-dependent movements need their own records.

**One instrument with both ends fixed.** At the far end the outgoing wave is $-A$. It reaches the left one transit later. Thus the second left force at time $(2-p)\tau$ equals $-ZY(p)$, while the first at $p\tau$ equals $ZX(p)$. At equal fixed heights the mean force over the full return is zero. A constant additive bias is that full measured mean. The first transit alone can have genuine nonzero mean.

For example take $L=c=Z=1$ and $h(p)=p^2(1-p)^3$. Adding $(h,-h')$ to $(f,g)$ preserves the entire first left trace. At time $1+s$ the force difference is $2h'(1-s)=-6s^2+16s^3-10s^4$. Its integral and both endpoint values vanish. Inside the interval it changes sign at $3/5$. Reversing just the order of recorded intervals would miss the reversal **within** this one.

Run the [existing demonstration](demonstrators/dirichlet_greens_carry_and_schur_memory.py) or use its exact inverse. Rows give the end fraction and polynomial coefficients in ascending powers of the fraction elapsed since the start of that transit.

```python
from demonstrators.dirichlet_greens_carry_and_schur_memory import fixed_return

bias, spans = fixed_return([(1, (7,))], [(1, (7, 0, -6, 16, -10))],
                           transit=1, impedance=1)
assert bias == 7
assert spans == ((1, (0, 0, 1, -3, 3, -1), (0, -2, 9, -12, 5)),)
```

### Where does the return go when a support yields?

The outgoing wave is $B=V-R/Z$. Power into the support is $RV=Z(A^2-B^2)/4$. For an undriven mass, spring and damper with extension $y$ and $V=\dot y$,

$$M\dot V+(D+Z)V+Ky=ZA,\qquad RV=\frac{d}{dt}\frac{MV^2+Ky^2}{2}+DV^2.$$

The support can store energy and return it later. The initial extension and velocity matter. Given the motion, the first equation recovers the incoming wave. Given the returning wave alone, the motion instead obeys $M\dot V+(D-Z)V+Ky=-ZB$. If $M>0$ and the initial state is known, this linear equation has a unique solution on a finite transit, even when the inverse amplifies error. With only a damper, $B=(Z-D)A/(Z+D)$. At $D=Z$ **every** incident wave gives zero return. The support moves at $A/2$ and dissipates the full incident power. The earlier pulse and an empty string can now agree at the fixed left end forever. Measuring the far motion distinguishes them during the first transit.

For measured motion, `yielding_support` evaluates $R=M\dot V+DV+Ky$ over every span, retaining the extension across subdivisions. Pass the records from both ends to `launch_fields`. It reverses the right trace, aligns all cuts, integrates between them and checks the final height. The model assumes ideal calibrated observations and transverse motion at fixed longitudinal positions.

At a massless junction of any number of strings with common velocity $V$, impedances $Z_i$ and a damper $D$, force balance gives

$$V=\frac{\sum_i Z_i A_i}{D+\sum_i Z_i},\qquad B_i=2V-A_i,\qquad \sum_i Z_i(A_i^2-B_i^2)=4DV^2.$$

An incoming wave on just one branch has no return there when its impedance equals the damping plus the sum of the other impedances. All the other branches can then be active. Conversely $\sum_i Z_i A_i=0$ gives a stationary junction with every wave returned in opposite sign. A silent return, a stationary contact and zero dissipated power describe different conditions on the same motion.

### What changes while the returned power stays the same?

[Change the support on the same pulse](https://thecosmicpattern.github.io/TheCosmicPattern/#string). Write $H(s)=h(1-s)$ on the unit crossing. Then $A=2H'$ and $B=kA$, where $k=(Z-D)/(Z+D)$ may vary throughout the contact. Since $H$ vanishes at both ends, integration by parts gives the net support displacement

$$\Delta y=\int_0^1 (1+k)H'\,ds=-\int_0^1 H k'\,ds.$$

Thus a constant damper leaves no final shift for this pulse. For a piecewise smooth law add $-H(s_j)\Delta k_j$ at every interior jump. The same formula works in any increasing calibrated coordinate by changing variables in the integral. The effect depends on where the damping changes relative to the pulse.

Take $k=1/2-s$. The damping increases from $Z/3$ to $3Z$. Replacing $D$ by $Z^2/D$ reverses $k$. The returning and dissipated powers agree at **every instant** across these experiments, yet the shifts are $+\int H=1/60$ and $-1/60$. Indeed $A=6s^2-16s^3+10s^4$, and integrating $k^2A^2$ gives $1/495$ against $8/315$ for $A^2$. Each returns $7/88$ of the energy. At the match at $1/2$ the echo $B$ changes sign while the force $Z(A-B)/2$ on the moving end stays positive. At the incoming zero at $3/5$ both change sign. The fixed end registers $ZB$ one transit later.

**When does the echo suffice?** For known continuous $k$ and continuous incident waves, equality of echoes forces equality wherever $k\ne0$, hence on its closure. This is the entire crossing exactly when the zero set contains no interval. Otherwise choose any span $[a,b]$ inside a match. Add the derivative of $(s-a)^2(b-s)^2$ there and zero elsewhere to the incoming wave. This continuous change preserves the echo, the first left trace, both initial heights and the net support shift. It changes the initial velocity and the support motion inside the span. Disjoint interior spans give arbitrarily many independent changes.

Even an isolated match can make recovery unstable. Rescale such derivatives to unit peak on shrinking neighbourhoods of the match. Their echoes tend uniformly to zero. For square-integrable signals identified up to sets of measure zero the corresponding uniqueness condition is that the zero set have measure zero. On a positive-measure zero set use opposite, integral-balanced changes on disjoint portions. A shared height condition alone cannot remove them.

In the [exact implementation](demonstrators/dirichlet_greens_carry_and_schur_memory.py), `damper_contact` takes rows of end fraction, incoming polynomial and reflection polynomial. For rows of end fraction, echo and reflection, `incident_from_echo` divides the polynomials on each span. An isolated zero needs no missing sample filled in. A whole matched span returns `None` for that incoming polynomial. Additional observations and compatibility across spans still apply.

### What if the motion itself changes the damping?

Return to the junction of any number of strings. In scaled units suppose the dissipated power heats the material, damping equals its stored heat $D>0$, and there is no cooling. Then $\dot D=DV^2$. Write $S=\sum Z_i$, $d=D/S$ and use bars for means weighted by $Z_i/S$. Force balance and continuity give

$$\bar A=(1+d)V,\qquad \bar B=(1-d)V,\qquad \dot d=dV^2.$$

The support can now leave a match through its own motion. The complete signed echoes give an inverse even through that change. With known initial ratio $d_0$,

$$G(d(t))-G(d_0)=\int_0^t \bar B^2\,dt,\qquad G(d)=\log d-2d+d^2/2.$$

Indeed $G'(d)=(1-d)^2/d$, positive except at one point. Hence $G$ is strictly increasing from minus infinity to infinity. On attained continuous histories this gives $d$ uniquely. Where $d\ne1$ use $V=\bar B/(1-d)$. On a matched interval $\dot d=0$ forces $V=0$. At an isolated match use continuity. Now $A_i=2V-B_i$ on every branch. Thus a sustained match can conceal an arbitrary pulse under externally maintained damping, while this heating law excludes that motion. Individual branches may still be active with zero weighted sum.

**The velocity at the match is already in the rate of the echo.** At a known match $t_*$, continuity of $V$ suffices. The difference quotient of $(1-d)V$ gives

$$V(t_*)^3=-\dot{\bar B}(t_*).$$

With impedances $1,2,3$ the outgoing waves $1-t,1-t,-1-t$ have mean $-t$. At an initial match the support leaves with velocity $+1$. Negating all three waves gives the same heating and opposite motion. With a clock reading $r$, divide the observed slope by the local seconds per tick. A duration averaged over the interval can give the wrong speed.

**What if that slope also vanishes?** For elapsed time $u$ to the right of the match suppose $\bar B\sim b u^n$ with $b\ne0$ and $n\ge1$. Since $G(1+z)-G(1)\sim z^3/3$, integrating the squared wave gives $(d-1)^3\sim 3b^2u^{2n+1}/(2n+1)$. Dividing the signed wave by $1-d$ gives

$$V\sim a u^{(n-1)/3},\qquad a^3=-(2n+1)b/3.$$

Thus a velocity starting linearly at rest leaves its first trace in the **fourth** power of time. For $\bar B\sim-9u^4$ the initial acceleration is $3$. The function `match_departure` returns the exponent and the exact signed cube for polynomial waves at a supplied match. It combines the simultaneous waves before testing the vanishing order. A tick coefficient at order $n$ must be divided by the local seconds per tick raised to $n$. An identically zero mean on the supplied span leaves no departure there.

The distinction between balance and motion matters even at one end. For the positive pulse $H$ above, $\dot k=-2dV^2/(1+d)^2$. The net shift is strictly positive because $H$ is positive wherever the interior motion contributes. An initially matched support therefore develops an echo. No switch time was prescribed.

The function `heated_junction` integrates the squared **mean wave** with the actual clock, retaining the polynomial throughout each span. It encloses $d$ at the supplied cuts by rational bounds on the logarithm. After reducing the ratio to $1\le x\le2$, use $u=(x-1)/(x+1)$ and sum $2u^j/j$ for odd $j$ through 63. The remaining tail is between zero and $2u^{65}/(65(1-u^2))$. Keep the current bracket if a comparison is unresolved. A bracket alone cannot establish physical compatibility. In particular, a nonzero mean echo at an inferred match contradicts bounded continuous motion. Cooling, other constitutive laws, missing branches and uncertain initial heat require their own observations.

### Which initial heats permit the recorded motion?

On one branch compare $B=1/2-t$ with $B=|1/2-t|$ for $0\le t\le1$. Their powers agree throughout. Suppose the support is matched at $1/2$. The first wave gives velocity $+1$ there. The second would require a jump from $+1$ to $-1$. Even the entire heat history inferred from the integral agrees. Only the crossing admits a continuous motion **at this initial heat**.

The obstruction is internal to the incident. At a match the factor $1-d$ vanishes. With continuous velocity, both available slopes of the mean echo equal the same $-V^3$, even if nobody measures velocity. The cusp would require incompatible values at one contact.

More generally, take the undriven heating law with continuous, finitely piecewise $C^1$ outgoing waves on a compact interval. Allow arbitrary incoming waves consistent with the junction. Write $B=\bar B$ for the weighted mean and put

$$Q(t)=\int_0^t B(s)^2\,ds,\qquad C=G(1)-G(d_0).$$

Every real $C$ specifies exactly one positive initial ratio. The possible match times form the level set $J=\{t:Q(t)=C\}$. A continuous support velocity exists exactly when **$B$ vanishes on $J$ and the available one-sided physical slopes agree at each point of $J$**. An empty level imposes no restriction. On an interval of matching the slopes at both edges must therefore join zero. Simultaneous cancellation can sustain that interval while each branch is active.

Necessity follows from $B=(1-d)V$ and the cube law. For sufficiency take $G(d)=G(1)+Q-C$ and $V=B/(1-d)$ off $J$. Each nonzero one-sided slope $m$ at a match gives $V^3\to-m$ by the cubic expansion of $G$. For a zero slope, integrate the derivative of $B^3$ from the contact to get

$$|B(t)|^3\le 3\sup|\dot B|\,|Q(t)-C|.$$

The supremum on that shrinking side tends to zero, even for a wave flat to every order. Since $|1-d|^3\sim3|Q-C|$, the velocity tends to zero. Thus all the limits join continuously. Off the level, differentiation gives $\dot d=dV^2$. Continuity extends this equation to its edges by integration, and it holds on any interior with $V=0$. Taking $A_i=2V-B_i$ realizes the whole junction.

For the crossing above $C=1/24$. Without knowledge of a match, every $C$ outside the range of $Q$ also works for either wave. Other measurements can restrict this freedom. The function `thermal_match` tests a proposed tick exactly on rational polynomial spans. It returns $C$ and the signed cube of velocity, or `None` for an impossible match. A tick in a quiet interval requires checking even its distant edges. Divide each slope by the seconds per tick on its own side.

### What if the recording reference moves?

Three synchronized records read **2, 2, 0**. The first two are incoming, the last outgoing. No branch has a complete record. Even if their common reference drifts arbitrarily, the signed force divided by total impedance is **1** for impedances **1, 2, 3**. Removing the observed zero destroys that conclusion.

Here the recording reference participates through a common additive offset $b(t)$, with no mechanical load. Write $f_i=(A_i-B_i)/2$ for force divided by branch impedance. Continuity, the observations and force balance are simultaneous conditions

$$X_i=A_i+b=M+f_i,\qquad Y_i=B_i+b=M-f_i,\qquad M=V+b,\qquad F=\frac{\sum_i Z_i f_i}{S}=dV.$$

In the example **every** $M$ permits $(f_1,f_2,f_3)=(2-M,2-M,M)$. The unobservable displacement $(-h,-h,h)$ has zero weighted sum. Every individual force varies. Exchanging the last two impedances leaves their total intact but changes $F$ to $(8-2M)/6$.

For any number of branches the full freedom is short to describe.

* Every complete branch requires the same $M=(X_i+Y_i)/2$. Disagreement excludes the record.
* A single reading $u_i$ requires $f_i=\sigma_i(u_i-M)$, with sign $+1$ for incoming and $-1$ for outgoing. An entirely unobserved branch leaves its force free.
* With exactly one reading per branch, the reference disappears from $F$ precisely when $\sum_i \sigma_i Z_i=0$. With independent offsets for different sets of readings, each free offset must cancel in its own set. A complete branch fixes the recorded midpoint in its set.

The general principle needs no favored reference. Within the admissible configurations compatible with a record, a linear quantity is common exactly when it vanishes on every **difference** of those configurations. Additional contacts can shrink this set of differences. The [shared reference proof](https://github.com/TheCosmicPattern/exact-residuals/blob/main/docs/PROOFS_AND_PLAYBOOKS.md) treats arbitrary contexts. Here each instant can have its own shift.

**What remains of the motion?** Under the heating law, $(d^2)'=2d^2V^2=2F^2$. Thus on each history

$$d(t)^2=d_0^2+2\int_0^t F(s)^2\,ds,\qquad V=F/d,\qquad b=M-V,\qquad A_i=V+f_i,\quad B_i=V-f_i.$$

For freely supplied waves these are all the solutions. Substitution verifies every balance and every available reading, for each $d_0>0$ and each admissible choice of the free functions. Require the stated regularity of the motion across joins. Previously specified returns or a loaded instrument impose their own conditions. The freedom in $M$ can survive even knowledge of the entire support motion.

For $F=1$ throughout time $T>0$, a measured displacement $L$ requires $L=\sqrt{d_0^2+2T}-d_0$, hence $d_0=T/L-L/2$ for $0<L<\sqrt{2T}$. More generally the displacement is strictly decreasing in $d_0$ for a nonnegative force positive on a set of positive duration. Reversals can cancel that sensitivity. At a match the true mean echo vanishes and the signed force still equals the velocity in these units.

In `relative_forces` an absent channel is `None`. The polynomial `(0,)` is an observation. With the same impedances take $X_1=X_2=9+r-3r^2$, $Y_3=7-r-3r^2$ and seconds per tick $1/2+r$ on $[0,1]$. Then $F=1+r$. The common curvature drops out, while the clock variation remains. `relative_heat` integrates the increase in $d^2$ exactly as $r+2r^2+5r^3/3+r^4/2$. It leaves a span with unresolved force for further evidence.

#### Can the returning waves fix a moving reference?

At a fixed far end the return along branch $i$ between contacts $t,u$ requires $A_i(u)=-B_i(t)$, equivalently

$$f_i(t)-f_i(u)=V(t)+V(u).$$

Thus no additional sensor is needed for this relation. When exactly one channel on the branch is present at each contact, denote its reading by $w$ and its sign by $\sigma$ as above. The two recording levels satisfy

$$M_u=\sigma_u\sigma_t M_t+w_u-\sigma_u\sigma_t w_t+\sigma_u(V_t+V_u).$$

Compare **all** these equalities on shared contacts, in either direction. Around any closed route the condition is $M=eM+c$ with $e=\pm1$. For $e=1$ a nonzero $c$ excludes the entire candidate. For $e=-1$ the required level is $c/2$. All such requirements must agree after transport to a common contact. When there is no pin, a connected component with only compatible positive cycles retains one free level. Indeed extension along any path is unique for a chosen level and the closed routes are exactly the path independence conditions. Include any local restrictions from force balance.

Consider four equal impedances. At one contact $(d,V)=(2,1)$ and at the other $(3,1/4)$. Take normalized forces 2 on every branch at the first and $3/4$ at the second. Every return then requires the same difference $5/4$. With one recorded channel per branch, take these simultaneous observations

| Contact | Branch 1 | Branch 2 | Branch 3 | Branch 4 |
|---|---|---|---|---|
| First | incoming 7 | incoming 7 | outgoing 3 | outgoing 3 |
| Return | incoming 35/4 | outgoing 29/4 | incoming 35/4 | outgoing 29/4 |

Each contact alone permits every level. Branch 1 requires $M_u-M_t=3$ and branch 2 requires $M_u+M_t=13$. The other branches agree. Only **5 and 8** coexist. Recording the original directions again instead, at the same physical values, leaves a common shift free. Changing the first incoming readings to 8 and 6 preserves every local weighted mean, yet the return on branch 1 now conflicts with branch 4.

Even the assumed heat can be exposed to the other contacts. For a common round trip the weighted return requires $F_t-F_u=V_t+V_u$. Given the force history, put $E_j=2\int_0^j F^2$ in elapsed time. With $z=d_0^2$ the right side is

$$F_t/\sqrt{z+E_t}+F_u/\sqrt{z+E_u}.$$

For positive forces the expression decreases strictly. In the example $E_t=0,E_u=5$ require $z=4$. Such a first transit exists. Take a force linear in elapsed time from 2 to $3/4$ over duration $120/97$ on every branch. Its integrated square is $5/2$. The first return agrees on every branch. Subsequent returns constrain later motion separately.

**A reversal still permits at most one initial heat.** Put $x=d_t$, $y=d_u$. The intervening motion fixes $y^2-x^2=E_u-E_t\ge0$. For $F_t\ne0$ the common return is equivalent to

$$r=\frac{F_u}{F_t}=\frac{(x-1)y}{x(y+1)},\qquad \frac1{1-r}=\frac{x(y+1)}{x+y}.$$

Along that whole family $dy/dx=x/y$. The derivative of the last expression is

$$\frac{y^3+x^3+(y^2-x^2)}{y(x+y)^2}>0.$$

Thus the signed ratio increases strictly through a zero at matching. Its range for $z>0$ is the open interval from its limit at $z=0$ to 1. For $E_t>0$ substitute $x=\sqrt{E_t},y=\sqrt{E_u}$ at the lower limit. For $E_t=0<E_u$ the limit is $-\infty$. For $E_t=E_u=0$ it is $-1$. These are conditions on the return equation. With continuous nonzero force at a contact, zero integrated square across a positive duration is itself excluded.

If $F_t=0$ the equation requires $F_u=0$ and leaves every initial heat possible **at this comparison**. In contrast, if only $F_u=0$, the return fixes $x=1$ and $z=1-E_t$ whenever positive. The two zeros have different implications because the same heat and wave histories must coexist.

For example $F_t=1$, $F_u=-1/2$, $E_t=0$, $E_u=3/4$ require $x=1/2,y=1$. A linear force over $3/2$ time units has exactly this integral. The [calculation](demonstrators/dirichlet_greens_carry_and_schur_memory.py) `initial_heat_square` encloses $z$ with rational bounds. It checks the sign before squaring. The complete branch equations remain necessary even at the unique candidate.

**Which speeds need to be measured?** With known positive damping ratio $d_t$, force balance already requires $V_t=\sum_i Z_i f_{ti}/(d_t\sum_i Z_i)$. Substitute that expression for each unread speed in the return equation $f_{ti}-f_{ui}=V_t+V_u$. Every admissible force assignment determines its speed by the same formula, so the substitution preserves the whole family. In the four equal branches above the two incoming and two outgoing records cancel the unknown level in the weighted mean at each contact. Both speeds are fixed even before the returns fix the two recording levels.

With one branch the return can determine information missing at the later contact itself. Incoming 5 and outgoing 1 at the first contact give force 2 and, at ratio 2, speed 1. Leave both later channels unread with ratio 3. The return requires $2-f=1+f/3$, hence $f=3/4$ and speed $1/4$. Every later recording level is still possible. Without the return, every later force is possible too. The function `reference_levels` accepts an unread speed or a specified value, including zero. A specified zero conflicts with this return. These statements concern the named contacts in the model. Thermal evolution and propagation between them require their own evidence.

### When do unequal rates leave the same heat?

Let $A=\bar A$ and $P(d)=\log d+d^2/2+2d$. Then $\dot P=A^2$. With common positive initial heat, equal final heat is equivalent to equal integrated squares of the incoming means. The same holds for outgoing means by $G$. For $a(t)=t^2(1-t)$ and its reversal on $[0,1]$ the incoming integrals of squares at halfway are $29/13440$ and $99/13440$. Both finish at $1/105$, with zero velocity.

**The first support travels farther for every common positive initial heat.** Compare the motions at equal fractions $p$ of total incoming impulse. For the first pulse $p(t)=12\int_0^t a=4t^3-3t^4$. Write $g(p)=a(t(p))$. For the reversed pulse the amplitude there is $g(1-p)$. Up to halfway in impulse, $g(p)<g(1-p)$ in the interior.

Indeed $p(2/3)=16/27>1/2$ at the peak. For equal heights on opposite slopes, write $t=xs<s$ with $0<x<1$. Equality of heights requires $s=(1+x)/(1+x+x^2)$. Then

$$p(t)+p(s)-1=\frac{x^3(4x^2+7x+4)}{(1+x+x^2)^4}>0.$$

So $1-p(t)$ lies strictly between the two equal heights in impulse coordinates. Now the rate of accumulated square per unit $p$ is $g(p)/12$. Its deficit against the reversal grows up to halfway and shrinks to zero only at the end. Since $P$ increases strictly, the first support stays cooler at every interior **equal impulse**. Its displacement rate $1/[12(1+d)]$ per unit impulse is therefore larger throughout. This comparison required neither a fitted clock nor a common instantaneous temperature.

The [numerical bound for the original unit match](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/START_HERE.md#can-a-later-return-reveal-the-direction) puts the difference above three millionths of a length unit. Independent absolute errors at most $1.5$ millionths on each displacement would still separate those motions. An arbitrary offset shared by both displacements cancels. A sensor that changes the forces requires a new balance.

### What can move inside a gap in the signed record?

Suppose the heat and every branch power are observed continuously. During one gap only the **integrals** of the signed waves survive. Can the support move in different directions and rejoin at the same position with all those records intact?

Let $p$ be positive inside a unit interval, zero at its ends, with $\int p^2=\log 2$. For instance take $p(s)=\sqrt{630\log 2}\,s^2(1-s)^2$. Stretch this same pulse to durations $4,9,1$ and multiply its velocity by $1/2,-1/3,1$ respectively. Each pulse doubles $d$ because its squared velocity has the same integral. Their contributions to displacement are proportional to $2,-3,1$. Their contributions to $\int dV\,dt$ are proportional to **$2,-6,4$**, since each enters at twice the preceding heat. Both sums vanish.

Consequently every branch can have $A_i=(1+d)V$ and $B_i=(1-d)V$ with zero signed integrals. Reversing the motion keeps the heat and every power identical at every instant. The support histories rejoin at the same position, heat and velocity. Displacement at the first internal cut distinguishes them. The signs can vary independently across repeated gaps with freely supplied incident waves.

**Put the motion back on finite strings.** Let the gap be shorter than the shortest transit. Use the junction as the left end of each string and take $X_i(p)=A_i(p\tau_i)$, extended by silence, with $Y_i=0$. The initial velocity is $X_i/2$. The initial shape has equal end heights because the integral of $A_i$ vanishes. The strings still hold the outgoing waves after the support rejoins. The force at the distant fixed end at $t+\tau_i$ is $Z_iB_i(t)$. Reflection there gives $A_i(t+2\tau_i)=-B_i(t)$ back at the junction. Subsequent arrivals therefore have to respect the actual travel times.

**Any finite order.** Choose $r>1$, normalize $\int p^2=\log r$ and take the coefficients in increasing powers of

$$P(z)=\prod_{j=0}^m(z-r^j)=\sum_i c_i z^i.$$

Give pulse $i$ duration $c_i^2$ and velocity $p(s)/c_i$ in its local fraction $s$. All coefficients are nonzero. Inside this pulse $d=d_0 r^i E(s)$ with $E(s)=\exp(\int_0^s p^2)$. Hence

$$\int d(t)^j V(t)\,dt=d_0^j P(r^j)\int_0^1 E(s)^j p(s)\,ds.$$

The integrals vanish through order $m$. The next is strictly positive. For $m\ge1$ this includes both wave integrals. Within this repeated pulse construction the $m+1$ distinct roots require at least $m+2$ pulses. A common rescaling of the coefficients fits any positive gap length, with larger peak speeds for shorter gaps. A speed limit would need a separate check. `thermal_gap` returns the exact factors for rational $r$.

Even retaining **every** order has a precise meaning here. For continuous motion with positive heat, polynomials are dense in continuous functions on the attained heat interval. If two motions share $d(t)$ and all these integrals, their velocity difference integrates to zero against every continuous function of $d$. That difference itself is such a function. Repeated heat values force both velocities to vanish between and at those times by $\dot d=dV^2$. Thus the continuous difference is constant on each level and factors continuously through the compact interval's heat map. Its squared integral vanishes, so the velocities agree everywhere. This last inference depends on what sustains the quiet interval. With cooling that holds $d$ constant, all orders reduce to multiples of displacement.

### Which rates belong to the interval?

For tick coordinate $r$ and calibrated seconds per tick $w(r)>0$, elapsed time and force integral are $\int w\,dr$ and $\int Rw\,dr$. On $[0,1]$ the reading $R=r$ has time mean $1/2$ under $w=1$ and $7/12$ under $w=1/2+r$. Both durations equal one. Use actual elapsed time for the arrival correspondence. If the record is displacement by tick, $V=(dy/dr)/w$. The function `elapsed_record` integrates the polynomial products. Strictly positive rate supplies a regular invertible clock; for an increasing clock alone, nonnegative polynomial density that is not identically zero on any span suffices (`regular=False`). Indeed, every nonempty interval then has positive integral. Interior roots of odd multiplicity would change the sign: the finite signed remainder chains of the successively reduced polynomials count those roots by the alternating sum of their distinct-root counts (each root of multiplicity $m$ contributes $1-1+\cdots+(-1)^{m-1}$). Endpoint roots are accounted for separately. With no odd interior roots, one nonzero interior value determines the sign everywhere. For $w=(1-2r)^2$, the clock is strictly increasing although $w(1/2)=0$; the elapsed time is $1/3$ and the time mean of $r$ is $1/2$. Recovering a finite continuous velocity at that occurrence additionally requires $dy/dr$ to vanish at least to the order of the zero of $w$. An unread calibration or an entire span of zero elapsed time is not an isolated stall.

Even spatially varying propagation admits an exact extension. In $\rho(x)u_{tt}=(T(x)u_x)_x$ suppose $T,\rho$ are positive and static and $Z=\sqrt{T\rho}$ is constant. In travel time $s(x)=\int_0^x\sqrt{\rho/T}\,dx$, the force is $Z u_s$ and $u_{tt}=u_{ss}$. Use $p=s(x)/s(L)$ above. A location in travel time still needs the speed profile for its spatial address. If $Z$ varies smoothly an additional $(\partial_s\log Z)u_s$ enters the equation. At jumps the interface laws matter. None of these clock changes alone describes a dispersive string or a measured instrument.

### Which conditions are actually shared?

A constitutive law can change the existence of a common physical realization before any reading is made. In [the thermal contact scene](PRESENTATION/PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md#which-occurrences-share-the-full-record), independently unknown conductances and one shared unknown conductance are different laws. At equal positive entropy rates, sharing conductance requires equal absolute log-temperature differences; hence a triangle is impossible. With a common conductance of 2 on the first two sides, levels 4, 2, 1 and unit rates require 4/9 on the remaining side. With arbitrarily many equal-rate groups the exact linear criterion in the logarithmic coordinates retains every feasible sign and group length. The shared material condition, not the word "same", supplies the thermal law. Likewise, [the fluid reflection relation](https://github.com/TheCosmicPattern/navier-stokes/blob/main/docs/analysis/trajectory_return.md#which-actual-fourier-phases-admit-one-reflection) allows every occupied mode to reach its individual least cost, yet a common spatial centre realizes those costs together only if the phases satisfy every actual integer frequency relation. Identical all-time energy and helicity can describe shears with different common-centre costs. In both scenes, whether a condition participates independently or is genuinely shared changes the admissible realization itself, before any question of observation precision.

## 5. Scene balance in Proposition 5.2

For $\lambda>0$ and $I(a)=a-1-\log a$ on $a>0$, subtracting gives $I((1+\lambda)a)-I(a)=\lambda a-\log(1+\lambda)$. Thus $a_*=\log(1+\lambda)/\lambda$ is the unique crossing. It lies strictly between $1/(1+\lambda)$ and 1 by integrating $1/t$. On this interval one rate rises and the other falls, so the lesser rate has its unique maximum there at the crossing. On the unrestricted positive axis both rates diverge as $a$ tends to zero. The interval is part of the maximization claim.

## Witnesses

The [digit checks](org_constellation/ascii-hamming-silicon/verify_ascii_hamming_silicon.py) include the inverse on 4,096 words. For §4 the [recovery tests](tests/test_recovery.py) exercise the exact polynomial model. The cross-field identifications require separate proofs.

### Verification Questions

<details>
<summary>Does keeping every translated count modulo five and two also keep the full translated exclusion sets?</summary>

No. Replace 3 and 6 by 8 and 1, retaining 9. Both residues modulo five persist. The odd and even assignments exchange, so the totals by parity persist too. Yet digit 3 is excluded at start zero in just one of these arrangements. Keeping which parity belongs to each residue fixes all ten occupancies by the Chinese remainder theorem.
</details>

<details>
<summary>Can a zero syndrome distinguish a punctual window from every delayed window?</summary>

All eight lanes arriving one tick late and all arriving on time have zero syndrome. The affected masks distinguish these windows. All eight arriving one tick early leave the late mask unchanged. The [signed arrival tests](tests/test_recovery.py) keep the next tick on each lane as an independent check.
</details>

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: **[Overview](README.md)** · **[Demonstrators](demonstrators/README.md)** · **[Master Index](ALPHABET_DOSSIER_INDEX.md)** · **[Bit-by-Bit Guide](BIT_BY_BIT_GUIDE.md)** · **[Continuum Pillars](CONCEPTS/GENERAL_CONTINUATION_SYMBOLS_SPACES_AND_RESIDUALS_DOSSIER.md)**
<!-- COSMIC-NAV-BOTTOM -->
