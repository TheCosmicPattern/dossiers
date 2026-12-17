# Residual transport between decimal gaps, parity checks and the eight fields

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

## 4. Transfer obligations in the residual-transport draft

The earlier scratchpad reported the following comparisons. Each requires its own hypotheses and witness. Lemma 2.1 (Hankel-PSD ⟺ real/positive atoms), Lemma 2.2 (the exact
inverse-congruence bridge `H_N(a)=Σ d(k)k⁻² D_k H_N(b) D_k`, confirmed with rational arithmetic),
Theorem 3.1 (conjugate-pair inertia ±2|w|), Section 6 Gram det `1−|a|²−|b|²−|c|²+2Re(abc)`, Section 6
Hamming pin `s_a+s_b=(a+b)p`, Prop 4.1 (Schur site-cut inertia, under the paper's negative-counting
convention `N(a)=#{λ>a}`), Prop 4.2 (positive-source backward-heat countermodel at `τ=−log q`).

For the Hankel statement retain distinct nonzero-weight atoms, the size needed for interpolation and the difference between positivity of weights and positivity of locations. The unit mass at $-1$ has positive semidefinite unshifted Hankel matrices. For the conjugate pair specify whether inertia or eigenvalues are compared. Congruence preserves sign counts and can change magnitudes. The Hamming pin, three-vector Gram test and Collatz cylinder require separate pullbacks. Theorem 2.3(1) is conditional and the stated finite-order failures in 2.3(2) concern explicit tiles. Section 7 leaves the general RH transfer open.

## 5. Scene balance in Proposition 5.2

For $\lambda>0$ and $I(a)=a-1-\log a$ on $a>0$, subtracting gives $I((1+\lambda)a)-I(a)=\lambda a-\log(1+\lambda)$. Thus $a_*=\log(1+\lambda)/\lambda$ is the unique crossing. It lies strictly between $1/(1+\lambda)$ and 1 by integrating $1/t$. On this interval one rate rises and the other falls, so the lesser rate has its unique maximum there at the crossing. On the unrestricted positive axis both rates diverge as $a$ tends to zero. The interval is part of the maximization claim.

## Witnesses

The [executable checks](org_constellation/ascii-hamming-silicon/verify_ascii_hamming_silicon.py) test the finite digit and code constructions in §§1–3, including the inverse on 4,096 words. The transfer questions in §4 require separate proofs.

### Verification Questions

<details>
<summary>Does keeping every translated count modulo five and two also keep the full translated exclusion sets?</summary>

No. Replace 3 and 6 by 8 and 1, retaining 9. Both residues modulo five persist. The odd and even assignments exchange, so the totals by parity persist too. Yet digit 3 is excluded at start zero in just one of these arrangements. Keeping which parity belongs to each residue fixes all ten occupancies by the Chinese remainder theorem.
</details>

<details>
<summary>Can a zero syndrome distinguish a punctual window from every delayed window?</summary>

All eight lanes arriving one tick late and all arriving on time have zero syndrome. The affected masks distinguish these windows. All eight arriving one tick early leave the late mask unchanged. The [signed arrival tests](tests/test_recovery.py) keep the next tick on each lane as an independent check.
</details>
