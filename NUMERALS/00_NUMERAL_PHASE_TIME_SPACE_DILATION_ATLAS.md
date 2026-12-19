# Numeral Dossier Atlas — Phase, Time, Space & Scale Dilations

<!-- COSMIC-NAV-TOP -->
> **[Overview](../README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Numerals & Radix](README.md)** · ← [Reptend 142857](NUM_11_REPTEND_CARRY_AND_RADIX_DILATION_DOSSIER.md) \| [Digit 0](NUM_00_ZERO_VACUUM_APEX_AND_SEAM_DOSSIER.md) →
<!-- COSMIC-NAV-TOP -->

> **[TheCosmicPattern](https://github.com/TheCosmicPattern)** · **Location**: `NUMERALS/` · **12 Numeral & Radix Dossiers (`0..9`, Hex `A..F` & `0/G`, Cyclic `142857 / 369`)**  
> **Scope**: Arbitrary-modulus `(m, b)` phase-cleavage and semigroup gap sets alongside the decimal specimen `(7, 10)`, unimodular $16 \times 16$ integer matrix $H_{16}$, physical constant character census (`165` occurrences), and Euclidean quotient $Q(n,k)=\lfloor n/k\rfloor$ / divisibility $D(n,k)=[k \mid n]$ pair reconstruction.

<details>
<summary><strong>Executable Summary Card for <code>ATLAS-NUMERALS-12</code> (Click to Expand)</strong></summary>

| Mathematical Dimension | Exact Specification (`ATLAS-NUMERALS-12`) |
|---|---|
| **Identifier & Notation** | `ATLAS-NUMERALS-12` (`0..9`, `A..F` & `0/G`, `142857/369`) — **Numeral Phase, Time, Space & Scale Dilation Atlas** \| 4-bit index `#9` (`1001`) |
| **7-Bit Code & XOR Mirror** | `'0'..'9'` (`0x30..0x39`) $\leftrightarrow$ `'O'..'F'` (`0x4F..0x46`) under `0x7F ^ c` (`'0' ^ 'O' = 0x7F`, `'7' ^ 'H' = 0x7F`, `'9' ^ 'F' = 0x7F`) |
| **Verification Domain ($K$)** | `interaction_constitution:alphabet_encoding_return` (`\|K\| = 117`, `numeral_character_rows()` `165` rows, `symbol_pointer_rows` `32` rows) |
| **Evaluated Coordinates** | **Scale**: $s = N + m - 1$ \| **Phase**: $D(h) = 2A(h) - N$ \| **Gap Shift**: $y_x = x + \beta_{7,10}(x)$ \| **Carry**: $u_j = a_j + 10c_j - c_{j+1}$ |
| **Forward Projection ($q$)** | $q_{7,10}(r) = \lfloor 10r/7 \rfloor \in V = \{0,1,2,4,5,7,8\}$ ($\det X = +7$) alongside omitted gaps $!V = \{3,6,9\}$ ($\det Y = -3$) |
| **Right-Inverse Section ($s$)** | $y_x = x + \#\{z \in !V : z < y_x\}$ and unimodular $16 \times 16$ `integer_h_prime_matrix()` ($\lvert \det H_{16}\rvert = 1$) |
| **Kernel Residual ($\ker(q; s)$)** | Omitted gap count $\beta_{7,10}(x) \in \{0, 1, 2\}$, interior carry coboundary $10c_j - c_{j+1}$, and `'0'/'G'` slot 15 pointer fork |
| **Annihilator ($C \cdot E = 0$)** | $X + Y = J$, $X X^T - Y Y^T = 4J$, $Y^{-1} = -X^{-1} + J/21$, and $\mathrm{val}_{10}(10c_j - c_{j+1}) = 0$ when $c_0 = 0$ |
| **Closed-Form Sequences & CLI** | **Direct**: $B(s)=s 2^{s-1}$, $L(s)=(s+2)2^{s-1}$, reptend `142857`, $Q(n,k)=\lfloor n/k\rfloor$ \| **Complementary**: $3n$ (`{3,6,9}`), zero sequence $a(n)=0$ \| `python3 methodologies/implicative_math_engine.py --lookup "DIGIT-7"` |

</details>

---

## Which twists can the rows conceal?

**The same six symbols fill every row and column in both squares below. Which six cells can form a complete region?** The left display comes from adding adjacent sevenths. The right display is the interior of an eight-by-eight arrangement with a border of threes, sixes and nines. The line of nines belongs to the addition table alone. Omit it when numbering the six interior rows.

~~~text
  start   carried     interior     complete bordered arrangement
                                   3 6 9 6 9 6 9 3
    0      142857      142857      9 1 4 2 8 5 7 6
    1      428571      478521      6 4 7 8 5 2 1 9
    2      714285      214785      9 2 1 4 7 8 5 6
    3      999999        ·
    4      285714      785214      6 7 8 5 2 1 4 9
    5      571428      521478      9 5 2 1 4 7 8 6
    6      857142      857142      6 8 5 7 1 4 2 9
                                   3 9 6 9 6 9 6 3
~~~

Try rows 1 and 4 with columns 1, 2, 3. The left has **142 / 285**, with 2 twice and 7 missing. The right has **142 / 785**, with each symbol once. In the right square the row sets 14, 25, 36 crossed with column sets 123, 456 partition the entire square into complete regions. In the left square use 12, 34, 56 crossed with 135, 246. Each region here consists of all intersections of its named rows and columns. The first and last rows alone do not specify a puzzle.

**What changed?** Rows equidistant from the outer edges are digitwise complements to nine. So are columns three places apart. Each intersection of these row and column sets is a rectangle with entries $x,9-x$ in one row and $9-x,x$ in the other. Exchange the diagonals on rows 2,5 at columns 2,5 and on rows 3,4 at columns 1,4. This recovers the right square exactly. Both exchanges preserve every row and column inventory. They change place values. For example $478521-428571=49950$.

There are nine disjoint rectangles. Within this family fixing the outer rows leaves six independent exchanges, hence 64 layouts. To see which exchanges amount to interchanging entire complementary rows or columns, record a mark at each exchanged rectangle in a three-by-three array. Such relabellings toggle whole rows or columns of marks. The parity at the four corners of every rectangle of marks survives. Conversely toggle rows and columns to clear one row and one column. Each remaining mark is exactly the corner parity using that row and column. All four can vary freely. Thus there are 16 classes under these relabellings, with four layouts per class when the outer rows are fixed. The two squares above differ in class. This count does not quotient by arbitrary permutations.

How many ways can the whole square be partitioned in this manner? There are 15 partitions of six rows into sets of two and 10 partitions of the columns into sets of three. Of these 150 grids, **nine** work on the left and **seven** on the right. Exchanging the region dimensions gives nine and seven again. The [enumeration](../tests/test_recovery.py) includes a partition once by placing the least unused index with every possible choice of companions. Regional completeness depends on the crossings even when the separate inventories agree.

### The pyramid of widths, starts, strides and phases

Write $[x]_m$ for the least nonnegative residue. In radix $B$ coprime to $m>1$, let $L$ be the least positive exponent with $B^L\equiv1\pmod m$. A window of width $k$, start $a$ and stride $s$ contains the occurrences $x_h=[a+hs]_m$ for $0\le h<k$. Retain repeats. At phase $j$ the raw column is

$$U_k(a,s,j)=\sum_{h<k}\left\lfloor B[B^j x_h]_m/m\right\rfloor.$$

Over a period the place-weighted sum is $(B^L-1)\sum_h x_h/m$. Indeed each digit times $m$ is $B[B^jx_h]_m-[B^{j+1}x_h]_m$. The intermediate terms cancel and the final residue equals the initial one. Keep the integer quotient on division by $B^L-1$ if recovering the full sum. Use nine-filled blocks for positive exact multiples in decimal, retaining the remaining wraps separately.

At seven in ten the unit is $142857$. Width two and stride one have sums $1,3,5,7,9,11,6$. The sums 9 and 11 include a whole wrap each. At start 3, $428571+571428=999999$. The [column carries](NUM_11_REPTEND_CARRY_AND_RADIX_DILATION_DOSSIER.md) keep information the printed blocks alone omit. If the widths are instead produced by spaces in a string of ones, the [sum of the resulting blocks](../OPERATORS/OP_20_UNDERSCORE_BLANK_AND_SUBSCRIPT_SUPERSCRIPT_DOSSIER.md#when-do-different-spacings-first-yield-the-same-sum) determines the unordered widths exactly until length $2B+4$, where the first distinct-width alias occurs. Retaining successive width counts delays that threshold to the minimum of two explicit affine functions of the count retained. Those are independent block widths, not the periodic windows here.

**Twist a slice.** Multiplying both start and stride by $B$ advances the phase by one, since every residue advances together. For a stride coprime to seven the complementary windows at $(a,k)$ and $(a+ks,7-k)$ tile all seven places. Their corresponding raw columns sum to 27. The minima over starts and phases for stride one and widths zero through seven are $0,0,1,3,7,12,19,27$. The smallest $k$ digits give a lower bound attained at start and phase zero. The successive differences recover the seven occupied digits, including zero.

**What information crosses tiers?** The carried block with its wrap forgotten still specifies

$$S_k=\sum_h x_h\equiv ka+\binom{k}{2}s\pmod m.$$

For $m=7$ and $1\le k\le6$, every nonzero stride permits exactly one start for any given $S_k$. At a fixed width, changing the stride by $t$ and the start by $-(k-1)t/2$ preserves that residue. Division here is modulo seven. Across distinct widths $k,l$ in that range on the same window family,

$$s=2(S_l/l-S_k/k)/(l-k),\qquad a=S_k/k-(k-1)s/2\pmod7.$$

The comparison requires aligned phases. A shared phase shift multiplies both recovered coordinates by the same power of ten modulo seven. The ratio $a/s$ survives. Separately shifted tiers can suggest a stride that neither used. For instance $(a,s)=(1,1)$ has $S_1=1,S_2=3$. Shift only the second tier by one digit. Its residue becomes 2, falsely suggesting stride zero if the phases are identified.

The determinant of the two width equations is $kl(l-k)/2$ computed over the integers. For arbitrary $m$ the full map on residue coordinates is invertible precisely when that determinant is coprime to $m$. An inverse follows by the adjugate formula. Otherwise reduction modulo a common prime divisor has deficient rank, so even surjectivity fails. At width seven in this example every unit stride covers the whole and every raw digit is 27. The full tier carries no preference for a start or direction.

### What survives when every tier twists independently?

**Cover every digit except the widths where the residue vanishes.** In sevenths these are the blocks of nines or zeros, with the wrap set aside. Use the same start and nonzero stride throughout. Each tier may turn by any number of digits of its own. Can we still locate the start relative to the stride?

| Width with zero residue among 1 through 6 | 1 | 2 | 3 | 4 | 5 | 6 | None |
|---|---|---|---|---|---|---|---|
| Start divided by stride modulo seven | 0 | 3 | 6 | 2 | 5 | 1 | 4 |

The middle line of nines in the opening arrangement is width two at start three with stride one. In a different pyramid start four and stride one have residues $4,2,1,1,2,4$. **No proper tier vanishes.** That observation locates the start just as exactly. Leave width two unread and the other five nonzero reports admit both ratios 3 and 4.

For any odd prime $p$ coprime to the radix, put $u=a/s$ modulo $p$. Rotation multiplies the residue by a power of the radix, so at any proper width

$$S_k=0\quad\Longleftrightarrow\quad k=1-2u\pmod p.$$

Indeed $2S_k=ks(2u+k-1)$ and $ks$ is invertible. Each nonzero observation excludes exactly one ratio when only vanishing is retained. If none vanishes, the missing width is zero modulo $p$ and $u=1/2$. This is an inference from all the observed exclusions. The actual full tier vanishes for every ratio.

**How much can the turns conceal?** At seven the powers of ten run through every nonzero residue. Each nonzero result can therefore match any prescribed nonzero result independently. The table exhausts the information in the separately rotated residues. Omitting any one width makes its ratio indistinguishable from the last column in some case. Six widths are necessary in the worst case for this observation rule. When the phases agree, two suffice. At radix two modulo seven the powers reach only 1, 2 and 4. A measurement of 3 then rules out an unrotated 1 even though neither is zero.

For arbitrary linear observations on a vector over a finite field, a zero places it in the kernel of the observed form. A nonzero excludes that kernel. With independent unknown multiplication by any nonzero scalar at each observation, these conditions are sufficient too. On a nonzero value choose the multiplier by division. Consequently a direction is identifiable exactly when all compatible nonzero vectors are scalar multiples of one another. For digit rotations the allowed multipliers are the powers of the radix. The [calculation](../methodologies/general_mathematics_continuum.py) retains that restriction for every reported width.

Primality matters to the table. Modulo nine with stride one, starts 2, 5 and 8 all have zero residues precisely at proper widths 3 and 6. In each case $2S_k=k(2a+k-1)$ has both factors divisible by three exactly there, and both are units elsewhere. A shared pattern of exclusions can still leave several relative starts.

The divisibility of every rotated residue supplies an exact extension beyond primes. For odd $m$ and unit stride $s$ put $t=1-2a/s\bmod m$. A separate radix rotation at each width preserves

$g_k=\gcd(S_k,m)=\gcd(k(k-t),m),\qquad 1\le k<m.$

For each prime power $p^e\mid m$ with $p^e$ the full p-primary factor, write $v=\min(e,v_p(t))$, taking $v_p(0)=\infty$. The complete $g_k$ record distinguishes precisely the following local classes:

- If $2v<e$, it determines $t$ modulo $p^{e-v}$ (and therefore v).
- All t divisible by $p^{\lceil e/2\rceil}$ constitute one remaining class.

For the first assertion take a proper width $k\equiv t\pmod{p^e}$, which exists because $t\not\equiv0\pmod{p^e}$. The p-part of $g_k$ is $p^e$. Any alternative $t'$ must therefore satisfy $v_p(k-t')\ge e-v$, forcing $t'\equiv t\pmod{p^{e-v}}$. Conversely if that congruence holds, widths with $v_p(k)\ge v$ have the same product modulo $p^e$; at widths of smaller valuation w, both products have valuation $2w$. For the remaining class, widths with $w<\lceil e/2\rceil$ have valuation $2w<e$ and every other width has valuation at least e. These exhaust the alternatives, since any t outside this class has the distinguishing width just exhibited.

Combining the local classes by the Chinese remainder theorem gives exactly

$\prod_{p^e\parallel m}\left(1+\sum_{0\le v<e/2}(p-1)p^{e-2v-1}\right)$

different complete divisibility records. In particular they determine the relative start for every odd squarefree m, and fail to do so uniformly for every odd nonsquarefree m. For m=9 there are seven records: six distinguish individual starts and the remaining one admits starts 2,5,8. For m=27 there are 21 records.

This is exact for the divisibility reading, not necessarily for the independently rotated digit reports themselves. If arbitrary units can multiply each report independently, equality of gcd is also sufficient to match each report; actual powers of the radix can be a smaller subgroup and retain additional distinctions. No such subgroup has been replaced by the entire unit group here.


### What do the same digits say at different cuts?

Consider the decimal strings ending in $00321$ and $99210$, extended to the left by zeros and nines respectively. They represent 321 and $-790$. Read from units toward larger places. Relative to their own eventual digits, both have deviations $1,2,3,0,\ldots$ modulo ten. What can all the cuts together recover?

For any radix $B\ge2$, let the digits $x_i$ be eventually constant at $c$ and put $w_i=x_i-c\bmod B$. At cut $j$, label the remaining places $1,2,3,\ldots$ from that cut. For each place $\ell$ of the labels, retain the sum of their digits weighted by the deviations, modulo $B$:

$$H_\ell(j)=\sum_{i\ge j}\left\lfloor\frac{i-j+1}{B^\ell}\right\rfloor w_i\pmod B.$$

All sums are finite. At two, the coordinates at cut zero are the XOR of the labels at deviations from the eventual bit. This is the unbounded bit observation. At other radices the definition uses modular addition in each coordinate. Ordinary addition has carries.

**A cut can conceal what the surrounding cuts express.** For $L=B^\ell$ subtraction at consecutive cuts leaves exactly the terms whose labels are multiples of $L$. All equalities here are modulo $B$.

$$D_\ell(j)=H_\ell(j)-H_\ell(j+1)=\sum_{r\ge1}w_{j+rL-1}.$$

The sum at $j+L$ contains every term except the first. Hence

$$D_\ell(j)-D_\ell(j+L)=w_{j+L-1}.$$

Each coordinate therefore recovers deviations from its first boundary onward. At $\ell=0$ the ordinary second difference recovers every deviation. In the example the reports are $4,8,3,0,0$ modulo ten. Their second differences are $1,2,3$. The calculation uses the numeral’s place order. It works with either sign and in any order of inspection.

All cuts together agree exactly under common digit shifts modulo $B$, including a shift of the tail. One actual digit fixes that remaining freedom. For arbitrary constant tails there are $B$ possible backgrounds and one digit suffices. For signed integers the tails are 0 and $B-1$. Even at every cut, the examples above coincide.

**Can the arithmetic itself expose the tail?** Let $d$ be the recovered units deviation. Add $B-d$ if $d>0$, or one if $d=0$, to the actual integer. Compare the new cuts. For $d>0$ the nonnegative candidate has units digit $d$ and carries. The negative candidate has units digit $d-1$ and reaches $B-1$ without a carry. For $d=0$ the negative candidate carries and the nonnegative one does not. Thus the tens deviations separate them, except when $-1$ becomes zero and the background changes. In that case the units deviations separate them. In the example adding nine gives 330 and $-781$, with tens deviations 3 and 2.

For several signed addends write $C_i$ for the incoming carry at place $i$, starting with zero at the units place. The output digit is the sum of the input digits plus $C_i$ modulo $B$. The carries eventually stabilize since all inputs have constant tails and the bounded carry recurrence there is monotone as a function of the preceding carry. Subtracting the respective tails proves that the output reports minus the input reports are exactly the reports of the carry deviations, including when carries exceed a digit. Componentwise modular addition has no such discrepancy. At two this specializes to the XOR and carry laws. An operation on descriptions is well defined precisely when all realizations of the same input descriptions agree on the output description. The signed examples show why ordinary addition cannot discard the background prematurely.

For the signed turns of the parity experiment, compatible residues modulo successive powers of two specify consistent low bits. An ordinary signed turn exists exactly when those bits are eventually constant. A demand for every finite length can produce bits outside this domain. Assigning an eventual bit without that evidence would silently change the experiment.

#### Which background leaves two zeros?

Every constant string has **zero at every cut**. In decimal choose a cut $N$ from which all digits are the same unknown $c$. Add **12,345,679** starting at that cut, with zeros in all lower places. Compare the new level-zero reports there and one place farther. What does it mean if both are zero?

| Original background | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| At $N$ | 1 | 3 | 6 | 0 | 5 | 1 | 8 | 6 | 5 | 0 |
| At $N+1$ | 4 | 5 | 7 | 0 | 4 | 9 | 5 | 2 | 0 | 4 |
| Difference modulo ten | 7 | 8 | 9 | **0** | 1 | 2 | 3 | 4 | 5 | 6 |

Only **3** fits both zeros. Even with the same unknown offset added to both reports, equality still identifies 3. Separate arbitrary offsets admit every background. The lower digits can be anything. The constant portion and the placement of the addition matter.

**Where is 8?** Read nine places from the most significant down. For backgrounds 0, 1 and 2 the blocks are 012345679, 123456790 and 234567901. All nine rotations omit 8. For background 9 the continuing carry changes the background to zero. The block is 012345678. Now 8 is present and 9 is missing. Reducing modulo 999,999,999 instead would identify the nine nines with zero and return the first block.

**Every radix.** Write $L=B-1$, $R=1+B+\cdots+B^{L-1}$ and $Q=R/L$. Each term of $R$ is one modulo $L$. For $B\ge3$ the $L$ digits of $Q$ are the increasing list from 0 through $B-1$ omitting $B-2$, as multiplication by $B-1$ verifies. At two use $Q=1$. Let $S$ be the digit sum of $Q$. Add $B^N Q$. The new reports satisfy

$$c=H_0(N)-H_0(N+1)-S\pmod B.$$

Indeed for $0\le c<B-1$ the block $Q+cR$ fits in $L$ places. Multiplication by $B$ rotates a block modulo $B^L-1$. Since $BQ=Q+R$ and $BR\equiv R$, advancing $c$ rotates this block. Thus the digit sum stays $S$. The difference of cuts sums the deviations, namely $S-Lc\equiv S+c$. At $c=B-1$ the block is $Q-1$ with tail zero. Its digit sum is $S-1$ because the units digit of $Q$ is nonzero. This proves the same formula across the change of tail. Only 0 and $B-1$ occur as constant tails of ordinary signed integers. The other cases use digit strings with addition by compatible finite residues.

**Why this is the least such nonnegative addition at the cut.** Even with every resulting cut available, consider a fixed addend of $k$ digits and the $B-1$ backgrounds below $B-1$. Their tails stay fixed. Their deviations are the digits of the addend plus the incoming carries modulo $B$. Each outgoing carry is a nondecreasing bit as $c$ increases. With $k$ such bits at most $k+1$ different patterns occur, so $k\ge B-2$. At equality every threshold $1,\ldots,B-2$ must occur exactly once. A digit at threshold $j$ must be at least $B-j-1$ even with incoming carry. To be smaller than $Q$ it would have to beat the first differing digit from the left. Among the significant digits the initial 1 already needs the largest threshold, the next 2 needs the largest remaining threshold, and so on. At the units place threshold 1 requires $B-1$ since there is no incoming carry. Hence no smaller integer works. At two zero fails and one works. This minimum concerns one fixed addition wholly in the constant portion. A known digit, other operations or a different domain change the problem.

[Addition and recovery](../methodologies/general_mathematics_continuum.py) · [Independent arithmetic and smaller competitors](../tests/test_recovery.py)

#### What if the addition starts too early?

Allow up to $r$ arbitrary digits at the place of addition before the constant part begins. Observe every level-zero cut from there onward both before and after one fixed addition. The original deviations are known. The actual digits and their common background are unknown.

**One place changes the minimum.** Start with …00001 or …11112. Both have deviations $1,0,0,\ldots$ from the units place. Add 12,345,679. Both now have deviations $0,8,6,5,4,3,2,1,0,\ldots$. Even the complete cut records agree in both experiments. The least addition that always separates backgrounds with this much uncertainty is **123,456,789**.

For radix $B$ the least nonnegative addition working for every allowed string is

$$Q_0=Q,\qquad Q_{r+1}=B Q_r-1,\qquad Q_r=B^r Q-\frac{B^r-1}{B-1}.$$

**Why it works.** At the first place the difference of new and old deviations equals the added units digit minus the change of background, modulo $B$. Thus the change of background is known. At every place, subtracting the added digit from the change in deviation and restoring that background change recovers the incoming carry modulo $B$. Each such carry is zero or one. The cuts therefore disclose which carries actually occurred, including the first outgoing carry.

The units digit of $B Q_r-1$ is $B-1$. No outgoing carry means the first original digit was zero. Its deviation then fixes the background. With a carry the remaining digits experience addition of $(Q_r-1)+1=Q_r$. The same argument applies with one fewer uncertain digit. The constant case above completes the induction.

**Why any smaller addition fails.** For $B\ge3$ every addition below $Q_r$ leaves examples with consecutive backgrounds $c,c+1<B-1$ indistinguishable. For $r=0$ this follows from the threshold argument above. Distinguishing all consecutive backgrounds below $B-1$ requires every threshold.

For the induction write $Bz+a<Q_{r+1}$ with $0\le a<B$. When $a<B-1$, we have $z<Q_r$. Extend the indistinguishable examples for $z$ with low digits 0 and 1 respectively. Their low deviations agree since $0-c=1-(c+1)$, and neither carries. When $a=B-1$, we have $z+1<Q_r$. Extend the examples for $z+1$ with low digits 1 and 2. Both carry. In either case the backgrounds stay unchanged. The new low deviations agree and the higher deviations agree by induction. At two the proposed addition is always one and zero cannot suffice.

The implementation retains all compatible backgrounds even for an insufficient addition. A terminal cut must be known to be in the constant part. A single zero report cannot establish that fact.

#### When is the original observation unnecessary?

One more unit changes the decimal experiment. With **123,456,790** the units digit stays free. The higher places receive exactly 12,345,679 for every choice of that digit. Hence the difference of the resulting cuts at 1 and 2 minus seven recovers the old background modulo ten. No original report is needed. A common offset cancels.

**Why 8 and 1?** In the block of length $B-1$ for $B\ge3$, the units digit must cross the very first carry threshold, at background 1. It must therefore be $B-1$. The preceding place already has a carry there. Its threshold must be 2 in the least addition, so its digit is $B-3$. This skips $B-2$, the complement of 1. At maximal background the continuing carry replaces the whole block by $Q-1$. Just its units digit decreases, restoring $B-2$ in place of $B-1$. Complementing this comparison exchanges 0 and 1. All positions participate in the rotations. For a window of positions in the block, the omitted digits are the exceptional digit together with the digits outside that window. A rotation changes the latter assignment. At two there is only one position, with blocks 1 and 0.

There is also an exact rounding statement. The value of $B^{B-1}/(B-1)^2$ exceeds $Q$ by $1/(B-1)^2$. For $B\ge3$ its floor and nearest integer both equal $Q$. The carry and the omitted digit already follow from exact integer arithmetic. A rounded display is unnecessary.

#### Where does a missing place matter?

**Read every start at once.** Put $L=B-1$ and $a=(c+1)\bmod B$ in $0,\ldots,L$. In units-first order, the deviations after adding $Q$ are

$$w_i=L-1-i+[i<a]\quad (0\le i<L),\qquad w_i=0\quad(i\ge L).$$

For background $B-1$ this is the block $Q-1$. Otherwise its difference from that block is one at the units place and at each subsequent place receiving a carry. Indeed the digit at index $i>0$ is $L-1-i$ in $Q$. The incoming carry there is $[c\ge i]$, by induction from units digit $B-1$. Subtracting the unchanged background leaves exactly the displayed deviations. This includes binary, with no interior place. The same proof applies at any known start in the constant part by translating every index.

In decimal, from the most significant place down, the deviations are **012345678 plus a suffix of ones** of length $a$. The missing digit in the deviations is exactly $9-a$. The printed rotations all omit 8 because adding the background back translates that missing digit to $9-a+c=8$ modulo ten for $c<9$. At $c=9$ the new background is zero. Now the missing digit is 9. More generally each of the $B$ digits is missing from exactly one relative block. Each place separates two consecutive lengths that agree everywhere else. Thus every place is necessary for identification from individual calibrated deviations, yet their sum alone suffices.

**Any selection and overlap.** For lengths $a<b$ the difference is one exactly on $[a,b)$. An observation with weights $p_i$ changes by $\sum_{a\le i<b}p_i$ modulo $B$. This includes repeated positions with their multiplicities, reversed inscriptions with their actual weights and cuts translated to a different starting place. Two lengths agree in all reports precisely when those sums vanish on calibrated reports and are constant within each window sharing an unknown offset. Overlapping reports require the same constant throughout their connected component. Necessity follows by subtracting the observations. Conversely those constants are exactly the offset adjustments realizing agreement. The test applies to every nonempty interval, with no ordering imposed on the windows. With independent offsets even all the individual deviations in one uncalibrated window leave lengths 0 and $L$ tied. Including a known tail position in that window breaks the tie.

**One calibrated cut.** Relative to $a=0$, the report at $j$ changes by $T(\max(a-j,0))$, where $T(v)=v(v+1)/2$. Without cut zero even all later cuts miss lengths zero and one. How much does cut zero itself distinguish?

Write $B=2^s u$, with $u$ odd. For $y\bmod B$, the number $F_B(y)$ of lengths $0\le a<B$ with $T(a)\equiv y$ is exactly the number of roots of $z^2=8y+1$ modulo $u$. Indeed $(2a+1)^2=8T(a)+1$. The roots modulo $8B$ of this odd discriminant come in four distinct representatives $z,-z,z+4B,-z+4B$, with exactly one of the four of the form $2a+1$ for $0\le a<B$. There are always four roots modulo $2^{s+3}$: at modulus eight every odd residue is a root, and at each lift the roots pair by addition of half the modulus; precisely one in each pair lifts, with two lifts. The Chinese remainder theorem cancels that factor of four.

For each $p^e\parallel u$, put $d=\min(e,v_p(8y+1))$. Its contribution to $F_B(y)$ is $p^{\lfloor e/2\rfloor}$ if $d=e$, zero if $d<e$ is odd or the unit part is a nonsquare modulo p, and $2p^{d/2}$ otherwise. In the last case divide a root by $p^{d/2}$; each of the two simple unit roots modulo p lifts uniquely, with $p^{d/2}$ choices in the unconstrained high places. Multiply these contributions across primes. Since $8y+1$ ranges uniformly modulo u, the number of attained readings and the largest fibre are respectively

$$2^s\prod_{p^e\parallel u}\left(1+\frac12\sum_{0\le h<e/2}(p-1)p^{e-2h-1}\right),\qquad
\prod_{p^e\parallel u}\left(p^{\lfloor e/2\rfloor}(1+[e\text{ odd}])\right).$$

Thus at ten six readings remain, four of them ambiguous in pairs; at nine four readings remain and one fibre has three lengths; at 27 one reading admits six. Cut zero is injective precisely when u=1 (the empty product). Unlike the independent rotation experiment above, even squarefree odd factors cause ambiguity here: the quadratic reading identifies opposite roots, whereas the width-divisibility record in that experiment can distinguish the relative start.

In every radix the difference of the first two cuts removes a common offset and separates every length: $T(a)-T(\max(a-1,0))=a$. The number of extra readings needed and the multiplicity of the original readings are different questions.

**Price of forgetting the input.** Write $M=B^r$, $R_r=(M-1)/(B-1)$. With only the resulting cuts, the least fixed addition for $B\ge3$ is $A_r=M Q$. Its excess over $Q_r$ is the repunit $R_r$. Sufficiency follows at cuts $r,r+1$. Anything below $Q_r$ already fails with the original observations. In fact for every $0\le d\le R_r$ the addition $A_r-d$ leaves **exactly $d$ ambiguous complete output records, each admitting two inputs**. All other attained records have one. At two uncertain decimal places the eleven ambiguities disappear one per unit.

To see this, fix the resulting low block $y$ in $[0,M)$. The original low block is $y+d$ modulo $M$. For $y<M-d$ the upper addition is $Q$, otherwise $Q-1$. Compare the upper deviations from their own resulting tail. In the following table the sum and units deviation are modulo $B$, and $S$ is the digit sum of $Q$.

| Upper addition | Original background | Units deviation | Sum of deviations |
|---|---|---|---|
| $Q$ | $0$ through $B-2$ | $-1$ | $S+c$ |
| $Q$ | $B-1$ | $-2$ | $S-1$ |
| $Q-1$ | $0,1$ | $-2$ | $S-1$ |
| $Q-1$ | $2$ through $B-2$ | $-2$ | $S+c-1$ |
| $Q-1$ | $B-1$ | $-3$ | $S-2$ |

The empty range for $B=3$ contributes nothing. Subtracting one from a rotation borrows only at background 1. There the block is $BQ-1$. Subtract one from each of its digits to measure relative to 1. The result is $BQ-1-(B-1)Q=Q-1$. Thus the three coincident entries agree in **all** upper deviations. All others separate already in the table. Upper units and sum require only the cuts $r,r+1,r+2$.

For every resulting low deviation block $z$, the upper cases $(Q,B-1)$ and $(Q-1,0)$ both require $y=z$ since the resulting background is zero. Exactly one is available, according to the threshold $M-d$. The remaining case $(Q-1,1)$ contributes exactly the $d$ values of $y$ at or above that threshold, shifted digitwise by minus one. These are distinct. This proves the count, including multiplicity. A single bit from the **whole input** indicating background 1 would separate the collisions. Such access is different from encoding only the original deviations.

At two and $r>0$, the minimum without input observations is $2^{r-1}$. Adding at the last unrestricted place leaves a sum of deviations from there onward equal to one for background zero and zero for background one, whether or not that place carries. Below this amount the resulting low blocks $2^{r-1}$ and $2^{r-1}-1$ can both occur without carry. Relative to backgrounds zero and one their deviations agree. For $r=0$ the minimum is one.

#### Which bit can be kept?

At $Q_1$ retain only the cuts 0, 1, 3 with a common unknown offset. Put $x$ equal to the original units digit, $w=x-c$ modulo $B$, $e=[x>0]$, $\delta=[c=B-1]$, $t=(1-e)(1+[c=1])$. For $B\ge3$ the upper block receives $Q$ when $e=1$ and $Q-1$ otherwise. Its sum of deviations is $S+c-t$ by the table. Subtract the upper units deviation from twice that sum to obtain the second contrast below. The first includes the changed low digit.

$$U=H_0(0)-H_0(1)-S=x-1-\delta-t,\qquad V=H_0(1)-H_0(3)-2S=2c+2-e+\delta-2t\pmod B.$$

For even $B=2k\ge6$, conflicting values of $w$ are exactly $(i,i+k)$ for $0\le i<k$, plus $(0,B-1)$ and $(1,k-1)$. Here is the elimination. For positive $x$ below maximal background the contrasts are $(x-1,2c+1)$, so equalities require the same $x$ and backgrounds separated by $k$. Every such conflict occurs by varying $x$ with backgrounds 0 and $k$. At maximal background positive $x$ gives $(x-2,0)$. At $x=0$ the ordinary cases give $(-2,2c)$, and the exceptions $c=1,B-1$ give $(-3,0),(-3,-1)$. Matching these rows adds only the two stated exceptions.

Thus parity separates every conflict exactly for odd $k$. At eight, deviations 0 and 4 defeat it. For every such even base the bit $[w\ge k]\oplus[w\bmod k=1]$ separates all conflicts. Decimal has 59 contrast values among 100 inputs, 41 with two explanations. At differences 4 and 4 the alternatives $(c,x)=(1,0),(9,9)$ survive even every output cut. Their deviations are 9 and 0. One bit is necessary.

**Recover the omitted cut 2.** In every radix at least three, cuts 0 through 3 now retain the upper units and sum in the table, plus the low deviation. The only conflict is $w=0$ against $w=B-1$ by the preceding count with $d=1$. The single bit $[w=0]$ suffices even in odd bases. At three and four the original three cuts can leave a conflict with itself, so even the whole $w$ can fail there. The code accepts overlapping windows with independent offsets. Windows on 0,1 and 1,3 retain both original contrasts through the shared occurrence. Unlinked singleton windows retain neither. Omit an unread position rather than writing a measured zero.

For any finite experiment join two original values if the remaining evidence can agree while the required answers differ. A loop excludes recovery. Otherwise symbols suffice precisely when adjacent values receive different symbols. The least alphabet size is the chromatic number. This statement requires that the message depend only on the original value. Repeated explanations still matter for recovering an occurrence.

#### Can the same bit serve every addition?

With two unrestricted places, compare **1,234,567,890** and **1,234,567,889**. In either experiment the decoder knows the addition and every resulting cut. The original message can use just the original deviations, written tens first here. At the first addition 99 and 00 must have different messages. At the second, 99 must differ from 90 and 90 from 00. Each addition separately needs one bit. A message usable under both needs **three symbols**. The distinction concerns access to the operation, independent of timing.

Here is the complete calculation for every $B\ge3$. Put $L=B-1$, $M=B^2$, and use $A_2-d$ for $1\le d\le B+1$. Write $[i,j]$ for a word with higher digit $i$. The table lists every conflict, including those that never involve a decimal 8.

| Deficit $d$ | Original deviations that must differ | Range |
|---|---|---|
| $1\le d<B$ | $[L,L]$ and $[L,0]$ | once |
| $d=B$ | $[L,L]$ and $[0,0]$ | once |
| $1\le d\le B$ | $[L,x-1]$ and $[0,x]$ | $1\le x<d$ |
| $d=B+1$ | $[L,L]$ and $[L,0]$, then $[L,0]$ and $[0,0]$, also $[0,L]$ and $[0,0]$ | $x=0,1,B$ respectively |
| $d=B+1$ | $[L,x-1]$ and $[0,x]$ | $2\le x<B$ |

Indeed the preceding count identifies exactly the competitors with background one and original low block $0\le x<d$. Subtract one digitwise modulo $B$ from $M-d+x$ to obtain $z$. The other input has low block $(z+d)\bmod M$ and background $L$ for $z+d<M$, zero otherwise. Subtracting the respective original backgrounds gives the table. The units digit of $M-d+x$ vanishes only at $d-x=B$, accounting for the exceptional cases.

One valid mark for $d<B$ indicates higher digit $L$ and lower digit different from $L$. At $d=B$ use just the higher digit being $L$. At $d=B+1$ mark $[L,0]$ and every $[0,j]$ with $j>0$. Each row separates and an actual collision excludes a constant message. For one common message, distinguish lower digit $L$, remaining words with higher digit $L$, and the rest. All rows separate. The three mutually conflicting words $[L,L],[L,0],[0,0]$ prove minimality. At $d=0$ no original mark is needed.

For $r>2$ multiply each addition by $B^{r-2}$. Ignoring the lower places still permits the same messages. Could observing them remove the triangle? Append zero deviations to $[L,L]$ and ones to both $[L,0]$ and $[0,0]$. At the two conflicts involving $[L,L]$ its background stays one. Its rival's maximal background becomes zero, so each appended one becomes zero modulo $B$. In the third conflict the backgrounds one and zero both stay fixed, preserving the appended ones. Thus all three conflicts survive the same extension, even with every resulting cut available. The exact three-symbol conclusion holds for these scaled additions. With other lower digits in the addend the resulting carries need their own analysis.

#### Why do 1 and 8 matter together?

**One code for all the additions between the two minima.** Allow three initial digits. The decoder knows $d$ and all resulting cuts for $A_3-d$, $0\le d\le R=B^2+B+1$. The encoder sees the three original deviations. At each place it can recognize only the specified digits. Every other digit has the same mark, a dot. Positions remain distinct. In decimal, how many message symbols are necessary?

| Recognizable digits | Least alphabet |
|---|---|
| 9 | 5 |
| 0 and 9 | 4 |
| 0 and 9 with any one of 2 through 7 | 4 |
| 0 and 9 with either 1 or 8 | 3 |
| Every digit | 3 |

For every $B\ge6$ replace 9 by $L=B-1$ and 8 by $L-1$. These are the neighbors of the boundaries. The answer concerns the allowed observation and the whole range of additions. At five the middle digit 2 works too.

**All conflicts without searching the additions.** In the preceding proof the input with background one has low block $x<d$ and resulting low block $y=B^3-d+x$. Let $J$ have a 1 wherever $y$ has a zero and zeros elsewhere. Only the two lowest digits can vanish. Thus $J$ is one of $0,1,B,B+1$. The largest possible $y$ with these zeros is $B^3-1-LJ$, attained by filling the rest with $L$. Hence the complete range is

$$0\le x\le R-1-LJ,\qquad v=x-R+BJ.$$

The original words requiring different messages are $x$ with one subtracted digitwise and $v\bmod B^3$ with $[v<0]$ added digitwise, always modulo $B$. Indeed subtracting one digitwise from $y$ produces $y-R+BJ$. Adding back $d$ leaves $B^3+v$, which fixes the other low input and its background. Conversely $d=x+1+LJ$ realizes each listed conflict. More than one addition can realize it. Decimal has 6,216 ambiguous records across additions but only 246 different conflicts on the original words.

**Why four?** Write H for $L$. With just 0 and H recognized, consider two triangles of conflicts on 00., 90., 99. and 00., 90., 990 (here 9 denotes H). With only three symbols, 99. and 990 must share a symbol. Two more triangles with shared edge 009, 909 force 000 and 99. to share a symbol. But 000 conflicts with 990. Here are the actual witnesses in all bases. In the table use H for the maximal digit.

| Conflicting patterns | $(J,x)$ |
|---|---|
| 00. with H0., HH., HH0 | $(B,B+2),(B+1,2),(B,1)$ |
| 000 with 00H, H0H, HH0 | $(0,B^2+B),(B,B),(B+1,1)$ |
| 00H with H0H, HH. | $(B+1,B),(B,L)$ |
| H0. with HH., HH0 | $(0,j),(0,1)$ |
| H0H with HH. | $(0,L)$ |

Even if one more digit $p$ from 2 through $B-3$ is recognized, the same conflicts persist. Choose $j=2$ or $B-2$ so that neither $j-1$ nor $j$ equals $p$. These choices use disjoint sets at $B\ge6$. The other rows use only 1 and $L-1$ in dotted places. Recognizing either neighbor breaks this obstruction. Three symbols remain necessary by the scaled two-place triangle.

With only H recognized, the patterns ..., ..H, .H., H.., H.H are all mutually conflicting. Read the ten comparisons in that order, each pattern against all later ones. Their $(J,x)$ are $(0,B^2+B),(0,B^2+1),(0,B+1),(0,2B)$, then $(0,B^2+L),(0,B+L),(B,2B)$, then $(0,LB+1),(1,LB)$, then $(0,B)$.

**Sufficient codes.** In each row assign a different symbol to each listed column. All unlisted patterns receive one further symbol. The dot denotes one unrecognized digit, never a wildcard. With an extra recognized digit write p for it.

| Recognition | First | Second | Third | Fourth |
|---|---|---|---|---|
| H | H.. | .H. HH. | ..H .HH HHH | H.H |
| 0 H | 000 H.. H.0 H.H HH. | 0H. 0H0 H0. H0H | H00 HH0 |  |
| 0 H and 1 | 0.p 00p 0H. 0HH 0Hp 0pp H.H H0. H0H HHH Hp. HpH Hpp | 000 0p0 H.. H.p H0p HH. HHp |  |  |
| 0 H and $L-1$ | 00H 0H. 0H0 0p0 H.p H00 HH. HH0 | 0.0 000 H.. H.0 H0. H0p HHp Hp. Hp0 Hpp |  |  |

These finite certificates can be checked by substituting the four ranges above in bases 6, 7 and 8. **Why does that suffice?** For $B>8$ keep digits 0 through 3, preserve distances 0 through 2 from the maximum, and replace every other digit by 4 in base eight. The four upper bounds on $x$ are $B^2+B,B^2+1,2B,B$. Their comparisons are unchanged. In forming $v$, each digit has adjustment $-1$ plus the preceding indicator from $J$ minus the borrow, hence between $-2$ and zero. The borrow and the final sign are preserved. Adding the sign indicator digitwise leaves net adjustments between $-2$ and 1. Every middle digit remains outside the four distinguished values after these adjustments in either base. The extremes keep their exact recognized values or distances, including wraparound. Thus every tested pattern conflict in the larger radix already occurs at eight. For a different extra digit the four-symbol code may ignore its extra recognition.

[The four ranges and messages](../methodologies/general_mathematics_continuum.py) · [Direct additions and deliberate losses](../tests/test_recovery.py)

#### What if an interior cut is unread?

The three-symbol code assumes complete output evidence. At 12,345,678,889, take starts …00002 and …11021 with backgrounds zero and one. Their original deviation words are 002 and 910. Both receive the unlisted symbol under recognition of 0, 9 and 1. The resulting cuts start with $(1,7,4)$ and $(1,8,4)$ and agree thereafter. Losing cut 1 defeats this particular code.

**Could a better code work?** The same addition at …11003 and …99884 has original deviations 992 and 995. Even recognizing 0, 1, 8 and 9 together leaves the pattern 99. in both. Their resulting cuts are $(6,4,3,0,4,6,5,0,0,4,1,0,\ldots)$ and $(6,3,3,0,4,6,5,0,0,4,1,0,\ldots)$. Without cut 1 no message computed solely from that pattern can distinguish the backgrounds, regardless of its length.

**A different result with all original deviations.** For any one known nonnegative addition in radix $B\ge6$, keep cut zero. Allow any missing positive indices at mutual distances at least three. All other level-zero cuts are known, including a terminal reference. Then every compatible completion has the same resulting cuts. Consequently the set of possible backgrounds stays exactly as with full output evidence. This need not be a singleton. An unknown common offset cancels against the terminal reading. At each overlap the difference of the two readings of a shared cut equals the difference of the offsets. Every window connected to the terminal reading is therefore calibrated.

Write $H$ for the resulting cuts. The deviation at place $i$ is $H_i-2H_{i+1}+H_{i+2}$ modulo $B$. Subtract the original deviation and the known addend digit. The remainder is the incoming carry bit minus the change of background, which is zero or one. Compare any two completions with the same original deviations. If the cut at $j>0$ differs by $a$, the differences at places $j,j-1$ are $a,-2a$ because the neighboring cuts agree. With equal background changes both must be in $\{-1,0,1\}$, forcing $a=0$.

Otherwise order the comparison so both differences lie in $\{0,1,2\}$. Then $a+ a+(-2a)$, evaluated with those representatives, is a multiple of $B$ between zero and six. A nonzero difference requires base six and both representatives equal to two. At place zero the difference must be one since no carry enters. If $j=1$, the second representative would be one. If $j=2$, the difference at place zero would equal $a=2$. If neither index differs, place zero has difference zero. This excludes the remaining possibility.

The boundary matters. At base five with one uncertain place and addition $5Q-1$, …00001 and …44440 have original deviation one. Their cuts are $(3,1,4,1,0,\ldots)$ and $(3,4,4,1,0,\ldots)$. In decimal, losing cut **zero** at 12,345,678,889 ties …11000 and …99888. Both have original deviations 999 and the later cuts all agree. The inverse accepts missing resulting entries as None when the original deviations are recoverable and the terminal cut is known. It retains every actual completion even outside the spacing theorem.

#### What returns when the odd digits keep their names?

Keep every resulting cut except cut 1. For the same 112 decimal additions the **unique smallest** selection of individually recognizable original deviation digits is now **1, 3, 5, 7, 9**. All unrecognized digits share a mark. This asks which original digits must remain recognizable, a different minimum from the number of message symbols with complete cuts.

Merely retaining parity fails. At deficit 111 the words 010 and 092 both read even, odd, even. The starts have backgrounds zero and one and low blocks 010 and 103. Their resulting cuts start at $(9,7,4)$ and $(9,6,4)$ and agree thereafter.

**Why five and why these five?** The following cycle lists conflicts. For each edge either digit must be recognized because the words differ only through those digits. The decoder knows the deficit. Cuts other than 1 coincide within each row.

| Digits | Deficit | Original words | Backgrounds |
|---|---|---|---|
| 0,1 | 2 | 001 and 010 | 0,9 |
| 1,4 | 4 | 991 and 994 | 1,9 |
| 4,7 | 7 | 994 and 997 | 1,9 |
| 7,2 | 12 | 997 and 992 | 1,9 |
| 2,5 | 5 | 992 and 995 | 1,9 |
| 5,8 | 8 | 995 and 998 | 1,9 |
| 8,3 | 13 | 998 and 993 | 1,9 |
| 3,6 | 6 | 993 and 996 | 1,9 |
| 6,9 | 1 | 999 and 966 | 1,9 |
| 9,0 | 1 | 999 and 990 | 1,9 |
| 7,9 | 111 | 007 and 009 | 0,1 |

A digit covers two of the first ten edges. Five suffice to cover the cycle only by covering each edge exactly once. This leaves the alternating selections, all even or all odd. The last row excludes all even. The closing edge 9,0 even agrees at cut 1. The obligation to distinguish its original words persists with complete outputs.

#### Why does an untouched place change the answer?

**In every even base $B\ge4$, two and only two ambiguities survive parity.** Take $r\ge2$ unrestricted places, a constant background above them, and any known addition $B^rQ-d$ with $0\le d\le R_r$. Keep the parity of each original deviation and all resulting cuts except cut 1. Both ambiguities require the largest deficit $d=R_r$. Here are the original deviations, highest place first, with leading zeros understood. Put $L=B-1$.

| Background 0 | Background 1 | Decimal at four places | Difference at cut 1 |
|---|---|---|---|
| $(0,B-3)$ | $(0,L)$ | 0007 and 0009 | $-1$ |
| $(1,0)$ | $(L,2)$ | 0010 and 0092 | $-1$ |

**One additional bit is necessary and sufficient with parity.** Did the maximal deviation occur anywhere? Only the right column contains it. Recognizing each odd digit already includes this information. Recognizing each even digit conceals the entire first difference. In the absence of parity the choice of names is a different problem.

**Proof.** All digit differences below are second minus first modulo $B$. Write $a$ for the difference at the missing cut. The second difference of the cuts is the resulting deviation. Its differences at places 0 and 1 are therefore $-2a,a$, with zero above. At units no borrow enters the subtraction of $d$. Since the original deviations agree in parity and $-2a$ is even, the background changes agree in parity too. Of the three coincident rows in the upper table only the maximal background changes, by one modulo $B$. This leaves backgrounds 0 and 1, both with upper addition $Q-1$. Both low blocks borrow out.

At each place the actual input digits have opposite parity. At every place above 1 the incoming borrows coincide, since subtracting them from the original deviations leaves equal resulting deviations. Work down from the top. While the higher digits of $d$ are ones its next digit is at most one. For both subtractions to borrow out, the two opposite-parity digits must be 0 and 1, the deficit digit must be 1, and the input digit 1 must have an incoming borrow. Above place 1 both borrows thus equal one. Equality of the deviations there fixes the order as 0 then 1. This repeats down to place 1.

At place 1 the same bound forces digits 0 and 1 in either order. The one requires a units borrow, so the units deficit is 1 and the corresponding input units digit is zero. The other units digit is odd and cannot borrow. Thus $d=R_r$. In order 0 then 1, the change of incoming borrow is $+1$ and the change of original deviation is zero. In reverse order these changes are $-1$ and $-2$. Either way $a=-1$. The required units difference $-2a=2$ fixes the remaining digit in each row of the table. Conversely both rows realize these borrows and differences. Summing with the cut weights recovers exactly the stated single discrepancy.

**Move the addition and the missing cut together.** Multiply the addition by $B^s$, leave the $s$ lower digits unrestricted, and omit cut $s+1$. With only the translated observations the same ambiguities remain. Include the original parities and resulting cuts below the addition too. For every $s\ge1$ parity alone now suffices. Indeed, the deviation difference at the untouched place $s-1$ must equal $a=-1$. Neither background changes in these surviving cases. That odd difference contradicts agreement of the original parities there. A place outside the arithmetic can be essential to what the measurements express.

#### Can every original deviation be even?

**In every odd base the ambiguity can survive at every start, using only even deviations.** Take $r\ge2$, $s\ge0$, deficit 1 and the same missing cut $s+1$. In base seven with $r=4,s=2$ the original words are 002400 on background 6 and 000046 on background 0. The cuts begin $(2,2,1,6,6)$ and $(2,2,1,4,6)$. All later cuts agree. Even naming every odd digit leaves these inputs indistinguishable.

Here is the construction, with digits written from the **lowest** place upward. Put $L=B-1$. In the active block on background $L$ use actual digits $[B-4]_B,1,L,\ldots,L$, where brackets denote least residue. Below the block use $L$ throughout. The original deviations in the block are $B-3,2,0,\ldots,0$. On background zero the active digits are all zero. If lower places are present put $B-3$ immediately below the block and $L$ everywhere further down. Every original deviation is even, including at base three.

The active subtraction of one borrows out only on background zero. Thus the upper additions are $Q$ on $L$ and $Q-1$ on zero, with identical upper deviations and final background zero. The zero-background result minus the other result has deviations $4,-2$ modulo $B$ in the first two active places, zero higher up and $-2$ immediately below when present. Those are exactly the second differences for a single cut discrepancy of $-2$ at $s+1$. At three the first active digit is 2 and subtraction still needs no borrow. In an odd base a change by a whole radix can reverse the parity of an integer representative. In an even base parity is common to every representative. This is the precise step on which the earlier exclusion depends.

**Binary has its own boundary.** At units let $M=2^r$, $d=M-1$ and use low blocks 1 on background zero and $M-2$ on background one. The original deviations agree everywhere. Adding one leaves output deviations represented by 2 and 0 respectively. Only cut 1 differs. At higher starts parity suffices again. The same argument at the first active digit excludes the changed background. The untouched lower place then requires an even cut difference, hence zero modulo two. With identical outputs and original deviations the remaining distinct backgrounds would require opposite input bits at every active place and identical incoming borrows. A common final borrow then forces a common borrow from every lower place, down to the impossible incoming borrow at units.

#### How much of the upper record has to be known?

**Three cuts with a shared unknown offset suffice even when the lower windows have unrelated offsets.** Put $k=s+r$ at the first constant input place above the active block. Keep cuts $k,k+1,k+2$. Their consecutive differences are the sum of the upper deviations and that sum less the first deviation. The table above therefore identifies the entire sequence of upper deviations, including the coincidence of three explanations. From those deviations all calibrated upper cuts follow by their defining sums. This preserves every compatible start with its multiplicity. If another window overlaps those cuts it must still agree there.

For $B\ge3$ and any fixed positive allowed deficit, this is the fewest upper cuts for reconstructing the upper pattern from upper cuts alone with a common unknown offset. Low blocks zero and $d$ realize both outgoing borrows on **every** background. Of $2B$ possibilities exactly three share a pattern, leaving $2B-2>B$. Any two cuts with a common unknown offset express at most $B$ differences. At deficit zero only the $B$ patterns from $Q$ occur and the first difference suffices. In binary the upper patterns are the zero sequence and a single initial one, so two cuts suffice and one cannot. Lower evidence can change a minimum for a particular report.

**How little of the second rise matters?** Write $x=H(k+1)-H(k)$ and $y=H(k+2)-H(k+1)$ modulo $B$. The first upper deviation is $y-x$. For $B\ge3$, with outgoing borrow $p$ and original background $c$, the table reads

$$y-x=-1-p-[c=B-1]\pmod B.$$

Thus at every start and width in this family, even with unknown deficit, equal rises are impossible for $B\ge4$. In ternary they occur on background 2 with a borrow. In binary they occur for the zero upper pattern. In an even base from four up, the rises have equal parity precisely when exactly one of the borrow and maximal background occurs. Both present and both absent give opposite parities. At odd radix subtracting a whole base changes the parity of a representative.

**Keep $x$ and just the bit $[y-x=-1\bmod B]$.** Put $t=[-x-S]_B$. The [inverse](../methodologies/general_mathematics_continuum.py) returns every upper explanation $(c,p)$.

| Bit | $t$ | Explanations |
|---|---|---|
| 1 | $0$ through $B-2$ | $(t,0)$ |
| 0 | $1$ through $B-2$ | $(t+1,1)$ |
| 0 | $B-1$ | $(B-1,0),(0,1),(1,1)$ |

All other entries are impossible. This follows by subtracting $S$ in the upper table. Directly at two, the single initial one has bit 1 and the three zero patterns have bit 0. The low digits and actual deficit must still admit the listed borrow. For positive deficit and $B\ge3$ one bit beyond $x$ is necessary by the count above. Parity alone as that extra bit fails even in decimal. At $t=B-2$ the explanations $(B-2,0)$ and $(B-1,1)$ have differences $-1$ and $-3$. At ten their rises are $(5,4)$ and $(5,2)$. The second rises are both even.

**Can that lost overlap matter even with the lower evidence?** In decimal add 123,456,789,991 at units. Leave 2, 5 and 8 unnamed. Observe cut 0 equal to 6 and readings 1, 2, 0 on cuts 1 to 3 through windows sharing cut 2. All four original deviations are unnamed. The [inverse](../methodologies/general_mathematics_continuum.py) admits exactly these starts. The table shows calibrated values for comparison.

| Background | Low digits | Deviations | Cuts 1, 2, 3 | Cuts 4, 5, 6 |
|---|---|---|---|---|
| 1 | 3393 | 2282 | 4, 5, 3 | 3, 5, 6 |
| 2 | 0007 | 8885 | 1, 2, 0 | 5, 7, 7 |
| 2 | 4400 | 2288 | 8, 9, 7 | 6, 7, 7 |

To reproduce the list, each original place has three choices on each of ten backgrounds. Add the background digitwise modulo ten to recover the low digits, perform the addition with carries, then retain cut 0 and both lower differences. Of the $810$ starts exactly the three rows survive. An increase of two from cut 4 to 5 excludes only the last. A separate reading of cut 6 has no further effect with its own free offset. Include cut 5 in that window too. An increase of zero now requires the second row, one the first, and every other increase excludes all three. **Cut 6 was already observed. Sharing cut 5 makes its difference observable.**

#### Can the other rise speak for itself?

The comparison bit uses **both** rises. Suppose only the omitted rise is available where its message is formed. For $B\ge3$ put $t=[-S-x]_B$ and $r'=[-S-y]_B$. Subtract the rise identity above from $t$ using the listed explanations. The complete possibilities are

| $t$ | $r'$ | Why |
|---|---|---|
| $0,\ldots,B-2$ | $t+1$ | No borrow below the maximal background |
| $1,\ldots,B-3$ | $t+2$ | Borrow on background $t+1$ |
| $B-2$ | $1$ | Borrow on the maximal background |
| $B-1$ | $1$ | All three explanations in the last row above |

Each row also works in reverse by substitution. A range with lower limit above its upper limit is empty. The cost depends on where the other rise is available and on what is promised.

* **Retain $x$.** The conflicts for $r'$ are the successive neighbours along $2,3,\ldots,B-1,1$. Each edge requires different marks. Alternating along this path suffices, so send $((r'-2)\bmod(B-1))\bmod2$. In decimal this asks whether $y$ belongs to $\{0,4,6,8\}$.
* **Retain $y$.** At $r'=1$ the three alternatives $t=0,B-2,B-1$ require three marks. Send parity on $1,\ldots,B-2$, parity opposite to $B-2$ at zero and a third mark at $B-1$. Every other column has at most two consecutive positive alternatives. At decimal $y=2$, three patterns have **five** explanations.
* **Certify a proposed $y$ with $x$ known.** Every column has different support. Zero has none, only 1 meets row zero, and for $2\le i<j$ row $j-1$ meets $j$ but misses $i$. Thus every one of the $B$ messages is necessary. An unread rise allows all compatible columns. A measured $r'=0$ excludes them all.

These bounds use both borrows on every background. [The code](../methodologies/general_mathematics_continuum.py) keeps the explanations with `upper_patterns`. At deficit zero $x$ alone suffices. Never use the independent mark of an attained pattern to validate an arbitrary proposal.

#### Where can a lower digit exclude an upper pattern?

For even $B\ge4$ the only obstacle to ordinary parity in either direction is the entry $(B-2,1)$. Remove it and competing residues differ by one or $B-1$, both odd. Restore it and its row also contains $B-1$, its column also contains zero as a row index. In either direction the rivals now share parity. Normalization preserves parity differences in even radix.

Allow the same nonempty set of active deviation words on every background and an unknown deficit from a common set containing zero with maximum $D$. Assume no further observations. On the maximal background write

$$L(w)=\sum_{i=0}^{m-1}B^i[w_i-1]_B.$$

**Parity works both ways exactly when every $L(w)\ge D$.** Strict inequality $L(w)<D$ admits the disputed borrow. Deficit zero admits both competing entries. This criterion permits correlations among places, distinct alphabets and gaps in the deficit set. Shifting the addition by $s$ places multiplies the comparison by $B^s$ with the untouched digits the same on both sides. For independently chosen digits from one alphabet and $D=11\ldots1$ in radix $B$, the criterion reduces to excluding deviation 1. Without it every actual digit is at least one. With it the all-ones word has actual value zero.

**Keep the measured lower cuts.** In decimal retain $H_0=6$ and lower rises 1 and 8 from cuts 1 through 3. Allow $d=0,\ldots,1111$. With deviations in $\{2,5,8\}$ the 975 compatible occurrences have 792 distinct starts and 499 deficits. The counts by upper rises are

```text
xy      09  10  20  21  32  42  54  64  65  76  87  97  98
count  102  63  27  93 107  81  78  27  96 108  95  15  83
```

Both directions still need one bit, as seen at $x=2$ and $y=2$. Allow 1 at **one** place. Without the measurements any place could lower the block below 1111. With them, only the thousands place restores $(5,2)$. Why?

That pattern requires background 9, a borrow, resulting background zero and upper cuts $9,4,6$. Write the first seven cuts as $(6,j,j+1,j+9,9,4,6)$ modulo ten. Second differences force the resulting low digits, units first, to be $(7-j,7,2-j,j-5)$ modulo ten. Borrow requires a block at least $10000-1111=8889$. Only $j=3,4$ qualify, at 8974 and 9873. Thus **$d-L$ must be 1026 or 127**. Even the smaller gap requires $L\le984$. A leading 1 in the deviation word leaves actual digits 1,4,7 below a leading zero. Every one of those 27 blocks lies between 111 and 777, so only the gap 127 fits, once each. A 1 anywhere else leaves the leading actual digit positive.

For the single word `1822` the measured cuts admit these witnesses among others.

| Background | Actual low block | Deficit | Cuts 0 through 6 | Rises |
|---:|---:|---:|---|---|
| 0 | 1822 | 345 | 6019146 | 3,2 |
| 9 | 0711 | 41 | 6786046 | 4,2 |
| 9 | 0711 | 838 | 6453946 | 5,2 |
| 8 | 9600 | 147 | 6231504 | 5,4 |

Each row has one deficit throughout. The four deficits are distinct. More generally `deficit_witnesses` retains every shared cut, including across windows. For each upper explanation and each consistent assignment of uncalibrated cuts, second differences plus the resulting background recover the output block $Y$. With original block $X$ including untouched digits, width $k=s+m$ and outgoing borrow $p$, the entire operation requires

$$B^s d=X-Y+pB^k.$$

Keep exactly integral deficits in range. Conversely this equality fixes the low output and the prescribed borrow. Two actual upper cuts and all the second differences fix the cuts back down to units. Thus the reconstruction also suffices. The same calculation applies in odd bases and binary without imposing parity.

#### Why can two alternatives require three labels?

Return to the 975 occurrences with deviations 2,5,8. Keep the deficit and both upper rises. The [background](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#why-would-recognizing-1-or-8-help) is unique throughout. What about the original word? Of the 876 distinct reports, 777 admit one word and 99 admit two. Here are three of the ties, with words printed thousands first.

| Deficit | Rises | Background | Possible deviation words |
|---:|---|---:|---|
| 1037 | 4,2 | 9 | 8222 or 5525 |
| 254 | 6,5 | 7 | 8222 or 2828 |
| 47 | 8,7 | 5 | 5525 or 2828 |

One bit suffices to select within any known tie. Now mark the original word **without access to the report**. Every two of these three words must have different marks because they coincide somewhere. Thus even a decoder with the complete report needs at least three possible marks. The units digit achieves three.

Why that placement? In every tie the upper cuts agree. The overlapping windows allow a common difference $h$ on cuts 1,2,3, with zero elsewhere. Second differences then change the output digits by $(-h,0,-h,h)$ modulo ten, units first. The same deficit acts on both words. At units the original difference is exactly $-h$ modulo ten, necessarily nonzero for distinct words. Hence $h$ is among $\pm3,\pm6$. At any higher place a difference of incoming borrows can change the digit comparison by at most one. At tens only zero fits the original alphabet. At hundreds and thousands even a changed borrow cannot cancel the difference. Thus **any one of those three informative places suffices, while tens never separates a tie**.

The full enumeration in `test_deficit_placements` checks this reasoning. In increasing units order the original changes are $(3,0,3,-3)$ in 86 cases, $(6,0,6,-6)$ in ten and $(6,0,6,3)$ in three. The last two changes agree through hundreds and differ in the thousands place.

#### Can the reports belong to one operation?

The tens digit becomes decisive when the operation itself is unknown. Keep the same lower observations in each experiment. Let the starting words and backgrounds vary freely across experiments, with one shared deficit. The upper rises $(3,2),(5,4),(7,6)$ admit exactly the following possibilities. Each entry lists all deviation words at that deficit and those rises.

| Deficit | 3,2 | 5,4 | 7,6 | Further possible rises |
|---:|---|---|---|---|
| 149 | 2525 or 5222 | 8228 | 2822 | none |
| 479 | 2855 or 5552 | 8558 | 2252 | 2,0 and 8,7 and 9,8 |
| 509 | 2885 or 5582 | 8588 | 2282 | 8,7 |

Six joint assignments survive. The tens digit of **any** one word distinguishes the operations. It never selects between the two words in the first column at that operation. If no other reports were collected, all six assignments remain. If a complete survey establishes that $(8,7)$ is impossible, only the two at 149 remain. Even then the units of the first word can vary.

Sometimes every three reports fit and the four together cannot. Try $(2,1),(7,6),(8,7),(9,8)$. Omitting each in turn permits respectively 277, 882, 852 and 549. With the last omitted, 549 is the only possibility and excludes $(9,8)$.

To reproduce the count, put each of the 975 occurrences under its rises and deficit. Intersect the sets of deficits for all required reports and remove the union for all certified impossibilities. At each surviving deficit multiply the word counts across the independently chosen starts, then sum over deficits. This counts every assignment once because it has one common operation. For the 13 distinct patterns there are 198 compatible nonempty selections among 8191. The inclusion-minimal incompatible selections comprise 18 of size two, 53 of size three and just the one of size four above. These counts concern the stated measurements and allowed starts. Requiring the same start again would change the calculation.

#### Which exclusions survive overlapping windows?

The same question has a finite calculation for **every** base $B\ge2$, every width and every starting place in this family. At two this tests the full stated deficit interval, including additions above the binary minimum. All cuts from $s+r$ up are known. Below them allow arbitrary missing cuts and windows, each with its own unknown additive offset. For equal reports the cut differences $h_j$ are constant within each window. Shared cuts identify those constants, calibrated cuts fix them to zero, and each unread cut is independently free. Conversely these conditions permit matching reports. The required deviation differences are exactly

$$D_j=h_j-2h_{j+1}+h_{j+2}\pmod B.$$

For each competing background assignment collect **all** original digits at places where the deviations disagree. The assignment defeats recognition exactly when every digit in that set is unnamed. Keep the inclusion-minimal sets. An empty set among them means even complete naming fails. An empty family means no names are needed. A sufficient selection meets every set. This is [restricted observation](https://github.com/TheCosmicPattern/relational-distinction/blob/main/RH_UNIFIED_MANUSCRIPT.md#what-information-can-an-auxiliary-observation-use) with the additional requirement that the same names apply at every place.

For example the decimal exclusions include the whole triple $\{1,2,3\}$ with no smaller exclusion inside it. The circuit above proves a lower bound. The full family at units for every $r\ge3$ consists of 25 minimal exclusions. The twelve inclusion-minimal selections have sizes five (odds), six (evens plus either 7 or 9) and eight (nine alternatives). At any higher start the smallest selections are exactly the odds and the evens. These counts use cut $s+1$ alone unread.

| Base | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fewest names at units, $r\ge3$ | impossible | impossible | 2 | impossible | 3 | 5 | 4 | 7 | 5 | 9 | 6 | 10 |

At four decimal places compare windows on cuts $\{1,2\}$ and $\{2,3\}$. With all other cuts known, seven names suffice and fewer fail. Remove 2 from the first window and the minimum becomes eight. Remove it instead from the second and the minimum becomes nine. The same cuts remain represented throughout. Which observations share a reference changes the answer.

**Why can a fifth place with deviation zero upset that answer?** Keep the overlap. At four places there are 22 minimal two-digit exclusions. Avoiding them leaves exactly nine candidate triples that could share one mark and no larger selection. Eight triples are themselves minimal exclusions. Only $\{2,5,8\}$ works. At five places there are 33 minimal exclusions, all of size two. Each of the three choices of two from $\{2,5,8\}$ now fails. Exactly twelve choices of two digits can remain unnamed. The minimum of eight names persists at every larger width by the calculation below, checking through width eleven.

**What if several marks can each name a class?** Require one code on all digits at every place. In the subtraction below discard a transition whenever its two original deviations have different codes. A surviving path with different backgrounds disproves the code. Conversely every collision follows such a path. The [executable checks](../tests/test_recovery.py) use `recognition_conflicts` with `labels`. At widths four and five the minima are

| Lower windows | Symbols | A sufficient partition |
|---|---:|---|
| 12 and 23 | 5 | 05, 16, 27, 38, 49 |
| 1 and 23 | 6 | 0, 15, 26, 37, 48, 9 |
| 12 and 3 | 10 | Every digit separate |

For the overlap, four classes cover at most nine digits by the triple calculation. For the middle row the only possible mergers at four places are 04, 15, 17, 26, 28, 37, 39, 48. None can form a triple. Five classes would require 04 and 26, leaving no partner for 8. At five places only 15, 26, 37, 48 survive. In the last row every merger fails. These lower bounds concern individual classes. Sufficiency needs **simultaneous** verification. Under the overlap at four places either merger 04 or 16 alone works. Both together lose deviations 1104 and 6600 at deficit 1109 on backgrounds 0 and 9. The lower cuts 0295 and 0740 differ by five throughout the window, with identical upper cuts.

**Move the shared reference.** At width four with the overlap and cut zero calibrated, retain only the indicated upper cuts with one free offset. For each upper explanation compute its actual cuts. Compare all explanations agreeing up to that offset, using their actual upper differences in $D_j$ below. Comparing only the triple with identical upper records would discard the new conflicts.

| Shared upper cuts | Forbidden individual mergers | Minimum symbols |
|---|---:|---:|
| 456 | 22 | 5 |
| 45 | 45 | 10 |
| 46 | 45 | 10 |
| 56 | 32 | 5 |

All 45 conflicts leave no merger. In both remaining rows the calibrated lower bound of five still applies and reduction modulo five survives the full calculation. At deficit 102 the blocks 4400 on 5 and 0011 on 6 have deviations 9955 and 4455. Both read 4400 modulo five. Their cuts 7202196 and 7202751 agree below and both rise by eight from 4 to 5. From 5 to 6 one rises by seven and the other by six.

Consider the same infinite inputs at both widths. Their low five digits are 94009 on background 9 and 02110 on background 0. Their original deviations are 05110 and 02110. The leading zero in each belongs to a digit already equal to its own background. Use deficit 3101.

| Width | Admitted deficit range | Cuts from background 9 | Cuts from background 0 |
|---|---|---|---|
| 4 | 0 through 1111 | 9, 6, 1, 6, 0 | 9, 5, 0, 5, 0 |
| 5 | 0 through 11111 | 0, 8, 4, 0, 5 | 0, 7, 3, 9, 5 |

Later cuts agree within each row. At either width the difference on cuts 1 to 3 is uniformly $-1$, invisible through the offsets. The four-place row is a control **outside** its allowed range. The fifth place admits the deficit itself. The same hidden change of 5 to 2 now matters inside the promised family. This is why the bound on the shared deficit belongs in the proof alongside the two subtractions. [Try the other triples in the account atlas](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#why-would-recognizing-1-or-8-help).

**Where does the first conflict occur?** The example at 3101 keeps the fifth deviation zero. Allow all starts. With the same overlap the first deficit at which naming can fail has a different order.

| Digits sharing a mark | First deficit | Original deviations, background 9 first | Other background |
|---|---:|---|---:|
| 2, 5, 8 | 1114 | 99215 and 99812 | 1 |
| 2, 8 | 2713 | 08818 and 02212 | 0 |
| 2, 5 | 3011 | 05110 and 02110 | 0 |
| 5, 8 | 6011 | 08110 and 05110 | 0 |

The first row has cuts $9,1,3,4,4$ and $9,3,5,6,4$ with all later cuts equal. Inside both windows the difference is two. With any one name restored the words separate. This remains true of **every** competing explanation through deficit 2712 for each proper subset of those three unnamed digits.

For the lower bounds replace the repunit in the third subtraction below by the proposed ceiling on $d$, digit for digit. Use all five places since the bound can change at each. For every row the [test](../tests/test_recovery.py) finds no exclusion contained in the unnamed set at the preceding ceiling, then finds one at the stated ceiling. The conflicts accumulate because each larger range contains every earlier addition.

These first deficits persist at all widths $r\ge5$. For $d<10000$, an input that borrows out has all digits zero from place 4 up. Two such inputs on backgrounds 0 and 1 disagree there at the recognizable deviations 0 and 9. The other candidate must therefore be on background 9 without a final borrow. From place 4 up it must match the other original deviations, hence have digit 9 or 8 respectively. The equal resulting deviations at place 4 require that same digit there after subtraction, since the borrowing input has output digit 9. No borrow enters place 4 on background 9. Thus all higher places can be omitted down to width five or repeated indefinitely with the same differences. This argument concerns the first conflicts in this table, with precisely these windows and recognizable boundary digits.

**How to verify all widths.** The [calculation](../methodologies/general_mathematics_continuum.py) in `recognition_conflicts` uses the upper table. For each history retain its original background $c$, final background $t$ and required final borrow. The possible triples are $(L,0,0),(0,0,1),(1,1,1)$, taking only comparisons with distinct original backgrounds. At two this follows directly from $Q=1$. At each active digit $x$ with incoming borrow $p$ and common deficit digit $d_i$, the resulting deviation is $x-d_i-p-t$ modulo $B$. Thus $D_j$ and one digit specify the competing digit. Retain both outgoing borrows and the borrow in $R_r-d$. All three start at zero. The last must end at zero. These simultaneous conditions are necessary and sufficient by positional subtraction. For fixed inputs the outcomes change only at the three borrow thresholds. At equal states supersets of an existing exclusion can be discarded because every continuation adds the same further requirements to either history.

Above the highest free cut the rule repeats with $D_j=0$. Any path between the eight borrow states shortens to at most seven steps by deleting loops, losing at most some naming requirements. It can regain any length at its required exit without adding a requirement. For the three comparisons in the order listed above (first with second, first with third, second with third), use deficit digit 1 and input digits $(L,0),(L-1,0),(0,1)$ respectively. Each repeats the exit state with equal original deviations. Thus testing widths 3 through 9 suffices for the entire table with cut 1 missing. Below the addition there is no borrow. Each required difference of original deviations is $D_j$ plus the difference of background changes. Repeated requirements can use the same digits. With only cut $s+1$ free there are at most two such lower conditions, at $s-1$ and everywhere below it. This explains why starts 0, 1 and 2 cover every start here. This reduction preserves the naming requirements. To count actual histories use `tail_witnesses` at the actual width.

**A ceiling and a single addition answer different questions.** In 1114 through 2712 every ceiling includes 1114. With only 258 merged, exactly 240 individual deficits in that interval cause a conflict. They are $100h+10t+u$ for $h=11,\ldots,19$ or $21,\ldots,26$, $1\le t\le8$ and $u=4,7$. Try 1114, 1115, 1117 with `fixed_deficit`.

To reproduce the elimination, use the actual digit of $d$ at each step of the subtraction. Try the three background choices in the common upper pattern two at a time, and each of ten constant differences across cuts 1 to 3. In that interval only backgrounds 1 then 9 with difference 8 survive. From units upward the successive borrow states are 00, 10, 01, 01, 10, 10. The allowed deficit digits are 4 or 7, then 1 through 8, 1 through 9, 1 or 2, then zero. Intersecting with the interval leaves $15\cdot8\cdot2$ possibilities. At higher places the deficit is zero. Continued borrow on both backgrounds 0 and 1 would require two zero digits with incompatible deviations 0 and 9. Against background 9 the borrowing side requires zero and exact agreement of that deviation forces the other digit to be 9 or 8 respectively. Zero cut difference throughout the high region then excludes any incoming borrow on the other side. These same digits extend every survivor. Thus the criterion holds at every width from five up with these windows.

#### Which changes of reference cancel?

Place the cuts at $j,j+1$ above those at $j+L,j+L+1$. The recovered digit deviation is their alternating sum. Thus a disturbance is invisible there exactly when it has the form row offset plus column offset. Indeed the first three errors prescribe the last as the sum of its two neighbours minus the opposite error. At $L=1$ the middle cut occurs twice. Its two appearances must agree.

This is the same calculation as the [exchanges in the square](#which-twists-can-the-rows-conceal). In a complete rectangular array choose any row and column. Subtract the corresponding row and column entries from each entry and restore the shared corner once. The result vanishes exactly for sums of row and column offsets. For dimensions $n_1,\ldots,n_d$ take a difference from a chosen level on every axis. Expanding the product of these differences leaves the original array plus terms each missing an axis. Conversely every term missing an axis cancels. The residual vanishes on the chosen levels and every assignment off them is possible by taking the array itself zero on those levels. Thus there are exactly $\prod_i(n_i-1)$ free residues after allowing arbitrary sums of terms missing an axis. This works even in composite radix.

**Whose offsets are shared?** For $t$ labelled three-by-three arrays of exchange marks, independent row and column changes leave $4t$ free bits. With the same row and column changes throughout, keep the four corner parities of any tier and all nine differences from it on each other tier. They suffice because any alignment of that tier now aligns them all. They vary freely, hence $4+9(t-1)$ bits are necessary. Two tiers admit 8,192 classes instead of 256. Flipping one entire row on just one tier preserves every separate corner parity but changes the shared arrangement. This concerns the mark arrays with no outside rows fixed. Arithmetic rotation of the carried windows has its own law above.

**Which cut records can occur?** With $N$ digits and a terminal cut, the last $\min(L,N+1)$ reports must vanish. Every label in those suffixes is below $L$. Conversely each earlier report has coefficient one on the digit $L-1$ places beyond its cut and involves only later digits otherwise. The rectangular differences recover exactly those digits relative to the background, with the first $\min(N,L-1)$ deviations free. A single high level can therefore admit no digit reconstruction at all and still reject a proposed report. In decimal at $L=10$ one digit allows only $(0,0)$, never $(1,0)$.

#### Does the argument need a last digit?

Use arbitrary finite windows of a possibly infinite inscription. Each has its own unknown reference $c_W$. Use the cut sums above restricted to that window, with zeros beyond its boundary for this calculation. These are finite sums even when the inscription has no constant tail. The second differences recover $w_{W,i}=x_i-c_W$ for each occurrence in the window. The ordering of the sums may differ between windows. Keep the correspondence of their shared places.

**Try three decimal windows.** AB reads $(0,1)$, BC reads $(0,1)$, CA reads $(0,8)$. All ten choices for A work. Replace 8 by 9. Each window still works, and any two still work together. The three require a change of $1+1+9=1$ modulo ten on return to A. No arrangement fits.

In general, form the incidence graph of windows and their observed places. On every incidence the required difference from reference to digit is $w_{W,i}$ and the reverse difference is its negative. The observations fit exactly when these differences sum to zero around every finite closed walk. Necessity follows by cancellation. For sufficiency assign any residue at one vertex of each connected component. Add the differences along a finite path to each other vertex. Two such paths agree because following one and reversing the other closes a walk. All solutions differ by a common shift per component. The choice of an initial vertex has no effect on the relative values. This applies even to an infinite graph with ordinary choice of representatives. No infinite digit sum was used.

For a finite consistent graph with $V$ vertices including all named places and references, $E$ incidences and $r$ components there are exactly $B^r$ assignments. A known value anywhere in a component fixes its shift. Any spanning forest has $V-r$ incidences whose differences can vary freely. Each of the remaining $E-V+r$ incidences must agree with the path already present in the forest. These conditions are independent since altering just one such incidence changes only its own discrepancy. Repeated contacts count separately. Isolated places count as components. In the [directed-flow scene](../PRESENTATION/PRES_06_FIVE_MASKED_BIASES_DECONVOLUTION_DOSSIER.md#when-is-the-discarded-direction-recoverable), the same forest count is instead the dimension of the invisible circulation after vertex imbalances are known; a constraint on difference records becomes the number of necessary additional flow readings.

In the three windows, the two contacts of CA introduce one new reference and one condition on return. Omitting that window preserves all ten digit assignments when its last reading is 8, yet hides the contradiction when it is 9. Retaining the reference but leaving both its contacts blank also leaves its own offset free. Thus a report redundant for recovering digits can be indispensable for checking compatibility.

If a different right boundary is used for every cut, the second differences need not be local. For instance weights on digits $(0,1)$ with zero reference give reports $(2,1,0)$ in a common window. End the first sum before the second digit and they become $(0,1,0)$. At ten the apparent first deviation becomes 8 instead of 0. The unknown shift of a whole window and a change of membership within it are different freedoms.

### Which digits occur at the complementary boundaries?

Put $r=B-m>0$. The $m$ lower readings at $i/m$ for $0\le i<m$ and the $r$ upper readings at $j/r$ for $1\le j\le r$ occupy exactly the digits listed by the complementary formulas below. At an upper boundary use the digit immediately below it, so one has the repeating maximal digit. For digit $d$ the signed residual is

$$z_d=[r(d+1)]_B-r,\qquad z_d-z_{d-1}=r-Bv(d),$$

where $v(d)=\lfloor r(d+1)/B\rfloor-\lfloor rd/B\rfloor$ and the preceding place is cyclic. Indeed $z_d=rd-B\lfloor r(d+1)/B\rfloor$. At a lower reading this equals $Bi-md$ in $[0,m)$, at an upper reading it equals $rd-Bj$ in $[-r,0)$. The next start is $z_d$ on the lower side or $-z_d$ on the upper side. The sign records the boundary convention. For seven in ten the residuals in digit order are

~~~text
digit       0  1  2   3  4  5   6  7  8   9
residual    0  3  6  -1  2  5  -2  1  4  -3
next digit  0  4  8   3  2  7   6  1  5   9
~~~

The six rotating digits trace $142857$. The upper starts give the repeating thirds $3,6,9$. Zero is a fixed lower start. Seven increments of $+3$ and three of $-7$ cancel. Both increments are odd here. For odd radix they have opposite parity. The upper boundary and zero can coincide modulo one while retaining different digit histories.

#### When is a turn indistinguishable from a complement?

On $142857$ a displacement of three places agrees with $C(d)=9-d$. On 0,3,6,9 continuation fixes each digit and complementation moves all four. Consequently $C$ after three places fixes the six moving digits and exchanges 0 with 9 and 3 with 6. In particular the exchange of 1 and 8 on the seventh says nothing by itself about the treatment of 0 and 9.

For $t>0$ the number of agreements is

$$\gcd(B^t+1,m)+\gcd(B^t+1,r)-2.$$

In an extent $n$, a nonzero residue $x$ qualifies exactly when $(B^t+1)x=0$ modulo $n$. Indeed at an interior fraction away from a digit boundary complementation corresponds to $n-x$. A solution has reduced denominator $q=n/\gcd(n,x)$ coprime to $B$, so it never reaches a boundary. Conversely an initial exact boundary has a fixed exterior continuation and cannot qualify. Away from boundaries the digit identifies the start within its extent. The two exterior representatives exchange under complementation and stay fixed under continuation, hence both subtractions.

All prescribed interior starts qualify together precisely when $B^t=-1$ modulo the least common multiple of their reduced denominators. In twelve with extents five and seven the digits 2,4,7,9 need $t=2$ modulo four. The other six interior digits need $t=3$ modulo six. Every interior digit admits a turn. No common turn works. For odd prime extents this test uses the actual orders. At twin primes $p,p+2$, the same radix $2p+2$ acts by $+2$ and $-2$. Negating a unit start preserves its reduced denominator. Changing stride can change that denominator.

**Exchange the conventions.** Reflection of the fractions interchanges the two boundary conventions and complements every digit. Thus $P_{B-m}=C P_m C$. At each initial exact grid boundary the two descriptions of the same first digit use the same side of that boundary, hence the same exterior continuation. Elsewhere they use the same fraction with opposite conventions. They first disagree when that fraction terminates, by one unit at that place. Later they continue at zero and the maximal digit. Thus at displacement $t$ the number of disagreements is

$$\sum_{n\ \mathrm{in}\ (m,r)}\left(\gcd(B^{t+1},n)-\gcd(B,n)\right).$$

Count both extents, even when equal. The first term counts fractions reaching an integer after multiplication by $B^{t+1}$ and the second removes those already on the initial grid. For 7 and 3 in decimal there is no disagreement. For 4 and 6 the starts 2 and 7 distinguish the conventions. For 2 and 8 the count grows from two to six.

**Where is the difference?** Here read fractional places in increasing order, starting at one. In $0.25000\ldots=0.24999\ldots$ one unit at place two equals the entire maximal tail after it. Subtracting each inscription's own eventual digit modulo ten leaves deviations $(2,5,0,\ldots)$ and $(3,5,0,\ldots)$. The printed 2 is unchanged. It is the only place where the deviations differ. At a general branch $k$ the change is $+1$ before $k$ and zero thereafter. At the branch the decrement cancels the reference change. Thus $0.5000\ldots$ and $0.4999\ldots$ agree even at all cuts.

In any window of deviations with an unknown additive offset, a shift constant throughout the window disappears. The two inscriptions therefore separate precisely when a measured window crosses the branch, or a calibrated deviation in the unchanged prefix is available. For overlapping windows with free offsets, each connected component admits one common shift. For weighted cuts the change at cut $j$ (numbered from zero) is the sum of the label weights on the first $\max(k-1-j,0)$ positions modulo $B$. The same component test now applies to those sums. A crossing alone need not survive this weighting.

After $t$ places the fixed count is $\gcd(B^t-1,m)+\gcd(B^t-1,r)$ and the number of attained positions is $m/\gcd(B^t,m)+r/\gcd(B^t,r)$. On each side multiplication by $B^t$ modulo its denominator $n$ has $\gcd(B^t,n)$ inputs per attained value, and the fixed positions solve $(B^t-1)x=0$ modulo $n$. The upper side represents residue zero by $r$. In radix sixteen with seven lower starts the fixed digits are $0,5,10,15$ with signed residuals $0,-3,-6,-9$. At width twenty with fourteen lower starts, digits ten apart agree from the next place onward. In general $z_d=z_e$ precisely when $d-e$ is divisible by $B/\gcd(B,m)$, the same classes that occur in the translated measurements below.

## What the positions outside the quotient image determine

For $0<m<b$ and $0\le x<m$, write $bx=mq+r$ with $0\le r<m$. The complementary positions in increasing order are $\lfloor(bj-1)/(b-m)\rfloor$, for $1\le j\le b-m$. Indeed the number of occupied positions strictly below $i$ is $\lceil mi/b\rceil$, leaving $\lfloor(b-m)i/b\rfloor$ others. At seven in ten, $3,6,9$ are all available as measuring positions. The full quotient and remainder grid has 70 cells and seven attained. Restricting both axes to 0 through 6 hides $(7,1)$ and $(8,4)$. A grid of starts and remainders instead has all seven in 49 cells.

**When the complementary places are the measuring positions.** There is a stronger use of the ranks than listing them. At width $b$ with $0<m<b$ put $g=\gcd(b,m)$, $n=b/g$, $k=(b-m)/g$. The complementary indicator is $v(i)=\lfloor k(i+1)/n\rfloor-\lfloor ki/n\rfloor$. For loads $x_i$ of total $N$ let $Y_t=\sum_i v(i+t)x_i$. At each translate suppose both $Y_t$ and $N-Y_t$ have the same additive error. It may vary arbitrarily between translates. Their difference $C_t=2Y_t-N$ survives. This agreement of the errors is a hypothesis about the observation.

Group the counts at addresses congruent modulo $n$ into $X_j$. Choose $h$ with $hk\equiv1\pmod n$. Then

$$\sum_{t=0}^{n-1}C_t=(2k-n)N,\qquad C_{t+h}-C_t=2(X_{-h-1-t}-X_{-h-t}).$$

Each address is counted $k$ times in one period. Increasing the argument of $\lfloor ki/n\rfloor$ by $h$ adds a constant plus the indicator of $i\equiv-h\pmod n$. Taking its consecutive difference proves the second identity. All adjacent differences together determine the $X_j$ up to a common addition. The first identity fixes that addition unless $2k=n$. In that exceptional case every common addition survives and an independent total suffices. Redistributing inside a congruence class is invisible. Conversely these changes exhaust the ambiguity. With independently changing errors on the complementary measurements the cancellation itself can fail.

At ten the three positions $3,6,9$ give $h=7$ and every load is determined. Omitting these three positions from the measurement would discard the very calculation that identifies the whole. The same initial pattern at width thirteen has four complementary ranks for $m=9$. At width twenty and $m=14$ the pattern repeats and only the sums at addresses ten apart are determined. Scaling numerator and denominator preserves their ratio while changing what the measurements recover.

**The inscription as a partial observation.** Take $9,2,7,4,3,5,1,8$. This time use one occurrence per printed label as a test population. Retain the differences at precisely the printed labels. This assigns no timing to the inscription. It gives

$$(-4,-2,-4,-2,-6,-2,-2,-2).$$

Suppose the receiving description has only those labelled differences. There is no implied count at 0, no bound of one at a place and no given total. Every compatible nonnegative integer population in address order is

$$x=(0,1,1,1,1,1,0,1,1,1)+u(-1,-1,-1,0,1,1,1,0,0,0)+v(-2,-2,-2,1,0,0,0,1,1,1).$$

Substitution shows both variations preserve all eight differences. They are independent and exhaustive because the ten rows are invertible by the preceding calculation. Integrality follows at addresses 6 and 3. The inequalities reduce to $u\ge0$, $v\ge-1$ and $u+2v\le0$. Hence there are exactly four possibilities, $(0,0),(0,-1),(1,-1),(2,-1)$. Their totals are $8-2v$. Knowing the total eight uniquely selects the original population. Prescribing vacancy at 0 leaves two. Prescribing one occupant at 0 uniquely selects the population with one also at 6. Leaving the observation at 0 blank imposes neither condition. Reporting the numerical difference zero at 0 is incompatible with all four, since the possible reports there are $-4,-10,-8,-6$ respectively. Thus a blank, a vacancy, a zero and the occurrence of the numeral 0 have verifiably different effects on the same example.

**What if those same occurrences share a different phase?** Apply the digit continuation above to each occurrence in the four populations. This is an additional experiment. No phase is implied by the inscription. With a common shift of 1 through 5 places, the two original contrasts at 9 and 5 suffice even when the shift is unknown.

| Counts at 0 through 9 | Shift 1 | Shift 2 | Shift 3 | Shift 4 | Shift 5 |
|---|---|---|---|---|---|
| 0111110111 | −4,−2 | −4,−2 | −4,−2 | −4,−2 | −4,−2 |
| 2330110000 | 2,2 | −6,−6 | 2,−2 | −4,−4 | 6,0 |
| 1220221000 | 0,−2 | −8,−2 | 0,−2 | −4,−6 | 0,2 |
| 0110332000 | −2,−6 | −10,2 | −2,−2 | −4,−8 | −6,4 |

No entry appears in different rows. In contrast, **every row permits −4 at 9 and −2 at 5** if the shifts can differ. In the second row these require shifts 4 and 3. Admitting shift zero also makes the original readings possible for all four populations. At shift four the first and third populations agree on every printed contrast except the one at 5.

The inclusion-minimal selections among the eight printed positions for a shared nonzero shift are $\{5,9\},\{1,4,5\},\{2,4,5\},\{4,5,8\},\{5,7,8\}$. To reproduce the comparison, retain each population and shift together and discard a selection whenever distinct populations have equal selected values at any of their allowed shifts. See [the executable checks](../tests/test_recovery.py) for all 256 selections and the [window calculation](../methodologies/general_mathematics_continuum.py) for the arithmetic.

**Which occurrences does a complete carry record identify?** The seven rows in [the carry table](NUM_11_REPTEND_CARRY_AND_RADIX_DILATION_DOSSIER.md) use the six repeating blocks of $x/7$ for $x=1,\ldots,6$, with zero blocks at the outer indices 0 and 7. Row $r$ adds the blocks indexed by $r$ and $r+1$ before carrying. For $r=1$ the columns of $142857+285714$ sum to $(3,12,7,15,6,11)$. Three occurrences of $142857$ give $(3,12,6,24,15,21)$. Both displays are $428571$ with zero wrap. Their carries are $(0,1,0,1,0,1)$ and $(0,1,0,2,1,2)$. Even a correct multiplier does not specify the occurrences.

Here is a simultaneous determination for any finite multiplicities $x_i$ at starting residues $0\le i<m$, base $b\ge2$. Let $r_{ij}$ be the least nonnegative residue of $i b^j$ modulo $m$. Write $S_j=\sum_i x_i r_{ij}$ and $S_j=m c_j+R_j$. Use ordinary remainders for $R_j$, or the representative $m$ for zero throughout a repeating block of nines in decimal. Then the raw column $u_j$ and displayed digit $a_j$ satisfy

$$u_j=\frac{bS_j-S_{j+1}}m,\qquad a_j=\frac{bR_j-R_{j+1}}m,\qquad u_j-a_j=b c_j-c_{j+1}.$$

These follow by summing the division identities. No starting carry has to be supplied. A cyclic block requires the phases to return. With $b=10,m=7$ the third row index $r=3$ has $S_j=7$ throughout. Choosing $R_j=7$ gives six nines with zero carries. Choosing $R_j=0$ gives six zeros with carry one everywhere. The wrap retains the difference in integer value.

**The full inverse at seven.** Suppose all six labelled $S_j$ are known, equivalently the carries and total remainders with the convention specified. Phases three apart have sum $7N$, where $N$ counts nonzero starts. Their differences are the following matrix applied to $(x_1-x_6,x_2-x_5,x_3-x_4)$ in that order.

$$\begin{pmatrix}-5&-3&-1\\-1&5&-3\\-3&1&5\end{pmatrix}.$$

Indeed the multipliers are $1,3,2$ followed by their negatives modulo seven. The determinant is $-196$. Thus the whole ambiguity consists of redistributing complete complementary contributions and varying $x_0$ freely. More precisely, the three differences $d_i$ must be integral and the three sums of opposite counts have the form $|d_i|+2p_i$. The $p_i$ are arbitrary nonnegative integers of total $P=(N-\sum_i|d_i|)/2$. For consistent data the number of nonzero-start populations is $\binom{P+2}{2}$ by counting these allocations. For $S_j=7$ there are three. For $S_j=7P$ there is no bound on the ambiguity as $P$ increases.

Even collecting every base at this modulus cannot distinguish these allocations. A multiplier divisible by seven contributes zero and every other multiplier permutes the six residues compatibly with negation. Compare the translated sums $S(t)=\sum_i x_i((i+t)\bmod 7)$. With $N_*=\sum_i x_i$ including zeros, $\sum_t S(t)=21N_*$ and $S(t+1)-S(t)=N_*-7x_{6-t\bmod 7}$. Every count is present in these simultaneous equations. In particular $7x_0=N_*+S(6)-S(0)$. At that boundary an occurrence at zero changes the difference even though it contributes zero to every unshifted multiplication. This is the unit-change calculation for the floor sections in [Nominal](../NOMINAL/NOMINAL_DOSSIER.md).

**What all prime powers still miss.** Allow finite populations of signed integer starts, with repetitions. For modulus $m\ge1$ and integer multiplier $b$ retain the sum $S_m(b)=\sum_x [bx]_m$, where brackets give the least nonnegative residue and the sum includes every occurrence. A start $a$ and a start $-a$ together contribute zero if $m$ divides $ba$, and $m$ otherwise. Thus $\{1,-1,6,-6\}$ and $\{2,-2,3,-3\}$ give identical sums for every multiplier at every prime power. At modulus six and multiplier one the sums are six and twelve.

The loss has no fixed order. Take any $n\ge1$ distinct primes. For each subset use the product of its members (empty product one) with both signs. Put the even subsets in one population and the odd subsets in another. These populations agree for every multiplier whenever $m/\gcd(m,b)$ omits any one of the primes. Toggling that prime reverses the subset parity without affecting the divisibility test. This holds even if the modulus contains further primes or repeated factors. With the whole product as modulus and a multiplier coprime to it, only the full subset contributes zero. The sums differ by exactly the modulus. Adding any common population, however asymmetric, preserves every agreement and this difference. Each signed contribution to the sum of residues is zero or one full width when combined with its negative. The next inverse allows unrelated multiplicities at every sign.

**A single base over all widths.** Fix any integer $b\ge2$. The labelled sums $S_m(b)$ over all widths determine every nonzero signed multiplicity. Let $p_j,n_j$ be the counts at $j,-j$ for $j>0$. For all sufficiently large $m$,

$$S_m(b)=A+mL,\qquad A=b\sum_{j>0}j(p_j-n_j),\quad L=\sum_{j>0}n_j.$$

Thus the eventual affine function determines $A,L$. Define a finitely supported signed list $w$ with $w_{bj}=p_j$, $w_{bj-1}=-n_j$, and all other entries zero. These addresses are positive and disjoint. Integer division, including exact multiples on the negative side, gives

$$\frac{A+mL-S_m(b)}{m}=\sum_{k\ge1}w_k\lfloor k/m\rfloor=\sum_{\ell\ge1}T_{\ell m},\qquad T_r=\sum_{k\ge r}w_k.$$

Indeed $[-bj]_m=m-bj+m\lfloor(bj-1)/m\rfloor$. The sums over multiples determine the tails uniquely. A largest differing tail would give a differing sum at that very index. Their successive differences give $w$. Even the order of a reconstruction is dispensable. The multiples of $b$ and their immediate predecessors distinguish the signs. At multiplier one this distinction can fail. Starts $1,-2$ and starts $0,-1$ agree at every width, including in total size.

An arbitrary number of zeros is invisible throughout. For known size $N_*$ the zero count is $N_*-\sum_{j>0}(p_j+n_j)$. With a known bound $|x|\le K$, widths through $bK+2$ suffice, since the last two give the affine function. Without a bound, every finite family admits an extra nonzero start divisible by all its moduli. Even with known positive size, translating a start by their common multiple leaves all those reports unchanged. The result concerns sums on one fixed population. Compare the [signed additions](../RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#what-all-carry-measurements-recover-without-a-given-total). A repeated intermediate value there can disappear from every carry because its input and result counts agree. The same cancellation in a balanced collection of steps retains the transfers.

**What each occurrence excludes.** At every occurrence with digit $i$, retain the ten truth values $[i\ne d]$, one for each decimal reference $d$. Exactly nine hold. The remaining place is the occurrence's own address. This is a ten-bit record even before adding context. It has ten possible words for a single known decimal digit. Ten independent binary choices would have $2^{10}$ words. Those are different claims. At a place of unknown occupancy the record itself is undecided. A recorded 0 differs from all nine other digits.

For an alphabet of size $b>1$, let $x_d$ count occurrences at $d$ and $N$ count all occurrences. The column totals of these exclusions satisfy

$$E_d=N-x_d,\qquad \sum_d E_d=(b-1)N.$$

Thus the complete exclusion totals determine all the counts. They need no selected reference. For the eight printed occurrences, in decimal address order the totals are $(8,7,7,7,7,7,8,7,7,7)$. Every occurrence excludes both 0 and 6. The four populations above arose after discarding these incidences and retaining eight different measurements. Even keeping just the requirement that each printed label occur eliminates the other three populations in that experiment. All three have zero at 3. The inscription by itself does not prohibit additional unprinted occurrences in a larger population.

**What can be additional to the ten fields?** If a digit records the units place of a signed integer $x=i+10k$, the same ten fields allow every integer $k$. Even the parity of $x$ follows from the digit, but its sign need not. Keeping the fractions of $x$ at three and seven on this occurrence distinguishes exactly 21 possibilities for $k$ modulo 21. Indeed $10$ is invertible at both widths. The combined record distinguishes 210 residue classes. Every class still permits both strict signs. Zero occurs in one class that also contains $210$ and $-210$. The joint membership in a class, sign and equality to zero imposes constraints on which further fields coexist. Changing $x$ by $210$ preserves all three residues but adds $21,70,30$ to the respective quotients at ten, three and seven.

**Sign, parity and the fractions on the same occurrences.** Where the addresses are integers, attach to each contact the signed difference $s=i-d$. Its sign, parity and the statement $s\ne0$ coexist. Zero is even and has neither strict sign. Negation preserves parity and exchanges the strict signs. The decimal reflection $i\mapsto9-i$ reverses the parity of an individual digit, yet reflecting both participants preserves the parity of their difference. A change of the reference alone has its own effect. For example from digit 6 the references 3 and 9 give opposite odd differences, and 0 gives a positive even one.

For every positive width $m$ put $s=mq_m+r_m$, $0\le r_m<m$, and $t_m(s)=r_m/m$. For the fractions at seven and three the division identities give

$$3r_7-7r_3+4s=21(q_3-q_7).$$

For every width the two orientations obey

$$t_m(s)+t_m(-s)=[m\nmid s],\qquad q_m(s)+q_m(-s)=-[m\nmid s].$$

Here $q_m(s)$ denotes the quotient at $s$. These follow by division of $-s$, including the integral boundary. At zero remainder both fractional parts vanish. The endpoint $1-0=1$ is a different representative from the fractional part zero. For $s=3$ the fractions at seven contribute $3/7$ and $4/7$, those at three contribute zero in both orientations, and the parity fraction is $1/2$ in both. For $s=-3$ the seven fractions exchange. For $s=0$ they all vanish. At $s=7$ the seven fractions vanish but the three fractions sum to one. At $s=21$ both vanish despite a positive displacement. The full quotients still distinguish it from zero.

**Recovery with the original places fixed.** Sum the two fractional contributions on each occurrence relative to a given residue $a$ at width $m>1$. The result $E_{m,a}$ counts the occurrences outside that residue. Every occurrence contributes to $m-1$ exclusions. Hence the sum over $a$ gives $(m-1)N$ and the remainder counts are $N-E_{m,a}$. This argument compares both directions of one contact. Independent records of presence alone need not identify their multiplicities.

Seven and three together leave precisely one freedom on decimal counts. The populations supported once each on $0,1,2$ and on $7,8,9$ have identical remainder counts at both widths. At seven the possible differences are confined to the transfers between $i$ and $i+7$ for $i=0,1,2$. At three these transfers form a circuit through all three residues, so their amounts must agree. Since seven is odd, the common transfer changes the even count by one unit per unit transferred. Parity determines it. The occurrence at zero is therefore determined too, without any change of the starts.

There is an integral inverse using ten exclusion totals. Keep both parity exclusions, any two at three and any six at seven. The parity exclusions sum to $N$. Complete the other rows by their known sums. To see integrality, first solve the seven counts by assigning the loads at residues 0, 1, 2 to their lower addresses. The discrepancies at three have sum zero. They are corrected by integer transfers along the circuit, since one may route every surplus to a deficit. The remaining parity discrepancy is corrected by the common transfer with coefficient of absolute value one. Check all counts for nonnegativity. These ten scalar measurements are minimal among integer linear measurements on unrestricted nonnegative decimal populations. Fewer have a nonzero rational kernel vector. Clearing denominators and separating its positive and negative parts gives two populations with the same measurements. This minimality concerns population totals. It gives no lower bound of ten independent bits for the name of a digit.

**What changes with the alphabet and the signed range?** For a known interval of $B$ consecutive integers, encode a difference of populations as a polynomial with exponents $0,\ldots,B-1$ relative to the lower end. For any nonempty finite set of widths $m>1$ put

$$L(z)=\mathrm{lcm}_m(z^m-1),\qquad D=\deg L.$$

Agreement of every exclusion total is equivalent to divisibility by $L$. Indeed reduction modulo $z^m-1$ sums coefficients in each residue class, with a common change of labels for the lower end. Divisibility by every factor is exactly divisibility by the least common multiple. Consequently the dimension of the invisible differences over the rationals is $\max(0,B-D)$. The monic polynomial $L$ has integer coefficients by cyclotomic factorization, so its translates give integer differences as well. At $B=D+1$, write $L=\sum_i a_i z^i$. The populations $\max(a_i,0)$ and $\max(-a_i,0)$ have identical reports and differ at the leading coefficient. Neither the order of the measurements nor a preferred zero of the interval enters this test.

For widths $2,3,7$ the degree is ten. At eleven places the populations with counts $1,2,2,1$ on $0,1,2,3$ and the same counts on $7,8,9,10$ agree in every row. Their difference is $(1-z^7)(1+z+z^2)(1+z)$. If the association of the residues on each occurrence survives, the same three widths distinguish 42 consecutive positions, since a common difference must be divisible by 42. At 43 there is a repeated address. Complete rows separately and complete incidence together have different ranges.

For coprime $W>M>1$ with $\mu=W-M>1$, the widths $W,M,\mu$ are pairwise coprime. Their root sets share just 1, giving $D=2W-2$. For $10,7,3$ parity is already contained in width ten. On the nineteen signed addresses $-9,\ldots,9$ the sole undetected direction is proportional to

$$(1-z^{10})(1+z+\cdots+z^6)(1+z+z^2).$$

The first block occupies the negative side and the second the positive side. Each has mass 21. Neither touches zero. Hence the count at zero is fixed even while the signed distribution varies. A count of positive occurrences removes the entire ambiguity. At $16,9,7$ the corresponding threshold is thirty places. Changing the widths, the permitted signs or the association of reports changes what is determined.

**Refraction across changes of description.** A single collection of occurrences can have different coincidences, exclusions and directions under different conditions. We use refraction here for that dependence, reserving optical predictions for a specified propagation law. The relation among the descriptions can itself be the unknown. Let $S$ be the admitted situations. Each may carry its own participants, allowed contacts, coordinates and correspondences. For every supplied observation let $p_i$ give its record on $S$, including any relevant status. For evidence $y_i$ retain the whole intersection of the inverse images. Include a missing measurement as a restriction only when the mechanism of its absence is evidence.

For any further description $q$, a record $z$ is excluded exactly when

$$q^{-1}(z)\ \subseteq\ \bigcup_i\{s:p_i(s)\ne y_i\}.$$

This follows by taking complements in $S$. The right side keeps all reasons for exclusion, including overlaps. The same proof uses arbitrary admissible subsets in place of equalities and arbitrary families, with no fixed number of tessellations. A complete list of the exclusions in the target recovers its support. It does not count how many ways a permissible outcome occurs. If an outcome is possible, a condition $A$ is forced there precisely when no compatible occurrence lies outside $A$. It is undecided when both kinds of witness remain. Projecting the complement alone can therefore give a misleading answer.

There is an exact test for carrying *every* exclusion through a change of tessellation. Let $p,q$ label the cells containing each situation, restricting both ranges to attained cells. Put $C_z=p(q^{-1}(z))$. For a set $U$ of old cells the new cell $z$ admits membership in $U$ if $C_z$ meets $U$ and forces it if $C_z\subseteq U$. Thus taking possible images commutes with every complement precisely when every $C_z$ is a singleton. A mixed cell proves necessity by choosing just one of its old labels. A singleton proves sufficiency by direct membership. In both directions this requires the same partition up to renaming. When the test fails, the nonempty intersections of the cells are the coarsest refinement that retains both memberships. Any preserving cell must sit inside one of those intersections. The argument applies to any family by retaining each jointly attained assignment. Overlapping covers work by retaining the full set of memberships at each occurrence, including no membership. Counts, timing and identity require the corresponding witnesses within these intersections.

For instance with decimal labels read by residue modulo seven, 0 and 7 coincide. The image of the digits other than 0 still contains residue zero. A digit at residue zero that is also outside residue one modulo three cannot be 7. It must be 0. The exclusions have to refer to the same occurrence. The complementary reports at seven and three considered separately in the population calculation lose this association.

A second example changes the base in the division of one by seven. The same starting remainder 1 gives digit 1 and next remainder 0 at base seven, digit 1 and next remainder 1 at base eight, digit 1 and next remainder 3 at base ten. At the first interface the identical visible digit accompanies termination, indefinite repetition or a six-place cycle. The permitted continuations come from the new remainders and the continuing base. In particular, each of the bases eight and ten has four invertible digits. Their sets are $\{1,3,5,7\}$ and $\{1,3,7,9\}$. Five stays a digit and loses invertibility. Nine gains eligibility as a digit. Every invertible digit squares to 1 modulo eight, whereas 3 squares to 9 modulo ten. No bijection can preserve their multiplication. A count of four in each base hides that exclusion.

**The counts themselves as numerals.** Take the four populations allowed by the eight differences, labelled $A,B,C,D$ by their respective loads $(0,0),(2,0),(1,1),(0,2)$ at addresses 0 and 6. Keep each count at 0 and 6 as a written digit in its own right. These are eight occurrences with values $(0,0;2,0;1,1;0,2)$. Four are written zeros. A vacant place has contributed an actual numeral. The other eight decimal addresses in each description retain their loads. This comparison concerns alternative records, without assuming that four populations occurred together.

Let $v_e$ be the digit on occurrence $e$. For every ordered choice of occurrences $e,f$, including coincidence, every relative displacement $h$ and every reference $d$ modulo ten, record

$$[\,v_f-v_e+h\not\equiv d\pmod {10}\,].$$

There are $8^2\cdot10^2=6400$ truth positions and 5760 exclusions. Separate offsets on the two occurrences enter through their difference. For a change of direction or scale substitute the actual transformed values for $v_e,v_f$. This is one explicit field of comparisons. Its size is no assertion of independence or preferred encoding. For any number of occurrences with independent decimal values the complete relative record determines them up to a common translation. Indeed the missing exclusion at $h=0$ gives each difference. Equal differences force all changes of value to agree. Conversely a common translation cancels in every difference. Thus for eight unrestricted values there are $10^7$ distinct relative records. Exactly 24 bits are necessary and sufficient for an arbitrary fixed-length binary index since $2^{23}<10^7\le2^{24}$. Including the direct exclusions distinguishes all $10^8$ assignments. With the four descriptions already specified, these counts describe the comparison language, not further independent uncertainty in their values.

**A simultaneous packing test.** For each record $j$ let $g_j(d)=a_jd+h_j$ modulo ten. Transport all its addresses by $g_j$. Also place its two written digits by this same rule, retaining their roles. A written count 0 may be repositioned. The number of occupants it describes never changes. Coupling the two placements is a testable extra condition. Across the four overlays let $P_d$ count occupants at $d$ and $V_d$ count written digits there. Their totals are 38 and 8. Compare the sums of squares $P=\sum_d P_d^2$ and $V=\sum_d V_d^2$. A common change of chart permutes both totals, so every relative arrangement has exactly one description with $g_A$ the identity. This removes no relational distinction for these costs. Keep the common transformation too when an absolute reference matters.

| Permitted multipliers | Relative arrangements | Least simultaneous costs $(P,V)$ | Number at each |
|---|---:|---|---|
| $1$ | 1000 | $(148,16)$ and $(150,12)$ | 1 each |
| $1,9$ | 8000 | $(148,12)$ | 2 |
| $1,3,7,9$ | 64000 | $(146,12)$ | 3 |

Here a cost survives if no other lowers at least one without raising the other. Each row includes all translations. For a reproducible enumeration, for each choice of three maps from the indicated set form

$$P_d=x^A_d+\sum_{j=B,C,D}x^j_{g_j^{-1}(d)},\qquad V_d=\sum_{j=A,B,C,D}\sum_{i\in\{0,6\}}[g_j(x_i^j)=d].$$

Count the resulting cost entries and remove exactly the dominated ones. The three maps vary freely, which exhausts the stated competitors. The first row has incompatible minima. In the last row take $g_B(d)=d+1$, $g_C(d)=d+4$, $g_D(d)=7d+2$. The loads are $(4,3,4,4,4,4,4,4,3,4)$. Equalizing integer loads gives the lower bound 146. For the eight numerals, the repeated 0 in $A$ and repeated 1 in $C$ force at least two coincidences, giving the lower bound $8+2\cdot2=12$. The example attains both. No wider class of permutations preserving these repetitions can lower either cost. The number of ties depends on the allowed maps. Holding the original absolute observations fixed would be another problem. Of the forty affine maps on a single row only the identity and $d\mapsto6-d$ send each of these four populations to a member of the same family. The latter interchanges $B,D$ and fixes $A,C$. Requiring the original named occurrences further restricts the comparison.

Require the four original alternatives to remain available exactly once while the absolute observations stay fixed. Testing each of the forty maps on each row gives only the same two choices per row. The choices on $B,D$ must agree to avoid losing a row. This leaves eight assignments, with $P=218$ throughout. The placements of the two zeros in $A$ either coincide with the placements of zeros in $B,D$ or avoid them. The repeated numeral in $C$ goes to 1 or 5. Thus four assignments have $V=24$ and four have $V=16$. If all eight numerals can move independently instead, eight distinct positions give $V=8$ in $10!/2!$ ways. These different minima specify exactly which relationships the freedom to displace has cost.

There is a further test that a list of distinct placements misses. On any finite set of places with permitted sets $U_e$ for each labelled occurrence, the coefficient of $\prod_d z_d^{n_d}$ in

$$\prod_e\left(\sum_{d\in U_e} z_d\right)$$

counts placements with precisely those loads when choices are independent. An exclusion removes a term. A blank with no placement restriction leaves all terms. A written zero with a fixed address contributes its own factor. With shared maps, sum the monomials of the allowed joint assignments instead. Each exponent is the total of contributions to that place from the same assignment. Independent multiplication after forgetting shared conditions invents placements. This is why the allowed motions and the exclusions belong to the packing problem itself.

Does the bound 16 come from the eight reports? Allow any permutation of the addresses within each row, still moving its written numerals by the same permutation. Keep the original four solutions exactly once. Now $P=218$ and the minimum of $V$ falls to 12. In row order the placed numerals can be $(6,6),(1,0),(4,4),(3,2)$. This keeps each population unchanged. The same printed digit need not have the same new address across different rows. A single permutation shared across all rows would preserve $V=24$.

For an exact count, a source row $x$ can go to $y$ precisely when their load multisets agree. Only $B,D$ can exchange. A mark of value $v$ must land at some $i$ with $y_i=x_v$. Equal marks within a row have the same image and distinct ones have distinct images. The permitted choices number $2,2,4,10$ respectively for either matching of rows. For each choice complete the permutation freely within equal-load classes. The numbers of completions are $40320,240,288,48$ respectively, by multiplying the factorials of the remaining class sizes. Of the $2\cdot2\cdot2\cdot4\cdot10=320$ choices, 32 attain 12. To see this with rows fixed, the zeros in $A$ must go to 6 to avoid the forced 0 in $B$. The marks of $B,D$ drawn from $\{1,2\}$ must occupy different positions. This leaves 4 or 5 for the repeated mark of $C$ and four choices for the zero of $D$. This gives sixteen choices. The common permutation $d\mapsto(6-d)\bmod 10$ preserves $V$, exchanges $B,D$ and is its own inverse. Hence there are exactly sixteen choices with rows exchanged as well. In all, 4,280,706,662,400 of the 42,807,066,624,000 admissible permutations minimize $V$. This test preserves the observed solutions. Preserving the arithmetic of every possible input would require further conditions.

## 1. Five Scaling Axes Converging on Slice Index `s = N + m - 1`

Across the verified equation domains, numerals act simultaneously as coordinates along **five interacting scaling axes** tied to the slice parameter **`s = N + m - 1`**:

1. **Scale / Slice Scaling (`s = N + m - 1`, $2^s$, $L(s) = (s+2)2^{s-1}$, $B(s) = s 2^{s-1}$, $\alpha_i = \nu(i) + 1$)**:
   - Incrementing $s \mapsto s + 1$ doubles the number of binary profiles from $2^s$ to $2^{s+1}$, expanding total slice terms to $L(s) = (s+2)2^{s-1}$ and cumulative start index to $B(s) = s \cdot 2^{s-1}$.
   - Within slice $s$, shifting every bin by `+1` (`NUM_01`, $\alpha_i = \nu(i) + 1$) maps weak compositions of $N = s - k$ into $m = k + 1$ parts bijectively onto strictly positive compositions of $s + 1 = N + m$ ($\binom{N+m-1}{m-1}$).
2. **Phase / Cut Scaling ($h \in \{0, 1, \dots, m\}$, $D(h) = 2A(h) - N$, $\nu(m-h) = (D(h) - D(h-1))/2$)**:
   - Sweeping the cut $h$ from left boundary $h = 0$ ($D(0) = -N$, `NUM_00`) to terminal boundary $h = m$ ($D(m) = +N$) scales suffix mass $A(h)$ against complementary prefix mass $N - A(h)$ by **`2`** (`NUM_02`), guaranteeing integer half-increments $\nu(m-h)$ and $|\det T_m| = 2^{m-1}$.
3. **Quotient-Gap Space Scaling ($y_x = x + \#\{z \in !V : z < y_x\}$, `(m, B) = (7, 10)`)**:
   - For `(7, 10)`, the 10 decimal digits `0..9` partition into:
     - **7 Attained Quotient Digits ($V = \{0, 1, 2, 4, 5, 7, 8\}$, $\det X = 7$)**: $q_r = \lfloor 10r/7 \rfloor$ shifts index $x \in \{0..6\}$ by the exact count $\beta_{7,10}(x) \in \{0, 1, 2\}$ of omitted gaps below it (`0,1,2` by `0`; `4,5` by `+1`; `7,8` by `+2`).
     - **3 Omitted Gap Selectors ($!V = \{3, 6, 9\}$, $\det Y = -3$, $Y^{-1} = -X^{-1} + J/21$)**: sitting at gap steps $z_r = q_{r+1} - q_r - 1 = (0,0,1,0,1,0,1)$ (7-bit seats `{3, 5, 7}`, syndrome `1`, parity-extended word `170`, truth word `2`).
4. **Temporal Carry & Orbit Scaling ($u_j = a_j + 10 c_j - c_{j+1}$, $T^6 = I$, $N = T^3 + I$)**:
   - Under the order-6 `[8,4,4]` truth action $T = (13, 3, 10, 2)$, truth word `2` orbits through `2, 3, 14, 11, 12, 8` while nilpotent residual $N = T^3 + I$ ($N^2 = 0$, $\mathrm{im}\,N = \ker N = \{0, 6, 9, 15\}$) cycles through `9, 15, 6, 9, 15, 6`.
   - Across the 7-row cyclic reptend table for `W = 142857`, raw vectors $u_j = a_j + 10 c_j - c_{j+1}$ satisfy $\mathrm{val}_{10}(u) = \mathrm{val}_{10}(a) + c_0(10^6 - 1)$, telescoping interior carries $c_1..c_5$ to zero unless $c_0 = 1$ emits $Q = 999999 = 7W$.
5. **7-Bit Hardware Complement & Unimodular 16-Address Matrix (`'0'..'9'` $\leftrightarrow$ `'O'..'F'`, `integer_h_prime_matrix()`)**:
   - Under `0x7F ^ c`, `'0'..'9'` (`0x30..0x39`) invert in reverse order onto `'O'..'F'` (`0x4F..0x46`): `'0' ^ 'O' = 0x7F`, `'7' ^ 'H' = 0x7F`, `'8' ^ 'G' = 0x7F`, `'9' ^ 'F' = 0x7F`.
   - Over `labels = (1, 2, ..., 15, 0)`, `integer_h_prime_matrix()` joins 4 bit rows, 6 prime valuations ($p = 2, 3, 5, 7, 11, 13$), and 6 explicit residual rows `(9, 10, 12, 14, 15, 0)` into a unimodular $16 \times 16$ integer matrix ($|\det| = 1$).

---

## 2. Master Navigation Table of All 12 Numeral & Radix Dossiers

| # | Numeral ID & Dossier Link | Symbol / ASCII | 7-Bit Bitwise Complement (`0x7F ^ c`) | $C_9(x) = 9-x$ & `(7,10)` Status | Primary Anchor Scenes & Metrics |
|---:|---|---|---|---|---|
| 1 | [`DIGIT-0`](NUM_00_ZERO_VACUUM_APEX_AND_SEAM_DOSSIER.md) | `0` ([`DIGIT-0`](NUM_00_ZERO_VACUUM_APEX_AND_SEAM_DOSSIER.md), `0x30 = 48`, $s=0$ origin slice, $D(0) = -D(m)$, `123456789ABCDEF0` slot 15, $H_{16}$ col 15) | `'0'` (`0x30`) $\leftrightarrow$ `'O'` (`0x4F`, [`LAT-O`](../FIELDS/01_RELATIONS/LAT_O_DOSSIER.md)) | $C_9(0) = 9$; Attained in $V$ | `interaction_constitution:empty_source_not_zero, interaction_constitution:alphabet_encoding_return, interaction_constitution:holonomy_not_emission` ($\lvert K\rvert=5,\; \lvert H(p)\rvert=(2, 3),\; \lvert N(R)\rvert=5$) |
| 2 | [`DIGIT-1`](NUM_01_ONE_UNIT_ATOM_AND_CARRY_SEAM_DOSSIER.md) | `1` ([`DIGIT-1`](NUM_01_ONE_UNIT_ATOM_AND_CARRY_SEAM_DOSSIER.md), `0x31 = 49`, $\alpha_i = \nu(i) + 1$, `142857` lead, $H_{16}$ col 0) | `'1'` (`0x31`) $\leftrightarrow$ `'N'` (`0x4E`, [`LAT-N`](../FIELDS/02_LOGIC_AND_COMPOSITION/LAT_N_DOSSIER.md)) | $C_9(1) = 8$; Attained in $V$ | `interaction_constitution:alphabet_encoding_return, interaction_constitution:admission_joint_parameters, interaction_constitution:dependent_constants` ($\lvert K\rvert=117,\; \lvert H(p)\rvert=(1, 2),\; \lvert N(R)\rvert=7722$) |
| 3 | [`DIGIT-2`](NUM_02_TWO_BINARY_DOUBLING_AND_PARITY_DOSSIER.md) | `2` ([`DIGIT-2`](NUM_02_TWO_BINARY_DOUBLING_AND_PARITY_DOSSIER.md), `0x32 = 50`, $D(h) = 2A(h) - N$, `2*nu_{m-h} = D(h)-D(h-1)`, $\lvert \det T_m\rvert = 2^{m-1}$, $H_{16}$ col 1) | `'2'` (`0x32`) $\leftrightarrow$ `'M'` (`0x4D`, [`LAT-M`](../FIELDS/05_NOTATION/LAT_M_DOSSIER.md)) | $C_9(2) = 7$; Attained in $V$ | `interaction_constitution:alphabet_encoding_return, interaction_constitution:passive_storage_balance, interaction_constitution:dependent_constants` ($\lvert K\rvert=117,\; \lvert H(p)\rvert=(1, 2),\; \lvert N(R)\rvert=7722$) |
| 4 | [`DIGIT-3`](NUM_03_THREE_FIRST_GAP_AND_FANO_TRIAD_DOSSIER.md) | `3` ([`DIGIT-3`](NUM_03_THREE_FIRST_GAP_AND_FANO_TRIAD_DOSSIER.md), `0x33 = 51`, 1st gap selector `3 in {3,6,9}` at cut `1/3`, $\mathbb{F}_2^3$ syndrome space, $H_{16}$ col 2) | `'3'` (`0x33`) $\leftrightarrow$ `'L'` (`0x4C`, [`LAT-L`](../FIELDS/08_PHYSICS/LAT_L_DOSSIER.md)) | $C_9(3) = 6$; **Omitted in $!V = \{3,6,9\}$** | `interaction_constitution:alphabet_encoding_return, magnetic:cycle_flux_return, interaction_constitution:quantum_channel_admission` ($\lvert K\rvert=117,\; \lvert H(p)\rvert=(1, 2),\; \lvert N(R)\rvert=7722$) |
| 5 | [`DIGIT-4`](NUM_04_FOUR_MESSAGE_DIMENSION_AND_QUARTIC_DOSSIER.md) | `4` ([`DIGIT-4`](NUM_04_FOUR_MESSAGE_DIMENSION_AND_QUARTIC_DOSSIER.md), `0x34 = 52`, `[7,4,3]`/`[8,4,4]` rank `4`, $4(w_v - w_{-v})$, $H_{16}$ col 3) | `'4'` (`0x34`) $\leftrightarrow$ `'K'` (`0x4B`, [`LAT-K`](../FIELDS/01_RELATIONS/LAT_K_DOSSIER.md)) | $C_9(4) = 5$; Attained in $V$ | `interaction_constitution:admission_joint_parameters, interaction_constitution:holonomy_not_emission, magnetic:nonlinear_energy_coenergy` ($\lvert K\rvert=4,\; \lvert H(p)\rvert=(2, 2),\; \lvert N(R)\rvert=0$) |
| 6 | [`DIGIT-5`](NUM_05_FIVE_SECONDARY_OFFSET_AND_COUPLED_LAWS_DOSSIER.md) | `5` ([`DIGIT-5`](NUM_05_FIVE_SECONDARY_OFFSET_AND_COUPLED_LAWS_DOSSIER.md), `0x35 = 53`, quinary offset `5` & `5 * 10 === 1 (mod 7)`, 5 coupled laws, rank-5 `W*c <-> G*c`, $H_{16}$ col 4) | `'5'` (`0x35`) $\leftrightarrow$ `'J'` (`0x4A`, [`LAT-J`](../FIELDS/01_RELATIONS/LAT_J_DOSSIER.md)) | $C_9(5) = 4$; Attained in $V$ | `interaction_constitution:empty_source_not_zero, interaction_constitution:finite_return, interaction_constitution:join_projection_order` ($\lvert K\rvert=5,\; \lvert H(p)\rvert=(2, 3),\; \lvert N(R)\rvert=5$) |
| 7 | [`DIGIT-6`](NUM_06_SIX_REPTEND_PERIOD_AND_SECOND_GAP_DOSSIER.md) | `6` ([`DIGIT-6`](NUM_06_SIX_REPTEND_PERIOD_AND_SECOND_GAP_DOSSIER.md), `0x36 = 54`, 2nd gap selector `6 in {3,6,9}` at cut `2/3`, `[10,6,4]` dim `6`, reptend period `6`, $T^6 = I$, $H_{16}$ col 5) | `'6'` (`0x36`) $\leftrightarrow$ `'I'` (`0x49`, [`LAT-I`](../FIELDS/01_RELATIONS/LAT_I_DOSSIER.md)) | $C_9(6) = 3$; **Omitted in $!V = \{3,6,9\}$** | `magnetic:electromagnetic_gauge_transport, interaction_constitution:quantum_context_return, interaction_constitution:alphabet_encoding_return` ($\lvert K\rvert=6,\; \lvert H(p)\rvert=(3, 3),\; \lvert N(R)\rvert=6$) |
| 8 | [`DIGIT-7`](NUM_07_SEVEN_HAMMING_LOCUS_AND_REPTEND_PRIME_DOSSIER.md) | `7` ([`DIGIT-7`](NUM_07_SEVEN_HAMMING_LOCUS_AND_REPTEND_PRIME_DOSSIER.md), `0x37 = 55`, `(m,B)=(7,10)` width `7`, `[7,4,3]` length `7`, $7 \times 142857 = 999999$, $H_{16}$ col 6) | `'7'` (`0x37`) $\leftrightarrow$ `'H'` (`0x48`, [`LAT-H`](../FIELDS/06_DESCRIPTION/LAT_H_DOSSIER.md)) | $C_9(7) = 2$; Attained in $V$ | `interaction_constitution:quantum_context_return, magnetic:section_independent_calibration, interaction_constitution:alphabet_encoding_return` ($\lvert K\rvert=7,\; \lvert H(p)\rvert=(1, 5),\; \lvert N(R)\rvert=8$) |
| 9 | [`DIGIT-8`](NUM_08_EIGHT_EXTENDED_PARITY_CUBE_AND_TOP_ATTAINED_DOSSIER.md) | `8` ([`DIGIT-8`](NUM_08_EIGHT_EXTENDED_PARITY_CUBE_AND_TOP_ATTAINED_DOSSIER.md), `0x38 = 56`, `[8,4,4]` width `8` = $2^3$, top `(7,10)` value $q_6 = 8$, $H_{16}$ col 7) | `'8'` (`0x38`) $\leftrightarrow$ `'G'` (`0x47`, [`LAT-G`](../FIELDS/04_NUMERALS_AND_CODES/LAT_G_DOSSIER.md)) | $C_9(8) = 1$; Attained in $V$ | `interaction_constitution:passive_storage_balance, interaction_constitution:cosmological_units, interaction_constitution:dependent_constants` ($\lvert K\rvert=25,\; \lvert H(p)\rvert=(1, 8),\; \lvert N(R)\rvert=125$) |
| 10 | [`DIGIT-9`](NUM_09_NINE_DECIMAL_WALL_AND_SEAM_COMPLEMENT_DOSSIER.md) | `9` ([`DIGIT-9`](NUM_09_NINE_DECIMAL_WALL_AND_SEAM_COMPLEMENT_DOSSIER.md), `0x39 = 57`, 3rd gap selector `9 in {3,6,9}` at cut `1`, $C_9(x) = 9 - x$, $999999 = 7 \times 142857$, $H_{16}$ col 8 / row 10) | `'9'` (`0x39`) $\leftrightarrow$ `'F'` (`0x46`, [`LAT-F`](../FIELDS/04_NUMERALS_AND_CODES/LAT_F_DOSSIER.md)) | $C_9(9) = 0$; **Omitted in $!V = \{3,6,9\}$** | `interaction_constitution:regular_lift_counterexample, magnetic:nonlinear_energy_coenergy, interaction_constitution:alphabet_encoding_return` ($\lvert K\rvert=9,\; \lvert H(p)\rvert=(1, 2),\; \lvert N(R)\rvert=6$) |
| 11 | [`NUM-HEX-BRIDGE`](NUM_10_HEX_AND_16_PLACE_DISPLAY_BRIDGE_DOSSIER.md) | `A..F & 0/G` (`123456789ABCDEF0` vs. `123456789ABCDEFG`, `hamming7_kernel_chart`, `integer_h_prime_matrix()` $16 \times 16$) | `'A'..'F'` (`0x41..0x46`) $\leftrightarrow$ `'>','=','<',';',':','9'` | $15 \oplus x = 15 - x$; `0/G` slot 15 fork & $16 \times 16$ unimodular $H_{16}$ | `interaction_constitution:alphabet_encoding_return, magnetic:section_independent_calibration, interaction_constitution:dependent_constants` ($\lvert K\rvert=117,\; \lvert H(p)\rvert=(1, 2),\; \lvert N(R)\rvert=7722$) |
| 12 | [`NUM-REPTEND-RADIX`](NUM_11_REPTEND_CARRY_AND_RADIX_DILATION_DOSSIER.md) | `142857 / 999999 / 369` (`[10,6,4]` $\leftrightarrow$ `[8,4,4]` $\leftrightarrow$ `[7,4,3]`, `{3,6,9}` gaps, $u_j = a_j + 10c_j - c_{j+1}$, $a(n)$) | `W = 142857` (attained) $\leftrightarrow$ `{0,3,6,9}` (complementary) | $7 \times 142857 = 999999$; $X X^T - 4J = Y Y^T$ ($\det X=7, \det Y=-3$) | `interaction_constitution:alphabet_encoding_return, magnetic:section_independent_calibration, interaction_constitution:finite_return` ($\lvert K\rvert=117,\; \lvert H(p)\rvert=(1, 2),\; \lvert N(R)\rvert=7722$) |

---

## 3. Complete 10-Digit Bitwise Complement, `(7,10)` Staircase, $H_{16}$ Column & Physical Serialization Table

| Digit $d$ | ASCII `ord(d)` & Binary | 7-Bit Complement `0x7F ^ ord(d)` | `[7,4,3]` `(cw, syn, lead)` & Subcode | `(7,10)` Status & Shift $\beta_{7,10}$ | $C_9(d) = 9-d$ Eigenpair | $H_{16}$ Col, Valuations $\nu_p$ & Residual Row | Count in `numeral_character_rows()` (165 total) |
|---:|---|---|---|---|---|---|---|
| **`0`** | `48` (`0x30 = 0b0110000`) | `'O'` (`79 = 0x4F`, [`LAT-O`](../FIELDS/01_RELATIONS/LAT_O_DOSSIER.md)) | `cw=0x34(52), syn=3, lead=4` | **In $V$** ($x=0, \beta=0$) | `C9(0)=9`, diff `(0 - 9)` ($-1$) | Col 15, all $\nu_p=0$, **Residual Row 15 (`wt 0`)** | **9** occurrences |
| **`1`** | `49` (`0x31 = 0b0110001`) | `'N'` (`78 = 0x4E`, [`LAT-N`](../FIELDS/02_LOGIC_AND_COMPOSITION/LAT_N_DOSSIER.md)) | `cw=0x33(51), syn=2, lead=2` | **In $V$** ($x=1, \beta=0$, `W[0]`) | `C9(1)=8`, sum `(1 + 8)` ($+1$) | Col 0, all $\nu_p=0$ (unit), Check Seat `1` | **20** occurrences |
| **`2`** | `50` (`0x32 = 0b0110010`) | `'M'` (`77 = 0x4D`, [`LAT-M`](../FIELDS/05_NOTATION/LAT_M_DOSSIER.md)) | `cw=0x33(51), syn=1, lead=1` | **In $V$** ($x=2, \beta=0$, `W[2]`) | `C9(2)=7`, sum `(2 + 7)` ($+1$) | Col 1, $\nu_2=1$, Check Seat `2`, Truth word `2` | **16** occurrences |
| **`3`** | `51` (`0x33 = 0b0110011`) | `'L'` (`76 = 0x4C`, [`LAT-L`](../FIELDS/08_PHYSICS/LAT_L_DOSSIER.md)) | `cw=0x33(51), syn=0` (Std `[7,4,3]` CW) | **In $!V$** (1st gap $z_2=1$) | `C9(3)=6`, diff `(3 - 6)` ($-1$) | Col 2, $\nu_3=1$, **1st Free Hamming Seat `3`** | **18** occurrences |
| **`4`** | `52` (`0x34 = 0b0110100`) | `'K'` (`75 = 0x4B`, [`LAT-K`](../FIELDS/01_RELATIONS/LAT_K_DOSSIER.md)) | `cw=0x34(52), syn=0` (Shared `[7,3,3]` CW) | **In $V$** ($x=3, \beta=+1$, `W[1]`) | `C9(4)=5`, sum `(4 + 5)` ($+1$) | Col 3, $\nu_2=2$ (squareful), Check Seat `4` | **8** occurrences |
| **`5`** | `53` (`0x35 = 0b0110101`) | `'J'` (`74 = 0x4A`, [`LAT-J`](../FIELDS/01_RELATIONS/LAT_J_DOSSIER.md)) | `cw=0x34(52), syn=1, lead=1` | **In $V$** ($x=4, \beta=+1$, `W[4]`) | `C9(5)=4`, sum `(4 + 5)` ($+1$) | Col 4, $\nu_5=1$, **2nd Free Hamming Seat `5`** | **8** occurrences |
| **`6`** | `54` (`0x36 = 0b0110110`) | `'I'` (`73 = 0x49`, [`LAT-I`](../FIELDS/01_RELATIONS/LAT_I_DOSSIER.md)) | `cw=0x34(52), syn=2, lead=2` | **In $!V$** (2nd gap $z_4=1$) | `C9(6)=3`, diff `(3 - 6)` ($-1$) | Col 5, $\nu_2=1, \nu_3=1$, **3rd Free Seat `6`** | **21** occurrences (max) |
| **`7`** | `55` (`0x37 = 0b0110111`) | `'H'` (`72 = 0x48`, [`LAT-H`](../FIELDS/06_DESCRIPTION/LAT_H_DOSSIER.md)) | `cw=0x33(51), syn=3, lead=4` | **In $V$** ($x=5, \beta=+2$, `W[5]`) | `C9(7)=2`, sum `(2 + 7)` ($+1$) | Col 6, $\nu_7=1$, **4th Free Hamming Seat `7`** | **15** occurrences |
| **`8`** | `56` (`0x38 = 0b0111000`) | `'G'` (`71 = 0x47`, [`LAT-G`](../FIELDS/04_NUMERALS_AND_CODES/LAT_G_DOSSIER.md)) | `cw=0x78(120), syn=7, lead=64` | **In $V$** ($x=6, \beta=+2$, `W[3]`) | `C9(8)=1`, sum `(1 + 8)` ($+1$) | Col 7, $\nu_2=3$ (activates bit 3) | **12** occurrences |
| **`9`** | `57` (`0x39 = 0b0111001`) | `'F'` (`70 = 0x46`, [`LAT-F`](../FIELDS/04_NUMERALS_AND_CODES/LAT_F_DOSSIER.md)) | `cw=0x19(25), syn=6, lead=32` (Shared `[7,3,3]`) | **In $!V$** (3rd gap $z_6=1$) | `C9(9)=0`, diff `(0 - 9)` ($-1$) | Col 8, $\nu_3=2$, **1st Residual Row 10 (`wt 9`)** | **11** occurrences |
| **`.` / `e` / `-`** | `46` / `101` / `45` | `'Q'` / `0x1A (SUB)` / `'R'` | `'R' ^ '-' = 0x7F`, `'Q' ^ '.' = 0x7F` | Non-digit punctuation in numerals | `('undefined', 'not-a-decimal-digit')` | Radix point `.` (10), exp `e` (9), sign `-` (8) | **27** occurrences (`138 + 27 = 165`) |

---

## 4. Parameter-Free Continuum Pillar 8, Symplectic Scaling & Null-Place Structure Across `NUM_00..NUM_11`

- **Null Case-Alias Singletons (`DIGIT-0..DIGIT-9`, `U = 0`)**: On `alphabet_encoding_return` ($|K| = 117$), all 10 decimal digits lack uppercase/lowercase twins, so Observation 1 already isolates singleton fibers (`|H(p)| = 1, U = 0`) on the regular stratum of Archetype IV.
- **Four Zeros & Coprime Seam Witness ([`DIGIT-0`](NUM_00_ZERO_VACUUM_APEX_AND_SEAM_DOSSIER.md))**: Separates inhabited root `('solutions', (0,))` from `()`, `undefined`, and `outside-domain`, and certifies coprimality via $\gcd(m, b) - 1 = 0$ alongside 12-bit lattice apex `0xFFF`.
- **2-Adic Complement-Transfer $n(z) = -1 - z$ & Bose–Fermi Parity-Syndrome Equivalence ([`DIGIT-1`](NUM_01_ONE_UNIT_ATOM_AND_CARRY_SEAM_DOSSIER.md), [`DIGIT-2`](NUM_02_TWO_BINARY_DOUBLING_AND_PARITY_DOSSIER.md), [`DIGIT-3`](NUM_03_THREE_FIRST_GAP_AND_FANO_TRIAD_DOSSIER.md))**: Between $x$ and $n(x) = -1 - x$, exactly one is divisible by `2`; writing $(q_2, r_2) = \mathrm{divmod}(x, 2)$, moving half of the even member yields $T(x) = q_2 + r_2(x + 1)$, deriving $+1 = -(-1)$, multiplier $3 = 2 - (-1)$, and odd-preimage law $3 \mid (-1 - x)$, while $n_j = 2k_j + \varepsilon_j$ establishes $\Pr_{\mathrm{Bose}}(H n \equiv s) = \Pr_{\mathrm{Fermi}}(H \varepsilon \equiv s)$ in $O(2^r n)$ with **zero Fock cutoff error**.
- **Pure Couple Base $4^L = (1 + 3)^L$ & Free Cartesian Product ([`DIGIT-4`](NUM_04_FOUR_MESSAGE_DIMENSION_AND_QUARTIC_DOSSIER.md))**: Pairs `|N(R)| = 0` (`2 x 2 = 4` on `admission_joint_parameters`) with $\sum_{v \in \{0,1\}^L} (2^L - 3^{\mathrm{wt}(v)}) = 0$ and net torque $\sum C(v) = L \cdot 4^{L-1}$.
- **Quinary Midpoint Offset `5` & CRT Inverse ([`DIGIT-5`](NUM_05_FIVE_SECONDARY_OFFSET_AND_COUPLED_LAWS_DOSSIER.md))**: Anchors $5 \cdot 10 \equiv 1 \pmod 7$ ($50 \equiv 1 \pmod 7$, $50 \equiv 0 \pmod{10}$) on the 70-cell torus alongside the first non-unit signed balance $|a(4)| = 2 > 1$.
- **Cut–Cycle Hodge Preservation on $K_6$ & Standard Model Higgs–Yukawa `6 -> 8 -> 7 -> 4` Sign Kernel ([`DIGIT-6`](NUM_06_SIX_REPTEND_PERIOD_AND_SECOND_GAP_DOSSIER.md))**: Decomposes $K_6$ (`15` edges) via $D^*D = 6I - J$ into `5` cut + `10` cycle dimensions, and maps the `6` fields $(Q, u^c, d^c, L, e^c, \Phi)$ onto `8` Yukawa sign symmetries (`7` nonzero `[7,4,3]` columns) quotiented modulo $-I_2 \in Z(\mathrm{SU}(2)_L)$ to `4` physical global symmetries.
- **Length-7 Three-Rulers Witness & Guardian Duad-Defect $\det(2I_7 + J_7) = 576 = 24^2$ ([`DIGIT-7`](NUM_07_SEVEN_HAMMING_LOCUS_AND_REPTEND_PRIME_DOSSIER.md))**: At $x_0 = 7$ along $(1,1,1,0,1,0,0)$, $(W, M, u, v, C) = (128, 81, 7, 5, 73)$ ($\mu = 47, \Delta = 2$) satisfies $73 \notin \langle 128, 81 \rangle \cup \langle 81, 47 \rangle \cup \langle 128, 47 \rangle$, while $\det(2I_7 + J_7) = 2^6(2 + 7) = 576 = 24^2$ gives exact square normalization over $\mathbb{Z}[1/2, 1/3]$.
- **Extended Hamming `[8,4,4]` Ternary Coset-Sum Law & `NAX8 = 192 = 16 x 12` Equipartition ([`DIGIT-8`](NUM_08_EIGHT_EXTENDED_PARITY_CUBE_AND_TOP_ATTAINED_DOSSIER.md))**: Across the `16` cosets of `[8,4,4]` in $\{0, 1\}^8$, code coset `(0, 0)` sums $3^{\mathrm{wt}(v)}$ to `7696` via $K = (-8)^{8/2} = 4096$ ($7696 - 3^8 = 1135 < 4096$), and `NAX8 = 192 = 16 x 12` distributes `12` active syndrome-weight states uniformly per codeword basin.
- **`256 = 136 + 120` 4-Qubit Pauli Symplectic Boson–Fermion Split (`NUM_10`)**: Contragredient symplectic parity $x \cdot \alpha \pmod 2$ on $\mathbb{F}_2^4 \times \mathbb{F}_2^4$ splits `256` Pauli operators into $\binom{17}{2} = 136$ symmetric two-boson operators ($x \cdot \alpha \equiv 0$) and $\binom{16}{2} = 120$ skew-Hermitian two-fermion operators ($x \cdot \alpha \equiv 1$), invariant under $(x, \alpha) \mapsto (T x, T^{-T}\alpha)$.
- **Lifted 5-Tuple `999999 = 7 x 142857` Carry Coboundary Inverse & $\log_2 3$ Convergents (`NUM_11`)**: Pinning $c_0 = (\mathrm{val}_{10}(u) - \mathrm{val}_{10}(a)) / 999999$ FIRST inverts the 5-tuple interior coboundary $c_k = 10^k c_0 - \sum_{j=0}^{k-1} 10^{k-1-j}(u_j - a_j)$ ($1 \le k \le 5$) NEXT alongside least primitive-root bases $a(n)$ and exact integer differences $2^p - 3^q$.

<!-- COSMIC-NAV-BOTTOM -->
---

**Navigate**: ← [Reptend 142857](NUM_11_REPTEND_CARRY_AND_RADIX_DILATION_DOSSIER.md) · **[Numerals & Radix](README.md)** · **[Demonstrators](../demonstrators/README.md)** · **[Master Index](../ALPHABET_DOSSIER_INDEX.md)** · **[Overview](../README.md)** · [Digit 0](NUM_00_ZERO_VACUUM_APEX_AND_SEAM_DOSSIER.md) →
<!-- COSMIC-NAV-BOTTOM -->
